# Statistical Methodology Upgrades for the Brand Voice Instrument

Research stream: `_expand-stats`. Date: 2026-08-05.
Scope: the seven statistical-methodology gaps in the brief. This file records verified primary
sources, verbatim quotes where load-bearing, licence checks performed by fetching, and explicit
`[UNKNOWN]` / `[INFERENCE]` tags.

Evidence tiers used throughout:
- **STATED** — the source says this, quoted or closely paraphrased, and I opened the source.
- **STATED (abstract only)** — I opened the publisher-supplied abstract, not the full text.
- **[INFERENCE]** — my reasoning applied to our instrument, not in any source.
- **[UNKNOWN]** — could not verify; do not ship a number for this.

Big picture up front: **six of the seven asks resolve to a defensible published procedure. One
(deriving dimensions empirically, §1) resolves to "you do not have the sample size, and the
literature says so explicitly" — which is itself the most valuable finding here, because it closes
a live gap (`_gaps-stats.md` A21) with a citation instead of an invented number.**

---

## 0. Executive summary table

| # | Ask | Verdict | Primary source |
|---|-----|---------|----------------|
| 1 | Derive dimensions by EFA | **REJECT for v1** — sample size arithmetic fails on published guidance | MacCallum et al. 1999 doi 10.1037/1082-989X.4.1.84; Fabrigar et al. 1999 doi 10.1037/1082-989X.4.3.272 |
| 1b | EFA not PCA, if ever run | ship-after-validation | Widaman 1993 doi 10.1207/s15327906mbr2803_1 |
| 1c | Parallel analysis not Kaiser | **ship-now** (as the rule, when EFA is eventually run) | Horn 1965 doi 10.1007/BF02289447; Fabrigar 1999 §"we know of no study of this rule that shows it to work well" |
| 2 | Hierarchical model, bounded rate | **ship-now: beta-binomial GLMM** | Harrison 2015 doi 10.7717/peerj.1114; Ferrari & Cribari-Neto 2004 doi 10.1080/0266476042000214501 |
| 3 | Reliability: omega/GLB + ICC + Spearman-Brown | **ship-now — highest value in this stream** | Revelle & Condon doi 10.1037/pas0000754 (CC-BY preprint doi 10.31234/osf.io/2y3w9); Koo & Li doi 10.1016/j.jcm.2016.02.012 |
| 4 | Effect size + test | **ship-now: Cliff's delta + permutation** | Cliff 1993 doi 10.1037/0033-2909.114.3.494; Ernst 2004 doi 10.1214/088342304000000396; Phipson & Smyth 2010 doi 10.2202/1544-6115.1585 |
| 5 | Hierarchical FDR on nested hypotheses | **ship-now: Meijer & Goeman DAG method** — Yekutieli does NOT apply | Meijer & Goeman 2015 doi 10.1002/bimj.201300253 |
| 6 | Drift detection | ship-after-validation: DLM + Bayesian monitoring | West & Harrison 1986 doi 10.1080/01621459.1986.10478331; Adams & MacKay doi 10.48550/arXiv.0710.3742 |
| 7 | 0-100 score calibration | **ship-now: percentile-of-reference, never normal-CDF** | See §7; grounded in our own measured skew |

---

## 1. DERIVING DIMENSIONS EMPIRICALLY

### 1.1 The sample-size question, answered with the primary source

`_gaps-stats.md` A21 recorded MacCallum, Widaman, Zhang & Hong (1999) as `[UNKNOWN]` because the
full text could not be retrieved. **It is now retrieved and read.**

- Citation: MacCallum, R. C., Widaman, K. F., Zhang, S., & Hong, S. (1999). "Sample size in factor
  analysis." *Psychological Methods*, 4(1), 84-99. **doi 10.1037/1082-989X.4.1.84**
- Retrieval path: the paper is `oa_status: closed` on OpenAlex and Unpaywall returns
  `is_oa: False`. I obtained it via the Internet Archive snapshot of a course page:
  `https://web.archive.org/web/2019/http://people.musc.edu/~elg26/teaching/psstats1.2006/maccallumetal.pdf`
  Local copy: `/tmp/maccallum1999.pdf`, text at `/tmp/mac1999.txt`.
- **Licence: NOT open. © 1999 American Psychological Association.** We may cite it, we may not
  redistribute it, and we must not vendor the PDF into the repo.

**The numeric guidance, VERBATIM from the Discussion (p. 96-97):**

> "When communalities are consistently high (probably all greater than .6), then that aspect of
> sampling that has a detrimental effect on model fit and precision of parameter estimates
> receives a low weight ... Good recovery of population factors can be achieved with samples that
> would traditionally be considered too small for factor analytic studies, even when N is well
> below 100."

> "With communalities in the range of .5, it is still not difficult to achieve good recovery of
> population factors, but one must have well-determined factors (not a large number of factors with
> only a few indicators each) and possibly a somewhat larger sample, in the range of 100 to 200."

> "When communalities are consistently low, with many or all under .5, but there is high
> overdetermination of factors (e.g., six or seven indicators per factor and a rather small number
> of factors), one can still achieve good recovery of population factors, but larger samples are
> required — probably well over 100. With low communalities, a small number of factors, and just
> three or four indicators for each factor, a much larger sample is needed — probably at least
> 300. Finally, under the worst conditions of low communalities and a larger number of weakly
> determined factors, any possibility of good recovery of population factors probably requires very
> large samples, well over 500."

Design of the simulation (STATED, Method section): p held constant at 20 variables; r = 3
(highly overdetermined) or 7 (weakly overdetermined); N ∈ {60, 100, 200, 400}; three communality
levels with mean communalities **.70 (high), .55 (wide), .35 (low)**; population matrices
generated by the Tucker, Koopman & Linn (1969) procedure. Congruence benchmark used:
**"Values of .92 or greater are considered to reflect good to excellent matching"** (attributed in
the paper to "L. Tucker, personal communication, 1987").

Also verbatim, the abstract's core claim, which is the sentence to quote in our methodology page:

> "A fundamental misconception about this issue is that the minimum sample size, or the minimum
> ratio of sample size to the number of variables, is invariant across studies."

**Corroborating second source with a cleaner numeric ladder** — Fabrigar, L. R., Wegener, D. T.,
MacCallum, R. C., & Strahan, E. J. (1999). "Evaluating the use of exploratory factor analysis in
psychological research." *Psychological Methods*, 4(3), 272-299. **doi 10.1037/1082-989X.4.3.272**
Retrieved via Internet Archive:
`https://web.archive.org/web/2018/http://www.statpower.net/Content/312/Handout/Fabrigar1999.pdf`
Licence: **NOT open. © 1999 APA.** Cite only.

VERBATIM from its Summary and Recommendations (p. 283):

> "Under good conditions (communalities of .70 or higher, four to five variables for each factor),
> a sample size of 100 might well be adequate (although it is always best to have larger sample
> sizes if possible). Under conditions of moderate communalities (e.g., .40 to .70) and moderate
> overdetermination of factors, a sample of 200 or more seems advisable. Finally, under poor
> conditions, no sample size may be sufficient to produce accurate estimates of the population
> parameters. However, it seems likely that a sample less than 400 will lead to distorted results."

### 1.2 What this means for us, arithmetically

**Critical point about what N is.** In factor analysis N = number of *observations*, and our
observation is a **document**, not a word. The features are document-level rates. So an EFA on our
~30 features needs N documents, all of them long enough (≥336 words minimum, and ≥654 for CDI, so
realistically ≥2,558 words if the closed-class rates are to be in the matrix at all — otherwise
those columns are noise and the communalities collapse).

`[INFERENCE]` Our situation maps to MacCallum's **worst quadrant**, for three reasons:
1. **Communalities are likely low-to-wide, not high.** We deliberately curated for
   non-redundancy. We rejected the Heylighen-Dewaele F-score at r=0.984 with CDI precisely to avoid
   redundant indicators. A feature set engineered for low intercorrelation is a feature set with
   low communalities. This is the trade-off nobody in the project has stated out loud: **the same
   property that makes our feature set good (independence) makes it bad for EFA.**
2. **Overdetermination is weak.** Several of our putative dimensions have 1-2 indicators
   (concreteness: 1; lexical diversity: 2; readability: correlated cluster). MacCallum: "just three
   or four indicators for each factor" already pushes you to N ≥ 300.
3. **The participation ratio is 6.75** (`00d-effective-dimensionality.md`), so r ≈ 6-7 on ~30
   variables. That is p:r ≈ 30:7, which is *closer to* MacCallum's weakly-overdetermined 20:7 arm
   than to the well-behaved 20:3 arm. And 20:7 with low communalities is the one cell where they
   say **"any possibility of good recovery ... probably requires very large samples, well over
   500."**

**So the required N is ≥ 300 documents and plausibly > 500 documents**, each ≥2,558 words, and
each drawn from a single register (see §1.5 below on why pooling registers is fatal). At 2,558
words × 500 documents = **~1.28 million words per register**. Our stated between-brand budget is
25,000 words per brand per channel. **We are two orders of magnitude short.**

**Verdict: REJECT EFA for v1.** This is not a "nice to have deferred", it is a documented
impossibility at our corpus scale, and MacCallum + Fabrigar are the citations that make refusing
it defensible rather than lazy. This closes `_gaps-stats.md` A21 in the negative, which is the
outcome A21 itself said would be useful ("A documented absence is also useful").

**Consequence for the shipped design:** `BRAND_VOICE_METRICS.md` §5.2 and `ARCHITECTURE` §7 offer
"or in the reduced factor space" as a permitted multiple-comparison correction. **That option must
be deleted**, because fitting the factor solution it presupposes is not licensed at our N. §5 below
supplies the replacement that does not need a factor solution. This is a `blocks-build`-grade
correction to a shipped document.

