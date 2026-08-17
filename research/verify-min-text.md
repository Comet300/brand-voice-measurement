# Adversarial verification: "This tool can analyse a brand's voice from realistic marketing copy samples"

**Attack vector:** measurement arithmetic — quantization and sampling error at realistic marketing
copy lengths.

**Verdict: PARTIALLY_TRUE.** The claim survives only under a corpus-level reading with a hard
minimum around 5,000–10,000 words per brand-channel cell, a per-variable gate, and an explicit
refusal set. The natural reading of the claim — "give it some marketing copy samples and it
tells you the brand's voice" — is **REFUTED** at every length a marketer would call a sample.

Everything below is computed, not asserted. Reproduction scripts are saved alongside this file as
`verify-min-text-*.py`; all of them read `norms/liwc22_norms.csv`.

---

## 1. Sources actually opened

| # | Source | Location | What it gave me |
|---|---|---|---|
| S1 | LIWC-22 Development Manual (Boyd et al. 2022), local extraction | `extracted/LIWC-22Manual-DevelopmentandPsychometrics.txt` | Table 3 base rates (lines 647–780); corpus construction filters; the Yelp fixed-length fact |
| S2 | LIWC-22 official norms workbook | `norms/LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx` (60,349 bytes, sheet A1 = "LIWC-22 Descriptive Stats\n(2022-12-14)"), 119 rows × 33 cols | All 117 variables × 15 registers × (mean, SD) + Total. **The primary quantitative input.** |
| S3 | Receptiviti word-count guidelines | https://docs.receptiviti.com/overview/word-count-guidelines (fetched) | Vendor's own published minimums |
| S4 | LIWC vendor help page | https://www.liwc.app/help/liwc (fetched) | Vendor's short-text policy for summary variables |
| S5 | Prior note `00c-minimum-corpus-arithmetic.md` | `research/` | Prior claim I re-derived independently and largely confirmed |
| S6 | Prior note `00-orchestrator-verified.md` | same | Provenance of S2, the 117-variable inventory |

### Verbatim quotes I am relying on

- **S1, line 350:** "selected 1,000 text samples with a minimum of 100 words. For any texts with more than 10,000..."
- **S1, line 1544:** "files had to have a minimum of 100 words, written in English, with a minimum LIWC..."
- **S1, line 1559:** "on rare occasions, this reduced the word count of a file to fewer than 100 words (less than 0.1 percent of files had fewer than 95 words)."
- **S1, lines 1668–1670 (Yelp corpus description, p.38):** "we limited the 1,000 entries to reviews that were **exactly 100 words**. Note that, with cleaning, the mean number of words dropped to 99." ← *this is the load-bearing quote of the whole analysis*
- **S1, line 635:** "every corpus in Table 3 has its own unique linguistic fingerprint. This is particularly apparent when looking at the four summary variables and function word categories."
- **S1, lines 629–631:** "With the exception of total word count, words per sentence, and the four summary variables (Analytic, Clout, Authentic, and Tone), all means in the table below are expressed as percentage of total words used in any given language sample."
- **S3, verbatim table rows:** "LIWC (Summary Variables) — 50-200"; "LIWC (Linguistic Dimensions) — 50-200"; "LIWC (Other Grammar) — 50-200"; "LIWC (Psychological Processes) — 200"; "LIWC Extension — 200". Plus: below the minimum "proportional scores remain accurate," yet "offer limited interpretability."
- **S4, verbatim:** "Summary Measures depend on the presence of a certain amount of information within a text to yield meaningful results"; on the one-word text "Stop": "Such minimal data does not contain enough content to determine its level of analytic thinking or authenticity"; "LIWC-22 considers this data as missing rather than providing an inaccurate score that is essentially meaningless." **No numeric minimum is published anywhere by the LIWC vendor.**

---

## 2. Quantization: the value lattice

A LIWC percentage is `100 × k / N` for integer hit count `k`. So the set of *representable* values
is a lattice of spacing `100/N` percentage points.

| N | lattice spacing | consequence |
|---|---|---|
| 5 (tagline) | **20.00 pts** | representable values are 0, 20, 40, 60, 80, 100. Nothing else exists. |
| 50 | 2.00 pts | any category with p < 1% is either 0 or ≥ 2.00 — a 100×+ overshoot |
| 60 (product description) | 1.67 pts | same |
| 100 | 1.00 pt | `moral` (p=0.26%) is unrepresentable: nearest values 0 and 1.00 |
| 300 (landing page) | 0.33 pts | `wellness` (p=0.05%) unrepresentable |
| 900 (blog post) | 0.11 pts | `memory` (p=0.09%) is exactly one lattice step |
| 5,000 | 0.02 pts | lattice finally finer than the low-base-rate values themselves |

**A tagline is arithmetically incapable of carrying a LIWC profile.** At N=5 every one of the 111
percentage variables is quantized to multiples of 20 percentage points, against Total base rates
that run 0.03% to 69.7%. This is not noise, it is a representability failure. The tool must refuse,
not caveat.

### The modal reading of a low-base-rate category is "never"

`P(zero hits) = (1-p)^N`, computed from the Total base rates (`verify-min-text-arith.py`):

| variable | p (Total) | P0 @ N=50 | @100 | @300 | @1000 | @5000 |
|---|---|---|---|---|---|---|
| `moral` | 0.26% | 0.878 | 0.771 | 0.458 | 0.074 | 0.000 |
| `risk` | 0.24% | 0.887 | 0.786 | 0.486 | 0.090 | 0.000 |
| `reward` | 0.18% | 0.914 | 0.835 | 0.582 | 0.165 | 0.000 |
| `emo_anger` | 0.13% | 0.937 | 0.878 | 0.677 | 0.272 | 0.001 |
| `wellness` | 0.05% | 0.975 | 0.951 | 0.861 | 0.606 | 0.082 |
| `certitude` | 0.62% | 0.733 | 0.537 | 0.155 | 0.002 | 0.000 |
| `you` | 1.67% | 0.431 | 0.186 | 0.006 | 0.000 | 0.000 |

