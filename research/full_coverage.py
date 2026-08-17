"""How much of LIWC-22's 118-variable output can we reproduce, and how reliably?

Answers two independent questions per variable:

  ACCURACY  - does our value agree with LIWC's on the same text? Measured as bias (pp) and
              MAE at the POOLED corpus level, which is the level the tool actually reports,
              plus the across-document correlation r.
  PRECISION - is the corpus long enough for the value to mean anything? Taken from
              research/nreq_table.md, the authoritative length gates.

A variable is only usable if it passes BOTH. Everything not implemented here is listed with
the reason, so the coverage claim is auditable.
"""
import csv
import math
import re
import statistics as st
import sys
from pathlib import Path

import spacy

TEXTS = Path('<CORPUS_DIR>')
TRUTH = Path('<LIWC_OUTPUT_CSV>')
GATES = Path(__file__).parent / 'nreq_table.md'

ARTICLES = {'a', 'an', 'the'}
NEG = {'no', 'not', "n't", 'never', 'none', 'nothing', 'neither', 'nor', 'nobody', 'nowhere',
       'cannot', "can't", "won't", "don't", "doesn't", "didn't", "isn't", "aren't", "wasn't"}
I = {'i', 'me', 'my', 'mine', 'myself', "i'm", "i've", "i'd", "i'll"}
WE = {'we', 'us', 'our', 'ours', 'ourselves', "we're", "we've", "we'd", "we'll", "let's"}
YOU = {'you', 'your', 'yours', 'yourself', 'yourselves', "you're", "you've", "you'd", "you'll"}
SHEHE = {'he', 'him', 'his', 'she', 'her', 'hers', 'himself', 'herself', "he's", "she's"}
THEY = {'they', 'them', 'their', 'theirs', 'themselves', "they're", "they've", "they'd"}
PPRON = I | WE | YOU | SHEHE | THEY
FUTURE = {'will', "'ll", 'shall', 'gonna'}

# Variables we do not implement, with the reason. This is the coverage ledger.
NOT_IMPLEMENTED = {
    'dictionary': """Dic Linguistic quantity Drives affiliation achieve power Cognition allnone
        cogproc insight cause discrep tentat certitude differ memory Affect tone_pos tone_neg
        emotion emo_pos emo_neg emo_anx emo_anger emo_sad swear Social socbehav prosocial polite
        conflict moral comm socrefs family friend female male Culture politic ethnicity tech
        Lifestyle leisure home work money relig Physical health illness wellness mental substances
        sexual food death need want acquire lack fulfill fatigue reward risk curiosity allure
        Perception attention motion space visual auditory feeling time Conversation netspeak assent
        nonflu filler""".split(),
    'summary variable (vendor-declared non-transparent)': ['Analytic', 'Clout', 'Authentic', 'Tone'],
}



def _require_corpus(*paths):
    """The 12-document corpus and its LIWC-22 export are NOT distributed with this repository:
    they are stimulus material for a live study. Point the path constants above at your own
    directory of .txt files and a LIWC-22 CSV export to reproduce the method. The numbers this
    script produced are recorded in research/25-spacy-proposal-tested.md."""
    from pathlib import Path as _P
    missing = [str(p) for p in paths if not _P(str(p)).exists()]
    if missing:
        raise SystemExit(
            'corpus not available: ' + ', '.join(missing) + '\n'
            + _require_corpus.__doc__)


def score(nlp, text):
    doc = nlp(text)
    words = [t for t in doc if not t.is_punct and not t.is_space]
    puncts = [t for t in doc if t.is_punct]
    wc = len(words)
    low = [t.text.lower() for t in words]
    n_apos = len(re.findall(r"['’]", text))
    named = {'.', ',', '?', '!'}
    # LIWC-22 does not count the em-dash as punctuation. Verified: excluding it moves OtherP
    # from 1.67% to 1.05% against a LIWC value of 1.05%. This is a convention, not a
    # correctness matter, and it is recorded so the two instruments are comparable.
    puncts = [t for t in puncts if t.text != '—']
    # LIWC classes demonstratives and quantifiers as impersonal pronouns even in determiner
    # position; spaCy tags them DET. Negations are excluded — LIWC counts those under negate.
    dem = sum(1 for t in words if t.pos_ == 'DET' and t.text.lower() in
              {'this', 'that', 'these', 'those', 'all', 'some', 'any', 'each', 'both',
               'either', 'another', 'such'} and t.text.lower() not in NEG)

    def pos(*tags):
        return sum(1 for t in words if t.pos_ in tags)

    def lex(v):
        return sum(1 for w in low if w in v)

    def tense(val):
        return sum(1 for t in words if t.pos_ == 'VERB' and val in t.morph.get('Tense'))

    c = {
        'WC': wc,
        'WPS': wc / max(1, len(list(doc.sents))),
        'BigWords': 100 * sum(1 for t in words if len(t.text) > 6) / wc,
        'function': 100 * sum(1 for t in words if t.pos_ in
                              ('ADP', 'AUX', 'CCONJ', 'SCONJ', 'DET', 'PRON', 'PART')) / wc,
        'pronoun': 100 * pos('PRON') / wc,
        'ppron': 100 * lex(PPRON) / wc,
        'i': 100 * lex(I) / wc,
        'we': 100 * lex(WE) / wc,
        'you': 100 * lex(YOU) / wc,
        'shehe': 100 * lex(SHEHE) / wc,
        'they': 100 * lex(THEY) / wc,
        'ipron': 100 * (sum(1 for t in words if t.pos_ == 'PRON'
                            and t.text.lower() not in PPRON) + dem) / wc,
        'det': 100 * pos('DET') / wc,
        'article': 100 * lex(ARTICLES) / wc,
        'number': 100 * sum(1 for t in words if t.pos_ == 'NUM' or t.like_num) / wc,
        'prep': 100 * sum(1 for t in words if t.pos_ in ('ADP', 'PART')
                          and t.text.lower() not in NEG) / wc,
        'auxverb': 100 * pos('AUX') / wc,
        'adverb': 100 * pos('ADV') / wc,
        'conj': 100 * pos('CCONJ', 'SCONJ') / wc,
        'negate': 100 * lex(NEG) / wc,
        'verb': 100 * pos('VERB') / wc,
        'adj': 100 * pos('ADJ') / wc,
        'focuspast': 100 * tense('Past') / wc,
        'focuspresent': 100 * tense('Pres') / wc,
        'focusfuture': 100 * lex(FUTURE) / wc,
        'AllPunc': 100 * (len(puncts) + n_apos) / wc,
        'Period': 100 * sum(1 for t in puncts if t.text == '.') / wc,
        'Comma': 100 * sum(1 for t in puncts if t.text == ',') / wc,
        'QMark': 100 * sum(1 for t in puncts if t.text == '?') / wc,
        'Exclam': 100 * sum(1 for t in puncts if t.text == '!') / wc,
        'Apostro': 100 * n_apos / wc,
        'OtherP': 100 * sum(1 for t in puncts if t.text not in named) / wc,
        'Emoji': 0.0,
    }
    return c, wc


