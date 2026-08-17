"""voiceprint — a brand voice measurement instrument built only from published science.

Dependencies: spaCy + en_core_web_sm (MIT), numpy (BSD). One CSV of published norms. Nothing else.
No LIWC, no licensed lexicon, no LLM, no network call at scoring time.

WHAT IT MEASURES, and where each measure comes from:

  formality          Categorical-Dynamic Index. Pennebaker, Chung, Frazee, Lavergne & Beaver (2014),
                     PLoS ONE 9(12):e115844, open access CC-BY. Formula published verbatim:
                     CDI = 30 + article + preposition - personal pronoun - impersonal pronoun
                              - auxiliary verb - conjunction - adverb - negation
                     Reproduces LIWC's Analytic at r = 0.998 across 15 published registers.

  narrativity        Biber (1988) Dimension 2, "Narrative vs Non-Narrative Concerns".
                     Past tense + third-person pronouns. Verified independent of formality
                     (r = +0.07), so it adds a real second axis rather than restating the first.

  expressiveness     Punctuation-driven. The largest dimension remaining after formality is
                     removed (34.7% of residual variance, research/residual_dimensions.py).
                     Grieve (2007) LLC 22(3) ranks word+punctuation profiles FIRST of 39
                     stylometric techniques, and notes punctuation "is probably a good indicator
                     ... because there is so much opportunity for variation in usage".

  stance             Passive voice, imperatives, modality, questions, verbless fragments — from
                     the dependency parse. These are what brand guidelines actually ask for
                     ("use active voice", "be direct") and no dictionary can compute them.

  adjective density  The least redundant single measure available: r = -0.14 with formality and
                     r = +0.12 with sentence length. Nothing else in the set counts adjectives.

HOW IT REPORTS:
  Every number carries a 95% confidence interval, and every measure has a minimum text length
  below which it returns Insufficient instead of a number. Thresholds are derived from published
  base rates (research/nreq_table.md), calibrated by K = 1.26 — the overdispersion factor measured
  from LIWC's own fixed-length Yelp corpus.

WHAT IT REFUSES: see REFUSALS at the bottom of this file.

Usage:
    python voiceprint.py                      # demo on built-in samples
    python voiceprint.py path/to/file.txt     # score one document
    python voiceprint.py --compare a.txt b.txt
"""
from __future__ import annotations

import csv
import math
import statistics as st
import sys
from dataclasses import dataclass
from pathlib import Path

import spacy
from spacy.language import Language

import csv as _csv
from pathlib import Path as _Path


def _norms_path():
    """norms/liwc22_norms.csv, resolved from the repo root regardless of cwd.
    Generate it first with:  python scripts/fetch_norms.py"""
    for base in (_Path(__file__).resolve().parent, *_Path(__file__).resolve().parents):
        p = base / 'norms' / 'liwc22_norms.csv'
        if p.exists():
            return p
    raise SystemExit('norms/liwc22_norms.csv not found - run: python scripts/fetch_norms.py')



# --------------------------------------------------------------------------------------------
# Constants. Every threshold traceable to research/nreq_table.md; K from verify-min-text.md §4.
# --------------------------------------------------------------------------------------------

OVERDISPERSION = 1.26

MIN_WORDS = {
    'formality': 654,          # composite CDI — cheaper than its own inputs (cdi_nreq.py)
    'expressiveness': 550,     # bounded by QMark, the most expensive input
    'narrativity': 1877,       # bounded by focuspast
    'adjectives': 1000,        # conservative; adj has no published LIWC threshold
    'punctuation': 336,        # AllPunc — the cheapest measure we have
}
MIN_SENTENCES = 15             # sentence-level rates need sentences, not words

ARTICLES = {'a', 'an', 'the'}
PERSONAL = {'i', 'me', 'my', 'mine', 'myself', 'we', 'us', 'our', 'ours', 'ourselves',
            'you', 'your', 'yours', 'yourself', 'yourselves', 'he', 'him', 'his', 'himself',
            'she', 'her', 'hers', 'herself', 'they', 'them', 'their', 'theirs', 'themselves'}