At a full landing page (300 words) the **single most likely reading** for `moral`, `risk`, `reward`,
`emo_anger` and `wellness` is exactly zero. A dashboard that renders that as "this brand does not
moralize" is reporting the base rate of the English language, not the brand.

---

## 3. Binomial standard error at each length

`SE = 100·√(p(1−p)/N)` percentage points; `p` = LIWC-22 published Total mean (S2).
Full table in `verify-min-text-arith.py`. Absolute SE (percentage points):

| variable | p% | SE@50 | @100 | @300 | @1000 | @5000 | @25000 |
|---|---|---|---|---|---|---|---|
| `Linguistic` | 69.70 | 6.499 | 4.596 | 2.653 | 1.453 | 0.650 | 0.291 |
| `function` | 54.78 | 7.039 | 4.977 | 2.874 | 1.574 | 0.704 | 0.315 |
| `AllPunc` | 20.61 | 5.721 | 4.045 | 2.335 | 1.279 | 0.572 | 0.256 |
| `BigWords` | 17.13 | 5.328 | 3.768 | 2.175 | 1.191 | 0.533 | 0.238 |
| `pronoun` | 15.07 | 5.059 | 3.578 | 2.066 | 1.131 | 0.506 | 0.226 |
| `prep` | 13.08 | 4.768 | 3.372 | 1.947 | 1.066 | 0.477 | 0.213 |
| `auxverb` | 8.64 | 3.973 | 2.810 | 1.622 | 0.888 | 0.397 | 0.178 |
| `article` | 6.83 | 3.567 | 2.523 | 1.456 | 0.798 | 0.357 | 0.160 |
| `adverb` | 5.22 | 3.146 | 2.224 | 1.284 | 0.703 | 0.315 | 0.141 |
| `i` | 4.57 | 2.953 | 2.088 | 1.206 | 0.660 | 0.295 | 0.132 |
| `tone_pos` | 3.49 | 2.595 | 1.835 | 1.060 | 0.580 | 0.260 | 0.116 |
| `insight` | 2.31 | 2.124 | 1.502 | 0.867 | 0.475 | 0.212 | 0.095 |
| `affiliation` | 1.94 | 1.951 | 1.379 | 0.796 | 0.436 | 0.195 | 0.087 |
| `you` | 1.67 | 1.812 | 1.281 | 0.740 | 0.405 | 0.181 | 0.081 |
| `power` | 1.29 | 1.596 | 1.128 | 0.652 | 0.357 | 0.160 | 0.071 |
| `emo_pos` | 1.10 | 1.475 | 1.043 | 0.602 | 0.330 | 0.148 | 0.066 |
| `emo_neg` | 0.65 | 1.136 | 0.804 | 0.464 | 0.254 | 0.114 | 0.051 |
| `certitude` | 0.62 | 1.110 | 0.785 | 0.453 | 0.248 | 0.111 | 0.050 |
| `polite` | 0.47 | 0.967 | 0.684 | 0.395 | 0.216 | 0.097 | 0.043 |
| `moral` | 0.26 | 0.720 | 0.509 | 0.294 | 0.161 | 0.072 | 0.032 |
| `risk` | 0.24 | 0.692 | 0.489 | 0.283 | 0.155 | 0.069 | 0.031 |
| `reward` | 0.18 | 0.599 | 0.424 | 0.245 | 0.134 | 0.060 | 0.027 |
| `emo_anger` | 0.13 | 0.510 | 0.360 | 0.208 | 0.114 | 0.051 | 0.023 |
| `lack` | 0.13 | 0.510 | 0.360 | 0.208 | 0.114 | 0.051 | 0.023 |
| `memory` | 0.09 | 0.424 | 0.300 | 0.173 | 0.095 | 0.042 | 0.019 |
| `wellness` | 0.05 | 0.316 | 0.224 | 0.129 | 0.071 | 0.032 | 0.014 |

Relative SE (`SE/p`), which is the number that matters for a percentage that will be shown to a user:

| variable | p% | @50 | @100 | @300 | @1000 | @5000 | @25000 |
|---|---|---|---|---|---|---|---|
| `Linguistic` | 69.70 | 9% | 7% | 4% | 2% | 1% | 0% |
| `function` | 54.78 | 13% | 9% | 5% | 3% | 1% | 1% |
| `AllPunc` | 20.61 | 28% | 20% | 11% | 6% | 3% | 1% |
| `BigWords` | 17.13 | 31% | 22% | 13% | 7% | 3% | 1% |
| `pronoun` | 15.07 | 34% | 24% | 14% | 8% | 3% | 2% |
| `article` | 6.83 | 52% | 37% | 21% | 12% | 5% | 2% |
| `i` | 4.57 | 65% | 46% | 26% | 14% | 6% | 3% |
| `tone_pos` | 3.49 | 74% | 53% | 30% | 17% | 7% | 3% |
| `insight` | 2.31 | 92% | 65% | 38% | 21% | 9% | 4% |
| `you` | 1.67 | 109% | 77% | 44% | 24% | 11% | 5% |
| `power` | 1.29 | 124% | 87% | 51% | 28% | 12% | 6% |
| `emo_pos` | 1.10 | 134% | 95% | 55% | 30% | 13% | 6% |
| `certitude` | 0.62 | 179% | 127% | 73% | 40% | 18% | 8% |
| `polite` | 0.47 | 206% | 146% | 84% | 46% | 21% | 9% |
| `moral` | 0.26 | 277% | 196% | 113% | 62% | 28% | 12% |
| `reward` | 0.18 | 333% | 235% | 136% | 74% | 33% | 15% |
| `emo_anger` | 0.13 | 392% | 277% | 160% | 88% | 39% | 18% |
| `memory` | 0.09 | 471% | 333% | 192% | 105% | 47% | 21% |
| `wellness` | 0.05 | 632% | 447% | 258% | 141% | 63% | 28% |