### 1.3 If we ever do run it: EFA, not PCA

- Citation: Widaman, K. F. (1993). "Common factor analysis versus principal component analysis:
  Differential bias in representing model parameters." *Multivariate Behavioral Research*, 28(3),
  263-311. **doi 10.1207/s15327906mbr2803_1**. OpenAlex `oa_status: closed`. **Licence: not open;
  cite only.** I read the publisher abstract, not the full text — tier: STATED (abstract only).

Two findings from the abstract that bear directly on us:
- "the difference between common factor and principal component pattern loadings is inversely
  related to **the number of indicators per factor**, not to the total number of observed variables
  in the analysis" — we have few indicators per factor, so the PCA bias would be at its worst for us.
- "one concomitant of overrepresentation of pattern loadings is an underrepresentation of
  intercorrelations among dimensions represented by principal component analysis" — PCA would make
  our dimensions look *more independent than they are*, which is exactly the error we are most
  exposed to and least able to detect.
- Conclusion quoted: "principal component analysis should not be used if a researcher wishes to
  obtain parameters reflecting latent constructs or factors."

Fabrigar et al. 1999 concur, VERBATIM: **"PCA should not be used as a substitute for EFA."**

`[INFERENCE]` Note the asymmetry this creates in our own documents: the 6.75 participation ratio in
`00d` was computed on a **PCA**, and that is fine, because the participation ratio is a claim about
variance concentration in the *observed* variable set, not a claim about latent structure. PCA is
the right tool for "how many independent directions of variance are there in this matrix" and the
wrong tool for "what are the latent constructs". We should say so explicitly so a reviewer does not
read Widaman and think we contradicted ourselves.

### 1.4 Extraction and rotation, if ever run

VERBATIM Fabrigar et al. 1999, Recommendation 3:
> "With respect to selecting one of the major methods of fitting the common factor model in EFA
> (i.e., principal factors, iterated principal factors, maximum likelihood), all three are
> reasonable approaches with certain advantages and disadvantages. Nonetheless, the wide range of
> fit indexes available for ML EFA provides some basis for preferring this approach. However,
> researchers should recognize that this procedure can produce misleading results when assumptions
> of multivariate normality are severely violated."

And the threshold, VERBATIM: **"If nonnormality is severe (e.g., skew > 2; kurtosis > 7; West,
Finch, & Curran, 1995), one of several remedies might be employed ... Alternatively, one might wish
to use a principal factors procedure."**

**This threshold is decisive for us and is the single most reusable number in §1.** Our own
`08-stats-and-scoring.md` §3.1-§3.2 documents that these rates are heavily skewed and
zero-inflated. So: **ML EFA is contraindicated; use iterated principal factors (principal axis) on
the reduced correlation matrix.** That also happens to be what the parallel-analysis
recommendation below assumes.

Rotation, VERBATIM Recommendation 5:
> "Given the advantages of oblique rotation over orthogonal rotation, we see little justification
> for using orthogonal rotation as a general approach to achieving solutions with simple structure
> (Gorsuch, 1983). Instead, it is most sensible to first examine the solutions produced by one or
> more of the common methods of oblique rotation (e.g., promax, orthoblique, or direct quartimin)."

So: **oblique (direct quartimin or promax), never varimax.** `[INFERENCE]` Oblique is also the only
honest choice given our structure, because `all_punctuation_rate` literally contains
`exclamation_rate`; forcing orthogonality would be asserting a zero correlation we know is false by
construction.

### 1.5 One more constraint nobody has flagged: registers must not be pooled

`[INFERENCE]`, but built on a number we already own. `verify-topic-confound.md` reports register
η² = 0.626 for the Analytic-equivalent construct, and `00d`'s 6.75 participation ratio is computed
**between registers** and is flagged in our own notes as therefore not substitutable for a
within-register figure. If we pooled channels into one EFA, the first factor extracted would be
"which channel is this", not "what is this brand's voice". Any EFA must be **within channel**,
which multiplies the already-impossible N requirement by the number of channels.

### 1.6 Number of factors: parallel analysis, and WHY not Kaiser

- Primary: Horn, J. L. (1965). "A rationale and test for the number of factors in factor analysis."
  *Psychometrika*, 30(2), 179-185. **doi 10.1007/BF02289447**. Crossref lists licence
  `https://www.cambridge.org/core/terms` — **not open; cite only.**
- The Kaiser-criterion indictment, VERBATIM from Fabrigar et al. 1999 (p. 278-279), and this is the
  sentence to quote because it is unusually blunt for a methods review:

> "in numerous studies involving both principal components and common factors, this procedure has
> been demonstrated to lead to substantial overfactoring and occasionally to underfactoring
> (Cattell & Jaspers, 1967; Cattell & Vogelmann, 1977; Hakstian, Rogers, & Cattell, 1982; Linn,
> 1968; Tucker et al., 1969; Zwick & Velicer, 1982, 1986). **In fact, we know of no study of this
> rule that shows it to work well.**"

And the logical objection, VERBATIM: "it is not really meaningful to claim that a common factor
with an eigenvalue of 1.01 is a 'major' factor whereas a common factor with an eigenvalue of 0.99
is not."

`[INFERENCE]` — the deeper reason, which the brief asked me to verify: the eigenvalue>1 rule is a
statement about *reliability of a component in the population* (Kaiser's original argument was that
a component with eigenvalue <1 has less variance than a single standardised variable and so cannot
be reliable). It is **not** a sampling distribution. It has no null model, so it cannot account for
the fact that in a finite sample from a population with r factors, eigenvalues r+1, r+2, ... are
still > 1 by chance. Parallel analysis supplies exactly that missing null: it compares observed
eigenvalues against the distribution of eigenvalues from random data of the *same N and same p*.
That is why it works and Kaiser does not.

Fabrigar's own recommendation, VERBATIM: "In the use of principal factors methods, we recommend the
scree test and parallel analysis using eigenvalues from **the reduced correlation matrix**." Note
"reduced" — parallel analysis on the reduced (communality-in-diagonal) matrix, not the unreduced
one, when the goal is common factors.

**Modern head-to-head evidence** (Auerswald, M., & Moshagen, M. (2019), "How to determine the number
of factors to retain in exploratory factor analysis: A comparison of extraction methods under
realistic conditions", *Psychological Methods*, 24(4), 468-491, **doi 10.1037/met0000200**;
OpenAlex `oa_status: closed`, **licence not open, cite only**; tier: STATED (abstract only)):

> "No single extraction criterion performed best for every factor model. In unidimensional and
> orthogonal models, traditional PA, EKC, and Hull consistently displayed high hit rates even in
> small samples. Models with correlated factors were more challenging, where CD and SMT
> outperformed other methods, especially for shorter scales. ... We suggest researchers use a
> combination of SMT and either Hull, the EKC, or traditional PA, because the number of factors was
> almost always correctly retrieved if those methods converged. ... However, disagreement also
> suggests that factors will be harder to detect, **increasing sample size requirements to N ≥
> 500**."

That N ≥ 500 independently corroborates §1.2's conclusion from a completely different literature
(factor-retention rather than factor-recovery). Two independent lines reaching ≥500 is strong.

Also verified, for completeness: Braeken, J., & van Assen, M. A. L. M. (2017). "An empirical Kaiser
criterion." *Psychological Methods*, 22(3), 450-466. **doi 10.1037/met0000074**. OpenAlex
`oa_status: hybrid`, OA copy at
`https://research.tilburguniversity.edu/files/19950582/An_empirical_Kaiser_criterion.pdf`.
**Licence check performed by fetching the record page: no Creative Commons licence is displayed;
the repository page shows only "All rights reserved" boilerplate. Treat as: readable, not
redistributable.** Its abstract calls parallel analysis "the current gold standard" and reports the
EKC "performs as well as parallel analysis in typical research settings with uncorrelated scales,
but much better when scales are both correlated and short" — relevant if we ever have few, short
indicator sets, which we do. Tier: STATED (abstract only).

Implementation licences (verified by fetching):
- R `psych` 2.6.5 — **GPL (>= 2)** (crandb). Has `fa.parallel`.
- Python `factor-analyzer` 0.5.1 — PyPI `license` field is empty, but the GitHub `LICENSE` at
  `EducationalTestingService/factor_analyzer` is **GNU GPL v2**. Fetched and confirmed. **GPL-2 is a
  copyleft licence — if we cannot accept copyleft in the scoring path, this is disqualifying.**
  Since we are not running EFA in v1 anyway, this is moot for now, but flag it.
- Python `scikit-learn` 1.9.0 — `license_expression: BSD-3-Clause` (PyPI). Clean. Has
  `FactorAnalysis`, but no parallel analysis; we would implement Horn's procedure ourselves (it is
  ~15 lines: simulate `n_iter` random matrices of shape (N, p), eigendecompose, take the 95th
  percentile of each ordered eigenvalue, retain observed > simulated).
- Python `statsmodels` 0.14.6 — BSD (PyPI classifier `License :: OSI Approved :: BSD License`).
  Clean.
- Python `pingouin` 0.6.1 — **GPL-3** (confirmed by fetching the GitHub LICENSE). Copyleft. Avoid in
  the shipped path; fine for one-off analysis notebooks.

---

## 2. HIERARCHICAL / MULTILEVEL MODELS FOR A BOUNDED RATE

### 2.1 The right family: beta-binomial, and the source that settles it

Our outcome is `count of category tokens / total tokens`. **That is a proportion with a known
denominator, i.e. binomial-shaped, not a continuous proportion on (0,1).** This distinction decides
the family, and it is the thing most easily got wrong.

