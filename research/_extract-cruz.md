# Extraction: Cruz, Leonhardt & Pezzuti (2017), "Second Person Pronouns Enhance Consumer Involvement and Brand Attitude"

**Source file:** `<PAPERS_DIR>/j.intmar.2017.05.001.pdf`
**Citation:** *Journal of Interactive Marketing* 39 (2017) 104–116. doi:10.1016/j.intmar.2017.05.001. 13 pages.
**Extraction method:** `pdftotext -layout` for body text; `pdftoppm -r 300` + visual read of pages 4, 5, 7, 8, 10, 11, 12 for the three path diagrams (Figs. 2, 3, 5), which are raster images and do not extract as text.

**Note on notation:** `pdftotext` renders the PDF's `<` glyph as `b` (ligature artifact). All `p b .05` in the raw text are `p < .05`. I have restored `<` throughout and verified against the rendered page images.

---

## 0. Structural inventory — what tables and figures exist

| Element | Page | Contents | Extractable as text? |
|---|---|---|---|
| Table 1 | 107 (PDF p.4) | Descriptive statistics of field data (per-brand post counts, % with second person pronoun, average word count) | Yes |
| Fig. 1 | 110 (PDF p.7) | Study 2 stimulus screenshot (Facebook post image) | No — image |
| Fig. 2 | 110 (PDF p.7) | Study 2 simple mediation path diagram | No — read visually |
| Fig. 3 | 111 (PDF p.8) | Study 2 serial mediation path diagram | No — read visually |
| Fig. 4 | 111 (PDF p.8) | Study 3 stimulus screenshot (blog image) | No — image |
| Fig. 5 | 113 (PDF p.10) | Study 3 moderated mediation conceptual model — **boxes and arrows only, NO coefficients printed** | No — read visually |
| Appendix A | 114 | Four Study 2 stimuli screenshots | No — image |
| Appendix B | 114 | Full item wording: involvement, self-referencing, brand attitude, collectivism scales | Yes |
| Appendix C | 115 | Four Study 3 blog stimuli screenshots | No — image |

**CRITICAL ABSENCE: `Table 1` is the ONLY table in the paper.** There is no results table, no regression table, no correlation matrix, no descriptives table for Studies 2 or 3. All inferential statistics are reported inline in prose plus the three path diagrams. My grep for `Table` returns only three hits (the Table 1 header, its caption, and one in-text reference).

**CRITICAL ABSENCE: the paper reports NO standardised effect sizes anywhere.** Grep for `eta`, `η`, `Cohen`, `partial`, `R2`, `R^2`, `variance explained`, `effect size` returns zero substantive hits. The paper reports only F, t, B (unstandardised), p, means, SDs/SEs, and bootstrap confidence intervals. Any effect-size figure below marked *[MY COMPUTATION]* is mine, not the paper's.

---

## 1. TARGET 1 — ALL EFFECT SIZES, ALL STUDIES

### 1.1 Table 1 (verbatim transcription, complete — page 107)

> Table 1
> Descriptive statistics of field data.

| Brand name | Total brand posts | % brand posts with second person pronoun | Average word count |
|---|---|---|---|
| Allstate | 440 | 32% | 17.49 |
| Citibank | 295 | 21% | 29.72 |
| Farmers | 500 | 44% | 26.58 |
| McDonalds | 341 | 21% | 15.47 |
| Monster Energy | 500 | 14% | 22.24 |
| North Face | 500 | 16% | 41.51 |
| Olympic Games | 500 | 10% | 37.77 |
| Reebok | 258 | 24% | 18.16 |
| Samsung Mobile | 396 | 18% | 17.64 |
| Skittles | 394 | 25% | 13.45 |

Nothing omitted. The table has no totals row; the row counts sum to 4,124 (my arithmetic: 440+295+500+341+500+500+500+258+396+394 = 4,124, which matches the stated N).

*[MY OBSERVATION]* Table 1 has no standard errors, no per-brand outcome statistics, and no per-brand pronoun-effect estimates. Per-brand % ranges from **10% (Olympic Games) to 44% (Farmers)** — a 4.4× spread. Average word count ranges from **13.45 (Skittles) to 41.51 (North Face)** — a 3.1× spread. There is no reported analysis of whether the two covary (see §4).

### 1.2 Study 1 (field study) — inferential results, verbatim

Sample: **N = 4,124 brand posts** from **10 brands**, Facebook, June 30 2013 – June 30 2014 ("13 months" per the paper — note that stated span is 12 calendar months; the paper says 13 months twice).

**Primary model — composite involvement (one-factor ANCOVA; covariates = brand, post content, word count):**

> "The model revealed a significant effect of second person pronoun on consumer involvement with the brand post (F(1, 4,119) = 49.79, p < .001). As predicted, brand posts that contained a second person pronoun were associated with higher consumer involvement (M = 2.64, SE = .04) than were those without a second person pronoun (M = 2.44, SE = .02). Each of the control variables also had significant effects on consumer involvement (ps < .001)."

**Secondary models — likes, shares, comments separately (one-factor ANCOVAs; same covariates, all log-transformed):**

| Outcome (log-transformed) | Pronoun PRESENT | Pronoun ABSENT | F | p |
|---|---|---|---|---|
| Composite involvement (likes+shares+comments summed, then logged) | M = 2.64, SE = .04 | M = 2.44, SE = .02 | F(1, 4,119) = 49.79 | p < .001 |
| Like score | M = 2.48, SD = 1.07 | M = 2.37, SD = 1.26 | F(1, 4,119) = 28.61 | p < .001 |
| Share score | M = 1.11, SD = .86 | M = .94, SD = .88 | F(1, 4,119) = 75.43 | p < .001 |
| Comment score | M = 1.62, SD = .85 | M = 1.21, SD = 1.02 | F(1, 4,119) = 117.92 | p < .001 |

