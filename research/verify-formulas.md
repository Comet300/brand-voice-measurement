# Adversarial verification: can the four LIWC-22 summary variables be reimplemented from published information?

**Verifier role:** adversarial. Goal was to REFUTE the claim, not support it.
**Date:** 2026-07-30. **Claim under attack:** "The four LIWC summary variables (Analytic, Clout, Authentic, Tone) can be reimplemented from published information."

**Headline verdict: PARTIALLY_TRUE, and the research phase was wrong in BOTH directions.**
- Research note 01 said "only Analytic has a published reconstructible formula" and Clout/Authentic/Tone are "UNKNOWN and unreimplementable". **That is too pessimistic** — I found a published component-level Clout formula in two independent peer-reviewed papers, one of which traces to a paper co-authored by LIWC's own authors (Boyd, Pennebaker).
- Research note 06 said "three of the four summary variables have published, citable, reimplementable formulas" and put Tone at "MEDIUM-HIGH" fidelity. **That is too optimistic** — no source publishes weights or the normalisation for ANY of the four, and my own empirical test shows Tone's register-level residual is ±6 percentile points and Authentic's is ±12.

---

## 1. What is published, per variable — exact transcriptions

### 1.1 ANALYTIC — the only one with a complete, primary-source, closed-form formula

**Primary source opened:** Pennebaker, Chung, Frazee, Lavergne & Beaver (2014), *PLOS ONE* 9(12):e0115844, CC BY.
Downloaded publisher PDF (`journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0115844&type=printable`, HTTP 200, 147,439 bytes), extracted with `pdftotext -layout` to `/tmp/pcf2014.txt`. Page 5, lines 259-280 of extraction:

> "A principal components analysis on the eight dimensions yielded a single factor that accounted for **35.1% of the variance**. As described below, the single factor was referred to as a categorical–dynamic index, or CDI. Although all eight function word categories loaded on a single dimension, two had positive loadings (articles, prepositions) and the remainder had negative loadings (personal pronouns, impersonal pronouns, auxiliary verbs, conjunctions, adverbs, and negations). For each person, a single standardized factor score was computed using the factor loadings. In addition, a simpler unit-weighted CDI was created:
> **CDI = 30 + article + preposition - personal pronoun - impersonal pronoun – auxiliary verb – conjunction – adverb – negation.**
> The reason for the unit-weighted CDI score was to construct a simple, transparent algorithm that could be applied to other samples. Note that the value 30 was added to the word percentages so that the resultant score was typically positive. The factor analytically derived component score from the single factor was highly correlated with the simpler additive model, **r(25,973) = .98** … The unstandardized **Cronbach's alpha of the 8-item index was .71**."

(Note: the extraction renders "=" as "5" in places — "CDI530", "r(25,973)5.98" — a known pdftotext ligature artefact for this typeface. The 2014 PLOS text is unambiguous in the rendered PDF.)

**Also published:** the full 8×8 function-word Pearson correlation matrix (Table 2, N=25,973), which makes the factor-score variant re-derivable, and coverage: "The eight function word categories represented a total of approximately **370 words** and accounted for **57.1% (SD = 3.58%)** of all words used in the essays".

**Verdict for Analytic:** formula with actual coefficients (all unit, +1/-1, plus constant 30) IS published. Only the raw→percentile transform is not.

### 1.2 TONE — a published formula, but it is only a two-term difference, not the LIWC variable

**Primary source opened:** Cohn, Mehl & Pennebaker (2004), *Psychological Science* 15(10). Downloaded `pdodds.w3.uvm.edu/files/papers/others/2004/cohn2004a.pdf` (HTTP 200, 148,813 bytes), extracted to `/tmp/cohn.txt`. Lines 143-148 verbatim:

> "**Emotional Positivity.** The emotional-positivity index was calculated as the difference between the LIWC scores for positive emotion words (e.g., happy, good, nice) and negative emotion words (e.g., kill, ugly, guilty). Across time periods, these scores were virtually mirror images. Higher scores indicate greater overall emotional positivity."