- **If the denominator is known and integer (our case): beta-binomial.**
- If the outcome were a continuous proportion with no natural denominator: beta regression.

Primary source for beta regression, for completeness: Ferrari, S., & Cribari-Neto, F. (2004). "Beta
regression for modelling rates and proportions." *Journal of Applied Statistics*, 31(7), 799-815.
**doi 10.1080/0266476042000214501**. Licence: not open; cite only.
And Smithson, M., & Verkuilen, J. (2006). "A better lemon squeezer? Maximum-likelihood regression
with beta-distributed dependent variables." *Psychological Methods*, 11(1), 54-71.
**doi 10.1037/1082-989X.11.1.54**. OpenAlex `oa_status: closed`; licence not open; cite only.
Tier: STATED (abstract only) — read for the framing, which is directly on point for us:

> "Uncorrectable skew and heteroscedasticity are among the 'lemons' of psychological data, yet many
> important variables naturally exhibit these properties. For scales with a lower and upper bound, a
> suitable candidate for models is the beta distribution ... The location sub-model link function is
> the logit and thereby analogous to logistic regression, whereas the dispersion sub-model is log
> linear."

The dispersion sub-model matters to us: it lets **precision vary with document length**, which is
the statistical expression of our own quantization-floor argument. That is elegant and worth having.

**The decisive comparison source** — Harrison, X. A. (2015). "A comparison of observation-level
random effect and Beta-Binomial models for modelling overdispersion in Binomial data in ecology and
evolution." *PeerJ*, 3:e1114. **doi 10.7717/peerj.1114**.
**Licence VERIFIED OPEN: OpenAlex reports `license: cc-by` on the publisher location. CC-BY.**
Tier: STATED (abstract only; the abstract is unusually complete and carries the findings).

VERBATIM findings, all three of which change our design:

> "Simulation results revealed that the efficacy of OLRE depends on the process that generated the
> overdispersion; OLRE **failed to cope with overdispersion generated from a Beta-Binomial mixture
> model, leading to biased slope and intercept estimates**, but performed well for overdispersion
> generated by adding random noise to the linear predictor."

> "**Beta-Binomial models performed well across all contexts**, but showed a tendency to
> underestimate effect sizes when modelling non-Beta-Binomial data."

> "Finally, **both OLRE and Beta-Binomial models performed poorly when models contained <5 levels of
> the random intercept term, especially for estimating variance components, and this effect appeared
> independent of total sample size.**"

**That third quote is the most operationally important sentence in this entire research stream.**
It closes `_gaps-stats.md` A5 (what to do at 1-5 documents) with a citation, and it does so in the
"refuse" direction: with fewer than 5 levels of a random effect, the variance components — which are
exactly what we need for §3's ICC and Spearman-Brown — are unreliable **regardless of total word
count**. So a brand with 4 very long blog posts cannot have its variance components estimated, no
matter how long the posts are. This is the principled version of `verify-min-text.md` §7's
observation that "document count, not word count, is the binding constraint", and now it has a
source.

Note also the diagnostic Harrison recommends, which is cheap and we should adopt: fit both the
beta-binomial and the OLRE version and **compare the effect sizes; disagreement is the signal that
OLRE is failing.** Free robustness check.

**Rejected: logit-normal.** `[INFERENCE]` A logit-normal on the observed proportion requires
`p ∈ (0,1)` strictly, so every zero (and there are many — our data is zero-inflated) needs an
ad-hoc offset. Smithson & Verkuilen's own remedy for boundary values is a squeeze transform, which
introduces an arbitrary constant into a *frozen, deterministic* instrument. The beta-binomial has no
boundary problem at all: a count of 0 out of n is a perfectly ordinary observation. **For a
zero-inflated bounded rate with a known denominator, beta-binomial dominates logit-normal on this
one point alone.**

**If the zeros are structural rather than sampling zeros**, the escalation is zero-inflated beta:
Ospina, R., & Ferrari, S. L. P. (2010/2012). "Inflated beta distributions," *Statistical Papers*,
51(1), 111-126, **doi 10.1007/s00362-008-0125-4**; and "A general class of zero-or-one inflated beta
regression models," *Computational Statistics & Data Analysis*, 56(6), 1609-1623, **doi
10.1016/j.csda.2011.10.005**. Licences: not open; cite only. `[INFERENCE]` I do **not** recommend
these for v1: a structural zero would mean "this brand never uses exclamation marks by policy",
which is substantively interesting but statistically indistinguishable from a sampling zero at our
document counts. Adding a second mixture component we cannot identify is worse than not adding it.

### 2.2 The model specification

For feature *j*, document *d*, in channel *c*, brand *b*:

```
y_jdcb  ~ BetaBinomial(n_dcb, mu_jdcb, phi_j)
logit(mu_jdcb) = beta_0j + u_bj + v_cj + w_(bc)j
u_bj    ~ Normal(0, sigma2_brand_j)        # brand random intercept
v_cj    ~ Normal(0, sigma2_channel_j)      # channel random intercept
w_(bc)j ~ Normal(0, sigma2_brandXchannel_j)# brand-within-channel interaction
```

where `y_jdcb` = token count in category j, `n_dcb` = document token total, `phi_j` = the
dispersion/precision parameter for feature j.

`[INFERENCE]` Three notes on the specification, each a decision someone will otherwise get wrong:

1. **Channel must be a random effect, not fixed, only if we intend to generalise to unseen
   channels.** We do not — the channel set (web, email, social, ...) is a fixed, enumerable design
   facet. So the defensible specification is **channel FIXED, brand RANDOM, brand×channel
   RANDOM**. Harrison's <5-levels warning bites hard here: with 4-6 channels, channel as a random
   effect would have its variance component estimated unreliably. Making it fixed sidesteps that
   entirely. This is a real correction to the naive "nest everything" instinct.
2. **Fit one model per feature, not one multivariate model.** A multivariate (correlated random
   effects) version would be more elegant and would let us borrow strength across features. It also
   needs to estimate a ~30×30 random-effect covariance matrix, which at realistic brand counts
   (tens) is hopeless — the same sample-size wall as §1. Per-feature models with a shared random-
   effect structure are the honest choice.
3. **`phi_j` is per-feature, not global.** Overdispersion differs wildly across features (function
   words are bursty; punctuation less so). One global dispersion would mis-state the intervals of
   most features.

### 2.3 What this buys over per-document scoring — the actual payoff

**Partial pooling / shrinkage.** The brand-level estimate for brand b is not the raw mean of its
documents; it is a precision-weighted compromise between that mean and the grand mean, with the
weight determined by how much information brand b actually contains. The classical shrinkage weight
is

```
lambda_b = sigma2_brand / (sigma2_brand + sigma2_within / k_b)
mu_hat_b = lambda_b * ybar_b + (1 - lambda_b) * mu_grand
```

which is the same algebra as the Spearman-Brown/ICC machinery in §3 — **and that is the point: the
shrinkage factor lambda_b IS the reliability of brand b's mean.** One quantity, two uses. That
coherence is the strongest argument for adopting the hierarchical model: it makes §2 and §3 the same
model rather than two bolted-on procedures.

Concretely, what we get that per-document scoring cannot give:
- A **12-word CTA gets shrunk almost entirely to the brand prior** instead of producing a wild
  point estimate or being refused outright. This is a genuinely better answer to the short-text
  problem than the current "refuse below 336 words": refuse *the document-level claim*, but still
  let the document contribute its (small) share of evidence to the brand estimate. `[INFERENCE]`
- **Variance decomposition**: how much of the variation in this feature is between brands, versus
  between channels, versus between documents within a brand-channel? That is the number that tells
  us whether a feature discriminates brands at all. A feature whose between-brand variance component
  is ~0 is a feature we should stop shipping, no matter how well-cited it is. **This is a feature-
  pruning criterion we currently do not have, and it is arguably the most valuable single output of
  the whole hierarchical model.**
- **Correct standard errors.** Treating documents as independent when they are nested inflates
  effective n and produces anticonservative intervals. `08` §3.4's coverage figures (0.759 at n=10)
  are symptoms of this.

### 2.4 Implementation, with licences verified

- R `glmmTMB` 1.1.14 — **AGPL-3** (crandb). AGPL is aggressive copyleft. **Flag: do not embed in a
  hosted product without legal review.**
- R `brms` 2.23.0 — **GPL-2** (crandb). Copyleft.
- R `betareg` 3.2-5 — **GPL-2 | GPL-3** (crandb). Copyleft.
- Python `statsmodels` 0.14.6 — **BSD** (PyPI classifier). Clean. Has
  `statsmodels.othermod.betareg.BetaModel` for beta regression. `[UNKNOWN]` whether statsmodels
  ships a beta-binomial *mixed* model — I did not verify this, and statsmodels is not installed in
  this project's venv (checked: `ModuleNotFoundError: No module named 'statsmodels'`). Assume it
  does not and that a mixed beta-binomial needs PyMC or NumPyro.
- Python `pymc` 6.2.0 — **Apache-2.0** (PyPI classifier). Clean, permissive. `BetaBinomial` is a
  built-in distribution.
- Python `numpyro` 0.21.0 — **Apache-2.0** (PyPI classifier). Clean.
- Python `arviz` 1.2.0 — **Apache-2.0** (PyPI classifier). Clean.

**Recommended stack: PyMC (Apache-2.0) or NumPyro (Apache-2.0).** Both are permissive and avoid the
entire R copyleft cluster.

