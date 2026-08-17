# Expansion Plan — Capturing Brand Language Style More Completely

Date: 2026-08-05. Synthesised from six research streams (`research/_expand-biber.md`,
`_expand-metadiscourse.md`, `_expand-syntax.md`, `_expand-infotheory.md`, `_expand-distance.md`,
`_expand-stats.md`) plus an independent cross-stream redundancy audit.

Evidence tags used throughout, carried over from the research notes: **STATED** (a primary source
says it and someone opened the source), **MEASURED** (computed on real text by us),
**[INFERENCE]** (our reasoning, no source claimed), **UNKNOWN** (not verified — do not ship a
number for it).

Constraints this plan is written inside: LIWC-free, licence-clean, deterministic and version-frozen,
**no provider API in the scoring path**, nothing distributional below ~336 words, ~25,000 words per
brand per channel for between-brand comparison, and effective dimensionality of the reference
variable set is only ~6.75 so more features is not automatically better.

> **RULE CORRECTED 2026-08-06.** This previously read "no large language model in the scoring path",
> which was imprecise and inconsistent with what we already do. Our justification was always
> *provider-side* drift — unannounced model updates, silent endpoint changes, MoE routing
> nondeterminism — and every one of those is a property of a hosted API, not of neural computation.
> We already ship `en_core_web_sm`, a neural tagger and parser, and our formality index depends on its
> POS tags. I also measured pinned local transformer inference on this machine: **bit-identical across
> 5 repeated runs and across thread counts 1/2/4/8**, with batch size perturbing logits by only
> 7.6e-06 — invisible at 4 decimal places. See
> [`research/24-huggingface-measured.md`](research/24-huggingface-measured.md) §2.
>
> The defensible rule is: **no provider API in the scoring path; local weights permitted if pinned by
> SHA with fixed batch size and recorded library versions.** Determinism is not the reason to refuse
> HuggingFace models — licence, redundancy and construct mismatch are, and on the evidence they refuse
> three of the four obvious candidates anyway.

**The one-line summary.** Of nine tier-1 recommendations, only two add a linguistic measurement.
The other seven correct how we combine, interval, test and report what we already have. Given an
effective dimensionality of 6.75 spread across roughly thirty features, that is the correct shape
for this round: the instrument's largest defects are arithmetic and rhetorical, not
a shortage of features.

---

## 1. The honest starting point

### 1.1 What the current set actually covers

Reduced to its constructs rather than its feature count, the shipped instrument measures four
things and nothing else:

1. **One composition axis** — formality, via the Categorical-Dynamic Index and the eight
   closed-class rates that feed it, plus the pronoun profile and tense focus as further
   correlated members of the same family. This is measured well and defended well.
2. **Surface orthography** — seven punctuation rates, word-length and sentence-length
   distributions, contraction detection. Cheapest and, per Grieve's ranking, the strongest
   discriminators we own.
3. **Five parse-derived structural rates** — passive, imperative, modal (`tag_ == MD`), question,
   verbless-fragment.
4. **Three lexical scales** — concreteness (MRC), valence (LabMT and VADER), lexical
   diversity (MATTR-50, MTLD), plus seven readability indices.

Every one of these features is (a) a *count-based composition* of the text — a bag of categories
normalised by a denominator — and (b) an *absolute property of the text considered*,
computable without reference to any other document.

### 1.2 The dimensions we miss — specifically

**Narrativity. We cannot answer "does this brand narrate or assert?" at all.** We ship
`focuspast` and `shehe` as uninterpreted raw rates. MEASURED on the published
117-variable x 16-register norm matrix: a past-tense-plus-third-person composite correlates
**r = +0.0722** with our CDI, `focuspast` alone **r = 0.092**, `shehe` alone **r = 0.0435**. So
this is genuinely orthogonal variance that we already collect and throw away by never
combining it into a reportable axis. Founder stories, case studies and testimonials versus spec
sheets and CTAs is a distinction brand teams make constantly and we are silent on it.

**Epistemic stance. Our only hedging detector is `tag_ == MD`, and that sees at most 7% of the
inventory.** MEASURED against a 449-item categorised stance list: of 155 hedge items 11 are
modals (93% non-modal); of 216 booster items 3 are modals (99% non-modal); of 66 attitude-marker
items 3 are modals. The devices we cannot see at all are approximators (*approximately, roughly,
around, about twenty*), epistemic adverbs and adjectives (*perhaps, possibly, apparently,
presumably, plausible, unclear*), evidential lexical verbs (*seem, appear, suggest, indicate, tend
to, estimate, suspect* — the largest single sub-category at 65 items), multiword hedging phrases
(*in general, in most cases, on the whole*), and the whole booster side (*clearly, obviously,
undoubtedly, demonstrably, demonstrate, establish, prove*). This is the single largest coverage
gap found anywhere in the six streams, and "be confident, not tentative" is the most
common instruction in real brand guidelines that touches this family.

**Adjectives. Nothing in the shipped set counts them.** Our closed-class rates cover articles,
prepositions, auxiliaries, conjunctions, adverbs, negations and pronouns. Adjectives are
open-class and simply absent — no attributive density, no predicative density, no premodifier
composition. MEASURED, attributive-adjective (`amod`) density correlates **r = +0.061** with mean
sentence length and **r = -0.193** with a formality proxy: it is the least redundant single
measure in the entire syntax probe, and it is a structural hole rather than a marginal addition.

**Noun-phrase internal structure, and the phrasal-versus-clausal axis.** STATED, Biber, Gray &
Poonpon 2011 (doi:10.5054/tq.2011.244483, 780 citations, abstract verified): academic writing is
marked by "complex noun phrase constituents (rather than clause constituents) and complex phrases
(rather than clauses)". We measure clause-level length (the sentence-length distribution) and
nothing about how the noun phrase itself is built. MEASURED, and this is the load-bearing number:
pre- and post-modifier load per noun correlate **r = -0.48** with mean sentence length —
*negative*. They trade off against sentence length rather than tracking it, so our sentence-length
distribution is not a proxy for them, it is their complement.

**Prepositional function. We are destroying signal we already pay 4,732 words to
collect.** MEASURED over 47 x 1,200-word chunks: noun-attached and verb-attached prepositions
correlate **r = -0.34** with each other, and the pooled rate we ship correlates only **0.40** with
its own noun-attached half. Averaging anti-correlated sub-populations is variance
cancellation — precisely the mechanism the project already documented in reverse when it found the
CDI is *cheaper* than its own inputs because "the multinomial cross terms subtract when weights
have opposite signs". Here the same mechanism is working against us.

**Engagement beyond pronoun and mood.** We ship second-person rate, imperative rate and question
rate. Those are three of the five engagement devices in Hyland's taxonomy (Hyland 2005,
doi:10.1177/1461445605050365). The two we lack are appeals to shared knowledge and personal
asides. MEASURED, personal asides (parenthetical and em-dash interruptive spans) correlate
**r = -0.093** with `you`, **+0.050** with imperative, **-0.046** with question, and — closing the
one redundancy check the researcher flagged as possibly fatal — **-0.071** with raw
parenthesis-token rate and **-0.106** with raw dash-token rate. It is not a punctuation-count
proxy, and we do not ship parenthesis or dash as separate rates anyway (shipped punctuation is
AllPunc, Period, Comma, QMark, Exclam, Apostro, OtherP).

**Sequence, as distinct from composition.** Every shipped feature is order-invariant. Nothing
measures the *order* in which categories occur. This is a genuine structural gap; §4 explains why
we are nonetheless not filling it this round.

**Centroid-relative measurement.** Every shipped feature is an absolute property of the text.
Nothing measures deviation from a brand's own centroid, in either kind or degree. The product's
core question — "how far off-voice is this copy, and in which direction?" — has no corresponding
measurement today.

### 1.3 The statistical gaps, which are larger than the linguistic ones

- **No valid multivariate significance test for a style difference.** Hotelling's `T^2`
  (doi:10.1214/aoms/1177732979) needs `n > p` and multivariate normality; both are false for us
  given ~30 features, effective dimensionality 6.75, and documented skew and zero-inflation.
- **Wrong effect size.** Cohen's d on transformed, zero-inflated, heavily-tied rates is
  uninterpretable ("0.4 standard deviations on the logit scale" is not communicable) and
  requires an arbitrary offset to handle the zeros.
- **No reliability statement.** The ≥25-document gate is unsourced and unenforced. We have never
  measured a single intraclass correlation on our own corpus.
- **Intervals computed with the wrong resampling unit.** `K = 1.26` was derived from a
  fixed-100-word single-document design and is the correct correction for *per-document*
  intervals only. It must not be stacked on the brand-level `s_doc / sqrt(K_docs)` rule.
- **Error control claimed but not held.** Yekutieli hierarchical BH (doi:10.1198/016214507000001373)
  states its precondition in its own abstract as "a tree of **disjoint** subfamilies". Ours are not
  disjoint: `all_punctuation_rate` contains `exclamation_rate`, and the CDI is a deterministic
  function of eight rates we also report individually. And its universal bound is
  **2 x 1.44 x q**, i.e. ~0.144 at q = .05, not .05.
- **No way to separate instrument drift from brand drift.** We already know tokenization moved
  `BigWords` by 13.97 points. The first spaCy model bump silently invalidates every drift chart we
  ship.
- **A 0-100 score with a known degeneracy.** `09-completeness-critique.md` already measured that
  SD-scaling degenerates on near-zero-variance variables (NYT `Apostro` mean 0.00, SD 0.04,
  producing swing values of 1540.12 and 348.55). Any z-based 0-100 score inherits that defect
  exactly.

---

## 2. New measurement perspectives

### 2.1 Tier 1 — ship next

Only two of the nine tier-1 items are measurements. Both are unusually cheap because neither adds
a lexicon and neither adds a length gate.

---

#### 2.1.1 Prepositional attachment share (noun- versus verb-attached)

**What it captures.** Whether a brand builds meaning by hanging prepositional phrases off nouns
(*the platform for growing teams*, phrasal post-modification) or off verbs (*we built it for
growing teams*, clausal modification). This is Biber's phrasal-versus-clausal distinction
operationalised directly: a noun-attached preposition *is* the phrasal post-modifier.

**Exact computation.**

```python
prep_noun = [t for t in doc if t.dep_ == "prep" and t.head.pos_ in ("NOUN","PROPN")]
prep_verb = [t for t in doc if t.dep_ == "prep" and t.head.pos_ in ("VERB","AUX")]
noun_attach_share = len(prep_noun) / (len(prep_noun) + len(prep_verb))
```

Report the share **alongside** the existing pooled `prep` rate, never instead of it. The share is
a ratio of a partition, so it is length-normalised by construction and immune to the
quantization-floor argument in a way rates are not.

**Minimum text length.** ~950 words (~50 sentences) for 10% relative standard error,
bootstrap-MEASURED: 39.5% at 5 sentences, 23.6% at 10, 16.1% at 20, 11.3% at 40, 8.0% at 80,
4.3% at 160. Gate on **effective sentence count after block-segmentation**, not on word count —
a 400-word text with 4 long sentences supports no sentence-level measure while a 400-word text
with 40 short sentences supports several. Additionally refuse when the `NOUN` count is low rather
than when the word count is low.

**Licence.** None required. spaCy MIT, `en_core_web_sm` 3.8.0 MIT (VERIFIED by reading
`nlp.meta['license']` locally). No lexicon, no new dependency. Biber, Gray & Poonpon 2011
(doi:10.5054/tq.2011.244483) is cited for the construct only.

**Why it is independent of what we ship.** It is not a new number at all — it repairs one we
already emit. MEASURED: the two components correlate **r = -0.34** with each other, so the pooled
rate we ship (N_req 4,732) correlates only **0.40** with its own noun-attached half. Against the
other new syntax candidates on 63 x 654-word windows: **r = -0.284** versus `amod`, **-0.254**
versus `post_per_noun`, **+0.168** versus `P(dd<=2)`. This is the cleanest independence profile in
the whole submission.

**The caveat that must not be lost.** The headline discriminating-power figure — MEASURED on
matched register samples, pooled rate differs 25% relative while the attachment share differs 100%
relative, a 4x improvement — rests on **n = 2 hand-written samples**. That is not evidence. Redo
the register test on real brand copy before shipping. The redundancy argument for splitting stands
regardless of how that test comes out, because averaging anti-correlated components is a
defect whether or not the components discriminate; but the "4x" claim may not survive and must not
appear in any customer-facing document until it does.

---

#### 2.1.2 Narrativity axis (Biber Dimension 2, two-feature form)

**What it captures.** Whether the brand narrates (past-tense, third-person, event-reporting copy)
or asserts (present-tense, impersonal, descriptive copy).

**Provenance.** Biber 1988, *Variation across Speech and Writing*, doi:10.1017/CBO9780511621024
(Crossref-verified, 5,175 citations). Dimension 2 "Narrative versus Non-Narrative Concerns", with
published salient loadings at |L| >= 0.35, printed from `biber_loadings.csv` (66 features x 7
factors, shipped inside pybiber 0.3.1, MIT):

- POSITIVE: past tense **+0.895**, third-person pronouns **+0.727**, perfect aspect +0.480,
  public verbs +0.431, synthetic negation +0.402, present participial clauses +0.392
- NEGATIVE: present tense **-0.467**, attributive adjectives **-0.412**

**Exact computation — the projection pattern, reconciled across three independent
implementations.** The widely repeated claim that Biber sums *loading-weighted* z-scores is
**wrong**, and this matters. VERIFIED in `mda.biber` 1.0.1 (CRAN, MIT + file LICENSE),
`R/mda_functions.R`:

```r
m_z <- data.frame(scale(m_trim, center = TRUE, scale = TRUE))
pos <- row.names(f_loadings)[f_loadings[, i] >=  threshold]
neg <- row.names(f_loadings)[f_loadings[, i] <= -threshold]
dim_score <- rowSums(m_z[pos]) - rowSums(m_z[neg])
```

VERIFIED identically in pybiber's `biber_analyzer.mda_biber()` and in MAT's `calc_dimensions.pl`,
where D2 appears verbatim as:

```perl
$dimension{"2"} = VBD_z + TPP3_z + PEAS_z + PUBV_z + SYNE_z + PRESP_z;
```

The loadings select which features enter and with which sign; the summation is **unit-weighted**.
The general procedure, in full:

```
For feature j in document d:
  rate[j,d] = count[j,d] / tokens[d] * 100        # per 100 words, to match Biber's norms
  z[j,d]    = (rate[j,d] - mu[j]) / sigma[j]      # mu, sigma from the norm table
Dimension_k(d) = SUM_{j in Pos_k} z[j,d]  -  SUM_{j in Neg_k} z[j,d]
```

**The shippable form.** Full D2 is bounded by its rarest input: present participial clauses have a
normative mean of **0.10 per 100 words**, i.e. an expected count of **1 per 1,000 words**, and a
dimension built from such features is Poisson-noise-dominated at any length we plausibly
have. So ship the two-feature reduction:

```
narrativity(d) = z(focuspast) + z(shehe)
```

MEASURED: this correlates **r = 0.9280** and **0.9199** with the fuller six-plus-two-feature proxy,
and **r = +0.0722** with our CDI. Use **fixed published mu and sigma** from the reference norm
table already in the instrument for anchoring, never the sample's own mean and standard deviation.

**Minimum text length.** **1,877 words** — the gate of its most expensive already-shipped
input (`focuspast`); `shehe` is 786. **No new gate is introduced.** The full eight-feature form is
corpus-level only.

**Licence.** Clean. Loading matrix from pybiber 0.3.1 (MIT, repo LICENSE read); scoring procedure
from `mda.biber` 1.0.1 (CRAN MIT, tarball read); norms cross-checked against MAT (GPL-3.0) but only
the numbers are needed, never MAT's code. Both inputs are already computed in our stack.

**Two operational warnings, both VERIFIED.**
1. **Unit mismatch.** MAT's normative means are **per 100 words** (`NN` = 18.05, `PIN` = 11.05,
   `VPRT` = 7.77 are only interpretable per 100). pybiber normalises **per 1,000 tokens**. These
   are a factor of ten apart and TTR and mean word length are excluded from normalisation in both.
   Mixing MAT's norms with pybiber's counts without rescaling would corrupt every z-score.
