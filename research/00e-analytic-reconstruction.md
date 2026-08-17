# `Analytic` Is Reconstructible From Open Sources — Empirically Demonstrated

Of LIWC's four summary variables, the vendor declares all four "non-transparent" (see
[00-orchestrator-verified.md](00-orchestrator-verified.md) §3). One of the four turns out to be
recoverable anyway, and I verified this by construction rather than by argument.

## The published formula

The LIWC-22 manual attributes `Analytic` to Pennebaker, Chung, Frazee, Lavergne & Beaver
(2014), *When Small Words Foretell Academic Success: The Case of College Admissions Essays*,
PLOS ONE 9(12):e115844. That paper is **open access under CC-BY**, and it publishes the index
in closed form. Fetched from
`https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0115844` on 2026-07-30,
verbatim:

> "In addition, a simpler unit-weighted CDI was created: **CDI = 30 + article + preposition −
> personal pronoun − impersonal pronoun – auxiliary verb – conjunction – adverb – negation.**
> The reason for the unit-weighted CDI score was to construct a simple, transparent algorithm
> that could be applied to other samples. Note that the value 30 was added to the word
> percentages so that the resultant score was typically positive."

The paper also describes the construct: the Categorical-Dynamic Index is "a bipolar continuum
that can be applied to any type of text", where categorical language (articles, prepositions)
indexes abstraction and cognitive complexity, and dynamic language (pronouns, auxiliary verbs,
adverbs, conjunctions, negations) indexes personal narrative. It reports that the
unit-weighted index correlates r = .98 with the factor-score version.

LIWC's own help page corroborates that this is the right lineage, and effectively invites the
reconstruction: *"Although the algorithms are proprietary, you can compute them by going to the
research articles on which they are based."* It also identifies Analytic historically as the
CDI.

## The test

I computed the CDI from LIWC's own published per-corpus means (`norms/liwc22_norms.csv`) and
compared it against LIWC's published `Analytic` for the same fifteen corpora. Both columns come
from the same source table, so this is an internally consistent test.

| Corpus | CDI (computed) | LIWC `Analytic` | CDI rank | `Analytic` rank |
|---|---|---|---|---|
| NYT | 31.07 | 87.62 | 1 | 1 |
| Applications | 26.20 | 81.78 | 2 | 2 |
| Emails | 25.01 | 75.97 | 3 | 3 |
| Speeches | 24.75 | 75.93 | 4 | 4 |
| Short Stories | 17.43 | 60.28 | 5 | 5 |
| TAT | 15.77 | 55.98 | 6 | 7 |
| Novels | 15.72 | 56.15 | 7 | 6 |
| Facebook | 12.41 | 47.06 | 8 | 8 |
| Yelp | 11.24 | 44.67 | 9 | 9 |
| Tweets | 10.78 | 42.86 | 10 | 10 |
| Blogs | 8.75 | 38.70 | 11 | 11 |
| Reddit | 7.91 | 35.21 | 12 | 12 |
| Movies | −0.45 | 16.89 | 13 | 13 |
| SOC | −2.65 | 14.05 | 14 | 14 |
| Conversations | −5.67 | 9.46 | 15 | 15 |

**Pearson r = 0.9979. Spearman rho = 0.9964.** Rank order is identical except for a single
adjacent swap (TAT/Novels, which differ by 0.17 Analytic points — within noise).

The two are on different scales: CDI spans −5.67 to 31.07 in raw percentage-point units,
`Analytic` spans 9.46 to 87.62 on the 1–100 percentile scale. But a plain linear map recovers
it:

    Analytic ≈ 2.258 × CDI + 19.661        R² = 0.9959,  max absolute error 2.96 points

Per-corpus errors: Applications +2.96, Conversations +2.60, Reddit −2.32, NYT −2.19,
Movies −1.75, Short Stories +1.26, Tweets −1.15, Novels +0.99, Blogs −0.71, TAT +0.72,
Facebook −0.62, Speeches +0.39, SOC +0.37, Yelp −0.36, Emails −0.17.