**Read the 300-word column.** A landing page — the longest single asset a marketer will casually
call a "sample" — gives ±113% relative error on `moral`, ±136% on `reward`, ±258% on `wellness`.
Every psychologically interesting category is worse than ±30%.

---

## 4. THE ADVERSARIAL TEST: is the binomial model even the right model?

This is the strongest attack available against my own numbers, and it cuts both ways. I ran it.

### 4a. Published SDs are 2–50× wider than binomial (`verify-min-text-overdisp.py`)

Design effect `= (published document-level SD / binomial SD at that register's mean WC)²`:

| register | mean WC/doc | median design effect | p25 | p75 | max |
|---|---|---|---|---|---|
| Yelp | 99 | **1.6** | 1.3 | 2.0 | 7.7 |
| TAT | 326 | 2.5 | 2.0 | 3.8 | 15.8 |
| SOC | 656 | 3.1 | 2.6 | 4.6 | 12.8 |
| Conversations | 586 | 3.3 | 2.5 | 4.4 | 27.6 |
| Applications | 1,506 | 3.3 | 2.4 | 5.2 | 18.1 |
| Emails | 316 | 3.8 | 2.8 | 5.4 | 67.8 |
| NYT | 744 | 5.3 | 3.5 | 10.1 | 29.6 |
| Reddit | 1,751 | 7.6 | 5.8 | 11.0 | 126.8 |
| Speeches | 950 | 8.1 | 5.5 | 12.9 | 95.9 |
| Short Stories | 2,977 | 9.6 | 6.3 | 17.6 | 87.3 |
| Facebook | 2,195 | 9.9 | 7.3 | 16.3 | 4,964.1 |
| Novels | 5,703 | 10.3 | 6.6 | 20.9 | 88.9 |
| Blogs | 2,144 | 10.5 | 6.6 | 19.5 | 148.4 |
| Movies | 6,633 | 16.0 | 8.8 | 26.8 | 204.4 |
| Tweets | 4,442 | **32.0** | 17.8 | 73.3 | 536.7 |

Across all 111 percentage variables, median design effect = 6.7 (p10 = 3.8, p90 = 13.9).
Taken naively, that means every `N_req` in the prior note `00c` is optimistic by ~7×.

### 4b. But the design effect is confounded with document length — and LIWC ran the controlled experiment for us

Notice the ordering above: the design effect *rises monotonically with register document length*.
That is diagnostic. If the inflation were within-document word dependence (burstiness), it would be
roughly length-invariant. Rising with length means the inflation is **between-document topic and
author heterogeneity**, which the binomial term shrinks away from while the heterogeneity term does not.

LIWC's own corpus contains a natural experiment that separates the two, and I found it in S1 p.38:
the Yelp corpus is **1,000 reviews restricted to exactly 100 words** (mean 99, SD 1.33). Document
length is held constant. Therefore the Yelp SD column *is* the empirically observed standard
deviation of each LIWC variable across independent 100-word texts — i.e. the real, measured
standard error of a single marketing-length document, with no modelling assumption at all.

`verify-min-text-yelp.py`, observed SD vs binomial SD at N=99:

| variable | Yelp mean% | observed SD | binomial SD | obs/bin |
|---|---|---|---|---|
| `function` | 57.42 | 4.72 | 4.96 | **0.95** |
| `det` | 15.06 | 3.25 | 3.59 | 0.91 |
| `conj` | 7.51 | 2.33 | 2.64 | 0.88 |
| `auxverb` | 9.41 | 2.80 | 2.93 | 0.96 |
| `verb` | 17.46 | 3.75 | 3.81 | 0.98 |
| `prep` | 12.16 | 3.30 | 3.28 | 1.01 |
| `article` | 8.00 | 2.78 | 2.72 | 1.02 |
| `moral` | 0.20 | 0.47 | 0.45 | 1.04 |
| `fulfill` | 0.20 | 0.48 | 0.45 | 1.06 |
| `insight` | 1.53 | 1.34 | 1.23 | 1.08 |
| `emo_anx` | 0.04 | 0.21 | 0.20 | 1.09 |
| `emo_anger` | 0.09 | 0.34 | 0.30 | 1.13 |
| `certitude` | 0.76 | 1.05 | 0.87 | 1.21 |
| `pronoun` | 14.12 | 4.36 | 3.50 | 1.25 |
| `tone_pos` | 3.96 | 2.78 | 1.96 | 1.42 |
| `i` | 4.77 | 3.35 | 2.14 | 1.57 |
| `affiliation` | 2.48 | 2.80 | 1.56 | 1.80 |
| `we` | 1.68 | 2.36 | 1.29 | 1.83 |
| `QMark` | 0.15 | 1.07 | 0.39 | 2.77 |

**Over all 110 percentage variables at fixed 100 words: median obs/bin = 1.26, p10 = 1.05, p90 = 1.62.**

**This is the most important single result in this verification.** At marketing-copy lengths, with
length held fixed, the binomial model is accurate to within ~26% on the standard error — a factor of
1.26, not the factor of 2.6 (√6.7) that the pooled design effects would suggest. The prior note's
warning that "real standard errors are larger than these, likely by a meaningful factor" is
**directionally right but quantitatively overstated by ~2×** for per-document scoring.

