# Targeted extraction: Berger & Milkman (2012) + Kronrod & Danziger (2013)

Extraction date: 2026-08-05
Method: `pdftotext -layout`, plus direct page reads for Table 4, Table 2, Figure 2, the Appendix
correlation matrix, and Kronrod pp. 733-734. Every number below is verbatim from the PDF unless
explicitly marked `[INFERENCE]`.

---

# PAPER A — Berger, J. & Milkman, K. L. (2012), "What Makes Online Content Viral?"
*Journal of Marketing Research* Vol. XLIX (April 2012), 192-205. File:
`<PAPERS_DIR>/jmr.10.0353.pdf` (14 pages).

## HEADLINE FOR OUR PURPOSES

**Arousal was never measured from text.** In the field study (the only study with a text corpus),
arousal is a *theoretical property of hand-coded emotion categories*, not a computed variable. There
is no arousal lexicon, no valence-arousal-dominance norms, no ANEW, no Whissell. In the lab studies
arousal is a 3-item self-report scale. So the arousal construct in this paper is **not automatable
from text by any route the paper itself provides.**

## TARGET A1 — How arousal was operationalised

### A1.a In Study 1 (the 6,956-article NYT corpus): arousal was NOT operationalised at all

There is no arousal variable in the Study 1 regression. Table 3 ("Predictor Variables") lists every
independent variable and arousal is absent. Arousal enters only as the authors' *theoretical
grouping* of the four hand-coded specific emotions:

> "Consistent with our theorizing, content that evokes high-arousal emotions (i.e., awe, anger, and
> anxiety), regardless of their valence, is more viral." (p. 197)

i.e. awe/anger/anxiety are *assumed* high-arousal and sadness *assumed* low-arousal on the basis of
Barrett & Russell (1998) and Smith & Ellsworth (1985). The arousal level of each article is never
scored.

### A1.b The four specific emotions were HAND-CODED — non-automatable

This is stated flatly and twice. Table 3 assigns provenance per variable:

| Variable | "Where It Came from" (Table 3, verbatim) |
|---|---|
| Emotionality | Coded through textual analysis (LIWC) |
| Positivity | Coded through textual analysis (LIWC) |
| Awe | Manually coded |
| Anger | Manually coded |
| Anxiety | Manually coded |
| Sadness | Manually coded |
| Practical utility | Manually coded |
| Interest | Manually coded |
| Surprise | Manually coded |
| Word count | Coded through textual analysis (LIWC) |
| Author fame | Log of number of hits returned by Google search of author's name |
| Writing complexity | SMOG Complexity Index (McLaughlin 1969) |
| Author gender | List mapping names to genders (Morton et al. 2003) |
| Author byline missing | Captured by web crawler |
| Article section | Captured by web crawler |
| Hours spent in different places on the home page | Captured by web crawler |
| Section of the physical paper (e.g., A) | Captured by web crawler |
| Page in section in the physical paper (e.g., A1) | Captured by web crawler |
| Time of day the article appeared | Captured by web crawler |
| Day the article appeared | Captured by web crawler |
| Category of the article (e.g., sports) | Captured by web crawler |

(Table 3 transcribed in full — nothing omitted.)

And in prose, with the reason given:

> "Second, we relied on human coders to classify the extent to which content exhibited other, more
> specific characteristics (e.g., evoked anger) **because automated coding systems were not available
> for these variables.**" (p. 194, emphasis added)

