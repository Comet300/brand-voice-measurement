# 08 — Statistical and Scoring Methodology for a LIWC-Style Brand Voice Tool

**Author:** research sub-agent (stats/scoring stream)
**Date:** 2026-07-30
**Scope:** unit of analysis, minimum length, distributional treatment, normalization/baselines,
multiple comparisons, reliability-aware reporting, distance/similarity, dimension reduction,
validation plan, refusals.

**Epistemic conventions used throughout this document:**
- `[SOURCE]` — the cited document states this, quoted or closely paraphrased, with location.
- `[COMPUTED]` — I derived this number myself from source data on this machine; the script and
  its output are reproduced so it can be checked.
- `[INFERENCE]` — my reasoning from source facts. Not stated by any source.
- `[UNKNOWN]` — I looked and could not establish it.

**A load-bearing new artifact:** the LIWC-22 manual footnote 3 (line 641-643, p.15) points at
`https://www.liwc.app/static/documents/LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx`.
I downloaded it (HTTP 200, 60,349 bytes, valid xlsx) and it contains **the full 15-register
norm table** — 117 variables × 15 registers × (mean, SD), plus a `Total` column. Table 3 in the
printed manual is only a 5-column *selection* of this. This file is the single most useful
statistical asset found in this research stream and it is free. Local converted copy:
`/tmp/liwc22_norms.csv` (should be moved into the repo before it is garbage-collected).

---

## 0. The ten-second version

1. **Unit of analysis:** score per document, aggregate to brand with an unweighted (or
   length-trimmed) estimator *within channel*, then combine channels with explicit weights.
   Never concatenate. Concatenation is arithmetically identical to length-weighting and can
   reverse the sign of a brand comparison (worked Simpson example in §1.3).
2. **Minimum length:** tiered. 200 words for function-word/summary tiers; 600+ for
   mid-rate psychological categories; low-base-rate categories (< 0.5%) must **not** be
   reported per-document at all — only pooled over ≥ 5,000-10,000 words. Arithmetic in §2.
3. **Distributions:** 50% of LIWC-22 percentage variables have SD > mean in the official
   norms; 85 of 111 have `mean − 2SD < 0`. Raw means/SDs, Pearson r, and t-tests are the
   wrong defaults. Use medians, bootstrap/BCa CIs, rank statistics, and beta/negative-binomial
   or CLR-transformed models. §3.
4. **Baselines:** the same text scores anywhere from z = −2.2 to z = +6.2 depending only on
   which register you normalize against (§4.2). Register choice dominates every other
   modeling choice. Median baseline-induced z-swing across all 116 variables = **2.82 z**.
5. **Multiple comparisons:** 118 variables at α=.05 gives ~5.9 expected false "differences"
   and P(≥1 false positive) = 0.9976. Use hierarchical BH over the LIWC category tree.
6. **Reliability gating:** KR-20 spans 0.57 to 1.00 across 102 categories. 9 categories are
   below .70. Gate the UI on tiers; §6 gives a concrete four-tier rule.
7. **Distance:** never raw Euclidean on percentages. Use CLR or arcsine-root, then
   Mahalanobis with a shrinkage covariance (or PCA to k≈8-15 first). Report Language Style
   Matching separately as a *function-word-only style* metric — formula sourced verbatim in §7.4.
8. **Dimension reduction:** yes, but EFA needs N in the hundreds-to-thousands of *documents*
   and must be validated by split-half congruence, not by eyeballing loadings. §8.
9. **Validation:** human annotation with Krippendorff α ≥ .800 (≥ .667 only for tentative
   claims), known-groups separation, test-retest on held-out copy. Concrete targets in §9.
10. **Refusals:** the tool must refuse ~10 specific statistical acts, enumerated in §10.

---

## 1. THE UNIT OF ANALYSIS PROBLEM

### 1.1 What LIWC actually computes, and why the unit is a choice not a given

`[SOURCE]` LIWC-22 manual p.3 (line 113-121):

> "the LIWC-22 text processing module works by counting all of the words in a target text,
> then calculating the percentage of total words that are represented in each of the LIWC
> subdictionaries. After processing each text sample, the LIWC processing module writes the
> output to a data table … the LIWC output includes the file name, total word count, and the
> percentage of words that were captured in the text for each language dimension."

So the atomic output is **one row per file**, and "file" is whatever you decided to put in a
file. `[SOURCE]` Tausczik & Pennebaker 2010 p.28 confirms the same denominator logic
(lines 164-168): "After going through all the words in the novel, LIWC would calculate the
percentage of each LIWC category."

`[SOURCE]` The Test Kitchen corpus itself makes the unit-of-analysis decision explicit and
non-obvious — manual p.8 (lines 356-358):

> "Note that for most corpora, single texts reflected the writings from a single person. For
> example, each text from the Blog or Email corpus included multiple blog entries or emails
> from the same person."

That is: **Pennebaker's own reference corpus concatenates within author.** So the norm table
in Table 3 / the xlsx is a table of *person-level concatenations* for Blogs, Emails, Tweets —
not of individual posts. `[INFERENCE]` This has a direct consequence for the tool: if you
score individual tweets and compare them to the `Tweets` column of the norm table, you are
comparing a ~15-word unit against a norm built from ~4,442-word aggregates
(`Tweets_mean WC = 4442.09`, `[COMPUTED]` from the xlsx). That is an apples-to-oranges
comparison, and the variance mismatch alone will make almost every single tweet look extreme.
The manual states the Twitter/Blog construction explicitly, Table 3 note (line 783-784):
"The Twitter and Blog samples reflect up to 10,000 words selected from 1,000 different
individuals' Twitter or blogging histories."

### 1.2 Concatenation IS length-weighting (the identity)

For a category with hit counts `hᵈ` and word counts `wᵈ` over documents d:

```
concat_pct = 100 · Σ hᵈ / Σ wᵈ  =  Σ (wᵈ / Σwᵈ) · pctᵈ     ← length-weighted mean
unweighted_mean = (1/D) · Σ pctᵈ                            ← equal weight per document
```

These are the same number only if all documents are the same length. `[INFERENCE]` This is
elementary algebra, but it is the single most common unexamined decision in practitioner brand
voice work, because "paste all the brand's copy into one box" is the path of least resistance
in every LIWC UI.

`[COMPUTED]` A realistic brand asset mix:

| asset | words | category hits | per-doc % |
|---|---|---|---|
| hero banner | 12 | 2 | 16.67 |
| product blurb | 45 | 1 | 2.22 |
| email subject | 8 | 1 | 12.50 |
| long-form blog | 1800 | 18 | 1.00 |
| press release | 620 | 2 | 0.32 |

- **Concatenated blob:** 0.966 %
- **Unweighted mean of per-doc scores:** 6.542 %
- **Median of per-doc scores:** 2.222 %
- **Ratio unweighted / concat = 6.77×**

The 1800-word blog is 72.4 % of the blob but only 20 % of the unweighted mean. A single
long asset silently becomes the brand's voice. `[INFERENCE]` For most brands the longest
assets are the *least* voice-bearing (legal-adjacent long-form, technical docs, whitepapers)
and the shortest are the *most* voice-bearing (taglines, CTAs, push copy). Length weighting
therefore systematically weights *against* the thing the tool is supposed to measure.

### 1.3 The Simpson-style reversal (worked, with numbers)

`[COMPUTED]` Two brands, two channels each:

| | social | longform | unweighted channel mean | concatenated blob |
|---|---|---|---|---|
| Brand A | 200 w, 12 hits → **6.00 %** | 4000 w, 60 hits → **1.50 %** | **3.75 %** | **1.714 %** |
| Brand B | 4000 w, 220 hits → **5.50 %** | 200 w, 2 hits → **1.00 %** | **3.25 %** | **5.286 %** |

**A beats B in every channel** (6.00 > 5.50 on social; 1.50 > 1.00 on longform) **and on the
channel mean** (3.75 > 3.25) — **yet A loses to B on the blob** (1.71 < 5.29), by a factor of 3.

The lurking variable is channel; the confounder is word mass. A's words sit in its low-rate
channel, B's in its high-rate channel. `[INFERENCE]` This is a textbook Simpson's paradox with
`words` as the weight. It is not a pathological construction — it is exactly what happens when
one brand is a blog-heavy B2B and the other is a social-heavy DTC. A tool that concatenates
will confidently report the opposite of the truth and will not know it.

### 1.4 Recommendation, and what it costs

**RECOMMENDATION (three-level estimator):**

```
LEVEL 0  document   : score each document independently. This is the only level where
                      LIWC's own arithmetic is unmodified. Retain wᵈ alongside every score.
LEVEL 1  channel    : for each (brand, channel) compute a per-document distribution
                      summary: median, IQR, and a BCa bootstrap CI on the median
                      (bootstrap resampling DOCUMENTS, not words).
                      Default point estimate = median. Secondary = 10%-trimmed mean.
LEVEL 2  brand      : combine channel estimates with EXPLICIT, USER-VISIBLE weights.
                      Default weight = equal per channel. Alternative offered in the UI:
                      weight by channel impression volume or by asset count — never by words.
```

Additionally: **always compute and display the concatenated-blob value as a separate,
labelled figure** ("corpus-pooled rate"), because it is the right estimator for a different
question — "what does a reader who consumes a random *word* of this brand encounter?" — versus
the per-document median, which answers "what does a reader who consumes a random *asset*
encounter?" Both are legitimate; conflating them is not.

**Costs of this recommendation, stated honestly:**

1. **Statistical power drops.** Per-document scoring on short assets is noisy (§2). The blob
   has the lowest variance of any estimator because it uses every word. You are trading
   variance for the absence of bias. `[INFERENCE]`
2. **You need document metadata** — channel, and ideally asset type and date. If the client
   hands over an undifferentiated dump, Level 1 is impossible and the tool must degrade to
   Level 0 + Level 2-with-equal-document-weights, and say so.
3. **Low-base-rate categories become unreportable at Level 0.** With a 0.1 % category and
   200-word documents, most documents are exactly 0 (§2.4) and the per-document median is 0
   for essentially every brand — zero discriminative power. Those categories *must* be
   estimated at the pooled level (blob within channel), where they are ratio-of-sums estimates
   with adequate word mass. So the tool needs **two aggregation paths keyed on base rate**,
   not one. This is the most awkward consequence and should be designed in from the start,
   not bolted on.
4. **The median is not additive.** Median of parent ≠ sum of medians of children. This breaks
   the LIWC hierarchy in the UI (§5.3): a "Cognition" median can be smaller than the sum of
   its children's medians. Any UI that renders the tree with stacked bars will be wrong. Use
   pooled ratio estimates for anything the user is invited to add up.
5. **Bootstrapping documents assumes documents are exchangeable within channel.** For
   campaign-structured copy (10 variants of one ad) they are not — they are clustered. Use a
   cluster/block bootstrap on campaign if campaign IDs exist. `[INFERENCE]`

### 1.5 Per-channel is not optional, it is the primary axis

`[COMPUTED]` From the official norms xlsx, the register spread of individual variables is
enormous — the max/min ratio of register means:

| variable | min register | min | max register | max | ratio |
|---|---|---|---|---|---|
| `Analytic` | Conversations | 9.46 | NYT | 87.63 | 9.3× |
| `i` | NYT | 0.67 | SOC | 10.75 | 16.0× |
| `you` | Applications | 0.12 | Movies | 5.26 | 45.3× |
| `article` | Conversations | 4.25 | NYT | 9.26 | 2.2× |
| `swear` | Applications | 0.002 | Tweets | 1.08 | 525× |
| `politic` | Yelp | 0.023 | Speeches | 2.55 | 110× |
| `netspeak` | Applications | 0.021 | Facebook | 3.15 | 148× |
| `assent` | Applications | 0.011 | Conversations | 2.31 | 217× |
| `health` | Emails | 0.109 | Applications | 4.62 | 42× |
| `female` | Emails | 0.133 | TAT | 6.56 | 49× |

`[SOURCE]` The manual says this in prose, p.15 (lines 632-636):

> "Importantly, Table 3 provides a glimpse into the ways in which word use shifts as a function
> context. Transcribed daily conversations, for example, typically have much shorter and common
> words, more positive emotion words, and far more I-words (e.g., I. me, my) than New York
> Times articles. In fact, every corpus in Table 3 has its own unique linguistic fingerprint.
> This is particularly apparent when looking at the four summary variables and function word
> categories."

`[INFERENCE]` "Every corpus has its own unique linguistic fingerprint" is the death sentence
for cross-channel pooling. A brand's Instagram captions and its investor letters are two
different registers. Pooling them produces a "brand voice" that is a mixture whose parameters
depend on the mix ratio, not on the brand. **Channel must be a stratifying variable, never a
pooled one.** The tool's primary output unit should be `(brand, channel)`, with the brand-level
roll-up as a deliberate, weighted, labelled secondary.

---

## 2. MINIMUM TEXT LENGTH

### 2.1 The quantization argument, worked explicitly

A LIWC percentage on an N-word text is `100 · k / N` where k is an integer count of matched
words. Therefore the **attainable value set is a lattice** with spacing `100/N`:

`[COMPUTED]`

| N (words) | one hit = | attainable values below 3 % |
|---|---|---|
| 20 | 5.0000 pp | 0, 5 → nothing below 5 exists except 0 |
| 50 | 2.0000 pp | 0, 2 |
| 100 | 1.0000 pp | 0, 1, 2 |
| 200 | 0.5000 pp | 0, 0.5, 1.0, 1.5, 2.0, 2.5 |
| 350 | 0.2857 pp | 0, 0.286, 0.571, … |
| 500 | 0.2000 pp | 0, 0.2, 0.4, … |
| 1000 | 0.1000 pp | 0, 0.1, 0.2, … |
| 2000 | 0.0500 pp | |
| 5000 | 0.0200 pp | |
| 10000 | 0.0100 pp | |

**The brief's example, verified:** a category with a 0.5 % base rate in a 100-word document.
At N = 100 the lattice spacing is 1.00 pp, so the only attainable values in the neighbourhood
of the truth are **0 %, 1 %, 2 %** — the true value 0.5 % **is not representable at all**.
`[COMPUTED]` Expected hits = 0.50; `P(0 hits) = 60.6 %`, so **the modal observation is 0**,
i.e. the modal reading is "this brand never does this", which is false. `P(exactly 1) ≈ 30.6 %`
gives a reading of 1.0 %, i.e. **2× the truth**. `P(≥2) ≈ 8.8 %` gives ≥ 2.0 %, i.e. ≥ 4× the
truth. There is no outcome that is approximately correct.

Real 0.5 %-ish LIWC-22 categories (`Total` column of official norms, `[COMPUTED]`):
`want` 0.39, `politic` 0.40, `need` 0.51, `polite` 0.47, `attention` 0.47, `feeling` 0.46,
`home` 0.39, `visual` 0.98 (near 1 %), `family` 0.42. These are not exotic — `polite` and
`attention` are exactly the kind of category a brand voice tool wants to headline.

### 2.2 Sampling-noise argument (binomial floor)

Treating a document as N independent Bernoulli draws at rate p — an optimistic model, see
§2.3 — the SE of the observed percentage is `100·√(p(1−p)/N)` pp, and the **relative** SE is
`√((1−p)/(pN))`. `[COMPUTED]` relative SE (%) by base rate × N:

| p (%) | N=50 | 100 | 200 | 350 | 500 | 1000 | 2000 | 5000 | 10000 |
|---|---|---|---|---|---|---|---|---|---|
| 50.00 | 14.1 | 10.0 | 7.1 | 5.3 | 4.5 | 3.2 | 2.2 | 1.4 | 1.0 |
| 15.00 | 33.7 | 23.8 | 16.8 | 12.7 | 10.6 | 7.5 | 5.3 | 3.4 | 2.4 |
| 7.00 | 51.5 | 36.4 | 25.8 | 19.5 | 16.3 | 11.5 | 8.2 | 5.2 | 3.6 |
| 5.00 | 61.6 | 43.6 | 30.8 | 23.3 | 19.5 | 13.8 | 9.7 | 6.2 | 4.4 |
| 3.00 | 80.4 | 56.9 | 40.2 | 30.4 | 25.4 | 18.0 | 12.7 | 8.0 | 5.7 |
| 1.00 | 140.7 | 99.5 | 70.4 | 53.2 | 44.5 | 31.5 | 22.2 | 14.1 | 9.9 |
| 0.50 | 199.5 | 141.1 | 99.7 | 75.4 | 63.1 | 44.6 | 31.5 | 19.9 | 14.1 |
| 0.25 | 282.5 | 199.7 | 141.2 | 106.8 | 89.3 | 63.2 | 44.7 | 28.2 | 20.0 |
| 0.10 | 447.0 | 316.1 | 223.5 | 168.9 | 141.4 | 99.9 | 70.7 | 44.7 | 31.6 |
| 0.05 | 632.3 | 447.1 | 316.1 | 239.0 | 199.9 | 141.4 | 100.0 | 63.2 | 44.7 |