So my adversarial attack on my own model *failed* — the binomial arithmetic survives. I therefore
use a calibration factor **K = 1.26** throughout, sourced from LIWC's own data rather than assumed.

**The corollary is harsher, not softer.** The between-document heterogeneity that inflates the
longer registers is real, and it does *not* vanish when you pool a brand corpus — it means
`SE(brand mean) = s_doc/√K_docs`, not `√(p(1−p)/N_total)`. Pooling many short assets buys you less
than the word count suggests. See §7.

### 4c. The 95% CI of a single 100-word marketing asset, measured not modelled

Straight from the Yelp column, `CI width = 3.92 × observed SD`, and compared against `regSD`
(the SD of the 15 register means — the variable's entire Tweets-to-NYT dynamic range):

| variable | mean% | 95% CI width (pts) | CI width as % of value | CI width ÷ regSD |
|---|---|---|---|---|
| `function` | 57.42 | 18.50 | 32% | **3.63** |
| `Linguistic` | 72.66 | 20.48 | 28% | 3.34 |
| `Dic` | 90.72 | 15.49 | 17% | 4.25 |
| `BigWords` | 14.34 | 17.44 | 122% | 3.12 |
| `pronoun` | 14.12 | 17.10 | 121% | 4.23 |
| `article` | 8.00 | 10.91 | 136% | 6.48 |
| `prep` | 12.16 | 12.94 | 106% | 6.99 |
| `i` | 4.77 | 13.15 | 276% | 4.85 |
| `we` | 1.68 | 9.26 | 551% | **17.65** |
| `tone_pos` | 3.96 | 10.89 | 275% | 9.15 |
| `certitude` | 0.76 | 4.13 | 546% | 16.01 |
| `moral` | 0.20 | 1.85 | 905% | 17.62 |
| `emo_anger` | 0.09 | 1.35 | 1461% | 20.25 |
| `lack` | 0.20 | 2.39 | 1219% | **56.80** |
| `Analytic` | 44.67 | **96.50** | 216% | 3.94 |
| `Clout` | 40.68 | **127.57** | 314% | 6.55 |
| `Authentic` | 60.97 | **119.41** | 196% | 6.29 |
| `Tone` | 57.58 | **131.23** | 228% | 9.34 |
| `WPS` | 14.29 | 33.32 | 233% | 5.98 |

**Every single variable has a 95% CI wider than 3× the entire between-register dynamic range at
100 words.** The best-behaved variable in the whole instrument (`function`, p=54.78%) still has a CI
3.6× the Tweets-to-NYT spread. There is no variable, anywhere in LIWC-22, that a single 100-word
marketing asset can measure.

And the four headline summary variables have 95% CIs of **96 to 131 points on a 1–100 scale** —
wider than the scale itself. These are not degraded measurements; they are noise.

---

## 5. The four summary variables

The manual (S1 line 629) excludes them from the percentage rule; they are 1–100 percentiles against
undisclosed corpora. So I attacked them two ways.

### 5a. Analytic, via the published CDI formula, by exact multinomial error propagation

`CDI = 30 + article + prep − ppron − ipron − auxverb − conj − adverb − negate` (Pennebaker et al. 2014).
For a linear combination `L = Σ aᵢ pᵢ` of multinomial proportions,
`Var(L) = (1/N)[Σ aᵢ² pᵢ − (Σ aᵢ pᵢ)²]`. Computed in `verify-min-text-summary.py`.

Sanity check first — recomputing CDI from the 15 registers' published function-word means reproduces
LIWC's published Analytic almost perfectly:
**Spearman ρ = 0.996; OLS `Analytic = 19.66 + 2.258·CDI`, r = 0.9979, r² = 0.9959** (n=15 registers).
CDI ranges −5.7 (Conversations) to +31.1 (NYT), SD 10.8.

That regression is the amplification factor: **1 raw CDI point ≈ 2.26 Analytic percentile points.**

| N | SE(CDI) pts | SE(Analytic) pts | 95% CI width, Analytic pts |
|---|---|---|---|
| 50 | 10.37 | 23.4 | **91.8** |
| 100 | 7.33 | 16.6 | **64.9** |
| 300 | 4.23 | 9.6 | **37.5** |
| 1,000 | 2.32 | 5.2 | 20.5 |
| 5,000 | 1.04 | 2.3 | 9.2 |
| 25,000 | 0.46 | 1.0 | 4.1 |

With K = 1.26 applied: 81.9 / 81.8 → CI widths become 116, 82, 47, 26, 12, 5.2 Analytic points.

At 300 words, Analytic carries a ±19-point (95%) interval on a 100-point scale. LIWC's *entire*
Blogs-to-NYT gap is 49 points. So a landing page can barely distinguish "blog-like" from
"newspaper-like", and cannot distinguish two brands at all.

Independent corroboration from the measured Yelp column (§4c): observed Analytic CI width at 100
words = 96.5 points, vs 64.9 predicted by pure multinomial propagation → ratio 1.49, consistent with
the 1.26 median and inside the p90 of 1.62. **Two independent methods agree** that Analytic is
unmeasurable below ~1,000 words.

### 5b. Tone, via the published Cohn et al. 2004 index (`tone_pos − tone_neg`)

`Var = (1/N)[(p₊+p₋) − (p₊−p₋)²]`. Total: p₊=3.49%, p₋=1.54%, difference 1.95 pts. The
between-register SD of that difference is only **1.17 pts**.

| N | SE (pts) | 95% CI width | SE ÷ between-register SD |
|---|---|---|---|
| 50 | 3.16 | 12.39 | **2.69** |
| 100 | 2.23 | 8.76 | **1.90** |
| 300 | 1.29 | 5.06 | **1.10** |
| 1,000 | 0.71 | 2.77 | 0.60 |
| 5,000 | 0.32 | 1.24 | 0.27 |
| 25,000 | 0.14 | 0.55 | 0.12 |

Below ~1,000 words the standard error of Tone exceeds the variable's entire dynamic range across
all human registers. Note this is the *most favourable possible* treatment of Tone, since LIWC's
actual Tone is a proprietary composite and cannot be error-propagated at all.

### 5c. Clout and Authentic cannot be error-propagated — and their published SDs prove they don't shrink

There is no public formula, so no propagation is possible. I tested whether their published SDs
behave like sampling error at all, by sorting registers by document length (`verify-min-text-summary.py` §8):

| register | mean WC | Analytic SD | Clout SD | Authentic SD | Tone SD |
|---|---|---|---|---|---|
| Yelp | 99 | 24.62 | 32.54 | 30.46 | 33.48 |
| Emails | 316 | 20.06 | 25.75 | 23.97 | 23.20 |
| NYT | 744 | 12.41 | 17.59 | 19.61 | 22.30 |
| Applications | 1,506 | 9.90 | 13.00 | 15.33 | 13.43 |
| Blogs | 2,144 | 23.20 | 23.45 | 23.50 | 20.48 |
| Tweets | 4,442 | 27.48 | 28.36 | 25.58 | 26.36 |
| Movies | 6,633 | 13.18 | 11.46 | 14.51 | 18.29 |

**No 1/√N trend.** SDs sit at 8–33 points at every length from 99 to 6,633 words. These SDs mix
sampling error with genuine between-document variation and the two cannot be separated from published
data. Consequence: **for Clout and Authentic there exists no length at which a defensible confidence
interval can be constructed from public information.** They are unreportable at any N, for reasons
independent of corpus size.

### 5d. Words per sentence

`SE ≈ WPS·CV/√(#sentences)`, `#sentences = N/WPS`, CV≈0.6. At true WPS=15: N=50 → 3 sentences
(~33% relative SE); N=100 → 7 (~23%); N=300 → 20 (~13%); N=1,000 → 67 (~7%); N=5,000 → 3% .
Corroborated by the measured Yelp column: WPS 95% CI width = 33.32 on a mean of 14.29 (233%) at
100 words. WPS needs ~1,000 words minimum, and note S1 Table 3 shows Twitter WPS = 30.79 with
SD 100.62 — a nonsense figure that flags WPS as tokenization-fragile independent of sample size.

---

## 6. Minimum detectable difference *between two brands* — the actual product question

Profiling one brand is the easy case. The claim is about characterizing a brand's voice, which in
practice means comparing to something. `MDD = 2.80·√2·SE` (α=.05 two-sided, 80% power), with the
per-variable design effect applied (`verify-min-text-amp.py`). Expressed as a **multiple of the
variable's entire between-register SD** — any value > 1 means the smallest brand difference you can
detect is larger than the whole Twitter-to-NYT spread of that variable:

| variable | @300 | @1,000 | @5,000 | @25,000 | @100,000 |
|---|---|---|---|---|---|
| `Linguistic` | 6.42 | 3.51 | 1.57 | **0.70** | 0.35 |
| `BigWords` | 6.00 | 3.29 | 1.47 | **0.66** | 0.33 |
| `you` | 6.00 | 3.28 | 1.47 | **0.66** | 0.33 |
| `pronoun` | 6.65 | 3.64 | 1.63 | **0.73** | 0.36 |
| `prep` | 7.21 | 3.95 | 1.77 | **0.79** | 0.39 |
| `article` | 7.51 | 4.11 | 1.84 | **0.82** | 0.41 |
| `function` | 7.67 | 4.20 | 1.88 | **0.84** | 0.42 |
| `i` | 7.11 | 3.89 | 1.74 | **0.78** | 0.39 |
| `AllPunc` | 7.91 | 4.33 | 1.94 | **0.87** | 0.43 |
| `power` | 9.85 | 5.40 | 2.41 | 1.08 | **0.54** |
| `emo_pos` | 9.20 | 5.04 | 2.25 | 1.01 | **0.50** |
| `tone_pos` | 10.45 | 5.73 | 2.56 | 1.15 | **0.57** |
| `insight` | 14.25 | 7.81 | 3.49 | 1.56 | **0.78** |
| `certitude` | 14.94 | 8.18 | 3.66 | 1.64 | **0.82** |
| `affiliation` | 18.27 | 10.01 | 4.47 | 2.00 | 1.00 |
| `moral` | 24.79 | 13.58 | 6.07 | 2.72 | 1.36 |
| `emo_anger` | 24.47 | 13.40 | 5.99 | 2.68 | 1.34 |
| `wellness` | 25.36 | 13.89 | 6.21 | 2.78 | 1.39 |
| `memory` | 36.28 | 19.87 | 8.89 | 3.97 | 1.99 |
| `lack` | 38.20 | 20.92 | 9.36 | 4.18 | 2.09 |

**Between-brand comparison is a fundamentally more expensive operation than profiling.** No variable
becomes usable for brand-vs-brand comparison below ~25,000 words per brand, and the mid/low-base-rate
categories never do at realistic scale. This confirms the prior note `00c`'s self-criticism ("the
practical requirement for brand-versus-brand comparison is higher than the table says") with numbers:
**the multiplier is roughly 10× the profiling threshold.**

Multiplicity makes it worse (`verify-min-text-assets.py` §11): at m=117 variables and α=.05, expected
false positives = 5.85 and P(≥1 spurious difference) = 0.9975. Bonferroni z rises 1.96 → 3.52,
requiring **3.15× more words** for the same MDD. So a family-wise-controlled two-brand comparison on
the full output needs ~80,000 words per brand for even the high-base-rate tier.

---

## 7. The corpus-pooling caveat that partly rescues the claim, and partly doesn't

Pooling is the only route to the required N. But it is not free. From the published document-level
SDs, `SE(brand mean) = s_doc/√K` where K = number of documents (`verify-min-text-cluster.py`):

NYT reference (744 words/doc):

| variable | doc SD | K=1 (744 w) | K=5 (3.7k) | K=10 (7.4k) | K=25 (18.6k) | K=100 (74k) |
|---|---|---|---|---|---|---|
| `function` | 5.33 | 5.33 | 2.38 | 1.69 | 1.07 | 0.53 |
| `article` | 1.83 | 1.83 | 0.82 | 0.58 | 0.37 | 0.18 |
| `tone_pos` | 1.25 | 1.25 | 0.56 | 0.40 | 0.25 | 0.13 |
| `moral` | 0.47 | 0.47 | 0.21 | 0.15 | 0.09 | 0.05 |
| `Analytic` | 12.41 | 12.41 | 5.55 | 3.92 | 2.48 | 1.24 |
| `Clout` | 17.59 | 17.59 | 7.87 | 5.56 | 3.52 | 1.76 |
| `Authentic` | 19.61 | 19.61 | 8.77 | 6.20 | 3.92 | 1.96 |
| `Tone` | 22.30 | 22.30 | 9.97 | 7.05 | 4.46 | 2.23 |

Yelp reference (99 words/doc), which is the marketing-asset case:

| variable | doc SD | K=1 (99 w) | K=10 (992 w) | K=25 (2.5k) | K=50 (5.0k) | K=100 (9.9k) | K=250 (24.8k) |
|---|---|---|---|---|---|---|---|
| `function` | 4.72 | 4.72 | 1.49 | 0.94 | 0.67 | 0.47 | 0.30 |
| `i` | 3.35 | 3.35 | 1.06 | 0.67 | 0.47 | 0.34 | 0.21 |
| `tone_pos` | 2.78 | 2.78 | 0.88 | 0.56 | 0.39 | 0.28 | 0.18 |
| `moral` | 0.47 | 0.47 | 0.15 | 0.09 | 0.07 | 0.05 | 0.03 |
| `Analytic` | 24.62 | 24.62 | 7.78 | 4.92 | 3.48 | 2.46 | 1.56 |
| `Clout` | 32.54 | 32.54 | 10.29 | 6.51 | 4.60 | 3.25 | 2.06 |
| `Tone` | 33.48 | 33.48 | 10.59 | 6.70 | 4.73 | 3.35 | 2.12 |

Note that **50 product descriptions (≈5,000 words) still leaves Analytic with SE 3.48 → 95% CI
width 13.6 points, and Tone with CI width 18.5 points.** Pooling works, but the summary variables
converge slowly because their document-level SDs are large and largely heterogeneity, not sampling
noise — so they shrink as 1/√K (documents), not 1/√N (words). A brand with 5 long blog posts
(4,500 words, K=5) has a *worse* summary-variable CI than a brand with 50 product descriptions of
the same total length. **Document count, not word count, is the binding constraint on the summary
variables.**

---

## 8. Derived minimum corpus sizes per tier

Criterion: 95% CI half-width ≤ ⅓ of the variable's between-register SD (i.e. the measurement error
bar is at most a third of the variable's entire Twitter-to-NYT dynamic range — a *lenient* bar, and
the same bar the prior note `00c` used, so the results are comparable). Calibration K = 1.26 from
§4b. Full per-variable listing in `verify-min-text-thresh.py`.