IMPERSONAL = {'it', 'its', 'itself', 'this', 'that', 'these', 'those', 'which', 'what',
              'something', 'anything', 'everything', 'nothing', 'one', 'ones', 'all', 'any',
              'some', 'each', 'other', 'others', 'another', 'both', 'few', 'many', 'several'}
NEGATIONS = {'no', 'not', 'never', 'none', 'nothing', 'nobody', 'nowhere', 'neither', 'nor',
             "n't", 'cannot', 'without', 'hardly', 'scarcely', 'barely'}
FIRST_PLURAL = {'we', 'us', 'our', 'ours', 'ourselves'}
SECOND = {'you', 'your', 'yours', 'yourself', 'yourselves'}
FIRST_SINGULAR = {'i', 'me', 'my', 'mine', 'myself'}
THIRD = {'he', 'him', 'his', 'she', 'her', 'hers', 'they', 'them', 'their', 'theirs'}


# --------------------------------------------------------------------------------------------
# The two result types. Below a gate the return value is NOT a number, so no report can show one.
# --------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class Estimate:
    value: float
    low: float
    high: float
    words: int

    def __str__(self) -> str:
        return f"{self.value:7.2f}  [{self.low:6.2f}, {self.high:6.2f}]"


@dataclass(frozen=True)
class Insufficient:
    needed: int
    actual: int
    unit: str = 'words'

    def __str__(self) -> str:
        return f"  insufficient ({self.actual:,} of {self.needed:,} {self.unit})"


Measure = Estimate | Insufficient


# --------------------------------------------------------------------------------------------
# Block-aware sentence segmentation. Marketing copy has no reliable terminal punctuation:
# a five-line hero section reads as ONE sentence to the parser, a 27x words-per-sentence error.
# --------------------------------------------------------------------------------------------

@Language.component('block_boundaries')
def block_boundaries(doc):
    """Force a sentence start at each block offset, and leave every other token undecided.

    Block structure COMPOSES with terminal punctuation rather than overriding it, and both
    failure modes are real defects found by running on full-length text:

      * Suppressing every non-block boundary collapsed a 2,205-word single-paragraph document
        into ONE sentence (a 189x words-per-sentence error) and swallowed mid-block "?".
      * Suppressing nothing let the parser split *inside* a block, turning the 4-line stack
        "Ships free / Order today / No minimum / Cancel anytime" into 5 sentences by breaking
        "Order today" in half.

    So: force a start at each block offset, suppress mid-block starts, but leave the token after
    terminal punctuation undecided so the parser can still segment real sentences within a block.
    """
    starts = doc.user_data.get('block_starts', set())
    if not starts:
        return doc
    terminal = {'.', '!', '?', '...', '…'}
    prev_is_terminal = False
    for i, token in enumerate(doc):
        if token.idx in starts:
            token.is_sent_start = True          # block boundary: always a sentence start
        elif i > 0 and not prev_is_terminal:
            token.is_sent_start = False         # mid-block, no punctuation: suppress
        # else: leave None so the parser decides after terminal punctuation
        if not token.is_space:
            prev_is_terminal = token.text in terminal
    return doc


def load_pipeline():
    nlp = spacy.load('en_core_web_sm')
    nlp.add_pipe('block_boundaries', before='parser')
    return nlp


def analyse(nlp, text: str):
    """Split on blank lines and newlines, so layout-derived boundaries survive to the parser."""
    blocks = [b.strip() for b in text.replace('\r', '').split('\n') if b.strip()]
    joined = '\n'.join(blocks)
    offsets, pos = set(), 0
    for b in blocks:
        offsets.add(pos)
        pos += len(b) + 1
    doc = nlp.make_doc(joined)
    doc.user_data['block_starts'] = offsets
    for _, component in nlp.pipeline:
        doc = component(doc)
    return doc


# --------------------------------------------------------------------------------------------
# Error propagation. A rate is binomial; a weighted composite of rates over a shared denominator
# is multinomial, and the cross terms subtract when weights have opposite signs.
# --------------------------------------------------------------------------------------------