The fifteen published corpus means function as **calibration anchors**, and they are published
openly by the vendor.

## What this establishes, and what it does not

**Establishes:** `Analytic` is not meaningfully proprietary. Its formula is published in an
open-access CC-BY paper, its inputs are eight transparent LIWC categories, and the published
norm table supplies the anchors needed to map the raw index onto LIWC's scale to within about
three points at the corpus level. A tool can compute a defensible equivalent from open sources
alone.

**Does not establish** — and this caveat is load-bearing:

1. **This is an aggregate-level test.** The correlation is between *corpus means*, and
   aggregate correlations are systematically inflated relative to document-level ones. With 15
   points spanning nearly the entire range of the scale, r = 0.998 is close to guaranteed for
   any monotone relationship. **Document-level agreement is unmeasured and will be lower.**
   How much lower is an open empirical question that requires access to real LIWC output on
   individual texts.
2. The percentile transform LIWC applies is a normal-curve conversion, per its help page
   ("standardized scores that have been converted to percentiles, based on the area under a
   normal curve"), not a linear one. My linear fit works well over the observed range because
   that range sits in the near-linear middle of a sigmoid; it will diverge in the tails. A
   proper reconstruction should fit `Φ((CDI − μ)/σ)` rather than a straight line.
3. `Analytic` in LIWC-22 may use the factor-score weights rather than the unit weights. The
   paper reports both, r = .98 between them, so the practical difference is small — but it is
   not zero and it is not known which LIWC uses.
4. The eight input categories must be computed *the way LIWC computes them*, and per
   [00b-empirical-tokenization-probe.md](00b-empirical-tokenization-probe.md) our tokenization
   will diverge. Since `article` and `prep` carry positive weight and hyphen-splitting inflates
   both, tokenization error propagates directly into this index — in a known direction.
5. **The other three summary variables remain closed.** `Clout` (Kacewicz et al. 2014) is
   paywalled at Sage; `Authentic` derives from a deception *classifier* rather than a published
   index; `Tone` has no published composite. Nothing here transfers to them.

## Design consequences

1. **Ship a formality/abstraction measure built on the CDI, named as our own.** Call it what it
   is — categorical versus dynamic language, or formality — cite Pennebaker et al. 2014, and do
   not call it `Analytic`. This gives the tool a strong, literature-grounded, fully open
   dimension with no licensing exposure.
2. **This aligns with the two other independent findings.** The formality axis is what PC1 of
   the norm matrix recovers ([00d](00d-effective-dimensionality.md), 28.5% of variance,
   registers ordered exactly as predicted), it is one of the four Nielsen Norman Group
   tone-of-voice dimensions, and its eight inputs are all high-base-rate function words — which
   per [00c](00c-minimum-corpus-arithmetic.md) are among the cheapest to estimate reliably.
   Three independent lines of evidence converge on formality as the first thing to build.
3. **Report it on the raw CDI scale, or on a percentile against a register-matched baseline of
   our own.** Do not present the linear calibration to LIWC's 1–100 as if it were LIWC's
   number; that would be claiming a fidelity this test does not support at document level.
4. **The honest fidelity claim is:** "a published, open-access index that LIWC's own
   documentation names as the basis of its Analytic variable, reproducing LIWC's published
   corpus-level ordering essentially perfectly; document-level agreement with licensed LIWC
   output is untested."
5. If a licence is ever obtained, the first validation experiment is document-level CDI versus
   LIWC `Analytic` on a few hundred real texts. That is a cheap, decisive test and it should be
   the calibration harness's first job.

## Reproduction

Script run against `norms/liwc22_norms.csv` with numpy 2.5.1 in
`.venv`. Formula quoted from the live PLOS ONE article page,
retrieved 2026-07-30.