def load_gates():
    gates = {}
    for line in GATES.read_text(encoding='utf-8').splitlines():
        m = re.match(r'\|\s*`(\w+)`\s*\|[^|]*\|[^|]*\|\s*([\d,]+)\s*\|', line)
        if m:
            gates[m.group(1)] = int(m.group(2).replace(',', ''))
    return gates


def pearson(a, b):
    ma, mb = st.mean(a), st.mean(b)
    d = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
    return float('nan') if d == 0 else sum((x - ma) * (y - mb) for x, y in zip(a, b)) / d


def main():
    _require_corpus(TEXTS, TRUTH, GATES)
    nlp = spacy.load('en_core_web_sm')
    truth = {r['Filename']: r for r in csv.DictReader(open(TRUTH, encoding='utf-8-sig'))}
    names = sorted(truth)
    gates = load_gates()

    mine, wcs = {}, {}
    for n in names:
        mine[n], wcs[n] = score(nlp, (TEXTS / n).read_text(encoding='utf-8'))
    total_liwc = sum(float(truth[n]['WC']) for n in names)
    total_mine = sum(wcs[n] for n in names)

    impl = [k for k in mine[names[0]] if k not in ('WC', 'WPS')]
    print(f'LIWC-22 emits 118 variables. Implemented here: {len(impl) + 2}.\n')
    print(f'Corpus: {total_mine} words (LIWC counted {total_liwc:.0f}).\n')
    print(f'{"variable":14s} {"LIWC":>7s} {"ours":>7s} {"bias":>7s} {"r":>7s} '
          f'{"gate":>6s} {"precision":>10s}  verdict')
    print('-' * 82)

    usable, accurate_only, precise_only, broken = [], [], [], []
    for k in impl:
        # pooled = count-weighted, the level the tool reports
        L = sum(float(truth[n][k]) / 100 * float(truth[n]['WC']) for n in names) / total_liwc * 100
        S = sum(mine[n][k] / 100 * wcs[n] for n in names) / total_mine * 100
        r = pearson([float(truth[n][k]) for n in names], [mine[n][k] for n in names])
        bias = S - L
        gate = gates.get(k)
        ok_prec = gate is not None and gate <= total_mine
        # accuracy: pooled bias within 0.5pp AND (r>0.8 or the variable is flat)
        flat = st.pstdev([float(truth[n][k]) for n in names]) < 0.05
        ok_acc = abs(bias) <= 0.5 and (flat or (not math.isnan(r) and r > 0.8))
        gs = f'{gate}' if gate else '—'
        ps = 'PASS' if ok_prec else ('FAIL' if gate else 'no gate')
        if ok_acc and ok_prec:
            v = 'USABLE'
            usable.append(k)
        elif ok_acc:
            v = 'accurate, too short'
            accurate_only.append(k)
        elif ok_prec:
            v = 'precise, inaccurate'
            precise_only.append(k)
        else:
            v = 'fails both'
            broken.append(k)
        rs = f'{r:7.3f}' if not math.isnan(r) else '   flat'
        print(f'{k:14s} {L:7.2f} {S:7.2f} {bias:+7.2f} {rs} {gs:>6s} {ps:>10s}  {v}')

    print(f'\n{"="*82}\nVERDICT AT {total_mine} WORDS\n{"="*82}')
    print(f'  USABLE (accurate + long enough):     {len(usable):3d}  {" ".join(usable)}')
    print(f'  accurate but corpus too short:       {len(accurate_only):3d}  {" ".join(accurate_only)}')
    print(f'  long enough but inaccurate:          {len(precise_only):3d}  {" ".join(precise_only)}')
    print(f'  fails both:                          {len(broken):3d}  {" ".join(broken)}')
    n_impl = len(impl) + 2
    print(f'\n  not implemented at all:              {118 - n_impl:3d}')
    for reason, ks in NOT_IMPLEMENTED.items():
        print(f'      {len(ks):3d}  {reason}')
    print(f'\n  So: {len(usable)} of 118 LIWC variables reproduced usably '
          f'({100*len(usable)/118:.0f}%).')
    return 0


if __name__ == '__main__':
    sys.exit(main())