**Determinism caveat, and it is a real one.** MCMC is not deterministic unless the seed is pinned
AND the library version, the BLAS, and the thread count are pinned. Our constraint 7 says the
instrument is frozen and version-recorded. `[INFERENCE]` **Recommendation: the hierarchical model
belongs in the CALIBRATION path (build time), not the SCORING path.** Fit it once per release, on a
frozen reference corpus, and freeze the resulting variance components (`sigma2_brand`,
`sigma2_within`, `phi_j`) as **constants in the released instrument**. Scoring then applies the
frozen shrinkage formula, which is a closed-form arithmetic expression and therefore perfectly
deterministic. This resolves the determinism tension cleanly and is the single most important
architectural point in §2.

---

## 3. RELIABILITY DONE PROPERLY

This is the highest-value section. It converts "how much text do we need" into "how many documents
for reliability 0.8", which is the brief's own framing and is correct.

### 3.1 Why alpha is criticised, with the primary sources

- Sijtsma, K. (2009). "On the use, the misuse, and the very limited usefulness of Cronbach's alpha."
  *Psychometrika*, 74(1), 107-120. **doi 10.1007/s11336-008-9101-0**. Licence: Crossref shows
  `https://www.cambridge.org/core/terms` — not open; cite only.
- Revelle, W., & Zinbarg, R. E. (2009). "Coefficients alpha, beta, omega, and the glb: Comments on
  Sijtsma." *Psychometrika*, 74(1), 145-154. **doi 10.1007/s11336-008-9102-z**. Licence:
  Cambridge core terms — not open; cite only.
- Sijtsma, K., & Pfadt, J. M. (2021). "Part II: On the use, the misuse, and the very limited
  usefulness of Cronbach's alpha: Discussing lower bounds and correlated errors." *Psychometrika*,
  86(4), 843-860. **doi 10.1007/s11336-021-09789-8**.

**The tau-equivalence point, stated precisely.** Alpha equals the reliability only if the items are
*essentially tau-equivalent* — every item loads equally on the single common factor (equal true-score
variances, up to an additive constant). If loadings are unequal (the *congeneric* case, which is
almost always reality), alpha is a **lower bound** and underestimates. If there are correlated
errors or multidimensionality, alpha can **overestimate**. So the direction of alpha's error is not
even signed without knowing the structure — which is why "alpha = .14 for `article`" tells us
nothing usable.

Quantified, from an open-access source I fetched and read:
- Trizano-Hermosilla, I., & Alvarado, J. M. (2016). "Best alternatives to Cronbach's alpha
  reliability in realistic conditions: Congeneric and asymmetrical measurements." *Frontiers in
  Psychology*, 7:769. **doi 10.3389/fpsyg.2016.00769**. **Licence VERIFIED: the article page states
  it is open access under the Creative Commons Attribution License (CC BY), © 2016
  Trizano-Hermosilla and Alvarado.** Tier: STATED (fetched full page; note that the equations were
  images and did not render, so I do **not** have their formula text — see the `[UNKNOWN]` below).

Findings, as fetched:
- Violating tau-equivalence: "If the assumption of tau-equivalence is violated the true reliability
  value will be underestimated", with the reported bias ranging **"between 0.6 and 11.1%"**.
- With skew: alpha is "highly sensitive to asymmetrical items"; in their 6-item simulations both
  alpha and omega showed underestimation "which may reach bias > 13% for the alpha coefficient",
  with omega roughly 1-2% better.
- With multidimensionality/correlated errors, alpha's "application in such conditions may lead to
  reliability being heavily overestimated."
- Both GLB variants "present a positive bias under normality", with the bias-corrected GLBa showing
  about half the bias of GLB; larger samples shrink but do not remove it.
- **Their recommendation, by condition:** normal distributions → omega first, then alpha (both
  "avoid the overestimation problems presented by GLB"); low-to-moderate skew → **GLBa**; high
  proportion of asymmetrical items → **GLB**, with alpha and omega "not advisable, whatever the
  sample size".

`[INFERENCE]` **That last clause is the one that applies to us.** Our features are heavily skewed
and zero-inflated (documented in `08` §3.1-3.2). By Trizano-Hermosilla & Alvarado's own decision
rule, we are in the "high proportion of asymmetrical items" regime where **both alpha and omega are
not advisable** and GLB is preferred. So the naive upgrade path "replace alpha with omega" is
**not** the right answer for our data. That is a non-obvious finding and it contradicts the
conventional advice.

`[UNKNOWN]` I do not have verbatim formulas for omega or GLB from this paper — the equations are
images on the Frontiers page and did not render. Do not transcribe them from memory.

For omega, the formulas ARE available from an open source I fetched (see §3.2).

### 3.2 The open, quotable source for the formulas

- Revelle, W., & Condon, D. M. (2019). "Reliability from α to ω: A tutorial." *Psychological
  Assessment*, 31(12), 1395-1411. **doi 10.1037/pas0000754**.
- **The preprint is CC-BY and is the version to rely on:** doi **10.31234/osf.io/2y3w9**, Crossref
  licence `https://creativecommons.org/licenses/by/4.0/legalcode`. **VERIFIED CC-BY-4.0.**
  Downloaded from `https://osf.io/download/2y3w9/` (identical file also served at
  `https://personality-project.org/revelle/publications/rc.reliability.18.pdf`). Local:
  `/tmp/rev.pdf`, text `/tmp/rev.txt`. Tier: STATED (full text read).

Coefficient definitions present in the tutorial (equation numbers as printed): omega_total at
Eq. 22 and 24; omega_g (bifactor) at Eq. 23; omega_h is the Schmid-Leiman variant. The tutorial
notes at p.~1026 that the bifactor omega_g "produce[s] slightly larger estimates than the
Schmid-Leiman procedure (omega_h)". Also relevant, VERBATIM: "of the glb, λ4, ωt, λ6, α as n
increases to infinity is 1. ωh does not have this problem as it..." — i.e. **all of alpha, GLB,
lambda4, lambda6 and omega_total tend to 1 as test length grows, but omega_h does not.**
`[INFERENCE]` For us this is a warning: any of these coefficients can be inflated simply by adding
more indicators to a category, so a high reliability on a large hand-built category is not
impressive by itself.

**The Spearman-Brown prophecy formula, VERBATIM (Eq. 15), with its correct interpretation:**

> "With a bit of algebra, we can predict it using a formula developed by Spearman (1910) and Brown
> (1910):
>       r_xx = (2 * r_x1x2) / (1 + r_x1x2)     (15)
> It is important to note the correlation between the two parts (r_x1x2) is **not** the split half
> reliability, but is used to find the split half reliability (r_xx)"

Primary attribution verified in Crossref: Spearman, C. (1910). "Correlation calculated from faulty
data." *British Journal of Psychology*, 3(3), 271-295. **doi 10.1111/j.2044-8295.1910.tb00206.x**.
Licence: Wiley terms — not open. `[UNKNOWN]` I could not retrieve a Crossref record for Brown
(1910), "Some experimental results in the correlation of mental abilities" — the search returned
nothing. Cite Brown (1910) via Revelle & Condon's attribution, not as if I had verified it.

**The general k-length form.** Eq. 15 is the k=2 special case. The general Spearman-Brown formula is
standard and is the one we actually need:

```
R_k = (k * r_1) / (1 + (k - 1) * r_1)
```

where `r_1` is the reliability of a single unit and `R_k` the reliability of the mean of k units.
Inverted for planning:

```
k = R_target * (1 - r_1) / (r_1 * (1 - R_target))
```

`[INFERENCE]` on the mapping to our problem, but a well-founded one: Revelle & Condon state
explicitly that **"The effect of pooling judges is identical to the effect of pooling items and is
just the Spearman-Brown correction"**, and they print the ICC single-vs-k pairs (their Eqs. 25-27):

```
ICC1  = sigma2_p / (sigma2_p + sigma2_w)
ICC1k = sigma2_p / (sigma2_p + sigma2_w / k)
```

**Substituting "document" for "judge" and "brand" for "subject" gives exactly our quantity: ICC1 is
the reliability of a brand estimate from ONE document; ICC1k is the reliability of the brand mean
from k documents.** And `ICC1k` with `r_1 = ICC1` is algebraically identical to the Spearman-Brown
form above. The mapping is a substitution of labels, not a new statistical claim — which is why I am
comfortable marking it `[INFERENCE]` rather than `[UNKNOWN]`.

Koo & Li's ICC form catalogue independently corroborates the single-vs-mean-of-k distinction, and I
fetched it: Koo, T. K., & Li, M. Y. (2016). "A guideline of selecting and reporting intraclass
correlation coefficients for reliability research." *Journal of Chiropractic Medicine*, 15(2),
155-163. **doi 10.1016/j.jcm.2016.02.012**. **NOTE: there is an erratum — doi
10.1016/j.jcm.2017.10.001, *J Chiropr Med* 16(4):346 (2017). Cite both.** Licence: the PMC page
(PMC4913118) shows only "© 2016 National University of Health Sciences" with no CC licence; Crossref
shows the Elsevier TDM user licence. **Not open; cite only, do not reproduce their tables.**
Its ICC bands, VERBATIM: "values less than 0.5 are indicative of poor reliability, values between
0.5 and 0.75 indicate moderate reliability," and "values between 0.75 and 0.9 indicate good
reliability, and values greater than 0.90 indicate excellent reliability." Also VERBATIM and
important: **"there are no standard values for acceptable reliability using ICC"** — so these bands
are conventions, not thresholds, and the paper's own advice is to **grade the confidence interval,
not the point estimate.** That directly supports `08` §6.3's carve-out instinct but replaces the
invented .90/.80/.70 tiers with a sourced set.
Also VERBATIM: "Generally speaking, ICC of the 'mean of k raters' type is larger than the
corresponding 'single rater' type" — trivially true but worth quoting because it is the sentence
that licenses reporting the *brand-mean* reliability rather than the *document* reliability.