(The composite row reports SE; the three component rows report SD — that is the paper's own inconsistency, transcribed as printed.)

Covariates: "brand, post content, and word count were included as covariates and had significant main effects (ps < .001) on the dependent variable of interest in each model." **No covariate coefficients, F values, or directions are reported for any covariate in any model.**

**Raw field descriptives (verbatim):**
- Post composition: "7.7% (n = 317) included only text, 9.2% (n = 378) included text and a link ..., 9.3% (n = 385) included text and a video, and 73.8% (n = 3,044) included text and an image."
- Word count: "Brand posts varied in their word count (range: 1 to 199, M = 24.39, SD = 15.82)."
- Likes: "total of 20,692,838 'likes' ... (range: 0 to 544,632, M = 5,017.66, SD = 23,258.61, Skewness = 14.02)."
- Shares: "total of 844,690 'shares' ... (range: 0 to 26,953, M = 204.82, SD = 932.08, Skewness = 14.49)."
- Comments: "total of 452,557 'comments' ... (range: 0 to 20,563, M = 109.74, SD = 699.88, Skewness = 17.74)."
- Composite DV skew before transform: "Skewness = 14.02, SE = .04".
- Pronoun base rate: "The majority, 77.7% (n = 3,203), of the brand posts did not contain a second person pronoun, whereas 22.3% (n = 921) did contain a second person pronoun."

**Study 1 measures NO brand attitude.** Brand attitude does not appear as an outcome anywhere in Study 1. The paper is explicit that "Consumer involvement is difficult to directly assess using field data" and that likes/shares/comments are "a behavioral proxy for consumer involvement." So target 1's "effect on brand attitude" is **absent for Study 1**.

*[MY COMPUTATION — not in the paper]* Converting the reported F to partial eta-squared via η²ₚ = F/(F+df_error):

| Outcome | F(1, 4119) | η²ₚ [mine] | approx. r [mine] | approx. Cohen's d [mine] |
|---|---|---|---|---|
| Composite involvement | 49.79 | .0119 | .109 | 0.220 |
| Likes | 28.61 | .0069 | .083 | 0.167 |
| Shares | 75.43 | .0180 | .134 | 0.271 |
| Comments | 117.92 | .0278 | .167 | 0.339 |

So the field effect is **on the order of 0.7%–2.8% of variance**; d ≈ 0.17–0.34. The paper never states this. This is a *small* effect obtained at very large n, which is why every p is < .001.

*[MY OBSERVATION — apparent df error in the paper]* Error df is reported as **4,119** in all four models, i.e. 4,124 − 5. But the stated covariate set is 10 brand dummies (9 df), 4 post-content categories (3 df), and word count (1 df) = 13 covariate df, plus the pronoun factor (1 df) and intercept. Correct error df should be approximately **4,109**, not 4,119. 4,119 is what you get from N − 1 − 4 (one factor + word count + ~2 others). Either the covariates were not entered as the paper describes, or the df are misreported. This does not materially change the p-values but it means the reported models cannot be exactly reconstructed from the text. **Flagged as unresolvable from the paper.**

*[MY OBSERVATION — log base unspecified]* The composite involvement means are 2.64 vs 2.44 on a log scale of unspecified base. If log₁₀, the back-transformed ratio is 10^0.20 ≈ **1.58×** (≈58% more total engagement). If natural log, e^0.20 ≈ **1.22×** (≈22%). The paper never states the base and never back-transforms. **The practically-meaningful magnitude of the headline field result is therefore not recoverable from the paper.**

### 1.3 Study 2 — experiment, MTurk

Sample: **N = 208** ("A total of 208 participants were recruited through Amazon's Mechanical Turk in exchange for a small payment (age range = 20 to 73, M = 37.21, SD = 11.46; 50.5% female). All participants were located in the United States and their primary language was English.")
Design: 2 (second person pronoun: present, absent) × 2 (study replicate: version 1, version 2) between subjects. ≈52/cell *[my inference from 208/4]*.
Stimuli, verbatim: "Maximize your savings!," "Maximize savings!," "Save your money.," or "Save money." — from a fictitious company "Universal Inc."
Reliabilities: self-referencing 7 items alpha = .92; involvement 10 items (Zaichkowsky 1994) alpha = .97; brand attitude alpha = .96.

**2 × 2 ANOVA on consumer involvement:**

| Effect | Statistic | p |
|---|---|---|
| Second person pronoun (present M = 3.59 vs absent M = 3.00) | F(3, 204) = 5.21 | p < .05 |
| Study replicate version | F(3, 204) = .61 | p = .43 |
| Pronoun × replicate interaction | F(3, 204) = .38 | p = .54 |

*[MY OBSERVATION — apparent df error]* The numerator df of **3** is wrong for a single effect in a 2×2 ANOVA; each of these three effects should be F(1, 204). The paper reports the *model* df (3) with each effect's F. Same pattern recurs throughout Study 3. Transcribed as printed; the F values themselves are presumably the correct single-df F's.

*[MY COMPUTATION]* Involvement mean difference = 3.59 − 3.00 = **0.59 scale points on a 7-point scale**. Using F(1,204) = 5.21: η²ₚ ≈ .0249, d ≈ **0.32**.

**Simple mediation, Hayes (2013) model 4 — Fig. 2 (read visually from the rendered figure):**

```
                    Self-Referencing
              A = .59*  ↗            ↘  B = .92***
Second Person Pronoun ─────────────────→ Involvement
(0 Absent, 1 Present)      C  = .04
                           C' = .58*
```

| Path | Coefficient (unstandardised) | t | p |
|---|---|---|---|
| A: pronoun → self-referencing | B = .59 | t = 2.44 | p < .01 |
| B: self-referencing → involvement | B = .92 | t = 24.60 | p < .001 |
| C: pronoun → involvement, controlling for self-referencing (labelled "C" in Fig. 2) | .04 | t = .34 | p = .73 |
| C': pronoun → involvement, total (labelled "C'" in Fig. 2) | .58 | not reported | p < .05 (from asterisk) |
| Indirect effect | B_ab = .05 | — | bias-corrected 95% CI: **.12 to .98**, 10,000 bootstrap samples |

Verbatim: "the presence (vs. absence) of second person pronoun exerted a positive effect on self-referencing (B = .59, t = 2.44, p < .01) and self-referencing exerted a positive effect on consumer involvement (B = .92, t = 24.60, p < .001). A bias-corrected confidence interval for the indirect effect (B_ab = .05) based on 10,000 bootstrap samples was completely above zero (.12 to .98). Moreover, there was no evidence that second person pronoun influenced consumer involvement independent of its effect on self-referencing (c = .04, t = .34, p = .73)."

*[MY OBSERVATION — internal inconsistency in the paper, two of them]*
1. **The reported indirect point estimate B_ab = .05 lies OUTSIDE its own reported confidence interval [.12, .98].** That is impossible.
2. A × B = .59 × .92 = **.5428**. The indirect effect should be ≈ **.54**, which does sit inside [.12, .98]. `.05` is almost certainly a typo for `.54`. Also .04 (direct) + .54 (indirect) = .58 = the reported total C'. So **the correct indirect effect is .54, and `.05` is a typographical error.** Treat `.05` as untrustworthy.
3. **The paper's C / C' labelling is inverted relative to convention.** Conventionally *c* is the total effect and *c′* is the direct effect. Here the text's "c = .04, t = .34, p = .73" is explicitly described as the effect "independent of its effect on self-referencing" — i.e. the *direct* effect — and the figure labels it C, while labelling the total effect C'. Same convention in Fig. 3. Anyone quoting "c" from this paper must check which they mean.

**Serial mediation, Hayes (2013) model 6 — Fig. 3 (read visually from the rendered figure at 300 dpi):**

```
       Self-Referencing ── B = .92*** ──→ Involvement
    A = .59* ↗        ╲ .32***          ╲ D = .41***
Second Person Pronoun ┄┄┄ .04 ┄┄┄┄┄┄┄┄┄→ ↘
(0 Absent, 1 Present) ┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄→ Brand Attitude
                        C  = .16
                        C' = .59**
```

| Path | Coefficient | t | p |
|---|---|---|---|
| A: pronoun → self-referencing | .59 | 2.44 (from text) | * (p < .05 per figure legend; text says p < .01) |
| B: self-referencing → involvement | .92 | 24.60 (from text) | *** p < .001 |
| self-referencing → brand attitude (figure-only, unlabelled letter) | .32 | not reported | *** p < .001 |
| D: involvement → brand attitude | .41 | t = 4.23 | p < .001 |
| pronoun → involvement (dashed) | .04 | .34 (from text) | ns |
| C: pronoun → brand attitude, direct | .16 | t = .26 | p = .26 |
| C': pronoun → brand attitude, total | .59 | not reported | ** p < .01 |
| Serial indirect effect pronoun → self-referencing → involvement → brand attitude | **B_abd = .22** | — | bootstrap **C.I.: .05 to .47** |

Verbatim: "The direct effect of consumer involvement on brand attitude was significant (B = .41, t = 4.23, p < .001) and a bootstrap analysis revealed that the indirect effect of second person pronoun on brand attitude, through self-referencing and then through consumer involvement was significant (B_abd = .22, C.I.: .05 to .47), supporting H2. The results also suggest that second person pronoun has no direct effect on brand attitude after accounting for self-referencing and consumer involvement (c = .16, t = .26, p = .26)."

*[MY COMPUTATION]* A × B × D = .59 × .92 × .41 = **.2226 ≈ .22**. Internally consistent — unlike the Fig. 2 indirect effect. Bootstrap sample count is not stated for this model (only for the Fig. 2 model, where it was 10,000). Whether the CI is 95% is also not stated for this model.

*[MY OBSERVATION]* The `.32***` path (self-referencing → brand attitude) is **never mentioned in the body text** — it exists only in Fig. 3. Note that the total effect on brand attitude (.59) exceeds the reported serial indirect effect (.22) plus the direct effect (.16) = .38; the remaining ≈.21 flows through the single-step self-referencing → brand attitude path (.59 × .32 = .189 *[my computation]*). The paper does not decompose this.

*[MY OBSERVATION]* Study 2 reports **no simple mean-comparison ANOVA of pronoun on brand attitude.** The only Study 2 brand-attitude estimate is the total effect C' = .59, p < .01 from Fig. 3. There are no brand attitude cell means for Study 2.

### 1.4 Study 3 — experiment, Prolific Academic

Sample: **N = 199 final** (212 recruited *[my inference: 199 + 13 excluded]*). "Thirteen participants failed the IMC and were excluded from subsequent analyses. Excluding these thirteen participants did not appreciably change the results. The final sample consisted of 199 participants from the U.S. (M_age = 32.2, range: 18–71, 40% female)."
Design: 2 (second person pronoun: present, absent) × 2 (message frame: positive, negative) between subjects, **collectivism measured as a continuous variable**. ≈50/cell *[my inference]*.
Stimulus: a blog post promoting a fictitious cloud storage service ("Cloudscaling"). Manipulation was minimal and lexical: "Think of all the valuable information that is saved on **your** computer" vs "... saved on **the** computer."
Reliabilities: involvement alpha = .95; brand attitude alpha = .95; collectivism 6 items (Yoo, Donthu & Lenartowicz 2011 CVSCALE) alpha = .93.

**2 × 2 ANOVA on BRAND ATTITUDE:**

| Effect | Cell means | Statistic | p |
|---|---|---|---|
| Second person pronoun | present M = 4.62 vs absent M = 4.23 | F(3, 195) = 3.78 | p < .05 |
| Message frame | not reported | F(3, 195) = 0.03 | p = .86 |
| Pronoun × frame interaction | — | F(3, 195) = 0.40 | p = .53 |

*[MY COMPUTATION]* Brand attitude difference = 4.62 − 4.23 = **0.39** on a 7-point scale. Using F(1,195) = 3.78: η²ₚ ≈ .0190, d ≈ **0.28**.

**ANOVA on CONSUMER INVOLVEMENT (pronoun + mean-centred collectivism + interaction as continuous predictors):**

| Effect | Cell means | Statistic | p |
|---|---|---|---|
| Second person pronoun | present M = 4.31 vs absent M = 3.93 | F(3, 195) = 4.11 | p < .05 |
| Collectivism (main effect) | — | F(3, 195) = 9.82 | p < .01 |
| **Pronoun × collectivism interaction** | — | **F(3, 195) = 4.84** | **p < .05** |

*[MY COMPUTATION]* Involvement difference = 4.31 − 3.93 = **0.38**. Using F(1,195) = 4.11: η²ₚ ≈ .0206, d ≈ **0.29**. Interaction F(1,195) = 4.84: η²ₚ ≈ .0242.

### 1.5 Consolidated effect-size summary across studies

| Study | N | Pronoun → INVOLVEMENT | Pronoun → BRAND ATTITUDE |
|---|---|---|---|
| 1 (field, Facebook) | 4,124 posts / 10 brands | F(1, 4,119) = 49.79, p < .001; log-M 2.64 (SE .04) vs 2.44 (SE .02). η²ₚ ≈ .012, d ≈ 0.22 *[mine]* | **NOT MEASURED** |
| 2 (MTurk experiment) | 208 people | F(3, 204) = 5.21, p < .05; M 3.59 vs 3.00 (Δ = .59 on 7-pt). Total effect C' = .58, p < .05. Direct effect after self-referencing: .04, ns. d ≈ 0.32 *[mine]* | Total effect C' = .59, p < .01; direct .16, ns; serial indirect B_abd = .22 [.05, .47]. No cell means reported. |
| 3 (Prolific experiment) | 199 people | F(3, 195) = 4.11, p < .05; M 4.31 vs 3.93 (Δ = .38 on 7-pt). Regression B = .39, t = 2.03, p < .05. d ≈ 0.29 *[mine]* | F(3, 195) = 3.78, p < .05; M 4.62 vs 4.23 (Δ = .39 on 7-pt). d ≈ 0.28 *[mine]* |

Bottom line: **every effect in the paper is small.** d ≈ 0.22–0.34 in the field; d ≈ 0.28–0.32 in the experiments; ≤ 2.8% of variance anywhere. No study reports a large effect.

---

## 2. TARGET 2 — THE COLLECTIVISM MODERATION (Study 3 only)

### 2.1 The interaction statistics, verbatim

**ANOVA form:** "The main effect of collectivism was also significant (F(3, 195) = 9.82, p < .01), as was the interaction (F(3, 195) = 4.84, p < .05)."

**Regression form (moderated mediation, Hayes 2013 model 8):**
- Pronoun coded **−0.5 for absent, 0.5 for present**
- Consumer involvement = mediator (mean-centred)
- Brand attitude = DV
- Collectivism (mean-centred) predicts involvement, plus a collectivism × pronoun interaction term

| Predictor of consumer involvement | B | t | p |
|---|---|---|---|
| Second person pronoun | **.39** | 2.03 | p < .05 |
| Collectivism | **.23** | 3.10 | p < .01 |
| **Pronoun × collectivism interaction term** | **−.33** | **−2.20** | **p < .05** |
| Consumer involvement → brand attitude | **.84** | 19.85 | p < .001 |

Verbatim: "The results show that second person pronouns exerted a positive effect on consumer involvement (B = .39, t = 2.03, p < .05), as did collectivism (B = .23, t = 3.10, p < .01). ... the effect of second person pronouns on consumer involvement depended on the participants' level of collectivism (interaction term: B = −.33, t = −2.20, p < .05). Moreover, consumer involvement exerted a positive effect on brand attitude (B = .84, t = 19.85, p < .001)."

### 2.2 Direction: NEGATIVE. Higher collectivism kills the effect.

Interaction sign is **negative (B = −.33)**. The pronoun→involvement slope declines as collectivism rises.

### 2.3 Spotlight analysis (Spiller et al. 2013) — pronoun → INVOLVEMENT at three collectivism levels

| Collectivism level | B | t | p |
|---|---|---|---|
| Low (1 SD below mean) | **.81** | 2.99 | p < .01 |
| Moderate (at mean) | **.39** | 2.03 | p < .05 |
| High (1 SD above mean) | **−.04** | −0.15 | **p = .88 (null)** |

Verbatim: "The results indicate that the presence of second person pronouns had a positive effect on consumer involvement for participants that ranked low (B = .81, t = 2.99, p < .01) and moderate on collectivism (B = .39, t = 2.03, p < .05), but not for those that ranked high on collectivism (B = −.04, t = −0.15, p = .88)."

### 2.4 Conditional INDIRECT effects on brand attitude (through involvement)

| Collectivism level | B_ab | 95% bias-corrected C.I. | Verdict |
|---|---|---|---|
| Low (−1 SD) | **.67** | **.20 to 1.17** | entirely above zero — significant |
| Moderate (mean) | **.32** | **.01 to .64** | entirely above zero — significant, but the lower bound is .01, i.e. **barely** |
| High (+1 SD) | **−.03** | **−.48 to .43** | straddles zero — **null** |

### 2.5 Conditional DIRECT effects on brand attitude (controlling for involvement) — all null

| Collectivism level | c | t | p |
|---|---|---|---|
| Low | .23 | 1.37 | p = .17 |
| Moderate | .07 | .57 | p = .57 |
| High | −.10 | −.59 | p = .55 |

Paper's conclusion, verbatim: "these results indicate that second person pronouns only affect brand attitude for consumers low to moderate on collectivism and that consumer involvement fully mediates this effect."

### 2.6 How large is the moderation?

Absolute magnitude: the pronoun effect on involvement goes from **+.81** (low collectivism) → **+.39** (mean) → **−.04** (high collectivism), on a 7-point involvement scale. That is a **swing of .85 scale points across ±1 SD of collectivism**, and a complete sign flip / annihilation of the effect.

Relative magnitude: the effect at −1 SD collectivism (.81) is **~2.1× the mean effect (.39)**, and the effect at +1 SD (−.04) is **~0% of it**. On the brand-attitude indirect path, .67 → .32 → −.03; the low-collectivism indirect effect is **~21× the (null) high-collectivism one** in absolute terms.

*[MY INFERENCE, marked]* From the interaction coefficient (−.33 per unit of the 7-point collectivism scale) and the spotlight step size (.81 − .39 = .42 per SD), the **SD of collectivism in this sample is ≈ 1.27 scale points** (.42 / .33). The paper never reports the mean or SD of the collectivism measure — a real gap, since it makes "1 SD below the mean" uninterpretable in absolute scale terms and prevents anyone from knowing which populations fall in the effective range.

*[MY OBSERVATION]* Notably, **collectivism has a POSITIVE main effect on involvement (B = .23, p < .01)** — more collectivistic participants were *more* involved overall, they just didn't respond to second person pronouns. The paper does not comment on this main effect.

*[MY OBSERVATION]* Fig. 5 (page 113) is a **conceptual diagram only** — boxes labelled Collectivism, Involvement, Second Person Pronoun (Absent vs Present), Brand Attitude, connected by unlabelled arrows. **No coefficients appear in Fig. 5.** All Study 3 numbers come from prose only.

*[MY OBSERVATION]* Collectivism was **measured, not manipulated**, and measured at the *individual* level on a US-only sample. The moderation is therefore correlational, and the paper's leap in the Managerial Implications to country-level targeting ("consumers in more collectivistic cultures, such as those in Asia and Latin America") is an ecological extrapolation the data do not support. **Neither Study 3 nor any other study in the paper tests a non-US or non-English sample.**

---

## 3. TARGET 3 — THE FIELD STUDY (Study 1). MEASUREMENT DETAIL.

This is the section that matters most for our tool. All of it is from pages 107–108.

### 3.1 Scale of the corpus

| Quantity | Value (verbatim) |
|---|---|
| Brand posts | **4,124** |
| Brands | **10** (Allstate, Citibank, Farmers, McDonald's, Monster Energy, North Face, Olympic Games, Reebok, Samsung Mobile, Skittles) |
| Time window | June 30, 2013 through June 30, 2014 (paper says "13 months") |
| Sampling | "The sample included **all** brand posts posted by these brands on their respective Facebook timelines" — census, not a sample |
| Data partner | **UnMetric.com** |
| Posts per brand | 258 to 500 (see Table 1) — several brands are capped at exactly 500, suggesting a vendor extraction limit *[my inference]* |
| Total likes | 20,692,838 |
| Total shares | 844,690 |
| Total comments | 452,557 |
| Post length | range 1 to 199 words, **M = 24.39, SD = 15.82** |

### 3.2 How second-person presence was measured — the exact operationalisation

**Tool:** LIWC (Linguistic Inquiry and Word Count), citing Chung and Pennebaker (2007) and Pennebaker (2011).

**The word list, transcribed verbatim from page 108:**

> "This software includes a dictionary of second person pronouns and their variants, and codes the following words as second person pronouns: "you, youd, you'd, youll, you'll, your, youre, you're, yours, you've, youve, thee, thine, thou, thoust, thy, ya, yall, y'all, and ye" (Chung and Pennebaker 2007)."

Enumerated (20 items):

| # | Term | Note *[mine]* |
|---|---|---|
| 1 | you | |
| 2 | youd | apostrophe-less variant |
| 3 | you'd | |
| 4 | youll | apostrophe-less variant |
| 5 | you'll | |
| 6 | your | |
| 7 | youre | apostrophe-less variant |
| 8 | you're | |
| 9 | yours | |
| 10 | you've | |
| 11 | youve | apostrophe-less variant |
| 12 | thee | archaic |
| 13 | thine | archaic |
| 14 | thou | archaic |
| 15 | thoust | archaic |
| 16 | thy | archaic |
| 17 | ya | **high false-positive risk: "ya" also = "yeah"** |
| 18 | yall | |
| 19 | y'all | |
| 20 | ye | **high false-positive risk: archaic definite article, "ye olde"** |

**Conspicuously ABSENT from the printed list** *[my observation]*: **`yourself`, `yourselves`, `thyself`, `u` (SMS/social-media "u"), `ur`, `youse`.** LIWC's actual `you` dictionary in some versions includes `yourself*`; the paper's printed list does not. If we replicate from the printed list we will under-count reflexive second person. Since this was 2013–14 Facebook brand copy, the omission of `u`/`ur` also matters for informal brands.

### 3.3 THE OPERATIONALISATION IS BINARY PRESENCE/ABSENCE, NOT A RATE

Verbatim, page 108:

> "The presence (vs. absence) of **at least one** of these words in the text of a brand post signaled the presence (vs. absence) of a second person pronoun in the brand post."

> "The independent variable, second person pronoun, was created by coding brand posts without a second person pronoun as **0** and those with a second person pronoun as **1**."

**This is unambiguous: a binary dummy, thresholded at ≥ 1 hit. It is NOT a rate, NOT a count, NOT a percentage-of-words, and NOT normalised by document length.** Nowhere in the paper is a per-word, per-100-word, or proportional pronoun measure computed. My greps for `rate`, `frequency`, `proportion`, `normali*`, `per word`, `density`, `percentage of words` return no hits in a measurement sense.

Note the irony: **LIWC's native output IS a rate** (percentage of total words in each category). These authors took LIWC's rate output and **dichotomised it at zero**, discarding all magnitude information. Table 1's "% brand posts with second person pronoun" is a *between-post prevalence*, i.e. the share of posts scoring 1 on the dummy — not a within-text pronoun rate.

**Implication for us — this operationalisation is NOT comparable to a second-person rate.** Their unit of analysis is the individual post (short: M = 24.39 words) and their measure is binary at post level. Our measure is a continuous rate. Specifically:
- A 199-word post with one "you" and a 3-word post that is entirely "Save your money" both score **1** in their scheme; the second has a ~15× higher rate.
- Their measure is length-confounded in the opposite direction from ours: **longer posts have more chances to trip the ≥1 threshold.** Given M = 24.39 words and the substantial per-brand word-count spread (13.45 to 41.51), this is not a negligible confound. They controlled for it as a covariate rather than by normalising (see §4).
- **They provide zero evidence about dose-response.** Nothing in the paper tells us whether two "you"s beat one, or whether a high second-person rate beats a low one. Their result licenses only "≥1 vs 0."

### 3.4 The outcome variable

**Primary DV — "involvement", verbatim:** "The dependent variable, involvement, was created by summing the number of 'likes,' 'shares,' and 'comments' for each brand post. This summation was positively skewed (Skewness = 14.02, SE = .04) and was thus log-transformed (for a similar log-transformation procedure, see de Vries, Gensler, and Leeflang 2012)."

So: **DV = log(likes + shares + comments)**, an unweighted sum of three engagement counts, log-transformed. Log base not stated. Zero-handling not stated (posts had range 0 for each metric, so a log(0) problem exists and the paper does not say how it was handled — presumably log(x+1) but **this is not stated**). *[my observation]*

**Secondary DVs:** log-transformed like score, share score, comment score, each modelled separately.

**Framing caveat, verbatim:** "Consumer involvement is difficult to directly assess using field data. As a result, the present research used the 'likes,' 'shares,' and 'comments' associated with brand posts as a **behavioral proxy** for consumer involvement with brand messaging." They cite Hollebeek, Glynn & Brodie (2014) as support. The paper itself lists this as a limitation: "the study also fails to assess the effect of second person pronouns on an established scale of consumer involvement (e.g., Zaichkowsky 1994)."

**Controls (covariates), verbatim:** "Control variables including brand, post content, and word count were also created. The brand variable was created by dummy coding each of the 10 brands. The post content variable was created by dummy coding each brand post according to whether it included only text, text and a link, text and an image, or text and a video. The word count variable was created by summing the number of words contained in each brand post."

**NOT controlled** *[my observation]*: posting time/day, brand page fan count, post recency/age, seasonality, sentiment/valence, imperative mood, question presence, first-person pronouns, or any other linguistic feature. Brand is a fixed dummy, so between-brand differences are absorbed, but no brand × pronoun interaction is tested — i.e. **the paper does not report whether the effect holds within each brand**, only pooled. Given that per-brand pronoun prevalence ranges 10%–44%, this is a material omission for anyone doing per-brand analysis.

**Model:** "A one-factor ANCOVA was used" — a linear model on a log-transformed count DV. No negative binomial / Poisson, no random effects for brand, no clustering correction, despite 4,124 posts nested in 10 brands. *[my observation: with only 10 clusters and brand entered as fixed dummies, within-brand residual correlation over time is unmodelled; the p-values are likely anti-conservative.]*

---

## 4. TARGET 4 — TEXT LENGTH AND NORMALISATION OF PRONOUN COUNTS

**Short answer: length is handled ONLY as a Study-1 covariate. Pronoun counts are NEVER normalised. There is no rate, no per-100-words measure, no length-adjustment of the pronoun variable, and no test of whether length moderates the effect.**

Everything the paper says about text length:

1. **Word count as a covariate (Study 1 only).** "The word count variable was created by summing the number of words contained in each brand post." Entered as a covariate in all four ANCOVA models. Reported only as "had significant main effects (ps < .001)" — **no coefficient, no F, no direction.** We cannot tell from the paper whether longer posts got more or less engagement.

2. **Word count descriptives (Study 1).** "Brand posts varied in their word count (range: 1 to 199, M = 24.39, SD = 15.82)." Note the minimum is **1 word** — a text-only 1-word post is in the corpus. A 1-word post can score 1 on the pronoun dummy only if that word is itself a second person pronoun.

3. **Per-brand average word count (Table 1).** 13.45 (Skittles) to 41.51 (North Face). The paper does not test or discuss whether average word count correlates with pronoun prevalence across brands. *[MY COMPUTATION from Table 1, across the 10 brands: Pearson r between "% posts with second person pronoun" and "average word count" ≈ **−0.31**, i.e. a weak negative association — brands that write longer posts use second person slightly LESS often. n = 10, so this is not statistically meaningful, and it is my computation, not the paper's.]*

4. **The DV, not the IV, is what gets transformed.** The log transform is applied to the engagement counts to fix skewness (Skewness = 14.02), not to normalise anything about the language.

5. **Studies 2 and 3 hold length effectively constant by design.** Study 2's four stimuli are 2–3 words each ("Maximize your savings!" / "Maximize savings!" / "Save your money." / "Save money.") — so the pronoun-present versions are literally **one word longer** than the pronoun-absent versions. Study 3's manipulation swaps "your" for "the" ("saved on your computer" vs "saved on the computer"), which is length-matched. **Neither study reports word counts for its stimuli, and Study 2 does not acknowledge the one-word length confound.** *[my observation — this is a genuine, unaddressed confound in Study 2: "Maximize your savings!" is longer AND more specific than "Maximize savings!". Study 3's design is cleaner because it is a length-matched function-word swap.]*

**Absent entirely:** any minimum-length requirement, any discussion of measurement reliability as a function of document length, any statement that short texts are unreliable, any aggregation of posts to brand level before measurement. Their unit is the single short post; ours is a large aggregated corpus. These are different measurement regimes.

---

## 5. TARGET 5 — FIRST-PERSON AND OTHER PRONOUN CATEGORIES

**First person pronouns are discussed extensively as prior literature but are NEVER measured, coded, controlled for, or analysed in any of the three studies.**

What the paper says about other pronoun categories:

**Literature review (pages 105, 113) — three first-person precedents, all cited as positive-effect findings:**
- **"we"** — Sela, Wheeler & Sarial-Abi (2012), *JCR* 39(3), 644–61: "using the pronoun 'we' in advertisements enhanced brand attitudes by creating a sense of closeness with the brand." Mechanism: "in emotionally close and committed relationships, people often refer to themselves and another person as 'we'" (citing Brown & Gilman 1960); "because 'we' is used frequently in close relationships, a generalized positive response develops to the word."
- **"I"** — Packard, Moore & McFerran (2014), MSI Working Paper #14-110: "focused on the positive effect of using the pronoun 'I' when responding to customer complaints. When compared to firms that do not self-reference by using the word 'I,' using the word 'I' had a positive effect on customer satisfaction. They suggest that perceptions of firm **empathy and agency** drive this effect."
- **"my"** — Kachersky & Palermo (2013), *Journal of Brand Management* 20(7), 558–70, on brand-name preference.

**The paper's own framing of the gap, verbatim (page 105):** "existing research only addresses how first person pronouns such as 'we' and 'I' affect consumers."

**And in Theoretical Implications (page 113):** "to date, the literature only reveals positive effects for brands using first person pronouns, including 'we' ..., 'I' ..., and 'my' ... The present research adds to this literature by introducing second person pronouns."

**Function words as a category (page 105):** "In addition to content words, however, brand messaging also includes function words. Function words, such as pronouns, provide the reader with auxiliary information such as who is the creator and intended recipient of the message. The marketing literature has only begun to address how function words might affect the success of brand messaging." Content words are named as "verbs, nouns, adjectives, and adverbs" (citing Chung & Pennebaker 2007).

**Explicit self-acknowledged limitation (page 114), verbatim:** "Another limitation of the present research is that it focused solely on second person pronouns. There are likely other messaging strategies involving function words that are also advisable. ... With the addition of the present research, only the effects of first ... and now second pronouns have been addressed in the marketing literature."

**A directional prediction they offer but do not test (page 114), verbatim — relevant to us:** "given collectivistic consumers' focus on their in-groups (e.g., Markus and Kitayama 1991), they may respond **more favorably** than less collectivistic consumers to brand messaging that includes pronouns such as **'we' and 'us'**." So they hypothesise a *crossover*: second person for low-collectivism audiences, first-person-plural for high-collectivism audiences. **Untested.**

**Also flagged as untested moderators (page 114):** "Cultural dimensions other than collectivism, e.g., **femininity, power distance, and uncertainty avoidance**, may also affect how consumers respond to the use of pronouns in brand messaging."

**Third person pronouns:** not mentioned anywhere.

**Bottom line:** the paper is a single-category study. It measures exactly one linguistic feature (binary second-person presence) and controls for zero other linguistic features. **Any first-person pronoun in the same posts is uncontrolled and could be confounded with second-person presence.** *[my observation]*

---

## 6. TARGET 6 — BOUNDARY CONDITIONS AND FAILURE CASES

### 6.1 Where second person DEMONSTRABLY does NOT help (empirically established in this paper)

**One and only one: HIGH COLLECTIVISM (+1 SD).** Every path is null there:
- pronoun → involvement: B = −.04, t = −0.15, **p = .88**
- indirect pronoun → involvement → brand attitude: B_ab = −.03, 95% CI **−.48 to .43** (straddles zero)
- direct pronoun → brand attitude: c = −.10, t = −.59, **p = .55**

Note all three point estimates at high collectivism are **negative in sign**, though none significantly so. The paper does not claim a reversal, only a null: "for consumers with high levels of collectivistic values, second person pronouns did not affect consumer involvement nor brand attitude."

At **moderate** collectivism the effect survives but is fragile: indirect effect 95% CI = **.01 to .64** — the lower bound is one hundredth above zero.

### 6.2 Where the paper tested a moderator and found NO moderation (i.e. the effect held)

- **Message frame (positive vs negative), Study 3.** "Message frame did not affect brand attitude (F(3, 195) = 0.03, p = .86), nor did the interaction (F(3, 195) = 0.40, p = .53)." Conclusion: "the effect was found to persist regardless of whether the brand message was positively or negatively framed."
- **Stimulus replicate version, Study 2.** "The replicate version did not have an effect on involvement (F(3, 204) = .61, p = .43) ... the effect of second person pronoun was similar across the study replicates (interaction: F(3, 204) = .38, p = .54)."
- **Message medium.** Effect obtained in Facebook posts (Studies 1, 2) and a blog post (Study 3): "The presence of second person pronouns in Facebook brand posts boosted consumer involvement and their presence in brand blog posts increased brand attitude as a result of increasing consumer involvement."

### 6.3 Stated limitations that constitute untested boundary conditions

**Language — the biggest one, verbatim (page 114):** "A limitation of the current study is that it focused solely on the English language. ... In English, second person pronoun usage is independent of the relationship that exists between a dyad. Non-English languages, however, such as Spanish, French, and Chinese, have formal and informal versions of second person pronouns. In Spanish, for instance, the English word 'you' translates to 'tu' or 'usted.' 'Usted' serves as the more formal version of 'you' and conveys respect for the other person. 'Tu,' on the other hand, serves as a less formal version of 'you' and conveys similarity between speakers. ... Based on the present research, the extent that non-English second person pronouns influence consumer involvement may depend on the extent that they elicit self-referencing and the collectivism level of the consumer."

So: **the T-V distinction (tu/usted, tu/vous, du/Sie) is explicitly flagged as un-modelled.** A binary "second person present" measure cannot distinguish formal from informal address in those languages, and the paper says so.

**Single-feature scope (page 114):** "it focused solely on second person pronouns. There are likely other messaging strategies involving function words that are also advisable. However, as described, the literature on this topic is in its infancy."

**Study 1 causality (page 108):** "As a result of using field data, the study was not able to determine whether there is a causal relationship between second person pronouns and consumer involvement. Also, as a result of using field data, the study was forced to control for exogenous factors via the inclusion of covariates rather than experimentally limiting the possibility of exogenous contamination."

**Study 1 construct validity (page 109):** "From a theoretical perspective, the study also fails to assess the effect of second person pronouns on an established scale of consumer involvement (e.g., Zaichkowsky 1994)."

### 6.4 Untested boundary conditions I would add *[MY INFERENCES — not in the paper]*

- **Dose.** Nothing tests whether more second person is better, or whether there is an inverted-U (a post saturated with "you" plausibly reads as pushy/salesy). The binary operationalisation cannot detect this. **This is the single biggest gap for a tool that reports a rate.**
- **Brand heterogeneity.** No brand × pronoun interaction is reported despite 10 brands with 10%–44% baseline prevalence. We do not know if the pooled effect is driven by 2 brands.
- **Category.** Only 10 US brands, none of them B2B, none luxury, none financial-advice-heavy beyond Citibank/Farmers/Allstate. The paper claims category breadth ("ranging from hamburgers to insurance") but does not test category as a moderator.
- **Length.** No test of whether the effect differs for 1-word vs 199-word posts.
- **Register/formality.** No interaction with formality tested. Given the T-V discussion, formality is the obvious untested moderator in English too (a "you" in a legal disclaimer vs in a Skittles post).
- **Selection/endogeneity in Study 1.** Brands choose when to use "you"; posts with "you" may systematically be calls-to-action, contests, or questions — all independently engagement-boosting. **This is the most serious threat to the field result, and the paper does not address it beyond the three covariates.**

---

## 7. Items relevant to us that I checked for and did NOT find

| Sought | Status |
|---|---|
| Any results table beyond Table 1 | **ABSENT** — Table 1 is the only table in the paper |
| Standardised effect sizes (η², d, R², r) | **ABSENT** — none reported for any effect in any study |
| A pronoun RATE (per word / per 100 words / % of words) | **ABSENT** — binary presence/absence only |
| Any length normalisation of the pronoun measure | **ABSENT** — length is a covariate on the DV side only |
| Dose-response / count-based pronoun analysis | **ABSENT** |
| Minimum text length for reliable measurement | **ABSENT** — no such discussion exists |
| First-person pronouns measured or controlled | **ABSENT** — discussed in lit review only |
| Third-person pronouns | **ABSENT** — never mentioned |
| Brand attitude in Study 1 | **ABSENT** — Study 1 has no attitude measure |
| Brand attitude cell means in Study 2 | **ABSENT** — only the total effect C' = .59 |
| Collectivism mean and SD | **ABSENT** — only "1 SD below/above the mean" |
| Brand × pronoun interaction | **ABSENT** |
| Log base for the DV transformation | **ABSENT** |
| Zero-handling in the log transform | **ABSENT** |
| Bootstrap sample count for the Fig. 3 serial model | **ABSENT** (10,000 stated only for the Fig. 2 model) |
| Coefficients in Fig. 5 | **ABSENT** — Fig. 5 is a conceptual box diagram with unlabelled arrows |
| Covariate coefficients in Study 1 | **ABSENT** — only "ps < .001" |
| Non-English or non-US sample | **ABSENT** — all three studies are US/English |
| Preregistration, data availability, or open materials statement | **ABSENT** |

---

## 8. Numerical problems in the paper that anyone citing it must know

1. **Study 2 indirect effect `B_ab = .05` is impossible.** Its own reported CI is [.12, .98], which excludes .05. A × B = .59 × .92 = .5428. Additionally .04 (direct) + .54 = .58 = the reported total effect C'. **`.05` is a typo for `.54`.** Cite `.54`, or cite the CI and note the discrepancy.
2. **All Study 2 and Study 3 F-tests report numerator df = 3** (`F(3, 204)`, `F(3, 195)`) for what are single-df effects in a 2 × 2 design. These should be `F(1, 204)` and `F(1, 195)`. The paper appears to be printing model df alongside each effect's F.
3. **Study 1 error df = 4,119 is inconsistent with the stated covariate set** (10 brand dummies + 4 post-content categories + word count = 13 covariate df ⇒ error df ≈ 4,109). The models cannot be exactly reconstructed from the text.
4. **C / C' labelling is inverted from convention** in both Fig. 2 and Fig. 3: `C` is the direct effect and `C'` is the total effect, the opposite of standard mediation notation.
5. **Study 2's A path p-value disagrees between text and figure.** Text: "B = .59, t = 2.44, p < .01". Figures 2 and 3 both label it `A = .59*` with the legend `*p < .05, **p < .01, ***p < .001` — i.e. one asterisk = p < .05. *[my check: t = 2.44 at df ≈ 206 gives two-tailed p ≈ .0155, so the figure's single asterisk is correct and the text's "p < .01" is wrong.]*
6. **"13 months" for June 30 2013 – June 30 2014** is stated twice; that span is 12 months (or 12 months and 1 day).
7. **The `.32***` path in Fig. 3 (self-referencing → brand attitude) appears nowhere in the text**, and the decomposition of the .59 total effect on brand attitude is never given.

---

## 9. What this means for our tool — implications, marked as mine

*[ALL OF SECTION 9 IS MY ANALYSIS, NOT THE PAPER'S]*

1. **Their operationalisation is NOT comparable to our rate.** They compute a binary ≥1 threshold on a short post (M = 24.39 words). We compute a continuous rate on a large aggregated corpus. We cannot cite this paper as validation of a *rate*. We can cite it as validation that **second-person presence is a linguistically consequential, outcome-linked feature worth reporting at all** — which is a narrower but still useful claim.

2. **We can implement their exact measure LIWC-free.** The full 20-term word list is printed verbatim in the paper's body text (page 108) and is therefore quotable and reimplementable without touching LIWC. Recommend we ship the printed list as a citable, closed-class second-person term set and attribute it to "the second person term list as printed in Cruz, Leonhardt & Pezzuti (2017), p. 108, after Chung & Pennebaker (2007)." **Do not** describe it as "LIWC's you category" — that invites the EULA problem and is anyway not verifiably identical, since `yourself`/`yourselves` are missing from the printed list.

3. **If we report both a rate and a presence indicator, we can bracket their finding.** Their result licenses "≥1 vs 0" only. A defensible framing: report the rate as our primary measure, and separately report the share of documents containing ≥1 second-person term as the quantity that maps onto the published evidence. Two numbers, two provenances.

4. **Warn on the dose question, do not imply it.** The paper gives zero dose-response evidence. If our UI implies "more you = better," we are over-claiming past the literature. Copy should say the evidence supports *using* second person, not *maximising* it.

5. **Effect sizes are small — calibrate our language.** d ≈ 0.17–0.34 across all studies; ≤ 2.8% of variance in the field. This is directly comparable to our stated validity ceiling for dictionary measures (r ≈ .15–.20): the field effect converts to r ≈ .08–.17 *[my computation]*, i.e. **right at or below our known ceiling.** Consistent, but it means we must never present second-person rate as a strong predictor of anything.

6. **Length confound runs the OPPOSITE way for them.** Their binary measure is biased *upward* by length (more words = more chances to trip ≥1). Our rate is not, but is noisier at short lengths. Our existing ~336-word floor is the right guard; note that their entire corpus (M = 24 words/post) sits far below it — **their unit of analysis would be unmeasurable by our method.** We should only compute second-person rate on aggregated corpora, never per-post.

7. **The collectivism moderation is an audience-dependence finding, not an audience-detection feature.** Collectivism was measured on individuals in a US sample and manipulated nowhere. We must NOT infer collectivism from text, and must NOT ship a country-level "use fewer you's in Asia" rule — the paper's own Managerial Implications makes exactly that ecological leap on individual-level US data. If we surface the moderation at all, it belongs in prose as a caveat: *"published evidence finds this effect holds for less collectivistic readers and vanishes for more collectivistic ones (individual-level, US sample)."*

8. **The T-V distinction is a real limitation for any multilingual ambition.** The paper explicitly flags that Spanish/French/Chinese formal-vs-informal second person is un-modelled. If we ever go beyond English, a flat second-person rate will conflate `tu` and `usted` — two features with opposite politeness loadings. This intersects our politeness stance category. Worth a note in the docs now.

9. **Study 3's manipulation is a clean template for a length-matched function-word swap** ("your computer" → "the computer"). If we ever validate our own feature against outcomes, that is the design to copy — not Study 2's, which confounds pronoun presence with a one-word length increase.

10. **Nothing in this paper supports first-person, third-person, or formality claims.** It measures one feature. Do not let it be cited in our docs as support for anything beyond second person.

11. **Cite with the errata.** If this paper appears in our docs or validation write-up, the `B_ab = .05`/CI [.12, .98] contradiction and the `F(3, df)` numerator-df errors should be footnoted. Citing `.05` as the indirect effect would propagate an error.