### (a) The four summary variables

| variable | verdict |
|---|---|
| Analytic | ~1,000 words for a ±10-point interval; ~5,000 for ±5; ~25,000 for ±2. Below 1,000 the CI exceeds a third of the 1–100 scale. |
| Tone | ~1,000 words minimum (SE first drops below the between-register SD at N≈1,000). |
| Clout | **No threshold derivable.** No formula, and published SDs show no 1/√N behaviour. |
| Authentic | **No threshold derivable**, same reason. |

**Report threshold: 1,000 words for Analytic and a documented Tone proxy; never for Clout or Authentic.**
**Comparison threshold: 5,000 words minimum, 25,000 for a defensible between-brand claim.**

### (b) High-base-rate function-word categories (p > 5%)

Cheapest to most expensive `N` at the ⅓-regSD bar:
`AllPunc` 1,290 · `BigWords` 2,490 · `Linguistic` 3,088 · `i` 3,256 · `Period` 3,311 ·
`pronoun` 4,302 · `Comma` 4,313 · `Dic` 4,354 · `function` 5,240 · `ppron` 5,332 ·
`allure` 7,146 · `focuspast` 7,209 · `verb` 7,338 · `socrefs` 8,091 · `focuspresent` 8,099 ·
`auxverb` 9,826 · `adverb` 10,031 · `Social` 11,501 · `article` 12,332 · `Cognition` 13,061 ·
`cogproc` 14,787 · `ipron` 16,547 · `Perception` 17,333 · `prep` 18,178 · `det` 21,512 ·
`conj` 26,090 · `space` 44,713 · `time` 53,452 · `adj` 87,617 · `quantity` 123,439