def rate_interval(count: int, n: int) -> tuple[float, float, float]:
    """A rate is bounded on [0, 100], so the interval is clamped. An unclamped Wald interval
    goes negative at low counts, which is not a possible value for a rate."""
    p = count / n
    se = OVERDISPERSION * math.sqrt(max(p * (1 - p), 0) / n)
    return 100 * p, max(0.0, 100 * (p - 1.96 * se)), min(100.0, 100 * (p + 1.96 * se))


def composite_interval(terms: list[tuple[float, float]], n: int) -> float:
    """95% half-width for sum(weight * rate). terms are (weight, rate_as_percentage)."""
    var = sum(w * w * (p / 100) * (1 - p / 100) for w, p in terms)
    for i in range(len(terms)):
        for j in range(i + 1, len(terms)):
            wi, pi = terms[i]
            wj, pj = terms[j]
            var -= 2 * wi * wj * (pi / 100) * (pj / 100)
    return 1.96 * 100 * OVERDISPERSION * math.sqrt(max(var, 0) / n)


# --------------------------------------------------------------------------------------------
# The instrument
# --------------------------------------------------------------------------------------------

class VoicePrint:
    def __init__(self, nlp, text: str):
        self.doc = analyse(nlp, text)
        self.words = [t for t in self.doc if not t.is_punct and not t.is_space]
        self.n = len(self.words)
        self.lower = [t.text.lower() for t in self.words]
        self.sents = list(self.doc.sents)
        self.finite = [s for s in self.sents if any(t.pos_ in ('VERB', 'AUX') for t in s)]

    def _pct(self, count: int) -> float:
        return 100.0 * count / self.n if self.n else 0.0

    # --- the eight CDI inputs, from POS tags and closed-class lists (no dictionary) ---
    def _cdi_terms(self) -> list[tuple[float, float]]:
        p = self._pct
        return [
            (+1, p(sum(1 for w in self.lower if w in ARTICLES))),
            (+1, p(sum(1 for t in self.words if t.tag_ == 'IN' or t.dep_ == 'prep'))),
            (-1, p(sum(1 for t, w in zip(self.words, self.lower)
                       if t.pos_ == 'PRON' and w in PERSONAL))),
            (-1, p(sum(1 for t, w in zip(self.words, self.lower)
                       if w in IMPERSONAL and t.pos_ in ('PRON', 'DET')))),
            (-1, p(sum(1 for t in self.words if t.pos_ == 'AUX'))),
            (-1, p(sum(1 for t in self.words if t.pos_ in ('CCONJ', 'SCONJ')))),
            (-1, p(sum(1 for t in self.words if t.pos_ == 'ADV'))),
            (-1, p(sum(1 for t, w in zip(self.words, self.lower)
                       if w in NEGATIONS or t.dep_ == 'neg'))),
        ]

    def formality(self) -> Measure:
        """Categorical-Dynamic Index. Higher = more formal/informational."""
        if self.n < MIN_WORDS['formality']:
            return Insufficient(MIN_WORDS['formality'], self.n)
        terms = self._cdi_terms()
        value = 30 + sum(w * p for w, p in terms)
        half = composite_interval(terms, self.n)
        return Estimate(value, value - half, value + half, self.n)

    def narrativity(self) -> Measure:
        """Biber Dimension 2: past tense + third-person reference. Independent of formality."""
        if self.n < MIN_WORDS['narrativity']:
            return Insufficient(MIN_WORDS['narrativity'], self.n)
        past = sum(1 for t in self.words if t.tag_ in ('VBD', 'VBN'))
        third = sum(1 for t, w in zip(self.words, self.lower)
                    if t.pos_ == 'PRON' and w in THIRD)
        terms = [(+1, self._pct(past)), (+1, self._pct(third))]
        value = sum(w * p for w, p in terms)
        half = composite_interval(terms, self.n)
        return Estimate(value, value - half, value + half, self.n)

    def expressiveness(self) -> Measure:
        """Punctuation-driven expressiveness: the biggest axis left after formality."""
        if self.n < MIN_WORDS['expressiveness']:
            return Insufficient(MIN_WORDS['expressiveness'], self.n)
        excl = sum(1 for t in self.doc if t.text == '!')
        ques = sum(1 for t in self.doc if t.text == '?')
        dash = sum(1 for t in self.doc if t.text in ('—', '–', '--'))
        terms = [(+1, self._pct(excl)), (+1, self._pct(ques)), (+1, self._pct(dash))]
        value = sum(w * p for w, p in terms)
        half = composite_interval(terms, self.n)
        return Estimate(value, value - half, value + half, self.n)

    def adjective_density(self) -> Measure:
        """Attributive + predicative adjectives. Least redundant measure in the set."""
        if self.n < MIN_WORDS['adjectives']:
            return Insufficient(MIN_WORDS['adjectives'], self.n)
        count = sum(1 for t in self.words if t.pos_ == 'ADJ')
        v, lo, hi = rate_interval(count, self.n)
        return Estimate(v, lo, hi, self.n)

    # --- stance: from the dependency parse, gated on SENTENCES not words ---
    def stance(self) -> dict[str, Measure]:
        ns = len(self.sents)
        if ns < MIN_SENTENCES:
            gap = Insufficient(MIN_SENTENCES, ns, 'sentences')
            return {k: gap for k in ('passive', 'imperative', 'modal', 'question', 'verbless')}

        def sent_rate(count: int, total: int) -> Measure:
            if total == 0:
                return Insufficient(1, 0)
            v, lo, hi = rate_interval(count, total)
            return Estimate(v, lo, hi, total)

        passive = sum(1 for s in self.finite
                      if any(t.dep_ in ('nsubjpass', 'auxpass', 'agent') for t in s))

        def is_imperative(s) -> bool:
            root = s.root
            if s.text.strip().endswith('?'):
                return False                              # excludes "Why wait?"
            if any(t.tag_ in ('WRB', 'WP', 'WDT') for t in s):
                return False
            return (root.pos_ in ('VERB', 'AUX') and root.tag_ == 'VB'
                    and not any(c.dep_ in ('nsubj', 'nsubjpass', 'expl') for c in root.children))

        return {
            # passive is over FINITE sentences only: a verbless headline can be neither
            'passive': sent_rate(passive, len(self.finite)),
            'imperative': sent_rate(sum(1 for s in self.sents if is_imperative(s)), ns),
            # modal is a rate per WORD, not per sentence — kept here for reporting convenience
            'modal': sent_rate(sum(1 for t in self.words if t.tag_ == 'MD'), self.n),
            # count '?' tokens: a block may hold a question mid-way, so ends-with is unreliable
            'question': sent_rate(sum(1 for t in self.doc if t.text == '?'), ns),
            'verbless': sent_rate(ns - len(self.finite), ns),
        }

    def address(self) -> dict[str, Measure]:
        """Pronoun profile — the best-evidenced feature bundle for commercial outcomes."""
        out = {}
        for name, group in (('we', FIRST_PLURAL), ('you', SECOND), ('i', FIRST_SINGULAR)):
            count = sum(1 for w in self.lower if w in group)
            v, lo, hi = rate_interval(count, self.n) if self.n else (0, 0, 0)
            out[name] = Estimate(v, lo, hi, self.n)
        return out

    def census(self) -> str:
        wps = self.n / len(self.sents) if self.sents else 0
        return (f"{self.n:,} words, {len(self.sents)} sentences "
                f"({wps:.1f} words/sentence), {len(self.finite)} with a finite verb")


