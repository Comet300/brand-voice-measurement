# Information-Theoretic and Quantitative-Linguistic Measures — Expansion Research

Scope: entropy, Zipf/Heaps, burstiness/dispersion, compression, pinned-LM perplexity, repetition/rhythm.
Every formula below is transcribed from a primary source I downloaded and read. Every empirical number
labelled MEASURED comes from a script in `/tmp/it/` run against real English text in this repo.

**Headline for the impatient:** the family is licence-clean, but most of it FAILS our length-monotonicity
constraint catastrophically, and one member of it — plain word entropy — was *already tested and already
rejected* inside our own evidence base (Grieve 2007 Table 3). The one thing worth shipping is a
**pinned POS n-gram cross-entropy**, which is the only measure in this whole family that came out
length-flat. Second is the **Gries DPnofreq** dispersion machinery, which matters more as the
grounding for our K=1.26 calibration than as a feature.

---

## 0. The measurement standard I held everything to

A feature is only useful to us if the number means the same thing at 400 words as at 25,000. So for
every candidate I measured drift across length on real text and treated **drift as disqualifying**
unless the source supplies a correction that actually works.

Test corpora (all already in this repo, so reproducible):
- `extracted/TausczikPennebaker2010.txt` (12,759 word tokens)
- `extracted/LIWC-22Manual-DevelopmentandPsychometrics.txt`
- `extracted/2503.05992v2.txt`

Scripts, all copied into `research/` and rerunnable with `.venv/bin/python`:
`entropy_bias.py`, `pos_entropy.py`, `zipf_heaps_comp.py`, `rhythm_cohesion.py`, `final_probe.py`,
`lm_probe.py`, `lm_validate.py`, `lm_nreq.py`, `ncd_probe.py`.

---

## 1. ENTROPY MEASURES

### 1.1 The estimators, with exact formulas from the primary sources

Notation: `p` cells (types), counts `y_k` (or `n_i`), total `n` (or `N`), `θ̂_k = y_k/n`.

**Maximum likelihood / plug-in.** Grassberger 2003 Eq. 5, verbatim:

    Ĥ_naive = ln N − (1/N) Σ_i n_i ln n_i

Negatively biased: "statistical fluctuations tend to make the distribution look less uniform, which
leads to an underestimation of the entropy" (Grassberger 2003, p. 1).

**Miller–Madow.** Hausser & Strimmer 2009 §2.2, verbatim:

    Ĥ_MM = Ĥ_ML + (m_{>0} − 1) / (2n)

where `m_{>0}` is the number of cells with `y_k > 0`. First-order bias correction only.

**Chao–Shen.** Hausser & Strimmer 2009 §2.5, verbatim. Good–Turing coverage-corrected frequencies,
plugged into a Horvitz–Thompson estimator:

    θ̂_k^GT = (1 − m_1/n) · θ̂_k^ML          [m_1 = number of singletons, cells with y_k = 1]

    Ĥ_CS = − Σ_k  [ θ̂_k^GT · log θ̂_k^GT ] / [ 1 − (1 − θ̂_k^GT)^n ]

