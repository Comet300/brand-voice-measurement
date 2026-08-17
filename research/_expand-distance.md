# Stylometric Distance and Similarity — Expansion Research

Research date: 2026-08-05. Scope: the math for "how close is this copy to our brand voice".
Constraint frame: LIWC-free, deterministic, no LLM in scoring path, licence-clean,
~30 features already shipped, effective dimensionality ~6.75, min reliable length ~336 words.

Marking convention: **[SOURCE]** = stated in a primary source I opened.
**[INFERENCE]** = my reasoning. **[UNVERIFIED]** = could not confirm.

---

## 0. HEADLINE FINDING (read this first)

**Cosine Delta — the best-performing Delta in the published comparisons — is mathematically
incapable of answering our product's core question.**

Evert et al. state the authorial signal "lies in the profile of deviation across the most
frequent words rather than in the extent of the deviation", and that L2 vector normalisation
is "the decisive factor" behind Cosine Delta's success. Normalisation to unit length
*discards magnitude by construction*.

For attribution that is a virtue (an author's style is the same pattern whether mildly or
strongly expressed). For brand voice it is a defect: "how far off-brand is this copy" IS a
magnitude question. I verified this numerically (`/tmp/sanity4.py`):

| deviation from brand centroid | Cosine Delta | Euclidean (Quadratic) | Burrows L1/p |
|---|---|---|---|
| 0.25x | 0.001097 | 7.444 | 0.5520 |
| 1.00x | 0.000053 | 0.103 | 0.0077 |
| 8.00x | 0.000001 | 69.365 | 5.1333 |

Cosine Delta is ~0 across a 32-fold range of off-voice severity. It cannot distinguish
slightly-off from wildly-off copy.

**Design consequence:** report a DECOMPOSED pair, not one number.
- **Direction** (which way the copy is off-voice) → Cosine Delta. Robust to feature count.
- **Magnitude** (how far off) → a separate scale term.
These are complementary, not competing, and the decomposition is exactly the axis
Evert et al. identified. This is the single most valuable addition from this research.

---

## 1. BURROWS'S DELTA AND ITS VARIANTS — exact formulas

### Primary sources (all DOIs verified via Crossref)

| Source | DOI | Verified details |
|---|---|---|
| Burrows 2002, "'Delta': a Measure of Stylistic Difference and a Guide to Likely Authorship" | 10.1093/llc/17.3.267 | *Literary and Linguistic Computing* 17(3):267–287. Author "J. Burrows". |
| Argamon 2008, "Interpreting Burrows's Delta: Geometric and Probabilistic Foundations" | 10.1093/llc/fqn003 | *LLC* 23(2):131–147. Crossref issued-date says 2007-10-01; journal issue is June 2008. |
| Evert, Jannidis, Proisl, Reger, Pielström, Schöch, Vitt 2017, "Understanding and explaining Delta measures for authorship attribution" | 10.1093/llc/fqx023 | *Digital Scholarship in the Humanities* 32(suppl_2):ii4–ii16. **7 authors** (task brief said "Evert, Proisl, Jannidis et al." — correct set, note Reger/Pielström/Schöch/Vitt too). 206 citations. Bronze OA (publisher PDF, no open licence). |
| Evert & Proisl et al. 2015, "Towards a better understanding of Burrows's Delta in literary authorship attribution" | 10.3115/v1/w15-0709 | NAACL-HLT 4th Workshop on Comp. Ling. for Literature, pp. 79–88. **Freely available at aclanthology.org/W15-0709.pdf — this is the paper I extracted the formulas from.** Same team, direct predecessor of the 2017 DSH paper. |
| Smith & Aldridge 2011 (origin of Cosine Delta) | 10.1080/09296174.2011.533591 | *Journal of Quantitative Linguistics* 18(1):63–88. |
| Eder 2013/2015, "Does size matter?" | 10.1093/llc/fqt066 | *DSH* 30(2):167–182. Closed access. |
| Rybicki & Eder 2011, "Deeper Delta across genres and languages" | 10.1093/llc/fqr031 | *LLC* 26(3):315–321. |
| Koppel & Winter 2013 (General Imposters origin) | 10.1002/asi.22954 | *JASIST*. Closed. |
| Kestemont, Stover, Koppel et al. 2016, "Authenticating the writings of Julius Caesar" | 10.1016/j.eswa.2016.06.029 | *Expert Systems with Applications*. Full text obtained from pure.knaw.nl. |

### Notation [SOURCE: Evert et al. 2015 §2, verbatim structure]

Each text `D` in collection `D` (size `n_D`) is represented by relative frequencies
`f_i(D)` of the `n_w` most frequent words (mfw) `w_1 … w_{n_w}`.
Feature vector `f(D) = (f_1(D), …, f_{n_w}(D))`.

z-transformation:

```
z_i(D) = ( f_i(D) - mu_i ) / sigma_i
```

where `mu_i` is the mean of `f_i` across the collection `D` and `sigma_i` its standard
deviation. After transformation each feature has mean 0 and s.d. 1.

**Critical implementation note [SOURCE]:** `mu_i` and `sigma_i` are computed **across the
reference collection**, not within a document. Delta is therefore *corpus-relative* — it
requires a reference corpus and is not defined for a single isolated document. For us the
reference collection is the brand corpus (plus any comparison set).

### The variants [SOURCE: Evert et al. 2015 §2]

**Burrows's Delta `Δ_B`** — Manhattan (L1) distance on z-scores:
```
Δ_B(D, D') = || z(D) - z(D') ||_1  =  SUM_{i=1..n_w} | z_i(D) - z_i(D') |
```