Foundational ICC citations, verified in Crossref: Shrout, P. E., & Fleiss, J. L. (1979).
"Intraclass correlations: uses in assessing rater reliability." *Psychological Bulletin*, 86(2),
420-428. **doi 10.1037/0033-2909.86.2.420**. McGraw, K. O., & Wong, S. P. (1996). "Forming
inferences about some intraclass correlation coefficients." *Psychological Methods*, 1(1), 30-46.
**doi 10.1037/1082-989X.1.1.30** (with correction **doi 10.1037/1082-989X.1.4.390**). Both closed;
cite only.

For non-Gaussian outcomes specifically, which is our case: Nakagawa, S., & Schielzeth, H. (2010).
"Repeatability for Gaussian and non-Gaussian data: a practical guide for biologists." *Biological
Reviews*, 85(4), 935-956. **doi 10.1111/j.1469-185X.2010.00141.x**. **Licence: Wiley, not open — I
attempted to fetch and received HTTP 402 Payment Required, so this is cited from Crossref metadata
only.** `[UNKNOWN]` — I did NOT read this paper. Do not attribute any formula to it. It is the right
place to look for the binomial-GLMM repeatability formula (the ICC on the latent logit scale needs a
distribution-specific variance term, which is the whole subject of that paper) but someone must open
it before we ship anything citing it. Implementation: R `rptR` (Stoffel, Nakagawa & Schielzeth 2017,
**doi 10.1111/2041-210X.12797**); `[UNKNOWN]` rptR's licence — crandb lookup returned no License
field for the CRAN mirror record I queried.

### 3.3 The deliverable: the document-count table

**Computed here, from the Spearman-Brown inversion above.** This is arithmetic on a published
formula, not a new empirical claim. Script logic:
`k = R*(1-icc) / (icc*(1-R))`.

Documents needed to reach a target reliability of the BRAND MEAN, as a function of the
single-document ICC:

| single-doc ICC | k for R=0.80 | k for R=0.90 |
|---|---|---|
| 0.05 | 76 | 171 (extrapolated by same formula) |
| 0.10 | 36 | 81 |
| 0.15 | 23 | 51 |
| 0.20 | 16 | 36 |
| 0.25 | 12 | 27 |
| 0.30 | 9 | 21 |
| 0.40 | 6 | 14 |
| 0.50 | 4 | 9 |

And read the other way — what ICC a given document count *presupposes*:

| k documents | ICC needed for R=0.80 | ICC needed for R=0.90 |
|---|---|---|
| 5 | 0.444 | 0.643 |
| 10 | 0.286 | 0.474 |
| 25 | **0.138** | 0.265 |
| 50 | 0.074 | 0.153 |