Not a plug-in estimator (CRAN `entropy` docs state this explicitly: "there are no explicit underlying
bin frequencies").

**Grassberger 2003.** His own recommended estimator, Eq. 35:

    Ĥ_G = ln N − (1/N) Σ_i n_i G(n_i)

with `G` defined by the recursion in Eqs. 28–29:

    G_1 = −γ − ln 2
    G_2 = 2 − γ − ln 2
    G_{2n+1} = G_{2n}
    G_{2n+2} = G_{2n} + 2/(2n+1)          (n ≥ 1)

γ = 0.577215… (Euler's constant). Equivalent closed form, Eq. 31:

    G_n = ψ(n) + (−1)^n · Σ_{l=0}^∞ 1/[(n+2l)(n+2l+1)]

Bias bound, Eq. 34, verbatim: `0 < −ΔH_G < 0.1407… × M/N`. The simpler variant `Ĥ_ψ = ln N −
(1/N) Σ n_i ψ(n_i)` (Eq. 23) has bound `0 < −ΔH_ψ < 0.2815… × M/N` (Eq. 24). Grassberger states
plainly that "both the naive estimate and Miller's correction are worse than Ĥ_ψ" (Eq. 25 discussion).

**NSB (Nemenman–Shafee–Bialek).** Dirichlet-mixture prior constructed so the induced prior over
entropy is uniform. I did NOT transcribe a formula because there isn't a closed one — Hausser &
Strimmer describe it as "computationally expensive and somewhat slow for practical applications",
and CRAN's `entropy` package does not implement it natively, it shells out to an external
`nsb-entropy` binary from SourceForge. **That alone disqualifies NSB for us**: an external
unversioned C++ binary is not something we can pin and hash.

### 1.2 WHICH estimator is right at our lengths — the published answer

Hausser & Strimmer 2009 ran the comparison: p = 1000 cells, n from 10 to 10,000, 1000 runs, four
generating scenarios including scenario 4 "Following a Zipf-type power law" (which is our case).
Their verbatim findings:

- "The maximum likelihood and Miller-Madow estimators perform worst, except for scenario 1. Note
  that these estimators are inappropriate even for moderately large sample sizes. Furthermore, the
  bias correction of the Miller-Madow estimator is not particularly effective."
- "The NSB, the Chao-Shen and the shrinkage estimator all are statistically very efficient with small
  MSEs in all four scenarios, regardless of sample size."
- "The three top-performing estimators are the NSB, the Chao-Shen and the prosed shrinkage
  estimator… these estimators can be considered identical for practical purposes."

**So the published recommendation for Zipf-shaped data at small n is Chao–Shen** (or shrinkage, or
NSB). Miller–Madow is explicitly named as ineffective. If we ship any entropy at all, Chao–Shen is
the defensible choice and Miller–Madow is not.

### 1.3 MEASURED: the corrections do not save word entropy

`/tmp/it/entropy_bias.py`, mean over 40 contiguous windows, nats:

| N words | H_ML | H_MM | H_CS | H_Grassberger | mean types V |
|---|---|---|---|---|---|
| 100 | 4.109 | 4.462 | 4.976 | 4.852 | 72 |
| 336 | 4.865 | 5.147 | 5.408 | 5.450 | 190 |
| 654 | 5.226 | 5.471 | 5.670 | 5.720 | 321 |
| 2,000 | 5.693 | 5.872 | 6.013 | 6.035 | 719 |
| 10,000 | 6.408 | 6.526 | 6.630 | 6.618 | 2,369 |

Full-text reference (N = 12,759): H_ML = 6.4546 nats = 9.3120 bits.

**Word entropy under the BEST available correction still climbs from 5.408 to 6.630 nats between
336 and 10,000 words — a +22.6% drift.** The corrections shift the level by ~0.5 nats but do not
remove the length dependence, because the problem is not estimator bias in the small-cell sense; it
is that the *support itself grows without bound* with N (Heaps' law). No bias correction can fix a
measure whose alphabet is unbounded. Naive ML drifts +32.2%.

**Conclusion: word-level Shannon entropy is unusable for us at any length, with any correction.**
This is a REJECT, and it is the single most important negative result in this note.

**Source-stated corroboration.** Bentz, Alikaniotis, Cysouw & Ferrer-i-Cancho 2017, "The Entropy of
Words—Learnability and Expressivity across More than 1000 Languages", *Entropy* 19(6):275, DOI
10.3390/e19060275, CC BY 4.0 (Crossref-verified). I could not get the full text (MDPI 403, mirrors
dead — see §9), but I recovered the abstract via the OpenAlex inverted index, and it names our exact
problem as a headline research problem. Verbatim:

> "we use three parallel corpora, encompassing ca. 450 million words in 1916 texts and 1259 languages,
> to tackle some of the major conceptual and practical problems of word entropy estimation:
> **dependence on text size, register, style and estimation method**, as well as non-independence of
> words in co-text."

So the field's own reference study on word entropy lists *dependence on text size* first among the
things that must be dealt with before word entropy means anything. My measured +22.6% drift is not an
artifact of my setup; it is the known central difficulty. Two further reference values from that
abstract, useful as sanity anchors: "There is no language in our sample with a unigram entropy of less
than six bits/word", and the gap between unigram entropy and entropy *rate* is "narrowly distributed
around ca. three bits/word" — i.e. conditioning on preceding context removes ~3 bits. [The specific
estimator they chose remains UNVERIFIED; the abstract does not name it.]

### 1.4 MEASURED: POS entropy converges, because the alphabet is bounded

`/tmp/it/pos_entropy.py`. spaCy `en_core_web_sm` gave 17 distinct UPOS and 46 distinct XPOS tags on
this text — bounded by the tagset, not by N. Mean over 30 windows, nats:

| N | H(UPOS) | H_CS(UPOS) | H(XPOS) | H(UPOS bigram) | H_cond = H(bi)−H(uni) | H(word) | MATTR-50 |
|---|---|---|---|---|---|---|---|
| 100 | 2.0322 | 2.0881 | 2.5550 | 3.2262 | 1.1939 | 3.912 | 0.7396 |
| 336 | 2.0940 | 2.1047 | 2.6609 | 3.5173 | 1.4234 | 4.870 | 0.8055 |
| 654 | 2.1489 | 2.1545 | 2.7441 | 3.6960 | 1.5472 | 5.224 | 0.8048 |
| 2,000 | 2.1472 | 2.1501 | 2.7601 | 3.7480 | 1.6008 | 5.721 | 0.8042 |
| 10,000 | 2.1932 | 2.1933 | 2.7701 | 3.8226 | 1.6293 | 6.439 | 0.8111 |

Drift, 336 → 10,000 words:

    H_UPOS        +4.7%      <- acceptable
    H_XPOS        +4.1%      <- acceptable
    H_bigram      +8.7%      <- marginal
    H_cond       +14.5%      <- too much
    H_word       +32.2%      <- fatal
    MATTR-50      +0.7%      (our shipped feature, for scale — this is what "good" looks like)

Note Chao–Shen and ML converge to each other by N = 5,000 for the bounded alphabets (2.1163 vs
2.1166) — at bounded-alphabet sizes with N ≫ p, the correction is nearly a no-op. It matters at
N = 100 (2.0322 → 2.0881, a 2.8% shift) and is essentially free, so apply it.

### 1.5 MEASURED: but is POS entropy INDEPENDENT of what we ship?

`/tmp/it/final_probe.py`, 360 windows of 654 words across three documents, Pearson r:

|  | CDIproxy | H_UPOS | H_bi | H_cond | H_tri | H_word | MATTR50 | meanSentL |
|---|---|---|---|---|---|---|---|---|
| CDIproxy | 1.000 | −0.199 | −0.251 | −0.300 | −0.231 | −0.398 | 0.002 | −0.348 |
| H_UPOS | −0.199 | 1.000 | **0.988** | **0.949** | **0.978** | 0.686 | −0.367 | −0.380 |
| H_bi | −0.251 | 0.988 | 1.000 | **0.986** | **0.996** | 0.712 | −0.349 | −0.316 |
| H_cond | −0.300 | 0.949 | 0.986 | 1.000 | 0.990 | 0.721 | −0.321 | −0.268 |
| MATTR50 | 0.002 | −0.367 | −0.349 | −0.321 | −0.344 | 0.137 | 1.000 | 0.181 |

CDIproxy is a unit-weighted formality proxy computed from spaCy tags only (NOT our shipped CDI,
which needs the LIWC-derived closed-class lists; adequate for a correlation screen). [INFERENCE]

Two things follow:

1. **POS entropy is genuinely independent of formality** (|r| ≤ 0.30 against the CDI proxy) and of
   MATTR (|r| ≤ 0.37). It is NOT another formality correlate. That clears our hard constraint 3 and
   is the good news.
2. **The POS entropy family is internally near-collinear** — r = 0.988 between unigram and bigram,
   0.996 between bigram and trigram. **Ship at most ONE of them.** Proposing H(UPOS), H(POS-bigram)
   and H(POS-trigram) as three features would add 3 numbers and ~1 dimension, which is exactly the
   failure mode our participation-ratio result (6.75 effective dims from 117 variables) warns about.

---

## 2. ZIPF AND HEAPS

### 2.1 Fitting: least squares on log-log is published-wrong

Clauset, Shalizi & Newman 2009 (*SIAM Review* 51(4):661–703, DOI 10.1137/070710111) give the MLEs.
Continuous, Eq. 3.1:

    α̂ = 1 + n · [ Σ_{i=1}^n ln(x_i / x_min) ]^{-1}

standard error, Eq. 3.2: `σ = (α̂ − 1)/√n + O(1/n)`. This is the Hill estimator.

Discrete (our case — word frequencies are integers), Eq. 3.4, solve numerically:

    ζ'(α̂, x_min) / ζ(α̂, x_min) = −(1/n) Σ_i ln x_i

or maximise the log-likelihood directly, Eq. 3.5:

    L(α) = −n ln ζ(α, x_min) − α Σ_{i=1}^n ln x_i

Discrete continuous-approximation, Eq. 3.7:

    α̂ ≃ 1 + n · [ Σ_i ln( x_i / (x_min − ½) ) ]^{-1}

Clauset et al. state this is "accurate to about 1% or better provided x_min ≳ 6" — **which is a
problem for us**, because word-frequency fitting wants x_min = 1 (see below). Use the exact
discrete form, Eq. 3.5.

`x_min` selection is by minimising the KS statistic, Eq. 3.9: `D = max_x |S(x) − P(x)|`.

### 2.2 The text-specific procedure and the published register variation

Moreno-Sánchez, Font-Clos & Corral 2016, *PLoS ONE* 11(1):e0147073, DOI 10.1371/journal.pone.0147073,
CC BY 4.0 (verified via Crossref). 31,075 English Project Gutenberg texts. What they STATE:

- They **fix the lower bound at a = 1** deliberately, "in order to fit the whole distribution and not
  just the tail", precisely to avoid "the problems resulting from the search of the optimum a" that
  the Clauset x_min search introduces. β found by maximising log-likelihood with Brent's method over
  1 < β ≤ 4.
- They fit the **frequency distribution, not the rank-frequency curve**, arguing rank "is not a true
  random variable" since ranks are assigned after seeing the text, which produces biased estimates
  and inflated p-values. **ML cannot be applied to the rank-frequency representation at all.**
  So "the Zipf exponent of the rank-frequency distribution" as the brief phrases it is the wrong
  object; the right object is the exponent of the frequency distribution.
- Exponent distribution: **2.03 ± 0.15** (their f1) and **2.02 ± 0.17** (f2), spanning roughly 1.6–3.
- **Only ~40% of texts are compatible with a power law** at the 0.05 level (f2); ~15% for f1; 2.7%
  accepted by both. "p-values are not uniformly distributed, so the whole database is not generated
  by any one of these laws."
- They **explicitly warn against log-log least squares**, citing "the limitations of this method when
  applied to probability distributions" versus "an asymptotically unbiased and minimum-variance
  procedure such as maximum likelihood".
- Inclusion floor of **100 tokens** ("as smaller texts would not have statistical value") — an
  inclusion threshold, not a validated minimum.
- **They report a decreasing trend of β with text length L, verified not to be a fitting artifact**
  (synthetic fixed-β texts show no such trend). This is a source-stated length confound.

The register-variation evidence is weak: their extremes are theatre and children's books (low β)
versus short poems (high β), i.e. genre correlates exist but no marketing register was studied.

### 2.3 MEASURED: both exponents drift, and the Zipf drift matches the paper's warning

`/tmp/it/zipf_heaps_comp.py`. Zipf β by discrete MLE with a = 1 fixed (the Moreno-Sánchez f1
procedure, Hurwitz zeta + golden-section); Heaps β by OLS on log-log of the type-token curve:

| N | Zipf β | Heaps β | gzip ratio | bz2 ratio | lzma ratio | V | hapax frac |
|---|---|---|---|---|---|---|---|
| 200 | 2.666 | 0.816 | 0.4882 | 0.5057 | 0.5864 | 129 | 0.7687 |
| 336 | 2.528 | 0.840 | 0.4590 | 0.4612 | 0.5186 | 196 | 0.7439 |
| 654 | 2.377 | 0.801 | 0.4202 | 0.4087 | 0.4452 | 322 | 0.7202 |
| 2,000 | 2.217 | 0.794 | 0.3733 | 0.3475 | 0.3689 | 759 | 0.6782 |
| 10,000 | 1.968 | 0.772 | 0.3247 | 0.2882 | 0.3038 | 2,378 | 0.5820 |

Drift 336 → 10,000: **Zipf β −22.2%**, Heaps β −8.1%, gzip −29.3%, bz2 −37.5%, lzma −41.4%,
hapax −21.8%.

The Zipf drift reproduces exactly the "decreasing trend of β with text length" that Moreno-Sánchez
et al. report — so this is a real, source-corroborated length confound, not a bug in my fit.

**Zipf β: REJECT.** −22% drift, and only ~40% of texts even admit the model, so on 60% of brand
corpora the number would be a fit to a distribution that isn't there. Reporting it with a
goodness-of-fit gate would mean refusing on most inputs, which is worse than not shipping it.

**Heaps β: promising-needs-work.** −8.1% is the best of this subsection but still ~10× MATTR's drift.
And there is a redundancy problem the brief should hear: Heaps' exponent *is* a vocabulary-growth
parameter, and we already ship MATTR-50 and MTLD, which are vocabulary-diversity measures explicitly
designed to be length-robust. Tweedie & Baayen 1998 (*Computers and the Humanities* 32(5):323–352,
DOI 10.1023/A:1001749303137, title "How Variable May a Constant be? Measures of Lexical Richness in
Perspective") is the canonical treatment of exactly this "constants that aren't constant" problem for
this family. Grieve 2007 Table 3 measured Herdan's C — which is the Heaps exponent under another
name — at **7/14/25/42/49/59/73**, against 63/72/80/87/89/92/95 for the best method. Mid-table at
best. I would not spend a dimension on it before MTLD has been shown insufficient.

---

## 3. BURSTINESS AND DISPERSION

This is the section with the biggest payoff for us, and it is NOT as a feature.

### 3.1 Katz and Church & Gale — what they actually say

Katz 1996, "Distribution of content words and phrases in text and language modelling", *Natural
Language Engineering* 2(1):15–59, DOI 10.1017/S1351324996001246. Cambridge terms, not open.
[UNVERIFIED — I could not obtain the full text; I did not transcribe the k-mixture formula and
will not reproduce one from memory.]

Church & Gale 1995, "Poisson mixtures", *Natural Language Engineering* 1(2):163–190, DOI
10.1017/S1351324900000139. I did read the closely related and freely available Church & Gale ACL
paper W95-0110, "Inverse Document Frequency (IDF): A Measure of Deviations from Poisson", which
gives the operational content directly. Verbatim from it:

- "Both the Poisson and Binomial assume that the variance over documents is no larger than the mean,
  and yet, we find that it can be quite a bit larger, especially for interesting words such as
  boycott where there are hidden variables such as topic that conspire to undermine the independence
  assumption behind the Poisson and the Binomial."
- IDF = −log₂(df_w/D). Predicted-under-Poisson IDF: `ÎDF = −log₂(1 − π(0,0)) = −log₂(1 − e^{−θ})`
  where θ = f_w/D.
- **Residual IDF = observed IDF − predicted IDF.** "Note that ÎDF is systematically too low,
  indicating that the predictions are missing crucial generalizations. Documents are more than just
  a bag of words."
- They also state IDF's correlation with log frequency is **ρ = −0.994** — i.e. raw IDF is almost
  pure frequency. Residual IDF is the part that isn't. Prediction errors "are relatively large in
  the middle of the frequency range, and smaller at both ends."

Altmann, Pierrehumbert & Motter 2009, *PLoS ONE* 4(11):e7678, DOI 10.1371/journal.pone.0007678,
CC BY 4.0 (Crossref-verified). Word recurrence times follow a stretched exponential (Weibull),
their Eq. 2 verbatim:

    f_β(t) = a β t^{β−1} e^{−a t^β},        F_β(t) = e^{−a t^β}

with `a = a_β = [n Γ((β+1)/β)]^β` imposed by ⟨t⟩ = 1/n, and 0 < β ≤ 1. β = 1 recovers the
exponential (Poisson/no burstiness); β → 0 approaches a power law. They report fitted β in
**[0.2 < β < 0.9]** and state semantic class is "more important than frequency as a predictor of
burstiness". Requires many recurrences per word — a per-word measure needing long text.

Goh & Barabási 2008, "Burstiness and memory in complex systems", *EPL* 81(4):48002, DOI
10.1209/0295-5075/81/48002 — verified to exist via Crossref; I downloaded the arXiv PDF but could
not cleanly extract the definition block, so I mark the B = (σ−m)/(σ+m) form **UNVERIFIED** and do
not rely on it.

### 3.2 Gries dispersion — DP, exact algorithm from the source

Gries 2008, "Dispersions and adjusted frequencies in corpora", *IJCL* 13(4):403–437, DOI
10.1075/ijcl.13.4.02gri. I extracted §3 verbatim. Three steps:

> i. Determine the sizes s_{1−n} of each of the n corpus parts, which are normalized against the
>    overall corpus size and correspond to expected percentages…
> ii. Determine the frequencies v_{1−n} with which a occurs in the n corpus parts, which are
>    normalized against the overall number of occurrences of a…
> iii. Compute all n pairwise absolute differences of observed and expected percentages, sum them up,
>    and divide the result by two.

So, with expected proportions `s_i` (part size / corpus size) and observed proportions
`v_i` (count in part i / total count):

    DP = ½ · Σ_{i=1}^n | v_i − s_i |

and step iv:

    DP_norm = DP / (1 − 1/n)

Gries's own reference values, Table 10, BNC Sampler: `a` = 0.08, `the` = 0.168, `and` = 0.106 (most
even) versus proper nouns ≈ 0.99 (most clumped). Table 9 summary: DP median 0.6187, mean 0.5965,
range 0.08–0.9986.

The 2020 handbook chapter is Gries, "Analyzing Dispersion", in Paquot & Gries (eds.) *A Practical
Handbook of Corpus Linguistics*, DOI 10.1007/978-3-030-46216-1_5, pp. 99–118 (Springer; not open).

### 3.3 The redundancy bombshell: dispersion measures ARE frequency

Gries 2022 (2021 online), "What do (most of) our dispersion measures measure (most)? Dispersion?",
*Journal of Second Language Studies* 5(2):171–205, DOI 10.1075/jsls.21029.gri. His verbatim result —
R² for predicting each dispersion measure from **logged frequency alone**:

Brown corpus: "none of the values is < 0.8":

    VC .8073  JUILLD .8074  SD .8524  KLD .8727  CARRD2 .8729  IDF .9035
    KLDNORM .9235  ROSGRENS .9440  DP .9555  DPNORM .9555  RANGE .9619  RANGEWSIZE .9619

ICE-GB: SD .8062, VC .8177, JUILLD .8184, KLD .8771, CARRD2 .8853, IDF .9075, KLDNORM .9159,
ROSGRENS .9318, RANGEWSIZE .9471, RANGE .9475, DP .9482, DPNORM .9482.

Complete BNC: KLD .6612, VC .7884, JUILLD .7948, KLDNORM .8497, CARRD2 .8767, ROSGRENS .9015,
SD .9056, IDF .9127, DP .9243, DPNORM .9243, RANGEWSIZE .9437, RANGE .9507.

His own framing, verbatim: "how can we interpret something in terms of dispersion if our measure is
actually 0.9-correlated with something else (frequency)…?" And the cholesterol analogy: being told
your HDL level when the number actually reflects your blood glucose at R² 0.9.

**This is our constraint 4 (redundancy is disqualifying) arriving from outside.** DP at R² = .9555
against log frequency is the dispersion analogue of the F-score at r = .984 against our CDI. Any
naive dispersion feature is REJECT on the author's own evidence.

He does note the mitigation: restricted to a narrow frequency band (spoken BNC, frequencies
[2036, 5838]) the R² collapses to **0.086**. So dispersion is informative *at fixed frequency* — which
is exactly what his fix does.

### 3.4 DPnofreq — the fix, algorithm transcribed in full

Gries 2022 §3.2, four steps:

1. Compute the observed `DP` for word w (formula above).
2. Compute `upp` = the highest DP any word of that frequency can have = the DP that results from
   putting **all** occurrences of w in the **smallest** corpus part.
3. Compute `low` = the lowest DP any word of that frequency can have, by his **strategy 3**, a
   greedy bottom-up allocation (he rejects exhaustive combinatorics as needing ">31,500 GB" for
   10 tokens over 100 files, and rejects random simulation because "the ideal number of iterations
   is unknowable"). The greedy algorithm, from his worked example:
   - start with `hypothetical` = zero vector, one slot per part
   - place the first occurrence in the **largest** part
   - repeatedly compute `(hypothetical / word.freq) − sizes`, find the part with the **smallest**
     (most negative, i.e. most underrepresented) value, and place the next occurrence there
   - until all occurrences are allocated; then `low = Σ|hypothetical/Σhypothetical − sizes| / 2`
   He verifies this greedy result equals the combinatorial optimum on his toy cases (1/6 = 0.1666667,
   and 0.02 for `a`).
4. Min-max rescale the 3-vector (low, upp, obs) to [0,1]; the transformed observed value is
   `DPnofreq`. His R helper, verbatim: `zero.to.one <- function (x) { (y <- x - min(x))/max(y) }`

Worked reference values, Brown corpus, both words with frequency 37: `enormous` (in 36 parts) →
DPnofreq = **0.03638**; `staining` (in 1 part) → **0.99886**. Compare raw DP: 0.92799 and 0.99800 —
i.e. raw DP calls the maximally-even word "clumpy" purely because it is infrequent. That is the bug
DPnofreq fixes.

### 3.5 Gries 2022 uncertainty paper — this GROUNDS our K = 1.26

Gries 2022, "Toward more careful corpus statistics: uncertainty estimates for frequencies,
dispersions, association measures, and more", *Research Methods in Applied Linguistics* 1(1):100002,
DOI 10.1016/j.rmal.2021.100002. **Crossref reports CC BY 4.0** alongside the Elsevier TDM licences —
verified, so quotable and citable freely.

Verbatim, the passage that matters to us:

> "Many studies to date have argued that the bag-of-words model is inadequate (Church, 2000; Evert,
> 2006; Lijffijt et al., 2011). Consequently, regular parametric approaches (e.g., based on binomial
> distribution) to CIs are problematic, which includes the 'standard' prop.test or binom.test
> applications; similarly, bootstrapping with the word as a sampling unit is also problematic."

And the resolution:

> "the problem is not that point estimates, i.e., the me(di)ans, resulting from bootstrapping are
> problematic… Rather, it is the distribution of the frequencies as reflected in the shape/width of
> the histogram that is quite different. …However, bootstrapping approaches with linguistically more
> meaningful units of texts fare much better"

His worked demonstration: word-based CIs for *give* [405, 484] and *given* [327, 401] do **not**
overlap and support the hypothesis; the correct **text/file-based bootstrap** CIs **do** overlap,
"so massive that ≈50% of the blue bootstrapped values for given are of a kind that are observed for
the red bootstrapped values for give and vice versa, which makes it problematic to consider that the
original hypothesis is supported." Same data, opposite conclusion, purely from the resampling unit.

**How this lands on our K = 1.26.** Our `verify-min-text.md` §4b established K = 1.26 empirically from
LIWC's fixed-100-word Yelp corpus (median observed/binomial SD over 110 percentage variables; p10 =
1.05, p90 = 1.62), and separately established that the pooled design effects of 6.7 are a *length*
artifact, and that pooling gives `SE(brand mean) = s_doc/√K_docs`, not `√(p(1−p)/N_total)`.

Gries's paper says the same thing from the corpus-linguistics side and is the citation we were
missing: the binomial is wrong at the corpus level, the *word* is the wrong resampling unit, and the
*text/file* is the right one. Two important consequences:

1. **Our K = 1.26 is defensible exactly where we derived it and nowhere else.** It came from a
   fixed-length, single-document design (Yelp, 100 words each), so it is the right correction for
   *per-document* scoring. Gries's argument is about *corpus-level aggregates*, where the correct
   move is not a constant inflation factor at all but a document-level bootstrap. Our §7
   `s_doc/√K_docs` rule already does the right thing; K = 1.26 should be scoped in the code and docs
   to per-document intervals only, and must NOT be applied on top of the document-level SE.
2. **We should add a text-level bootstrap as the reporting default for brand-level numbers**, with
   the document as the resampling unit, and cite Gries 2022 for it. This is "better math for
   combining, comparing and reporting", i.e. goal (b), and it costs no new features and no new
   dimensions. This is the highest-value item in this note after the pinned LM.

Note also Gries 2022 uses `DKL` as his dispersion measure of choice, formula verbatim:

    D_KL(P || Q) = Σ_{i=1}^n P_i × log₂ (P_i / Q_i)
    DKL_norm = 1 − e^{−D_KL}

with P = proportions of the word's occurrences per part, Q = the parts' relative sizes. He states
DKL_norm correlates with DP_norm at **r = 0.928**, and that "it is the KLD measure that is least
correlated with frequency" (BNC: R² .6612 vs DP's .9243).

---

## 4. COMPRESSION-BASED MEASURES

### 4.1 NCD, exact definition and the normality axioms

Cilibrasi & Vitányi, "Clustering by Compression", arXiv:cs/0312044. Eq. 3.1 verbatim:

    NCD(x, y) = [ C(xy) − min{C(x), C(y)} ] / max{C(x), C(y)}

Theory basis: Li, Chen, Li, Ma & Vitányi 2004, "The Similarity Metric", *IEEE Trans. Inf. Theory*
50(12):3250–3264, DOI 10.1109/TIT.2004.838101 (verified). The ideal NID uses Kolmogorov complexity,
which is non-computable; NCD substitutes a real compressor.

Their Definition 3.2, a compressor C is **normal** if, up to an additive O(log n):
1. Idempotency: C(xx) = C(x)
2. Monotonicity: C(xy) ≥ C(x)
3. Symmetry: C(xy) = C(yx)
4. Distributivity: C(xy) + C(z) ≤ C(xz) + C(yz)

And their own stated caveat, verbatim: "The ε in the upper bound is due to imperfections in our
compression techniques, but for most standard compression algorithms one is unlikely to see an ε
above 0.1 (**in our experiments gzip and bzip2 achieved NCD's above 1, but PPMZ always had NCD at
most 1**)." They also flag that LZ-family stream compressors "are possibly not precisely symmetric."

### 4.2 MEASURED: gzip catastrophically violates idempotency past its window

`/tmp/it/ncd_probe.py`. NCD(x,x), which must be 0:

| input size (bytes) | gzip | bz2 | lzma |
|---|---|---|---|
| 2,000 | 0.0241 | 0.2170 | 0.0137 |
| 10,000 | 0.0299 | 0.2522 | 0.0102 |
| 32,000 | 0.0339 | 0.2689 | 0.0059 |
| 60,000 | **0.9508** | 0.2729 | 0.0039 |
| 200,000 | **0.9658** | 0.2661 | 0.0032 |

**gzip's NCD(x,x) jumps from 0.034 to 0.95 between 32 KB and 60 KB** — the DEFLATE 32 KB sliding
window. Past that, the compressor cannot see the repetition, C(xx) ≈ 2·C(x), and NCD → 1. A brand
corpus of 25,000 words is ~150 KB, i.e. **squarely in the broken regime**. bz2 has a constant ~0.26
idempotency error (its 900 KB block is large enough, but block-sorting still costs it). lzma is best
(≤0.014) and improves with size.

Asymmetry at 20 KB: gzip |NCD(x,y) − NCD(y,x)| = 0.0096; **bz2 = 0.00000**; lzma = 0.0021.

Determinism: all three bit-identical across 5 runs (gzip only with `mtime=0` — the default embeds a
timestamp in the header and is therefore **NOT deterministic**; this is a real trap).

Discrimination, same-doc vs cross-doc pairs at matched size (bz2):

| n bytes | same-doc | cross-doc | separation |
|---|---|---|---|
| 1,000 | 0.8212 | 0.8141 | **−0.0072** (wrong sign) |
| 5,000 | 0.8361 | 0.8810 | +0.0448 |
| 20,000 | 0.7553 | 0.9089 | +0.1536 |

**Below ~2,000 bytes (~350 words) NCD has no signal at all and can invert.** It works from ~5,000
bytes and is decent at 20,000.

### 4.3 Compression RATIO as a redundancy proxy: REJECT

From §2.3: gzip ratio drifts −29.3%, bz2 −37.5%, lzma −41.4% from 336 to 10,000 words. Compression
ratio is essentially a length meter. There is no published correction. **REJECT.**

### 4.4 Licence status

`gzip`, `bz2`, `lzma` are Python standard library — PSF licence, clean, and already a dependency by
virtue of using Python. Deterministic **conditional on**: `gzip.compress(data, 9, mtime=0)` (else the
header timestamp breaks reproducibility), pinned CPython, and pinned zlib (this venv: zlib 1.2.12 —
zlib is not part of CPython, it is a system library, so **the zlib version must be recorded in the
instrument hash**; a zlib upgrade can change output sizes). bz2 and lzma are bundled and safer.

### 4.5 Authorship-attribution literature

Verified to exist: Stamatatos 2009, "A survey of modern authorship attribution methods", *JASIST*
60(3):538–556, DOI 10.1002/asi.21001 — the standard survey covering compression methods.
Begleiter, El-Yaniv & Yona 2004, "On Prediction Using Variable Order Markov Models", *JAIR* 21:385–421,
DOI 10.1613/jair.1491 — the PPM/VMM basis. "Authorship Attribution Using Relative Compression",
DCC 2016, DOI 10.1109/dcc.2016.53. I did NOT read these in full, so I make **no claim about their
reported accuracies** — marked UNVERIFIED.

What I *can* cite from our own evidence base: Grieve 2007, "Quantitative Authorship Attribution: An
Evaluation of Techniques", *LLC* 22(3):251–270, DOI 10.1093/llc/fqm020 — the study we already use for
feature ranking — **does not include a compression-based method in its 34-method ranking**. So we have
no in-corpus evidence that compression beats what we ship, and we do have evidence that the
word+punctuation profile we already have ranks 1st of 34 at 63%.

---

## 5. PERPLEXITY UNDER A PINNED n-GRAM LM

### 5.1 First, a correction about textdescriptives

We ship textdescriptives (Apache-2.0, verified — I fetched the LICENSE file from the repo). Its
`information_theory` component computes `entropy`, `perplexity`, `per_word_perplexity`. **These are
NOT document entropy or LM perplexity.** Per the official docs: entropy is "the Shannon entropy of
the text using the `token.prob` as the probability of each token", i.e. spaCy's static *lexeme
unigram* probabilities from lookup tables — a corpus-frequency-weighted average, not a property of
the text's own distribution. It requires a lexeme-prob table (needs `en_core_web_lg`; NaN otherwise).
The docs also write `PPL(X) = e^{−H(X)}` while their worked example (H = 0.288195 → PPL = 1.334017)
is consistent with `e^{+H}` — an internal inconsistency in the docs. **Do not use these three fields.**
[INFERENCE: this is a doc bug, not a claim about the code, which I did not read.]

### 5.2 Smoothing: what the source actually recommends

Chen & Goodman 1996, "An Empirical Study of Smoothing Techniques for Language Modeling", ACL,
DOI 10.3115/981863.981904 (and the 1999 journal version, *Computer Speech & Language* 13(4):359–394,
DOI 10.1006/csla.1999.0128). Verbatim from the 1996 abstract and conclusion:

- "the relative performance of techniques depends greatly on training data size and n-gram order.
  For example, for bigram models produced from large training sets Church-Gale smoothing has superior
  performance, while **Katz smoothing performs best on bigram models produced from smaller data**."
- "We find that the two most widely used techniques, Katz smoothing and Jelinek-Mercer smoothing,
  perform consistently well across training set sizes for both bigram and trigram models, with Katz
  smoothing performing better on trigram models produced from large training sets and on bigram
  models in general."
- Their novel `average-count` and `one-count` methods "are superior to existing methods for trigram
  models".
- "sub-optimal parameter selection can significantly decrease performance."

**Note: modified Kneser-Ney is NOT the recommendation of the 1996 paper** — it is from the later
Chen & Goodman work. I did not verify the 1999 version's exact recommendation, so I mark
"modified KN is the overall winner" as UNVERIFIED and do not rely on it.

For us the parameter-tuning warning is the operative constraint: tuning λ on held-out data introduces
a fitting step that must itself be frozen. **Fixed, declared λ constants are more defensible for a
frozen instrument than tuned ones**, at some cost in fit quality. Jelinek-Mercer with pinned λ is
the right trade; it is also the only scheme whose determinism is trivially auditable. [INFERENCE]

### 5.3 MEASURED: this is the best result in the whole note

`/tmp/it/lm_probe.py`. Pinned interpolated Jelinek-Mercer **POS-trigram** LM, λ = (0.6, 0.3, 0.09,
0.01) for trigram/bigram/unigram/uniform, trained on the LIWC manual, scored on two held-out
documents. Cross-entropy in **bits per token** (length-normalised by construction).

Model: |V| = 18, N = 25,379, 226 bigram types, 1,421 trigram types.
Determinism: identical rebuild → 2.449625931100 vs 2.449625931100, **exactly equal**.

| N tokens | H(Tausczik) | H(arXiv) | difference |
|---|---|---|---|
| 100 | 2.5391 | 2.8156 | −0.2765 |
| 200 | 2.4838 | 2.8546 | −0.3708 |
| 336 | 2.4953 | 2.8078 | −0.3125 |
| 654 | 2.3830 | 2.7483 | −0.3652 |
| 2,000 | 2.4095 | 2.8044 | −0.3948 |
| 10,000 | 2.5213 | 2.7882 | −0.2669 |

**Drift 336 → 10,000: +1.04% and −0.70%.** That is MATTR-class stability (+0.7%), and it is the only
measure in this entire research family that achieved it. The between-document separation is present
and stable **from 100 tokens** (−0.28 bits at N = 100).

Why it works, and why it is not the same object as §1: cross-entropy against a **fixed external
model** is an average of per-token log-losses over a **fixed, bounded** event space. The support
does not grow with N. It is a mean, so it converges; it is not an entropy of an empirical
distribution, so Heaps' law does not attack it.

**Defensibility.** A pinned n-gram LM is deterministic (integer counts, declared λ, no RNG, no
optimiser, no provider), auditable (you can print the counts), and versionable (hash the count
tables). It satisfies constraints 6 and 7 completely. It is the closest thing in this family to a
drop-in.

### 5.4 MEASURED, adversarial: three corrections to the above

`/tmp/it/lm_validate.py`. I attacked my own best result and it came back weaker than §5.3 implies.
These corrections matter and must not be dropped.

**(a) The number is reference-relative, and the ranking can flip.** Cross-entropy on 2,000-token
windows, rows = reference corpus, cols = scored document:

| reference | taus | arx | liwc | induced ranking |
|---|---|---|---|---|
| LIWC manual | 2.4707 | 2.7542 | 2.8756 | taus < arx < liwc |
| Tausczik | 1.9131 | 2.7397 | 3.0106 | taus < arx < liwc |
| arXiv | 2.6976 | 2.5038 | 2.9292 | **arx < taus < liwc** |

Two of three references agree; the third puts its own document first (1.91 and 2.50 are the
self-scored diagonal — massively self-favouring, as expected). **The absolute value is meaningless
without naming the reference corpus, and the reference corpus must never contain the scored text.**
The instrument must enforce reference/target disjointness or the number is circular.

**(b) It is NOT as independent of formality as §1.5 suggested.** At 654 words, n = 240 windows:

    r(LM cross-entropy, CDI proxy) = −0.563          r(LM cross-entropy, MATTR-50) = −0.252

r = −0.563 is well below our 0.8 disqualification line, so it survives constraint 4 — but it shares
~32% of its variance with formality. It is a *partly* independent dimension, not a fully independent
one. Do not oversell it. (H(UPOS) at r = −0.199 is actually the *more* formality-independent of the
two, which is an argument for keeping one POS entropy alongside it.)

**(c) The per-window noise is large, so the honest length gate is thousands of words, not 100.**
Between-window SD barely improves with window size (it is dominated by real within-document style
variation, not estimation error):

| window N | mean | SD across windows | 95% CI half-width |
|---|---|---|---|
| 100 | 2.4778 | 0.4152 | 0.814 bits |
| 336 | 2.4347 | 0.3736 | 0.732 bits |
| 654 | 2.4688 | 0.3603 | 0.706 bits |
| 1,000 | 2.4755 | 0.3471 | 0.680 bits |

The between-document effect is only ~0.3 bits, but a single 336-word window has a ±0.73-bit interval.
**A single asset cannot be scored.** `/tmp/it/lm_nreq.py`, two-sample requirement
`1.96·√2·sd/√K < effect`:

| window | to resolve 0.30 bits | to resolve 0.40 bits |
|---|---|---|
| 336 tok | K = 12 windows ≈ **4,032 tokens** | K = 7 ≈ 2,352 tokens |
| 654 tok | K = 12 ≈ 7,848 tokens | K = 7 ≈ 4,578 tokens |

**So: realistic minimum ≈ 4,000 words for a brand-level estimate**, and it must be reported as a mean
over windows with a document-level bootstrap interval (per §3.5), not as a single number. The "signal
present at 100 tokens" claim in §5.3 is about the *mean* over 30 draws, not about a single 100-token
text — I was reading my own table too generously and am correcting it here.

This is still the best member of the family: it is the only one that is length-*flat* (+1.0%), which
means pooling windows actually helps, whereas for word entropy or Zipf β pooling more text moves the
target.

**Two further caveats.**
1. My probe used POS tags. **A word-level pinned LM would be a topic detector, not a style
   detector** — it would fire on vocabulary, which is exactly the confound our discriminant-validity
   protocol (fit on product pages, test on release notes) exists to catch. Keep it on the POS/tag
   sequence, or on function words only. [INFERENCE, but it follows directly from the topic-confound
   reasoning already in our design.]
2. This measures distance from *the reference corpus*, so it inherits the reference corpus's
   register. That is a feature (we already build a reference corpus because no LIWC corpus is
   marketing copy) but it means the number is only interpretable relative to a declared, versioned
   reference — it is not an absolute property of the text.

---

## 6. REPETITION AND SELF-SIMILARITY

### 6.1 MEASURED: the whole family collapses into sentence length

`/tmp/it/rhythm_cohesion.py`, 300 windows of 40 sentences, Pearson r:

|  | meanL | sdL | cvL | ACF1 | MADsucc | Overlap | repRate |
|---|---|---|---|---|---|---|---|
| meanL | 1.000 | 0.774 | −0.646 | 0.634 | **−0.878** | **0.899** | **0.884** |
| sdL | 0.774 | 1.000 | −0.046 | 0.601 | −0.453 | 0.587 | 0.526 |
| cvL | −0.646 | −0.046 | 1.000 | −0.205 | **0.824** | −0.699 | −0.763 |
| ACF1 | 0.634 | 0.601 | −0.205 | 1.000 | −0.658 | 0.538 | 0.435 |
| Overlap | 0.899 | 0.587 | −0.699 | −0.852 | 1.000 | 1.000 | 0.882 |
| repRate | 0.884 | 0.526 | −0.837 | 0.435 | −0.837 | 0.882 | 1.000 |

- **Adjacent-sentence lexical overlap correlates r = 0.899 with mean sentence length.** Longer
  sentences contain more content words, so they overlap more. It is a sentence-length proxy wearing a
  cohesion costume. **REJECT** on our constraint 4.
- **Lexical repetition rate (1 − V/N) correlates r = 0.884 with mean sentence length and r = −0.763
  with cv.** Also a length proxy, and it is raw-TTR arithmetic, which our design already forbids
  ("never raw TTR"). **REJECT.**
- Mean absolute successive difference r = −0.878 with meanL, +0.824 with cvL. **REJECT.**
- Lag-1 autocorrelation of sentence length: r = 0.634 with meanL, 0.601 with sdL — better, but see below.

### 6.2 "Copywriters vary sentence length" — is there a published measure beyond SD?

I looked, and I want to be direct: **I did not find a validated published measure of sentence-length
*variation* as a style construct.** OpenAlex searches for sentence-length autocorrelation /
variability in stylometry returned nothing usable. What I found instead is negative evidence from
within our own corpus, and it is strong.

Grieve 2007 Table 2 (transcribed in our `_extract-grieve.md`) tested sentence-length measures across
40/20/10/5/4/3/2 candidate authors:

    Sentence-length profile, ten words, 1–30 words:   8 | 14 | 24 | 38 | 45 | 54 | 70
    Sentence-length profile, 25 chars, 1–300 chars:  12 | 20 | 31 | 46 | 53 | 62 | 74
    (best method in the study, word+punctuation:     63 | 72 | 80 | 87 | 89 | 92 | 95)

Grieve's verbatim commentary: "The first three algorithms, which are based on the value of a single
measurement of average word- or sentence-length, would appear to be of **little use to investigators
of authorship**." And his diagnosis of *why*: "a text is composed of far more words than sentences,
and hence any measurement of word-length will be based on far more observations than any measurement
of sentence-length."

That diagnosis is the whole problem in one sentence. **Sentences are a scarce observation.** A
654-word text has ~50 sentences. Any second-moment statistic on 50 observations, let alone an
autocorrelation, is noise.

### 6.3 MEASURED: and every scale-free variation measure drifts badly

I tried the standard scale-free dispersion statistics specifically to see whether any of them is
length-stable, since a good one would at least be honest:

| n sentences | sd(L) | cv(L) | von Neumann ratio | Gini | quartile coef. disp. |
|---|---|---|---|---|---|
| 30 | 7.17 | 0.6639 | 2.1687 | 0.3418 | 0.4293 |
| 80 | 8.21 | 0.7136 | 2.1393 | 0.3606 | 0.4444 |
| 200 | 7.68 | 0.8245 | 1.9571 | 0.4070 | 0.5231 |
| 800 | 10.98 | 0.9250 | 1.0937 | 0.4621 | 0.6120 |

Drift 30 → 800 sentences: **sd +53.1%, cv +39.3%, von Neumann ratio −49.6%, Gini +35.2%, QCD +42.6%.**

Everything drifts, including the ones that are scale-free by construction (Gini, QCD, cv). The reason
is that the sentence-length distribution is heavy-tailed, so larger samples keep discovering longer
sentences and the spread keeps growing — the same unbounded-support pathology as word entropy.

**Verdict for the whole of §6: nothing here is shippable.** We already ship the sentence-length
*distribution* (binned), which Grieve's evidence says is the right move (binned profiles 12% vs 6%
for the mean), and which does not pretend to be a single stable scalar. That is the correct
treatment of this construct and we already have it.