**Tier median 8,962; 75th percentile 17,333.**
At the looser ½-regSD bar the median drops to ~4,000. At a fixed 10%-relative-precision bar the
median is ~4,600 (because these have large p).

**Report threshold: 3,000 words gets the cheap half; 10,000 gets the tier median.**

### (c) Mid-base-rate psychological categories (0.5% ≤ p ≤ 5%)

`Exclam` 1,641 · `QMark` 2,113 · `shehe` 3,021 · `health` 3,298 · `you` 4,060 · `work` 5,043 ·
`Affect` 10,167 · `power` 10,843 · `emotion` 11,204 · `Drives` 12,210 · `emo_pos` 12,878 ·
`tone_pos` 13,044 · `prosocial` 13,713 · `we` 17,189 · `achieve` 17,805 · `negate` 18,064 ·
`tentat` 23,757 · `polite` 25,329 · `focusfuture` 29,058 · `tone_neg` 29,229 · `allnone` 29,705 ·
`socbehav` 29,789 · `leisure` 31,380 · `visual` 34,824 · `emo_neg` 35,680 · `they` 36,001 ·
`affiliation` 37,681 · `insight` 38,778 · `motion` 42,101 · `curiosity` 49,104 · `differ` 49,757 ·
`certitude` 50,945 · `discrep` 54,816 · `feeling` 63,389 · `want` 69,965 · `acquire` 90,130 ·
`cause` 94,421 · `need` 126,183