That is the entire published formula: `posemo − negemo`. No weights, no constant. The paper scales it as "changes from baseline standardized within preoccupation group", i.e. per-person SD deviations, not any absolute scale.

**Note the version trap:** the LIWC-22 manual (extracted line 1138) states the 2015 posemo/negemo correspond to LIWC-22 `tone_pos`/`tone_neg`, but Table 4 (line 1008) puts **Tone at only r = 0.84 with its LIWC2015 predecessor** — the weakest of the four summary variables across versions.

### 1.3 AUTHENTIC — published coefficients exist, but for a DIFFERENT variable, and the biggest term is retired

**Primary source opened:** Newman, Pennebaker, Berry & Richards (2003), *PSPB* 29(5). Downloaded `communicationcache.com/uploads/1/0/8/8/10887248/lying_words-_predicting_deception_from_linguistic_styles.pdf` (HTTP 200, 101,394 bytes), extracted to `/tmp/newman.txt`. Table 3, "General prediction equation: All 5 studies combined" (accuracy 59/62/61, adjusted R² = 8), lines 423-430 verbatim:

| LIWC Category | coefficient |
|---|---|
| First-person pronouns | .260 |
| Third-person pronouns | .250 |
| Negative emotion | −.217 |
| Exclusive words | .419 |
| Motion verbs | −.259 |

Table 3 note, verbatim (lines 434-437): "**Coefficients in the negative direction mean that liars used the category at a higher rate. All coefficients are significant at p < .05 or better.**"

Input scaling, verbatim (lines 265-267): "**Finally, before performing any analyses, all of the LIWC categories were standardized within study by converting the percentages to z scores.**" — z-scores, not raw percentages. This differs from the CDI's convention.

Equation form, footnote 3 verbatim (lines 629-631): "Study 1 was predicted with the following equation: (z score for negative emotion words * –.268) + (z score for sense words * .270) + (z score for exclusive words * .452) + (z score for motion verbs * –.310)."

Performance, verbatim (lines 366-378): "the general equation explained **8% of the variance** and correctly classified **59% of liars and 62% of truth-tellers**, χ²(6, N = 568) = 49.82, p < .001, for an overall accuracy rate of **61%**." And the paper's own caveat: "the markers were more consistent among the abortion studies, and the general equation explained a notably smaller percentage of the variance in the nonabortion studies."

**Three fatal problems for using this as Authentic:**
1. "Exclusive words" — the largest coefficient (.419) — was **removed from LIWC in 2015**. I confirmed this in the primary source: LIWC2015 Development manual (downloaded `liwc.app/static/documents/LIWC2015 Manual - Development and Psychometrics.pdf`, HTTP 200, 664,513 bytes; extracted `/tmp/liwc2015dev.txt` lines 324-330) lists among removed categories: "Inhibition words / Inclusives / **Exclusives**".
2. The equation predicts **truthfulness in a two-class deception task**, not "authenticity". The vendor has itself walked the construct back (liwc.app/help/liwc, fetched: Authentic "originally derived from a series of studies where people were induced to be honest or deceptive," now understood as reflecting **self-monitoring**).
3. **A completely different component set is what actually appears in the published Authentic literature.** See §1.5.

### 1.4 CLOUT — a component-level formula IS published in secondary literature; the primary paper is paywalled

**This is where the research phase was wrong.** Note 01 recorded Clout as "UNKNOWN and unreimplementable"; note 06 recorded "I COULD NOT VERIFY WHETHER THIS PAPER PUBLISHES A CLOUT FORMULA". I confirmed the primary paper is inaccessible but found the formula stated in the peer-reviewed literature.

