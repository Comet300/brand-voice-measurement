# Pavlick & Tetreault (2016) — Extracted Numbers

I retrieved the PDF from ACL Anthology (`https://aclanthology.org/Q16-1005.pdf`) and extracted it
locally with `pdftotext -layout`. This closes Tier 2 #9 of `WEB_RESEARCH_BRIEF.md`, which the external
researcher could not complete, and it surfaces one result that changes how we should present our
formality metric.

**Citation:** Pavlick, E. & Tetreault, J. (2016). "An Empirical Analysis of Formality in Online
Communication." *TACL* 4:61–74.

## 1. Licence — settled

Page 1 footer, verbatim: **"© 2016 Association for Computational Linguistics. Distributed under a
CC-BY 4.0 license."**

That resolves the three-way host discrepancy for the **paper**: the canonical grant is **CC BY 4.0**,
printed on the document itself. The MIT Press CC BY-NC-ND notice is a hosting artifact and does not
override the publisher's own statement.

**Still unresolved, and separate:** the licence on the *redistributed dataset* (the HuggingFace mirror
frames reuse via dual citation of Pavlick & Tetreault plus Lahiri's SQUINKY corpus). Our use is
internal measurement, never redistribution, so this is low risk — but do not describe the dataset
licence as settled.

## 2. Inter-annotator agreement, Table 3

Method: ratings on a −3..+3 scale, five annotators per sentence. They simulate two annotators (one
random rater versus the rounded mean of the other four), repeat 1,000 times, and report the median
with a 95% confidence interval.

| Genre | N | ICC | Weighted κ |
|---|---|---|---|
| Answers | 4,977 | 0.79 ±0.01 | 0.54 ±0.05 |
| Blog | 1,821 | 0.58 ±0.03 | 0.31 ±0.05 |
| Email | 1,701 | 0.83 ±0.02 | 0.59 ±0.04 |
| **News** | 2,775 | **0.39 ±0.05** | **0.17 ±0.06** |

Their own reading, verbatim: "Agreement is reasonably strong across genres, with the exception of
News, which appears to be the most difficult to judge."

**Note this is ICC and weighted κ, not the per-genre standard deviations** that the external dossier
attributed to this paper (it listed μ/σ pairs such as "News 0.7 / 0.86"). Those figures are not in
Table 3. The σ values may come from the rating-distribution histograms — the PDF embeds
`answers-histo.pdf`, `blog-histo.pdf`, `email-histo.pdf`, `news-histo.pdf` — which are figures, not a
numeric table. **Treat the μ/σ figures as unverified; use ICC and κ, which are printed.**

**Why News matters to us.** News is the register closest to formal brand copy, and it is the genre
humans agree on *least* (ICC 0.39). If we validate our formality index against this corpus, we should
expect our ceiling to be set by annotator agreement in the matching genre — and set our target
accordingly rather than treating a modest correlation as our failure.

## 3. Baseline performance, Table 6 — the result that matters most for us

Spearman ρ against human judgments:

| Model | Answers | Blogs | Email | News |
|---|---|---|---|---|
| LM perplexity | 0.00 | −0.01 | 0.14 | −0.08 |
| **F-score** (Heylighen & Dewaele) | **0.16** | **0.35** | **0.21** | **0.27** |
| Sentence length | 0.23 | 0.51 | 0.53 | 0.34 |
| Flesch-Kincaid grade | 0.45 | 0.54 | 0.63 | 0.41 |
| Brooke & Hirst lexicon | 0.47 | 0.41 | 0.55 | 0.30 |
| Ngram model | 0.60 | 0.55 | 0.65 | 0.43 |
| Their full classifier | 0.70 | 0.66 | 0.75 | 0.48 |

**The F-score is the worst-performing baseline in the table apart from language-model perplexity** —
ρ = 0.16 to 0.35 against human formality judgments. Plain **sentence length beats it in every genre**,
and Flesch-Kincaid beats it by a wide margin everywhere.

This is independent, quantitative confirmation of the decision recorded in
[12-dossier-reconciliation.md](12-dossier-reconciliation.md) §4.1 to **reject the F-score as a second
formality dimension**. My argument there was redundancy (r = 0.984 with the CDI across the 15 published
registers). This adds a stronger reason: measured against actual human ratings, **the F-score barely
works.** Two independent grounds for the same refusal.

**And it sets an honest expectation for our own metric.** Our validation target in
`BRAND_VOICE_METRICS.md` §6 is Spearman ρ ≥ 0.50 for the CDI against human formality ratings. Table 6
shows a purpose-built supervised classifier with parse features, word2vec embeddings, POS, punctuation
and readability reaches **0.48 on News** and 0.66–0.75 elsewhere. A single unsupervised eight-term
function-word index hitting 0.50 would be a genuinely good result — and on News-like formal copy, 0.50
may be above what the state of the art achieves. **Consider setting the threshold per-genre rather
than globally**, and treat the classifier numbers in Table 6 as the realistic ceiling.

## 4. Cross-genre transfer, Table 8 — directly relevant to our cross-genre holdout

Drop in Spearman ρ × 100 when trained on one genre (row) and tested on another (column):

| train \ test | Answers | Blogs | Email | News |
|---|---|---|---|---|
| Answers | 0 | −5 | −5 | −6 |
| Blogs | −17 | 0 | −9 | −2 |
| Email | −13 | −4 | 0 | −4 |
| News | −23 | −4 | −13 | 0 |

Transfer is **asymmetric and sometimes severe** — training on News and testing on Answers costs 23
points. This is empirical support for our design position that **register must be held fixed**
(`BRAND_VOICE_METRICS.md` §4, "channel is part of the unit of analysis"), and it calibrates what the
cross-genre holdout test should tolerate: a model that generalises across genre with a small drop is
measuring style; one that collapses was fitting genre.

## 5. On sentence-length decay

The brief asked whether the paper reports how correlation degrades with sentence length. **It does not
report a length-decay curve.** Length appears only as a *feature* — they note they "measure length in
characters, as this performed slightly better than length in words" — and as a baseline (Table 6).

So the microcopy question remains open. But Table 6 gives a useful partial answer: since sentence
length alone reaches ρ = 0.23–0.53, a meaningful part of what "formality" correlates with at the
sentence level is simply *how long the sentence is*. For a tool measuring brand copy, that is a
caution worth carrying — some apparent formality signal in short copy is a length artifact.

## 6. What changes in our documents

1. **Paper licence is CC BY 4.0** — printed on the paper. Dataset licence remains separate and
   unresolved.
2. **Use ICC / weighted κ** from Table 3, not the unverified μ/σ figures. The News ICC of 0.39 is the
   agreement floor in the register closest to formal brand copy.
3. **The F-score refusal is now doubly grounded** — redundant with the CDI *and* the weakest real
   baseline (ρ = 0.16–0.35), beaten by sentence length.
4. **Reconsider the ρ ≥ 0.50 validation gate**: a supervised classifier reaches 0.48 on News. Set the
   threshold per genre and cite Table 6 as the ceiling.
5. **Cross-genre transfer is asymmetric**, up to −23 points. Supports holding channel fixed and
   calibrates the holdout test.

Extracted text retained at `/tmp/pavlick.txt`; source PDF from
`https://aclanthology.org/Q16-1005.pdf`.