**Tier median 29,144; 75th percentile 42,101.**

**Report threshold: 10,000 words for the cheapest six; ~30,000 for the tier median.**
This is the tier that contains almost everything a brand strategist actually asks for
(`tone_pos`, `affiliation`, `achieve`, `power`, `insight`, `certitude`, `we`, `you`), and it is
**out of reach for a realistic brand corpus.**

### (d) Low-base-rate categories (p < 0.5%)

`assent` 5,530 · `filler` 7,406 · `nonflu` 10,053 · `illness` 20,715 · `reward` 62,437 ·
`ethnicity` 62,518 · `friend` 69,766 · `auditory` 77,963 · `fatigue` 81,864 · `emo_sad` 93,843 ·
`death` 97,849 · `sexual` 98,998 · `family` 98,999 · `risk` 114,828 · `conflict` 117,485 ·
`emo_anx` 121,356 · `moral` 129,126 · `wellness` 146,833 · `emo_anger` 161,194 · `attention` 161,851 ·
`mental` 241,572 · `substances` 254,619 · `lack` 403,310 · `memory` 476,672 · `fulfill` 512,884

**Tier median 98,999; max 512,884.**

**These are not reportable for any brand.** 99,000 words = 110 blog posts or 1,650 product
descriptions *per brand, per channel*. This independently reproduces the prior note `00c`'s finding
that `lack`, `memory` and `fulfill` are "effectively unmeasurable" — my figures (403k / 477k / 513k)
are ~6× stricter than `00c`'s (66k / 78k / 84k), because `00c` applied no calibration and used a
different SE convention. Either way the conclusion is the same and stronger.

Note the trap identified in `00c` and confirmed here: the variables needing the most text are
systematically those with the *narrowest* real range. `moral` spans 0.07%–0.40% across every human
register; a 300-word sample gives it a ±0.29-point standard error — **wider than the entire range
the variable occupies across all human text.**

---

## 9. What this costs in real marketing assets

Using the brief's asset lengths (`verify-min-text-assets.py`):

| words needed | = taglines | = product descriptions | = landing pages | = blog posts |
|---|---|---|---|---|
| 50 (vendor floor) | 10 | 1 | 1 | 1 |
| 100 (LIWC corpus floor) | 20 | 2 | 1 | 1 |
| 200 (Receptiviti psych floor) | 40 | 4 | 1 | 1 |
| 1,000 (Analytic/Tone report floor) | 200 | 17 | 4 | 2 |
| 3,000 (tier-b entry) | 600 | 50 | 10 | 4 |
| 5,000 | 1,000 | 84 | 17 | 6 |
| 9,000 (tier-b median) | 1,800 | 150 | 30 | 10 |
| 25,000 (between-brand floor) | 5,000 | 417 | 84 | 28 |
| 29,000 (tier-c median) | 5,800 | 484 | 97 | 33 |
| 99,000 (tier-d median) | 19,800 | 1,650 | 330 | 110 |

A **realistic balanced brand corpus** — 20 taglines + 50 product descriptions + 10 landing pages +
5 blog posts = **10,600 words** — clears tier (b)'s median and the summary-variable report floor.
It does *not* clear tier (c)'s median, anything in tier (d), or the between-brand comparison floor.

A **large corpus** — 100 taglines + 300 product descriptions + 40 landing pages + 30 blog posts =
**57,500 words** — clears tier (b) fully and tier (c)'s median. Tier (d) remains out of reach.

---

## 10. Reconciliation with the vendor's own numbers

The vendor floors (S3: 50–200 words) and my thresholds (1,000–99,000) differ by 1–3 orders of
magnitude. They are **not in contradiction** — they answer different questions, and S3 says so
almost explicitly:

- Receptiviti's own framing: below the minimum "proportional scores remain accurate," yet "offer
  limited interpretability." That is precisely the quantization/precision distinction. 50 words is
  the point at which the *arithmetic is defined*, not the point at which the *number means something*.
- LIWC's 100-word figure (S1 lines 350, 1544) is a **corpus-construction eligibility filter**, never
  presented as a reliability threshold. The prior note `03-methodology-pitfalls` reached the same
  conclusion and I confirm it: no authoritative minimum for category *stability* is published by
  the vendor anywhere. S4 confirms LIWC publishes no numeric minimum at all — only a missing-data
  policy for summary variables on "very short texts."
- Therefore citing "LIWC needs 50 words" or "100 words" to a customer as a sufficiency claim would
  be a misrepresentation of both sources.