2. **pybiber LICENSE hygiene defect.** Its `LICENSE` is 162 lines: a correct MIT block followed by
   fragments of the Apache-2.0 text (3 occurrences of "Apache", including clauses 2-9 and the "How
   to apply" appendix). PyPI metadata reproduces the same mixed blob; `pyproject` and README both
   say MIT. [INFERENCE] this is sloppiness, not dual-licensing, and MIT is certainly the
   intent — but it is exactly the ambiguity that fails a legal review. Pin the version, archive the
   LICENSE relied on, file an upstream issue, and flag to LegalPrecedent even though we take only
   numbers.

**Why it is independent.** MEASURED r = +0.0722 with the CDI, component-wise 0.092 and 0.0435.
Genuinely orthogonal to formality. This is the cheapest possible dimension gain in the whole
submission: it adds **no new feature** and **no new gate**, only a published, factor-analytically
derived justification for combining two features we already compute into one interpretable axis.

**How it must be reported, and this is a hard constraint.** As **descriptive placement against
historical anchors only**, never as a claim about marketing register. The 1988 solution was derived
from LOB and London-Lund — 1960s-70s British and American speech and published writing. Biber &
Egbert (2018, *Register Variation Online*, doi:10.1017/9781316388228) re-derived a **different**
factor solution for web text rather than reusing 1988's, which is evidence from the framework's own
author that 1988 does not transport. Marketing web copy is outside the 1988 space on every axis
that matters: block structure, verbless fragments, imperatives, no narrative.

**Also VERIFIED, worth knowing.** Three explicit rules reproduce **all six** of MAT's independently
hard-coded dimension formulas from the loading matrix, with zero discrepancies across all twelve
positive and negative feature sets: (1) keep a feature only if |loading| >= 0.35; (2) assign each
feature to exactly one dimension, the one where |loading| is largest across factors 1-6, which is
what makes the sets disjoint; (3) drop features whose Biber normative mean is < 0.10 per 100 words.
The cut is tight — lowest-frequency *kept* feature is 0.10, highest *excluded* is 0.08. MAT's own
inline comment says "features with mean higher than 1", and that comment is **wrong about its own
code** (tested: it fails on 6/6 dimensions). Two independently authored artefacts in different
languages under different licences reconciling exactly under three simple rules is good evidence
the loading matrix faithfully reproduces Biber's published appendix, even though nobody opened the
1988 book. Factor 7 has **no** features at |L| >= 0.35 — anyone reporting a "Dimension 7" from this
matrix at the conventional threshold is reporting a vector of zeros.

---

### 2.2 Tier 2 — the promotion queue, in ranked order

Each of these has a real construct, MEASURED independence, and a clean licence. Each is held back
by a *named, bounded* validation task rather than by a research programme. All five correlation
sets below were MEASURED on academic and technical PDF prose — the only corpus available locally —
**not on brand copy**. That caveat applies to the entire block and is the largest
outstanding risk in it.

---

#### 2.2.1 Personal-aside rate (parenthetical and em-dash interruptive spans)

**What it captures.** Interruptive commentary addressed to the reader — one of Hyland's
five engagement devices (Hyland 2005, doi:10.1177/1461445605050365), and the only one of the two
we lack that is densely enough observed to be usable.

**Exact computation.** Count bounded interruptive spans, not punctuation marks: a parenthetical
span `( ... )` or an em-dash-delimited interruption, each of substantive length (the probe used
>= 10 characters), as a rate per 1,000 words. Computed from punctuation and character offsets
alone.

**Minimum text length.** MEASURED as the cheapest new candidate by base rate: mean **1.089%**,
standard deviation **0.800%**, only **13.6% zeros** at 400 words. But `N_req` is **UNKNOWN** — the
distribution is span-based, not token-binomial, so the project's `N_req = K^2 p(1-p)/(signal/300)^2`
formula does not apply and a bootstrap `N_req` must be derived before shipping.

**Licence.** None whatsoever. Punctuation and character offsets, pure spaCy and regex. No lexicon,
no external resource. The cleanest item in the entire submission.

**Why it is independent.** MEASURED versus everything plausibly redundant: **r = -0.093** versus
`you`, **+0.050** versus imperative, **-0.046** versus question, **-0.071** versus raw
parenthesis-token rate, **-0.106** versus raw dash-token rate. Redundancy closed on every axis.

**Validation needed — two small tasks, then promote.** (1) A sensitivity analysis on the arbitrary
>= 10-character threshold. (2) A bootstrap `N_req`. Neither is research; do both and this
becomes tier 1. It is the only genuinely new engagement device worth having.

**Discriminating power is UNPUBLISHED.** Hyland identifies asides *functionally*; the
punctuation-structural operationalisation is ours. There is no published discriminating power for
it. That is the whole reason it is not already tier 1.

---

#### 2.2.2 Certainty contrast (booster rate minus hedge rate)

**What it captures.** Whether the brand asserts or qualifies. This maps onto the most
common brand-guideline instruction in this family — "be confident, not tentative" — at our
second-cheapest length gate.

**Exact computation.**

```
certainty_contrast = booster_rate_per_1000w  -  hedge_rate_per_1000w
```

Both components matched on lemma plus part-of-speech from a closed categorised list. Boosters
require a `VERB` constraint for the factive verbs and no constraint for the certainty adverbs;
hedges require the guards in §2.2.3.

**Minimum text length.** MEASURED **~649 words** using the within-corpus standard deviation on
400-word chunks — dramatically the cheapest in this family, and by the same mechanism our
CDI already exploits (654 words, cheaper than any of its eight inputs). Differencing two positively
correlated rates (MEASURED hedge-booster r = 0.251) makes the cross-terms subtract, so the standard
deviation rises to **1.021%** while the base rate falls to **0.476%**.

**Licence.** **CC BY 4.0, double-verified from two independent machine-readable sources.** The
categorised 449-item list is published in the figshare deposit
**doi:10.6084/m9.figshare.13720711.v2** attached to Shen & Tao 2021, "Stance markers in English
medical research articles and newspaper opinion articles", *PLOS ONE* 16(3):e0247981,
**doi:10.1371/journal.pone.0247981**. The figshare API returns
`{"value": 1, "name": "CC BY 4.0", "url": "https://creativecommons.org/licenses/by/4.0/"}`;
Crossref returns `http://creativecommons.org/licenses/by/4.0/` for the version of record, start
2021-03-08. Attribution to Shen & Tao 2021 is required, with onward citation of Hyland 2005.

**Residual licence risk, low but non-zero.** Hyland's own lists are not redistributable (Bloomsbury
book, chapters under doi:10.5040/9781350063617.*; a GitHub search for open Hyland metadiscourse
lists returned **zero** results across three query formulations). The CC BY here is the
*compilers'* grant over *their own compilation*, which the paper STATES was built from Hyland,
Biber, Holmes and Peacock with matches "manually verified" at Cohen's kappa "over 0.8". It is
**UNKNOWN** whether Bloomsbury would regard the compilation as a derivative of Hyland's list.
That is a legal question, not a research question: route to LegalPrecedent, do not adopt silently.
MIT alternates exist for parts (pybiber's Biber lists; ConvoKit `politeness_local`, which was
grepped and confirmed **not** to import the unverified Liu opinion lexicon).

**Why it is independent.** MEASURED, and this is the best-behaved member of the stance family on
every shipped comparison: **r = +0.217** versus CDI, **-0.370** versus `modal(MD)`, **+0.011**
versus mean sentence length. The near-zero sentence-length coupling is the load-bearing number,
because covert sentence-length dependence is what most style indices actually measure.

**Validation needed.** (1) The **contrast operation itself is our construction** by analogy with
our CDI, not a published index, so it carries **zero published discriminating power** and needs
validation against human ratings before it ships. The *component rates* are published in both
directions (§2.2.3). (2) Resolve the five MEASURED cross-category duplicates — *essentially*
(hedge + booster), *expected* (hedge + attitude), *must*, *remarkable*, *remarkably* (booster +
attitude) — by a documented precedence rule first, or the categories will not sum sensibly.

---

#### 2.2.3 Epistemic hedge rate (non-modal)

**What it captures.** Jointly the whole hedging inventory our `tag_ == MD` detector cannot see:
approximators, epistemic adverbs and adjectives, evidential lexical verbs, and multiword hedging
phrases.

**Exact computation.** Rate per 1,000 words of lemma-plus-part-of-speech matches against the
CC BY hedge list, with three required guards, all of which the project's own `stance_lexicon.py`
already flags:
- **Part-of-speech disambiguation for approximators.** *about* is a preposition in "a book about
  design" and an approximator in "about twenty pounds". Require a following `NUM`, or a
  `quantmod`/`advmod` dependency into a numeric or quantified head.
- **`VERB` constraint for the epistemic lexical verbs.** *doubt* the noun is not *doubt* the verb.
- **Longest-match-first n-gram matching** for the multiword phrases (*in general*, *in most
  cases*, *to my knowledge*, *on the whole*, *sort of*, *kind of*, *more or less*).

**Minimum text length, and an honest ceiling.** MEASURED **~2,223 words** for a reportable
per-brand rate using the within-corpus standard deviation of **0.973%**. The between-register
variant of the same calculation gives **5,245** (using |diff|) or **20,982** (using |diff|/2 as a
conservative spread stand-in) — that construction is ours, not the paper's. Zero-rate is only
**4.5%** at 400 words, so it is densely observed. **But split-half reliability plateaus at
Spearman-Brown ~0.70 by 500 words and never reaches 0.8**:

| words | r halves | Spearman-Brown |
|---|---|---|
| 100 | 0.343 | 0.511 |
| 200 | 0.473 | 0.642 |
| 336 | 0.355 | 0.524 |
| 500 | 0.586 | 0.739 |
| 1,000 | 0.534 | 0.696 |
| 2,000 | 0.536 | 0.698 |

(The non-monotonicity at 336 is resampling noise across heterogeneous documents, not a real dip.)
Practical read: reportable per **brand corpus** (>= 5,000 words), reportable **with caution** at
500-1,000 words, and **must not be reported for a single short asset**.

**Licence.** CC BY 4.0, double-verified as in §2.2.2, with the same Bloomsbury-derivative caveat.

**Published discriminating power.** STATED, Shen & Tao 2021: hedges **20.25** per 1,000 words in
newspaper opinion columns (189,270 tokens) versus **13.53** in medical research articles (187,043
tokens), i.e. **1.5x**, direction OC > RA. Note carefully: the reported chi-squared of
**255.56** reaches p < 0.0001 on ~190k-token corpora for trivially small effects, so **the 1.5x
effect size is the evidence and the p-value is noise**. And this is an academic-versus-
journalistic contrast, not brand copy.

**Why it is independent.** MEASURED **r = 0.586** versus `modal(MD)`, **-0.436** versus CDI,
**+0.135** versus mean sentence length. Nothing near the 0.8 disqualifying line, and far from the
Heylighen-Dewaele F-score's 0.984. The 0.586 against `modal(MD)` is expected and benign —
11 of 155 items *are* modals — and is the point: it shares a small overlap with a
shipped feature while covering the 93% that feature misses.

**Validation needed, and it is a product decision not a research one.** Ships only if the **0.70
reliability ceiling is acceptable for a reported number**. Someone with product authority must
answer that; no further measurement will move it.

---

#### 2.2.4 Attributive adjective density (`amod`)

**What it captures.** How heavily the brand premodifies its nouns with adjectives. Fills a
structural hole: nothing in the shipped set counts adjectives at all.

**Exact computation.** Rate per 1,000 words of `t.dep_ == "amod"` where `t.head.pos_` is in
`("NOUN","PROPN")`. Optionally pair with the **premodifier composition**
`compound / (compound + amod)`, which is the actual style choice (*payment gateway* versus
*gateway for payments*). Do **not** ship the raw `compound` rate — MEASURED **r = +0.92** with
plain noun rate, i.e. it is "how nouny is this text", which our part-of-speech mix already
implies.

**Minimum text length.** MEASURED **~1,500 words** (~80 sentences) for 10.2% relative standard
error: 49.2% at 5 sentences, 35.8% at 10, 23.3% at 20, 16.1% at 40, 10.2% at 80, 6.5% at 160.
Affordable only because the base rate is high (**74.7 per 1,000 words**, CV 25.3%).

**Licence.** None. spaCy MIT only; `amod` is a single dependency label.

**Why it is independent.** MEASURED **r = +0.061** versus mean sentence length and **-0.193**
versus the CDI proxy — the least redundant single measure in the whole syntax probe. Also clean
against the other new syntax candidates: **-0.284** versus the prepositional attachment share,
**+0.072** versus `pre_per_noun`, **-0.271** versus `post_per_noun`. It does pick up **+0.335**
versus `P(dd<=2)` and **+0.478** versus the pinned language model, which is a further reason those
two are deferred rather than shipped.

**Weakest evidential footing of anything not rejected, and the researcher says so explicitly.**
There is **no published discriminating-power figure for `amod` alone**. It rests on our own
correlation measurement plus its role in Biber's noun-phrase-complexity account (it is a D1 and D2
negative-pole feature with normative mean 6.07 per 100 words, SD 1.88).

**Validation needed.** An external validity anchor, which may not exist. If none is found, ship it
as **neutral structural description** and never label it complexity or formality.

---

#### 2.2.5 Noun-phrase post-modifier load (`post_per_noun`) — ship one of the pair, not both

**What it captures.** How much the brand loads its noun phrases *after* the head, which is
Biber's phrasal post-modification directly.

**Exact computation.**

```python
POST = {"prep","relcl","acl","appos"}
nouns = [t for t in doc if t.pos_ in ("NOUN","PROPN")]
post_per_noun = sum(1 for t in doc
                    if t.dep_ in POST and t.head.pos_ in ("NOUN","PROPN")) / len(nouns)
```

Deliberately excludes `det`, because we already ship article rate. The pre-modifier counterpart
uses `PRE = {"amod","compound","poss","nummod"}` and is **the one to drop** (see below).

**Minimum text length.** MEASURED **~1,230 words** (~65 sentences): 40.4% relative standard error
at 5 sentences, 29.0% at 10, 19.8% at 20, 13.7% at 40, 8.5% at 80, 5.1% at 160. `pre_per_noun` is
cheaper at **~475 words** (26.1% / 18.3% / 12.0% / 8.2% / 5.6% / 3.3%). **Refuse when the `NOUN`
count is low, not when the word count is low.**

**Licence.** None. spaCy MIT only.

**Why it is independent, and why only one of the pair ships.** MEASURED **r = -0.48** with mean
sentence length for both halves — *negative*, which is Biber's phrasal-versus-clausal claim
showing up in our own data. But the two halves correlate **r = +0.60** by the researcher's
measurement on 47 x 1,200-word chunks and **r = +0.779** by the independent audit on 63 x 654-word
windows. That is **~1.2 to 1.4 dimensions, not 2**. Shipping both would add ~0.2 effective
dimensions for a full multiple-comparison penalty. **Keep `post_per_noun`**: MEASURED register
separation was **0.40 versus 0.06** (6.7x) against `pre`'s much smaller 0.44 versus 0.28 gap.

**Validation needed.** Re-measure the register separation **outside academic prose**. The 6.7x
figure comes from a single genre (47 x 1,200-word chunks of academic prose), which is a real
limitation. Per-register frequencies from Biber, Gray & Poonpon 2011 are **UNKNOWN** and correctly
not quoted anywhere.

---

### 2.3 Tier 3 — on the bench, revisit after tier 1 lands

**Attitude marker rate.** The best *published* effect size in the stance family — STATED, Shen &
Tao 2021: **6.34 versus 2.2** per 1,000 words (**2.9x**), the largest of their four categories.
Best formality independence of the family: MEASURED **r = -0.198** versus CDI, **+0.454** versus
`modal(MD)`, **-0.037** versus mean sentence length. Genuinely not epistemic stance (**r = 0.181**
versus hedge, **0.157** versus booster): it evaluates *desirability*, not *certainty*. Distinct
from our VADER and LabMT valence, which score the sentiment of content words, whereas these are
metadiscoursal adverbs and adjectives commenting on the proposition. Licence CC BY 4.0,
double-verified. `N_req` **~1,869 words**. **But the binding constraint is sparsity, not
precision: 44.6% zero-rate at 400 words.** Nearly half of 400-word chunks contain no attitude
marker at all, so it is a zero-inflated variable that cannot enter the per-asset product at all and
must be aggregated to >= 25,000 words for between-brand comparison — which is exactly our
budget, with no margin. Also note STATED: the attitude-**adjectives** sub-category alone did **not**
discriminate (chi-squared 0.180, p = 0.67), so only the macro-category is usable. It is tier 3
because it is expensive and sparse, not because it is weak. Keep it behind the hedge rate and the
certainty contrast, which are cheaper and denser.

**Pinned part-of-speech n-gram cross-entropy.** The only measure in the entire information-theory
family that came out **length-flat**, and the only genuinely new *sequence* measure available.
MEASURED drift 336 -> 10,000 words: **+1.04%** and **-0.70%**, versus MATTR-50's +0.7% for scale —
that is MATTR-class stability, and nothing else in that family came close (word entropy
+22.6% under the best correction, Zipf beta -22.2%, compression ratio -29% to -41%). Determinism
is genuinely impressive: identical rebuild gave **2.449625931100** twice, exactly equal. Licence
profile is the best of any non-trivial proposal: a published algorithm (Chen & Goodman 1996,
**doi:10.3115/981863.981904**, read in full for the *smoothing*, not the construct) plus spaCy
`en_core_web_sm` (MIT, verified via `pip show`) and the Python standard library. No data asset at
all.