**This retro-justifies the ≥25-document gate, and tells us exactly what to measure to defend it.**
`_gaps-stats.md` A6 flagged that "25 is not derived from any ICC — it is both unsourced and
unenforced". Now we can say precisely: **the ≥25-document gate is equivalent to assuming a
single-document ICC of at least 0.138 for the feature in question.** That is a falsifiable,
measurable claim. Measure the ICC per feature on our own corpus (which we can do — it needs ≥5
brands with ≥5 documents each, per Harrison's floor), and then either the gate is justified or the
gate needs to be per-feature.

`[INFERENCE]` The strong recommendation that follows: **the document-count gate should be
per-feature, not global.** A feature with document-level ICC 0.40 is reliable at k=6; a feature with
ICC 0.08 needs ~46 documents. Applying one number (25) to all ~30 features is guaranteed to be
simultaneously too strict for some and too lax for others. Reporting "this feature's brand mean has
reliability 0.83 from your 31 documents" is both more honest and more useful than "you cleared the
25-document gate".

### 3.4 What to actually ship

Three numbers per feature per brand-channel:
1. `ICC_1` — the single-document reliability (from the §2 variance components:
   `sigma2_brand / (sigma2_brand + sigma2_within)`).
2. `R_k` — the achieved reliability of the brand mean at the observed k, via Spearman-Brown.
3. `k_needed_80` — documents required for R = 0.80, via the inversion.

And the display rule: `[INFERENCE]` grade the **confidence interval** of `R_k` against Koo & Li's
bands, as Koo & Li themselves instruct, rather than the point estimate. Suppress or grey the feature
when the upper bound of `R_k`'s CI is below 0.5 ("poor" by their band).

**Non-redundancy of this whole section**: reliability is not a linguistic feature at all. It cannot
correlate with formality because it is not measured on the same kind of scale — it is a property of
the *estimate*, not of the *text*. Zero redundancy risk by construction.

---

## 4. EFFECT SIZES AND NON-PARAMETRIC TESTING

### 4.1 Effect size: Cliff's delta

- Cliff, N. (1993). "Dominance statistics: Ordinal analyses to answer ordinal questions."
  *Psychological Bulletin*, 114(3), 494-509. **doi 10.1037/0033-2909.114.3.494**. Licence: Crossref
  shows no licence; APA-published, **not open; cite only.** Tier: verified bibliographically; I did
  not obtain the full text.
- Cliff, N. (1996). "Answering ordinal questions with ordinal data using ordinal statistics."
  *Multivariate Behavioral Research*, 31(3), 331-350. **doi 10.1207/s15327906mbr3103_4**.
- Cliff, N. (1996/2014). *Ordinal Methods for Behavioral Data Analysis*. **doi
  10.4324/9781315806730**.
- Confidence intervals: Feng, D., & Cliff, N. (2004). "Monte Carlo evaluation of ordinal d with
  improved confidence interval." *Journal of Modern Applied Statistical Methods*, 3(2), 322-332.
  **doi 10.22237/jmasm/1099267560**.

Computation:
```
delta = ( #{(x_i, y_j) : x_i > y_j} - #{(x_i, y_j) : x_i < y_j} ) / (n_x * n_y)
```
Range [-1, +1]. It is `2*A - 1` where A is the Vargha-Delaney / probability-of-superiority statistic,
i.e. it is a linear rescaling of the common-language effect size, so **do not report both** — that
would be two names for one number, exactly the redundancy the brief warns about.

Why it fits our data (`[INFERENCE]`, but each point is mechanical):
- Invariant to any monotone transformation, so it is immune to the whole "which transform for a
  bounded skewed rate" argument. We do not have to justify a transform because the statistic does
  not depend on one.
- No distributional assumption, no variance homogeneity assumption.
- Handles ties explicitly (they contribute to neither count), which matters enormously for us
  because **zero-inflation means massive ties at zero**. Rank-based statistics that mishandle ties
  will be badly biased on our data; Cliff's delta will not.
- Defined and finite even when one group is entirely zeros.

Interpretive benchmarks: `[UNKNOWN]`. The widely-circulated |delta| thresholds (0.147 negligible /
0.33 small / 0.474 medium) are commonly attributed to Romano et al. (2006), a conference paper I
did **not** locate or verify. **Do not ship those thresholds.** They also appear to be a rescaling of
Cohen's d conventions, which are themselves arbitrary. Better: report delta with its CI and the
common-language gloss ("in 71% of pairwise comparisons, brand A's documents score higher").

**Rejected: Cohen's d on transformed data.** `[INFERENCE]` Two independent objections. (a) d on
logit- or arcsine-transformed rates is an effect size *in transformed units*, and there is no
defensible way to communicate "0.4 standard deviations on the logit scale" to a marketing audience.
(b) The transform has to handle zeros, reintroducing the arbitrary-constant problem from §2.1. There
is no upside over delta to compensate.

**Rejected as a separate feature: common-language effect size** (McGraw, K. O., & Wong, S. P.
(1992), "A common language effect size statistic", *Psychological Bulletin*, 111(2), 361-365, **doi
10.1037/0033-2909.111.2.361**). Not because it is bad — it is excellent for *reporting* — but
because it is `(delta+1)/2`. **Use it as the presentation layer for delta, not as an additional
statistic.** Note also that McGraw & Wong's original CL assumes normality; the nonparametric
version (Vargha-Delaney A) is the one to use, and it is delta rescaled.

### 4.2 Test: permutation

- Ernst, M. D. (2004). "Permutation methods: A basis for exact inference." *Statistical Science*,
  19(4), 676-685. **doi 10.1214/088342304000000396**. Institute of Mathematical Statistics.
  `[UNKNOWN]` licence — Crossref returned no licence field. IMS journals are frequently free-to-read
  via Project Euclid; **verify before quoting at length.** Tier: verified bibliographically only.
- Phipson, B., & Smyth, G. K. (2010). "Permutation p-values should never be zero: calculating exact
  p-values when permutations are randomly drawn." *Statistical Applications in Genetics and
  Molecular Biology*, 9(1), Article 39. **doi 10.2202/1544-6115.1585**. Licence `[UNKNOWN]` — De
  Gruyter, Crossref shows nothing.

`[INFERENCE]` The permutation p-value must use the **add-one** estimator, which is the entire point
of Phipson & Smyth's title:
```
p_hat = (1 + #{b : |T_b| >= |T_obs|}) / (1 + B)
```
Never `#{...}/B`, which can return exactly 0 and is a claim we cannot support. With B = 9,999 the
floor is 1e-4. Our existing notes already carry Hayes & Krippendorff's guidance that "little
additional precision is gained by setting the number of bootstrap samples larger than 10,000 or so",
which is consistent.

What to permute: **document labels**, not words. Permuting words would destroy the clustering that
§2 exists to model and would produce absurdly small p-values. `[INFERENCE]` And with fewer than ~5
documents per group the permutation distribution has fewer than C(10,5)=252 distinct values, so the
achievable p-value floor is coarse; below that, **report the effect size with no p-value at all**
rather than a p-value the design cannot support. This is the honest version of A5's "no defensible
interval at n<5".

Bootstrap: Efron, B. (1987). "Better bootstrap confidence intervals." *JASA*, 82(397), 171-185
(Crossref surfaced the rejoinder **doi 10.2307/2289153**; the book chapter version is **doi
10.1007/978-1-4899-4541-9_14**). `[INFERENCE]` BCa is the right interval for delta when k is
adequate, and undefined when k < 5, consistent with Harrison's <5-levels finding. Two independent
literatures pointing at the same k=5 floor is a good sign that the floor is real.

**Also worth having, and cheap** — Brunner, E., & Munzel, U. (2000). "The nonparametric
Behrens-Fisher problem: Asymptotic theory and a small-sample approximation." *Biometrical Journal*,
42(1), 17-25. **doi 10.1002/(SICI)1521-4036(200001)42:1<17::AID-BIMJ17>3.0.CO;2-U**. Licence: Wiley
TDM, not open. `[INFERENCE]` Relevant because the Wilcoxon-Mann-Whitney test assumes equal
distribution shapes under the null, which our brands violate (they differ in variance as well as
location). Brunner-Munzel drops that assumption. Fagerland, M. W., & Sandvik, L. (2009), "The
Wilcoxon-Mann-Whitney test under scrutiny", *Statistics in Medicine*, 28(10), 1487-1497, **doi
10.1002/sim.3561**, is the accessible statement of why WMW misbehaves under unequal variances —
`[UNKNOWN]`, I read only the title and bibliographic record, not the paper.

---

## 5. MULTIPLE COMPARISONS WITH NESTED HYPOTHESES

**This section overturns a decision in our shipped design, so it is the most consequential.**

### 5.1 Yekutieli does NOT apply, and now we can say why with a citation

- Yekutieli, D. (2008). "Hierarchical false discovery rate-controlling methodology." *JASA*,
  103(481), 309-316. **doi 10.1198/016214507000001373**. OpenAlex: `oa_status: closed`. Not open.

VERBATIM from the abstract (fetched via OpenAlex, which reconstructs it):
> "We discuss methodology for controlling the false discovery rate (FDR) in complex large-scale
> studies that involve testing multiple families of hypotheses; **the tested hypotheses are arranged
> in a tree of disjoint subfamilies**, and the subfamilies of hypotheses are hierarchically tested
> by the Benjamini and Hochberg FDR-controlling (BH) procedure. We derive an approximation for the
> multiple family FDR for independently distributed test statistics: q, the level at which the BH
> procedure is applied, times the number of families tested plus the number of discoveries, divided
> by the number of discoveries plus 1. We provide **a universal bound for the FDR of the discoveries
> in the new hierarchical testing approach, 2 × 1.44 × q**, and demonstrate in simulations that when
> the data has an hierarchical structure the new testing approach can be considerably more powerful
> than the BH procedure."

Two things are now settled that `_gaps-stats.md` A8 left open:
1. **The universal bound is 2 × 1.44 × q ≈ 2.88q.** This is a real number we can quote. At q = .05
   the guaranteed FDR bound is ~0.144. `[INFERENCE]` That is much weaker than people assume when
   they say "hierarchical BH controls FDR at .05" — it does not; it controls it at ~2.88 × .05. If
   we ever use Yekutieli we must report the bound, not q.
2. **"a tree of disjoint subfamilies" is an explicit precondition, stated in the abstract.** Our
   families are NOT disjoint: `all_punctuation_rate` contains `exclamation_rate`, and `cdi` is a
   deterministic function of eight rates we also report individually. **So Yekutieli's method does
   not formally apply to our hypothesis set, and A8's `[UNKNOWN]` about the direction of the error
   should be answered by "do not find out — use a method whose assumptions we meet."**

### 5.2 What DOES apply: Meijer & Goeman's DAG method

- **Meijer, R. J., & Goeman, J. J. (2015). "A multiple testing method for hypotheses structured in a
  directed acyclic graph." *Biometrical Journal*, 57(1), 123-143. doi 10.1002/bimj.201300253**
  (Crossref shows the online date 2014-11-13; volume 57, pages 123-143.) OpenAlex: `oa_status:
  closed`. **Not open; cite only.** Tier: STATED (abstract only).

VERBATIM from the abstract:
> "We present a novel multiple testing method for testing null hypotheses that are structured in a
> directed acyclic graph (DAG). The method is a top-down method that **strongly controls the
> familywise error rate** and can be seen as a generalization of Meinshausen's procedure for
> tree-structured hypotheses. Just as Meinshausen's procedure, our proposed method can be used to
> test for variable importance, only the corresponding variable clusters can be chosen more freely,
> because **the method allows for multiple parent nodes and partially overlapping hypotheses**. ...
> The method will be illustrated by testing Gene Ontology terms for evidence of differential
> expression in a survival setting and **is implemented in the R package cherry**."

**"allows for multiple parent nodes and partially overlapping hypotheses" is verbatim the property
we need and the property Yekutieli lacks.** Our feature set is a DAG, not a tree, exactly as `08`
§5.3 diagnosed (a word can increment several categories; `cdi` has eight parents). This is the
method.

Related, in the same family:
- Meinshausen, N. (2008). "Hierarchical testing of variable importance." *Biometrika*, 95(2),
  265-278. **doi 10.1093/biomet/asn007**. The tree-structured predecessor. Its abstract states the
  key property: "the proposed testing procedure controls the familywise error rate at a prespecified
  level, **simultaneously over all resolution levels**" and it has "power comparable to the
  Bonferroni-Holm procedure on the level of individual variables and dramatically larger power for
  coarser resolution levels." `[INFERENCE]` "Dramatically larger power at coarse resolution" is
  precisely the trade we want: we care much more about "does this brand's punctuation profile differ
  at all" than about "is the semicolon rate specifically different".
- Goeman, J. J., & Mansmann, U. (2008). "Multiple testing on the directed acyclic graph of Gene
  Ontology." *Bioinformatics*, 24(4), 537-544. **doi 10.1093/bioinformatics/btm628**. OpenAlex:
  `oa_status: bronze`, free PDF at
  `https://academic.oup.com/bioinformatics/article-pdf/24/4/537/49045054/bioinformatics_24_4_537.pdf`
  — **free to read, but "bronze" means no explicit reuse licence. Cite, do not redistribute.** Its
  abstract states the method "strongly controls the family-wise error rate **without any additional
  assumptions on the joint distribution of the test statistics used**" — which is the assumption-
  freedom we need given our three documented dependence mechanisms.
- Goeman, J. J., & Solari, A. (2010). "The sequential rejection principle of familywise error
  control." *Annals of Statistics*, 38(6), 3782-3810. **doi 10.1214/10-aos829**. The general theory
  under both.
- Benjamini, Y., & Bogomolov, M. (2014). "Selective inference on multiple families of hypotheses."
  *JRSS-B*, 76(1), 297-318. **doi 10.1111/rssb.12028**. OpenAlex: `oa_status: bronze`, free PDF at
  `https://academic.oup.com/jrsssb/article-pdf/76/1/297/49514387/jrsssb_76_1_297.pdf` — free to
  read, no reuse licence. Abstract VERBATIM: "we formulate this concern about selective inference in
  its generality, for a very wide class of error rates and for any selection criterion, and present
  an adjustment of the testing level inside the selected families that retains control of **the
  expected average error over the selected families**."
  `[INFERENCE]` **This is the right tool for a different question than the one we asked.** It
  addresses *selective* inference: you look at the data, pick the interesting families, then test
  within them. That is a real pattern in our product (a user drills into "punctuation" because the
  summary flagged it), and if we ship drill-down UI we need Benjamini-Bogomolov to keep the
  drill-down honest. But it does not solve the deterministic-nesting problem — it solves the
  data-dependent-selection problem. **Both are needed, for different parts of the UI.** That
  distinction is not made anywhere in our current documents and is worth writing down.

### 5.3 The recommendation

`[INFERENCE]`, built on the above:

1. **For the flagship null test** (split one brand's corpus in half, require zero differences):
   use **Meijer-Goeman DAG FWER control**, not BH, not hierarchical BH. Rationale: the null test is
   a *falsification* test, so we want strong FWER control on the family, not FDR. `09` §4.1 computed
   that with no correction the test false-positives ~64% of the time over ~20 features; strong FWER
   control at .05 fixes that by construction and the DAG structure is handled exactly rather than
   approximately. **This unblocks the kill criterion, which A8 listed as `blocks-build`.**
2. **For exploratory brand-vs-brand comparison**: BH at the level of the ~6-7 effective dimensions
   rather than the ~30 nominal features. `[INFERENCE]` and note the tension: this is *not* the same
   as "correct in the reduced factor space", which §1 says we cannot do. The defensible version is
   to **pre-register a partition of the features into 6-7 a priori families based on the
   participation ratio's magnitude but on theory for its content**, test one primary feature per
   family, and treat the rest as descriptive. That needs no fitted factor solution and no N ≥ 500.
   It is the substitute for the option §1.2 says must be deleted.
3. **Never report an uncorrected p-value** at feature level.

Implementation: R `cherry` 0.6-15 — **GPL (>= 2)** (verified via crandb). Copyleft. `structSSI`
1.2.1 — **GPL-2** (verified via crandb) — implements Yekutieli's `hFDR.adjust`, which we are now
declining to use. `[UNKNOWN]` no Python implementation of the Meijer-Goeman DAG procedure was
located. `[INFERENCE]` The top-down algorithm is implementable directly from the paper (it is a
sequential rejection scheme over the DAG with alpha passed down proportionally), but that requires
someone to read the full text, which is paywalled. **Flag as a build-time cost.**

---

## 6. DRIFT DETECTION

### 6.1 The honest assessment first

`[INFERENCE]` This is the section where I am least able to give a clean answer, and I want to say so
rather than pad it. Shewhart/EWMA/CUSUM are standard, well-understood, deterministic, and cheap. A
state-space or Bayesian changepoint approach is theoretically better suited to a *slowly drifting
multivariate profile*, but it is also non-deterministic (if sampled), harder to explain, and — the
real problem — **we have no published average-run-length or detection-delay figures for
psycholinguistic rate time series to calibrate either approach against.** So a recommendation to
switch is a recommendation to trade a calibrated-in-other-fields method for an uncalibrated one.

### 6.2 The baseline, sourced

- Shewhart charts: `[UNKNOWN]` — I did not verify a primary Shewhart citation.
- CUSUM: Page, E. S. (1954). "Continuous inspection schemes." *Biometrika*, 41(1-2), 100-115. **doi
  10.1093/biomet/41.1-2.100** (also **doi 10.2307/2333009**). Licence: not open.
- EWMA: Roberts, S. W. (1959). "Control chart tests based on geometric moving averages."
  *Technometrics*, 1(3), 239-250. **doi 10.1080/00401706.1959.10489860**. Reprinted 2000 as **doi
  10.1080/00401706.2000.10485986**. Licence: not open.
- Multivariate EWMA: Lowry, C. A., Woodall, W. H., Champ, C. W., & Rigdon, S. E. (1992). "A
  multivariate exponentially weighted moving average control chart." *Technometrics*, 34(1), 46-53.
  **doi 10.1080/00401706.1992.10485232** (also **doi 10.2307/1269551**). Licence: not open.
  `[INFERENCE]` **MEWMA is the upgrade the brief was probably reaching for, and it is much cheaper
  than going Bayesian.** It is the deterministic multivariate generalisation of EWMA: it monitors a
  Hotelling-style quadratic form of the EWMA-smoothed vector, so it detects a small coordinated
  drift across several features that no univariate chart would catch. Given our 6.75 effective
  dimensions, "small coordinated drift" is exactly the failure mode.

**The autocorrelation problem, which is real and sourced:** Montgomery, D. C., & Mastrangelo, C. M.
(1991). "Some statistical process control methods for autocorrelated data." *Journal of Quality
Technology*, 23(3), 179-193. **doi 10.1080/00224065.1991.11979321**. And Alwan, L. C., & Roberts,
H. V. (1988). "Time-series modeling for statistical process control." *Journal of Business &
Economic Statistics*, 6(1), 87-95. **doi 10.1080/07350015.1988.10509640**. Both closed.
`[INFERENCE]` Brand copy is strongly autocorrelated (campaigns, seasons, a single copywriter for
months). Applying a Shewhart or EWMA chart to autocorrelated data produces **massively inflated
false-alarm rates** — this is the classic result these two papers address. The fix in the Alwan-
Roberts tradition is to fit a time-series model and **chart the residuals**, not the raw series.
**This is a defect in our current plan that matters more than the Bayesian-vs-frequentist question.**

### 6.3 The Bayesian / state-space options

- West, M., & Harrison, P. J. (1986). "Monitoring and adaptation in Bayesian forecasting models."
  *JASA*, 81(395), 741-750. **doi 10.1080/01621459.1986.10478331**. OpenAlex: closed. Abstract
  VERBATIM: "Practical aspects of a new technique for monitoring and controlling the predictive
  performance of Bayesian forecasting models are discussed. ... An associated method of automatically
  detecting and rejecting outliers and adapting models to abrupt structural changes in the time
  series is also discussed."
  `[INFERENCE]` **This is the best conceptual fit for our problem**: a dynamic linear model with a
  slowly-varying level (which *is* the drifting brand voice) plus a Bayes-factor monitor for
  departures. The DLM handles the slow drift as signal rather than treating it as a violation, which
  is what a control chart does. Book-length treatment: West & Harrison, *Bayesian Forecasting and
  Dynamic Models*, **doi 10.1007/978-1-4757-9365-9** (monitoring chapter: **doi
  10.1007/978-1-4757-9365-9_11**). Also Durbin & Koopman, *Time Series Analysis by State Space
  Methods*, **doi 10.1093/acprof:oso/9780199641178.001.0001**.
- Adams, R. P., & MacKay, D. J. C. (2007). "Bayesian online changepoint detection."
  **arXiv:0710.3742, doi 10.48550/arXiv.0710.3742.** **Licence VERIFIED by fetching the abstract
  page: the page's "view license" link points to arXiv's assumed licence for 1991-2003 submissions
  (`http://arxiv.org/licenses/assumed-1991-2003/`), NOT a Creative Commons licence.** That is odd for
  a 2007 submission and means reuse terms are ambiguous — cite it, do not reproduce it.
  Content, as fetched: assuming "model parameters on either side of a changepoint are independent",
  they derive an online algorithm giving exact inference about the most recent changepoint via a
  message-passing scheme that yields the distribution over run length since the last changepoint.
  `[INFERENCE]` **BOCPD detects abrupt changepoints. Our stated problem is a SLOW drift. These are
  different problems and BOCPD is the wrong tool for slow drift** — a slow drift has no changepoint
  to find. This is the main reason I rank the DLM above BOCPD for our case. BOCPD is the right tool
  for "did they hire a new agency in March", which is a real and different question.
  Implementations: R `ocp` (`[UNKNOWN]` licence — crandb returned no License field).
- Offline alternatives, if we batch rather than stream: Barry, D., & Hartigan, J. A. (1993). "A
  Bayesian analysis for change point problems." *JASA*, 88(421), 309-319. **doi
  10.1080/01621459.1993.10594323**; product partition models **doi 10.1214/aos/1176348521**.
  Killick, R., Fearnhead, P., & Eckley, I. A. (2012). "Optimal detection of changepoints with a
  linear computational cost." *JASA*, 107(500), 1590-1598. **doi 10.1080/01621459.2012.737745** —
  **OpenAlex `oa_status: green`, free preprint at `https://arxiv.org/pdf/1101.1438`.** PELT is exact
  and O(n); deterministic. Truong, C., Oudre, L., & Vayatis, N. (2020). "Selective review of offline
  change point detection methods." *Signal Processing*, 167:107299. **doi
  10.1016/j.sigpro.2019.107299** — the survey to read first. Implementation: Python `ruptures`
  1.1.10 — **BSD-2-Clause** (verified via PyPI: `license: 'BSD-2-Clause'`, classifier `License ::
  OSI Approved :: BSD License`). **Clean, permissive, deterministic, and it implements PELT.**

`[INFERENCE]` **Recommended combination**, which is deterministic end to end and therefore
compatible with constraint 7:
1. Fit a local-level DLM per feature per brand-channel with **fixed, pre-specified** variances (no
   MCMC — a Kalman filter with fixed hyperparameters is a deterministic recursion). Chart the
   standardised one-step forecast errors. This handles autocorrelation (§6.2's real problem) and
   treats slow drift as signal.
2. Apply **MEWMA to the vector of those standardised errors** across features, for coordinated
   small drift.
3. Run **PELT (`ruptables`/`ruptures`, BSD-2)** offline at each release for abrupt regime changes.
   Exact, deterministic, permissively licensed.

### 6.4 Real drift versus instrument drift — the important sub-question

`[INFERENCE]` throughout; I found no source addressing this for text instruments, so mark it as our
own design and label it as such.

The confound is genuine: if spaCy's model version changes, or our tokenizer changes, every feature
moves, and a control chart cannot tell that from the brand changing. The statistical structure of
the answer is a **control corpus**:

1. Freeze a **sentinel corpus** — a fixed, never-changing set of documents, ideally spanning the
   registers we operate in — and score it with **every** release of the instrument.
2. Any movement on the sentinel corpus is **instrument drift by construction**, because the text did
   not change. This is a definitional identification, not a statistical inference, and that is what
   makes it strong.
3. Any movement on live brand corpora that is **not** accompanied by movement on the sentinel is
   real drift.
4. Formally: report `Delta_observed - Delta_sentinel` as the drift estimate. `[INFERENCE]` This is
   the same logic as a difference-in-differences design, with the sentinel as the never-treated
   control unit.
5. Gate releases on it: if the sentinel moves by more than the smallest brand-level difference we
   claim to detect, **the release is not shippable** as a continuation of the previous time series
   and the chart must be re-baselined with a visible discontinuity.

This costs one corpus and one CI job and it converts an unanswerable question into a subtraction. I
consider it the highest value-per-effort item in §6. Related published framing: Lu, N., Liu, J.,
Dong, A., Gu, ... "Learning under concept drift: A review", *IEEE TKDE*, **doi
10.1109/TKDE.2018.2876857** — `[UNKNOWN]`, bibliographic record only, not read; the concept-drift
literature distinguishes real from virtual drift, which may be the published vocabulary for this
distinction, but I did not verify that.

---

## 7. CALIBRATION OF AN INTERPRETABLE 0-100 SCORE

### 7.1 The two candidates

**(a) Percentile-of-reference.** `score = 100 * F_ref(x)` where `F_ref` is the empirical CDF of the
statistic over a reference distribution (of brands, or of documents, in the same channel).

**(b) Normal-CDF of a z-score.** `score = 100 * Phi((x - mu_ref)/sigma_ref)`.

### 7.2 Why (b) is wrong for us, with our own evidence

`[INFERENCE]`, but resting on numbers we already own:

1. **The normality assumption is false and we measured it.** `08` §3.1-§3.2 documents that these
   rates are skewed and zero-inflated. Fabrigar et al. 1999's own severity threshold is
   **"skew > 2; kurtosis > 7"** (verbatim, §1.4 above), and our variables cross it. Under skew,
   `Phi(z)` mis-states the percentile in a direction that varies by feature, so two features
   reported on the "same" 0-100 scale would not mean the same thing. That silently destroys
   cross-feature comparability, which is the whole reason for having a common scale.
2. **`sigma_ref` degenerates.** `09-completeness-critique.md` §1.2 already established this for the
   baseline-swing metric: the SD-scaling metric "degenerates on near-zero-variance variables" (NYT
   `Apostro` mean 0.00, SD 0.04). Any z-based score inherits that degeneracy exactly. A feature with
   a near-zero reference SD produces |z| in the hundreds and a score pinned to 0 or 100 — which is
   the same defect that produced the indefensible 1540.12 and 348.55 swing values.
3. **Phi saturates.** Beyond |z| ≈ 3 the score is 0.1 or 99.9 and all further difference is
   invisible. For a metric whose whole purpose is discriminating brands, saturation at the tails is
   discriminating exactly where it matters least.

### 7.3 Why (a) is right, and its own pitfalls stated honestly

Percentile-of-reference is invariant to any monotone transform (so no transform argument), cannot
degenerate on small SD (no SD in the formula), and is directly interpretable ("your exclamation rate
is higher than 82% of reference brands in this channel"). It also composes with §4: Cliff's delta is
itself a percentile-style statistic, so the score and the effect size speak the same language.

Its genuine pitfalls, which must be documented rather than hidden:
1. **Resolution is bounded by the reference N.** With 50 reference brands the finest distinguishable
   percentile step is 2 points. Reporting "score = 63" from a 50-brand reference implies a precision
   that does not exist. `[INFERENCE]` **Round the reported score to the reference resolution**
   (`100/N_ref`) and say what N_ref is on the display.
2. **Ties.** Zero-inflation means many brands share the value 0, so `F_ref(0)` is a large jump. Use
   the mid-rank convention (`(#below + 0.5*#equal)/N`) and state it. Without this, every brand with
   zero exclamation marks gets a different score depending on tie-breaking order — a determinism
   violation.
3. **It hides magnitude.** The gap between the 50th and 60th percentile may be trivially small in
   raw units while the gap between the 95th and 99th is large. `[INFERENCE]` **Always ship the raw
   rate alongside the percentile.** Never the percentile alone.
4. **Reference-corpus sensitivity is not removed, only relocated.** A9 in `_gaps-stats.md` is about
   exactly this. Percentile scoring is *less* sensitive than z-scoring (because it depends on the
   reference's ranks rather than its moments) but it is not immune: change the reference set and the
   percentile changes. `[INFERENCE]` **The reference corpus must be versioned and named in the
   output**, e.g. "82nd percentile vs. `ref-web-2026Q3 (N=87 brands)`". A score without its
   reference identifier is not a score.
5. **Extrapolation is undefined.** A brand outside the reference range gets 0 or 100 with no
   gradation. Report "at or beyond the reference range" rather than a number.

### 7.4 Related published machinery, verified

- Lenhard, A., Lenhard, W., & Gary, S. (2019). "Continuous norming of psychometric tests: A
  simulation study of parametric and semi-parametric approaches." *PLOS ONE*, 14(9), e0222279. **doi
  10.1371/journal.pone.0222279**. **Licence VERIFIED CC-BY-4.0** (Crossref licence field
  `http://creativecommons.org/licenses/by/4.0/`). Implementation: R `cNORM` (**doi
  10.32614/cran.package.cnorm**), `[UNKNOWN]` licence. Tier: bibliographic + licence only, not read.
  `[INFERENCE]` Relevant because *continuous norming* solves pitfall 1: instead of a raw empirical
  CDF at N discrete points, fit a smooth model of the percentile surface, gaining resolution from a
  smoothness assumption. Worth investigating if reference N stays small. It also introduces model
  choice into the score, which cuts against determinism-by-simplicity — a real trade-off, not a
  free win.
- Beasley, T. M., Erickson, S., & Allison, D. B. (2009). "Rank-based inverse normal transformations
  are increasingly used, but are they merited?" *Behavior Genetics*, 39(5), 580-595. **doi
  10.1007/s10519-009-9281-0**. Licence: Springer TDM, not open. `[UNKNOWN]` not read.
  `[INFERENCE]` Directly relevant as a *warning*: rank-based inverse-normal transformation is the
  obvious "best of both" idea (get percentiles, then push through Phi^-1 to recover a z-like scale)
  and this paper is the standard citation questioning whether it is merited. Someone should read it
  before we adopt any rank-then-normalise scheme.
- Thas, O., De Neve, J., Clement, L., & Ottoy, J. P. (2012). "Probabilistic index models." *JRSS-B*,
  74(4), 623-671. **doi 10.1111/j.1467-9868.2011.01020.x**. `[INFERENCE]` The formal regression
  framework for modelling `P(Y1 < Y2)` — i.e. modelling the Cliff's-delta quantity directly with
  covariates. This is the principled way to adjust a percentile-style score for channel and length
  without abandoning the rank scale. Promising but heavier than v1 needs. `[UNKNOWN]` not read.

### 7.5 Verdict

**Percentile-of-reference, mid-rank tie handling, rounded to `100/N_ref`, always shown with the raw
value and the versioned reference identifier. Never normal-CDF-of-z.**

`[INFERENCE]` And one product-level warning that follows from §3: a percentile score is a point
estimate and inherits the reliability of the underlying brand mean. **A 0-100 score computed from a
brand mean whose `R_k` is 0.4 should not be displayed at all**, however pretty the gauge looks. §3.4's
suppression rule must gate §7's score, or §7 becomes a machine for laundering unreliable estimates
into confident-looking numbers. That is the failure mode most likely to actually happen in a
product, so it is worth stating as the last line of this file.

---

## 8. Cross-cutting: what this stream does NOT propose, and why

Ruthlessness about redundancy, per rule 4:

- **No new linguistic features at all.** This stream is entirely about the math of combining,
  comparing and reporting. Redundancy with formality/sentence-length is structurally impossible
  because nothing here is measured on text; everything is measured on *estimates*. This is the
  cleanest possible answer to constraint 3 ("a proposal must argue it adds an INDEPENDENT
  dimension"): these proposals add no dimensions at all, they make the existing ones interpretable.
- **Rejected: CLR / Aitchison / compositional machinery on the full vector.** `08` §3.5 already
  established the vector is not a closed composition (sum 547%, not 100%). Sources checked:
  Aitchison (1982) **doi 10.1111/j.2517-6161.1982.tb01195.x**; the ilr transform
  (Egozcue et al. 2003, **doi 10.1023/A:1023818214614**); balances of groups of parts
  (Egozcue & Pawlowsky-Glahn 2005, **doi 10.1007/s11004-005-7381-9**). `[INFERENCE]` The
  "balances" framework in the 2005 paper is the closest published thing to a licence for applying
  log-ratio logic to *sub-groups* rather than the whole vector, which is what `08` §3.5 proposed as
  `[INFERENCE]`. **But I did not read it, so this remains `[UNKNOWN]` and A7 is NOT closed.**
  Recommendation: drop the word "compositional" from `BRAND_VOICE_METRICS.md` §5.2, because our own
  research file contradicts it, and replace it with the specific true claims (bounded, skewed,
  zero-inflated, partially overlapping). §2's beta-binomial handles boundedness properly without any
  compositional apparatus, which is a further reason not to need it.
- **Rejected: PCA-based dimension reduction as a scoring step.** Non-deterministic across reference
  corpora (sign flips, rotation instability), and Widaman 1993 says PCA misrepresents latent
  structure anyway.
- **Rejected: Benjamini-Yekutieli.** Already rejected in our notes as too conservative (Σ1/i ≈ 5.4
  at m=116); at m≈30 the penalty is Σ1/i ≈ 4.0, still severe, and Meijer-Goeman is both valid and
  more powerful.
- **Rejected: zero-inflated beta for v1.** The mixture component is not identifiable at our document
  counts (§2.1).
- **Rejected: Cohen's d on transformed rates, and CL effect size as a separate number** (§4.1).
- **Rejected: reporting Yekutieli-style hierarchical BH as "FDR controlled at .05".** The published
  universal bound is 2 × 1.44 × q, and the disjointness precondition fails for us anyway.

## 9. Open items someone must close before build

1. `[UNKNOWN]` **Our own ICCs.** Every number in §3.3 is a function of the single-document ICC,
   which we have never measured. This needs ≥5 brands × ≥5 documents (Harrison's floor) in one
   channel. Highest-priority empirical task in this stream, and it is cheap.
2. `[UNKNOWN]` **Nakagawa & Schielzeth (2010)** — HTTP 402, not read. Needed for the correct
   latent-scale ICC for a binomial GLMM. Do not ship a binomial ICC formula until someone reads it.
3. `[UNKNOWN]` **Meijer & Goeman (2015) full text** — paywalled. Needed to implement the DAG
   procedure in Python (no Python implementation found).
4. `[UNKNOWN]` **Ernst (2004) and Phipson & Smyth (2010) licences** — Crossref returned nothing.
   Check Project Euclid / De Gruyter before quoting at length.
5. `[UNKNOWN]` **Cliff's delta interpretive thresholds.** The Romano et al. (2006) attribution was
   not verified. Ship delta with CI and a common-language gloss; ship no thresholds.
6. `[UNKNOWN]` **`ocp` and `cNORM` and `rptR` R package licences** — crandb returned no License
   field for these.
7. `[UNKNOWN]` **Egozcue & Pawlowsky-Glahn (2005) "balances"** — not read; A7 (compositional
   machinery on overlapping vectors) therefore remains open.
8. **Documents to correct:** `BRAND_VOICE_METRICS.md` §5.2 and `ARCHITECTURE` §7 must drop the
   "reduced factor space" correction option (§1.2) and the word "compositional" (§8).