**Where I disagree with the vendor:** Receptiviti's 200-word floor for LIWC Psychological Processes
is too permissive by roughly two orders of magnitude for reporting any individual mid- or
low-base-rate category. At N=200, `moral` has relative SE ~138% and P(zero hits) ~0.60.

---

## 11. What survives, and what the tool must refuse

### Achievable precision

| corpus size (per brand, per channel) | what is honestly reportable |
|---|---|
| < 200 words | **Nothing.** Refuse. Quantization alone disqualifies it. |
| 200–999 | Nothing as a score. At most a token/asset inventory and "insufficient corpus" with the shortfall. |
| 1,000–2,999 | `Analytic` (±10 pts), a documented Tone proxy, `AllPunc`, `Exclam`, `QMark`, `BigWords`, `WPS` — each with an interval. ~5 variables. |
| 3,000–9,999 | + `Linguistic`, `function`, `Dic`, `pronoun`, `ppron`, `i`, `you`, `Period`, `Comma`, `shehe`, `health` — ~15 variables at ±⅓ regSD. |
| 10,000–29,999 | Tier (b) at its median (~30 function-word/structural variables), plus the cheapest ~6 of tier (c). Analytic ±5 pts. |
| 30,000–99,999 | Tier (b) fully; tier (c) to its median. Between-brand comparison becomes possible on tier (b) only. |
| ≥ 100,000 | Tier (c) largely; family-wise-controlled between-brand comparison on tier (b). Tier (d) still not. |

### Hard refusal list

1. **Any per-asset score for a tagline, headline, CTA or social post (< 200 words).** Not a caveat — a refusal. At N=5 the value lattice is 20 percentage points wide.
2. **`Clout` and `Authentic` at any corpus size**, because no confidence interval can be constructed for them from public information (§5c). This is a permanent refusal, not a length gate.
3. **All 25 tier-(d) low-base-rate categories** (`moral`, `risk`, `reward`, `emo_anger`, `emo_anx`, `emo_sad`, `wellness`, `mental`, `lack`, `fulfill`, `memory`, `fatigue`, `conflict`, `attention`, `substances`, `illness`, `sexual`, `death`, `family`, `friend`, `ethnicity`, `auditory`, `assent`, `nonflu`, `filler`) unless the corpus exceeds each one's own N (median 99,000). Suppress `lack`, `memory` and `fulfill` unconditionally.
4. **Any between-brand comparison below 25,000 words per brand**, and none at all on tier (c)/(d) categories without family-wise correction (which costs a further 3.15× in N).
5. **Any point estimate without its interval.** Every reported number needs its CI; every comparison needs a CI on the *difference*; overlapping intervals must render as "indistinguishable", which will be the honest and most common answer.
6. **Any cross-channel comparison.** The register effect (S1 line 635) dwarfs the brand effect, and §6 shows even the best variables need 25,000 words to resolve a difference smaller than the between-register SD.

### The design consequence in one line

The unit of analysis must be the **brand-channel corpus with a minimum of ~5,000 words and ~25
documents**, never the asset; each variable must carry its own machine-enforced `N_req` gate that
makes an under-powered score *unrepresentable in the type system* rather than caveated in the UI;
and document count must be gated separately from word count because the summary variables converge
as 1/√(documents), not 1/√(words) (§7).

---

## 12. Where I could not break the claim, and where I remain uncertain

**Attacks that failed** (i.e. the claim is stronger than a sceptic would guess):
- The binomial model is *not* wildly optimistic at marketing lengths. LIWC's own fixed-100-word Yelp corpus gives median observed/binomial SD = 1.26 (p90 = 1.62). The pooled design effects of 6.7 are a length artifact, not burstiness. Prior warnings of "much larger real SEs" are ~2× overstated for per-document scoring.
- Analytic is genuinely reconstructible and error-propagatable: recomputed CDI vs published Analytic gives ρ = 0.996, r² = 0.996 across 15 registers. So Analytic *does* have a derivable threshold (~1,000 words), unlike the other three.
- High-base-rate function words really are cheap. `Linguistic` at 5,000 words has 1% relative SE. A thin-corpus product built only on punctuation, pronouns, `BigWords` and `Analytic` is arithmetically defensible.

**Residual uncertainty:**
- `p` throughout is LIWC's pooled `Total`, which contains **zero marketing copy** (S1/S6). Marketing base rates for `allure`, `Exclam`, `you`, `reward` are plausibly much higher than Total, which would *improve* their precision; for `i`, `focuspast`, `Conversation` plausibly much lower, which would worsen it. Every threshold here should be recomputed once a real marketing corpus exists. The direction of error is unknown per variable.
- The Yelp calibration is consumer review copy, not brand-authored copy. It is the closest fixed-length register available but it is not marketing.
- The ⅓-regSD criterion is a judgment call. I used it for comparability with `00c`. A ½-regSD bar halves the tier medians (tier b → ~4,000; tier c → ~13,000); a stricter ¼ bar roughly doubles them. The *ordering* of variables is invariant to the choice; the absolute numbers are not.
- I could not construct any threshold for Clout or Authentic. This is a genuine impossibility given public data, not a gap in my search.
- The published SDs cannot be decomposed into sampling vs. true between-document variance for any variable, because LIWC states the Test Kitchen corpus is unavailable. All of §7's pooling arithmetic therefore treats the whole document-level SD as the clustering unit, which is conservative (correct for the mean's SE) but prevents estimating a true intraclass correlation.
- I did not verify LIWC's tokenizer behaviour, so `N` here is "whatever LIWC counts as WC". The prior note `05-spacy-capabilities` found word count is ambiguous across a 2.3× range for one sentence; a 2.3× ambiguity in `N` is a 1.5× ambiguity in every SE in this document.
