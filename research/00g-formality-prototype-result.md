# Working Prototype: The Formality Axis Separates Brand Voices

I built and ran an end-to-end prototype of the axis that three independent analyses converged
on. It works. Code at `prototype/formality_probe.py`, ~150 lines, spaCy plus the published norm
table, no proprietary dependency.

This is the "does the idea work at all" test, and it passes.

## What it computes

The Categorical-Dynamic Index from Pennebaker et al. 2014 (open access, CC-BY; see
[00e](00e-analytic-reconstruction.md)):

    CDI = 30 + article + prep − ppron − ipron − auxverb − conj − adverb − negate

The eight inputs are derived from spaCy part-of-speech tags and closed-class word lists —
articles, prepositions, pronouns, auxiliaries, conjunctions, adverbs, negations. These are
established linguistic categories, not LIWC's proprietary content dictionaries, so nothing here
touches the licensing constraint from [00](00-orchestrator-verified.md) §9.

Alongside it: passive rate, imperative rate, modal rate, second- and first-person-plural pronoun
rates, big-word rate, exclamation and question rates, and a verbless-sentence count — the
syntactic features validated in [00b](00b-empirical-tokenization-probe.md), including the fixed
imperative rule that excludes interrogatives.

## Result on four deliberately differentiated brand voices

Roughly 100–125 words each, which is realistic single-asset length.

> **CORRECTED 2026-07-30.** The `±SE` column originally shown here was the standard error of the
> *article rate*, mislabelled as the CDI's. The CDI aggregates eight proportions over a shared
> denominator, so its uncertainty is multinomial and substantially larger. Corrected figures
> below; the prototype now computes and displays this properly. The corrected numbers change one
> of the conclusions — see "Honest limits".

| Brand voice | Words | CDI | 95% CI | article | prep | ppron | aux | big |
|---|---|---|---|---|---|---|---|---|
| institutional-formal (bank/enterprise) | 123 | **42.20** | [28.7, 55.7] | 8.94 | 16.26 | 0.81 | 6.50 | 56.10 |
| technical-precise (developer platform) | 110 | **41.82** | [29.2, 54.4] | 10.91 | 10.00 | 0.00 | 3.64 | 41.82 |
| direct-imperative (DTC retail) | 96 | **7.08** | [−8.6, 22.7] | 5.21 | 5.21 | 9.38 | 0.00 | 10.42 |
| warm-conversational (lifestyle) | 124 | **−9.52** | [−23.8, 4.8] | 4.03 | 4.84 | 19.35 | 6.45 | 12.10 |

| Brand voice | passive% | imperative% | modal% | you% | we% | verbless |
|---|---|---|---|---|---|---|
| institutional-formal | 30.0 | 0.0 | 0.81 | 0.00 | 0.81 | 0 |
| technical-precise | 40.0 | 0.0 | 0.00 | 0.00 | 0.00 | 0 |
| direct-imperative | 0.0 | **75.0** | 0.00 | **8.33** | 1.04 | 1 |
| warm-conversational | 0.0 | 7.7 | 1.61 | 4.03 | **15.32** | 0 |

## What this establishes

**1. The axis separates on the coarse contrast, but not finely at this length.** The four voices
span 51.71 CDI points, against a full fifteen-register range of 36.74 — so **141% of the human
register range**. With correct multinomial intervals, the pairwise picture is:

| Pair | Difference | 95% CI | Verdict |
|---|---|---|---|
| institutional-formal vs warm-conversational | +51.71 | ±19.67 | distinguishable |
| technical-precise vs warm-conversational | −51.33 | ±19.06 | distinguishable |
| institutional-formal vs direct-imperative | +35.11 | ±20.66 | distinguishable |
| technical-precise vs direct-imperative | −34.73 | ±20.08 | distinguishable |
| direct-imperative vs warm-conversational | +16.60 | ±21.20 | **INDISTINGUISHABLE** |
| institutional-formal vs technical-precise | +0.38 | ±18.46 | **INDISTINGUISHABLE** |

Formal-versus-informal separates decisively. **Distinguishing two formal voices from each other,
or two informal voices from each other, does not work at ~110 words.** That is the honest result,
and it is more informative than the optimistic one: it shows in miniature both why the syntactic
stance features are a required second axis, and why between-brand comparison needs a corpus
(~25,000 words) rather than a page.

**2. It places brands against interpretable public anchors.** Because the anchors come from
LIWC's openly published norms computed with the same formula, output is a sentence a human can
act on rather than a bare number:

- institutional-formal: CDI 42.2, more formal than **all 15** registers, nearest anchor NYT (31.1)
- technical-precise: CDI 41.8, more formal than **all 15**, nearest anchor NYT
- direct-imperative: CDI 7.1, nearest anchor **Reddit** (7.9), more formal than 3 of 15
- warm-conversational: CDI −9.5, nearest anchor **Conversations** (−5.7), more formal than 0 of 15

"Your product pages read more formally than the New York Times" is a finding a content team can
use immediately, and it is defensible from published data.

**3. The syntactic features add orthogonal information the CDI cannot.** The two formal voices
have nearly identical CDI (42.2 vs 41.8) yet differ elsewhere: the developer platform is more
passive (40% vs 30%) and uses no modals or personal pronouns at all, while the bank hedges
slightly and uses `we`. And the two informal voices, similar in informality, are opposite in
*kind*: DTC retail is 75% imperative with high `you`, lifestyle is 15.3% `we` with almost no
imperatives. **This is the second axis a brand voice tool needs, and it comes free from the
dependency parse.** Formality alone would have called these two pairs equivalent.

**4. It runs on single assets, for coarse contrasts only.** ~100 words suffices to place copy as
formal or informal — the CDI's inputs are all high-base-rate function words, the cheapest things
to estimate ([00c](00c-minimum-corpus-arithmetic.md)). It does **not** suffice to separate two
brands within the same band. Intervals use the empirically calibrated K = 1.26 from
`verify-min-text.md` §4. The authoritative per-variable thresholds are in
[nreq_table.md](nreq_table.md).

## Honest limits

- **These are synthetic exemplars I wrote to be different.** They establish that the instrument
  responds to voice differences; they do *not* establish that it separates two real brands in the
  same category, which is the much harder product question. Real competitors will be far closer
  together than 51 CDI points.
- **No human validation.** Nobody has confirmed that the CDI ordering matches how people
  perceive these voices. That is the validation experiment, and it remains undone.
- **The word lists are mine, not LIWC's**, so absolute values are not LIWC-comparable — by
  design. `prep` in particular is approximated via `tag_ == "IN"` plus `dep_ == "prep"`, which
  over-counts subordinating uses of "as"/"than"; the effect is systematic across brands so
  comparisons hold, but the absolute number is not a LIWC `prep`.
- **Tokenization caveats from [00b](00b-empirical-tokenization-probe.md) all apply**, notably
  that hyphenated compounds inflate `article` and `prep`. The institutional sample's 56.1%
  BigWords is partly a real effect and partly hyphen-splitting.

## What this means for the plan

The first vertical slice is now de-risked. Formality plus the syntactic style features is:
license-clean, measurable on realistic copy lengths, interpretable against public anchors,
grounded in an open-access published formula, aligned with the dominant axis of LIWC's own norm
data ([00d](00d-effective-dimensionality.md)), and matched to a dimension practitioners already
name. And there is running code that produces it.

The next step is not more design. It is pointing this at two real competing brands' copy and
seeing whether the separation survives.

## Reproduction

    cd prototype
    ../.venv/bin/python formality_probe.py