**Primary paper access — confirmed CLOSED (I re-verified independently):**
- OpenAlex `works/doi:10.1177/0261927x13502654` → `{'is_oa': False, 'oa_status': 'closed', 'oa_url': None, 'any_repository_has_fulltext': False}`; one location only, non-OA, *Journal of Language and Social Psychology*.
- Semantic Scholar Graph API `DOI:10.1177/0261927X13502654` → `openAccessPdf: {"url": "", "status": "CLOSED"}`, abstract elided by publisher.
- `sage.cnpereading.com/doi/10.1177/0261927X13502654` fetched: "Restricted access", front matter + abstract + reference list only, **no equations or coefficients anywhere on the page**.
- Four candidate mirrors probed with curl: `cs.cmu.edu/~ylataus/...` 404; `citeseerx` 500; `liwc.wpengine.com/wp-content/uploads/2013/10/...` 404; `researchgate.net/profile/Arthur-Graesser/publication/273593067` 403. academia.edu 403.
- Europe PMC exact-phrase searches `"clout was calculated"`, `"clout is calculated"`, `"clout score was computed"` → **0 hits each**.

**But the formula is published, at component level with unit signs, in two independent peer-reviewed papers:**

(a) **PMC10951834** — *J Med Internet Res*, "What's in a Name? Experimental Evidence of Gender Bias in Recommendation Letters Generated by ChatGPT". Retrieved full text XML from Europe PMC REST. Methods, verbatim:
> "LIWC also generates 4 summary variables [26] for each text file, two of which were selected for the reported work: **analytic language, computed based on the formula [articles + prepositions – pronouns − auxiliary verbs – adverb – conjunctions − negations]**, and **clout language, computed based on the formula [we-words + you-words + social words − i-words − swear words – negations − differentiation words]**."

(b) **PMC11875371** — "A randomized controlled trial of a compassion-centered spiritual health intervention…". Retrieved full text XML. Verbatim, near-identical wording:
> "Analytic thinking … is calculated based on the formula: **[articles + prepositions - pronouns - auxiliary verbs - adverb - conjunctions - negations]** [40]. Clout is thought to reflect the expressive confidence of the speaker and it is calculated based on the formula: **[we-words + you-words + social words - i-words - swear words - negations - differentiation words]** [40]."

**Both trace to the same citation, and it matters who wrote it.** I resolved PMC11875371's ref [40] from its XML reference list: **Jordan KN, Sterling J, Pennebaker JW, Boyd RL. "Examining long-term trends in politics and culture through language of political leaders and cultural institutions." PNAS 2019;116(9):3476-81. PMC6397582.** That is a paper co-authored by **Pennebaker and Boyd — the authors of LIWC itself and of the LIWC-22 manual.** PMC10951834's ref [26] is the same Jordan et al. 2019 PNAS paper.

**I opened Jordan et al. 2019.** Downloaded `europepmc.org/articles/PMC6397582?pdf=render` (HTTP 200, 669,653 bytes), extracted to `/tmp/p6_nl.txt`. Lines 115-119, verbatim:
> "The algorithm developed from the project of Kacewicz et al. (12) is formally referred to as clout. **The measure is calculated from the findings that people high in power (e.g., leaders) tend to use we words (i.e., first person plural pronouns) and social words more while using fewer I words, negations, and swear words.**"

**Critical finding: Jordan et al. 2019 does NOT contain the seven-term formula the two secondary papers attribute to it.** The PNAS prose names five components (we, social, i, negate, swear) and omits **you-words** and **differentiation words**. So the widely-copied seven-term Clout expression is a downstream elaboration whose exact provenance I could not establish. It may come from the PNAS SI Appendix (§1 and Table S2 are cited in the text) — which I could NOT retrieve: `pnas.org/doi/suppl/...sapp.pdf` 403, `pnas.org/action/downloadSupplement` 403, Europe PMC `bin/` path 404/301.

(c) A third independent statement of the component sets, with signs but not weights: **PMC12851482**, *PLOS ONE* 10.1371/journal.pone.0340873, Table 3 "Example words of LIWC clout and authenticity composite measures", retrieved verbatim from full text XML:

| Measure | Category | Example Words | Association |
|---|---|---|---|
| Clout | First-Person Singular Pronouns | I, me, my, myself | − |
| Clout | First-Person Plural Pronouns | we, our, us, lets | + |
| Clout | Second-Person Pronouns | you, your, yourself, u | + |
| Authenticity | First-Person Pronouns | I, me, my, mine | + |
| Authenticity | Insight | aware, think, know, feel | + |
| Authenticity | Differentiation | but, except, without, if | + |
| Authenticity | Relative | above, now, near, here | + |
| Authenticity | Discrepancy | must, should, could, would | − |
| Authenticity | Third-Person Pronouns | she, he, her, his | − |