Hand-coding protocol (p. 194-195), verbatim details:
- Random subsample coded: **n = 2566** of 6956 articles.
- "For each dimension (awe, anger, anxiety, sadness, surprise, practical utility, and interest), a
  separate group of **three independent raters** rated each article on a **five-point Likert scale**
  according to the extent to which it was characterized by the construct in question (1 = "not at
  all," and 5 = "extremely")."
- Coders were blind to the hypotheses; they received the title, the NYT two-sentence summary, a web
  link to the full text, and detailed coding instructions (instructions are in the Web Appendix, not
  in the PDF).
- "Interrater reliability was high on all dimensions (all α's > .70)". **No per-dimension alpha is
  reported — only the ">.70" floor.** Documented absence.
- Uncoded articles (6956 − 2566 = 4390) were assigned zero after standardization (= the mean), with a
  dummy for uncoded stories, per Cohen & Cohen (1983) imputation.
- Disgust was also hand-coded and included as a control in Models 4-6; "Its effect is never
  significant, and dropping this control variable does not change any of our results." Its coefficient
  is **not reported anywhere** in the paper.

### A1.c The one automated affect resource: LIWC2007, positive/negative word list

- Program: **LIWC** — "A computer program (LIWC) counted the number of positive and negative words in
  each article using a list of **7630 words** classified as positive or negative by human readers
  (Pennebaker, Booth, and Francis 2007)." (p. 194)
- Reference: "Pennebaker, James W., Roger J. Booth, and Martha E. Francis (2007), LIWC2007:
  Linguistic Inquiry and Word Count, (accessed October 14, 2011), [available at
  http://www.liwc.net/]."
- **Licence: not stated.** The only access statement is in the author footnote on p. 192: "Roger Booth
  and James W. Pennebaker **provided access to LIWC**." No licence, EULA, terms, or redistribution
  language anywhere in the paper. `[INFERENCE]` This reads as a personal/courtesy grant from the LIWC
  authors, not a public licence — i.e. no reusable licensing precedent for us.
- Derived variables:
  - **Positivity** = "the difference between the percentage of positive and negative words in an article."
  - **Emotionality** = "the percentage of words that were classified as either positive or negative."
- Validation against humans: "Automated ratings were also significantly positively correlated with
  manual coders' ratings of a subset of articles." **No correlation coefficient, no n, no p-value is
  given.** Documented absence — and directly relevant to our .15-.20 validity ceiling question, since
  they decline to quantify it.
- Also from LIWC: **word count** (Table 3).

### A1.d Arousal in the lab studies (2a, 2b, 3): 3-item self-report, not text

> "Participants also rated their level of arousal using three seven-point scales ("How do you feel
> right now?" Scales were anchored at "very passive/very active," "very mellow/very fired up," and
> "very low energy/very high energy": α = 82; we adapted this measure from Berger [2011] and averaged
> the responses to form an activation index)." (p. 200)

Note the printed value is "α = 82" — a typo for .82 in the original. Verbatim as printed.

## TARGET A2 — Effect sizes for arousal and valence, with sample sizes

### A2.a There is no effect size "for arousal" in the corpus study

Because arousal is not a measured variable in Study 1, the closest thing is the coefficient on each
hand-coded emotion. Reported below in full.

Arousal effect sizes exist only as **mediation** results in the lab studies:

| Study | N | Manipulation → arousal | Arousal → sharing | Mediation |
|---|---|---|---|---|
| 2a (amusement, Jimmy Dean ad) | 49 | β_high_amusement = .39, SE = .17; t(47) = 2.29, p < .05 | β_activation = .58, SE = .11; t(47) = 5.06, p < .001 | Sobel z = 2.02, p < .05 |
| 2b (anger, United Airlines) | 45 | β_high_anger = .74, SE = .23; t(44) = 3.23, p < .005 | β_activation = .65, SE = .17; t(44) = 3.85, p < .001 | Sobel z = 1.95, p = .05 |
| 3 (sadness, 9/11 article) | 47 | β_high_sadness = –.57, SE = .18; t(46) = –3.21, p < .005 | β_activation = .67, SE = .15, t(46) = 4.52, p < .001 | Sobel z = –2.32, p < .05 |

Study cell means (sharing intention, 1-7):
- 2a: high-amusement M = 3.97 vs low-amusement M = 2.92; F(1, 47) = 10.89, p < .005. Arousal:
  M = 3.73 vs M = 2.92; F(1, 47) = 5.24, p < .05.
- 2b: high-anger M = 5.71 vs low-anger M = 3.37; F(1, 43) = 18.06, p < .001. Arousal: M = 4.48 vs
  M = 3.00; F(1, 43) = 10.44, p < .005.
- 3: high-sadness M = 2.39 vs low-sadness M = 3.80; F(1, 46) = 10.78, p < .005. Arousal: M = 2.75 vs
  M = 3.89; F(1, 46) = 10.29, p < .005.

`[INFERENCE]` The df in Studies 2b (N=45, F(1,43)) and 3 (N=47, F(1,46)) are inconsistent with each
other; the paper does not explain. Not material to us.

### A2.b Table 4 — full transcription (logistic regression, DV = makes NYT most e-mailed list)

Standard errors in parentheses on the row below each coefficient. † = 10%, * = 5%, ** = 1%,
*** = .1%. All models include day fixed effects, SEs clustered by day of release.

| | Positivity (1) | Emotionality (2) | Specific Emotions (3) | Including Controls (4) | Including Section Dummies (5) | Only Coded Articles (6) |
|---|---|---|---|---|---|---|
| **Emotion Predictors** | | | | | | |
| Positivity | .13*** (.03) | .11*** (.03) | .17*** (.03) | .16*** (.04) | .14*** (.04) | .23*** (.05) |
| Emotionality | — | .27*** (.03) | .26*** (.03) | .22*** (.04) | .09* (.04) | .29*** (.06) |
| **Specific Emotions** | | | | | | |
| Awe | — | — | .46*** (.05) | .34*** (.05) | .30*** (.06) | .36*** (.06) |
| Anger | — | — | .44*** (.06) | .38*** (.09) | .29** (.10) | .37*** (.10) |
| Anxiety | — | — | .20*** (.05) | .24*** (.07) | .21*** (.07) | .27*** (.07) |
| Sadness | — | — | –.19*** (.05) | –.17* (.07) | –.12† (.07) | –.16* (.07) |
| **Content Controls** | | | | | | |
| Practical utility | — | — | — | .34*** (.06) | .18** (.07) | .27*** (.06) |
| Interest | — | — | — | .29*** (.06) | .31*** (.07) | .27*** (.07) |
| Surprise | — | — | — | .16** (.06) | .24*** (.06) | .18** (.06) |
| **Home Page Location Control Variables** | | | | | | |
| Top feature | — | — | — | .13*** (.02) | .11*** (.02) | .11*** (.03) |
| Near top feature | — | — | — | .11*** (.01) | .10*** (.01) | .12*** (.01) |
| Right column | — | — | — | .14*** (.01) | .10*** (.02) | .15*** (.02) |
| Middle feature bar | — | — | — | .06*** (.00) | .05*** (.01) | .06*** (.01) |
| Bulleted subfeature | — | — | — | .04** (.01) | .04** (.01) | .05* (.02) |
| More news | — | — | — | .01 (.01) | .06*** (.01) | –.01 (.02) |
| Bottom list × 10 | — | — | — | .06** (.02) | .11*** (.03) | .08** (.03) |
| **Other Control Variables** | | | | | | |
| Word count × 10⁻³ | — | — | — | .52*** (.11) | .71*** (.12) | .57*** (.18) |
| Complexity | — | — | — | .05 (.04) | .05 (.04) | .06 (.07) |
| First author fame | — | — | — | .17*** (.02) | .15*** (.02) | .15*** (.03) |
| Female first author | — | — | — | .36*** (.08) | .33*** (.09) | .27* (.13) |
| Uncredited | — | — | — | .39 (.26) | –.56* (.27) | .50 (.37) |
| Newspaper location and web timing controls | No | No | No | Yes | Yes | Yes |
| Article section dummies (e.g., arts, books) | No | No | No | No | Yes | No |
| **Observations** | **6956** | **6956** | **6956** | **6956** | **6956** | **2566** |
| McFadden's R² | .00 | .04 | .07 | .28 | .36 | .32 |
| Log-pseudo-likelihood | –3245.85 | –3118.45 | –3034.17 | –2331.37 | –2084.85 | –904.76 |

Nothing omitted from Table 4. Note Table 4's note: "Models 4-6 include disgust (hand-coded) as a
control ... Its effect is never significant" — the disgust row is simply not printed.

### A2.c Figure 2 — standardised effect sizes, +1 SD (this is the interpretable table)

Figure 2 title: "PERCENTAGE CHANGE IN FITTED PROBABILITY OF MAKING THE LIST FOR A
ONE-STANDARD-DEVIATION INCREASE ABOVE THE MEAN IN AN ARTICLE CHARACTERISTIC". Values are printed as
data labels on the bars (so these are *stated numbers*, not read off pixel positions):

| Characteristic (+1 SD) | % change in fitted probability of making the list |
|---|---|
| Anxiety | 21% |
| Anger | 34% |
| Sadness | –16% |
| Awe | 30% |
| **Positivity** | **13%** |
| **Emotionality** | **18%** |
| Interest | 25% |
| Surprise | 14% |
| Practical Value | 30% |
| Time at top of home page | 20% |

Axis: –20% to 40%, "% Change in Fitted Probability of Making the List".

Two textual restatements, from Model 4 (p. 199):
> "a one-standard-deviation increase in the amount of anger an article evokes increases the **odds**
> that it will make the most e-mailed list by 34% ... equivalent to spending an additional **2.9
> hours** as the lead story on the New York Times website, which is nearly four times the average
> number of hours articles spend in that position. Similarly, a one-standard-deviation increase in awe
> increases the **odds** of making the most e-mailed list by 30%."

`[INFERENCE / caution]` The prose says "odds" while Figure 2 says "fitted probability". These are not
the same quantity. The paper does not reconcile them. If we cite the 34%/30%/13% numbers, cite them as
"% change in fitted probability (Figure 2)" — that is the label attached to the actual figures.

### A2.d Valence effect size, plainly

- Positivity: **+13%** fitted probability per +1 SD (Figure 2); logit **.16***** (SE .04) in the full
  model, n = 6956.
- Emotionality (affect-ladenness, valence-free): **+18%** per +1 SD; logit **.22***** (SE .04).
- Split-sign robustness check, no numbers given: "when we include both the percentage of positive and
  negative words in an article as separate predictors ... both are positively associated with making
  the most e-mailed list. However, the coefficient on positive words is considerably larger than that
  on negative words." **The two coefficients are not reported.** Documented absence.

### A2.e Appendix — correlations between predictor variables (rows relevant to our targets)

`*` = significant at the 5% level. Lower-triangular. Transcribed rows: the nine content-characteristic
rows. **Omitted:** the 12 subsequent rows (Word count, Complexity, Author fame, Author female,
Missing, Top feature, Near top feature, Right column, Bulleted subfeature, More news, Middle feature
bar, Bottom list) and the corresponding right-hand columns, none of which bear on the targets.

| | Emotionality | Positivity | Awe | Anger | Anxiety | Sadness | Practical Utility | Interest | Surprise |
|---|---|---|---|---|---|---|---|---|---|
| Emotionality | 1.00 | | | | | | | | |
| Positivity | .04* | 1.00 | | | | | | | |
| Awe | –.02 | .02 | 1.00 | | | | | | |
| Anger | .04* | –.16* | –.21* | 1.00 | | | | | |
| Anxiety | .03* | –.18* | –.11* | .50* | 1.00 | | | | |
| Sadness | .00 | –.18* | .08* | .42* | .45* | 1.00 | | | |
| Practical utility | .06* | .04* | –.11* | –.12* | .07* | –.05* | 1.00 | | |
| Interest | .054* | .07* | .26* | –.13* | –.24* | –.19* | –.06* | 1.00 | |
| Surprise | –.10* | –.04* | .24* | –.01 | .00 | .05* | –.05* | .18* | 1.00 |

("Interest × Emotionality = .054*" is printed with three decimals in the original — a typesetting
inconsistency, reproduced verbatim.)

Relevant to us: the LIWC-derived Emotionality correlates with the hand-coded emotion ratings at
**|r| ≤ .06** (awe –.02, anger .04, anxiety .03, sadness .00). `[INFERENCE]` That is a
near-zero automated-vs-human convergence for the specific-emotion constructs — an *in-paper*
demonstration that a positive/negative word count does not recover discrete emotion, which is
stronger evidence than the LIWC manual's own .15-.20 figure and worth citing in our validity section.
The high inter-emotion correlations (anger-anxiety .50, anxiety-sadness .45, anger-sadness .42) also
indicate the human raters were not cleanly separating negative emotions.

## TARGET A3 — Other automatically-computable linguistic features

| Feature | Automatable? | How measured (verbatim) |
|---|---|---|
| Positivity | Yes | LIWC; % positive words − % negative words, from a 7630-word human-classified list |
| Emotionality | Yes | LIWC; % of words classified as either positive or negative |
| Word count | Yes | LIWC (Table 3); M = 1021.35, SD = 668.94 |
| Writing complexity | Yes | "SMOG Complexity Index (McLaughlin 1969)"; "essentially measures the grade-level appropriateness of the writing. Alternate complexity measures yield similar results." M = 11.08, SD = 1.54. Coefficient .05 (SE .04), **not significant in any model** |
| Author gender | Semi | "List mapping names to genders (Morton et al. 2003)"; gender-neutral / unlisted names resolved by RAs finding authors online |
| Author fame | Yes (web) | log of Google hits for first author's full name, as of February 15, 2009. M = 9.13, SD = 2.54 (logged) |
| **Practical utility** | **NO — manually coded** | 3 independent raters, 5-point Likert. M = 1.66, SD = 1.01. Effect: **+30%** per +1 SD; logit .34*** (SE .06) |
| **Interest** | **NO — manually coded** | 3 independent raters, 5-point Likert. M = 2.71, SD = .85. Effect: **+25%** per +1 SD; logit .29*** (SE .06) |
| **Surprise** | **NO — manually coded** | 3 independent raters, 5-point Likert. M = 2.25, SD = .87. Effect: **+14%** per +1 SD; logit .16** (SE .06) |
| **Awe / anger / anxiety / sadness / disgust** | **NO — manually coded** | as above |

So of the constructs a brand-voice tool would want, **exactly two are automated in this paper
(positivity, emotionality) and both come from LIWC.** Practical utility, interest and surprise — the
three most commercially attractive features — are all hand-coded, and the paper says explicitly that
automated systems for them did not exist.

Table 2 — PREDICTOR VARIABLE SUMMARY STATISTICS (full transcription; superscript a = "These summary
statistics pertain to the variable in question before standardization"):

| | M | SD |
|---|---|---|
| **Primary Predictor Variables** | | |
| Emotionality ᵃ | 7.43% | 1.92% |
| Positivity ᵃ | .98% | 1.84% |
| Awe ᵃ | 1.81 | .71 |
| Anger ᵃ | 1.47 | .51 |
| Anxiety ᵃ | 1.55 | .64 |
| Sadness ᵃ | 1.31 | .41 |
| **Other Control Variables** | | |
| Practical utility ᵃ | 1.66 | 1.01 |
| Interest ᵃ | 2.71 | .85 |
| Surprise ᵃ | 2.25 | .87 |
| Word count | 1021.35 | 668.94 |
| Complexity ᵃ | 11.08 | 1.54 |
| Author fame | 9.13 | 2.54 |
| Author female | .29 | .45 |
| Author male | .66 | .48 |

Note the emotion means (1.31-1.81 on a 1-5 scale) sit near the floor: NYT articles rarely evoke
strong discrete emotion, and SDs are .41-.71. `[INFERENCE]` The "+1 SD" effects are therefore
movements of roughly half a scale point on a 5-point rating — small absolute shifts.

## TARGET A4 — The corpus

- **Source:** "all New York Times articles that appeared on the newspaper's home page
  (www.nytimes.com) between August 30 and November 30, 2008 (**6956 articles**)."
- **Collection:** custom web crawler visiting the NYT home page **every 15 minutes** for the period.
  Captured per article: title, full text, author(s), topic area, NYT two-sentence summary; print
  section/page/publication date; and dates, times, locations and durations of every home-page
  appearance.
- **Length:** word count **M = 1021.35, SD = 668.94** (Table 2). No min/max, no truncation rule, and
  no minimum-length screen is reported. **Documented absence: they never state a lower length bound
  for reliable LIWC scoring.** `[INFERENCE]` At M ≈ 1021 words their documents are comfortably above
  our measured ~336-word distributional floor and above the 654-word CDI requirement — so their
  results say nothing about short-form text, and cannot be used to justify applying these features to
  social posts or product copy.
- **Hand-coded subsample:** n = 2566 (36.9% of 6956). Model 6 restricts to these.
- **Outcome measure:** binary — whether an article "earned a position on the most e-mailed list". NYT
  "continually reports which articles from its website have been the most e-mailed in the past 24
  hours"; the list was captured every 15 minutes. **20% of articles in the data set made the list.**
  Modelled as a single event because "Almost all articles that make the most e-mailed list do so only
  once."
- **Model:** logistic regression, day fixed effects, SEs clustered by day of release. Equation (1)
  reproduced in the paper as a logit with z-scored emotionality, positivity, awe, anger, anxiety,
  sadness plus control vector X_at.
- **Alternate DVs** (article rank, time on the most e-mailed list) exist only in the Web Appendix — not
  in this PDF. Documented absence.
- **Secondary corpus:** a supplementary crawler, started "halfway into our data collection", captured
  the NYT list of the 25 most-blogged articles over the previous 24 hours. Direction-only results, no
  coefficients: "More emotional, positive, interesting, and anger-inducing and fewer sadness-inducing
  stories are likely to make the most blogged list." **Practical utility reverses sign**: "a
  practically useful story is more likely to make the most e-mailed list, [but] practically useful
  content is marginally less likely to be blogged about." No numbers given for any of this.
- **Reader-mix figure** (footnote 1): shared with friends 42%, relatives 40%, colleagues 10%, others
  7%, based on 343 NYT readers.

## What is NOT in Paper A

1. No arousal lexicon, no ANEW/Warriner/Whissell norms, no valence-arousal-dominance ratings.
2. No LIWC licence terms, no EULA reference, no redistribution statement.
3. No per-dimension interrater alpha (only "all α's > .70").
4. No numeric automated-vs-human agreement for the LIWC ratings ("significantly positively
   correlated" only).
5. No coefficients for the positive-words / negative-words split model.
6. No disgust coefficient.
7. No minimum document length or any length-sensitivity analysis.
8. No word lists, no dictionaries, and no code are published with the paper. The Web Appendix (at a
   now-dead marketingpower.com URL) holds the human coding instructions, Winsorization summary stats
   (Tables WA1/WA2), and the alternate-DV analyses.
9. No effect size in any standardised metric (no odds ratios with CIs, no R² change per predictor, no
   Cohen's d). Only logits + SEs, McFadden's R², and the Figure 2 percentages.

---

# PAPER B — Kronrod, A. & Danziger, S. (2013), "'Wii Will Rock You!' The Use and Effect of Figurative Language in Consumer Reviews of Hedonic and Utilitarian Consumption"
*Journal of Consumer Research* Vol. 40 (December 2013), 726-739. File:
`<PAPERS_DIR>/671998.pdf` (15 pages). Electronically published July 25, 2013;
DOI 10.1086/671998.

## HEADLINE FOR OUR PURPOSES

**Figurative language was detected 100% by human raters, in every one of the four studies. There is
no computational component whatsoever — no lexicon, no parser, no classifier, no software of any
kind is named in the paper.** Per the brief's own decision rule: this idea is not automatable as
executed, and drops.

## TARGET B1 — How figurative language was detected

| Study | Role of figurativeness | Who determined it | Scale | Agreement |
|---|---|---|---|---|
| Experiment 1 (N = 342, MTurk) | **Manipulated**, not detected. Two experimenter-written hotel descriptions (5 bullet points each) | Authors wrote the stimuli; participants supplied a manipulation check | 7-point: 1 = not at all figurative, 7 = very figurative | n/a. Manipulation check: figurative M = 5.83 vs literal M = 2.37; F(1, 333) = 493.8, p < .001 |
| Experiment 2 (N = 198, Ben Gurion Univ.) | **Manipulated**, not detected. Four experimenter-written store-review excerpts per condition (Table 1) | Authors | none reported for figurativeness in Exp 2 | **No manipulation check on figurativeness reported for Experiment 2.** Documented absence |
| Experiment 3 (144 real Amazon headlines) | **Rated by humans** | "**One hundred students** from graduate and undergraduate classes at Michigan State University ... Participant analyzed the 144 review headlines on figurativeness" | 7-point: "1 = not figurative at all, 7 = very figurative" | **No interrater reliability statistic of any kind is reported for the 100 raters.** Documented absence |
| Experiment 4 (90 participant-written soap reviews) | **Coded by humans** | "**Two coders** blind to the purpose of the experiment coded the reviews" | **6-point** scale, "not figurative at all" → "highly figurative" | "the **intercoder agreement was 98%**" — percentage agreement only; no kappa, no alpha, no ICC |

Additional hand-coding in Experiment 4 (the moderator, review extremity):
> "**Two coders**, blind to the conditions and the purpose of the experiment, coded the 90 reviews on
> a **7-point scale of review extremity** (1 = not extreme at all, 7 = very extreme)."
**No agreement statistic is reported for the extremity coding.** Documented absence.

Conversational-norm typicality (the mediator) was also human-rated: Experiment 1 participants rated
how often they had encountered such language (1 = not at all often, 7 = very often) and whether the
language was typical for that type of service (1 = not at all typical, 7 = very typical); the two
items correlated r = .74 in Exp 1 and r = .94 in Exp 4's independent sample of 60 raters.

### Verdict on automatability

- **Zero automation.** No dictionary, no metaphor-detection algorithm (no MIP/MIPVU, no VUAMC, no
  Steen procedure), no software package, no annotation scheme with published guidelines. The paper's
  own working definition is conceptual only: "Figurative language is the use of words and expressions
  employing their indirect meaning, to convey an additional connotation beyond that of their lexical
  sense (Fogelin 1988)," with examples given for metaphor, word play, idiomatic expression, hyperbole,
  and sound imitation.
- **The construct is graded, not binary.** All four studies treat figurativeness as a continuous
  1-7 (or 1-6) intensity rating of a whole text, not as a count or a per-token label. `[INFERENCE]`
  Even a good automated metaphor detector would produce a different quantity (token-level labels) from
  what this paper validates (holistic perceived figurativeness), so their effect sizes would not
  transfer to an automated feature without fresh validation.
- **The 98% figure is weak evidence.** `[INFERENCE]` Percentage agreement on a 6-point scale is
  inflated by base rates, and Exp 4's means were M = 2.3 and M = 1.8 — i.e. nearly all reviews scored
  at the bottom of the scale. Chance agreement is therefore high and 98% raw agreement may reflect a
  floor effect rather than reliable discrimination. A chance-corrected statistic is not reported.

## TARGET B2 — Effect sizes and sample sizes

### Experiment 1 — N = 342 US residents from Amazon Mechanical Turk (mean age = 36; 49% female)
Design: 2 (consumption goal: hedonic vs. utilitarian) × 2 (language: figurative vs. literal) × 2
(format: ad vs. review), between subjects, 8 cells. Error df = 334 throughout (333 for manipulation
checks).

Product attitudes (3 items, α = .94, mean used):

| Effect | Statistic | Means |
|---|---|---|
| Three-way goal × language × format interaction | F(1, 334) = 4.2, p < .05 | — |
| **Ad condition:** main effect of language type only | F(1, 334) = 6.98, p < .01 | figurative M = 5.4 vs literal M = 4.9 |
| **Review condition:** goal × language interaction | F(1, 334) = 8.73, p < .005 | — |
| — figurative reviews, hedonic vs utilitarian | F(1, 334) = 21.51, p < .001 | hedonic M = 6.2 vs utilitarian M = 4.9 |
| — literal reviews, hedonic vs utilitarian | F < 1 (n.s.) | M_utilitarian = 5.8, M_hedonic = 5.9 |

Typicality (the mediator; 2 items, r = .74):

| Effect | Statistic | Means |
|---|---|---|
| Three-way interaction | F(1, 334) = 18.9, p < .001 | — |
| **Ad condition:** main effect of language | F(1, 334) = 36.4, p < .001 | figurative M = 3.9 vs literal M = 2.5 |
| **Review condition:** goal × language | F(1, 334) = 35.17, p < .001 | — |
| — figurative reviews | F(1, 334) = 24.3, p < .001 | hedonic goal M = 4.9 vs utilitarian goal M = 3.3 |
| — literal reviews | F(1, 334) = 11.9, p < .001 | utilitarian goal M = 4.5 vs hedonic goal M = 3.4 |

Mediation (Hayes 2013 PROCESS model 12, mediated moderation for three-way interactions), verbatim:
> "effect = .87, SE = .12, confidence interval: LLCI = .15, ULCI = .34 at 95% significance level"
`[INFERENCE]` This is internally incoherent as printed — a point estimate of .87 cannot lie inside a
[.15, .34] interval. Likely a transcription error in the published paper. Do not cite this number.

Manipulation checks: figurative M = 5.83 vs literal M = 2.37, F(1, 333) = 493.8, p < .001. Vacation
hotel judged more hedonic M = 3.93 vs business hotel M = 3.13, F(1, 333) = 11.29, p < .001.

### Experiment 2 — N = 198 students, Ben Gurion University (mean age = 25; 49% female)
DV = number of hedonic products chosen out of 5.
> "Participants who read figurative consumer quotes about the store chose significantly more hedonic
> products (M = 2.96) than those who read literal quotes (M = 2.51; t(1, 196) = 2.63, p < .01)."

TABLE 2 — "THE EFFECT OF LANGUAGE ON THE CHOICE PROPORTION OF THE HEDONIC PRODUCT FOR THE FIVE
PRODUCT PAIRS (EXPERIMENT 2)" (full transcription):

| Hedonic | Utilitarian | Figurative language | Literal language |
|---|---|---|---|
| Live concert CDs | Language learning CDs | .81 | .67 |
| Leisure and cooking books | Textbooks (e.g., accounting, finance) | .76 | .61 |
| Travel guides | Financial guides | .56 | .58 |
| DVD about water parks in the world | DVD about global warming | .56 | .39 |
| Digital-frame key holder | Cordless mouse for the computer | .75 | .24 |

(No per-pair significance tests given. Note pair 3 reverses direction, .56 < .58.)

TABLE 1 — the Experiment 2 stimuli (full transcription; this is the operational definition of
"figurative" in this paper, such as it is):

*Literal excerpts — "the following are reviews from consumers who visited the store":*
1. The store has a large product selection.
2. The personnel are very knowledgeable about the products sold in the store.
3. The product arrangement is very organized.
4. The personnel are extremely polite.

*Figurative excerpts — "the following are reviews from consumers who visited the store":*
1. The store's product selection is as abundant as a king's [handful].
2. The personnel are real professors regarding products sold in the store.
3. The products in the store are ordered like soldiers in a military inspection.
4. The personnel can offer the Queen of England lessons in politeness.

### Experiment 3 — 144 Amazon review headlines, rated by 100 MSU students
Stimulus construction: 44 MSU undergraduates suggested product categories in an online pretest; 30
undergraduates rated the suggestions on hedonism (1-7) and utilitarianism (1-7); the 4 most hedonic
(mean hedonism > 6, utilitarianism < 2) and 4 most utilitarian (utilitarianism > 6, hedonism < 2)
were selected. Hedonic: Wii game console, Chocmod Truffettes de France natural truffles, the comedy
movie *Night at the Museum*, the HedBanz game. Utilitarian: Hoover bagless upright stick vacuum
cleaner, Omron HEM-780 automatic blood pressure monitor with comfit cuff, Penetrex pain relief
therapy 2 oz., Tide original scent liquid laundry detergent. For each product, "the chronologically
first six headlines for 1-star, 3-star, and 5-star reviews" → 8 products × 18 headlines = 144.

Analysis: nested ANOVA — review extremity (1/3/5 star) × product type (hedonic/utilitarian), product
(8) nested in product type, headlines (144) nested in review extremity × product type. DV =
figurativeness rating.

| Effect | Statistic | Means (SD) |
|---|---|---|
| Product type (H3a) | F(1, 6) = 991.30, p < .001 | hedonic M = 4.1, SD = 1.94; utilitarian M = 2.8, SD = 1.73 |
| Review extremity | F(2, 12) = 62.46, p < .001 | 5-star M = 3.87, SD = 1.97; 1-star M = 3.57, SD = 1.99; 3-star M = 3.01, SD = 1.73 |
| Product type × extremity (H4) | F(2, 12) = 66.94, p < .001 | — |
| — hedonic products | (from Figure 2 labels) | M_1star = 4.45, SD = 1.89; M_3star = 3.10, SD = 1.73; M_5star = 4.74, SD = 1.77 |
| — utilitarian products | "review extremity did not influence figurative language use" | M_1star = 2.70, SD = 1.68; M_3star = 2.92, SD = 1.72; M_5star = 3.01, SD = 1.76 |

`[INFERENCE]` F(1, 6) = 991.30 with 6 error df is a product-level test (8 products, nested design),
not a headline-level test — so the effective n for the hedonic/utilitarian contrast is **8 products**,
not 144 headlines and not 100 raters. That is an extremely thin basis for the headline claim, and it
is the single biggest generalisability weakness in the paper. Figure 2 confirms the bar labels
4.45 / 2.70, 3.10 / 2.92, 4.74 / 3.01.

Example headlines given: highly figurative, chocolate truffles — "Holy Moly!"; low figurativeness,
blood pressure monitor — "very accurate."

### Experiment 4 — N = 90 MSU students (mean age = 26, 48% female), + 60 independent raters
Manipulation: participants used liquid soap for a hedonic purpose (blowing bubbles) or a utilitarian
purpose (washing a spoon), then wrote a review of the soap. Product held constant.

| Effect | Statistic | Means |
|---|---|---|
| Figurativeness, bubbles vs spoon (H3a) | t(1, 88) = 2.12, p < .05 | bubbles M = 2.3 vs spoon M = 1.8 (6-point scale) |
| Evaluation type main effect (affective vs rational) | F(1, 88) = 61.7, p < .001 | rational M = 5.03 vs affective M = 4.13 |
| Evaluation × use interaction | F(1, 88) = 77.2, p < .001 | — |
| — affective evaluations | F(1, 88) = 6.6, p < .05 | bubbles M = 4.5 vs spoon M = 3.8 |
| — rational evaluations | F(1, 88) = 25.3, p < .001 | spoon M = 5.7 vs bubbles M = 4.4 |
| — main effect of use | p = .23 (n.s.) | "indicating the soap served the hedonic and utilitarian purposes equally well" |
| Conversational norms: figurativeness × use on typicality (PROCESS model 1) | F(1, 86) = 7.5, p < .01 | — |
| — hedonic consumption slope | β = .11, t(1, 86) = 1.57, p = .12 (**failed to reach significance**) | — |
| — utilitarian consumption slope | β = –.26, t(1, 86) = –2.6, p < .01 | — |
| Extremity regression: review extremity | β = .99; t(1, 86) = 7.41, p = .001 | — |
| Extremity regression: product use dummy | β = 1.00; t(1, 86) = 3.38, p = .01 | — |
| Extremity regression: interaction | β = –.50; t(1, 86) = –5.60, p = .001 | — |
| — simple slope, utilitarian (spoon) | β = –.006; t = –0.08, p = .93 (n.s.) | — |
| — simple slope, hedonic (bubbles) | β = .493; t = 7.87, p < .001 | — |
| Spotlight, +1 SD extremity | t = –6.12, p < .001 | figurativeness higher when use hedonic |
| Spotlight, –1 SD extremity | t = 1.95, p = .054 (marginal) | figurativeness higher when use **utilitarian** |

Note the paper's own admission that the key H3b mediating slope for hedonic consumption was null
(p = .12); the significant half of that interaction is the *negative* utilitarian slope.

### Effect sizes: what is missing
**No standardised effect size is reported anywhere in Paper B** — no η², no partial η², no Cohen's d,
no R², no confidence intervals except the malformed PROCESS interval in Exp 1. Only F/t statistics,
p-values, raw means and (in Exp 3) SDs. Documented absence.

## TARGET B3 — The hedonic/utilitarian distinction: operationalisation, and could it be computed from text?

Three different operationalisations across the four studies, **none of them derived from the review
text**:

1. **Consumption goal manipulated by scenario, product held constant** (Experiments 1 and 4). Exp 1:
   the same hotel framed as serving "a business trip" (utilitarian) or "a vacation trip" (hedonic) —
   "We used a single product (but varied the consumption goal with which it was associated) to
   eliminate effects resulting from idiosyncratic differences between hedonic and utilitarian
   products." Exp 4: the same liquid soap used for "blowing bubbles" (hedonic) vs "washing a spoon"
   (utilitarian).
2. **Product-level pretest ratings** (Experiments 2 and 3). Two independent 7-point scales, not one
   bipolar scale: hedonism (1 = not hedonic at all, 7 = very hedonic) and utilitarianism (1 = not
   utilitarian at all, 7 = very utilitarian), rated by 30 undergraduates over categories nominated by
   44 others. Selection thresholds: hedonic = "mean on hedonism above 6 and utilitarianism below 2";
   utilitarian = "mean on utilitarianism above 6 and hedonism below 2".
3. **Manipulation-check measures.** Exp 1: a single "7-point semantic differential scale with
   'hedonic' and 'utilitarian' as anchors" (vacation M = 3.93 vs business M = 3.13; F(1, 333) = 11.29,
   p < .001). Exp 4: eight 7-point items — "pleasant, exciting, fun, indulgent" (affective/hedonic)
   and "useful, high quality, convenient, efficient" (rational/utilitarian). "The first four ratings
   gauged affective evaluations and the last four assessed rational evaluations."

Theoretical anchor: hedonic = emotional, utilitarian = rational, cited to Alba & Williams 2013; Babin,
Darden & Griffin 1994; Chaudhuri & Ligas 2006; Dhar & Wertenbroch 2000; Voss, Spangenberg & Grohmann
2003; Botti & McGill 2011 ("hedonic consumption is more 'affectively rich'"). **The Voss et al. (2003)
HED/UT scale is cited in the reference list but the paper does not state that it administered that
scale** — the Exp 4 eight items are the authors' own. Documented absence.

Could it be computed from text? **Not from this paper.** `[INFERENCE]`
- The hedonic/utilitarian label is attached to the *referent* (product, or purpose of use), never to
  the review text. In Exps 1 and 4 the text is deliberately held constant across the H/U conditions,
  which means the paper's design makes text-based H/U classification impossible by construction.
- The closest text-adjacent signal is the Exp 4 evaluation-item split (pleasant/exciting/fun/indulgent
  vs useful/high quality/convenient/efficient). Those 8 words could seed a lexicon, but the paper
  gives no word lists, no frequencies, and never applies them to text — only as Likert self-reports.
- Product-category H/U classification is separately automatable in practice (from catalogue taxonomy,
  not from text), but the paper supplies neither the pretest category list nor the raw ratings.

## What is NOT in Paper B

1. No computational figurative-language detection of any kind. No lexicon, no software, no algorithm,
   no annotation guidelines document.
2. No chance-corrected interrater reliability anywhere. Only "intercoder agreement was 98%" (raw
   percentage, 2 coders, Exp 4 figurativeness) and no statistic at all for Exp 3's 100 raters or for
   the Exp 4 extremity coding.
3. No standardised effect sizes (no η², d, R², or usable CIs).
4. No figurativeness manipulation check in Experiment 2.
5. No text-derived hedonic/utilitarian measure.
6. No review length, word count, or any other automatable text statistic. Experiment 3 used
   *headlines* only, justified as "they represent a concise representative part of a text (Kronrod and
   Engel 2001; Leigh 1994)" — so the longest natural texts analysed are Amazon headlines and 90
   student-written soap reviews of unstated length. **No length is reported for any text in the
   paper.**
7. No data or stimuli release. The JCR copyright notice at the end restricts copying/redistribution.

---

# Cross-cutting implications for the brand-voice tool

1. **Neither paper gives us an automatable arousal or figurativeness feature.** Berger's arousal is
   theory-assigned to hand-coded emotions; Kronrod's figurativeness is hand-rated end to end. Both
   would need a from-scratch detector plus fresh validation, which is out of scope for a
   dictionary-and-parser tool.
2. **Berger's Appendix is a citable, third-party demonstration of our validity ceiling.** LIWC
   positive/negative word rates correlate with human ratings of discrete emotion at |r| ≤ .06
   (emotionality × awe = –.02, × anger = .04, × anxiety = .03, × sadness = .00). That is a stronger,
   independent statement than the LIWC manual's .15-.20 and it is in a top-tier marketing journal.
3. **The two automated features Berger does use are precisely the LIWC-dependent ones we cannot
   ship**, and the paper documents no licence — only "Roger Booth and James W. Pennebaker provided
   access to LIWC." No reuse precedent for us.
4. **Berger's SMOG readability coefficient was never significant** (.05, SE .04, in all three models
   that include it). Useful as an honest caveat when we report readability: in the one large-corpus
   virality study that included it, complexity did nothing.
5. **Length asymmetry.** Berger's documents average 1021.35 words (SD 668.94) — above our 654-word CDI
   requirement. Kronrod reports no lengths at all and the longest natural texts are Amazon headlines.
   Neither paper supports applying distributional features to short brand copy, and neither reports a
   minimum-length threshold, which strengthens our position that our ~336/654/25,000-word constraints
   are a differentiator rather than a limitation.
6. **Practical utility / interest / surprise stay off the roadmap.** They are the strongest content
   predictors in Berger (+30%, +25%, +14% per +1 SD) and all three are hand-coded, with the paper
   stating that automated systems for them did not exist.