---

## 7. SUMMARY TABLE: minimum length and length-monotonicity

MEASURED drift is 336 → 10,000 words unless noted. "Monotone in length" = drifts systematically.

| Candidate | Min length | Drift | Monotone? | Verdict |
|---|---|---|---|---|
| **Pinned POS n-gram cross-entropy** | **~4,000 w** (§5.4c) | **+1.0%** | **No** | **ship-after-validation** |
| Text-level bootstrap (reporting method) | ≥10 docs | n/a | n/a | **ship-now** (method, not feature) |
| DPnofreq / DKL_norm (corpus-level) | 25k words + ≥20 docs | n/a (needs parts) | n/a | promising-needs-work |
| H(UPOS) with Chao–Shen | ~336 w | +4.7% | mildly | promising-needs-work |
| H(XPOS) with Chao–Shen | ~336 w | +4.1% | mildly | promising (pick one, not both) |
| H(POS bigram) | ~654 w | +8.7% | yes | reject (r = .988 with H_UPOS) |
| H(POS bigram \| unigram) | — | +14.5% | yes | reject |
| Heaps / Herdan exponent | ~1,000 w | −8.1% | yes | reject (MTLD already ships) |
| Zipf exponent (discrete MLE) | ~1,000 w | −22.2% | yes | reject |
| NCD (bz2 or lzma) | ~5,000 B ≈ 900 w | n/a (pairwise) | no signal <2kB | promising-needs-work |
| NCD (gzip) | — | breaks >32 KB | — | **reject** |
| Compression ratio | — | −29% to −41% | yes | reject |
| Word Shannon entropy (any estimator) | — | +22.6% best case | yes | **reject** |
| Adjacent-sentence lexical overlap | — | — | — | reject (r = .899 w/ meanSentL) |
| Lexical repetition rate 1−V/N | — | — | — | reject (r = .884 w/ meanSentL; raw TTR) |
| Sentence-length ACF1 / VNR / Gini / QCD | — | 35–53% | yes | reject |
| NSB entropy | — | — | — | reject (external unpinnable binary) |
| Miller–Madow correction | — | — | — | reject (author-stated ineffective) |
| textdescriptives entropy/perplexity fields | — | — | — | **reject** (lexeme probs, not this construct) |