Demoted to tier 3 for **three cumulative reasons, not one**:
1. **A three-way redundancy collision that no researcher caught.** MEASURED by the cross-stream
   audit on 63 x 654-word windows: **r = +0.756** between the pinned language model's cross-entropy
   and Chao-Shen part-of-speech unigram entropy, and **r = +0.716** between that entropy and
   `P(dd<=2)`. Three separately proposed "independent" measures from two different files are
   ~**one** dimension, because all three are functions of the same part-of-speech and dependency
   sequence. **Ship at most one.** And this one also measures **r = -0.692** against the tier-1
   prepositional attachment share, plus **r = -0.563** with formality (~32% shared variance).
2. **The length gate.** MEASURED honestly rather than guessed: between-window standard deviation is
   **0.374** at a 336-token window and falls only to **0.347** at 1,000, because it is dominated by
   real within-document style variation rather than estimation error. So a single 336-word window
   carries a **+/- 0.73-bit** interval against a **~0.3-bit** between-document effect. Two-sample
   requirement `1.96 * sqrt(2) * sd / sqrt(K) < effect` gives K = 12 windows of 336 tokens
   **~4,000 words** to resolve 0.30 bits. **Single assets cannot be scored.**
3. **The reference-circularity trap**, which the researcher found himself. MEASURED, rows =
   reference corpus, columns = scored document, 2,000-token windows: with the LIWC manual as
   reference the ranking is `taus < arx < liwc`; with Tausczik as reference, the same; with
   the arXiv document as reference the ranking **flips** to `arx < taus < liwc`. The absolute value
   is meaningless without naming the reference corpus, and reference/target disjointness must be
   mechanically enforced or the number is circular.

If it ever ships, keep it on **part-of-speech tags**. A word-level pinned language model would be a
topic detector, not a style detector — it would fire on vocabulary, which is exactly the confound
our discriminant-validity protocol (fit on product pages, test on release notes) exists to catch.

---

## 3. Mathematical upgrades

Seven of the nine tier-1 items live here. None of them can be redundant with formality or sentence
length, because none of them is measured on text at all — they are properties of *estimates*, or of
*reports*. That is the cleanest possible answer to the effective-dimensionality constraint: these
proposals add **no dimensions**, they make the existing ones interpretable.

### 3.1 Deriving dimensions by factor analysis instead of assuming them — reject, with citations

The brief asks whether we should derive our dimensions empirically rather than asserting them. The
answer is **no, and it is not a deferral: it is a documented impossibility at our corpus scale.**
This is the most valuable finding in the statistics stream, because it closes an open gap with a
citation instead of an invented number.

**What N is.** In factor analysis N is the number of *observations*, and our observation is a
**document**, not a word. The features are document-level rates. An exploratory factor analysis on
~30 features needs N documents, each long enough that the columns are not noise — >= 336 words
minimum, >= 654 for the CDI, and realistically **>= 2,558 words** if the closed-class rates are to
be in the matrix at all, otherwise those columns are noise and the communalities collapse.

**The published guidance.** MacCallum, Widaman, Zhang & Hong 1999, "Sample size in factor
analysis", *Psychological Methods* 4(1):84-99, **doi:10.1037/1082-989X.4.1.84** (retrieved and
read; **not open, © 1999 APA — cite only, do not vendor the PDF**). VERBATIM from the Discussion,
pp. 96-97:

> "When communalities are consistently low, with many or all under .5, but there is high
> overdetermination of factors (e.g., six or seven indicators per factor and a rather small number
> of factors), one can still achieve good recovery of population factors, but larger samples are
> required — probably well over 100. With low communalities, a small number of factors, and just
> three or four indicators for each factor, a much larger sample is needed — probably at least
> 300. Finally, under the worst conditions of low communalities and a larger number of weakly
> determined factors, any possibility of good recovery of population factors probably requires very
> large samples, well over 500."

And VERBATIM from the abstract, which is the sentence to quote on any methodology page:

> "A fundamental misconception about this issue is that the minimum sample size, or the minimum
> ratio of sample size to the number of variables, is invariant across studies."

Corroborated by Fabrigar, Wegener, MacCallum & Strahan 1999, *Psychological Methods* 4(3):272-299,
**doi:10.1037/1082-989X.4.3.272** (also **not open, © 1999 APA**), VERBATIM p. 283:

> "Under good conditions (communalities of .70 or higher, four to five variables for each factor),
> a sample size of 100 might well be adequate... Under conditions of moderate communalities (e.g.,
> .40 to .70) and moderate overdetermination of factors, a sample of 200 or more seems advisable.
> Finally, under poor conditions, no sample size may be sufficient to produce accurate estimates of
> the population parameters. However, it seems likely that a sample less than 400 will lead to
> distorted results."

**[INFERENCE] Why we are in MacCallum's worst quadrant, in three steps.**
1. **Our communalities are low by construction.** We deliberately curated for non-redundancy — we
   rejected the F-score at r = 0.984 with the CDI precisely to avoid redundant indicators. A feature
   set engineered for low intercorrelation is a feature set with low communalities. **This is the
   trade-off nobody in the project had stated out loud: the same property that makes our feature set
   good (independence) makes it bad for factor analysis.**
2. **Overdetermination is weak.** Several putative dimensions have one or two indicators
   (concreteness: 1; lexical diversity: 2). MacCallum's "three or four indicators for each factor"
   already pushes to N >= 300.
3. **Participation ratio 6.75 on ~30 variables gives p:r ~ 30:7**, closer to MacCallum's
   weakly-overdetermined 20:7 arm than to the well-behaved 20:3 arm — and 20:7 with low
   communalities is exactly the cell requiring "well over 500".

**The arithmetic.** At 2,558 words x 500 documents = **~1.28 million words per register**, against a
stated between-brand budget of 25,000 words per brand per channel. We are **two orders of magnitude
short.** And it must be **within channel**: register eta-squared of 0.626 is already measured for
the Analytic-equivalent construct, so a pooled factor analysis would extract "which channel is
this" as its first factor, not "what is this brand's voice". That multiplies the impossible N by the
number of channels.

Independently corroborated from a different literature — factor *retention* rather than factor
*recovery*. Auerswald & Moshagen 2019, *Psychological Methods* 24(4):468-491,
**doi:10.1037/met0000200** (closed, cite only; abstract only), STATED:

> "disagreement also suggests that factors will be harder to detect, **increasing sample size
> requirements to N >= 500**."

Two independent lines reaching >= 500 is strong.

**Two consequences that must be actioned.**
1. **`BRAND_VOICE_METRICS.md` §5.2 and `ARCHITECTURE` §7 offer "or in the reduced factor space" as
   a permitted multiple-comparison correction. That option must be deleted**, because fitting the
   factor solution it presupposes is not licensed at our N. §3.7 supplies the replacement, which
   needs no fitted factor solution. This is a `blocks-build`-grade correction to a shipped document.
2. **We are not contradicting ourselves on PCA.** The 6.75 participation ratio was computed on a
   **PCA**, and that is correct: the participation ratio is a claim about variance concentration in
   the *observed* variable set, not about latent structure. PCA is the right tool for "how many
   independent directions of variance are in this matrix" and the wrong tool for "what are the
   latent constructs". Say so explicitly so a reviewer who reads Widaman does not think we
   contradicted ourselves.

**If it is ever run** (record the rules now so nobody improvises later):
- **Common factor analysis, not PCA.** Widaman 1993, *Multivariate Behavioral Research*
  28(3):263-311, **doi:10.1207/s15327906mbr2803_1** (closed, abstract only): "the difference
  between common factor and principal component pattern loadings is inversely related to **the
  number of indicators per factor**" — we have few indicators per factor, so PCA bias would be at
  its worst for us; and "one concomitant of overrepresentation of pattern loadings is an
  underrepresentation of intercorrelations among dimensions represented by principal component
  analysis" — PCA would make our dimensions look **more independent than they are**, which is
  exactly the error we are most exposed to and least able to detect. Concluding: "principal
  component analysis should not be used if a researcher wishes to obtain parameters reflecting
  latent constructs or factors." Fabrigar et al. concur VERBATIM: **"PCA should not be used as a
  substitute for EFA."**
- **Iterated principal factors, not maximum likelihood.** Fabrigar's own severity threshold,
  VERBATIM: **"If nonnormality is severe (e.g., skew > 2; kurtosis > 7; West, Finch, & Curran,
  1995), one of several remedies might be employed... Alternatively, one might wish to use a
  principal factors procedure."** Our rates cross that threshold, so maximum-likelihood extraction
  is contraindicated.
- **Oblique rotation, never varimax.** Fabrigar VERBATIM: "we see little justification for using
  orthogonal rotation as a general approach... it is most sensible to first examine the solutions
  produced by one or more of the common methods of oblique rotation (e.g., promax, orthoblique, or
  direct quartimin)." [INFERENCE] Oblique is also the only honest choice given our structure,
  because `all_punctuation_rate` literally contains `exclamation_rate`; forcing orthogonality would
  assert a zero correlation we know is false by construction.
- **Parallel analysis, never Kaiser's eigenvalue-greater-than-one.** Horn 1965, *Psychometrika*
  30(2):179-185, **doi:10.1007/BF02289447** (Cambridge core terms, not open). The indictment,
  VERBATIM from Fabrigar pp. 278-279: "in numerous studies involving both principal components and
  common factors, this procedure has been demonstrated to lead to substantial overfactoring and
  occasionally to underfactoring... **In fact, we know of no study of this rule that shows it to
  work well.**" And: "it is not really meaningful to claim that a common factor with an eigenvalue
  of 1.01 is a 'major' factor whereas a common factor with an eigenvalue of 0.99 is not."
  [INFERENCE] the deeper reason: Kaiser's rule is a statement about a component's *reliability in
  the population* and has **no null model**, so it cannot account for the fact that in a finite
  sample from a population with r factors, eigenvalues r+1, r+2, ... are still > 1 by chance.
  Parallel analysis supplies exactly that missing null — eigenvalues from random data of the same N
  and same p. Fabrigar VERBATIM: "we recommend the scree test and parallel analysis using
  eigenvalues from **the reduced correlation matrix**." Implementation is ~15 lines and needs no
  library: simulate `n_iter` random matrices of shape (N, p), eigendecompose, take the 95th
  percentile of each ordered eigenvalue, retain observed > simulated.

**Licence note on implementations, since it is a trap.** Python `factor-analyzer` 0.5.1 has an
empty PyPI `license` field but its GitHub LICENSE is **GNU GPL v2** (fetched and confirmed) —
copyleft, disqualifying for the scoring path. R `psych` is **GPL (>= 2)**; `pingouin` is **GPL-3**.
`scikit-learn` (**BSD-3-Clause**) and `statsmodels` (**BSD**) are clean but have no parallel
analysis, which is fine because we would implement Horn's procedure ourselves.

**What we adopt instead of a fitted factor solution — the projection pattern.** Biber 1992,
**doi:10.1007/BF00136979** (Crossref-verified). VERIFIED identical in three independent
implementations (`mda.biber` `rowSums(m_z[pos]) - rowSums(m_z[neg])`,
pybiber `biber_analyzer.mda_biber`, MAT `calc_dimensions.pl`): **fixed published mu and sigma,
unit-weighted signed sums of z-scores over threshold-selected features.** It is deterministic,
auditable, needs no refitting, works on one document, and is **the only variant compatible with our
frozen-instrument requirement**. The alternative regime (`mda_loadings`/`mda()`, which standardises
against your own sample *and refits the factor analysis*) produces scores that change when the
corpus changes, silently breaking version-to-version comparability — exactly the failure mode our
instrument-hash discipline exists to prevent. **Our CDI is already exactly this shape**; the
projection pattern generalises it to a family of axes, and §2.1.2 is the first new member.

Two reusable pieces of better math the same literature supplies:
- **The `cor_min = 0.20` screen.** Drop any variable with no |r| >= 0.20 against any other variable
  before combining. A principled, cheap way to identify features carrying no shared variance.
- **An explicit outlier policy, made visible.** MAT clamps z at +/- 5
  (`if ($zscore > 5) { $zscore = 5 }`), off by default. [INFERENCE] this exists because short or
  unusual texts produce absurd z-scores — an independent hint the method is length-fragile. **For us
  a refusal is better than a clamp**, but the policy must be explicit either way.

**Do not adopt pybiber as a dependency** for the ~20 of 67 features it duplicates (passives,
prepositions, adverbs, analytic negation, word length, contractions, modals, person pronouns,
tense, adjectives, nouns, the TTR family). Transcribe only the closed lists we actually need. And
before transcribing the suasive/public/private verb lists for any future persuasion axis, settle the
**UNKNOWN** copyright status of Biber's 1988 book-appendix word lists *as data*.

### 3.2 The right distance measure for distance-from-brand-centroid

**Decompose it. A single scalar hides whether copy is off-voice in *kind* or in *degree*, and those
need different editorial fixes.**

**The headline finding, and it is a negative one about the best-performing measure.** Cosine Delta
is the best Delta in the published comparisons — STATED, Evert, Jannidis, Proisl, Reger, Pielström,
Schöch & Vitt 2017, *DSH* 32(suppl_2):ii4-ii16, **doi:10.1093/llc/fqx023** (Crossref-verified, 7
authors, bronze OA — cite, do not redistribute): it "consistently outperforms the other Delta
measures, regardless of the choice of n_w", with chance-adjusted Rand index **above 90%** on
25-author collections in three languages, robust up to n_w = 10,000. But L2 normalisation to unit
length **discards magnitude by construction**, and the 2017 abstract says so: the authorial
information "lies in the profile of deviation across the most frequent words rather than in the
extent of the deviation".

For attribution that is a virtue. For brand voice it is a defect, because "how far off-brand is this
copy" *is* a magnitude question. MEASURED:

| deviation from brand centroid | Cosine Delta | Euclidean (Quadratic) | Burrows L1/p |
|---|---|---|---|
| 0.25x | 0.001097 | 7.444 | 0.5520 |
| 1.00x | 0.000053 | 0.103 | 0.0077 |
| 8.00x | 0.000001 | 69.365 | 5.1333 |

Cosine Delta is ~0 across a **32-fold range of off-voice severity**. It cannot distinguish
slightly-off from wildly-off copy.

**The formulas**, from the freely readable predecessor paper, Evert & Proisl et al. 2015, NAACL-HLT
4th Workshop on Computational Linguistics for Literature, pp. 79-88,
**doi:10.3115/v1/w15-0709** (aclanthology.org/W15-0709.pdf). Each text `D` is a vector of relative
frequencies `f_i(D)` over the `n_w` most frequent words, then:

```
z_i(D) = ( f_i(D) - mu_i ) / sigma_i
```

with `mu_i` and `sigma_i` computed **across the reference collection**, not within a document —
Delta is therefore **corpus-relative and undefined for an isolated document**.

```
Delta_B(D, D') = || z(D) - z(D') ||_1  =  SUM_{i=1..n_w} | z_i(D) - z_i(D') |          (Burrows)
Delta_Q(D, D') = || z(D) - z(D') ||_2^2 = SUM_{i=1..n_w} ( z_i(D) - z_i(D') )^2        (Argamon)
Delta_ang(D, D') = alpha ,  where  cos alpha = (x^T y) / ( ||x||_2 ||y||_2 ),  x=z(D), y=z(D')
```

The algebraic core, VERIFIED numerically (squared Euclidean on unit vectors 2.020816048 versus
`2 - 2 cos` 2.020816048, exact match):

```
||x - y||_2^2 = ||x||^2 + ||y||^2 - 2 ||x|| ||y|| cos alpha
              = 2 - 2 cos alpha        when ||x|| = ||y|| = 1
```

STATED, quoted: "Delta_Q and Delta_ang are equivalent for normalized feature vectors. The
difference between Quadratic and Cosine Delta is a matter of the normalization parameter at heart;
they are not based on genuinely different distance metrics." So **the win is normalisation per se,
not the metric** — normalising `Delta_B` also lifts it to Cosine-Delta quality.

**The recommended pair.**
- **DIRECTION — Cosine Delta.** Scale-invariant by construction, so it cannot correlate with our
  length features. `d_dir` is an unsigned angle while the CDI is a signed unipolar score, so the
  mapping is many-to-one and high correlation is structurally impossible.