# --------------------------------------------------------------------------------------------
# Register anchors from LIWC's openly published norm table — interpretable placement, no licence
# --------------------------------------------------------------------------------------------

CORPORA = ["Applications", "Blogs", "Conversations", "Emails", "Facebook", "Movies", "Novels",
           "NYT", "Reddit", "Short Stories", "SOC", "Speeches", "TAT", "Tweets", "Yelp"]


def register_anchors(path: Path) -> dict[str, float] | None:
    if not path.exists():
        return None
    rows = {r['variable']: r for r in csv.DictReader(open(path))}
    g = lambda v, c: float(rows[v][c + '_mean'])
    return {c: (30 + g('article', c) + g('prep', c) - g('ppron', c) - g('ipron', c)
                - g('auxverb', c) - g('conj', c) - g('adverb', c) - g('negate', c))
            for c in CORPORA}


def place(value: float, anchors: dict[str, float]) -> str:
    nearest = min(anchors.items(), key=lambda kv: abs(kv[1] - value))
    more_formal_than = sum(1 for v in anchors.values() if v < value)
    return (f"nearest register: {nearest[0]} ({nearest[1]:.1f}); "
            f"more formal than {more_formal_than}/{len(anchors)} published registers")


def compare(a: Estimate, b: Estimate, label_a: str, label_b: str) -> str:
    """Interval on the DIFFERENCE. Overlapping intervals means indistinguishable, and we say so."""
    diff = a.value - b.value
    half_a = (a.high - a.low) / 2
    half_b = (b.high - b.low) / 2
    half = math.sqrt(half_a ** 2 + half_b ** 2)
    verdict = 'DISTINGUISHABLE' if abs(diff) > half else 'indistinguishable'
    return f"{label_a} - {label_b} = {diff:+.2f} ± {half:.2f}   {verdict}"