Same paper, verbatim: "These measures are calculated using **LIWC's proprietary algorithms** and reported as standardized percentile scores ranging from 1 to 99 … **Although the specifics of how these measures are calculated are not disclosed from LIWC**, Table 3 provides example words associated with clout and authenticity."

### 1.5 The Authentic component set that actually circulates is NOT Newman's

Note the divergence. Newman et al. 2003's five predictors are {ppron+, shehe+, negemo−, exclusive+, motion−}. The component set in PMC12851482 is {i+, insight+, differ+, relative+, discrep−, shehe−}. **`shehe` flips sign between the two.** `insight`, `relative` and `discrep` appear in neither Newman equation. So even the "which categories feed in and in which direction" question has **two mutually inconsistent published answers** for Authentic.

### 1.6 What the vendor itself says — no weights anywhere

- **LIWC-22 Development Manual** (local corpus, lines 304-311, verbatim): "In addition to standard LIWC dimensions based on percentage of total words, four summary variables were calculated: analytical thinking (Pennebaker et al., 2014), clout (Kacewicz et al., 2014), authenticity (M. L. Newman et al., 2003), and emotional tone (Cohn et al., 2004). Each summary variable builds upon previously-published research from our lab; measures are calculated, then **converted to percentiles based on standardized scores from large comparison corpora. The summary variables are the only non-transparent dimensions in the LIWC-22 output.** The summary measures have been adjusted against new norms but are conceptually consistent with the scores calculated in LIWC2015."
- **LIWC2015 Development Manual** (I downloaded and read it myself; lines 314-320, verbatim): "**It must be emphasized that the summary variables are the only non-transparent dimensions in the LIWC2015 output.**"
- **LIWC2015 Operator's Manual** (I downloaded `s3-us-west-2.amazonaws.com/downloads.liwc.net/LIWC2015_OperatorManual.pdf`, HTTP 200, 575,186 bytes; extracted `/tmp/op.txt` lines 853-858, verbatim): "Four summary variables based on algorithms that the Pennebaker Lab has published over the last several years. References to the relevant papers are available in the Pennebaker, Boyd, Jordan, Blackburn, and Chung (2015) language manual. **Due to prior commercial agreements, the precise algorithms are not available.** Note that the four summary variables have been re-scaled so that they reflect a **100-point scale ranging from 0 to 100**."
- **liwc.app/help/liwc** (fetched): "Each of the summary measures are algorithms derived from various LIWC variables based on previous empirical research." … "standardized scores that have been converted to percentiles (based on the area under a normal curve)," "**ranging from 1 to 99**." … "**Although the algorithms are proprietary, you can compute them by going to the research articles on which they are based.**"
- **Scale-range contradiction confirmed**: Operator's Manual says 0–100; liwc.app says 1–99; LIWC-22 manual Table 3 note says "transformed to a scale from 1 to 100". Three different bounds from the same vendor. Do not hardcode.
- **Receptiviti API docs** (`docs.receptiviti.com/frameworks/proportional-frameworks/liwc`, fetched): no formulas, no component categories, no weights. Summary variables appear only as example JSON values on a **0–1** scale (`"clout": 0.5`), i.e. a third scaling convention.

### 1.7 The normalisation target is unobtainable

The LIWC-22 manual states the comparison corpus "cannot be made publicly available". The published companion workbook (`LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx`, already in `research/`) contains **means and SDs only — no distributions, no percentiles**. So even a perfect raw composite cannot be mapped to LIWC's 1–99 scale from public data.

---

## 2. Third-party reimplementations: I found no validated one, and confirmed the folk formulas are wrong