- **MAGNITUDE — Mahalanobis distance with Ledoit-Wolf shrinkage covariance.** Not a third number:
  this *replaces* the naive magnitude term. **Do not** additionally ship `d_mag = log(||x||/||m||)`;
  Mahalanobis is the covariance-corrected version of the same quantity, and shipping both would be
  reporting one thing twice.

**Why Mahalanobis and not Euclidean.** Mahalanobis 1936 (reprint
**doi:10.1007/s13171-019-00164-5**, *Sankhya A* 80(S1):1-7):

```
D^2(x, mu) = (x - mu)^T  S^{-1}  (x - mu)
```

Euclidean is the special case `S = I`, and it fails for us on two counts, both measured rather than
assumed: our features span a **~4,100x** magnitude range so unweighted Euclidean is dominated by
the largest-variance feature; and our effective dimensionality of **6.75** means Euclidean
double-counts every correlated cluster — a formality-correlated group of eight features contributes
**~8x** its due weight. `S^{-1}` whitens scale and decorrelates simultaneously. This is the only
proposal that directly neutralises our known dimensionality problem.

**The conditioning trap and its fix.** `S` is singular for `n <= p` and badly conditioned well
above it, where n is the number of **reference documents** and p the feature count. Shrinkage:
`S* = (1 - lambda) S + lambda T` with `T` a structured target and `lambda` chosen analytically —
Ledoit & Wolf 2004, **doi:10.1016/s0047-259x(03)00096-4**; Schäfer & Strimmer 2005,
**doi:10.2202/1544-6115.1175**. Implementation `sklearn.covariance.LedoitWolf`, scikit-learn
**BSD-3-Clause** (verified via PyPI `license_expression`).

**Ship the guard rails or do not ship it.** Report the **condition number of `S*` alongside every
score** and **refuse to emit a number when the estimate is ill-conditioned**, rather than returning
a meaningless large value. The `n >= 10p` rule in our own prior notes **could not be found
published** — restate it as a house heuristic, not a citation. **UNKNOWN:** no source addresses
Mahalanobis on LIWC-style variable vectors specifically, so the fit is argued, not cited.

**On compositional sub-vectors use ILR, never CLR.** VERIFIED: CLR covariance is **singular by
construction** — rank 5 of 6, smallest eigenvalue 8.8e-17 — so **CLR + Mahalanobis is
mathematically invalid**, `S^{-1}` does not exist. ILR gives D-1 full-rank coordinates (rank 5 of 5,
invertible). This is a concrete correctness bug avoided.

**The length constraint on Delta, which is the hardest in the whole plan.** From Eder's own DH2010
conference abstract for "Does size matter? Authorship attribution, small samples, big problem"
(journal version **doi:10.1093/llc/fqt066**, closed) — the author's own statements, sample lengths
swept 500 to 20,000 words: English novels ~**5,000 words**, because "samples shorter than 5000 words
provide a poor 'guessing', because they can be immensely affected by random noise"; and "**Below the
size of 3000 words, the obtained results are simply disastrous**"; general critical point "between
**5000 and 10000 words** per sample"; overall, "using 2500-word samples will hardly provide a
reliable result, to say nothing of shorter texts". So: **5,000 words minimum, 10,000 to be safe.**
That is ~8x our CDI gate. **Hard-gate Delta off for CTAs, subject lines, short social posts and most
single assets.** It is also corpus-relative, so undefined for an isolated document.

**The unresolved empirical question that gates shipping.** We have ~30 curated features, and STATED,
Evert et al. systematically varied n_w from 10 to 10,000 and found **no a priori optimum** ("the
optimal n_w depends on many factors... and cannot be known a priori"); their own operational choice
was **n_w = 2,000**, "a robust and nearly optimal number"; and **n_w = 10-30 was the worst region of
their curves**. We are not in the validated regime. Two readings: our features are *deliberately*
the high-document-frequency, low-noise end that Evert et al. found carries the signal — or 30
features is simply too few. **This is untested and is the main validation gate.** Strongly consider
computing Delta over a genuine **300-2,000 most-frequent-word function-word-inclusive vector** as a
*separate* input, keeping the ~30 interpretable features for reporting, so that n_w lands in the
validated regime.

**Licence ledger for this subsection.** Delta formulas are mathematical facts, not copyrightable.
The `stylo` R reference implementation is **GPL (>= 3)** (verified in the CRAN DESCRIPTION) — read
for semantics, **do not vendor**. `numpy` (**BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0**,
verified via PyPI `license_expression`), `scipy` (**BSD**), `scikit-learn` (**BSD-3-Clause**) are
clean.

**Rejected within this family**, for the record: Quadratic Delta as primary (empirically the least
robust at high n_w despite the best theory; its chi-squared null assumes independent Gaussian
features, and ours are neither); Eder's Delta (its rank weights
`w_i = (n - i + 2)/n`, VERIFIED from `stylo`'s `dist.eder.R`, exist to demote noisy ranks 5,000+ —
with ~30 curated features there is nothing to demote); raw Euclidean (§ above).

### 3.3 Compositional-data treatment of rate vectors — and whether it applies

**The honest answer: it does not apply to the full vector, and our own shipped documentation is
wrong to say otherwise.**

**The framework.** Aitchison 1982, "The Statistical Analysis of Compositional Data", *JRSS-B*
44:139-160, **doi:10.1111/j.2517-6161.1982.tb01195.x** (3,371 citations; closed access). This is
the correct citation, superseding the lecture-notes URL used in prior project notes. The transforms:

```
clr(x)_i = log( x_i / g(x) ) ,     g(x) = ( PROD_{j=1..D} x_j )^(1/D)        [SUM_i clr(x)_i = 0]

ilr(x)_i = sqrt( i/(i+1) ) * log( g(x_1..x_i) / x_{i+1} ) ,   i = 1 ... D-1
```

Aitchison distance is Euclidean distance between CLR vectors; VERIFIED numerically that
Euclidean-on-CLR equals Euclidean-on-ILR (1.365469 both ways). The ILR typography above is the
standard textbook statement and **is UNVERIFIED against Egozcue, Pawlowsky-Glahn, Mateu-Figueras &
Barceló-Vidal 2003, doi:10.1023/a:1023818214614** itself — the paper is paywalled and both publisher
and mirror returned 403. **Cite Egozcue 2003 for ILR's existence, not for this exact typography.**

**The problem is real.** VERIFIED by simulation on 6 independent Poisson counts: mean off-diagonal
correlation among the raw independent counts **+0.0034**; after closure to proportions **-0.1686**;
after CLR **-0.1226**. **Closure manufactures negative correlation between genuinely independent
variables.** That is Aitchison's problem and it is real for any percentage-of-total feature.

**Why it does not apply to our ~30-vector — three independent reasons.**
1. **Not a partition.** A word can count into several of our categories, so membership overlaps.
   Compositional analysis presumes each part is a distinct share of the whole.
2. **Nesting.** Categories nest hierarchically (pronoun ⊃ i/we/you/shehe), so parent and child are
   not exchangeable parts; the structure is a DAG, not a flat simplex.
3. **No fixed total.** Our features do not sum to 100% (our own prior measurement: **547%**).
   Passive rate, imperative rate and question rate are per *clause* or per *sentence*; punctuation
   rates use yet another base. **The geometric mean of features with incommensurable denominators is
   meaningless.**

**Consequence: applying CLR or ILR to the full ~30-vector as one composition would be a category
error, and the word "compositional" in `BRAND_VOICE_METRICS.md` §5.2 (line 373) describing the whole
feature set is wrong and must be corrected** — replaced with the specific true claims: bounded,
skewed, zero-inflated, partially overlapping. §3.4's beta-binomial handles boundedness properly with
no compositional apparatus at all, which is a further reason not to need it.

**Where it legitimately does apply — genuine partitions, as sub-vectors only.**
- **Pronoun profile** — i / we / you / shehe (+ they, + it to complete it): mutually exclusive, one
  denominator. The strongest application we have, and log-ratios here answer the natural brand
  question directly ("how much *more* we-focused than you-focused is this brand?").
- **Tense focus** — past / present / future: mutually exclusive, one denominator.
- **Punctuation mix** — the seven punctuation rates as shares of AllPunc.
- **Function-word mix** — article / prep / auxverb / conj / adverb / negate as shares of their own
  total, *after* checking our lists for overlap.

**Zeros.** Log-ratio transforms fail on zeros (`log(0) = -inf`); reproduced — CLR on closed Poisson
counts with a rare category returned `nan` and crashed the covariance rank computation, and with
`lambda = 2` for the rarest category **13.2% of rows contained at least one zero**. Use **CZM**
(count-zero multiplicative), the deterministic non-Bayesian option, from
`zCompositions`'s `cmultRepl.R`:

```r
repl <- frac * matrix(1, ncol=D, nrow=N) * (threshold / n)     # frac = 0.65, threshold = 0.5
```

then scale the non-zero parts by `(1 - sum(imputed))` so the row still closes to 1, preserving all
ratios among observed parts. VERIFIED implemented: rows close to 1 (max deviation 2.2e-16), no zeros
remain, CLR then computes cleanly. **Prefer CZM over the Bayesian GBM default** (`s = 1/geometric
mean of t`) precisely because GBM estimates `t` from the collection, which makes one document's
score depend on the rest of the batch — **a determinism hazard: the same asset would score
differently in different batches.** Sources: Martín-Fernández, Barceló-Vidal & Pawlowsky-Glahn 2003,
**doi:10.1023/a:1023866030544**; Martín-Fernández, Hron, Templ, Filzmoser & Palarea-Albaladejo 2015,
**doi:10.1177/1471082x14535524** (both closed). `zCompositions` is **GPL-2 | GPL-3** — **do not
vendor**; the formula is short and published. Python routes: `scikit-bio` and `composition-stats`,
both **BSD-3-Clause** (verified).

**The hard caveat that limits all of this.** At 336-654 words our rare categories are zero because
of **quantization**, not because the true rate is small-but-positive. Imputing `0.65 * 0.5/n` and
then taking logs **manufactures precision that is not in the data**. Any log-ratio feature must
carry the length gates of its inputs, and arguably a stricter one, since ratios amplify
denominator noise.

**UNKNOWN and open.** Greenacre 2020, **doi:10.1016/j.acags.2019.100017**, asserts in its title that
amalgamations *are* valid in compositional data analysis — which bears directly on whether our
nested categories (pronoun = i + we + you + ...) can live inside a log-ratio framework at all. Full
text blocked by an Elsevier captcha, and its **licence records disagree** (OpenAlex cc-by-nc-nd
versus DOAJ cc-by-sa). Egozcue & Pawlowsky-Glahn 2005 "balances",
**doi:10.1007/s11004-005-7381-9**, is the other unread source bearing on sub-group log-ratios. Until
one of these is read, the sub-vector application above is [INFERENCE], not sourced. And note the
only work found applying CLR to linguistic frequency data (arXiv:2607.15238, CC BY 4.0) is an
**unrefereed v1 preprint using character unigrams and bigrams, which ARE a strict partition** —
it does not license applying CLR to our vector, and the prior project citation of it should be
downgraded.

### 3.4 Hierarchical / partial-pooling models for short documents

**Beta-binomial GLMM, with the variance components frozen at build time.**

**Why beta-binomial and not beta regression.** Our outcome is a count of category tokens over a
document token total: **a proportion with a known integer denominator, i.e. binomial-shaped, not a
continuous proportion on (0,1)**. That distinction decides the family and is the thing most easily
got wrong. Beta regression (Ferrari & Cribari-Neto 2004, **doi:10.1080/0266476042000214501**;
closed) is for continuous proportions with no natural denominator.

**The decisive comparison.** Harrison 2015, "A comparison of observation-level random effect and
Beta-Binomial models for modelling overdispersion in Binomial data in ecology and evolution",
*PeerJ* 3:e1114, **doi:10.7717/peerj.1114**, **licence VERIFIED OPEN: CC-BY**. Three findings, all
of which change our design, VERBATIM:

> "OLRE **failed to cope with overdispersion generated from a Beta-Binomial mixture model, leading
> to biased slope and intercept estimates**, but performed well for overdispersion generated by
> adding random noise to the linear predictor."

> "**Beta-Binomial models performed well across all contexts**, but showed a tendency to
> underestimate effect sizes when modelling non-Beta-Binomial data."

> "**both OLRE and Beta-Binomial models performed poorly when models contained <5 levels of the
> random intercept term, especially for estimating variance components, and this effect appeared
> independent of total sample size.**"

**That third quote is the most operationally important sentence in the whole statistics stream.** It
means a brand with four very long blog posts **cannot** have its variance components estimated, no
matter how long the posts are. It is the principled version of "document count, not word count, is
the binding constraint", now with a source.

**The specification.** For feature *j*, document *d*, channel *c*, brand *b*:

```
y_jdcb  ~ BetaBinomial(n_dcb, mu_jdcb, phi_j)
logit(mu_jdcb) = beta_0j + u_bj + v_cj + w_(bc)j
u_bj    ~ Normal(0, sigma2_brand_j)          # brand random intercept
v_cj    ~ Normal(0, sigma2_channel_j)        # channel
w_(bc)j ~ Normal(0, sigma2_brandXchannel_j)  # brand-within-channel interaction
```

with `y_jdcb` the category token count and `n_dcb` the document token total.

Three specification decisions, each one somebody will otherwise get wrong [INFERENCE]:
1. **Channel FIXED, brand RANDOM, brand x channel RANDOM.** Channel is a fixed, enumerable design
   facet (web, email, social, ...) and we do not intend to generalise to unseen channels. Harrison's
   <5-levels warning bites hard here: with 4-6 channels, a channel *random* effect would have its
   variance component estimated unreliably. Making it fixed sidesteps that entirely. This is a real
   correction to the naive "nest everything" instinct.
2. **One model per feature, not one multivariate model.** A correlated-random-effects version would
   be more elegant and would borrow strength across features — and would need a ~30x30 random-effect
   covariance matrix, which at realistic brand counts is hopeless, the same wall as §3.1.
3. **`phi_j` per-feature, never global.** Overdispersion differs wildly across features (function
   words are bursty; punctuation less so). One global dispersion would mis-state most features'
   intervals.

**What it buys — and this is the answer to the short-document problem.** The classical shrinkage
weight is

```
lambda_b = sigma2_brand / (sigma2_brand + sigma2_within / k_b)
mu_hat_b = lambda_b * ybar_b + (1 - lambda_b) * mu_grand
```

which is the *same algebra* as the reliability machinery in §3.5 — **the shrinkage factor
`lambda_b` IS the reliability of brand b's mean.** One quantity, two uses. That coherence is the
strongest argument for adopting the model at all: it makes §3.4 and §3.5 one model rather than two
bolted-on procedures.

Concretely, three things per-document scoring cannot give:
- **A 12-word CTA gets shrunk almost entirely to the brand prior** instead of producing a wild point
  estimate or being refused outright. This is a genuinely better answer than a hard 336-word
  refusal: refuse the *document-level claim*, but still let the document contribute its small share
  of evidence to the brand estimate.
- **A variance decomposition**, i.e. how much of a feature's variation is between brands versus
  between channels versus between documents within a brand-channel. **This is a feature-pruning
  criterion we currently do not have, and it is arguably the model's most valuable output: a feature
  whose between-brand variance component is ~0 should be dropped regardless of citation pedigree.**
- **Correct standard errors.** Treating nested documents as independent inflates effective n and
  produces anticonservative intervals — our own coverage figure of 0.759 at n = 10 is a symptom.

**The determinism fix, which is the gating precondition, not an optional extra.** MCMC is **not**
deterministic unless the seed, the library version, the BLAS *and* the thread count are all pinned.
Constraint 7 says the instrument is frozen and version-recorded. So: **fit the model once per
release at BUILD time on a frozen reference corpus, and freeze `sigma2_brand`, `sigma2_within`,
`phi_j` and `mu_grand` as released constants.** Scoring then evaluates only the closed-form
`lambda_b` expression above, which is bit-reproducible arithmetic. This moves PyMC 6.2.0 and NumPyro
0.21.0 (both **Apache-2.0**, verified via PyPI classifiers) **entirely into the build-time
toolchain, leaving the scoring path with no probabilistic-programming dependency at all.** Without
this the model is simply unshippable. [INFERENCE], honestly labelled, no source claimed — and right
anyway.

**Licence note: this route dodges the entire R copyleft cluster.** `glmmTMB` **AGPL-3**, `brms`
**GPL-2**, `betareg` **GPL-2 | GPL-3** (all verified via crandb). Python `statsmodels` is **BSD**
and has `BetaModel`, but **UNKNOWN** whether it ships a beta-binomial *mixed* model — assume not.

**Free robustness check, adopt it.** Harrison's own recommendation: fit the OLRE version too and
compare effect sizes; **disagreement is the signal that OLRE is failing.**