---

## 8. Licence register (all checked, not assumed)

| Asset | Licence | How verified |
|---|---|---|
| Clauset, Shalizi & Newman 2009 | no Crossref licence; arXiv 0706.1062 available | Crossref + arXiv fetch |
| Moreno-Sánchez et al. 2016 | **CC BY 4.0** | Crossref `license` field |
| Altmann et al. 2009 | **CC BY 4.0** | Crossref `license` field |
| Bentz et al. 2017 (*Entropy*) | **CC BY 4.0** | Crossref `license` field |
| Gries 2022 RMAL (uncertainty) | **CC BY 4.0** (+ Elsevier TDM) | Crossref `license` field |
| Gries 2008 IJCL (DP) | Benjamins, all rights reserved | PDF footer: "© 2008. John Benjamins… All rights reserved" |
| Gries 2022 JSLS (DPnofreq) | Benjamins, all rights reserved | PDF footer |
| Gries 2020 handbook chapter | Springer, not open | Crossref |
| Katz 1996 NLE | cambridge.org/core/terms | Crossref |
| Chen & Goodman 1999 CSL | Elsevier TDM user licence | Crossref |
| Li et al. 2004 (Similarity Metric) | IEEE licence | Crossref |
| Hausser & Strimmer 2009 | arXiv 0811.3579, no explicit licence | OpenAlex locations |
| Grassberger 2003 | arXiv physics/0307138, no explicit licence | arXiv fetch |
| textdescriptives | **Apache-2.0** | fetched repo LICENSE file |
| spaCy `en_core_web_sm` 3.8.0 | **MIT** | `pip show` |
| CRAN `entropy` package | **GPL (≥3)** | CRAN index page |
| Python `gzip`/`bz2`/`lzma` | PSF (stdlib) | stdlib |
| zlib (system lib behind gzip) | zlib licence | must be version-recorded |