**Quadratic Delta `Δ_Q`** (Argamon 2008) — squared Euclidean:
```
Δ_Q(D, D') = || z(D) - z(D') ||_2^2  =  SUM_{i=1..n_w} ( z_i(D) - z_i(D') )^2
```
"fully equivalent to Euclidean distance sqrt(Δ_Q)" [SOURCE].

**Cosine Delta `Δ_∠`** (Smith & Aldridge 2011) — the angle `α` between profile vectors:
```
Δ_∠(D, D') = α ,   where   cos α = (x^T y) / ( ||x||_2 · ||y||_2 ) ,  x = z(D), y = z(D')
```

**Eder's Delta** — NOT defined in the papers I could open. Obtained instead from the
**reference implementation** (`stylo` 0.7.71, `R/dist.eder.R`, GPL >= 3), which is
authoritative since Eder is the package author [SOURCE: source code]:
```r
n = ncol(x)                                # number of features
y.plus.e.value = t( t(x) * ((1+n:1)/n) )   # rank weights, then Manhattan
y = dist(y.plus.e.value, method="manhattan")
```
i.e. feature `i` (in descending frequency rank order, i = 1 … n) is multiplied by
```
w_i = ( 1 + (n - i + 1) ) / n = (n - i + 2)/n
```
so `w_1 = (n+1)/n` and `w_n = 2/n`. This down-weights lower-frequency words linearly by
rank. I verified the weights numerically: n=100 gives w_first=1.0100, w_last=0.0200,
a 50.5x ratio.

Also in `stylo` [SOURCE: source code]:
- `dist.delta` = `dist(scale(x), "manhattan") / ncol(x)` — **note the /n_w normalisation**,
  which the papers' formula omits. Divide-by-features makes values comparable across n_w.
- `dist.argamon` = `dist(scale(x), "euclidean") / ncol(x)`
- `dist.wurzburg` = z-score, drop zero-variance columns, then `1 - cosine` — this is
  Cosine Delta as shipped (named for the Würzburg group = Jannidis/Evert et al.).
- `dist.cosine` = `1 - cosine`, WITHOUT z-scoring.
- `dist.simple` = `dist(sqrt(x), "manhattan")` (Hoover-style square-root scaling).

**Argamon's probabilistic reading.** [SOURCE: Evert et al. 2015 §3.2] Argamon argued
standardization is only meaningful if relative frequencies roughly follow a Gaussian
distribution across texts, "which is indeed the case for high-frequency words". With
further assumptions he showed `Δ_Q` can serve as a **test statistic** for authorship
attribution, with an **asymptotic chi-squared distribution on n_w degrees of freedom**
under the null that both texts are by the same author. Also: standardization gives all
features equal weight in `Δ_Q` in a strict sense — each feature makes exactly the same
average contribution to pairwise squared Euclidean distances (and analogously for `Δ_∠`).
This strict equal-weight property does **not** hold for `Δ_B`, "so Burrows's original
intention has not been fully realized".

The commonly repeated "Laplace distribution ⇒ Manhattan / Gaussian ⇒ Euclidean" pairing:
the **Laplace→Manhattan** half is attested in secondary sources; the Gaussian→Euclidean
half I could only find implied. I did NOT open Argamon 2008 (paywalled; the author's own
institutional repository at touroscholar.touro.edu/president_pubs/272 is metadata-only
with no PDF). **[UNVERIFIED]** — do not cite the Laplace/Gaussian pairing as Argamon's
own derivation without the full text. The chi-squared result above IS safe: it is stated
by Evert et al. describing Argamon.

### Which performs best? [SOURCE: Evert et al. 2015]

Setup: three collections (English, French, German), each 3 novels x 25 authors = 75 texts.
Partitioning-around-medoids clustering with k=25, scored by **chance-adjusted Rand index**
(Hubert & Arabie 1985).

- For small n_w (roughly `n_w <= 500`), `Δ_B` and `Δ_Q` achieve the same clustering quality.
- `Δ_Q` "proves less robust if the number of features is further increased (n_w > 500),
  despite the convincing probabilistic motivation given by Argamon (2008)".
- **`Δ_∠` consistently outperforms the other Delta measures, regardless of the choice of
  n_w**, robust up to n_w = 10,000, "degrading much more slowly".
- `Δ_∠` achieves **adjusted Rand index above 90%** for a wide range of n_w.
- Also reported: Jannidis et al. 2015 (DH Sydney) found Burrows's Delta "remains a strong
  contender, but is outperformed quite clearly by Cosine Delta", and that "some of the
  theoretical arguments by Argamon (2008) do not find empirical confirmation".

### WHY Cosine Delta works — the mechanism (the key ask)

**The algebraic core [SOURCE: Evert et al. 2015 §3], which I verified numerically:**
```
||x - y||_2^2 = x^T x + y^T y - 2 x^T y = ||x||^2 + ||y||^2 - 2||x|| ||y|| cos α
```
If profile vectors are L2-normalised (`||x|| = ||y|| = 1`):
```
||x - y||_2^2 = 2 - 2 cos α
```
so Euclidean distance is a monotonic function of the angle. **"Δ_Q and Δ_∠ are equivalent
for normalized feature vectors. The difference between Quadratic and Cosine Delta is a
matter of the normalization parameter at heart; they are not based on genuinely different
distance metrics."** [SOURCE, quoted]
Verified: `/tmp/delta_check.py` → squared euclid on unit vectors 2.020816048 vs 2-2cos
2.020816048, exact match.