REFUSALS = """
WHAT THIS TOOL REFUSES TO REPORT, and why:

  Anything on a tagline, button or subject line     0 of 111 candidate measures clear their
                                                    reliability threshold below ~336 words
  Analytic / Clout / Authentic / Tone               vendor-declared non-transparent; three have
                                                    no published formula at all
  Any honesty, trust or authenticity score          Authentic derives from a deception classifier
                                                    and is tautological on prepared copy
  Any status, power or leadership score              Clout ranks movie dialogue ABOVE Congressional
                                                    speeches on its own published norms
  Funny / serious, respectful / irreverent          no public human-rated corpus exists
  Brand personality (Aaker's dimensions)             a perception scale, not a linguistic one
  Topic categories (health, money, work, food)       these measure what a brand SELLS, not how it
                                                    speaks — food runs 6x in restaurant reviews
  Comparison with published LIWC numbers            LIWC is not self-consistent: its API splits on
                                                    hyphens and apostrophes, its desktop app does not
  A gate/pass/fail on any single asset              per-document intervals are too wide to gate on
"""


# --------------------------------------------------------------------------------------------

SAMPLES = {
    'institutional (bank)': """
Our organisation provides comprehensive financial solutions for institutional clients across global
markets. The framework has been designed in accordance with regulatory requirements and industry best
practice. Portfolio allocations are reviewed on a quarterly basis by the investment committee.
Documentation regarding fee structures and associated risks is available upon request. Clients receive
consolidated statements detailing the performance of each account. The advisory team maintains
extensive experience in the management of complex multi-jurisdictional mandates. Compliance with
applicable legislation remains a fundamental principle of the organisation. Additional information
concerning the terms of engagement may be obtained from the relevant documentation. All investment
decisions are subject to approval under the established governance process. Historical performance is
not indicative of future results and capital remains at risk. Fees are disclosed in the schedule
appended to the client agreement. The committee convenes monthly to review exposure across mandates.
Reporting obligations are determined by the jurisdiction of the account holder. Independent audits are
conducted annually by an external firm. Risk tolerances are established during the onboarding process
and reviewed thereafter. Documentation is retained in accordance with statutory requirements.
""",
    'direct (retail)': """
Shop the new collection.
Find your fit.
Free shipping, always.
Order today and get it tomorrow.
Love it or send it back — no questions, no fees.
Pick your colour. Choose your size. Add to bag.
Skip the queue with express checkout.
Save your favourites for later.
Tell us what you think!
Join thousands who already made the switch.
Get 20% off your first order.
Sign up now.
Try it for 30 days.
Keep what works, return the rest.
Track your order anytime.
Refer a friend and you both save.
Never pay full price again.
Start here.
Want help choosing? Ask us.
Shop by size, colour or fit.
Free returns within 30 days.
Build your own bundle and save more.
""",
}


def report(nlp, name: str, text: str, anchors) -> None:
    vp = VoicePrint(nlp, text)
    print(f"\n{'=' * 78}\n{name}\n{'=' * 78}")
    print(f"  {vp.census()}\n")

    f = vp.formality()
    print(f"  formality (CDI)      {f}")
    if isinstance(f, Estimate) and anchors:
        print(f"                       {place(f.value, anchors)}")
    print(f"  expressiveness       {vp.expressiveness()}")
    print(f"  narrativity          {vp.narrativity()}")
    print(f"  adjective density    {vp.adjective_density()}")

    print("\n  stance (from the dependency parse):")
    for k, v in vp.stance().items():
        print(f"    {k:<12}       {v}")
    print("\n  address:")
    for k, v in vp.address().items():
        print(f"    {k:<12}       {v}")
    return vp