Read the 0.50 % row: at 100 words the relative SE is **141 %** — the noise is 1.4× the signal.
Read the 0.05 % row (e.g. `mental` = 0.03, `wellness` = 0.05, `substances` = 0.06): you need
**200,000 words** for a 10 % relative SE. `[COMPUTED]` N required:

| p (%) | N for rel-SE ≤ 20 % | N for rel-SE ≤ 10 % |
|---|---|---|
| 50 | 25 | 100 |
| 15 | 142 | 567 |
| 7 | 332 | 1,329 |
| 5 | 475 | 1,900 |
| 3 | 808 | 3,233 |
| 1 | 2,475 | 9,900 |
| 0.5 | 4,975 | 19,900 |
| 0.25 | 9,975 | 39,900 |
| 0.10 | 24,975 | 99,900 |
| 0.05 | 49,975 | 199,900 |

### 2.3 The binomial floor is optimistic — words are bursty

`[COMPUTED]` Using the official norms, I compared the **observed between-text SD** against
the binomial SD implied by that register's mean word count. Ratios (observed / binomial):

| register | mean WC | `i` | `article` | `emo_pos` | `food` | `swear` |
|---|---|---|---|---|---|---|
| NYT | 744 | 4.1 | 1.7 | 1.9 | 5.4 | 1.9 |
| Blogs | 2144 | 5.7 | 3.7 | 3.1 | 4.5 | 4.3 |
| Tweets | 4442 | 10.4 | 5.5 | 9.3 | 5.8 | 9.2 |
| Conversations | 586 | 1.9 | 1.5 | 2.9 | 2.2 | 2.4 |
| Yelp | 99 | 1.6 | 1.0 | 1.2 | 2.1 | 1.2 |