**Important:** all *formulas* above are mathematical facts published in the literature and are not
themselves copyrightable; the Benjamins/Cambridge/Elsevier/IEEE restrictions bar redistributing the
*papers*, not implementing the *methods*. No proposal here needs a lexicon, a licensed word list, or
any data asset — which makes this family the cleanest we have looked at. The GPL on CRAN `entropy` is
irrelevant so long as we implement Chao–Shen from the published formula rather than porting their R
code; **do not copy that R source.**

## 9. What I could not verify

- Katz 1996 k-mixture formula (paywalled; did not obtain; did not reconstruct from memory).
- Goh & Barabási 2008 burstiness B = (σ−m)/(σ+m) (PDF text extraction failed on the definition).
- Bentz et al. 2017's specific estimator choice for word entropy. I recovered the abstract (see §1.3)
  which confirms text-size dependence is the central problem, but **not** which of ML / Miller-Madow /
  Chao-Shen / shrinkage / NSB they settled on. Retrieval attempts that all failed: MDPI HTML and both
  PDF endpoints (403), preprints.org mirror (HTML not PDF), Semantic Scholar OA link (same dead
  mirror), Zurich ZORA repository (no PDF href), Unpaywall (`is_oa: null`), EuropePMC, ResearchGate
  (403). Since we are rejecting word entropy anyway, this gap no longer blocks a decision — it would
  only matter if we later revisited word entropy, at which point institutional access is the answer.
- Whether modified Kneser-Ney is the Chen & Goodman 1999 overall recommendation.
- Reported accuracies of any compression-based authorship-attribution paper.
- Whether the Gries DPnofreq validation against MALD reaction times *succeeded* — I read his setup
  and his hedge ("I would actually already have considered the new measure somewhat of a success…",
  "the forests involving the new measure [don't] 'blow all other…'") but not the final effect sizes.