**Rejected here.** Logit-normal on the observed proportion — requires `p` strictly in (0,1), so every
zero needs an ad-hoc offset, and Smithson & Verkuilen's remedy is a squeeze transform introducing an
arbitrary constant into a frozen instrument. The beta-binomial has no boundary problem at all: a
count of 0 out of n is a perfectly ordinary observation. **For a zero-inflated bounded rate with a
known denominator, beta-binomial dominates logit-normal on that point alone.** Also rejected for v1:
zero-inflated beta (Ospina & Ferrari, **doi:10.1007/s00362-008-0125-4** and
**doi:10.1016/j.csda.2011.10.005**) — a structural zero ("this brand never uses exclamation marks by
policy") is substantively interesting but statistically indistinguishable from a sampling zero at
our document counts, and **adding a second mixture component we cannot identify is worse than not
adding it.**

Worth keeping from the same literature: Smithson & Verkuilen 2006,
**doi:10.1037/1082-989X.11.1.54** (closed, abstract only), STATED — "The location sub-model link
function is the logit and thereby analogous to logistic regression, whereas the dispersion sub-model
is log linear." **The log-linear dispersion sub-model lets precision vary with document length**,
which is the statistical expression of our own quantization-floor argument, and is worth having.

### 3.5 Reliability as a function of document count

**This is the highest value-per-effort item in the whole plan.** It converts "how much text do we
need" into "how many documents for reliability 0.8", which is the correct framing, and it converts
the unsourced ≥25-document gate into a falsifiable claim.

**The formula.** Revelle & Condon 2019, "Reliability from α to ω: A tutorial", *Psychological
Assessment* 31(12):1395-1411, **doi:10.1037/pas0000754** — and crucially **the preprint is
CC-BY-4.0 and is the version to rely on: doi:10.31234/osf.io/2y3w9** (Crossref licence
`https://creativecommons.org/licenses/by/4.0/legalcode`, VERIFIED). Eq. 15 VERBATIM:

> "With a bit of algebra, we can predict it using a formula developed by Spearman (1910) and Brown
> (1910):
>       r_xx = (2 * r_x1x2) / (1 + r_x1x2)     (15)
> It is important to note the correlation between the two parts (r_x1x2) is **not** the split half
> reliability, but is used to find the split half reliability (r_xx)"

The general k-length form, which is what we actually need, plus its planning inversion:

```
R_k = (k * r_1) / (1 + (k - 1) * r_1)
k   = R_target * (1 - r_1) / (r_1 * (1 - R_target))
```

**Why "documents" substitutes for "items" — sourced, not assumed.** Revelle & Condon state
explicitly: **"The effect of pooling judges is identical to the effect of pooling items and is just
the Spearman-Brown correction"**, and print the ICC pair (their Eqs. 25-27):

```
ICC1  = sigma2_p / (sigma2_p + sigma2_w)
ICC1k = sigma2_p / (sigma2_p + sigma2_w / k)
```

Substituting "document" for "judge" and "brand" for "subject" gives exactly our quantity: **ICC1 is
the reliability of a brand estimate from ONE document; ICC1k is the reliability of the brand mean
from k documents**, and `ICC1k` with `r_1 = ICC1` is algebraically identical to the Spearman-Brown
form. The mapping is a substitution of labels, not a new statistical claim. Both `sigma2_p` and
`sigma2_w` come straight from §3.4's frozen variance components — one model, two uses.

**The deliverable table.** Arithmetic on a published formula, `k = R(1-icc) / (icc(1-R))`:

| single-document ICC | k for R = 0.80 | k for R = 0.90 |
|---|---|---|
| 0.05 | 76 | 171 |
| 0.10 | 36 | 81 |
| 0.15 | 23 | 51 |
| 0.20 | 16 | 36 |
| 0.25 | 12 | 27 |
| 0.30 | 9 | 21 |
| 0.40 | 6 | 14 |
| 0.50 | 4 | 9 |

Read the other way — what a given document count *presupposes*:

| k documents | ICC needed for R = 0.80 | ICC needed for R = 0.90 |
|---|---|---|
| 5 | 0.444 | 0.643 |
| 10 | 0.286 | 0.474 |
| 25 | **0.138** | 0.265 |
| 50 | 0.074 | 0.153 |

**So the ≥25-document gate is exactly equivalent to assuming a single-document ICC of at least
0.138 for the feature in question.** That is falsifiable and measurable, and it replaces an
unsourced number with a claim someone can check.

**Three numbers to ship, per feature per brand-channel.**
1. `ICC_1` = `sigma2_brand / (sigma2_brand + sigma2_within)`.
2. `R_k` — achieved reliability of the brand mean at the observed k, via Spearman-Brown.
3. `k_needed_80` — documents required for R = 0.80, via the inversion.

**The display rule, and it is load-bearing: grade the confidence interval of `R_k`, not the point
estimate.** That is Koo & Li's own instruction. Koo & Li 2016,
**doi:10.1016/j.jcm.2016.02.012**, with erratum **doi:10.1016/j.jcm.2017.10.001** — **cite both.
NOT open** (PMC shows only "© 2016 National University of Health Sciences"), so **cite, do not
reproduce their tables.** Their bands, VERBATIM: "values less than 0.5 are indicative of poor
reliability, values between 0.5 and 0.75 indicate moderate reliability", and "values between 0.75
and 0.9 indicate good reliability, and values greater than 0.90 indicate excellent reliability."
And VERBATIM, the sentence that makes them conventions rather than thresholds: **"there are no
standard values for acceptable reliability using ICC"**. Suppress or grey a feature when the *upper*
bound of `R_k`'s interval is below 0.5.

**Minimum data.** Per document, each feature's own existing gate (336 for AllPunc, 654 for the CDI,
2,558+ for the closed-class rates). **Additionally >= 5 documents per brand and >= 5 brands**, per
Harrison's <5-levels finding above — and note that finding is explicitly "independent of total
sample size", so **word count cannot substitute for document count.**