Ratios of 2-10 mean **variance inflation factors of 4-100×**. `[INFERENCE]` Most of this is
genuine between-author/between-topic heterogeneity (which is what we want to measure), but a
material part is *within-document burstiness*: if a document is about food, `food` words
cluster; words are not i.i.d. draws. `[SOURCE]` This is exactly the burstiness literature —
Church & Gale, "Poisson mixtures", *Natural Language Engineering*
(https://www.cambridge.org/core/journals/natural-language-engineering/article/abs/poisson-mixtures/52E7F9429D0EC03EEC6674E071727B64),
whose abstract describes "allowing the Poisson parameter θ to vary over documents subject to a
density function φ" and notes "The Negative Binomial is a well-known special case where φ is a
Г distribution." `[INFERENCE]` Consequence: **inflate every N in §2.2 by a design-effect
factor.** A conservative default is deff = 2 for function words and deff = 3-4 for topical
content categories, but I could not find a published LIWC-specific design effect —
`[UNKNOWN]`, and the tool should estimate it empirically per category from the client's own
corpus (variance of per-document rates ÷ binomial variance at observed WC).

The interesting corollary: the Yelp column has ratios near 1.0 because Yelp texts in the Test
Kitchen corpus are ~99 words each (`[SOURCE]` manual line 1669: "reviews that were exactly 100
words"), so sampling noise dominates and there is *almost no room* for real between-text
signal. `[INFERENCE]` At 100 words you are mostly measuring noise, which is the empirical
version of the §2.1 argument.

### 2.4 What the vendor ecosystem says

`[SOURCE]` The LIWC-22 manual itself does **not** state a minimum word count for analysis. The
only 100-word figure in it is a *corpus construction* criterion, p.8 line 350: "we randomly
selected 1,000 text samples with a minimum of 100 words", and Appendix A line 1544: "files had
to have a minimum of 100 words, written in English, with a minimum LIWC 'Dic' score of 65". I
searched the full text for length guidance and found none — this is `[UNKNOWN]` from the
primary manual.

`[SOURCE]` LIWC's own help page for the analysis module
(https://www.liwc.app/help/liwc) states no numeric minimum, but does say the four summary
measures are **treated as missing data** on very short texts, with the note "This typically
occurs with very short texts." No threshold is published. `[UNKNOWN]` what that threshold is.

`[SOURCE]` LIWC's Meaning Extraction help page (https://www.liwc.app/help/mem) offers an option
to skip texts below a chosen word count because "extremely short texts have a tendency to add a
lot of noise."

`[SOURCE]` The clearest published thresholds come from **Receptiviti** (the commercial LIWC
API licensee) — https://docs.receptiviti.com/overview/word-count-guidelines. Their table,
column header "Bare Minimum Word Count Requirement":

| framework | bare minimum |
|---|---|
| Personality – Big 5 | 350 |
| Drives | 350 |
| Cognition | 350 |
| Social Dynamics | 350 |
| Needs and Values | 350 |
| Personality – DISC | 350 |
| Interpersonal Circumplex | 350 |
| Fast and Slow Thinking | 350 |
| LIWC (Summary Variables) | 50–200 |
| LIWC (Linguistic Dimensions) | 50–200 |
| LIWC (Other Grammar) | 50–200 |
| LIWC (Psychological Processes) | 200 |
| LIWC Extension | 200 |
| Emotions (SALLEE) | 1 |
| Temporal and Orientation | 200 |
| Toxicity | 10–20 |

with the verbatim statements: thresholds "reflect the amount of text needed to produce
statistically valid and interpretable results"; "Shorter texts may yield noisy or incomplete
outputs"; and critically — "proportional scores remain accurate" below threshold but "offer
limited interpretability", so "For psychologically meaningful insights, we recommend adhering
to the minimum word count requirements", "even when using proportional measures."
There is **no "ideal" column** — I asked specifically and confirmed only a bare-minimum
column exists. `[UNKNOWN]` what Receptiviti's ideal values are.

`[INFERENCE]` Receptiviti's 200 for psychological processes is **too permissive** by the
arithmetic in §2.2: at N=200 a 0.5 % category has a 100 % relative SE. Their number is
defensible for the *aggregate* frameworks (Big 5 etc.) which are weighted composites of many
categories and therefore average out much of the per-category noise, but not for reporting an
individual low-base-rate category. This is a genuine disagreement with a vendor and I am
stating it as such rather than deferring.

Corroborating but not LIWC-specific: `[SOURCE]` a syntactic-complexity reliability study
recommends "a minimum of 100 words as a conservative threshold"
(https://www.sciencedirect.com/science/article/pii/S2772766123000459) — different index family,
cited only as evidence that length-reliability thresholds are a live methodological concern.
`[SOURCE]` A ResearchGate discussion thread reports reviewers advising ">= 50 words"
(https://www.researchgate.net/post/What_Is_the_Minimum_Word_Requirement_for_LIWC_Analysis) —
this is anecdote, not authority, and I record it only to note that 50 is the folk threshold in
circulation.

### 2.5 RECOMMENDED THRESHOLDS — the tool's actual rule

Base-rate tiers keyed on the `Total` column of the official norms (so the tool computes the
tier automatically, no hand-maintained list):

| tier | base rate p (Total) | example categories | min N for **per-document** reporting | min N for **pooled/channel** reporting |
|---|---|---|---|---|
| **T1 high** | p ≥ 10 % | `function` 54.8, `Linguistic` 69.7, `verb` 17.0, `pronoun` 15.1, `det` 14.4, `prep` 13.1, `Social` 12.2, `Cognition` 11.8 | **200** | 200 |
| **T2 mid** | 3 % ≤ p < 10 % | `article` 6.8, `conj` 6.1, `adj` 6.0, `space` 6.0, `adverb` 5.2, `Affect` 5.4, `focuspast` 4.7, `Drives` 4.4, `i` 4.6 | **600** | 400 |
| **T3 low** | 1 % ≤ p < 3 % | `tone_pos` 3.5, `insight` 2.3, `number` 2.1, `we` 0.87→T4, `emotion` 1.9, `motion` 1.7, `male` 1.6, `tone_neg` 1.5 | **2,000** | 1,000 |
| **T4 rare** | 0.3 % ≤ p < 1 % | `power` 1.29→T3, `want` 0.39, `need` 0.51, `polite` 0.47, `politic` 0.40, `home` 0.39, `family` 0.42, `swear` 0.26 | **DO NOT report per-document** | **10,000** |
| **T5 ultra-rare** | p < 0.3 % | `mental` 0.03, `wellness` 0.05, `substances` 0.06, `sexual` 0.08, `memory` 0.09, `fatigue` 0.07, `filler` 0.11 | **DO NOT report per-document** | **50,000 or suppress entirely** |

Derivation `[COMPUTED]`: each per-document threshold is the N at which relative SE ≤ ~35-40 %
under the binomial model *times* a design effect of ~2 for burstiness, rounded to a round
number, and additionally required to make the lattice spacing (§2.1) at most ~1/3 of the base
rate so the true value is representable. The pooled thresholds target relative SE ≤ 20 %.
`[INFERENCE]` These specific numbers are mine; no source publishes them. They are
defensible-by-construction, not authoritative, and should be stated as such in the product.

### 2.5b RECONCILIATION with the orchestrator's minimum-corpus arithmetic

`research/00c-minimum-corpus-arithmetic.md` already computes
minimum corpus sizes from the same norms workbook, using a **different and equally legitimate
criterion**. I must reconcile rather than silently contradict it.

| | criterion | what it optimizes |
|---|---|---|
| **ORCH** (00c) | `SE(N) ≤ σ_between-register / 3`, where σ is the SD of the 15 register means | *discriminative* power: is the error bar small relative to how much this variable genuinely moves across real text types? |
| **MINE** (§2.5) | relative `SE(N) ≤ ~0.375`, × deff 2 for burstiness, plus a lattice-representability constraint | *per-category precision*: is this brand's own value estimated well enough to state? |

`[COMPUTED]` side by side (N required):

| variable | p (%) | σ across registers | N_orch | N_mine |
|---|---|---|---|---|
| `function` | 54.78 | 5.094 | **859** | 12 |
| `Linguistic` | 69.70 | 6.127 | **506** | 6 |
| `verb` | 16.98 | 3.247 | **1,203** | 70 |
| `pronoun` | 15.07 | 4.041 | **705** | 80 |
| `article` | 6.83 | 1.683 | **2,022** | 194 |
| `i` | 4.57 | 2.712 | **534** | 297 |
| `adverb` | 5.22 | 1.645 | **1,645** | 258 |
| `tone_pos` | 3.49 | 1.191 | **2,139** | 393 |
| `insight` | 2.31 | 0.565 | **6,358** | 601 |
| `emo_pos` | 1.10 | 0.681 | **2,112** | 1,279 |
| `polite` | 0.47 | 0.318 | **4,153** | 3,012 |
| `want` | 0.39 | 0.175 | **11,472** | 3,633 |
| `swear` | 0.26 | 0.318 | 2,314 | **5,456** |
| `mental` | 0.03 | 0.026 | 39,609 | **47,393** |
| `AllPunc` | 20.61 | 8.343 | **212** | 55 |
| `Exclam` | 1.16 | 1.958 | 269 | **1,212** |

**They disagree in both directions, and the disagreement is informative, not an error:**

- For **high-base-rate function words**, ORCH is 10-70× stricter. Correct, and my §2.5 T1
  threshold of 200 words is **too lenient for comparison purposes**. `function` is estimated to
  ±0.35 pp at N=200 — precise in absolute terms — but the *between-brand* differences we want to
  detect are far smaller than the 5.09 pp between-register spread, so 200 words gives a value
  you can *state* but not *compare*. `[INFERENCE]` This is the crux: my thresholds answer "can I
  print this number?" and ORCH's answer "can I claim brand A differs from brand B?". **A
  comparison needs the ORCH threshold; a description needs mine. The tool needs both, and they
  gate different UI affordances.**
- For a few **high-variance low-rate variables** (`swear`, `Exclam`), mine is stricter, because
  ORCH's signal scale is inflated by one or two extreme registers (`swear` is 525× higher in
  Tweets than Applications, §1.5), which makes σ large and the bar easy to clear — while the
  variable is still 85 % zeros at the document level and hopeless per-document.

**Resolution — the tool carries two gates, not one:**

```
GATE_DESCRIBE (my §2.5 thresholds)  -> may display the value + CI at all
GATE_COMPARE  (ORCH 00c thresholds) -> may enter a between-brand test, a distance
                                        computation, a ranking, or narrative prose
```

`[INFERENCE]` `GATE_COMPARE` is strictly the binding constraint for anything client-facing,
and it is brutal: per 00c, **only 2 of 111 variables clear it at 300 words and only 35 at 1,500
words**. That is the real product constraint and it should be surfaced in onboarding ("to
compare your voice to a competitor on more than punctuation, we need ~10,000 words per channel
per brand"), not discovered at report time. Where the two notes appear to conflict, **00c's
numbers govern comparison and mine govern display.**

### 2.6 What the tool must DO below threshold

Not "warn and show anyway". A ranked ladder of behaviours:

1. **Hard suppression with a typed reason.** Return `{value: <float>, status: "BELOW_MIN_N",
   min_n_required: 600, n_observed: 143, reportable: false}`. The number is still in the
   payload (it is arithmetically correct — Receptiviti is right about that) but `reportable:
   false` propagates to every downstream consumer: no chart, no z-score, no ranking, no
   inclusion in a distance computation, no inclusion in a test.
2. **Never render a point estimate without its CI at any N.** Below threshold the CI will be
   absurdly wide and *that is the message*. If the UI cannot render a CI, it must not render
   the number.
3. **Offer aggregation as the remedy, in the UI, at the point of failure.** "This asset is 143
   words. `polite` needs 10,000 words pooled. You have 34 assets in this channel totalling
   6,200 words — still short. Add assets or drop this metric." That is a useful message; a
   yellow triangle is not.
4. **Segment rather than pad.** `[SOURCE]` LIWC-22 supports splitting texts into "segments of
   approximately _N_ number of words" (https://www.liwc.app/help/liwc). `[INFERENCE]` Note
   this cuts the *other* way — segmentation makes units shorter and therefore noisier. It is
   useful for within-document trajectory analysis, not for fixing a minimum-N problem, and the
   tool should not offer it as a remedy for short text.
5. **Never impute, never smooth toward the norm, never floor at the base rate.** Any of these
   manufacture a value that looks reportable. If the tool substitutes the register mean for a
   missing value, every short-copy brand will be scored as "perfectly average", which is a
   confident false statement.
6. **Suppress the four summary variables below 200 words**, matching LIWC's own behaviour of
   treating them as missing on very short texts `[SOURCE]` liwc.app/help/liwc. `[INFERENCE]`
   Since their formulas are non-transparent (`[SOURCE]` manual p.8 line 309-310: "The summary
   variables are the only non-transparent dimensions in the LIWC-22 output"), we cannot compute
   their own error propagation, so we must be conservative.
7. **Report an explicit corpus-adequacy score per (brand, channel, metric)** so the deliverable
   carries its own evidence quality. Something like `words_available / words_required`, capped
   and displayed. `[INFERENCE]`

---

## 3. ZERO-INFLATION AND NON-NORMALITY

### 3.1 The sources say the data are not normal, plainly

`[SOURCE]` Tausczik & Pennebaker 2010, p.28-29 (lines 213-215) — the most important single
sentence in the corpus for this section:

> "Word categories are unlike questionnaire items. Words are rarely normally distributed, they
> generally have low base rates, and standard measures of reliability are not always
> appropriate."

`[SOURCE]` Same paper, lines 220-228, on why classical psychometrics fails on articles:

> "Tragically, words do not adhere to traditional psychometric laws that we see in
> questionnaires. … Within this text corpus, articles represent 5.43% of all words used (where
> 'a' = 1.96, 'an' = 0.19, 'the' = 3.27). The intercorrelation among these words is low but
> highly significant ('a' with 'an' = .13, 'a' with 'the' = .09, 'an' with 'the' = .09),
> resulting in Cronbach's α of .14"

`[SOURCE]` LIWC-22 manual p.11 (lines 425-428):

> "Importantly, the traditional Cronbach's α method, calculated from relative word frequencies,
> tends to sorely underestimate reliability in language categories due the highly variable base
> rates of word usage within any given category."

`[SOURCE]` LIWC-22 manual p.11 (lines 409-413):

> "It is important, then, to understand that acceptable boundaries for natural language
> reliability coefficients are lower than those commonly seen elsewhere in psychological tests.
> Put simply: behavior — particularly verbal behavior — has very different psychometric
> properties than more 'broad strokes' assessments of human psychology commonly used elsewhere."

### 3.2 How bad, quantitatively, in the official norms

`[COMPUTED]` over the 111 percentage-type variables in the norms xlsx (excluding WC, WPS and
the four summary variables which are not percentages):

- **55 of 111 (49.5 %) have SD > mean** (CV > 1). For a non-negative variable, CV > 1 is
  impossible for anything close to symmetric — it is a signature of heavy right skew and/or a
  point mass at zero.
- **85 of 111 (76.6 %) have `mean − 2SD < 0`**, i.e. a normal approximation places
  substantial probability mass below the hard floor of zero. That is a direct refutation of
  the Gaussian model, from the vendor's own published norms.

Worst offenders `[COMPUTED]`:

| variable | mean | SD | CV | mean − 2SD |
|---|---|---|---|---|
| `QMark` | 1.20 | 9.72 | 8.10 | −18.24 |
| `mental` | 0.03 | 0.13 | 4.33 | −0.23 |
| `filler` | 0.11 | 0.47 | 4.27 | −0.83 |
| `substances` | 0.06 | 0.22 | 3.67 | −0.38 |
| `wellness` | 0.05 | 0.17 | 3.40 | −0.29 |
| `sexual` | 0.08 | 0.25 | 3.12 | −0.42 |
| `Exclam` | 1.16 | 3.35 | 2.89 | −5.54 |
| `swear` | 0.26 | 0.62 | 2.38 | −0.98 |
| `polite` | 0.47 | 1.14 | 2.43 | −1.81 |
| `politic` | 0.40 | 1.04 | 2.60 | −1.68 |

`[INFERENCE]` Note `polite`, `Exclam`, `QMark` and `swear` in that list. Those are precisely
the variables a brand voice tool most wants: politeness, enthusiasm, question-asking,
irreverence. **The most brand-relevant variables are the worst-behaved distributionally.** This
is not a corner case to be handled at the edges; it is the main case.

### 3.3 What is therefore inappropriate

| statistic | why it fails here |
|---|---|
| **Raw mean + SD as a summary** | The pair (μ, σ) only summarizes a distribution if it is roughly symmetric. With CV > 1 and a zero spike, μ sits above the median and σ implies impossible negative values. Reporting "mean 0.26 % ± 0.62" for `swear` invites the reader to construct a range that includes −0.36 %. |
| **z-scores as if they were percentiles** | z = (x−μ)/σ is fine as a *rescaling*, but converting z to a percentile via Φ(z) is only valid under normality. `[COMPUTED]` §4.2 shows a z of +6.16 for `Analytic` against Conversations — Φ(6.16) = 0.9999999996, an absurd claim of one-in-a-billion extremity that is really just a non-normal tail. |
| **Pearson r** | Two failure modes. (a) Attenuation: with 70-90 % zeros the correlation is bounded well below 1 no matter the true monotone relationship. (b) Outlier leverage. `[COMPUTED]` simulation: 87 % zeros, true monotone signal, Pearson r = 0.118, Spearman ρ = 0.102. Add **one** outlier document (a single 25 %-swear asset with an average human rating) and Pearson falls to 0.041 (−0.077, a 65 % reduction) while Spearman moves to 0.102 (−0.001). One document flips the headline. |
| **t-test / Welch t-test** | Assumes approximately normal sampling distributions of means. For a variable that is 85 % zeros with n=20 documents, the CLT has not kicked in. `[COMPUTED]` normal-theory 95 % CI coverage on a 70 %-zero variable: **0.759 at n=10, 0.840 at n=20, 0.895 at n=40, 0.915 at n=100** — nominal is .95. The test is anticonservative exactly where brand corpora live (tens of assets). |
| **ANOVA / linear regression with untransformed % outcome** | Homoscedasticity fails structurally: variance of a proportion is p(1−p)/N, so variance is a *function of the mean*. Brands with higher rates automatically have larger residual variance. |
| **Cohen's d on raw percentages** | d = Δμ/σ_pooled inherits the σ problem, and because σ is mean-dependent, d is not comparable across categories with different base rates. |
| **Cronbach's α as the reliability figure** | `[SOURCE]` the manual explicitly says it "sorely underestimate[s]" reliability here (p.11) and directs readers to KR-20 instead (p.13, lines 572-573): "we recommend that readers focus primarily on the Kuder–Richardson Formula 20 (KR-20) values." |
| **Pearson correlation matrix as input to PCA/factor analysis** | Inherits every Pearson pathology, and PCA on a Pearson matrix of skewed zero-inflated variables recovers the zero/non-zero structure as a leading "factor". Use polychoric/Spearman or transform first. `[INFERENCE]` |

### 3.4 What to use instead — concrete substitutions

| purpose | use |
|---|---|
| **central tendency** | **Median** of per-document rates as primary; **10 % trimmed mean** as secondary; **pooled ratio-of-sums** (Σhits/Σwords) as the third, distinctly-labelled estimator (§1.4). Report all three when they disagree by more than the CI width — disagreement *is* information about the length/skew structure. |
| **dispersion** | **IQR** and the 10th/90th percentiles. Not SD. If a single-number spread is needed, MAD × 1.4826. |
| **interval estimate** | **BCa bootstrap**, resampling documents, ≥ 5,000 resamples (`[SOURCE]` Hayes & Krippendorff note "little additional precision is gained by setting the number of bootstrap samples larger than 10,000 or so", https://www.asc.upenn.edu/sites/default/files/2021-03/Answering%20the%20Call%20for%20a%20Standard%20Reliability%20Measure%20for%20Coding%20Data.pdf, p.~14). Percentile bootstrap is the minimum; BCa corrects for the skew that is the whole problem. Caveat `[COMPUTED]`: bootstrap coverage is *also* poor at very small n (0.755 at n=10) — the bootstrap does not rescue you from having 10 documents; it just stops lying about the lower bound (it respects the 0 floor, where the normal CI produced −0.078). |
| **two-group comparison** | **Mann-Whitney U / Wilcoxon rank-sum** for a location shift, reported with a **rank-based effect size** (Cliff's delta or the probability of superiority A = U/(n₁n₂)), because A has a direct verbal reading: "a random asset from brand X scores higher than a random asset from brand Y 68 % of the time." That sentence survives skew. Supplement with a **permutation test on the difference of medians** when you want an exact p under exchangeability. |
| **>2 groups** | Kruskal-Wallis, then pairwise Mann-Whitney under hierarchical BH (§5). |
| **modelling with covariates** | Two defensible families: (a) **beta regression / zero-one-inflated beta (ZOIB)** on the proportion (`[SOURCE]` Smithson & Verkuilen 2006, "A better lemon squeezer?", https://psycnet.apa.org/doi/10.1037/1082-989X.11.1.54 — beta "is very flexible and models skew quite well"; for the zeros, `[SOURCE]` the `zoib` R package paper https://journal.r-project.org/articles/RJ-2015-019/ notes the plain beta "does not accommodate excessive values at 0 and 1" and cites the Smithson–Verkuilen squeeze `n⁻¹(y(n−1)+0.5)`); (b) — **preferred here** — **negative binomial GLM on the raw hit count with `log(words)` as an offset**, which (i) models the actual integer data instead of a derived ratio, (ii) handles the zeros natively, (iii) handles the burstiness/overdispersion documented in §2.3 via the dispersion parameter, and (iv) makes the length dependence explicit rather than hidden in a denominator. Where zeros exceed what NB predicts, escalate to hurdle/zero-inflated NB. `[INFERENCE]` for the preference; `[SOURCE]` for NB-as-gamma-mixture-of-Poisson as the standard overdispersion remedy (Church & Gale, above; Duke STA521 notes https://www2.stat.duke.edu/courses/Fall19/sta521/lectures/Lec-10-NegativeBinomial/negative-binomial.pdf). |
| **transforms, if you must stay linear** | `arcsin(√p)` (variance-stabilizing for binomial proportions), `logit` with the Smithson-Verkuilen squeeze, or **CLR** (§3.5). `log(p + c)` requires choosing c and the choice materially changes results for a variable that is 80 % zeros — if used, c must be reported and sensitivity-tested. `[INFERENCE]` My ranking for this tool: CLR for distance/multivariate work, arcsine-root for anything that must be fed to a legacy linear routine, NB-with-offset for inference. |
| **reliability of a composite** | KR-20 from the manual's Table 2, not α (§6). |

### 3.5 Compositional data — what the percentages-of-a-common-total structure implies

The classic compositional constraint is: components are non-negative and **sum to a constant**,
so they live on a simplex, not in ℝᵏ; one component cannot rise without others falling; and
covariances are therefore **spuriously negative** by construction (Aitchison's "closure"
problem). `[SOURCE]` for the framework: CRAN Task View on Compositional Data Analysis
(https://cran.r-project.org/view=CompositionalData), the "log-ratio coordinate framework";
`[SOURCE]` for CLR as the log of each part relative to the geometric mean of all parts
(https://search.r-project.org/CRAN/refmans/nexus/html/transform_clr.html); `[SOURCE]` that CLR
"remove[s] the closure effect"
(https://mirageoscience-scigeoh5.readthedocs-hosted.com/en/latest/applications/scaling/clr.html);
`[SOURCE]` Aitchison (1986) as the origin of alr/clr
(https://compositionaldata.com/material/others/Lecture_notes_11.pdf).

**But the LIWC vector is NOT a single closed composition, and this matters.** `[COMPUTED]`
The sum of all 111 percentage-type `Total` means is **547.0 %**, not 100 %. Why:
`[SOURCE]` manual p.6 (lines 206-211):

> "the word *cried* is part of 10-word categories: affect, tone_pos, emotion, emo_neg, emo_sad,
> verbs, focuspast, communication, linguistic, and cognition. Hence, if the word *cried* is
> found in the target text, each of these 10 subdictionary scale scores will be incremented."

So a single word is counted into many categories; the vector is a **multi-set of overlapping
indicator rates**, not a partition. `[INFERENCE]` Two consequences that practitioners routinely
get wrong in opposite directions:

1. **Do not apply CLR/ALR to the whole 118-vector as if it were one composition.** The
   geometric mean of a set that double-counts `cried` ten times has no interpretation, and the
   closure logic that justifies log-ratios does not apply to a vector whose total is 547 % and
   whose total is itself text-dependent.
2. **Do apply compositional thinking to sibling sets, which ARE approximately closed.**
   `[COMPUTED]` children-sum vs parent, `Total` column:

   | sibling set | Σ children | parent | ratio |
   |---|---|---|---|
   | `i, we, you, shehe, they` → `ppron` | 10.010 | 10.240 | 0.98 |
   | `ppron, ipron` → `pronoun` | 15.070 | 15.070 | **1.00** |
   | `emo_pos, emo_neg` → `emotion` | 1.750 | 1.880 | 0.93 |
   | `affiliation, achieve, power` → `Drives` | 4.450 | 4.380 | 1.02 |
   | `politic, ethnicity, tech` → `Culture` | 0.840 | 0.850 | 0.99 |
   | `Period, Comma, QMark, Exclam, Apostro, OtherP` → `AllPunc` | 20.620 | 20.610 | **1.00** |
   | `netspeak, assent, nonflu, filler` → `Conversation` | 1.390 | 1.320 | 1.05 |
   | `article, number` → `det` | 8.970 | 14.380 | 0.62 (incomplete children) |
   | `emo_anx, emo_anger, emo_sad` → `emo_neg` | 0.390 | 0.650 | 0.60 (incomplete children) |

   Where the ratio is ≈ 1.00 the set is effectively a partition of its parent and **is** a
   composition. `[INFERENCE]` For those sets, the right representation is a **within-parent
   share** (`i / ppron` = "of the personal pronouns this brand uses, what fraction are
   first-person-singular?") and log-ratios of those shares are exactly the compositional tool.
   This also happens to be far more interpretable to a brand strategist than a raw percentage:
   "62 % of your personal pronouns are 'we'" is a sentence a CMO can act on; "your `we` is
   0.91 %" is not.
3. **The closure-induced negative correlation is real inside sibling sets.** If a brand uses
   more `you`, mechanically it uses relatively less `i` *given fixed `ppron`*. Any correlation
   analysis inside a sibling set must acknowledge that a negative correlation is the null, not
   a finding. `[INFERENCE]`
4. **Function words are ~55 % of all words** (`[SOURCE]` T&P 2010 p.29, lines 258-260: "only
   about 500 (or 0.05%) are style words. Nevertheless, style words make up about 55% of all the
   words we speak, hear, and read"; corroborated `[COMPUTED]` `function` Total mean = 54.78).
   So the whole style-vs-content split is itself a two-part composition: pushing style up
   pushes content down. A tool that reports "this brand is high on `function` AND high on
   `Physical`" is describing a partly mechanical trade-off, not two independent brand choices.

---

## 4. NORMALIZATION AND BASELINES

### 4.1 Why an absolute LIWC number is close to meaningless

`[SOURCE]` LIWC-22 manual p.15, "Variability and Context in the Measurement of Verbal
Behavior" (lines 619-625):

> "the ways in which context influences the words that people use — and the properties of those
> words — are many (van Dijk, 1999, 2009). The base rate of word use varies considerably
> depending on what people are talking about and the context of their communication. While it
> may be appropriate to use high rates of words about sex and death in your therapist's office,
> a tactful conversationalist may be less inclined to use the same words at high frequency
> while delivering a toast at their deeply religious grandmother's 105th birthday party."

`[SOURCE]` LIWC2001 manual p.12 (line 515-517):

> "By looking at this table, it is easy to see how language use can differ from person to person
> and from context to context. Obviously, when attempting to get a reliable picture of language
> use within a given person or situation, the more and lengthier the text samples, the better."

`[SOURCE]` LIWC2001 manual p.16 (lines 699-704): "Simple oneway ANOVAs indicated that word
usage was significantly different across the four settings for **all but one** of the word
categories (religion words)." That is: across just four register classes, essentially *every*
LIWC variable differs. `[INFERENCE]` An absolute value is therefore a measurement of
register + topic + brand, and register/topic usually dominate. Reporting "your `you` is 2.0 %"
without a baseline conveys almost nothing about the brand.

### 4.2 Demonstration: the same number, seven baselines

`[COMPUTED]` from the official norms. Hold the observed text constant; vary only the reference
register. (Percentiles shown via Φ(z) **only to visualize magnitude** — as §3.3 says, that
conversion is itself invalid for skewed variables.)

**Observed `i` = 3.0 %:**

| baseline | mean | SD | z | Φ(z) |
|---|---|---|---|---|
| NYT | 0.671 | 1.222 | **+1.91** | 97.2 % |
| Emails | 1.849 | 1.986 | +0.58 | 71.9 % |
| Speeches | 2.247 | 1.370 | +0.55 | 70.9 % |
| Total | 4.570 | 3.490 | −0.45 | 32.6 % |
| Yelp | 4.771 | 3.355 | −0.53 | 29.9 % |
| Tweets | 5.485 | 3.568 | −0.70 | 24.3 % |
| Blogs | 6.269 | 2.982 | −1.10 | 13.7 % |
| Conversations | 7.479 | 2.056 | **−2.18** | 1.5 % |

Same copy: "**extremely self-focused, 97th percentile**" or "**strikingly impersonal, 1.5th
percentile**". A 4.09-z swing from a choice the analyst may not even realize they made.

**Observed `Analytic` = 60.0:**

| baseline | mean | SD | z |
|---|---|---|---|
| Conversations | 9.456 | 8.209 | **+6.16** |
| Blogs | 38.695 | 23.198 | +0.92 |
| Tweets | 42.855 | 27.481 | +0.62 |
| Total | 49.520 | 29.920 | +0.35 |
| Emails | 75.968 | 20.063 | −0.80 |
| Speeches | 75.929 | 17.698 | −0.90 |
| NYT | 87.625 | 12.407 | **−2.23** |

8.39-z swing. `[INFERENCE]` Note `Analytic` is one of the four headline summary variables that
every LIWC-based product puts on the front page.

**Observed `you` = 2.0 %:** Speeches z = **+3.44**; NYT z = +2.58; Yelp +0.76; Blogs +0.50;
Total +0.18; Emails −0.04; Tweets −0.65; Conversations **−1.26**. 4.70-z swing.

**Observed `emo_pos` = 1.5 %:** NYT z = **+2.78**; Speeches +1.68; Emails +1.39; Total +0.34;
Blogs +0.46; Yelp +0.10; Conversations −0.06; Tweets **−0.27**. 3.05-z swing.

**Observed `article` = 5.5 %:** Conversations z = **+1.00**; Tweets +0.51; Blogs −0.29;
Total −0.55; Emails −0.82; Yelp −0.90; Speeches −1.55; NYT **−2.06**. 3.06-z swing.

**Systematic version.** `[COMPUTED]` For every variable, I fixed the observed value at the
grand (`Total`) mean — i.e. a maximally unremarkable text — and computed its z against each of
the 15 registers. The **swing** column is max z − min z, attributable *purely* to baseline
choice with the text held constant:

| variable | swing (z) | lowest-z register | highest-z register |
|---|---|---|---|
| `filler` | 348.55 | Conversations −0.73 | Speeches +347.82 |
| `Apostro` | 53.72 | Movies −2.18 | NYT +51.54 |
| `Exclam` | 44.09 | Facebook −0.72 | Speeches +43.37 |
| `swear` | 18.86 | Reddit −0.68 | Applications +18.18 |
| `QMark` | 17.06 | Movies −1.69 | Applications +15.37 |
| `Conversation` | 16.09 | Conversations −1.65 | Applications +14.44 |
| `netspeak` | 12.58 | Facebook −0.92 | Applications +11.66 |
| `assent` | 12.24 | Conversations −1.50 | Applications +10.74 |
| `you` | 11.14 | Movies −2.63 | Applications +8.50 |
| **`Analytic`** | **8.14** | Applications −3.26 | Conversations +4.88 |
| `nonflu` | 7.95 | Conversations −1.12 | Speeches +6.83 |
| **`Clout`** | **6.74** | Movies −2.56 | SOC +4.18 |
| `work` | 6.52 | Applications −2.38 | Novels +4.15 |
| `negate` | 5.94 | Movies −1.77 | Applications +4.17 |
| `BigWords` | 5.74 | Applications −2.75 | Conversations +3.00 |
| `i` | 5.58 | SOC −2.39 | NYT +3.19 |
| `pronoun` | 4.71 | Conversations −2.39 | NYT +2.32 |
| `Linguistic` | 4.50 | Conversations −2.80 | NYT +1.70 |

**Median swing across all 116 variables = 2.82 z.** `[INFERENCE]` A 2.82-z median swing means
the *typical* variable can be moved from "well below average" to "well above average" purely by
changing the reference corpus. **This is the strongest quantitative statement in this whole
document and it should be on the tool's methodology page.** Register choice is not a parameter;
it is the measurement.

### 4.3 The four baseline options, ranked

**Option A — z against a register-matched reference corpus.** `[RECOMMENDED PRIMARY.]`
- Requires a reference corpus in the *same register* as the copy being scored: marketing
  landing pages against marketing landing pages; social captions against social captions.
- **Problem:** the official Test Kitchen registers are Applications, Blogs, Conversations,
  Emails, Facebook, Movies, Novels, NYT, Reddit, Short Stories, SOC, Speeches, TAT, Tweets,
  Yelp. **None of these is marketing copy.** `[COMPUTED]` from the xlsx header. The closest
  are Tweets/Facebook (for social) and Applications (which is `[UNKNOWN]` in content — the
  manual's Appendix A would specify; I did not read it closely enough to state what
  "Applications" contains, and I will not guess).
- `[INFERENCE]` **Therefore the single highest-value engineering task in this whole tool is
  building a register-matched marketing-copy reference corpus.** Without it, every z-score is
  computed against the wrong register and §4.2 says the error is ~3 z. No amount of
  statistical sophistication downstream recovers from this. I would rank corpus construction
  above every modelling decision in this document.
- **Corroborating source for the general point:** `[SOURCE]` the SE systematic review, §5.5.2,
  is entirely about this failure mode in a different domain — "Previous research that has
  identified numerous correlations between various LIWC categories and a wide range of social
  and psychological phenomena has primarily focused on general text [22]. Given the
  complexities associated with the transition of psychometric tools to other fileds [29], care
  should be taken when adopting tools such as LIWC in Software Engineering studies."
  (2503.05992v2.txt lines 1436-1441). Replace "Software Engineering" with "marketing copy" and
  it is the same warning.

**Option B — percentile against a norm table.** `[RECOMMENDED as the display layer.]`
- Compute the **empirical** percentile (rank of the observed value within the reference
  corpus's own distribution of per-document values), **not** Φ(z). Empirical percentiles need
  no distributional assumption and are exactly what §3 demands.
- **Blocker:** the published xlsx gives only means and SDs, **not distributions or
  percentiles**. `[COMPUTED]`/`[SOURCE]` — I opened the file; it has 15 register blocks each
  with exactly `Mean` and `Std. Deviation`. So empirical percentiles against the Test Kitchen
  corpus are **not computable from public data**. `[SOURCE]` the manual p.8 lines 358-359: "Due
  to the nature of several of the data sources, the Test Kitchen corpus is not readily
  available for research" — so we cannot recompute them either. `[INFERENCE]` This forces the
  tool to build its own reference distributions, reinforcing Option A's conclusion.
- Note `[SOURCE]` the four summary variables are *already* percentiles: manual p.8 lines
  308-309, "measures are calculated, then converted to percentiles based on standardized scores
  from large comparison corpora." So Analytic/Clout/Authentic/Tone are percentile scores
  against **LIWC's** undisclosed comparison corpora — a baseline you did not choose and cannot
  inspect. `[INFERENCE]` This is a strong argument for treating the four summary variables as
  *interesting but non-auditable* and never letting them carry a headline claim alone.

**Option C — comparison to a competitor set.** `[RECOMMENDED as the primary business framing.]`
- Strongest property: **register is automatically matched** if you collect competitors'
  same-channel copy. The confound you cannot control (register) is differenced out.
- Second strongest: it is the question clients actually ask ("do we sound different from
  them?").
- Costs: the reference set is small (5-20 brands), so percentile resolution is coarse — with 10
  competitors, the finest percentile granularity is 10 points, and "we are 90th percentile"
  means "we are top of 10", which is one brand's worth of evidence. Requires a rank-based
  presentation ("2nd of 11") rather than a percentile. `[INFERENCE]`
- Also: a competitor set has a *category* voice. If the whole category is formal, being
  average-in-category tells you nothing about being formal in absolute terms. So Option C must
  be reported *alongside* Option A, never instead of it.

**Option D — comparison to the brand's own history.** `[RECOMMENDED for drift detection.]`
- Best signal-to-noise of all four, because brand identity is held constant and only time
  varies. Also the only option that supports the question "are we drifting?"
- Costs: says nothing about whether the voice is *good* or *distinctive*; a brand can be
  perfectly self-consistent and indistinguishable from its category. And it requires a
  time-stamped archive that most clients do not have. Additionally, the channel mix changes
  over time, which re-imports the §1 aggregation problem as a *time-varying* confound —
  a brand that shifted from blogs to TikTok will show huge "voice drift" that is entirely
  channel mix. **Drift must be computed within channel.** `[INFERENCE]`

### 4.4 The recommended composite score, and its guardrails

```
For each (brand, channel, metric):
  raw            : pooled or per-doc estimate per §1.4 + §2.5, with BCa CI
  vs_register    : rank/robust-z against a REGISTER-MATCHED marketing reference corpus  [A]
  vs_competitors : rank within the competitor set for the same channel                  [C]
  vs_self        : change vs the brand's own trailing window, same channel              [D]
  reliability    : KR-20 tier from manual Table 2                                       [§6]
  adequacy       : words_available / words_required                                     [§2.5]
```

Guardrails:
- **Never display a normalized score without naming its baseline in the same visual element.**
  Not in a tooltip, not in a footnote. The §4.2 table is the reason.
- **Use robust z** — `(x − median_ref) / (1.4826 · MAD_ref)` — not `(x − mean)/SD`, so the
  reference location and scale are not themselves distorted by the reference corpus's own
  outliers. `[INFERENCE]`
- **Refuse to compute vs_register when no register-matched corpus exists for that channel.**
  Falling back to `Total` is the tempting failure and it is a ~3-z error (§4.2).
- **Cap displayed z at ±3 and label anything beyond as "off-scale"** rather than printing
  z = +6.16, which invites a percentile reading that is nonsense.

---

## 5. MULTIPLE COMPARISONS

### 5.1 How many spurious differences

`[COMPUTED]` under a global null (no real differences), at α = .05:

| m tests | expected false positives | P(≥ 1 false positive) |
|---|---|---|
| 118 | **5.9** | **0.9976** |
| 102 | 5.1 | 0.9947 |
| 80 | 4.0 | 0.9835 |
| 50 | 2.5 | 0.9231 |
| 20 | 1.0 | 0.6415 |

So: **compare any two brands on the full LIWC output and you will find about six "significant
differences" even if the brands are linguistically identical, with 99.76 % probability of
finding at least one.** `[INFERENCE]` This is the mechanism behind essentially every
"we analysed 2 brands and found they differ on X" LinkedIn post. A narrative-generating tool is
*especially* dangerous here, because six random categories are more than enough raw material
for a confident, fluent, entirely false story.

Bonferroni thresholds `[COMPUTED]`: m=118 → α = 0.000424; m=102 → 0.000490; m=80 → 0.000625.

`[COMPUTED]` **Important nuance on correlation:** the expected number of false positives is
m·α **regardless of correlation** (linearity of expectation). Correlation changes the
*variance* of the false-positive count and the family-wise error rate — it does not reduce the
expected count. So the "but the variables are correlated so it's fewer tests really" defence is
wrong about the expected count; it is right only that FWER procedures are conservative.

### 5.2 Recommended correction: hierarchical BH over the LIWC tree

`[SOURCE]` The LIWC-22 dictionary is explicitly hierarchical — manual p.6 (lines 209-211):

> "Most, but not all, of the LIWC-22 categories are arranged hierarchically. All sadness words,
> by definition, belong to the broader 'emo_neg', 'emotion', 'tone_neg', as well as the overall
> 'affect' category."

`[SOURCE]` The right formal machinery is Yekutieli's hierarchical FDR: "Hierarchical False
Discovery Rate-Controlling Methodology", *JASA*
(https://www.tandfonline.com/doi/abs/10.1198/016214507000001373; author PDF
http://www.math.tau.ac.il/~yekutiel/papers/JASA%20FDR%20trees.pdf). Its abstract: hypotheses
are arranged so that "the tested hypotheses are arranged in a tree of disjoint subfamilies", and
then "the subfamilies of hypotheses are hierarchically tested by the Benjamini and Hochberg
FDR-controlling (BH) procedure." Implementation exists: `[SOURCE]` R package `structSSI`
(https://pmc.ncbi.nlm.nih.gov/articles/PMC4764101/, https://cran.r-project.org/web/packages/structSSI/structSSI.pdf,
`hFDR.adjust` https://rdrr.io/cran/structSSI/man/hFDR.adjust.html), described as controlling
"the FDR for tests with the same parent … using the Benjamini-Hochberg" method.

**Concrete procedure for this tool:**

```
Level 0 (gate)  : Test the ~8 top-level constructs only
                  {Linguistic, Drives, Cognition, Affect, Social, Culture, Lifestyle,
                   Physical, Perception, Conversation, + the 4 summary vars}
                  BH at q = .05 within this family (m ≈ 12).
Level 1         : For each Level-0 node that SURVIVED, test its direct children.
                  BH at q = .05 within that sibling set only (m = 2-6 typically).
Level 2         : For each Level-1 node that survived, test its children. Same rule.
Never test      : a child whose parent did not survive. Report it as "not examined",
                  not as "not significant".
```

`[INFERENCE]` Why this is better than flat BH over 118: (a) it matches the semantics — nobody
wants to hear "your `emo_sad` differs" if `Affect` does not; (b) each family is small (2-12), so
the BH penalty is mild and power is preserved for the tests that matter; (c) it produces a
readable narrative by construction, top-down; (d) it prevents the pathology where a flat
correction kills a genuinely large top-level effect because 80 irrelevant leaves were also
tested.

**Fallback if hierarchical FDR is too much machinery for v1:** flat BH at q = .05 over a
**pre-registered subset** of ≤ 25 variables chosen for brand-voice relevance *before* looking at
the data, with everything else marked exploratory and unreportable. That is a legitimate,
much simpler design and it is honest. What is *not* acceptable is flat BH over 118 with the
significant ones then written up as findings — the selection is the problem, not the α.

### 5.3 Why the tree means the tests are not independent — three distinct mechanisms

1. **Subset containment (deterministic).** `[SOURCE]` manual p.6: every `emo_sad` word is by
   construction also an `emo_neg`, `emotion`, `tone_neg` and `affect` word. So the `affect`
   count *includes* the `emo_sad` count. The tests share raw observations; the parent's
   statistic is a deterministic function that includes the child's. These are not merely
   correlated, they are nested. Testing both and reporting both as independent evidence is
   double-counting the same words. `[INFERENCE]`
2. **Multi-category membership (crossing the tree).** `[SOURCE]` manual p.6: `cried` is in ten
   categories, including ones on different branches (`verbs`, `focuspast`, `communication`,
   `cognition`, and the whole affect chain). So even *non-nested* variables share words. The
   dependency graph is not a tree — it is a DAG with cross-branch edges. `[INFERENCE]` This
   means Yekutieli's "tree of **disjoint** subfamilies" is only approximately satisfied by
   LIWC, and the tool should say so rather than claim exact FDR control. Direction of the
   error is `[UNKNOWN]` to me without simulation.
3. **Compositional closure (§3.5).** Within a sibling set that partitions its parent, the
   components are negatively coupled by construction. So sibling tests are dependent in a
   *known direction* even beyond shared words.

Additional independent-dependence source: **document-level clustering.** All 118 variables are
computed from the same documents, so a single unusual document perturbs all of them together.
Any resampling-based correction must resample **documents**, not variable-wise, or it will
understate dependence. `[INFERENCE]`

### 5.3b RECONCILIATION with the effective-dimensionality note

`research/00d-effective-dimensionality.md` computes, via PCA
on the 116 variables × 15 register corpora, that **the participation ratio is 6.75** — "roughly
seven, not 116" effective dimensions — and concludes that "Bonferroni over 116 is far too
conservative given ~7 effective dimensions, while no correction at all is far too permissive."

I agree with the conclusion and need to sharpen one point, because the two claims can look
contradictory:

- **My §5.1 claim:** the *expected number* of false positives is m·α ≈ 5.9 **regardless of
  correlation**, by linearity of expectation. This is unconditionally true.
- **The 00d claim:** Bonferroni over 116 is over-conservative given ~7 effective dimensions.
  Also true — Bonferroni controls **FWER**, and under strong positive dependence the actual
  FWER at nominal α is far below α, so power is needlessly sacrificed.

These are not in conflict: correlation does not reduce the *expected count* of false positives
but does make FWER procedures conservative. `[INFERENCE]` The practical upshot is that
**neither m=116 nor m=7 is the right divisor**, and the fix is not to guess an effective m but
to use a procedure that is dependence-tolerant by construction. Ranked:

1. **Hierarchical BH over the category tree (§5.2)** — small families, so the divisor is 2-12
   per family rather than 116. This is my primary recommendation and it is *compatible* with
   00d: hierarchical BH effectively exploits the same redundancy that drives the participation
   ratio down, but does so through the known structure rather than an estimated m_eff.
2. **Test the reduced components instead of the raw variables** (00d's alternative, §8). ~7-10
   tests, near-independent by construction, minimal correction penalty. Cleanest statistically,
   at the cost of interpretability of the failing dimension.
3. **BY (Benjamini-Yekutieli)** if arbitrary dependence must be assumed — but it is conservative
   by a factor of `Σ1/i ≈ 5.4` at m=116, which throws away most of the power 00d is trying to
   preserve. Not recommended.

**Important scope caveat on 00d that affects §8.** 00d's PCA is computed on **15 register
means** — i.e. it characterizes *between-register* variation. Brand voice comparison happens
**within register, between brands**. `[INFERENCE]` Those are different covariance structures
and there is no guarantee the effective dimensionality is the same, or that PC1 (which 00d
identifies as the formality axis, loading `Analytic`/`BigWords`/`prep`/`article`) is even the
leading axis within a single register — formality is largely *fixed* by register, so within a
register its variance may be much smaller. 00d itself flags this: "Recompute the factor solution
on brand copy before trusting it." My §8.1 condition 1 (fit and freeze on a marketing-copy
reference corpus) is the same requirement stated as a design constraint. The convergence of
00d's participation ratio of 6.75 with my independently-arrived-at target of 6-10 factors (§8.1)
is encouraging but **not confirmation** — they are estimates of two different quantities.

### 5.4 What to report

- Report **effect sizes with CIs for everything**, and **p-values/q-values for only the
  pre-declared family**. `[INFERENCE]` Effect sizes do not have a multiplicity problem in the
  same way — a CI is a CI — but the *selection* of which effect to headline does. So:
  show the full table with CIs, and let only q-surviving nodes generate prose.
- Report the **number of tests performed** on the face of the output. If the tool ran 118
  comparisons, that number belongs next to the findings.
- `[COMPUTED]` illustrative BH behaviour: with 118 tests of which 10 are true effects
  (p < .002) and 108 null, raw p < .05 flagged **13**; BH at q = .05 kept **10** — it removed
  the three noise hits and kept all the real ones. BH is not merely conservative; on realistic
  signal it is close to free.

---

## 6. RELIABILITY-AWARE REPORTING

### 6.1 What Table 2 actually contains

`[SOURCE]` LIWC-22 manual Table 2, pp.11-13 (lines 432-573), gives **Cronbach's α and KR-20 for
102 categories** (`[COMPUTED]` count from my transcription; the summary variables and WC have
"-" for both). The manual's own instruction, note to Table 2 (lines 571-573):

> "For the purpose of 'translating' LIWC category internal consistencies with relation to what
> one might expect to see in other assessment methods, such as self-report questionnaires, we
> recommend that readers focus primarily on the Kuder–Richardson Formula 20 (KR-20) values."

and p.11 (lines 427-428): "The Kuder–Richardson Formula 20 should generally be considered to be
a more 'true' approximation of each category's true internal consistency."

`[COMPUTED]` distribution of the 102 published KR-20 values:

| tier | n | % | members |
|---|---|---|---|
| **KR-20 ≥ .90** | 60 | 59 % | `Linguistic` 1.00, `function` .99, `verb` .99, `adj` .99, `Cognition` .99, `cogproc` .99, `Affect` .99, `Social` .99, `Perception` .99, `Drives` .98, `tone_pos` .98, `tone_neg` .98, `socbehav` .98, `physical` .98, `allure` .98, `space` .98, `focuspast` .98, `pronoun` .97, `auxverb` .97, `adverb` .97, `emotion` .97, `socrefs` .97, `lifestyle` .97, `motion` .97, `time` .97, `quantity` .96, `power` .96, `insight` .96, `focuspresent` .96, `Conversation` .96, `netspeak` .96, `ppron` .95, `det` .95, `prep` .95, `emo_neg` .95, `comm` .95, `work` .95, `affiliation` .94, `tentat` .94, `differ` .94, `visual` .94, `emo_pos` .93, `swear` .93, `food` .93, `negate` .92, `achieve` .92, `Culture` .92, `health` .92, `focusfuture` .92, `ipron` .91, `discrep` .91, `male` .91, `politic` .91, `leisure` .91, `money` .91, `auditory` .91, `cause` .90, `moral` .90, `relig` .90, `feeling` .90 |
| **.80 ≤ KR-20 < .90** | 22 | 22 % | `conj` .89, `prosocial` .89, `family` .89, `female` .89, `allnone` .88, `certitude` .88, `conflict` .88, `number` .87, `polite` .87, `sexual` .86, `risk` .86, `attention` .86, `i` .85, `acquire` .85, `shehe` .83, `home` .83, `death` .83, `you` .82, `emo_anger` .82, `tech` .82, `emo_anx` .80, `emo_sad` .80 |
| **.70 ≤ KR-20 < .80** | 11 | 11 % | `ethnicity` .79, `illness` .79, `curiosity` .79, `we` .78, `need` .76, `want` .76, `friend` .75, `reward` .74, `nonflu` .74, `substances` .72, `assent` .72 |
| **KR-20 < .70** | 9 | 9 % | `they` .69, `fulfill` .68, `lack` .65, `memory` .64, `mental` .63, `fatigue` .63, **`article` .61**, `filler` .61, **`wellness` .57** |

The brief's example is real: `wellness` = **0.57** and `Linguistic` = **1.00** sit in the same
output table. Also note **`article` = 0.61** — one of the most theoretically load-bearing
variables in the whole Pennebaker programme (it drives `Analytic`) has one of the nine lowest
KR-20s. `[SOURCE]` T&P 2010 explains exactly why (lines 215-228): the three article words are
functionally identical but barely intercorrelated, α = .14. `[INFERENCE]` This is the clean
case where low internal consistency does **not** mean low validity — articles are a coherent
*linguistic* construct regardless of whether "a" and "the" co-occur. The manual concurs
(p.7 lines 296-298): "Several linguistic categories, such as pronouns and prepositions,
constitute established linguistic constructs and were therefore not a part of the omission
process." **So the reliability rule must have a carve-out for closed-class function-word
categories, or it will suppress the tool's best variables.**

### 6.2 Why reliability must gate the display — the arithmetic

`[COMPUTED]` **Attenuation ceiling.** With a human brand-voice rating of reliability .80, the
maximum observable correlation with a LIWC category is `√(.80 · KR-20)`:

| KR-20 | ceiling r |
|---|---|
| 0.57 | 0.675 |
| 0.63 | 0.710 |
| 0.72 | 0.759 |
| 0.80 | 0.800 |
| 0.90 | 0.849 |
| 0.98 | 0.885 |
| 0.99 | 0.890 |

`[COMPUTED]` **Standard error of measurement**, `SEM = SD·√(1 − KR-20)`, and the resulting 95 %
band on a *single observed z-score*:

| KR-20 | SEM (SD units) | 95 % CI on one z |
|---|---|---|
| 0.57 | 0.656 | **±1.29 z** |
| 0.63 | 0.608 | ±1.19 z |
| 0.72 | 0.529 | ±1.04 z |
| 0.80 | 0.447 | ±0.88 z |
| 0.90 | 0.316 | ±0.62 z |
| 0.95 | 0.224 | ±0.44 z |
| 0.98 | 0.141 | ±0.28 z |
| 0.99 | 0.100 | ±0.20 z |

`[INFERENCE]` Read the top row: for `wellness` (KR-20 = .57), an observed z of +1.0 has a
measurement-error band of roughly −0.3 to +2.3. It is not distinguishable from average. For
`Linguistic` (KR-20 = 1.00) the band is ±0.00 from *this* source of error. Rendering those two
with the same bar height, the same colour saturation, and the same confident sentence is a
misrepresentation, and it is quantifiable — a factor of ~6.5 in SEM between the extremes.

### 6.3 CONCRETE RULE

```
tier(category) :=
  L  (LINGUISTIC CARVE-OUT) if category is a closed-class function-word category
        {article, prep, conj, auxverb, ipron, ppron, i, we, you, shehe, they, det, negate,
         number, quantity, adverb}
     -> treat as tier A regardless of KR-20, because these are definitional linguistic
        constructs, not latent psychological scales (manual p.7 lines 296-298).
        MUST carry a footnote: "internal consistency is not the relevant reliability
        criterion for closed-class categories."
  A  if KR-20 >= 0.90            (n=60)
  B  if 0.80 <= KR-20 < 0.90     (n=22)
  C  if 0.70 <= KR-20 < 0.80     (n=11)
  D  if KR-20 < 0.70             (n=9)
  X  if KR-20 is not published   (WC, WPS, Analytic, Clout, Authentic, Tone, BigWords, Dic,
                                  and any custom dictionary)
```

| tier | may headline a finding? | visual treatment | CI widening | prose |
|---|---|---|---|---|
| **A / L** | yes | full saturation, solid bar | measurement error negligible; show sampling CI only | assertive: "X is markedly higher than…" |
| **B** | yes, with hedge | full saturation, solid bar | widen displayed CI by `√(1−KR20)·SD_ref` (0.32-0.45 SD) | hedged: "X appears higher…" |
| **C** | **no** — supporting evidence only | 60 % opacity, hatched bar | widen by 0.45-0.55 SD | descriptive only, no comparative claim |
| **D** | **no** — never surfaced by default | collapsed behind an "exploratory metrics" disclosure; 40 % opacity | widen by 0.55-0.66 SD | "measured but not interpretable at this reliability" |
| **X** | only if independently validated in-house | distinct visual family (different shape, not just colour) | `[UNKNOWN]` — cannot compute; must state so | must name the missing reliability evidence |

Additional hard rules:
- **Tier D and C variables are excluded from the distance/similarity computation (§7)** and
  from factor analysis inputs (§8) by default. A composite is only as reliable as its
  components; adding nine sub-.70 variables to a 118-dim distance injects noise into every
  brand comparison.
- **A tier-D variable may never be the sole basis of a recommendation.** If the narrative
  generator wants to say something about `wellness`, it must be corroborated by at least one
  tier-A/B variable or by human review.
- **Never combine tiers into an unweighted composite.** If a composite spans tiers, weight
  components by KR-20 (or by `KR-20` as a reliability weight) and disclose the weights.
- **Show KR-20 numerically on hover/detail for every metric.** It is published; hiding it is a
  choice to be less auditable than the source.
- The tier boundaries (.90/.80/.70) are `[INFERENCE]` mine, chosen to align with the
  conventional psychometric bands and with the ICC bands in `[SOURCE]` Koo & Li 2016
  ("Values less than 0.5 are indicative of poor reliability", 0.5-0.75 moderate, 0.75-0.9 good,
  "values greater than 0.90 indicate excellent reliability",
  https://pmc.ncbi.nlm.nih.gov/articles/PMC4913118/). But note the manual's warning (p.11 lines
  409-413) that "acceptable boundaries for natural language reliability coefficients are lower
  than those commonly seen elsewhere" — so these bands are *stricter* than Pennebaker would
  require. I am choosing strictness deliberately for a commercial tool that will be quoted back
  at us; a research tool could reasonably shift each band down 0.05-0.10.

---

## 7. DISTANCE AND SIMILARITY

### 7.1 Why raw Euclidean on percentages is wrong — four independent reasons

1. **Scale domination.** `[COMPUTED]` `Linguistic` has `Total` mean 69.7 and SD 8.32; `mental`
   has mean 0.03 and SD 0.13. In raw percentage units, a 1-SD move in `Linguistic` contributes
   `8.32² = 69.2` to squared Euclidean distance while a 1-SD move in `mental` contributes
   `0.0169` — a ratio of **4,100×**. The distance is essentially `|Δ function-word rate|` with
   118 decorative dimensions. Every "brand voice fingerprint" chart built on raw Euclidean is
   a chart of function-word density.
2. **Redundancy inflation.** `[SOURCE]` manual p.6: `cried` increments ten categories. So a
   brand that uses more sad past-tense verbs moves in ~10 dimensions at once. Euclidean
   distance adds those ten as if they were ten independent pieces of evidence, **squaring** an
   effect that should be counted once. Nested pairs (`emo_sad` ⊂ `emo_neg` ⊂ `emotion` ⊂
   `tone_neg` ⊂ `Affect`) are the extreme case: five dimensions, one fact.
3. **Wrong geometry for proportions.** A change from 0.1 % to 0.2 % (a doubling) and from
   50.0 % to 50.1 % (a 0.2 % relative change) contribute *identically* to Euclidean distance.
   For rates, the meaningful comparison is multiplicative, not additive. This is the standard
   compositional argument (§3.5) and is why log-ratio geometry exists. `[SOURCE]` on Aitchison
   distance being the right metric after CLR:
   https://arxiv.org/abs/2607.15238 — "Euclidean distances correspond to Aitchison distances"
   after the centred log-ratio mapping. (Caveat: that paper is about character/bigram
   distributions for language ID, not LIWC; cited for the geometric claim only.)
4. **Zero mass.** With 70-90 % zeros in the rare categories, most pairwise coordinate
   differences are exactly 0, so those dimensions contribute nothing most of the time and
   everything occasionally. Distance becomes lumpy and outlier-driven, exactly as Pearson does
   in §3.3.

### 7.2 Recommended pipeline

```
1. FEATURE SELECTION      Drop tier C/D (§6.3). Drop redundant parents OR children --
                          keep ONE level of the hierarchy per branch, not both.
                          Drop tier-X non-transparent summary vars from the distance
                          (they are already composites of the others).
                          Target: 25-45 features, not 118.
2. LENGTH GUARD           Only (brand, channel) cells meeting the §2.5 pooled thresholds
                          for ALL retained features enter the distance.
3. TRANSFORM              Primary:   within-parent SHARES -> CLR within each sibling set
                                     (this is the compositionally correct move, §3.5)
                          Secondary: arcsin(sqrt(p)) on each retained rate
                                     (variance-stabilizing, keeps interpretability)
                          Do NOT: log(p) without an additive constant; do NOT raw p.
4. STANDARDIZE            Robust z using the REFERENCE corpus's median and MAD
                          (not the sample's own -- otherwise distance depends on which
                          brands happen to be in the comparison set).
5. DECORRELATE            Either
                          (a) Mahalanobis with a SHRINKAGE covariance estimated on the
                              REFERENCE corpus (Ledoit-Wolf / OAS), or
                          (b) PCA/EFA to k = 8-15 components on the reference corpus,
                              then Euclidean in component space (§8).
                          (b) is preferred for a product because components are namable.
6. DISTANCE               Euclidean in the decorrelated space. Report also the per-feature
                          signed contributions so the number is explainable.
7. CALIBRATE              Convert the raw distance to a percentile against the distribution
                          of distances between REFERENCE documents, so "how far is this copy
                          from our voice" is expressed in units the user can read
                          ("further from your voice than 82% of your own past copy").
```

### 7.3 Mahalanobis: the sample-size trap, quantified

`[COMPUTED]` simulation, p = 60 features, reference sample of n documents, covariance
estimated from the sample, then Mahalanobis `D²` computed for fresh in-distribution points.
A correctly calibrated `D²` should average ≈ p = 60:

| n | n/p | mean D² (target 60) |
|---|---|---|
| 30 | 0.5 | −6.7 × 10¹⁶ (covariance singular; garbage) |
| 61 | 1.0 | 26,700 |
| 90 | 1.5 | 183.4 |
| 120 | 2.0 | 128.7 |
| 300 | 5.0 | 74.5 |
| 600 | 10.0 | 66.3 |
| 1,200 | 20.0 | 63.6 |
| 6,000 | 100.0 | 60.1 |

Matching theory `[COMPUTED]`: `E[D²] = p(n−1)/(n−p−2)`, giving inflation factors 3.18× at
n=90, 2.05× at n=120, 1.26× at n=300, 1.11× at n=600, 1.05× at n=1,200.

`[INFERENCE]` **Practical rule: Mahalanobis needs n ≥ 10p reference documents, and n ≥ 20p to
be comfortable.** With p = 40 retained features that is 400-800 reference documents minimum. A
typical brand has fewer assets than that, which means **the covariance must be estimated on the
reference corpus (many brands, many documents), not on the brand being scored.** If the
reference corpus is small, use shrinkage (`[SOURCE]` Ledoit-Wolf shrinkage covariance is the
standard remedy in the anomaly-detection literature, e.g.
https://www.sciencedirect.com/science/article/pii/S0263224126021986; general statement of the
difficulty at https://www.emergentmind.com/topics/mahalanobis-distance-scores-mds — "stable
covariance estimation in high dimensions") or fall back to PCA. If neither is possible,
**refuse to compute Mahalanobis** rather than returning the n=61 answer of 26,700.

`[SOURCE]` For the theoretical treatment of MD in high dimensions and the p/n → c asymptotics:
https://arxiv.org/abs/1904.09204 and https://www.mdpi.com/2227-7390/9/16/1877. I did not read
either in full; cited as pointers, not as support for a specific number.
`[UNKNOWN]` I could not find any published guidance specific to *LIWC* feature spaces —
no source I opened addresses Mahalanobis on LIWC vectors. The n ≥ 10p rule is my own,
derived from the simulation above.

### 7.4 Language Style Matching — the formula, sourced

`[SOURCE]` LIWC-22 manual p.4 (lines 167-174) describes the module:

> "When describing the 'style' of someone's language, we typically are basing our evaluation on
> the ways in which authors use function words (e.g., pronouns, articles, auxiliary verbs,
> prepositions, and other short, common words). The Language Style Matching (LSM) module
> compares the language style among different texts. LSM analyses can provide a metric of how
> similarly two people talk with each other in dyads or larger groups, whether they write in
> similar styles, or more broadly how similarly two or more groups may be writing or thinking
> alike (Ireland & Pennebaker, 2010)."

`[SOURCE]` The LIWC help page (https://www.liwc.app/help/lsm) confirms the structure but
publishes the equation **only as an image** (`lsm-01.png`), so it cannot be quoted from there.
It does state verbatim: **"The 0.0001 in the denominator is there to prevent dividing by zero"**,
applying "in the rare cases that a dyad uses no function words in a particular category"; that
similarity is computed per category "then averaged to create a composite measure of LSM"; that
LSM is "calculated by calculating people's similarity in the use of function words (e.g.,
articles, prepositions, conjunctions, and so on)"; and — importantly for us — **"there are many
ways that LSM can be calculated"** and "different researchers will have different needs."

`[SOURCE]` **The formula, quoted from a peer-reviewed open-access paper that prints it
algebraically** — Brinberg & Ram, "Do New Romantic Couples Use More Similar Language Over Time?
Evidence from Intensive Longitudinal Text Messages", *Journal of Communication* (2021),
PMC8315721, https://pmc.ncbi.nlm.nih.gov/articles/PMC8315721/ , their Equation 1:

```
LSM = (1/K) · Σ_{k=1}^{K} [ 1 − ( |π₁ₖ − π₂ₖ| / (π₁ₖ + π₂ₖ + 0.0001) ) ]
```

where, in the authors' words, π₁ₖ and π₂ₖ are "the proportion of k = 1 to K types of function
words used by Partner 1 and Partner 2"; the absolute difference is "normalized for total use of
each category and number of categories"; the constant is added "to avoid division by zero"; and
K = 9. Range 0-1, higher = more alignment.

**The nine categories, per that paper** `[SOURCE]`: articles; auxiliary verbs; conjunctions;
adverbs of high frequency; impersonal pronouns; negations; personal pronouns; prepositions;
quantifiers. (Computed from LIWC2015.)

**Category-list disagreement across papers** — worth recording because it means "LSM" is not
one number:
- `[SOURCE]` Borelli et al., *Psychoanalytic Psychology* 2019, PMC6764769
  (https://pmc.ncbi.nlm.nih.gov/articles/PMC6764769/) lists nine: auxiliary verbs, articles,
  common adverbs, personal pronouns, indefinite pronouns, prepositions and relative pronouns,
  negations, conjunctions, quantifiers. That paper prints **no equation** and **no denominator
  constant** — it describes the procedure verbally and credits Gonzales et al. (2010). Its
  observed LSM range was **.84 to .91**, useful as a sanity anchor: real LSM values are
  compressed near the top of the scale.
- `[SOURCE]` Markowitz, *Scientific Reports* 2025, PMC11730353
  (https://pmc.ncbi.nlm.nih.gov/articles/PMC11730353/) lists **eight**: "articles,
  prepositions, auxiliary verbs, adverbs, conjunctions, personal pronouns, impersonal pronouns,
  and negations" — i.e. quantifiers dropped. Its worked example yields LSM = 0.555.

`[UNKNOWN]` I could not retrieve Ireland & Pennebaker (2010) itself — ResearchGate returned
403, and targeted searches for the verbatim original equation returned no results. So the
formula above is sourced from a secondary peer-reviewed paper that prints it, not from the
primary. The 0.0001 constant is independently confirmed by LIWC's own help page, which is
strong corroboration.

### 7.5 Where LSM fits, and where it does not

**Fits:**
- **A pre-built, validated, single-number "does this copy sound like us?" metric** that is
  robust by construction: it is a *relative* difference (`|Δ|/Σ`), so it is scale-free per
  category; it averages over only 8-9 high-base-rate function-word categories, all of which are
  tier A or L under §6.3 and all of which clear the §2.5 T1/T2 length thresholds at modest N.
  It sidesteps almost every problem in §3 and §7.1 without any transform. `[INFERENCE]` For a
  v1 product this is the highest ratio of defensibility to effort available.
- **Brand-guideline conformance checks**: LSM(new asset, brand reference corpus) is exactly the
  "how close is this copy to our voice" question, in style terms.
- **Cross-register comparison**, better than most metrics — because it is a ratio, a category
  that is uniformly higher in both texts partially cancels.

**Does not fit:**
- **It is style-only, deliberately.** Nine function-word categories. It is blind to `Affect`,
  `Drives`, `Culture`, politeness, formality-of-content, topic — i.e. blind to most of what a
  brand team means by "voice". `[SOURCE]` T&P 2010 p.29 lines 262-263: "style words reflect
  *how* people are communicating, whereas content words convey *what* they are saying."
  A brand that switched from talking about sustainability to talking about price could have
  LSM = 0.95 with its own past. **LSM must never be the only similarity number.**
- **It has a compressed, non-obvious range.** `[SOURCE]` Borelli's observed .84-.91 vs
  Markowitz's worked 0.555. `[INFERENCE]` Presenting LSM as a raw 0-1 percentage will make
  every brand look 85-90 % on-voice, which is useless for discrimination. It must be
  **percentile-calibrated against a reference distribution of LSM values** (e.g. LSM between
  random pairs of the brand's own assets vs LSM to competitors) before display. Without
  calibration a "voice match score of 88 %" is meaningless.
- **It has no significance machinery.** LSM is a descriptive index. Whether two LSM values
  differ requires bootstrapping over documents. `[INFERENCE]`
- **The category list is not standardized** (§7.4). The tool must fix and publish its own list
  and note that its LSM is not numerically comparable to published LSM figures using a
  different K.
- **Asymmetric denominators are hidden.** When both texts are near zero on a category,
  `|Δ|/(Σ+0.0001)` becomes unstable and the 0.0001 dominates. For 9 high-base-rate function
  categories this rarely bites, but if anyone extends LSM to content categories (a tempting and
  wrong idea) it will bite constantly. `[INFERENCE]`

### 7.6 Other similarity metrics worth having

- **Cosine on CLR-transformed sibling shares** — captures profile shape while ignoring overall
  verbosity. `[INFERENCE]`
- **Aitchison distance** = Euclidean after CLR, on sibling-set shares. The principled
  compositional distance. `[SOURCE]` for the equivalence: https://arxiv.org/abs/2607.15238.
- **Per-dimension "off-voice" flags** rather than one number: which specific categories exceed
  ±2 robust-z from the brand's own reference, tier-A/B only. `[INFERENCE]` For a copywriting
  workflow this is more actionable than any scalar, and it degrades gracefully — you can
  produce three useful flags from a 300-word asset even when a full 40-dim distance is
  unreportable.

---

## 8. DIMENSION REDUCTION

### 8.1 Should we factor-analyse the ~118 variables? Yes, with conditions.

Arguments for `[INFERENCE]`:
- 118 correlated variables cannot be presented to a human. A brand team can hold 5-8 concepts.
- §5 shows 118 tests is a multiplicity disaster; 8 factors is not.
- §7.1 shows distance in 118 redundant dimensions is dominated by redundancy.
- The redundancy is *known and structural* (§3.5, §5.3), so reduction is not a fishing
  expedition — we know in advance that `emo_sad`/`emo_neg`/`emotion`/`tone_neg`/`Affect`
  measure overlapping things.

Precedent `[SOURCE]`: this is exactly what Pennebaker & King (1999) did — factor analysis of
LIWC variables yielding **four** factors named **Immediacy, Making Distinctions, The Social
Past, and Rationalization** (Journal of Personality and Social Psychology, 77(6), 1296-1312;
confirmed by two independent secondary sources: https://www.bohrium.com/en/paper-details/linguistic-styles-language-use-as-an-individual-difference/812136962222718977-6106
— "The results indicated four factors: Immediacy, Making Distinctions, The Social Past, and
Rationalization" and that they "were replicated in the confirmatory sample, showing a high
degree of congruence" — and https://www.academia.edu/812399/). `[UNKNOWN]` the N of that factor
analysis; the snippets I could reach report only the reliability-study samples (15 inpatients,
35 students, 40 abstracts) and reference a separate confirmatory sample of unstated size. I did
not obtain the full text.

Also precedent inside LIWC-22 itself `[SOURCE]` manual p.4 (lines 142-150): the Meaning
Extraction Method module "allows users to subject their text analyses to factor analyses (SVD,
or other methods) to discover dominant themes and meaning in their dataset." So factor-analysing
LIWC-derived features is a vendor-sanctioned move.

**Conditions I would attach:**
1. **Factor-analyse a REFERENCE corpus of marketing copy, once, and freeze the solution.** Do
   not re-fit per client. A per-client factor solution means the factors mean different things
   for different clients and no cross-brand comparison is possible. `[INFERENCE]` This is the
   single most important condition.
2. **Feed it transformed, tier-filtered features** — arcsine-root or CLR-share, tier A/B/L only,
   one hierarchy level per branch. Not raw percentages, not Pearson on raw percentages (§3.3).
3. **Do not expect the LIWC hierarchy to be the factor structure.** The hierarchy is a
   conceptual taxonomy built by judges (`[SOURCE]` manual pp.6-8, Steps 1-6); the factor
   structure is empirical covariation in *marketing copy*. They will differ, and where they
   differ the empirical structure is the one that predicts.
4. **Consider not doing EFA at all.** `[INFERENCE]` A defensible alternative: define 6-10
   *a priori* brand-voice indices as pre-registered weighted composites of tier-A/B variables
   chosen for face validity, then validate those against human ratings (§9). This is more
   honest than EFA when N is marginal, is immune to the sample-size problem, produces namable
   dimensions by construction, and is *testable* — a confirmatory factor model of the a priori
   structure gives fit indices. I would push for this in v1 and hold EFA for v2 when the
   reference corpus is large.

### 8.2 How to validate a factor solution

Not "the loadings look interpretable". Concrete battery `[INFERENCE]` throughout, assembled
from standard practice:

1. **Number of factors:** parallel analysis (Horn) on the transformed data, cross-checked
   against a scree plot and the proportion of common variance. Not Kaiser's eigenvalue > 1,
   which over-extracts.
2. **Split-half congruence:** randomly split the reference corpus in half **by brand** (not by
   document — documents within a brand are clustered), fit independently, and compute
   **Tucker's congruence coefficient** between the two loading matrices after Procrustes
   rotation. Target **≥ 0.95 per factor** for "essentially identical", ≥ 0.85 for "fair".
   Report the per-factor value.
3. **Cross-register generalization:** fit on one channel, project onto another. If the factor
   scores' rank-order of brands is not preserved (Spearman ρ ≥ 0.7 between channels), the
   factors are channel artefacts, not brand voice. This is the §1.5 problem resurfacing.
4. **Confirmatory step:** on a held-out set, fit a CFA with the EFA-implied structure and
   report CFI/TLI/RMSEA/SRMR. Conventional targets: CFI/TLI ≥ .95, RMSEA ≤ .06, SRMR ≤ .08.
   `[INFERENCE]` I should flag that these cutoffs originate in the SEM literature for
   normally-distributed indicators; applied to transformed proportions they are indicative,
   not definitive. Use a robust (MLR / WLSMV) estimator.
5. **Reliability of each factor score:** ω (omega) or KR-20-analogue on the composite, and
   propagate it into §6's tier system. A factor built from tier-B components is a tier-B
   factor.
6. **Discriminant validity:** factor inter-correlations should be materially below the
   factors' own reliabilities. If two factors correlate .85 and each has ω = .80, they are one
   factor.
7. **Stability under bootstrap:** bootstrap brands, refit, and report the distribution of each
   loading. A loading whose bootstrap CI crosses zero is not a loading.
8. **Sensitivity to the transform:** rerun with arcsine-root vs CLR vs raw. If the solution
   changes qualitatively, the solution is an artefact of the transform and must be reported as
   such.

### 8.3 Sample size required

`[SOURCE]` The authoritative reference is MacCallum, Widaman, Zhang & Hong (1999), "Sample size
in factor analysis", *Psychological Methods* 4(1), 84-99
(https://psycnet.apa.org/doi/10.1037/1082-989X.4.1.84). The key finding, per the search
snippets I could read: it is "a fundamental misconception" that the minimum sample size, or
minimum ratio to number of variables, "is invariant across studies"; adequacy depends on
**communality level**, the number of variables per factor, and how overdetermined the factors
are, with high communalities compensating for lower N:p ratios. **`[UNKNOWN]` — I could not
retrieve the paper's specific numeric recommendations.** The full-text PDF at
`expsylab.psych.uoa.gr` refused the connection (ECONNREFUSED). I will not invent the numbers,
which are commonly mis-cited.

What I can say `[INFERENCE]`, reasoning from the structure of the problem rather than citing:
- The unit for EFA here is **the document** if you want per-document factor scores, or **the
  brand** if you want brand-level factors. These give radically different N. With ~30 retained
  variables and a target of 6-10 factors, brand-level EFA would need hundreds of *brands* —
  almost certainly infeasible. **Document-level EFA on a large multi-brand reference corpus is
  the only realistic path**, and it must account for the brand-level clustering (multilevel EFA,
  or EFA on within-brand-centred data, depending on whether you want the between-brand or
  within-brand structure — and those are *different factor solutions answering different
  questions*, which is a trap worth naming explicitly).
- LIWC communalities in a marketing corpus are `[UNKNOWN]`. Given the redundancy documented in
  §3.5/§5.3 (nested categories share words by construction), I expect *high* communalities for
  the hierarchy-nested variables and *low* communalities for the isolated rare categories —
  which is another argument for the tier filter in §6.3 doubling as an EFA input filter.
- **My working figure: ≥ 1,000 documents spanning ≥ 30 brands and ≥ 3 channels, per register
  family, before attempting EFA; ≥ 300 documents for a CFA of an a priori structure.** These
  are engineering targets I am proposing, not sourced values, and they should be replaced by a
  proper power/communality analysis once pilot communalities are known.
- Independent cross-check from §7.3: the Mahalanobis simulation needed n ≥ 10p for a *stable
  covariance*, and EFA is a structured model of that same covariance. With p = 30-40 that is
  300-400 documents as a floor for the covariance to even be estimable, before any question of
  factor recovery. `[COMPUTED]`/`[INFERENCE]`

---

## 9. VALIDATION PLAN

The tool's central claim is "this measures brand voice." Nothing in the LIWC literature
establishes that, because LIWC was built for individual psychology. `[SOURCE]` The SE
systematic review is the cautionary parallel: of 43 papers using LIWC in software engineering,
"26 did not conduct a formal evaluation of LIWC's output, relying instead on its established
reputation in the scientific community" (2503.05992v2.txt lines 1345-1349), and "29 out of the
43 papers refrain to acknowledge potential limitations of using LIWC" (lines 1358-1359). The
review's own conclusion (lines 1502-1509): "few papers rigorously evaluated the validity of
LIWC's outputs for their specific SE contexts; many appeared to assume that the tool's general
reliability would naturally extend to SE text. … more validation efforts are needed."
`[INFERENCE]` Substitute "brand voice" for "SE" and that is a prediction about what this tool
will do unless validation is designed in from day one.

`[SOURCE]` What effect sizes to *expect* — manual p.14 (lines 590-596):

> "In the dozens of studies from our own labs, correlations between LIWC affect or emotion
> categories from texts people write and their self-reports of the relevant affective feelings
> typically range from .05 to .40, averaging around ~.15 to ~.20. The correlations between
> judges' ratings of people's writing samples and the LIWC scores of the authors' writing
> samples are typically a bit higher, in the .15 to .30 range (a range similar to the
> correlation between people's self-reported and judges' ratings). We find slightly higher
> correlations among self-reports, judges' ratings, and LIWC for cognitive and social
> processes."

and the crucial caveat (lines 597-599): "Note that the correlations are highly dependent on the
context and what the instructions or topics of the writing samples".

`[SOURCE]` A useful higher anchor from LIWC2001 Table 1 (pp.17-19), LIWC-vs-judge correlations
on *whole essay sets* (their "Judge 1" column) and *within-condition* (the stricter "Judge 2"):
`Family` .81/.80, `Self` .78/.47, `Past` .75/.75, `Negemo` .75/.38, `Friends` .74/.69,
`Insight` .73/.23, `Sad` .66/.29, `Posemo` .63/.33, `Anx` .57/.40, `Anger` .57/.41,
`Discrep` .53/.20, `Tentat` .49/.21, `Body` .45/.61, `Cause` .39/.31, `Optim` .37/.22,
`School` .27/.25. `[SOURCE]` LIWC2001 manual explains Judge 2 is "the mean within-condition
correlation – a much more stringent test" (line 671-673). `[INFERENCE]` The gap between the two
columns is the whole story: `Insight` drops .73 → .23 once you remove between-condition
variance. Between-group correlations are inflated by the group difference itself. **Our targets
must be specified against the within-condition analogue**, i.e. correlations computed *within*
a register/channel, or we will set targets we cannot meet and then quietly relax them.

### 9.1 Human annotation protocol

`[INFERENCE]` throughout except where cited.

- **Construct definition first.** Write an explicit codebook for 6-10 brand-voice attributes
  before any annotation (e.g. formality, warmth, authority, playfulness, directness,
  concreteness, urgency, inclusivity). Each attribute gets: a one-sentence definition, 2
  anchored examples per scale point, and an explicit "not this" contrast. Attributes with no
  hypothesized LIWC signature should be included as **discriminant controls**.
- **Scale:** 7-point Likert per attribute, plus a forced-choice pairwise task for the same
  assets (pairwise comparisons are more reliable than absolute ratings and give a Bradley-Terry
  latent scale). Run both; agreement between the two is itself a validity check.
- **Raters:** ≥ 5 raters per asset for the Likert task. Mix professional copywriters (expert)
  and naive consumers (target-audience-representative) as **separate rater panels** — if expert
  and naive panels disagree, that is a finding about which voice the tool should model, not
  noise to average away.
- **Sample:** ≥ 300 assets spanning ≥ 15 brands × ≥ 3 channels, stratified so that channel and
  brand are crossed (not nested), so channel effects are separable from brand effects (§1.5).
  Assets must meet §2.5 thresholds for the metrics being validated.
- **Blinding:** strip logos, brand names, product names, URLs. Otherwise raters rate brand
  reputation, not voice. Verify by testing whether raters can identify the brand at above
  chance; if they can, the blinding failed.
- **Attention checks and order randomization** per rater.

### 9.2 Inter-rater reliability targets

`[SOURCE]` Krippendorff's thresholds, as reported in multiple secondary sources citing
Krippendorff (2004) *Content Analysis*, p.241: "it is customary to require α ≥ .800" and
"Where tentative conclusions are still acceptable, α ≥ .667 is the lowest conceivable limit"
(https://www.statisticshowto.com/krippendorffs-alpha/); the same cutoffs framed as risk
tolerance at https://handwiki.org/wiki/Krippendorff's_alpha — researchers "commonly rely on
data with reliabilities α ≥ 0.800" and "consider data with 0.800 > α ≥ 0.667 only to draw
tentative conclusions", adding "When the costs of mistaken conclusions are high, the minimum
alpha needs to be set high as well." `[UNKNOWN]` I did not read Krippendorff (2004) itself;
these are secondary restatements, consistently worded across three independent pages.

`[SOURCE]` Hayes & Krippendorff's own worked example demonstrates the inferential framing:
they bootstrap α and report **q, the probability that α_true < α_min**, for α_min ∈ {0.9, 0.8,
0.7, 0.67, 0.6, 0.5}; in their example with CI [0.7078, 0.8078], "q = 0.0125 for amin = 0.70,
and q = 0.9473 for amin = 0.80. In other words, if this research problem demands that
reliability must not be below amin = 0.800, our reliability data would suggest serious trouble."
(https://www.asc.upenn.edu/sites/default/files/2021-03/Answering%20the%20Call%20for%20a%20Standard%20Reliability%20Measure%20for%20Coding%20Data.pdf,
p.~14). `[INFERENCE]` **Adopt this exact framing**: do not report a point α; report the
bootstrap CI and q at α_min = .80 and .667, and require q(.667) < .05 to proceed at all.

`[SOURCE]` For continuous Likert ratings, ICC is the natural coefficient; Koo & Li (2016)
give the bands — "Values less than 0.5 are indicative of poor reliability", 0.5-0.75 moderate,
0.75-0.9 good, "values greater than 0.90 indicate excellent reliability" — and insist the grade
be read off "the 95% confident interval of the ICC estimate (not the ICC estimate itself)"
(https://pmc.ncbi.nlm.nih.gov/articles/PMC4913118/). They also specify the model: for our
design (same raters rate all assets, raters drawn from a broader pool, results to generalize)
the "2-way random-effects model is the model of choice", with the **"mean of k raters"** type
since we will average raters.

**Concrete targets:**

| quantity | target | hard floor (abort below this) |
|---|---|---|
| Krippendorff α per attribute (ordinal) | **≥ .80**, with q(α<.80) < .05 | α ≥ .667 with q(α<.667) < .05 |
| ICC(2,k) per attribute, lower bound of 95 % CI | **≥ .75** ("good") | ≥ .50 |
| ICC(2,1) single-rater, per attribute | report; expect .3-.6 | — |
| Expert-panel vs naive-panel correlation of mean ratings | ≥ .60 | ≥ .40, else report as two constructs |
| Likert vs Bradley-Terry latent scale, Spearman | ≥ .70 | ≥ .50 |
| Brand identifiability under blinding | ≤ chance + 10 pp | — |

`[INFERENCE]` **Any attribute that fails its IRR floor is dropped from validation, not
"validated with caution".** If humans cannot agree what "playful" means, no correlation with
`emo_pos` can be interpreted, in either direction.

### 9.3 Convergent validity: tool output vs human ratings

**Targets, set against the manual's stated ranges and disattenuated for reliability:**

| claim level | observed within-channel correlation (tool metric vs mean human rating) |
|---|---|
| **minimum publishable** | ρ ≥ **.25** for at least 4 of the 6-10 attributes, with BCa CI excluding 0 |
| **good** | ρ ≥ **.40** for the majority of attributes |
| **suspicious — investigate for leakage** | ρ ≥ .75 |

Justification `[INFERENCE]` from `[SOURCE]`: the manual's judge-vs-LIWC range is .15-.30 for
individual psychological constructs. Brand voice should be *easier* than individual psychology,
because brand copy is deliberately engineered to project a voice — the signal is intentional and
amplified, not incidental. So a target above the .15-.30 band is reasonable. But it must be
computed **within channel** (the §9 Judge-1/Judge-2 lesson), and it is bounded by the
attenuation ceilings in §6.2 — with human reliability .80 and a tier-B metric (KR-20 .85), the
ceiling is `√(.80·.85)` = .82, so .40 observed is ~.49 disattenuated. Report **both** the
observed and the disattenuated correlation, and state the reliabilities used.

Use **Spearman ρ, not Pearson** (§3.3). Report the rank-based effect size and a bootstrap CI.
Also report **incremental validity over word count alone** — a metric that only recovers "long
copy is formal" adds nothing, and word count is the single most likely confound. Partial out
`WC` and `WPS` and re-report.

### 9.4 Known-groups validity

Design `[INFERENCE]`:
- Assemble brand pairs/triads that a panel of ≥ 20 marketers, independent of the annotation
  panel, agrees are **voice-different** (consensus ≥ 80 %), plus control pairs they agree are
  **voice-similar**.
- Metric: can the tool's distance (§7) separate them? Report **AUC of distance in
  discriminating different-pairs from similar-pairs.**

| target | value |
|---|---|
| AUC, different vs similar brand pairs | **≥ 0.80** |
| AUC floor (below = not shippable) | 0.70 |
| Rank correlation, tool distance vs human-judged dissimilarity (all pairs) | ρ ≥ .55 |
| False-separation rate: pairs humans call similar that the tool flags as significantly different, after hierarchical BH | ≤ 10 % |

That last row is the important one and it is the §5 test in disguise: **a tool that separates
everything separates nothing.** Include a **negative control**: split one brand's own copy
randomly into two halves labelled "Brand X-a" and "Brand X-b" and run the full pipeline. The
tool must report **no significant differences** after hierarchical BH. If it finds "differences"
between a brand and itself, the multiplicity control has failed and the finding rate is the
false-positive rate. `[INFERENCE]` I would make this negative control a **CI gate** — an
automated test in the build, not a one-off study.

### 9.5 Test-retest / temporal and split-half stability

- **Split-half within brand-channel:** randomly halve a brand's assets in a channel, score
  both halves, correlate across metrics. Target **ρ ≥ .80 for tier-A metrics** at the §2.5
  pooled thresholds; report per tier. This is the tool's own reliability, and it is the number
  that should be quoted when a client asks "would you get the same answer next week?"
- **Temporal holdout:** score on months 1-6, test on months 7-12 of the same brand, **same
  channel**. Target: tier-A metrics within **±1 robust-z**, and no significant differences
  after hierarchical BH for a brand with no known repositioning.
- **Known-change detection:** for brands with a *documented* rebrand/voice-guideline change,
  the tool must detect it. Report sensitivity. `[INFERENCE]` This is the only test that
  distinguishes "stable" from "insensitive", and without it a tool that always returns "no
  change" scores perfectly on the two tests above.
- **Cross-channel consistency:** the *same brand* scored in two channels should be more similar
  to itself than to other brands **in the same channel**. If not, the metric is measuring
  channel. Report the ratio of within-brand-cross-channel distance to
  within-channel-cross-brand distance; target **< 1.0**, and report it prominently because it
  is the cleanest single number for "is this brand voice or is this register?"
- **Human test-retest:** re-rate 10 % of assets after ≥ 2 weeks with the same raters. Target
  ICC ≥ .70. Without it you cannot tell tool instability from human instability.

### 9.6 What validation cannot establish

`[SOURCE]` manual p.14 (lines 600-612) is unusually candid and should be quoted in the tool's
methodology page:

> "One should not necessarily expect self-report questionnaires and LIWC scores of the same
> constructs to correlate strongly or, in some cases, even at all. Indeed, different approaches
> to measuring a construct are often not correlated, but still validly reflect different (but
> equally valid) aspects of human psychology"

`[INFERENCE]` The honest framing: the tool measures *lexical realization* of voice. Human
raters measure *perceived* voice. These are related but not identical constructs, and a
moderate correlation is the expected outcome, not a failure. What is *not* acceptable is
skipping the measurement and asserting the relationship — which is what §9's opening SLR
citation shows the field actually does.

`[SOURCE]` And the hard limits that no amount of statistics fixes — from the SLR (lines
1390-1393): "the inability to account for negation or understanding the context in a discussion
[S29]. For instance, according to LIWC, the sentence 'This is not good' contains positive
emotion, since the word 'good' is associated with positive emotion in LIWC's dictionary." Plus
`[SOURCE]` T&P 2010 p.30 (lines 287-291): "Programs such as LIWC ignore context, irony,
sarcasm, and idioms. The word 'mad,' for example, is currently coded as an anger word. When
people say things such as 'I'm mad about him,' … the meaning and intent of their utterances
will be miscoded. LIWC, like any computerized text analysis program, is a probabilistic
system." `[INFERENCE]` Marketing copy is unusually dense in irony, wordplay, and idiom — this
is a *worse* domain for dictionary methods than the average text, and the validation plan should
include a manual error audit on a sample of high-`emo_pos` and high-`emo_neg` assets to
quantify miscoding rate in *this* register. That number is `[UNKNOWN]` and nobody has published
it for marketing copy.

---

## 10. WHAT THE TOOL MUST REFUSE TO DO, STATISTICALLY

A refusal list, each with the section that justifies it. These should be **enforced in code**,
returning typed errors, not documented as guidance.

1. **Refuse to concatenate a brand's copy across channels into one text and call the result
   the brand's voice.** (§1.2, §1.3, §1.5) Available only as an explicitly-labelled
   "corpus-pooled rate" answering a different question, never as the default brand score.
2. **Refuse to report any category below its minimum-N threshold.** (§2.5, §2.6) Return
   `reportable: false` with `min_n_required` and `n_observed`. No warning-and-show-anyway. In
   particular refuse per-document reporting of any category with base rate < 1 %.
3. **Refuse to report a mean and SD as the summary of a percentage variable whose
   `mean − 2SD < 0`** — 85 of 111 variables (§3.2). Median + IQR + BCa CI instead.
4. **Refuse to convert a z-score to a percentile via the normal CDF** for any non-summary
   variable. (§3.3, §4.2) Empirical percentiles or nothing.
5. **Refuse to compute a normalized score without a named, register-matched baseline.**
   (§4.3, §4.4) Specifically: refuse to silently substitute the `Total` / all-corpora column
   when no channel-matched reference exists — that is a median 2.82-z error (§4.2).
6. **Refuse to report an uncorrected p-value from a multi-variable comparison, or to generate
   narrative prose from an uncorrected finding.** (§5) Hierarchical BH over the category tree,
   or a pre-registered ≤25-variable family. And refuse to run the full 118 and then report the
   winners.
7. **Refuse to present tier-C/D reliability metrics (KR-20 < .80) with the same visual
   confidence as tier-A**, and refuse to let a tier-D metric be the sole basis of any
   recommendation. (§6.3)
8. **Refuse to compute raw Euclidean distance on untransformed LIWC percentages** (§7.1 — a
   4,100× scale imbalance), **and refuse to compute Mahalanobis when the reference n < 10p**
   (§7.3 — the n=61, p=60 case returns 26,700 where 60 is correct).
9. **Refuse to fit a per-client factor solution and compare its scores across clients.**
   (§8.1) One frozen reference solution, or no factors.
10. **Refuse to claim a difference is "significant" without a rank-based effect size and a
    bootstrap CI alongside it**, and refuse to report a Pearson r on a variable with > 20 %
    zeros. (§3.3 — one outlier moved Pearson by 65 % and Spearman by 1 %.)
11. **Refuse to attribute a difference to "brand voice" when channel mix differs between the
    compared corpora**, unless the comparison is stratified by channel. (§1.5, §9.5) This is
    the single most likely way the tool produces a confidently wrong client-facing claim.
12. **Refuse to interpret an absolute LIWC value as a psychological trait of the brand.**
    (§9.6) LIWC measures lexical realization. `[SOURCE]` The negation failure ("This is not
    good" counted as positive emotion) and the irony failure ("mad about him" counted as anger)
    are documented, unfixed properties of the method.
13. **Refuse to run without the negative control passing.** (§9.4) If splitting one brand
    against itself produces "significant differences", the pipeline is broken and must not
    produce client output.

`[INFERENCE]` One meta-refusal worth stating: **refuse to present any single number as "your
brand voice score."** Every scalar in this document is conditional on a unit of analysis, a
baseline register, a transform, a reliability tier, and a minimum-N gate. A single number
strips all five conditions and is therefore not a measurement.

---

## 11. Open questions and things I could not verify

1. `[UNKNOWN]` **LIWC's own minimum word count** for the four summary variables. The help page
   says they become missing data on "very short texts" but publishes no threshold. The manual
   is silent. This matters because those four are the headline variables.
2. `[UNKNOWN]` **The formulas for Analytic / Clout / Authentic / Tone.** `[SOURCE]` manual p.8
   line 309-310: "The summary variables are the only non-transparent dimensions in the LIWC-22
   output." Their component papers are cited (Pennebaker et al. 2014; Kacewicz et al. 2014;
   M. L. Newman et al. 2003; Cohn et al. 2004) but the manual gives no weights. Consequence: we
   cannot compute their standard errors, cannot compute their reliability, cannot tier them
   under §6, and cannot know what comparison corpus their percentiles are against.
3. `[UNKNOWN]` **Ireland & Pennebaker (2010) primary text** for LSM — ResearchGate 403, no
   open-access copy found, targeted searches for the verbatim equation returned zero results.
   Formula sourced from PMC8315721 instead; the 0.0001 constant independently corroborated by
   liwc.app/help/lsm.
4. `[UNKNOWN]` **MacCallum et al. (1999) specific N recommendations** — the free PDF host
   refused the connection. I have the qualitative finding (no invariant rule; communalities
   matter) but not the numbers, and I declined to reproduce the commonly-mis-cited versions.
5. `[UNKNOWN]` **Whether the Test Kitchen "Applications" register is marketing-adjacent.** It
   is the register that most often appears as the extreme end in my §4.2 swing table, so its
   content matters, and the manual's Appendix A would say. I did not read Appendix A closely
   enough to state it and will not guess.
6. `[UNKNOWN]` **Empirical percentile distributions for the Test Kitchen corpus.** The
   published xlsx has means and SDs only; `[SOURCE]` the corpus itself "is not readily
   available for research" (manual p.8 line 358-359). So distribution-free normalization
   against LIWC's norms is impossible with public data.
7. `[UNKNOWN]` **A published design-effect / burstiness factor for LIWC categories.** My
   observed/binomial SD ratios (§2.3, 1.0-10.4) are computed, but they conflate real
   between-text heterogeneity with within-text burstiness and I cannot separate them from
   marginal statistics alone. Needs a within-document resampling study on real data.
8. `[UNKNOWN]` **Dictionary-miscoding rate for marketing copy.** The SLR quantifies it for
   software engineering ("some older versions of LIWC can only capture around 66% of the words
   in software engineering text", lines 1446-1448) but nobody has done the equivalent for
   marketing copy. `Dic` (percentage of words captured) should be logged for every asset as a
   domain-fit diagnostic — if a brand's `Dic` is far below the register norm (`[COMPUTED]`
   `Dic` Total mean 88.04, range 80.34 NYT to 94.50 SOC), the analysis is out of domain.
9. **Open design question:** should the primary unit be the *asset* or the *campaign*?
   Campaign-level clustering is real (10 variants of one ad) and breaks the independence
   assumption in every bootstrap. I recommend a cluster bootstrap on campaign where campaign
   IDs exist, but whether clients can supply them is unknown.
10. **Open design question:** whether to model the between-brand and within-brand factor
    structures separately (§8.3). They are different solutions answering different questions
    ("what distinguishes brands?" vs "what varies within a brand's output?") and choosing one
    silently would be a defect.

---

## 12. Artifacts produced by this research stream

| path | what it is |
|---|---|
| `research/LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx` | **The official LIWC-22 Descriptive Statistics workbook**, downloaded from the URL in manual footnote 3. 117 variables × 15 registers × (mean, SD) + Total. 60,349 bytes, HTTP 200, dated `2022-12-14` in cell A1. Copied into the repo. Note: the orchestrator had independently obtained the same file (`00-orchestrator-verified.md` line 11-15, saved as `norms/…`) — byte size matches exactly, so the two downloads corroborate each other. |
| `research/liwc22_norms.csv` | Flattened CSV of the above: `var, <Register>_mean, <Register>_sd, …` for 15 registers plus Total. Independently produced; equivalent to the orchestrator's `norms/liwc22_norms.csv`. |

Registers available `[COMPUTED]`: Applications, Blogs, Conversations, Emails, Facebook, Movies,
Novels, NYT, Reddit, Short Stories, SOC, Speeches, TAT, Tweets, Yelp, Total.

---

## Sources

### Sibling research notes cross-checked (reconciled, not merely cited)

0a. `research/00-orchestrator-verified.md` — confirmed the
    norms-xlsx provenance (same URL, same 60,349 bytes), the summary-variable opacity, and the
    100-word Test Kitchen eligibility floor. No conflict with this document.
0b. `research/00c-minimum-corpus-arithmetic.md` — **uses a
    different minimum-N criterion and reaches stricter numbers for high-base-rate variables.**
    Reconciled explicitly in §2.5b; its thresholds govern *comparison*, mine govern *display*.
0c. `research/00d-effective-dimensionality.md` — participation
    ratio 6.75 across register corpora. Reconciled in §5.3b; the "correlation makes Bonferroni
    conservative" and "expected false positives are m·α regardless of correlation" claims are
    both true and non-contradictory. Its PCA is between-register, mine/§8's target is
    within-register, which is a scope difference worth not eliding.

### Local corpus (opened and read)

1. **LIWC-22 Manual — Development and Psychometrics** (Boyd, Ashokkumar, Seraj & Pennebaker,
   2022, University of Texas at Austin), 48 pp.
   `extracted/LIWC-22Manual-DevelopmentandPsychometrics.txt`
   Sections read and cited: pp.3-5 (processing module + companion modules, lines 100-198);
   pp.5-8 (dictionary development Steps 1-7, lines 202-311); pp.8-10 (Test Kitchen corpus,
   lines 321-388); **pp.10-13 (Quantifying Reliability and Validity + Table 2 with Cronbach's α
   and KR-20 for 102 categories, lines 392-573)**; p.14 (validity discussion + the .05-.40 /
   .15-.30 correlation ranges, lines 577-612); **p.15 (Variability and Context, lines
   616-643, incl. footnote 3 with the norms-xlsx URL)**; **pp.15-17 (Table 3 selected
   descriptive statistics, lines 647-786)**; p.21 (categories removed, lines 968-983);
   Appendix A fragments (lines 1544-1669).
2. **Tausczik & Pennebaker (2010), "The Psychological Meaning of Words: LIWC and Computerized
   Text Analysis Methods"**, *Journal of Language and Social Psychology* 29(1), 24-54.
   `extracted/TausczikPennebaker2010.txt`
   Sections read and cited: pp.26-28 (history + how LIWC computes percentages, lines 85-200);
   **pp.28-29 ("The Psychometrics of Word Usage" — "Words are rarely normally distributed",
   the articles/Cronbach α=.14 example, lines 203-244)**; p.29 ("Content Versus Style Words",
   the 500-words/55%-of-tokens figures, lines 247-271); p.30 (caveats: context, irony,
   sarcasm, idioms; "probabilistic system", lines 272-297); pp.33-38 (social coordination,
   deception, close relationships, thinking styles, individual differences, lines 436-641);
   p.38 (Conclusion, incl. "Word use is highly contextual", lines 642-698); Appendix summary
   table (lines 698-830).
3. **Sajadi, Damevski & Chatterjee (2025), "Psycholinguistic Analyses in Software Engineering
   Text: A Systematic Literature Review"**, arXiv 2503.05992v2, 80 pp.
   `extracted/2503.05992v2.txt`
   Sections read and cited: §5.4 RQ4 (evaluation strategies; "26 did not conduct a formal
   evaluation", lines 1300-1349); **§5.5 RQ5 + Table 9 (limitations; the negation example;
   66 % dictionary coverage in SE text, lines 1352-1492)**; §6 Discussion + §6.1 domain-specific
   dictionaries (lines 1495-1547); §8 Threats to Validity (lines 1684-1729); §7 coding
   reliability (Cohen's Kappa, "above 0.6", lines 697-707, 1706).
4. **LIWC2001 Operator's & Psychometrics Manual** (Pennebaker, Francis & Booth, 2001), 23 pp.
   `extracted/Linguistic_inquiry_and_word_count_LIWC.txt`
   Sections read and cited: p.12 (sample output + "the more and lengthier the text samples, the
   better", lines 495-517); pp.15-16 (Base Rates of Word Usage; the four-register ANOVA result,
   lines 676-704); **Table 1 with LIWC-vs-judge correlations, Judge 1 and Judge 2 columns,
   pp.17-19 (lines 743-830)**; the judge-validation design description (lines 660-676).

### Downloaded data

5. **LIWC-22 Descriptive Statistics — Test Kitchen (xlsx)**, Boyd, Ashokkumar, Seraj &
   Pennebaker (2022), workbook dated 2022-12-14.
   https://www.liwc.app/static/documents/LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx
   (HTTP 200, 60,349 bytes; local copies `/tmp/liwc22desc.xlsx`, `/tmp/liwc22_norms.csv`).
   **Every `[COMPUTED]` register-spread, CV, skew, overdispersion and baseline-swing figure in
   this document derives from this file.**

### Web sources (opened via WebFetch)

6. **LIWC Analysis help page** — https://www.liwc.app/help/liwc
   Confirms: no published minimum word count; summary measures treated as missing data on very
   short texts ("This typically occurs with very short texts"); WC defined as "the raw number of
   words within a file"; segmentation into "segments of approximately _N_ number of words".
7. **LIWC Language Style Matching help page** — https://www.liwc.app/help/lsm
   Formula published only as an image. Verbatim: "The 0.0001 in the denominator is there to
   prevent dividing by zero"; "there are many ways that LSM can be calculated"; per-category
   similarity "then averaged to create a composite measure of LSM"; Pairwise vs One-to-Many
   modes; cites Ireland & Pennebaker (2010) and Gonzales, Hancock & Pennebaker (2010).
8. **LIWC Psychometrics & Manuals index** — https://www.liwc.app/help/psychometrics-manuals
   Confirms existence of "LIWC-22 Descriptive Statistics and Norms (XLSX)" as an official
   artifact; no length or statistical-practice guidance on the page.
9. **LIWC Meaning Extraction help page** — https://www.liwc.app/help/mem
   Option to skip texts below a chosen word count because "extremely short texts have a
   tendency to add a lot of noise."
10. **Receptiviti — Word Count Guidelines** — https://docs.receptiviti.com/overview/word-count-guidelines
    The full bare-minimum table reproduced in §2.4 (350 for the psychological frameworks;
    50-200 for LIWC summary/linguistic/other-grammar; 200 for LIWC psychological processes and
    LIWC Extension; 1 for SALLEE emotions; 10-20 for Toxicity). Verbatim: "Shorter texts may
    yield noisy or incomplete outputs"; "proportional scores remain accurate"; "offer limited
    interpretability"; "even when using proportional measures". Confirmed on a second fetch
    that there is **no** "ideal" numeric column.
11. **Brinberg & Ram (2021), "Do New Romantic Couples Use More Similar Language Over Time?"**,
    *Journal of Communication*, PMC8315721 — https://pmc.ncbi.nlm.nih.gov/articles/PMC8315721/
    **Source of the algebraic LSM formula (their Equation 1) and the nine-category list.**
12. **Borelli et al. (2019), "Therapist-Client Language Matching"**, *Psychoanalytic
    Psychology*, PMC6764769 — https://pmc.ncbi.nlm.nih.gov/articles/PMC6764769/
    Alternative nine-category list; no equation printed; observed LSM range .84-.91.
13. **Markowitz (2025), "Language style (mis)matching…"**, *Scientific Reports*, PMC11730353 —
    https://pmc.ncbi.nlm.nih.gov/articles/PMC11730353/
    Eight-category LSM variant; worked example LSM = 0.555; no minimum word count specified.
14. **PMC search results for "language style matching"** —
    https://pmc.ncbi.nlm.nih.gov/search/?term=%22language+style+matching%22 (183 results;
    used to locate 11-13).
15. **Koo & Li (2016), "A guideline of selecting and reporting intraclass correlation
    coefficients for reliability research"**, *J Chiropractic Medicine* 15(2), 155-163 —
    https://pmc.ncbi.nlm.nih.gov/articles/PMC4913118/
    ICC bands (<0.5 poor / 0.5-0.75 moderate / 0.75-0.9 good / >0.90 excellent), the
    grade-the-CI-not-the-estimate rule, and the 2-way-random-effects + mean-of-k-raters model
    selection for our design.
16. **Hayes & Krippendorff, "Answering the Call for a Standard Reliability Measure for Coding
    Data"** —
    https://www.asc.upenn.edu/sites/default/files/2021-03/Answering%20the%20Call%20for%20a%20Standard%20Reliability%20Measure%20for%20Coding%20Data.pdf
    (fetched as PDF, extracted locally with pdftotext). Bootstrap-α framing, the q-statistic
    against α_min ∈ {.9,.8,.7,.67,.6,.5}, the worked example ("if this research problem demands
    that reliability must not be below amin = 0.800, our reliability data would suggest serious
    trouble"), and "little additional precision is gained by setting the number of bootstrap
    samples larger than 10,000 or so".
17. **Krippendorff α threshold restatements** (secondary; primary is Krippendorff 2004 p.241,
    which I did **not** open):
    https://www.statisticshowto.com/krippendorffs-alpha/ ("it is customary to require α ≥ .800";
    "α ≥ .667 is the lowest conceivable limit");
    https://handwiki.org/wiki/Krippendorff's_alpha (same cutoffs + "When the costs of mistaken
    conclusions are high, the minimum alpha needs to be set high as well").
18. **Yekutieli (2008), "Hierarchical False Discovery Rate-Controlling Methodology"**, *JASA* —
    https://www.tandfonline.com/doi/abs/10.1198/016214507000001373 ;
    author PDF http://www.math.tau.ac.il/~yekutiel/papers/JASA%20FDR%20trees.pdf
    "the tested hypotheses are arranged in a tree of disjoint subfamilies"; "the subfamilies of
    hypotheses are hierarchically tested by the Benjamini and Hochberg FDR-controlling (BH)
    procedure."
19. **structSSI** (implementation of hierarchical FDR) —
    https://pmc.ncbi.nlm.nih.gov/articles/PMC4764101/ ;
    https://cran.r-project.org/web/packages/structSSI/structSSI.pdf ;
    https://rdrr.io/cran/structSSI/man/hFDR.adjust.html
20. **Smithson & Verkuilen (2006), "A better lemon squeezer? Maximum-likelihood regression with
    beta-distributed dependent variables"**, *Psychological Methods* 11(1), 54 —
    https://psycnet.apa.org/doi/10.1037/1082-989X.11.1.54 (abstract level only).
21. **Liu & Kong, "zoib: An R Package for Bayesian Inference for Beta Regression and Zero/One
    Inflated Beta Regression"**, *The R Journal* —
    https://journal.r-project.org/articles/RJ-2015-019/
    Plain beta "does not accommodate excessive values at 0 and 1"; cites the Smithson-Verkuilen
    squeeze `n⁻¹(y(n−1)+0.5)`.
22. **Church & Gale, "Poisson mixtures"**, *Natural Language Engineering* —
    https://www.cambridge.org/core/journals/natural-language-engineering/article/abs/poisson-mixtures/52E7F9429D0EC03EEC6674E071727B64
    "allowing the Poisson parameter θ to vary over documents subject to a density function φ";
    "The Negative Binomial is a well-known special case where φ is a Г distribution."
23. **Negative binomial as gamma-mixture-of-Poisson for overdispersion** (Duke STA521 notes) —
    https://www2.stat.duke.edu/courses/Fall19/sta521/lectures/Lec-10-NegativeBinomial/negative-binomial.pdf
24. **Compositional data analysis / CLR references:**
    CRAN Task View — https://cran.r-project.org/view=CompositionalData ;
    CLR definition — https://search.r-project.org/CRAN/refmans/nexus/html/transform_clr.html ;
    "remove the closure effect" — https://mirageoscience-scigeoh5.readthedocs-hosted.com/en/latest/applications/scaling/clr.html ;
    Aitchison (1986) lineage — https://compositionaldata.com/material/others/Lecture_notes_11.pdf ;
    CLR ⇒ Euclidean = Aitchison distance, applied to character/bigram distributions —
    https://arxiv.org/abs/2607.15238
25. **High-dimensional Mahalanobis / covariance estimation:**
    https://arxiv.org/abs/1904.09204 (optimal recovery of MD in high dimension) ;
    https://www.mdpi.com/2227-7390/9/16/1877 (p/n → c asymptotics) ;
    https://www.emergentmind.com/topics/mahalanobis-distance-scores-mds ("stable covariance
    estimation in high dimensions") ;
    https://www.sciencedirect.com/science/article/pii/S0263224126021986 (Ledoit-Wolf shrinkage
    covariance in a Mahalanobis anomaly detector).
    All cited as pointers; none read in full; none LIWC-specific.
26. **MacCallum, Widaman, Zhang & Hong (1999), "Sample size in factor analysis"**,
    *Psychological Methods* 4(1), 84-99 — https://psycnet.apa.org/doi/10.1037/1082-989X.4.1.84
    (record level). Free PDF at expsylab.psych.uoa.gr **could not be fetched**
    (ECONNREFUSED). Qualitative finding obtained from search snippets: no invariant minimum N
    or N:p ratio; communalities and factor overdetermination govern. **Numeric
    recommendations: `[UNKNOWN]`.**
27. **Pennebaker & King (1999), "Linguistic styles: Language use as an individual
    difference"**, *JPSP* 77(6), 1296-1312 — https://psycnet.apa.org/record/1999-15054-015 .
    Four-factor solution (Immediacy, Making Distinctions, The Social Past, Rationalization)
    confirmed via two secondary sources:
    https://www.bohrium.com/en/paper-details/linguistic-styles-language-use-as-an-individual-difference/812136962222718977-6106
    and https://www.academia.edu/812399/ . **Factor-analysis N: `[UNKNOWN]`.**
28. **Text-length effects on syntactic complexity indices** —
    https://www.sciencedirect.com/science/article/pii/S2772766123000459
    "a minimum of 100 words as a conservative threshold" (different index family; cited only as
    evidence that length-reliability thresholds are a recognized problem).
29. **ResearchGate discussion, "What Is the Minimum Word Requirement for LIWC Analysis?"** —
    https://www.researchgate.net/post/What_Is_the_Minimum_Word_Requirement_for_LIWC_Analysis
    Reviewers advising ">= 50 words". **Anecdotal, not authoritative** — recorded because 50 is
    the folk threshold in circulation.

### Sources attempted and NOT obtained

- **Ireland & Pennebaker (2010)** primary text — ResearchGate HTTP 403; no open-access copy
  found; targeted searches for the verbatim equation returned zero results.
- **MacCallum et al. (1999)** full text — host refused connection.
- **"Is LIWC reliable, efficient, and effective for the analysis of large…"**,
  https://www.sciencedirect.com/science/article/pii/S2666799125000012 — HTTP 403. This looked
  directly relevant to §2 and §9 and should be retrieved through institutional access.
- **Krippendorff (2004), *Content Analysis*, p.241** — book, not fetched; thresholds obtained
  from three consistent secondary restatements.
- **Gonzales, Hancock & Pennebaker (2010)** — the LSM source that Borelli et al. credit for
  the algorithm; not fetched.
- **WebSearch tool** — not available in this environment (`ToolSearch "select:WebSearch"`
  returned "No matching deferred tools found"). All web research was done via WebFetch,
  including through the DuckDuckGo HTML endpoint, which returned zero results for several
  quoted-string queries and is a materially weaker search path than a real search tool. Some
  `[UNKNOWN]`s above are likely artifacts of this limitation rather than genuine gaps in the
  literature.