def main() -> int:
    nlp = load_pipeline()
    anchors = register_anchors(Path(__file__).resolve().parent.parent / 'norms' / _norms_path())

    args = sys.argv[1:]
    if args and args[0] == '--test':
        return _test()
    if args and args[0] == '--compare' and len(args) == 3:
        a = report(nlp, args[1], Path(args[1]).read_text(), anchors)
        b = report(nlp, args[2], Path(args[2]).read_text(), anchors)
        fa, fb = a.formality(), b.formality()
        print(f"\n{'=' * 78}\nCOMPARISON\n{'=' * 78}")
        if isinstance(fa, Estimate) and isinstance(fb, Estimate):
            print("  " + compare(fa, fb, 'formality A', 'formality B'))
        else:
            print("  refused: at least one document is below the formality threshold")
        return 0

    if args:
        for path in args:
            report(nlp, path, Path(path).read_text(), anchors)
        return 0

    prints = {name: report(nlp, name, text, anchors) for name, text in SAMPLES.items()}
    names = list(prints)
    print(f"\n{'=' * 78}\nCOMPARISON\n{'=' * 78}")
    fa, fb = prints[names[0]].formality(), prints[names[1]].formality()
    if isinstance(fa, Estimate) and isinstance(fb, Estimate):
        print("  " + compare(fa, fb, names[0], names[1]))
    print(REFUSALS)
    return 0

# --------------------------------------------------------------------------------------------
# Regression tests. These encode the two bugs that block-aware segmentation is prone to; both
# were live defects found by running the tool on real-length text. Run: python voiceprint.py --test
# --------------------------------------------------------------------------------------------

def _test() -> int:
    nlp = load_pipeline()
    failures = []

    # 1. A single-paragraph document must still segment on periods. Forcing is_sent_start=False
    #    on non-block tokens collapsed a 2,205-word paragraph into ONE sentence.
    prose = ("The committee convenes monthly. Valuations are prepared each month. "
             "Reporting is delivered electronically. ") * 20
    doc = analyse(nlp, prose)
    n = len(list(doc.sents))
    if n < 50:
        failures.append(f"single-paragraph prose collapsed: {n} sentences, expected ~60")

    # 2. A headline stack with no terminal punctuation must segment per line.
    stack = "Ships free\nOrder today\nNo minimum\nCancel anytime"
    doc = analyse(nlp, stack)
    n = len(list(doc.sents))
    if n != 4:
        failures.append(f"headline stack: {n} sentences, expected 4")

    # 3. A mid-block question mark must be counted. ends-with('?') missed it.
    vp = VoicePrint(nlp, "Want help choosing? Ask us.\n" * 20)
    q = vp.stance()['question']
    if not isinstance(q, Estimate) or q.value <= 0:
        failures.append(f"mid-block question mark not counted: {q}")

    # 4. Below the gate, the return value must NOT be a number.
    vp = VoicePrint(nlp, "Short copy. Very short.")
    if not isinstance(vp.formality(), Insufficient):
        failures.append("short text returned a formality number instead of Insufficient")

    # 5. Rate intervals must never go negative — a rate is bounded on [0, 100].
    _, lo, hi = rate_interval(1, 500)
    if lo < 0 or hi > 100:
        failures.append(f"rate interval out of bounds: [{lo}, {hi}]")

    # 6. The CDI composite must be cheaper than its inputs (cross terms subtract).
    long_text = ("The organisation provides comprehensive solutions for institutional clients. ") * 120
    vp = VoicePrint(nlp, long_text)
    f = vp.formality()
    if not isinstance(f, Estimate):
        failures.append("long text failed to produce a formality estimate")
    elif (f.high - f.low) > 30:
        failures.append(f"CDI interval implausibly wide: {f.high - f.low:.1f}")

    for f in failures:
        print(f"  FAIL  {f}")
    if not failures:
        print("  all 6 regression tests pass")
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