- GitHub code search (5 independent queries via the GitHub MCP): the only project attempting all four is **`BowTiedSwan/liwc-toolkit`** (0 stars, created 2026-07-22). Its own source comment concedes the implementations "are **NOT validated reproductions of LIWC output**". Its coefficients (0.12, 0.25, 0.5, 0.7, 0.3, 0.6, logistic squashing) appear in no published source I could find. Four further code searches for a Clout formula with weights returned **0 results**.
- Europe PMC searches for a published reimplementation-vs-official correlation: `"correlated with the official LIWC"` 0 hits; `"compared to LIWC output" AND correlation AND replication` 0 hits; `LIWC AND "our replication of" AND "summary variable"` 0 hits; `LIWC AND "our python implementation"` 0 hits; `"we implemented the LIWC" AND correlat*` 0 hits; `"convergent validity" AND LIWC AND "our own implementation"` 0 hits; `LIWC AND "reproduced the summary variables"` 0 hits.
- **No source anywhere reports a correlation between a reimplementation and official LIWC summary-variable output.** The "approximately" in the task's question has no published quantification. I therefore measured it myself.

---

## 3. My own empirical test — the strongest evidence in this document

I used the vendor's own published norms (`liwc22_norms.csv`, derived from the official Test Kitchen workbook) to compute each published/circulating formula from the LIWC-22 component-category means for all **15 registers**, and compared against the official summary-variable means for the same 15 registers. This is a genuine held-out test: the component means and the summary means are both published, and LIWC did not choose them to agree.

### 3.1 Correlation with official register means (N=15)

| Reconstruction | vs official | Pearson r | Spearman ρ |
|---|---|---|---|
| CDI (Pennebaker 2014, unit weights) | Analytic | **+0.998** | +0.996 |
| we+you+Social−i−swear−negate−differ (published secondary) | Clout | **+0.965** | +0.971 |
| we+Social−i−negate−swear (PNAS prose, 5-term) | Clout | +0.925 | +0.896 |
| tone_pos − tone_neg (Cohn 2004) | Tone | **+0.981** | +0.989 |
| i+insight+differ−discrep−shehe (PLOS Table 3 comps) | Authentic | +0.936 | +0.907 |
| **Newman 2003 published betas** on z-scored LIWC-22 nearest equivalents (ppron, shehe, emo_neg, differ-as-exclusive, motion) | Authentic | **+0.225** | +0.311 |

**The single most important row is the last one.** The one variable with *actual published numeric coefficients* for Authentic reproduces LIWC's Authentic at **r = 0.22** — essentially nothing. The unweighted component set from a secondary paper does far better (r = 0.94). This directly refutes the note-06 framing that Authentic is reconstructible "from published logistic betas": using the published betas makes it *worse*, not better.

### 3.2 Absolute error after fitting the best possible 2-parameter normal percentile transform

For each formula I grid-searched (μ, σ) to minimise `RMSE(100·Φ((raw−μ)/σ), official)` over the 15 registers. This is a *generous upper bound* on achievable fidelity — it fits the transform to the answer.

| Variable | Best formula | Implied ref μ, σ | **RMSE (percentile pts)** | Worst residual |
|---|---|---|---|---|
| Analytic | CDI | 13.39, 15.06 | **0.90** | Emails +2.01 |
| Tone | tone_pos − tone_neg | 2.11, 3.24 | **2.56** | Applications −6.13, Tweets +6.11 |
| Clout | 7-term secondary formula | 5.77, 8.49 | **4.00** | Applications +7.19, TAT −6.20 |
| Authentic | i+insight+differ−discrep−shehe | 6.08, 8.23 | **6.37** | Speeches +12.16, Short Stories −11.37 |

Simple OLS for Analytic: `official ≈ 19.66 + 2.258 × CDI`, max residual **2.96 percentile points** across all 15 registers.

### 3.3 Clout and Authentic variant sweep — component choice matters a lot

| Clout variant | RMSE |
|---|---|
| published secondary 7-term | **4.00** |
| we+you+Social−i (drop swear/negate/differ) | 5.02 |
| we+you+shehe−i | 5.79 |
| PNAS prose 5-term | 7.15 |
| folk: we+you−i−swear | 9.17 |
| pronoun-only we+you−i | 9.36 |
| Social alone | 10.88 |