**The substantive explanation [SOURCE: Evert et al. 2015 §3.3, their "tentative
explanation"]:** they conjecture authorial style is primarily reflected by the **pattern of
positive and negative deviations** `z_i` from the collection norm. This pattern "is not
expressed to the same degree in all texts by a given author, leading to differences in the
average magnitude of the values z_i and hence the length ||z(D)|| of the feature vectors."
Vector normalisation "makes the stylistic pattern of each author stand out more clearly
because it equalizes the average magnitude of the z_i."

And the 2017 DSH abstract states it as: feature vector normalisation, "the transformation of
the feature vectors to a uniform length of 1", is "the decisive factor for the improvement
of Delta"; the authorial information "lies in the profile of deviation across the most
frequent words rather than in the extent of the deviation".

**Corroborating detail [SOURCE]:** normalising `Δ_B` also lifts it to `Δ_∠`-level quality;
and "it seems to make little difference whether an appropriate normalization is used
(L1 for Δ_B and L2 for Δ_Q) or not (vice versa)". So the win is normalisation per se, not
the metric. Also: `Δ_Q`'s degradation at high n_w is explained by the skewed `z_i`
distribution for low-frequency words — positive values outweigh negative in the Euclidean
norm, so all texts' profiles become increasingly similar and vector-length differences
dominate.

**Why `Δ_B` beats `Δ_Q` at high n_w [SOURCE]:** contrary to Burrows's stated intention of
"equal power" for all words, `Δ_B` in fact gives *less* weight to noisy words above mfw
rank 5,000, and "strongly demotes words that concentrate in a small number of texts"
(low document frequency — character names, sub-genre vocabulary). That accidental
down-weighting is why it is more robust.

**Negative result worth knowing [SOURCE]:** they tried alternative scalings "including the
scaling suggested by Argamon (2008) for a probabilistic interpretation of Δ_B", obtaining
"consistently worse clustering quality than with standardization". Also, re-ranking mfw by
their contribution to `Δ_B` was *less* effective than ranking by plain frequency.

---

## 2. HOW MANY FEATURES (n_w)?

[SOURCE: Evert et al. 2015]
- They systematically varied `n_w` from **10 to 10,000** (earlier work used only 100/1000/5000).
- **No a priori optimum exists.** "the optimal n_w depends on many factors — language, text
  type, length of the texts, quality and preprocessing of the text files (e.g. spelling
  normalization), etc. — and cannot be known a priori."
- Clustering quality "is substantially diminished for n_w > 5,000" in all three languages.
- Sensitivity is **highly measure-dependent**: "an appropriate choice of n_w plays a crucial
  role for Δ_Q, and to a somewhat lesser extent also for Δ_B", while `Δ_∠` is robust across
  the whole 10–10,000 range.
- **Their own operational choice: `n_w = 2,000`**, described as "a robust and nearly optimal
  number" (used for the held-out test-set clustering in §4.2).
- Without z-scoring, words above mfw rank ~100 contribute negligibly, and clustering quality
  is poor regardless of n_w — z-scoring is what makes large n_w usable at all.

[SOURCE: Rybicki & Eder 2011, abstract only] They tested "hundreds of possible combinations
of word vectors ... not solely starting with the most frequent word", i.e. sliding windows
deeper into the frequency list. Reported that "Delta works best for prose in English and
German and less well for agglutinative languages such as Polish or Latin". **I could not
obtain their specific optimal MFW ranges** — the Jagiellonian repository record is
bibliographic-only ("Dodaję tylko opis bibliograficzny"). **[UNVERIFIED]** for exact numbers.

**Implication for us [INFERENCE].** We do not have 2,000 MFW available — our design is
~30 curated closed-class features. Two readings:
1. Our feature count sits at the *bottom* of the tested range (n_w=10–30 was the worst
   region in their Fig. 1 curves). That is a real caution: Delta on 30 features is not the
   configuration the >90% ARI result was obtained in.
2. But our features are *deliberately* the high-df, high-frequency, low-noise end — exactly
   the words Evert et al. found carry the signal, and none of the low-df noise words that
   force large n_w to compensate. **[INFERENCE, needs validation on our own corpus.]**

Recommendation: compute Delta over a **defined MFW list, not our 30 constructs** — i.e. add
a genuine 300–2,000 MFW function-word-inclusive vector as a *separate* input to the distance
computation, while keeping the 30 interpretable features for reporting. Then n_w is in the
validated regime. Realistically needs the 25,000-words-per-brand-per-channel corpus we
already require for between-brand comparison.

---

## 3. TEXT LENGTH — Eder's actual numbers

Paper: Eder, "Does size matter? Authorship attribution, small samples, big problem",
DOI 10.1093/llc/fqt066, *DSH* 30(2):167–182 (online-first 2013). Journal version is closed
access. **I obtained the numbers from Eder's own DH2010 conference abstract**
(https://dh2010.cch.kcl.ac.uk/academic-programme/abstracts/papers/html/ab-744.html), the
earlier version of the same study — so these are the author's own statements, not a
third-party summary. [SOURCE]

Method: classical Burrows Delta; success = % of texts whose true author was correctly
identified. Sample lengths swept 500, 600, 700, … 20,000 words.

| Corpus / genre | Threshold |
|---|---|
| English novels | ~**5,000 words**; "samples shorter than 5000 words provide a poor 'guessing', because they can be immensely affected by random noise" |
| English novels, floor | "Below the size of 3000 words, the obtained results are simply disastrous." |
| General, all corpora | "the critical point of attributive success could be found between **5000 and 10000 words** per sample" |
| English & Latin poetry | "3500 words per sample were enough for good results" |
| Latin prose (best case) | "its minimal effective sample size was of some **2500 words**" |
| Overall verdict | "using 2500-word samples will hardly provide a reliable result, to say nothing of shorter texts" |

Additional findings [SOURCE]: no significant difference between inflected and non-inflected
languages for the 5,000–10,000 critical point. Parameter settings (culling, MFW count,
pronoun deletion) change the success *rate* but "never affect the shape of the curves".
Randomly-sampled bags of words outperformed contiguous passages of the same length.

**This is the hardest constraint in this entire document.** Delta needs **5,000 words
minimum, 10,000 to be safe** — an order of magnitude above our 336-word floor and ~8x our
654-word CDI gate. Delta is a **brand-corpus-level and long-asset-level instrument only**.
It must be hard-gated off for CTAs, subject lines, short social posts, and most single
assets. Do not ship a Delta number for a 200-word page.

---

## 4. ALTERNATIVES FOR DISTANCE-FROM-CENTROID WITH UNCERTAINTY

### 4.1 Why raw Euclidean on correlated percentages is wrong

Mahalanobis (1936), reprinted DOI 10.1007/s13171-019-00164-5, *Sankhya A* 80(S1):1–7
(verified). The generalised distance:
```
D^2(x, mu) = (x - mu)^T  S^{-1}  (x - mu)
```
Euclidean distance is the special case `S = I`. Two failure modes for us [INFERENCE from the
definition, standard]:
1. **Scale.** Our features span ~4,100x in magnitude (AllPunc percentages vs rare-category
   rates). Unweighted Euclidean is dominated by the largest-variance feature.
2. **Correlation.** Function-word rates are strongly intercorrelated (our own measurement:
   effective dimensionality ~6.75 out of 117 variables; F-score vs CDI r=0.984). Euclidean
   double-counts every correlated cluster. If eight features are near-duplicates of
   formality, formality contributes ~8x its due weight.

Mahalanobis fixes both: `S^{-1}` whitens scale and decorrelates.

### 4.2 The sample-size trap, and the fix

`S^{-1}` requires `S` to be invertible and well-conditioned. With p features and n reference
documents, the sample covariance is singular for `n <= p` and badly conditioned well above
that. Our p ~ 30 (or 300+ if we add an MFW vector).

Verified primary sources for shrinkage:
- **Ledoit & Wolf 2004**, "A well-conditioned estimator for large-dimensional covariance
  matrices", DOI 10.1016/s0047-259x(03)00096-4, *J. Multivariate Analysis*.
- **Schäfer & Strimmer 2005**, "A Shrinkage Approach to Large-Scale Covariance Matrix
  Estimation and Implications for Functional Genomics", DOI 10.2202/1544-6115.1175,
  *Statistical Applications in Genetics and Molecular Biology*.

Shrinkage estimator form: `S* = (1-λ) S + λ T` with `T` a structured target (e.g. diagonal)
and `λ` chosen analytically. `sklearn.covariance.LedoitWolf` implements it
(scikit-learn BSD-3-Clause, verified via PyPI `license_expression`).

Prior project notes (`research/08-stats-and-scoring.md` §7.3) contain an `n >= 10p` rule
explicitly flagged there as the author's own inference, not sourced. **I did not find a
published `n >= 10p` rule and could not verify it.** [UNVERIFIED] Treat it as a house
heuristic. What IS defensible: use Ledoit-Wolf shrinkage, report the condition number of
`S`, and refuse to emit a Mahalanobis number when the estimate is ill-conditioned.

### 4.3 Confidence intervals on a stylometric distance — the honest answer

**I could not find any published method for confidence intervals on a stylometric distance.**
Searches across Crossref and OpenAlex for CIs/bootstrap on Delta, stylometric distance
uncertainty, etc. returned nothing on point. This appears to be a genuine gap in the
literature rather than a retrieval failure — but I cannot prove a negative. [UNVERIFIED /
likely genuine gap]

What EXISTS instead, and is well-founded, is the **General Imposters (GI)** framework —
which replaces a raw distance with a *proportion*, and that proportion is what carries the
uncertainty. This is the right import for us. See §6.

Also available as a component: the `stylo` **bootstrap consensus tree** [SOURCE: Eder,
Rybicki & Kestemont 2016, *R Journal* 8(1):107–121, DOI 10.32614/rj-2016-007]: divide the
MFW list into "non-identical, yet potentially overlapping frequency bands", run independent
cluster analyses per band, and aggregate into a consensus tree retaining only nodes present
in at least a threshold fraction of runs — "e.g. 0.5, which comes down to a majority vote".
Their worked example: "Bootstrap consensus tree for 100 MFW to 3,000 MFW (with an
incremental step size of 50 words)"; "collapses nodes which were observed in at least 50%
of the underlying trees". This gives *stability under feature-set perturbation*, which is
the closest published analogue to an interval on a stylometric result.

---

## 5. COMPOSITIONAL DATA ANALYSIS — and whether it applies to us

### 5.1 Verified primary sources

| Source | DOI | Details |
|---|---|---|
| **Aitchison 1982**, "The Statistical Analysis of Compositional Data" | 10.1111/j.2517-6161.1982.tb01195.x | *JRSS Series B* 44:139–160. **3,371 citations.** Closed access. This is the correct citation for the log-ratio framework, superseding the lecture-notes URL used in prior project notes. |
| Aitchison 1986 (book, same title) | 10.1007/978-94-009-4109-0 | Chapter 3 "The special difficulties of compositional data analysis" (10.1007/978-94-009-4109-0_3); Chapter 11 "Irregular compositional data" (10.1007/978-94-009-4109-0_11). |
| **Egozcue, Pawlowsky-Glahn, Mateu-Figueras, Barceló-Vidal 2003**, "Isometric Logratio Transformations for Compositional Data Analysis" | 10.1023/a:1023818214614 | *Mathematical Geology* 35(3). The ILR source. Paywalled (403 from both publisher and ResearchGate). |
| Egozcue & Pawlowsky-Glahn 2005, "Groups of Parts and Their Balances in Compositional Data Analysis" | 10.1007/s11004-005-7381-9 | *Mathematical Geology*. The "balances" construction. |
| **Greenacre 2020**, "Amalgamations are valid in compositional data analysis, can be used in agglomerative clustering, and their logratios have an inverse transformation" | 10.1016/j.acags.2019.100017 | *Applied Computing and Geosciences*. **Gold OA, cc-by-nc-nd** (per OpenAlex; DOAJ record shows cc-by-sa — licence records disagree). Full text blocked by Elsevier captcha; I have title + OA status only. |
| Greenacre, Grunsky, Bacon-Shone 2021, isometric vs amalgamation balances | 10.1016/j.cageo.2020.104621 | *Computers & Geosciences*. |
| Greenacre 2024, "The chiPower transformation: a valid alternative to logratio transformations" | 10.1007/s11634-024-00600-x | *ADAC*. Closed. Relevant because it is explicitly motivated by the zero problem. |

### 5.2 The transforms

**CLR** (centred log-ratio), for a composition `x = (x_1 … x_D)`:
```
clr(x)_i = log( x_i / g(x) ) ,    g(x) = ( PROD_{j=1..D} x_j )^(1/D)
```
`g` is the geometric mean. `SUM_i clr(x)_i = 0` by construction.

**Aitchison distance** = Euclidean distance between CLR vectors. Verified numerically that
Euclidean-on-CLR equals Euclidean-on-ILR (`/tmp/coda_check.py`: 1.365469 both ways).

**ILR** (isometric log-ratio): an orthonormal basis of the `(D-1)`-dimensional space, giving
full-rank coordinates. The standard (Helmert-type) sequential-binary form:
```
ilr(x)_i = sqrt( i/(i+1) ) * log(  g(x_1..x_i) / x_{i+1} ) ,   i = 1 … D-1
```
where `g(x_1..x_i)` is the geometric mean of the first `i` parts.
**[UNVERIFIED against Egozcue et al. 2003 itself]** — the paper is paywalled and both
publisher and ResearchGate returned 403. The form above is the standard textbook statement
and is consistent with the coefficient the task brief names, and I verified that the
Helmert basis I implemented reproduces Aitchison distance exactly. But **cite Egozcue 2003
for ILR's existence, not for this exact typography**, until someone opens the PDF.

**Why ILR over CLR when you need a covariance:** I verified CLR covariance is **singular by
construction** — rank 5 of 6, smallest eigenvalue 8.8e-17 (`/tmp/coda_check.py`). So
**CLR + Mahalanobis is mathematically invalid** (`S^{-1}` does not exist). ILR gives D-1
full-rank coordinates: rank 5 of 5, invertible. **If we do Mahalanobis on compositional
data we must use ILR, not CLR.** This is a concrete correctness bug avoided.

### 5.3 Closure — verified

Simulated 6 independent Poisson counts, then closed them to proportions
(`/tmp/coda_check.py`):
- mean off-diagonal correlation, raw independent counts: **+0.0034**
- after closure: **-0.1686**
- after CLR: -0.1226

Closure manufactures negative correlation between genuinely independent variables. That is
Aitchison's problem, and it is real for any percentage-of-total feature.

### 5.4 Does CDA apply to OUR features? — the honest answer: **NO, not to the whole vector**

Our rates are **not a composition**, for three independent reasons:

1. **Not a partition — overlapping membership.** A word can count into several categories
   (e.g. a pronoun that is also a function word). Compositional analysis presumes each part
   is a distinct share of the whole.
2. **Nesting.** Categories nest hierarchically (pronoun ⊃ i/we/you/shehe), so parent and
   child are not exchangeable parts; they are a DAG, not a flat simplex.
3. **No fixed total.** Our ~30 features do not sum to 100%. Several (passive rate, imperative
   rate, question rate) are rates per *clause* or per *sentence*, not per token — different
   denominators entirely. Punctuation rates use yet another base.

A composition requires non-negative parts summing to a constant. Ours fail this. **Applying
CLR/ILR to the full ~30-vector as if it were one composition would be a category error**,
and the geometric mean of features with incommensurable denominators is meaningless. This
confirms and sharpens the concern already flagged in `research/_gaps-stats.md` §A7 — and it
means the word "compositional" in `BRAND_VOICE_METRICS.md` §5.2 (line 373) describing the
whole feature set is **wrong and should be corrected**.

**Where CDA legitimately DOES apply — sub-vectors that are genuine partitions:**
- **Pronoun profile**: i / we / you / shehe (+ they, + it to complete it) are mutually
  exclusive and share one denominator. A genuine composition. Log-ratios here are
  meaningful and answer the natural brand question ("how much *more* we-focused than
  you-focused is this brand?"). This is the strongest CDA application we have.
- **Tense focus**: past / present / future — mutually exclusive, one denominator.
- **Punctuation mix**: the 7 punctuation rates as shares of AllPunc.
- **Function-word mix**: article / prep / auxverb / conj / adverb / negate as shares of
  their own total (approximately; check for overlap in our lists first).

Greenacre's amalgamation paper (10.1016/j.acags.2019.100017) is the relevant authority on
whether *summing* parts (which is what our nesting does — pronoun = i+we+you+…) is legitimate
within CDA; its title asserts amalgamations ARE valid, against the Egozcue/Pawlowsky-Glahn
line that favours ILR balances. **I could not read the full text (Elsevier captcha), so I
cannot report his argument.** [UNVERIFIED] Flag for follow-up: it bears directly on whether
our nested categories can be handled inside a log-ratio framework at all.

**Also relevant and honest:** the only work I found applying CLR to linguistic frequency data
is **arXiv:2607.15238**, "Language Identification via Compositional Data Analysis: A
Linear-Time Classifier Based on Log-Ratio Geometry" (Pogăcean & Avram, cs.CL, v1 16 Jul 2026,
CC BY 4.0, DataCite DOI 10.48550/arXiv.2607.15238 "pending registration"). It is an
**unrefereed preprint, v1 only, no journal ref**, and it uses **character unigrams and
bigrams** — which ARE a strict partition, unlike our features. So it does not license
applying CDA to our vector. Prior project notes cite this arXiv ID for the claim
"Euclidean distances correspond to Aitchison distances"; that claim is true but is properly
sourced to Aitchison/Egozcue, not to an unrefereed preprint. **Recommend downgrading that
citation.**

---

## 6. ZERO HANDLING — verified formulas

Log-ratio transforms fail on zeros: `log(0) = -inf`. I reproduced the failure — CLR on
closed Poisson counts with a rare category returned `nan` and made covariance rank
computation crash outright (`/tmp/delta_check.py`). With `lambda = 2` for the rarest
category, **13.2% of rows contained at least one zero**. Our low-base-rate categories will
be zero far more often than that at short lengths.

### Primary sources (DOIs verified)

- **Martín-Fernández, Barceló-Vidal & Pawlowsky-Glahn 2003**, "Dealing with Zeros and
  Missing Values in Compositional Data Sets Using Nonparametric Imputation",
  DOI **10.1023/a:1023866030544**, *Mathematical Geology* 35:253–278. (Multiplicative
  replacement.) Closed access.
- **Martín-Fernández, Hron, Templ, Filzmoser, Palarea-Albaladejo 2015**,
  "Bayesian-multiplicative treatment of count zeros in compositional data sets",
  DOI **10.1177/1471082x14535524**, *Statistical Modelling* 15(2):134–158. Closed access.
- Reference implementation: **`zCompositions`** (CRAN 1.6.2, published 2026-06-23,
  **GPL-2 | GPL-3**), authors Palarea-Albaladejo & Martín-Fernández — i.e. the paper
  authors. Companion paper: Palarea-Albaladejo & Martín-Fernández 2015,
  *Chemometrics and Intelligent Laboratory Systems* 143:85–96.

### The methods, from the reference implementation [SOURCE: `zCompositions/R/cmultRepl.R`]

Zero counts are imputed under a Bayesian paradigm by posterior estimates of multinomial
probabilities with a **Dirichlet prior**, parameterised by `t` (prior estimates of the
multinomial probabilities) and `s` (prior *strength*). The replacement value is:
```
repl = t * ( s / (n + s) )          # n = row total (number of trials)
```
with `s` set by method (exact source lines):
```r
s <- switch(method,
            GBM = 1/apply(t, 1, function(x) exp(mean(log(x)))),  # geometric Bayesian mult.
            SQ  = sqrt(n),                                        # square-root BM
            BL  = D,                                              # Bayes-Laplace BM
            user = s)
```
`GBM` (default) uses the reciprocal of the geometric mean of `t`; `BL` uses the number of
parts `D`; `SQ` uses `sqrt(n)`. `t` defaults to a leave-one-out column-sum estimate.
GBM errors out when a column has < 2 positive values.

`CZM` (count zero multiplicative) is the simple non-Bayesian option:
```r
repl <- frac * matrix(1, ncol=D, nrow=N) * (threshold / n)
```
with documented defaults **`frac = 0.65`, `threshold = 0.5`** — "so the upper limit for a
multinomial probability turns out to be 0.5/n" and "the imputed proportion is 65% of the
upper limit".

**The multiplicative part** (what makes it compositionally coherent): after inserting
replacement values, the observed parts are scaled down so the row still closes to 1 —
non-zero parts are multiplied by `(1 - sum(imputed))`, preserving all ratios among observed
parts. There is also a guard: if an imputed proportion exceeds the smallest observed
probability for that part, it is reset to `frac * min(c/n)` for that part
(`adjust = TRUE` default).

I implemented CZM and verified it: rows close to 1 (max deviation 2.2e-16), no zeros remain,
and CLR then computes cleanly (`/tmp/coda_check.py`).

**Recommendation.** Use **CZM** (`frac=0.65`, `threshold=0.5`) — it is deterministic, needs
only the row total, has no estimation step that could fail on a small corpus, and is
documented in the reference implementation. GBM is defensible for corpus-level work where
many documents are available, but it estimates `t` from the collection, which makes the
score for one document depend on the rest of the batch — **a determinism hazard for us**:
the same asset would score differently in different batches. Prefer CZM for that reason.
Note `zCompositions` itself is **GPL** — do not vendor its code into a non-GPL product;
reimplement the (published, short) formula. Python route: `scikit-bio` (BSD-3-Clause,
verified) and `composition-stats` (BSD-3-Clause, verified) provide CLR/ILR.

**Hard caveat.** Zero replacement is imputation. At 336–654 words our rare categories are
zero because of *quantization*, not because the true rate is small-but-positive. Imputing
`0.65 * 0.5/n` and then taking logs manufactures precision that is not in the data. Any
log-ratio feature should carry the same length gates as its inputs — and arguably a
stricter one, since ratios amplify noise in the denominator.

---

## 7. SIGNIFICANCE TESTING WITH A PROPER NULL

### 7.1 The recommended procedure: General Imposters (GI)

This is the best-founded answer in the literature to "are these two profiles significantly
different", and it is the right shape for our problem because it returns a **proportion with
a built-in null**, not a bare distance.

Sources: **Koppel & Winter 2013**, "Determining if two documents are written by the same
author", DOI 10.1002/asi.22954, *JASIST* (origin). Full algorithm description obtained from
**Kestemont, Stover, Koppel et al. 2016**, DOI 10.1016/j.eswa.2016.06.029 (full text via
pure.knaw.nl).

[SOURCE, their description] The intuition is "not to assess whether two documents are simply
similar in writing style, given a static feature vocabulary, but rather ... whether two
documents are **significantly more similar to one another than other documents**, across a
variety of stochastically impaired feature spaces, and compared to random selections of
so-called distractor authors" ('imposters').

Algorithm [SOURCE]: let `x` be the unknown document, `T = {t_1 … t_n}` the target author's
documents, `I` a set of distractor/imposter documents. For `k` iterations:
1. randomly sample a subset of the available **features**;
2. randomly sample a subset of imposters from `I` as `I'`;
3. determine whether `x` is closer to any document in `T` than to any in `I'`, in that
   impaired feature space under the chosen distance.

The score is the **proportion of iterations in which `x` was closer to an item in `T` than
in `I'`** — a "second-order" metric automatically in [0,1], higher = more confident.

**Note:** the paper states `k` iterations and "a random subset" without committing to
numeric values for `k` or the sampling fraction in the text I extracted.
**[UNVERIFIED]** for the specific defaults — those live in their Algorithm 1 in the
supplementary information, which I did not retrieve. Do not hard-code "100 iterations, 50%
of features" as though sourced.

Two implementation choices they made that matter for us [SOURCE]: they sampled **author
profiles (mean centroids)** rather than individual documents from the imposter pool; and
they drew imposters from known documents *within* the problem set, noting that web-crawled
imposters "yield results that might be difficult to reproduce exactly" — a determinism
argument that aligns exactly with our constraints. There is also a contamination risk: an
imposter document actually written by the target author "would compromise the proper working"
of the method.

Result [SOURCE]: GI ("O2") "consistently (in most cases significantly) outperforms" the
direct first-order distance method ("O1"), and "the bootstrapping greatly reduces the
variation between the different metric-VSM combinations" — i.e. GI makes the choice of
distance metric much less critical. That robustness is itself a strong argument for adopting
it: it de-risks our metric choice.

**The distance used inside GI — minmax / Ruzicka** [SOURCE, their eq. 2], attributed to
Koppel & Winter 2014 and originally Ružička (1958):
```
minmax(a, b) = SUM_i min(a_i, b_i) / SUM_i max(a_i, b_i)
```
converted to a distance as `1 - minmax(a, b)`. Also known as the "Jaccardized Czekanowski
index" (Schubert & Telcs 2014). Note it operates on **raw non-negative** vectors, not
z-scores — so it needs no reference-corpus mean/sd, unlike Delta. That makes it usable in
situations where Delta's corpus-relative standardisation is unavailable.

### 7.2 Permutation testing

Verified source: **Ernst 2004**, "Permutation Methods: A Basis for Exact Inference",
DOI 10.1214/088342304000000396, *Statistical Science*.

For "do brand A and brand B differ in style", the correct null is **exchangeability of
documents between the two brands**:
1. compute the observed statistic (e.g. Aitchison or Mahalanobis distance between the two
   brand centroids);
2. pool all documents, randomly relabel into groups of the original sizes, recompute;
3. repeat `B` times; p-value = (1 + #{permuted >= observed}) / (B + 1).

**Permute whole documents, never tokens.** Token-level shuffling destroys within-document
dependence and yields an anticonservative p-value. This is the standard clustered-data
caution [INFERENCE, standard practice — not from a source I opened for this specific point].

Related verified sources for the parametric route (I recommend against them for us, but they
are the named alternatives): Hotelling 1931, "The Generalization of Student's Ratio",
DOI 10.1214/aoms/1177732979, *Annals of Mathematical Statistics* 2:360–378 (the `T^2` test —
requires `n > p` and multivariate normality, both doubtful here); Chen & Qin 2010, "A
two-sample test for high-dimensional data with applications to gene-set testing",
DOI 10.1214/09-aos716, *Annals of Statistics* 38 (the high-dimensional replacement, valid
when `p > n`).

### 7.3 Bootstrap for the within-brand reference band

[INFERENCE, standard bootstrap logic; no stylometry-specific source found — see §4.3]
To report "this asset is unusual for this brand": bootstrap-resample the brand's documents,
recompute the centroid, and compute each held-out document's distance to it. The resulting
distribution of within-brand distances is the reference band; an asset's percentile in that
band is far more interpretable and honest than a raw distance. This is the reporting form I
recommend — a percentile against the brand's own spread, not an absolute number.

Complementary and *sourced*: the `stylo` bootstrap-consensus-tree idea of perturbing the
**feature set** (frequency bands) rather than the documents, and keeping only conclusions
stable across >=50% of runs [SOURCE: Eder et al. 2016, DOI 10.32614/rj-2016-007]. Doing both
(resample documents AND perturb features) covers the two distinct uncertainty sources.

---

## 8. LICENCE STATUS — checked, not assumed

| Asset | Licence | How verified | Usable? |
|---|---|---|---|
| Delta formulas | mathematical facts, not copyrightable | — | **Yes** — reimplement from published equations |
| `stylo` R package | **GPL (>= 3)** | CRAN page + `DESCRIPTION` in source tarball | **Do NOT vendor.** Read for reference semantics only; reimplement independently. Copyleft. |
| `zCompositions` R package | **GPL-2 \| GPL-3** | CRAN page + `DESCRIPTION` | **Do NOT vendor.** Formulas are published; reimplement. |
| `scikit-learn` | BSD-3-Clause | PyPI `license_expression` | Yes (LedoitWolf shrinkage) |
| `scipy` | BSD (OSI classifier) | PyPI classifiers | Yes |
| `numpy` | BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0 | PyPI `license_expression` | Yes |
| `scikit-bio` | BSD-3-Clause | PyPI `license_expression` | Yes (CLR/ILR) |
| `composition-stats` | BSD-3-Clause | PyPI classifier + `license` | Yes (CLR/ILR, lighter than scikit-bio) |
| Evert et al. 2017 (DSH) | bronze OA — publisher PDF, **no open licence** | OpenAlex `oa_status: bronze`, `license: None` | Cite, don't redistribute |
| Evert et al. 2015 (ACL W15-0709) | ACL Anthology | aclanthology.org | Freely readable; cite |
| Greenacre 2020 amalgamations | cc-by-nc-nd (OpenAlex) **vs** cc-by-sa (DOAJ) — **records disagree** | both APIs | Cite; **do not reuse text** until resolved |
| arXiv:2607.15238 | CC BY 4.0 | arXiv abs page | Reusable, but unrefereed preprint — weak authority |

No proposal here requires a licensed lexicon. Everything is computed from token counts,
closed-class lists we already have, or spaCy annotations.

---

## 9. WHAT I REJECTED, AND WHY

- **Quadratic Delta (Argamon) as our primary metric.** Empirically the *worst* and least
  robust of the three at high n_w [SOURCE: Evert et al. 2015], despite having the best
  theoretical motivation. Its one virtue — the chi-squared null — is unusable for us because
  it assumes independent Gaussian features, and our features are neither (effective
  dimensionality 6.75 of ~30 means severe dependence). Using a chi-squared p-value on
  dependent features would be badly anticonservative.
- **Eder's Delta.** The rank weights are a heuristic tied to a long MFW list (the whole point
  is demoting ranks 5,000+). With ~30 curated features there are no noisy tail ranks to
  demote, so the weighting has no work to do. No published evidence it beats Cosine Delta.
- **Raw Euclidean / raw TTR-style unweighted distance.** Wrong for correlated,
  scale-heterogeneous percentages (§4.1).
- **CLR + Mahalanobis.** Mathematically invalid — CLR covariance is singular by construction
  (verified: rank 5 of 6). Must use ILR if a covariance inverse is needed.
- **CDA on the full ~30-feature vector.** Category error: not a partition, nests, and mixes
  denominators (§5.4).
- **Hotelling's T^2.** Requires `n > p` and multivariate normality. Use permutation instead.
- **GBM zero replacement as default.** Batch-dependent (`t` estimated from the collection)
  → violates our determinism requirement. CZM instead.
- **A single scalar "brand voice distance".** The decomposition in §0 is strictly more
  informative and no harder to compute. A single number hides whether copy is off-voice
  in *kind* or merely in *degree* — and those call for different editorial fixes.

---

## 10. UNRESOLVED / FOLLOW-UP

1. **Argamon 2008 full text** — the Laplace/Gaussian ↔ Manhattan/Euclidean pairing is
   unverified. Paywalled; author's repository has no PDF.
2. **Egozcue et al. 2003 full text** — ILR formula typography unverified (403 from publisher
   and ResearchGate).
3. **Greenacre 2020 amalgamations full text** — bears directly on whether our *nested*
   categories can live inside a log-ratio framework. Elsevier captcha. Also: licence records
   conflict (cc-by-nc-nd vs cc-by-sa).
4. **GI defaults** — `k` and the feature-sampling fraction are in Kestemont et al.'s
   supplementary Algorithm 1, not retrieved.
5. **Rybicki & Eder 2011 optimal MFW ranges** — repository record is bibliographic-only.
6. **`n >= 10p` for Mahalanobis** — appears in our own prior notes as an unsourced inference;
   I could not find it published. Either source it or restate it as a house heuristic.
7. **Whether Delta on ~30 curated features behaves like Delta on 2,000 MFW.** This is an
   empirical question about OUR corpus and is the main validation gate before shipping any
   Delta-based number. Untested.

## Verification scripts

`/tmp/delta_check.py` (Delta identity, Eder weights, closure effect),
`/tmp/coda_check.py` (CZM replacement, CLR singularity, ILR full rank, Aitchison distance
invariance), `/tmp/sanity4.py` (cosine magnitude blindness). Not persisted to the repo; the
numeric results are reproduced inline above.