**Licence.** None needed. Spearman 1910 (**doi:10.1111/j.2044-8295.1910.tb00206.x**, Wiley terms) is
public domain by age; the quotable modern statement is CC-BY-4.0 verified. Implementation is three
lines of arithmetic, no library. (**UNKNOWN:** no Crossref record could be found for Brown 1910 —
cite it via Revelle & Condon's attribution, not as independently verified.)

**Why redundancy is structurally impossible here.** Reliability is not measured on text at all — it
is a property of the *estimate*. It cannot correlate with formality or sentence length.

**Two things NOT to do.**
- **Do not "just replace alpha with omega".** Trizano-Hermosilla & Alvarado 2016, *Frontiers in
  Psychology* 7:769, **doi:10.3389/fpsyg.2016.00769** (**licence VERIFIED CC BY**), recommend by
  condition: normal distributions → omega then alpha; low-to-moderate skew → **GLBa**; **high
  proportion of asymmetrical items → GLB, with alpha and omega "not advisable, whatever the sample
  size"**. Our features are heavily skewed and zero-inflated, so by their own decision rule we are
  in the regime where **both alpha and omega are not advisable**. That contradicts the conventional
  advice, which is why it is worth writing down. (**UNKNOWN:** their omega and GLB formulas are
  images on the Frontiers page and did not render — do not transcribe them from memory.)
- **Do not ship a binomial latent-scale ICC formula yet.** The correct latent-logit-scale ICC for a
  binomial GLMM needs a distribution-specific variance term, which is the entire subject of
  Nakagawa & Schielzeth 2010, *Biological Reviews* 85(4):935-956,
  **doi:10.1111/j.1469-185X.2010.00141.x** — fetch returned **HTTP 402 Payment Required**, so it is
  **UNKNOWN and unread. Attribute no formula to it until someone opens it.**

**The one blocker, and it is cheap to clear: we have never measured our own ICCs.** Every number in
the tables above is a function of the single-document ICC. It needs >= 5 brands x >= 5 documents in
one channel. Highest-priority empirical task in the plan.

### 3.6 Intervals, effect sizes and significance — the reporting layer

Four items, all free, all replacing rather than adding.

#### 3.6.1 Text-level (document-unit) bootstrap as the reporting default

**The finding is decisive and it is a worked demonstration, not an assertion.** Gries 2022, "Toward
more careful corpus statistics: uncertainty estimates for frequencies, dispersions, association
measures, and more", *Research Methods in Applied Linguistics* 1(1):100002,
**doi:10.1016/j.rmal.2021.100002** — **Crossref reports CC BY 4.0, verified, so freely quotable.**
VERBATIM:

> "Many studies to date have argued that the bag-of-words model is inadequate... Consequently,
> regular parametric approaches (e.g., based on binomial distribution) to CIs are problematic, which
> includes the 'standard' prop.test or binom.test applications; similarly, **bootstrapping with the
> word as a sampling unit is also problematic**."

> "the problem is not that point estimates, i.e., the me(di)ans, resulting from bootstrapping are
> problematic... Rather, it is the distribution of the frequencies as reflected in the shape/width
> of the histogram that is quite different. However, **bootstrapping approaches with linguistically
> more meaningful units of texts fare much better**"

His demonstration: word-based intervals for *give* [405, 484] and *given* [327, 401] do **not**
overlap and appear to confirm the hypothesis; the correct text-based bootstrap intervals **do**
overlap, "so massive that ≈50% of the blue bootstrapped values for given are of a kind that are
observed for the red bootstrapped values for give and vice versa". **Same data, opposite conclusion,
purely from the resampling unit.**

**What this does for us.** It supplies the external citation our `K = 1.26` calibration was missing,
*and* it scopes it correctly. `K = 1.26` was derived from a fixed-100-word single-document corpus
(length held constant), so it is the correct correction for **per-document intervals only** and
**must NOT be stacked on top of the brand-level `s_doc / sqrt(K_docs)` rule.** Fix that scoping in
code and docs.

**Minimum data — and this is a genuinely different gate from everything else we ship.** Not
word-limited but **document-limited: >= 10-20 documents for stable quantiles.** A brand with 4,500
words in 5 documents is **worse off** than one with 5,000 words in 50. Surface that in the product,
because it is the gate that actually binds.

**Licence.** None. CC BY 4.0 verified. Pure resampling, no dependency. Adds zero features and zero
dimensions — it changes the *interval*, not the point estimate, so it cannot be redundant.

#### 3.6.2 Cliff's delta, with an add-one permutation p-value

**Effect size.** Cliff 1993, "Dominance statistics: Ordinal analyses to answer ordinal questions",
*Psychological Bulletin* 114(3):494-509, **doi:10.1037/0033-2909.114.3.494** (APA, **not open —
cite only**):

```
delta = ( #{(x_i, y_j) : x_i > y_j} - #{(x_i, y_j) : x_i < y_j} ) / (n_x * n_y)
```

Range [-1, +1]. Four reasons it fits our data, each mechanical: it is **invariant to any monotone
transform**, so it sidesteps the entire "which transform for a bounded skewed rate" argument; it
assumes no distribution and no variance homogeneity; it **handles ties explicitly** (they contribute
to neither count), which is decisive because zero-inflation means massive ties at zero and
tie-mishandling rank statistics are badly biased on our data; and it is **defined and finite even
when one group is entirely zeros**.

**The p-value.** Permutation, Ernst 2004, "Permutation methods: A basis for exact inference",
*Statistical Science* 19(4):676-685, **doi:10.1214/088342304000000396**, with the **add-one**
estimator, which is the entire point of Phipson & Smyth 2010's title, "Permutation p-values should
never be zero", **doi:10.2202/1544-6115.1585**:

```
p_hat = (1 + #{b : |T_b| >= |T_obs|}) / (1 + B)
```

Never `#{...}/B`, which can return exactly 0 and is a claim we cannot support. At B = 9,999 the
floor is 1e-4.

**Ship NO interpretive thresholds.** The circulated |delta| bands (0.147 negligible / 0.33 small /
0.474 medium) trace to Romano et al. 2006, a conference paper that **could not be located or
verified — UNKNOWN**, and they appear to be a rescaling of Cohen's own arbitrary conventions.
Report delta with its interval and the **common-language gloss** ("in 71% of pairwise comparisons,
brand A's documents score higher").

**Do not report the common-language effect size as a second statistic.** `CL = (delta + 1)/2`
exactly — it is literally one number twice, the same class of error as reporting both raw DP and
DPnorm, which Gries shows are identical at R-squared **.9555** against logged frequency. Use CL as
delta's **presentation layer only**. (Source for CL: McGraw & Wong 1992,
**doi:10.1037/0033-2909.111.2.361**; note their original assumes normality, so the nonparametric
Vargha-Delaney A is the one to use, and it is delta rescaled.)

**Minimum data.** Each feature's existing per-document gate. Below **~5 documents per group** the
permutation distribution has fewer than C(10,5) = 252 distinct values, so **report the effect size
with NO p-value** rather than a p-value the design cannot support.

**Licence.** None. ~10 lines of numpy, no licensed dependency. Cliff 1993 is not open (cite only);
Ernst 2004 and Phipson & Smyth 2010 licences are **UNKNOWN** per Crossref — verify via Project
Euclid and De Gruyter before quoting at length, though the formulas themselves are not
copyrightable.

**Rejected: Cohen's d on transformed data.** Two independent objections. (a) d on logit- or
arcsine-transformed rates is an effect size *in transformed units*, and there is no defensible way
to communicate "0.4 standard deviations on the logit scale" to a marketing audience. (b) The
transform must handle zeros, reintroducing the arbitrary-constant problem. No upside to compensate.

Worth having later and cheap: Brunner & Munzel 2000,
**doi:10.1002/(SICI)1521-4036(200001)42:1<17::AID-BIMJ17>3.0.CO;2-U**, because Wilcoxon-Mann-Whitney
assumes equal distribution shapes under the null and our brands differ in variance as well as
location.

#### 3.6.3 Permutation test on the between-brand centroid distance

**We currently have NO valid significance procedure for a multivariate style difference.** Hotelling
1931, **doi:10.1214/aoms/1177732979**, requires `n > p` and multivariate normality — both false for
us. Chen & Qin 2010, **doi:10.1214/09-aos716**, is the high-dimensional parametric alternative;
permutation is simpler and assumption-free.

**The procedure**, under document exchangeability (Ernst 2004):
1. Compute the observed statistic — the Aitchison or shrinkage-Mahalanobis distance between the two
   brand centroids.
2. Pool all documents, randomly relabel into groups of the original sizes, recompute.
3. Repeat B times; `p = (1 + #{permuted >= observed}) / (B + 1)`.

**Permute WHOLE DOCUMENTS, never tokens.** Token shuffling destroys within-document dependence —
the very clustering §3.4 exists to model — and yields an anticonservative p-value.

**Minimum data.** Per document, whatever the underlying features require; the real requirement is
our existing ~25,000-words-per-brand-per-channel budget **plus enough documents to permute**. With
fewer than ~8 per side the minimum attainable p-value is bounded away from significance — **report
that bound rather than a misleading p.** Deterministic given a recorded seed and B.

**Licence.** None. numpy and scipy, both BSD, verified.

#### 3.6.4 General Imposters — significance with a built-in null, and the honest replacement for a confidence interval on a distance

**First, the honest negative result: no published method for confidence intervals on a stylometric
distance could be found**, across Crossref and OpenAlex. That appears to be a genuine gap in the
literature rather than a retrieval failure, though a negative cannot be proven. **UNKNOWN.**

What exists instead, and is well-founded, converts a distance into a **calibrated proportion in
[0,1] with a null**. Koppel & Winter 2013, **doi:10.1002/asi.22954** (origin, closed); full
algorithm from Kestemont, Stover, Koppel et al. 2016, *Expert Systems with Applications*,
**doi:10.1016/j.eswa.2016.06.029** (full text retrieved). STATED, their framing: the question is
"whether two documents are **significantly more similar to one another than other documents**,
across a variety of stochastically impaired feature spaces, and compared to random selections of
so-called distractor authors".

Algorithm: let `x` be the unknown document, `T` the target brand's documents, `I` a pool of
imposters. For k iterations: (1) randomly sample a subset of the **features**; (2) randomly sample a
subset of imposters `I'`; (3) determine whether `x` is closer to any document in `T` than to any in
`I'`. The score is the **proportion of iterations in which `x` was closer to `T`** — automatically
in [0,1], higher meaning more confident.

The internal distance they use, their eq. 2, attributed to Ružička (1958):

```
minmax(a, b) = SUM_i min(a_i, b_i) / SUM_i max(a_i, b_i)          # distance = 1 - minmax
```

It operates on **raw non-negative vectors**, so it needs no reference-corpus mean and standard
deviation — usable where Delta's corpus-relative standardisation is unavailable.

**Why adopt it.** STATED: General Imposters "consistently (in most cases significantly)
outperforms" the direct first-order distance, and "**the bootstrapping greatly reduces the variation
between the different metric-VSM combinations**". That last clause is the point: **it de-risks our
metric choice**, which is exactly the design uncertainty we currently carry.

**Minimum data.** Inherits the floor of whichever distance runs inside it — so ~5,000 words if
Delta-based; on minmax over raw rates treat 2,000+ as the honest floor and **never go below our
654-word CDI gate**. Also needs enough imposter **brands** to sample from: a pool of one or two
makes the proportion meaningless.

**Licence.** Clean — algorithm only, numpy and scipy (both BSD, verified). No lexicon; operates on
whatever feature vector we already compute.

**Two guards.** (1) **Do not hard-code "k = 100 iterations, 50% of features" as though sourced** —
those defaults live in a supplementary Algorithm 1 that was not retrieved. **UNKNOWN.**
Version-record the RNG seed, the imposter pool and k. (2) Guard against **contamination**: an
imposter document actually written by the target brand compromises the method, which the authors say
explicitly. They also drew imposters from *within* the problem set rather than web-crawling,
because crawled imposters "yield results that might be difficult to reproduce exactly" — a
determinism argument that aligns exactly with our constraints.

Complementary and sourced, for feature-set rather than document uncertainty: the `stylo`
bootstrap-consensus-tree idea (Eder, Rybicki & Kestemont 2016, *R Journal* 8(1):107-121,
**doi:10.32614/rj-2016-007**) — perturb the feature set into "non-identical, yet potentially
overlapping frequency bands", run independent analyses per band, and keep only conclusions stable
across >= 50% of runs. Doing both (resample documents AND perturb features) covers the two distinct
uncertainty sources.

### 3.7 Hierarchical FDR for nested hypotheses — stop using Yekutieli

**This overturns a shipped decision, so it is the most consequential item in §3.**

**Why Yekutieli does not apply.** Yekutieli 2008, "Hierarchical false discovery rate-controlling
methodology", *JASA* 103(481):309-316, **doi:10.1198/016214507000001373** (closed). VERBATIM from
the abstract:

> "We discuss methodology for controlling the false discovery rate (FDR) in complex large-scale
> studies that involve testing multiple families of hypotheses; **the tested hypotheses are arranged
> in a tree of disjoint subfamilies**... We provide **a universal bound for the FDR of the
> discoveries in the new hierarchical testing approach, 2 × 1.44 × q**"

Two things are settled. (1) **"a tree of disjoint subfamilies" is an explicit precondition stated in
the abstract, and our subfamilies are not disjoint**: `all_punctuation_rate` contains
`exclamation_rate`; the CDI is a deterministic function of eight rates we also report individually.
(2) **The universal bound is 2 x 1.44 x q ≈ 2.88q**, so at q = .05 the guaranteed FDR bound is
**~0.144, not .05.** Calling hierarchical BH "FDR controlled at .05" would be wrong even where it
applies. **The decision to stop is tier 1 and should land immediately, because we are currently
claiming error control we do not have.**

**What does apply.** Meijer & Goeman 2015, "A multiple testing method for hypotheses structured in a
directed acyclic graph", *Biometrical Journal* 57(1):123-143, **doi:10.1002/bimj.201300253**
(closed — **cite only**; abstract only). VERBATIM:

> "The method is a top-down method that **strongly controls the familywise error rate** and can be
> seen as a generalization of Meinshausen's procedure for tree-structured hypotheses... **the method
> allows for multiple parent nodes and partially overlapping hypotheses**."

**"allows for multiple parent nodes and partially overlapping hypotheses" is verbatim the property
we need and the property Yekutieli lacks.** Our feature set is a DAG, not a tree.

Related and useful: Meinshausen 2008, **doi:10.1093/biomet/asn007**, the tree predecessor, whose
abstract states it has "power comparable to the Bonferroni-Holm procedure on the level of individual
variables and **dramatically larger power for coarser resolution levels**" — [INFERENCE] precisely
the trade we want, because we care much more about "does this brand's punctuation profile differ at
all" than about "is the semicolon rate specifically different". Goeman & Mansmann 2008,
**doi:10.1093/bioinformatics/btm628** (bronze OA — free to read, no reuse licence), states the
method controls FWER "**without any additional assumptions on the joint distribution of the test
statistics used**", which is the assumption-freedom we need given three documented dependence
mechanisms.

**Adoption is tier 2 for a concrete affordability reason:** **no Python implementation of
Meijer-Goeman was located, and the paper is paywalled**, so somebody must buy and read it first. R
`cherry` 0.6-15 is **GPL (>= 2)** (verified via crandb) — copyleft, **do not vendor**. `structSSI`
is **GPL-2** and implements Yekutieli's `hFDR.adjust`, which we are now declining anyway.

**What to do in the interim.**
1. **For the flagship null test** (split one brand's corpus in half, require zero differences): use
   **strong FWER control**, not FDR, because the null test is a *falsification* test. With no
   correction it false-positives ~64% of the time over ~20 features (our own prior computation).
   Meijer-Goeman handles the DAG exactly rather than approximately; until it is implemented,
   Bonferroni-Holm over a pre-registered family is the honest stopgap.
2. **For exploratory brand-versus-brand comparison:** BH over **~6-7 PRE-REGISTERED a priori
   families with one primary feature each**, chosen on theory for their content and informed by the
   participation ratio only for their *number*. **Not** over a fitted factor space — the "reduced
   factor space" option in `BRAND_VOICE_METRICS.md` §5.2 **must be deleted**, because §3.1 shows we
   cannot license the factor solution it presupposes.
3. **Never report an uncorrected p-value at feature level.**

**A distinction our documents do not currently make, and should.** Benjamini & Bogomolov 2014,
*JRSS-B* 76(1):297-318, **doi:10.1111/rssb.12028** (bronze OA, free to read, no reuse licence),
addresses **selective** inference: you look at the data, pick the interesting families, then test
within them. That is a real pattern in our product — a user drills into "punctuation" *because* the
summary flagged it — and if we ship drill-down UI we need Benjamini-Bogomolov to keep the drill-down
honest. It does **not** solve the deterministic-nesting problem, and Meijer-Goeman does not solve
the data-dependent-selection problem. **Both are needed, for different parts of the UI.**

**Licence.** N/A — operates on p-values. Method papers not open; cite only.

### 3.8 Percentile-of-reference scoring, and sentinel-corpus differencing

Two more tier-1 reporting corrections.

#### 3.8.1 Percentile-of-reference, never normal-CDF-of-z

```
score = 100 * F_ref(x)          # F_ref = empirical CDF over a versioned reference set, same channel
```

**Why the z-based alternative is provably broken on our own measured data.**
`09-completeness-critique.md` §1.2 already established that SD-scaling **degenerates on
near-zero-variance variables** (NYT `Apostro` mean 0.00, SD 0.04, producing the indefensible
1540.12 and 348.55 swing values). **A z-based score inherits that defect exactly; percentile has no
SD in the formula.** Two further defects: under skew, `Phi(z)` mis-states the percentile in a
direction that **varies by feature**, so two features on the "same" 0-100 scale would not mean the
same thing, silently destroying the cross-feature comparability that is the entire reason for a
common scale (our rates cross Fabrigar's own "skew > 2; kurtosis > 7" severity threshold); and
`Phi` **saturates** beyond |z| ≈ 3, discriminating exactly where it matters least.

**Ship with all five guards, none optional.**
1. **Mid-rank ties:** `(#below + 0.5 * #equal) / N`. Without this, every brand with zero exclamation
   marks gets a different score depending on tie-breaking order — **a determinism violation**, and
   zero-inflation makes it common.
2. **Round to `100/N_ref`** and print `N_ref`. With 50 reference brands the finest distinguishable
   step is 2 points; reporting "63" from a 50-brand reference implies precision that does not exist.
3. **Always show the raw rate alongside.** Percentile hides magnitude: the 50th-to-60th gap may be
   trivial in raw units while the 95th-to-99th is large.
4. **Always name the versioned reference**, e.g. "82nd percentile vs `ref-web-2026Q3 (N=87
   brands)`". A score without its reference identifier is not a score. Percentile scoring is *less*
   reference-sensitive than z-scoring (ranks rather than moments) but it is not immune.
5. **Report "at or beyond reference range"** instead of 0 or 100 — extrapolation is undefined.

**And one gate that must be wired to §3.5:** a percentile score is a point estimate and inherits the
reliability of the underlying brand mean. **A 0-100 score computed from a brand mean whose `R_k` is
0.4 must not be displayed at all**, however pretty the gauge. Otherwise §3.8 becomes a machine for
laundering unreliable estimates into confident-looking numbers — the failure mode most likely to
actually happen in a product.

**Minimum data.** Inherits the feature's own gate, plus a reference set large enough that
`100/N_ref` is a defensible display resolution.

**Licence.** None. Empirical CDF is numpy. The continuous-norming upgrade, if display resolution ever
becomes binding, is Lenhard, Lenhard & Gary 2019, *PLOS ONE* 14(9):e0222279,
**doi:10.1371/journal.pone.0222279**, **licence VERIFIED CC-BY-4.0** — it fits a smooth percentile
surface, gaining resolution from a smoothness assumption, at the cost of introducing model choice
into the score. A real trade-off, not a free win.

**Do not read Beasley, Erickson & Allison 2009, "Rank-based inverse normal transformations are
increasingly used, but are they merited?", doi:10.1007/s10519-009-9281-0, as licensing a
rank-then-normalise hybrid.** It is the standard citation *questioning* whether that is merited, it
is **UNREAD**, and somebody must read it before we adopt any such scheme.

**Why this composes rather than adds.** It replaces the score. And it composes with §3.6.2: Cliff's
delta is itself a percentile-style statistic, so the score and the effect size speak the same
language.

#### 3.8.2 Sentinel-corpus differencing — separating real drift from instrument drift

**[INFERENCE] throughout. No published source addressing this for text instruments was found, and
the researcher correctly declined to borrow authority for it.** Structurally it is
difference-in-differences with the sentinel as the never-treated control unit. Movement on a frozen
corpus is instrument drift **by construction** — a definitional identification, not a statistical
inference — and that is what makes it strong despite having no citation.

**The procedure.**
1. Freeze a **sentinel corpus**: a fixed, never-changing set of documents spanning the registers we
   operate in.
2. Score it with **every** release of the instrument.
3. Any movement on the sentinel is **instrument drift**, because the text did not change.
4. Any movement on live brand corpora **not** accompanied by sentinel movement is **real drift**.
5. Report **`Delta_observed - Delta_sentinel`** as the drift estimate.
6. **Gate releases on it:** if the sentinel moves by more than the smallest brand-level difference we
   claim to detect, the release is **not shippable as a continuation of the previous time series**.
   Re-baseline with a **visible discontinuity** rather than shipping a continuous chart that is
   lying.

**Why this is urgent rather than nice-to-have.** Without it, the first spaCy model bump silently
invalidates every drift chart we ship — and we already know this bites, because **tokenization moved
`BigWords` by 13.97 percentage points**, two to five between-register standard deviations, far more
than any real brand difference.

**Minimum text length.** Sentinel documents must **each** clear the gates of **every** feature being
monitored, so **>= ~2,558 words each** for the closed-class rates.

**Licence.** None. One corpus and one CI job, no new dependency.

**Answers a question no control chart can answer**, and nothing else in the plan addresses it.

#### 3.8.3 On the rest of the drift stack — deliberately deferred, with one real defect named

The control-chart question is genuinely unresolved and padding it would be dishonest. Shewhart, CUSUM
(Page 1954, **doi:10.1093/biomet/41.1-2.100**), EWMA (Roberts 1959,
**doi:10.1080/00401706.1959.10489860**) and multivariate EWMA (Lowry, Woodall, Champ & Rigdon 1992,
**doi:10.1080/00401706.1992.10485232**) are standard, deterministic and cheap; a dynamic linear model
with Bayesian monitoring (West & Harrison 1986, **doi:10.1080/01621459.1986.10478331**) is a better
theoretical fit for a *slowly drifting* profile. **But we have no published average-run-length or
detection-delay figures for psycholinguistic rate time series to calibrate either against**, so
switching would trade a method calibrated in other fields for an uncalibrated one.

**One defect worth naming now, because it matters more than the Bayesian-versus-frequentist
question.** Brand copy is strongly autocorrelated (campaigns, seasons, one copywriter for months),
and applying a Shewhart or EWMA chart to autocorrelated data produces **massively inflated
false-alarm rates** — the classic result of Montgomery & Mastrangelo 1991,
**doi:10.1080/00224065.1991.11979321**, and Alwan & Roberts 1988,
**doi:10.1080/07350015.1988.10509640** (both closed). The fix in that tradition is to fit a
time-series model and **chart the residuals**, not the raw series.

Also note: **Bayesian online changepoint detection (Adams & MacKay,
doi:10.48550/arXiv.0710.3742) is the wrong tool for our stated problem.** It detects *abrupt*
changepoints; a slow drift has no changepoint to find. It is the right tool for "did they hire a new
agency in March", which is a real and different question. Its **licence is ambiguous** — the abstract
page's "view license" link points to arXiv's assumed licence for 1991-2003 submissions, not a
Creative Commons licence, which is odd for a 2007 submission. Cite, do not reproduce.

If any of this is built later, the clean deterministic combination is: a local-level DLM per feature
per brand-channel with **fixed, pre-specified** variances (a Kalman filter with fixed
hyperparameters is a deterministic recursion, no MCMC), charting standardised one-step forecast
errors; MEWMA over the vector of those errors for coordinated small drift; and **PELT** (Killick,
Fearnhead & Eckley 2012, **doi:10.1080/01621459.2012.737745**, green OA preprint at
arxiv.org/pdf/1101.1438) offline per release for abrupt regime changes, via Python `ruptures` 1.1.10
(**BSD-2-Clause**, verified via PyPI) — exact, O(n), deterministic and permissively licensed.

---

## 4. What we deliberately reject, and why

Grouped by failure mode, because the failure modes recur.

### 4.1 Redundant with formality — the F-score failure mode, repeated

Our precedent is fixed: the Heylighen-Dewaele F-score correlates **r = 0.984** with our CDI and
performs *worse* against human ratings (Spearman 0.16-0.35), so we rejected it. Three further
published parameterisations of that same axis now join it.

- **Biber Dimension 1 ("Involved versus Informational Production").** MEASURED **r = -0.9811** with
  our CDI on the 117-variable x 16-register norm matrix. This is not coincidence: D1's positive pole
  is private verbs (+0.962), *that*-deletion (+0.909), contractions (+0.902), present tense (+0.864),
  second-person pronouns (+0.860), analytic negation (+0.778), first-person pronouns (+0.744);
  its negative pole is nouns (-0.799), word length (-0.575), prepositions (-0.540), TTR (-0.537),
  attributive adjectives (-0.474). Our CDI is `30 + article + prep - ppron - ipron - auxverb - conj -
  adverb - negate`. **These are the same variables with the same signs.** D1, the F-score and PC1 of
  the norm matrix (28.5% of variance) are three published parameterisations of one axis we already
  ship. Reporting both would be reporting one number twice.
- **Self-mention rate.** MEASURED **r = 0.985** against our shipped i/we pronoun rate (means 1.226
  versus 1.150). Hyland's self-mention adds only 7 noun phrases ("the author", "the researchers") on
  top of 8 pronouns we already count. Fatal on our own precedent.
- **The Biber amplifier-minus-downtoner contrast.** Same construct family as §2.2.2's certainty
  contrast (both are signed graduation contrasts; cross-correlations 0.213 and 0.236), but worse on
  every axis: `N_req` **4,686** and **5,136** per component versus 649 for the certainty contrast,
  MEASURED **58-62% zero-rates** at 400 words, and no published register evidence in both directions.
  **Keep the Hyland-derived certainty contrast, reject the Biber contrast.**

### 4.2 Redundant with sentence length — the largest single reject cluster

- **Mean dependency distance (MDD)**, and this one **fails analytically, which is worse than failing
  empirically.** Ferrer-i-Cancho & Liu 2014, *Glottotheory* 5(2):143-155,
  **doi:10.1515/glot-2014-0014** (all rights reserved; cite only), Eq. 8, STATED verbatim: **"Eq. 8
  indicates that the mean dependency length is a perfect function of the mean sentence length under
  the null hypothesis."** The closed forms:

  ```
  E[<d> | n] = (n + 1) / 3        (random linear arrangement)
  E[d]       = ( E[n] + 1 ) / 3   (their Eq. 8, pooled over sentence lengths)
  E[D]       = ( E[n^2] - 1 ) / 3 (their Eq. 11)
  ```

  We already ship the **full** sentence-length distribution. MEASURED **r = +0.666** with mean
  sentence length. And it fails empirically too: it separated two deliberately contrasted registers
  by **1.3%** (informational 2.179 versus involved 2.207) while drifting **+110.2%** under a
  segmentation perturbation we know occurs in our input (18-sentence passage with periods removed
  collapsed to 4 sentences and MDD doubled; the noisy PDF chunk read MDD 16.09 uncapped, 3.13 at a
  40-word cap). **Signal-to-artefact is inverted.** The published register numbers that do exist —
  Liang, Fang, Lv & Liu 2017, *Frontiers in Psychology* 8:2132, **doi:10.3389/fpsyg.2017.02132**
  (CC-BY, our citable formula source): translation **3.345** > simultaneous interpreting **2.989** >
  consecutive interpreting **2.782**, F(2,27) = 73.94, eta-p-squared 0.846 — are production **modes
  of translated political speech**, not written registers, and their between-mode range of ~0.56 MDD
  units is **~4x smaller than the measured segmentation artefact of ~2.06**. MDD is precise early
  (~377 words for 8.7% relative SE); it is simply measuring the wrong thing, which makes it the most
  instructive failure in the submission.
- **The rest of the dependency-distance and tree-shape family**, on the same grounds: **median DD**
  (+100% segmentation drift), **p90 DD** (+75%), **parse tree depth** (MEASURED r = +0.620 with
  sentence length, structurally length-coupled since depth over n nodes is bounded between log n and
  n, and **no published register evidence found — UNKNOWN, which is itself a reason not to ship it**),
  **branching factor** (reduces to `(n-1)/n_nonleaf`, an arity restatement determined by the
  part-of-speech mix we already measure), **subordination nesting depth** (MEASURED source labels
  occur at 6.8-9.5 per 1,000 words, so depth >= 2 is mostly zeros on brand copy).
- **Adjacent-sentence lexical overlap.** MEASURED **r = 0.899** with mean sentence length — longer
  sentences contain more content words so they overlap more. A sentence-length proxy in a cohesion
  costume.
- **Lexical repetition rate `1 - V/N`.** MEASURED **r = 0.884** with mean sentence length and
  **-0.763** with the coefficient of variation. Also raw-TTR arithmetic, which our design already
  forbids.
- **Mean absolute successive difference** of sentence lengths. MEASURED **r = -0.878** with mean
  length, **+0.824** with CV.
- **Every scale-free sentence-length variation statistic.** MEASURED drift from 30 to 800 sentences:
  standard deviation **+53.1%**, coefficient of variation **+39.3%**, von Neumann ratio **-49.6%**,
  Gini **+35.2%**, quartile coefficient of dispersion **+42.6%**. Everything drifts, *including* the
  ones that are scale-free by construction, because the sentence-length distribution is heavy-tailed
  so larger samples keep discovering longer sentences. And the negative evidence from our own corpus
  is strong: Grieve 2007 Table 2 ranks sentence-length profiles at **8/14/24/38/45/54/70** across
  40/20/10/5/4/3/2 candidate authors against **63/72/80/87/89/92/95** for the best method, with the
  verbatim commentary that single-measurement word- and sentence-length algorithms "would appear to
  be of **little use to investigators of authorship**", diagnosed as: "a text is composed of far more
  words than sentences, and hence any measurement of word-length will be based on far more
  observations than any measurement of sentence-length". **Sentences are a scarce observation.** We
  already ship the binned sentence-length *distribution*, which is the correct treatment of this
  construct, and no published measure of sentence-length *variation as a style construct* could be
  found — searches returned nothing usable. **UNKNOWN, probably genuinely absent.**
- **Raw `compound` (noun-noun compounding) rate.** MEASURED **r = +0.92** with plain noun rate. Ship
  only the premodifier composition `compound/(compound+amod)`.
- **`pre_per_noun` alongside `post_per_noun`.** MEASURED r = +0.60 and +0.779 between them. ~0.2
  extra effective dimensions for a full multiple-comparison penalty. Ship one.

### 4.3 Licence-encumbered

- **L2SCA — Lu's 14 syntactic complexity measures. BLOCKED at every layer, verified rather than
  assumed.** L2SCA itself states **no licence anywhere** on Lu's distribution page — and
  no-licence-stated is **more** restrictive than GPL, not less: default copyright, no grant. It
  calls the **Stanford Parser**, which states verbatim "The parser is available for download,
  licensed under the GNU General Public License (v2 or later)", that "For distributors of proprietary
  software, commercial licensing is available", and that it "**does not allow its incorporation into
  any type of distributed proprietary software**". Every reimplementation is copyleft: **NeoSCA
  GPL-3.0** (raw LICENSE fetched), **TAASSC GPL-3.0**, `cburst/sentenceanalyzer` **GPL-2.0**.
  Primary sources for the measures are Lu 2010, **doi:10.1075/ijcl.15.4.02lu**, and Lu 2011,
  **doi:10.5054/tq.2011.240859**. (See §4.4 for the independent reason it is rejected anyway.)
- **MAT and MFTE as dependencies.** Both **GPL-3.0**, verified by fetching the actual LICENSE (MAT's
  is 674 lines of verbatim FSF GPLv3). Useful as reference implementations to *read*; not to ship.
  MAT is additionally Windows-only and needs Java.
- **`stylo` (R).** **GPL (>= 3)**, verified in the CRAN DESCRIPTION. Read for reference semantics,
  do not vendor.
- **`zCompositions` (R).** **GPL-2 | GPL-3**. Reimplement the published short formula instead.
- **`cherry` (R).** **GPL (>= 2)**. Same treatment.
- **`glmmTMB` (AGPL-3), `brms` (GPL-2), `betareg` (GPL-2 | GPL-3), `psych` (GPL >= 2), `pingouin`
  (GPL-3), `factor-analyzer` (GPL-2), CRAN `entropy` (GPL >= 3).** All verified. The Python
  Apache-2.0/BSD stack (PyMC, NumPyro, ArviZ, scikit-learn, scipy, numpy, statsmodels, ruptures)
  avoids the entire cluster.
- **Warriner VAD (CC BY-NC-ND), NRC without a paid licence, Personal Values Dictionary (CC BY-NC),
  Brysbaert concreteness (publisher reserves rights)** — already blocked, unchanged.
- **The Liu et al. opinion lexicon**, reached via ConvoKit's `politeness_api` (2,006 positive and
  4,783 negative items): licence **UNKNOWN, treat as blocked**. Use `politeness_local` (Fu et al.
  2020, **doi:10.18653/v1/2020.emnlp-main.416**) instead, which was grepped and confirmed **not** to
  import it.
- **NSB entropy.** Not licence-blocked as such, but it has no closed-form estimator and the CRAN
  route shells out to an **external unversioned C++ binary from SourceForge** — not something we can
  pin and hash, so it fails constraint 7 outright.

### 4.4 Constructs that do not apply to our input class

- **L2SCA again, on grounds independent of the licence.** MEASURED on 18 realistic marketing lines:
  **50% had a nominal ROOT** (T-unit undefined), **28% were fully verbless**, and **44% yielded ZERO
  T-units**, collapsing the denominator of **8 of the 14** measures. Failing cases include
  `Faster checkout.`, `Zero fees.`, `One plan. All features. No surprises.`, `Your data, your
  rules.`, and `The platform that scales with you.` — the last has a finite verb but as a relative
  clause under a nominal ROOT, so it is not a T-unit either. Unlike passive rate, where the fix is to
  report the verbless fraction separately, **there is no fix here: the construct does not apply to
  headline-driven copy.** The denominator is *undefined*, not imprecise. And the field's own senior
  register scholar counter-evidences the measures anyway — Biber, Gray & Poonpon 2011,
  **doi:10.5054/tq.2011.244483**, STATED verbatim: T-units and clausal subordination "have not proven
  to be effective discriminators of language proficiency differences", and "**most clausal
  subordination measures are actually more common in conversation than academic writing**", i.e.
  these point the *opposite* way from the formality axis we already measure. The measures are ideas
  and not copyrightable so a clean-room reimplementation is legally available — **do not do it.** The
  one salvageable fragment is the **finite/non-finite clause ratio**, which avoids the T-unit; it
  belongs with the clause-type inventory, which is itself gated at ~3,000-6,200 words with `ccomp` at
  MEASURED **r = -0.760** against the CDI proxy, uncomfortably close to our 0.8 line.
- **Appraisal Theory (ATTITUDE / ENGAGEMENT / GRADUATION).** No closed-class item list exists; its
  distinctions (affect versus judgement versus appreciation) are context-dependent in ways a lexicon
  cannot resolve; Read & Carroll 2010, **doi:10.1007/s10579-010-9135-7**, built a hand-annotated
  gold standard and STATED "**Although the annotation task is difficult**, there are many instances
  where the annotators agree"; and the current automation path is an LLM (a 2024 LAW workshop paper,
  **doi:10.18653/v1/2024.law-1.11**, uses ChatGPT for exactly this), which constraint 6 forbids in
  the scoring path. **It cannot be made deterministic.** Its vocabulary is useful for naming things
  in a report; its coding scheme is not shippable.
- **Interactive metadiscourse (frame markers, endophoric markers).** "See Figure 3" and "in this
  section" presuppose a long structured document. Brand copy is short and unsectioned. Transitions,
  the one applicable member, overlap our shipped `conj` rate.
- **Biber's 8 text types / "closest text type" label.** VERIFIED, the centroids as hard-coded are
  visibly **rounded to integers and halves** (they are read off published plots, not exact), and the
  distance is **unweighted Euclidean over dimensions whose scales differ ~6x** (D1 spans ~65 units,
  D2 ~10), so **D1 determines the assigned type almost by itself**. Plus a 1961 register space that
  excludes marketing copy entirely.
- **Biber Dimensions 3, 5 and 6 at document level.** VERIFIED from the norm table: built almost
  entirely from features with normative means below 0.5 per 100 words (TOBJ 0.08, WHOBJ 0.14, PIRE
  0.07, PASTP 0.01, BYPA 0.08, THAC 0.03, OSUB 0.10, CONJ 0.12). At 1,000 words the expected count
  for several is **0 or 1**. Corpus-level instruments at best.
- **Sample-standardised MDA (`mda()` / `mda_loadings()`).** Refits the factor solution on our data,
  so scores are not stable across corpus versions — incompatible with a frozen instrument. Note this
  variant was proposed **twice**, by two research streams as two separate items; keep only the
  fixed-published-norm projection regime of §3.1.
- **Nominalisation suffix density as specified.** MEASURED: the naive `-tion/-ment/-ity/-ness/-ance`
  rule had a **100% false-positive rate** on a 57-word trap set (*station, nation, ration, mention,
  function, condition, option, element, moment, document, comment, city, quantity, entity, business,
  witness, finance, distance, chance, balance, instance, audience, science, experience, image,
  message, village, picture, future, nature, culture, figure, measure, total, real, local, final,
  normal, signal, deal, goal, metal, animal*); requiring `pos_ == "NOUN"` removed only **8 of 57**.
  Recall was perfect (28/28), so it is a **high-recall, zero-precision** filter. Worse for us
  specifically, because commerce vocabulary is dense in exactly the trap words. And MEASURED, spaCy
  exposes **no derivational morphology at all** — `token.morph` for *implementation*, *reliability*,
  *alignment*, *governance* returns `Number=Sing` and nothing else, and the lemma is the noun itself.
  So a morphological analyser or derivational lexicon is required. CELEX is **UNKNOWN but presumed
  LDC-restricted**. The one promising clean path is **WordNet 3.0 derivationally-related-forms
  pointers** (permissive, and `en_core_web_sm`'s own metadata already lists WordNet 3.0 among its
  sources) — **coverage untested; this is the highest-value untested follow-up in the syntax stream.**
  Published per-register nominalisation rates are **UNKNOWN** (Biber 1988 is a book; the tables were
  inaccessible; no numbers are quoted anywhere in this plan).

### 4.5 Needing more text than brands have, or drifting with length

- **Word-level Shannon entropy, under any estimator. The single most important negative result in
  the information-theory stream.** MEASURED, 40 contiguous windows, nats, 336 -> 10,000 words:
  naive ML **+32.2%**, Miller-Madow **+27%**, Chao-Shen **+22.6%** (5.408 -> 6.630), Grassberger
  similar. **The corrections shift the level by ~0.5 nats but do not remove the length dependence,
  because the problem is not small-cell bias — the support itself grows without bound with N via
  Heaps' law. No bias correction can fix a measure whose alphabet is unbounded.** And this is
  corroborated by the field's own reference study: Bentz, Alikaniotis, Cysouw & Ferrer-i-Cancho 2017,
  *Entropy* 19(6):275, **doi:10.3390/e19060275** (CC BY 4.0, Crossref-verified), abstract STATED
  verbatim, listing our exact problem first among the things that must be dealt with: "to tackle some
  of the major conceptual and practical problems of word entropy estimation: **dependence on text
  size, register, style and estimation method**". (For the record, the correct estimator *if* one
  ever ships a bounded-alphabet entropy is **Chao-Shen**, per Hausser & Strimmer 2009's own
  comparison at p = 1000 cells under a Zipf-type power law: "The maximum likelihood and Miller-Madow
  estimators perform worst... **the bias correction of the Miller-Madow estimator is not particularly
  effective**", while "The NSB, the Chao-Shen and the shrinkage estimator all are statistically very
  efficient". So **Miller-Madow is rejected on the author's own evidence.**)
- **Zipf exponent.** MEASURED **-22.2%** drift, and STATED by Moreno-Sánchez, Font-Clos & Corral
  2016, *PLoS ONE* 11(1):e0147073, **doi:10.1371/journal.pone.0147073** (CC BY 4.0) on 31,075
  Gutenberg texts: **only ~40% of texts are compatible with a power law** at the 0.05 level (~15%
  for their f1; 2.7% accepted by both), and they report a **decreasing trend of beta with text
  length verified not to be a fitting artefact**. So on ~60% of brand corpora the number would be a
  fit to a distribution that is not there, and shipping it with a goodness-of-fit gate would mean
  refusing on most inputs. Also note two methodological corrections worth recording: the right object
  is the exponent of the **frequency distribution, not the rank-frequency curve** (rank "is not a
  true random variable" since ranks are assigned after seeing the text), and log-log least squares is
  **published-wrong** — use the exact discrete MLE, Clauset, Shalizi & Newman 2009,
  **doi:10.1137/070710111**, Eq. 3.5 `L(alpha) = -n ln zeta(alpha, x_min) - alpha SUM_i ln x_i`,
  because their continuous approximation Eq. 3.7 is "accurate to about 1% or better provided
  x_min ≳ 6" and word-frequency fitting wants `x_min = 1`.
- **Heaps / Herdan exponent.** MEASURED **-8.1%** drift — best in that subsection but ~10x MATTR's.
  And redundant in construct: the Heaps exponent *is* a vocabulary-growth parameter and we already
  ship MATTR-50 and MTLD, which are explicitly designed to be length-robust. Grieve 2007 Table 3
  measured Herdan's C — the Heaps exponent under another name — at **7/14/25/42/49/59/73**, mid-table
  at best. Tweedie & Baayen 1998, **doi:10.1023/A:1001749303137**, is the canonical treatment of
  exactly this "constants that aren't constant" problem. Do not spend a dimension on it before MTLD
  is shown insufficient.
- **Compression ratio.** MEASURED drift 336 -> 10,000 words: gzip **-29.3%**, bz2 **-37.5%**, lzma
  **-41.4%**. Essentially a length meter, with no published correction.
- **Normalised Compression Distance with gzip.** MEASURED, and this is a hard mechanical failure:
  `NCD(x,x)`, which must be 0, jumps from **0.034 to 0.95 between 32 KB and 60 KB** input — the
  DEFLATE 32 KB sliding window. Past that the compressor cannot see the repetition, `C(xx) ≈ 2 C(x)`
  and NCD -> 1. **A 25,000-word brand corpus is ~150 KB, squarely in the broken regime.** bz2 has a
  constant ~0.26 idempotency error; lzma is best (<= 0.014, improving with size). Separately, gzip's
  default embeds a timestamp in the header and is therefore **not deterministic** without
  `mtime=0` — a real trap — and zlib is a *system* library so its version would have to enter the
  instrument hash. And MEASURED discrimination: below **~2,000 bytes (~350 words) NCD has no signal
  at all and can invert** (same-doc 0.8212 versus cross-doc 0.8141, wrong sign). Definition for the
  record, Cilibrasi & Vitányi Eq. 3.1: `NCD(x,y) = [C(xy) - min{C(x),C(y)}] / max{C(x),C(y)}`; the
  normality axioms are in Li, Chen, Li, Ma & Vitányi 2004, **doi:10.1109/TIT.2004.838101**, and their
  own caveat is telling: "**in our experiments gzip and bzip2 achieved NCD's above 1**, but PPMZ
  always had NCD at most 1". Also relevant: Grieve 2007, the study we already use for feature
  ranking, **does not include a compression method in its 34-method ranking**, so we have no in-corpus
  evidence it beats what we ship, and we do have evidence the word+punctuation profile ranks **1st of
  34 at 63%**.
- **Naive dispersion measures (DP, DPnorm, range, IDF, VC, Juilland's D, Rosengren's S).** Rejected
  on their own author's evidence. Gries 2022, *Journal of Second Language Studies* 5(2):171-205,
  **doi:10.1075/jsls.21029.gri**, R-squared for predicting each dispersion measure from **logged
  frequency alone**, Brown corpus, with his own note that "none of the values is < 0.8": VC .8073,
  Juilland's D .8074, SD .8524, KLD .8727, CARRD2 .8729, IDF .9035, KLDnorm .9235, Rosengren's S
  .9440, **DP .9555, DPnorm .9555**, range .9619. His framing, verbatim: "how can we interpret
  something in terms of dispersion if our measure is actually 0.9-correlated with something else
  (frequency)…?" **This is our redundancy constraint arriving from outside, and DP at R-squared .9555
  is the dispersion analogue of the F-score at r = .984.** (The fix, **DPnofreq**, exists and is a
  four-step min-max rescale against the greedily-computed lowest and highest DP attainable at that
  frequency — worked reference values, Brown corpus, both words at frequency 37: *enormous* 0.03638,
  *staining* 0.99886, versus raw DP 0.92799 and 0.99800. It is corpus-level only, needs >= 20 corpus
  parts plus 25,000 words, and is **promising-needs-work**, not shipped. Gries's own preferred
  measure `D_KL(P||Q) = SUM_i P_i log2(P_i/Q_i)` with `DKL_norm = 1 - e^{-D_KL}` is "least correlated
  with frequency" at R-squared .6612 on the complete BNC, which is the one member of the family worth
  revisiting.)
- **Word recurrence-time burstiness** (Altmann, Pierrehumbert & Motter 2009,
  **doi:10.1371/journal.pone.0007678**, CC BY 4.0; stretched-exponential
  `f_beta(t) = a beta t^{beta-1} e^{-a t^beta}`, fitted beta in [0.2, 0.9]) requires many recurrences
  **per word**, so it needs far more text than brands have. Katz 1996's k-mixture formula is
  **UNVERIFIED** (paywalled, not obtained, and deliberately not reconstructed from memory); Goh &
  Barabási 2008's `B = (sigma-m)/(sigma+m)` form is likewise **UNVERIFIED** (PDF text extraction
  failed on the definition block) and is not relied on.
- **Shared-knowledge appeals** as a per-text rate. MEASURED statistically independent of all three
  shipped engagement features (|r| < 0.02) — but **86.4% zeros** at 400 words. Independent and
  unusable except in aggregate.
- **Attitude marker rate** in the per-asset product — 44.6% zeros at 400 words (see §2.3; on the
  bench, not rejected).
- **Exploratory factor analysis on our own corpus** (§3.1) — two orders of magnitude short on N.

### 4.6 Two internal-consistency rejects that are easy to get wrong

- **textdescriptives' `entropy`, `perplexity` and `per_word_perplexity` fields.** These are **not**
  document entropy or language-model perplexity. Per the official docs, entropy is "the Shannon
  entropy of the text using the `token.prob` as the probability of each token" — spaCy's **static
  lexeme unigram probabilities from lookup tables**, i.e. a corpus-frequency-weighted average, not a
  property of the text's own distribution, and NaN without `en_core_web_lg`. The docs additionally
  write `PPL(X) = e^{-H(X)}` while their own worked example (H = 0.288195 -> PPL = 1.334017) is
  consistent with `e^{+H}`. **Do not use these three fields.** (textdescriptives itself remains fine
  and its **Apache-2.0** licence is verified by fetching the LICENSE file; only these three fields
  are the problem.)
- **Reporting both a statistic and its own linear rescaling.** Cliff's delta and the common-language
  effect size (§3.6.2); raw DP and DPnorm; the Biber contrast and the Hyland contrast. In each case
  it is one number twice.

---

## 5. Sequencing

Costs below are stated in the two currencies that actually bind: **words per brand per channel**, and
**validation work**. "No new gate" means the item introduces no length requirement beyond what the
instrument already imposes.

### Phase 0 — free corrections, no new measurement, land immediately

These cost no words at all and remove claims we cannot currently support.

| Item | Word cost | Validation work |
|---|---|---|
| **Stop calling Yekutieli hierarchical BH "FDR controlled at .05"** (§3.7) | none | none — it is a documentation and claim correction |
| **Delete the "reduced factor space" correction option** from `BRAND_VOICE_METRICS.md` §5.2 and `ARCHITECTURE` §7 (§3.1) | none | none |
| **Delete "compositional" as a description of the full ~30-vector** (§3.3), replacing it with bounded / skewed / zero-inflated / partially overlapping | none | none |
| **Scope `K = 1.26` to per-document intervals only** in code and docs; stop any stacking on `s_doc/sqrt(K_docs)` (§3.6.1) | none | one unit test asserting the two are never composed |
| **Swap Cohen's d for Cliff's delta + add-one permutation p, with no interpretive thresholds** (§3.6.2) | none | ~10 lines of numpy plus tests; one reporting-copy rewrite |
| **Swap z-based 0-100 for percentile-of-reference with all five guards** (§3.8.1) | none, but needs `N_ref` printed | determinism test on the mid-rank tie rule; a reference-set version register |

**Why first:** every item is a defect we are currently shipping, none needs a corpus, and two of them
(Yekutieli, reduced factor space) are claims of error control and dimensionality we do not have.

### Phase 1 — the measurement floor, and the two cheap dimensions

| Item | Word cost | Validation work |
|---|---|---|
| **Sentinel corpus + differencing** (§3.8.2) | one fixed corpus, **>= ~2,558 words per sentinel document** | build the corpus; one CI job; one release gate; a re-baselining UI affordance |
| **Measure our own ICCs per feature** (§3.5) | **>= 5 brands x >= 5 documents** in one channel, each clearing its feature's gate | the single highest-priority empirical task; a few hours of compute |
| **Document-unit bootstrap as the reporting default** (§3.6.1) | **>= 10-20 documents** — a new *document-count* gate, and the one that actually binds | surface the document-count gate in the product; deprecate word-count-only messaging |
| **Narrativity axis, `z(focuspast) + z(shehe)`** (§2.1.2) | **1,877 words — no new gate**, it is `focuspast`'s existing gate | pin the pybiber version and archive its LICENSE; flag the Apache-fragment defect to LegalPrecedent; verify the per-100 versus per-1,000 unit rescale; write the "descriptive placement only" reporting guard |
| **Prepositional attachment share** (§2.1.1) | **~950 words**, gated on effective sentence count after block-segmentation | **redo the register test on real brand copy — the 4x figure rests on n = 2 and must not ship as-is**; add the low-`NOUN`-count refusal |
| **Permutation test on the between-brand centroid distance** (§3.6.3) | existing 25,000-word budget **plus >= ~8 documents per side** | implement whole-document permutation; record seed and B; implement the attainable-p-floor report |

**Why this order inside the phase:** the ICC measurement and the sentinel corpus are prerequisites
for everything downstream (the ICCs turn every length gate into a reliability statement; the sentinel
makes every drift number honest), and both are cheap. The two measurements are last within the phase
because both are validation-gated, and the prepositional split's validation is a genuine gate rather
than a formality.

### Phase 2 — the stance family and the structural holes

| Item | Word cost | Validation work |
|---|---|---|
| **Personal-aside rate** (§2.2.1) | `N_req` **UNKNOWN**; empirically the cheapest candidate (13.6% zeros at 400 words) | (a) sensitivity analysis on the >= 10-character threshold; (b) derive a **bootstrap `N_req`** — the span-based distribution is not token-binomial. Both small; then promote to tier 1 |
| **Certainty contrast** (§2.2.2) | **~649 words** | LegalPrecedent sign-off on the Bloomsbury-derivative question; a documented precedence rule for the 5 cross-category duplicates; **validation against human ratings, because the contrast operation is ours and has zero published discriminating power** |
| **Epistemic hedge rate** (§2.2.3) | **~2,223 words**; reportable per brand corpus, cautious at 500-1,000, never for a single short asset | a **product decision** on whether the 0.70 Spearman-Brown ceiling is acceptable for a reported number; implement the three disambiguation guards; re-measure all correlations on real brand copy |
| **Attributive adjective density** (§2.2.4) | **~1,500 words** | find an external validity anchor, or ship it as neutral structural description and never label it complexity or formality |
| **Post-modifier load per noun** (§2.2.5) | **~1,230 words**; refuse on low `NOUN` count | re-measure the 6.7x register separation **outside academic prose**; ship `post_per_noun` only, drop `pre_per_noun` |
| **Beta-binomial GLMM with frozen variance components** (§3.4) | improves on the current hard refusal — sub-gate documents still contribute, shrunk; but **>= 5 documents per brand is a hard floor** | build-time fit harness; freeze and version `sigma2_brand`, `sigma2_within`, `phi_j`, `mu_grand`; bit-reproducibility test on the scoring path; Harrison's free OLRE comparison |
| **Buy and read Meijer & Goeman 2015, then implement** (§3.7) | none | paper purchase; a top-down DAG sequential-rejection implementation in Python (none exists); interim Bonferroni-Holm over pre-registered families |

**Note the dependency:** the beta-binomial model ships **only on top of the build-time freeze**;
without it, it violates constraint 7. And §3.5's reliability numbers become *real* rather than
hypothetical only once §3.4's variance components exist, so these two are one work item in practice
even though they are two sections here.

### Phase 3 — centroid-relative distance, which is a different product surface

| Item | Word cost | Validation work |
|---|---|---|
| **Cosine Delta for direction** (§3.2) | **5,000 words minimum, 10,000 to be safe** — the hardest constraint in the plan; hard-gate off for CTAs, subject lines and most single assets | settle the open empirical question: **does Delta on ~30 curated features behave like Delta on 2,000 MFW?** Untested, and n_w = 10-30 was the *worst* region of the published curves. Strongly consider building a genuine 300-2,000 MFW function-word vector so n_w lands in the validated regime |
| **Shrinkage-Mahalanobis for magnitude** (§3.2) | same floor as its input features; binding constraint is **reference document count n relative to p** | report the condition number of `S*` with every score; implement the ill-conditioned **refusal**; use ILR never CLR on any compositional sub-vector |
| **Log-ratio treatment of the four genuine partitions** (§3.3) | inherits each partition's input gates, **and arguably stricter** since ratios amplify denominator noise | implement CZM (`frac = 0.65, threshold = 0.5`) not GBM, for determinism; read Greenacre 2020 or Egozcue & Pawlowsky-Glahn 2005 before claiming the nested-category case is sourced |
| **General Imposters over whichever distance ships** (§3.6.4) | inherits the internal distance's floor; **never below 654 words**; needs a real pool of imposter brands | version-record RNG seed, imposter pool and k; do **not** hard-code the unretrieved k = 100 / 50%-of-features defaults; implement contamination guards |

### Deferred indefinitely

Pinned part-of-speech n-gram cross-entropy (§2.3): revisit only after Phase 2 lands and the cheaper
dimensions are exhausted, and only if the three-way collision (r = +0.756 with part-of-speech
entropy, +0.716 between that and `P(dd<=2)`, -0.692 against the tier-1 prepositional attachment
share) is resolved by shipping exactly one of the three. Attitude marker rate (§2.3): revisit if the
per-brand corpus budget ever comfortably exceeds 25,000 words. Any control-chart work beyond the
sentinel (§3.8.3): revisit when somebody has average-run-length figures for this class of time
series, and fix the autocorrelation defect first by charting residuals rather than the raw series.

---

## 6. Open questions

These could not be resolved, and each is stated with what would resolve it.

1. **Do the stance-family correlations hold on brand copy?** Every correlation in §2.2 was MEASURED
   on academic and technical PDF prose — the only corpus available locally. Brand copy has different
   base rates. Directionally we expect stance-formality independence to hold, but that is
   [INFERENCE]. **Resolution: re-measure on real brand text. This is a prerequisite for Phase 2, not
   a nicety, and the same caveat applies to the entire syntax probe.**

2. **Does the prepositional attachment split actually discriminate registers?** The 4x figure rests
   on **n = 2 hand-written samples**. The redundancy argument for splitting stands regardless, but
   the discriminating-power claim does not. **Resolution: the Phase 1 register test on real brand
   copy.** Note the underlying construct is verified only from a primary *abstract* (Biber, Gray &
   Poonpon 2011); per-register frequencies from Biber & Gray 2010,
   **doi:10.1016/j.jeap.2010.01.001**, are closed-access and remain **UNKNOWN**.

3. **Does Delta on ~30 curated features behave like Delta on 2,000 most-frequent words?** Our feature
   count sits at the bottom of the tested range, and n_w = 10-30 was the worst region of the
   published curves. Two readings, both defensible: our features are deliberately the high-document-
   frequency, low-noise end that carries the signal — or 30 is simply too few. **Untested. Resolution:
   an empirical study on our own corpus, or sidestep it by building a genuine 300-2,000 MFW vector.**

4. **Is the Shen & Tao compilation a derivative of Hyland's Bloomsbury list?** The CC BY 4.0 is
   double-verified (figshare API and Crossref) and is the *compilers'* grant over *their own*
   compilation. Nothing was found stating that Hyland or Bloomsbury licensed the underlying list to
   them. **UNKNOWN. This is a legal question, not a research question. Resolution: LegalPrecedent.**
   The same question applies to Biber's 1988 book-appendix word lists as data, which must be settled
   before transcribing the suasive/public/private verb lists for any future persuasion axis.

5. **Is a 0.70 reliability ceiling acceptable for a reported number?** The hedge rate's split-half
   Spearman-Brown plateaus at ~0.70 by 500 words and **never** reaches the 0.8 usually wanted. No
   further measurement will move this. **Resolution: a product decision, made explicitly and
   recorded, not a research one.**

6. **The register anchor we want does not exist, and the nearest candidate is unread.** An exhaustive
   search found **no multidimensional analysis of advertising, marketing or promotional register**
   (OpenAlex title search: 28 hits, none on target; title+abstract: 1,577 hits, all off-target;
   three Crossref bibliographic formulations: nothing). The best candidate anywhere is **Biber &
   Egbert 2018, *Register Variation Online*, Appendix C, doi:10.1017/9781316388228.012, pp. 221-242
   — 22 pages of web-register descriptive statistics including the "Opinion, Advice, and Persuasion
   Registers" chapter (`.006`, pp. 106-134)**. Paywalled, no open copy. **Resolution: buy the book.**
   Until then, any Biber-dimension number we report is a placement against 1961 British and American
   speech and writing, and must be labelled as such. Secondary unretrieved items in the same class:
   Ortolani 2024 fashion MDA, **doi:10.1007/978-3-031-48941-9_6**; Grieve-Smith 2007 "The Envelope of
   Variation in Multidimensional Register and Genre Analyses", **doi:10.1163/9789401203845_003**
   (possible factor-solution critique); Biber 1990, **doi:10.1093/llc/5.4.257**, which is the primary
   text-length authority and whose **specific numbers we could not verify — the commonly repeated
   "1,000 words" and "ten texts per category" figures must not be cited by us until someone reads
   it**; and Blombach, Gracheva, Steinfels & Mahlberg 2026, **doi:10.21203/rs.3.rs-9163857/v1**, CC
   BY 4.0 but HTTP 403 from Research Square, which quantifies between-tagger dimension-score
   variation and concludes verbatim that "**MDA results are not fully tool-independent**" —
   magnitudes **UNKNOWN**, and directly relevant to our frozen-instrument argument.

7. **Several method licences and one implementation are unresolved.** Ernst 2004 and Phipson & Smyth
   2010 licences are **UNKNOWN** per Crossref (check Project Euclid and De Gruyter before quoting at
   length). Greenacre 2020's licence records **disagree** (OpenAlex cc-by-nc-nd versus DOAJ
   cc-by-sa). Nakagawa & Schielzeth 2010 returned **HTTP 402** and is unread, so **no binomial
   latent-scale ICC formula may be attributed to it**. Meijer & Goeman 2015 is paywalled and **no
   Python implementation exists**. WordNet 3.0's licence is "permissive (BSD-like)" but **was not
   independently verified this pass** — verify before relying on it for the nominalisation follow-up.
   Cliff's delta interpretive thresholds trace to an **unverified** Romano et al. 2006 conference
   paper. **Resolution: a licence-verification pass plus one paper purchase; none of it blocks
   Phase 0 or Phase 1.**