| Authentic variant | RMSE |
|---|---|
| PLOS comps + Relative expanded as space+time+motion | **1.52** |
| `i` alone | 4.73 |
| PLOS comps (relative omitted) | 6.37 |
| i+insight−discrep | 6.14 |
| i − shehe | 7.07 |

Two things follow. (a) The 7-term Clout expression, whose provenance I could NOT trace to a primary source, outperforms the 5-term expression I *did* verify in Pennebaker/Boyd's own PNAS paper — so the best-fitting formula is the least-sourced one. (b) Authentic's fit swings from 6.37 to 1.52 purely on how you operationalise "Relative"; the LIWC-22 manual (line 975) documents Relativity as "sum of time, space, motion words" but also lists it among the categories **deleted** in LIWC-22, so that operationalisation is a guess.

### 3.4 Null test — is this fit meaningful, or does anything correlate at register level?

Two null models over 15 registers, using randomly chosen signed composites of 5–8 arbitrary LIWC-22 categories:

**Correlation null (4,000 draws per target):**

| Target | median \|r\| | p90 | p99 | max | frac \|r\|>0.90 |
|---|---|---|---|---|---|
| Analytic | 0.539 | 0.889 | 0.962 | 0.986 | **8.4%** |
| Clout | 0.246 | 0.570 | 0.832 | 0.965 | 0.2% |
| Authentic | 0.418 | 0.706 | 0.908 | 0.963 | 1.1% |
| Tone | 0.241 | 0.545 | 0.753 | 0.884 | 0.0% |

**RMSE null after best 2-param fit (400 draws per target):**

| Target | min | p5 | median | frac<2 | frac<4 | frac<6.5 |
|---|---|---|---|---|---|---|
| Analytic | 6.41 | 11.25 | 23.67 | 0.000 | 0.000 | 0.003 |
| Clout | 11.88 | 15.17 | 19.11 | 0.000 | 0.000 | 0.000 |
| Authentic | 7.27 | 12.87 | 18.61 | 0.000 | 0.000 | 0.000 |
| Tone | 7.05 | 11.22 | 14.05 | 0.000 | 0.000 | 0.000 |

**Interpretation, honestly stated:** the correlation null shows |r| > 0.90 is *not* impressive for Analytic (8.4% of random junk clears it) — so the note-06 style of evidence (direction and magnitude "match the construct") is weak evidence. But the RMSE null is decisive: **0/400 random composites reached RMSE < 6.5** for any target, while all four published formulas land at 0.90–6.37. The published formulas are recovering real structure, not fitting noise.

### 3.5 The load-bearing caveat on my own test

This is a **register-mean-level** test with N=15, not a document-level test. Between-register variance is enormous (Analytic spans 9.46 to 87.62) and easy to track; **within-register, document-to-document agreement is untested and could be far worse.** I cannot test it: LIWC-22 is not installed, no license is owned, and the Test Kitchen corpus "cannot be made publicly available". Any per-document fidelity claim would be unsupported. Treat the RMSE figures as a **ceiling**, not an estimate.

Also: 15 registers, 2 fitted parameters per formula, and I chose which formula variant to report — so the RMSE numbers are mildly optimistic even at register level.

---

## 4. What I could not obtain

1. **Kacewicz et al. (2014) full text.** Confirmed closed via OpenAlex and Semantic Scholar; 6 access routes failed. Whether it prints a Clout formula with weights remains **UNKNOWN**. The two secondary papers that state a Clout formula do **not** cite Kacewicz for the formula — they cite Jordan et al. 2019 PNAS.
2. **Jordan et al. 2019 PNAS SI Appendix** (§1, Table S2). Three retrieval routes 403/404. This is the single most likely public home of the authoritative Clout component list, since it is by LIWC's own authors, and it is the top-priority follow-up.
3. **The provenance of the 7-term Clout formula.** Two peer-reviewed papers state it verbatim and cite a paper that states only 5 of the 7 terms. Origin of `you-words` and `differentiation words` in that expression: **unresolved**.
4. **Any weights for Clout or Tone, in any source.** Every published statement is unit-signed component addition.
5. **Any published reimplementation-vs-official correlation.** 7 targeted Europe PMC searches, 5 GitHub code searches → none exists.
6. **Document-level fidelity.** Requires a LIWC-22 license.
7. **The reference distribution** (mean/SD or percentiles) LIWC uses for the percentile transform. Not in the manual, not in the workbook, corpus not shareable. My §3.2 implied μ/σ are *my fitted values*, not LIWC's.
8. WebSearch is unavailable in this environment; discovery went via DuckDuckGo HTML proxy, Europe PMC / OpenAlex / Semantic Scholar / Crossref APIs, GitHub MCP, and direct curl. One DuckDuckGo query returned unrelated social-media noise for the word "clout". "I found no X" is a statement about my search, not proof of absence.

---

## 5. Corrections to the research phase

| Research-phase claim | Status |
|---|---|
| 01: "Only Analytic has a published reconstructible formula"; Clout/Authentic/Tone "UNKNOWN and unreimplementable" | **Too pessimistic.** Clout has a component-level formula in ≥2 peer-reviewed papers tracing to a Pennebaker/Boyd paper; Tone has a primary-source formula; Authentic has two (inconsistent) published component sets. |
| 06: "three of the four summary variables have published, citable, reimplementable formulas … Clout is the one genuine gap" | **Too optimistic in the wrong place.** Clout actually fits better (RMSE 4.00) than Authentic (6.37). And Newman's *published betas* — 06's evidence for Authentic being reconstructible — reproduce official Authentic at r = 0.22. |
| 06: Tone at "MEDIUM-HIGH" fidelity, "only the word lists differ" | **Overstated.** ±6 percentile points at register level; Tone is also the weakest summary variable across LIWC versions (r = 0.84 vs LIWC2015). |
| 01/06/08: normalisation to 1–99 is undisclosed | **CONFIRMED** from four vendor sources. |
| 04: "Bring-your-own-dictionary forfeits Analytic, Clout, Authentic, Tone" | **CONFIRMED** in a second, older source: LIWC2015 Operator's Manual line 330 — "The following variables can only be turned on when using the LIWC2015 internal dictionary: Analytic, Clout, Authentic, Tone." |
| 06: "LIWC's scale range is stated inconsistently" | **CONFIRMED and worsened** — now four conventions: 0–100 (Operator's Manual), 1–99 (liwc.app), 1–100 (LIWC-22 Table 3 note), 0–1 (Receptiviti API). |

---

## 6. Sources actually opened

**Local corpus:** `extracted/LIWC-22Manual-DevelopmentandPsychometrics.txt` (lines 304-311, 438-443, 629-658, 780-790, 975, 1005-1008, 1138); `2503.05992v2.txt` (lines 230-265); `research/liwc22_norms.csv` (117 vars × 15 registers).

**Downloaded and read this session:**
- Pennebaker et al. 2014 PLOS ONE publisher PDF → `/tmp/pcf2014.txt`
- Cohn et al. 2004 → `/tmp/cohn.txt`
- Newman et al. 2003 → `/tmp/newman.txt`
- LIWC2015 Development Manual → `/tmp/liwc2015dev.txt`
- LIWC2015 Operator's Manual → `/tmp/op.txt`
- Jordan, Sterling, Pennebaker & Boyd 2019 PNAS (PMC6397582) → `/tmp/p6_nl.txt`
- Europe PMC full-text XML: PMC10951834, PMC11875371, PMC12851482, PMC5964360, PMC11075530

**Fetched:** liwc.app/help/liwc; docs.receptiviti.com/frameworks/proportional-frameworks/liwc; sage.cnpereading.com/doi/10.1177/0261927X13502654.

**APIs queried:** OpenAlex, Semantic Scholar Graph, Europe PMC search (≈30 queries), GitHub code search (≈5 queries).

**Scripts:** `/tmp/nulltest.py` (null RMSE model). All other computations run inline; reproducible from `liwc22_norms.csv`.
