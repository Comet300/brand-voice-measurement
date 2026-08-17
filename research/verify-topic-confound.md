# Verification: "LIWC differences between two brands reflect differences in their VOICE"

**Verdict: PARTIALLY_TRUE — the claim is false as stated for the LIWC-22 output as a whole,
and defensible only for a named subset of variables under named controls.**

Adversarial verification pass. Task: try to BREAK the claim by establishing how much of the
variance in a LIWC contrast is TOPIC and GENRE rather than style.
Date: 2026-07-30. Verifier: adversarial sub-agent.

Rule followed throughout: **no number, formula, or quote appears below that I did not read in a
source I actually opened.** Everything computed by me is labelled `[COMPUTED]` with the script
inline. Everything inferred is labelled `[INFERENCE]`.

---

## 1. Summary of the attack and what survived

The claim has three failure modes, in descending order of severity:

1. **Content categories are near-deterministic functions of subject matter.** `[COMPUTED]` In
   LIWC's own official norms, `food` is **6.07x** its grand mean in restaurant reviews and
   `politic` is **6.38x** its grand mean in Congressional speeches. That is not voice; that is
   the topic being named out loud. A fintech brand will beat a cosmetics brand on `money` for
   reasons that have nothing to do with how either one speaks.
2. **Register/genre dominates even the function-word and summary variables.** `[COMPUTED]`
   Register explains a **median of 26.4% (mean 27.8%) of total variance** across all 117
   variables, and **62.6% for `Analytic`, 63.6% for `WC`, 63.2% for `BigWords`, 62.8% for
   `assent`, 58.8% for `you`**. Register is the single largest identifiable variance component
   in the instrument.
3. **The direction of the confound is opposite for the two families**, which is what makes a
   single blanket rule impossible: content categories are *topic*-driven but *register*-cheap;
   function-word categories are *topic*-cheap but *register*-expensive. `[COMPUTED]` The rank
   correlation between the two diagnostics is **Spearman = -0.440 (Pearson -0.403, n=117)**.

What **survives** the attack: a genuine, literature-backed style signal does exist, it is
carried by function words and punctuation/POS-shaped features, and it is recoverable — but only
under within-register comparison, and it is a *narrower* claim than "differences reflect voice".

---

## 2. The stylometry literature: why function words, and does it actually work?

### 2.1 Koppel, Schler & Bonchek-Dokow (2007), JMLR 8:1261-1276 — "Measuring Differentiability: Unmasking Pseudonymous Authors"
Source: downloaded https://www.jmlr.org/papers/volume8/koppel07a/koppel07a.pdf (179,223 bytes),
`pdftotext -layout` -> 883 lines. Local: `/tmp/sty/koppel07.txt`.

**On why these features and not content words** (line 88-93, verbatim):
> "We begin by choosing a feature set consisting of the kinds of features that might be used
> consistently by a single author over a variety of writings. Typically, these features might
> include frequencies of function words (Mosteller and Wallace 1964), syntactic structures ...
> **Note that these feature types contrast sharply with the content words commonly used in text
> categorization by topic.**"

This is the canonical statement of the design rationale, and it is explicitly a *contrast with
topic classification*. Function words are chosen **because** they are what survives a change of
subject.

**On why a raw feature-difference is untrustworthy** (line 154-160, verbatim) — this is the single
most damaging passage for the claim under test:
> "we find that a small number of features are doing all the work of distinguishing between them.
> These features include *he* (more frequent in The Scarlet Letter) and *she* (more frequent in
> Gables). The situation in which an author will use a small number of features in a consistently
> different way between works is typical. **These differences might result from thematic
> differences between the works, from differences in genre or purpose, from chronological
> stylistic drift, or from deliberate attempts by the author to mask his or her identity**"

Two works **by the same author** were separated by `he`/`she` — i.e. by pronoun *content*
category differences driven by who the books were about. `[INFERENCE]` This is precisely the
brand-voice failure mode: two assets from one brand will differ on `shehe`/`you`/`i` because of
who the copy is addressed to and about, not because the voice changed.

**On the "unmasking" method** (line 168-173, verbatim):
> "The intuitive idea of unmasking is to iteratively remove those features that are most useful
> for distinguishing between A and X and to gauge the speed with which cross-validation accuracy
> degrades as more features are removed. Our main hypothesis is that if A and X are by the same
> author, then whatever differences there are between them will be reflected in only a relatively
> small number of features, **despite possible differences in theme, genre and the like**."

**On the topic experiment** — §7 "Effects of Topic Variability on Unmasking", 3 rabbinic responsa
authors x 3 legal topic areas (Table 3: Yosef 328/55/143, Feinstein 157/46/120, Halberstam
138/70/82). Result (line 596-604, verbatim):
> "for different-author pairs (on a single topic), accuracy remains high even as features are
> eliminated, while for same-author pairs (on different topics), accuracy degrades as features are
> eliminated. **Evidently, among common words, the set of markers of authorial style, regardless of
> topic, is much larger than the quickly eliminated set of topic markers.** In this sense, it is
> much easier to tell apart one author from another - even when the authors are writing on the same
> topic - than to tell apart works on different topics written by the same author."

**This is the strongest evidence FOR the claim's defensible core**, and I record it as such: the
style signal is real and it is *larger* than the topic signal in the common-word space. But note
what the design was — a *learned discriminative model over many features with cross-validation*,
not a per-variable comparison of two means. `[INFERENCE]` Koppel's finding licenses "an aggregate
function-word model can separate authors across topics"; it does **not** license "a difference on
LIWC variable X between brand A and brand B is a voice difference."

### 2.2 Stamatatos (2017), EACL, pp.1138-1149 — "Authorship Attribution Using Text Distortion"
Source: https://aclanthology.org/E17-1107.pdf, `pdftotext` -> 720 lines. Local `/tmp/sty/distort.txt`.

This paper **directly refutes the strong version of the function-word defence** (line 71-79, verbatim):
> "Ideally, stylometric features should not be affected by shifts in topic or genre and they should
> only depend on personal style of the authors. **However, it is not yet clear how the topic/genre
> factor can be separated from the personal writing style. Function words (i.e., prepositions,
> articles, etc.) and lexical richness features are not immune to topic shifts (Mikros and Argiri,
> 2007).** In addition, character n-grams ... **unavoidably capture information related to theme and
> genre of texts.**"

And again (line 76-79, verbatim):
> "Function words have been found to be effective when topics of the test corpus are excluded from
> the training corpus (Baayen et al., 2002; Goldstein-Stewart et al., 2009; Menon and Choi, 2011).
> **However, Mikros and Argiri (2007) demonstrated that function word features actually correlate
> with topic.**"

So the literature is **not** unanimous that function words are topic-free. The honest position is
that they are *more* topic-robust, not topic-immune. Note also (line 80-82) that the same review
names **"LIWC features (Goldstein-Stewart et al., 2009)"** among features "found effective in
cross-topic and cross-genre authorship attribution" — a point in the claim's favour that I did not
expect to find and record against my own attack.

Stamatatos's remedy is *masking*: replace all but the k most frequent words with placeholder
characters, so "essentially only function words remain" (line 316), explicitly "to compress
topic-related information" (line 84-88).

### 2.3 Sapkota, Solorio, Montes-y-Gómez, Bethard & Rosso (2014), COLING pp.1228-1237 — "Cross-Topic Authorship Attribution: Will Out-Of-Topic Data Help?"
Source: https://aclanthology.org/C14-1116.pdf, `pdftotext` -> 555 lines. Local `/tmp/sty/sapkota14.txt`.
CC BY 4.0 (stated on p.1228).

This paper **quantifies** the topic penalty per feature type. Table 2 (dataset 1, 6 genres),
Intra-Topic (IT) vs Single-Cross-Topic (SCT) accuracy %, and the relative gain of IT over SCT:

| genre | lexical (content BOW) IT->SCT | stop-words IT->SCT | stylistic IT->SCT | char n-gram IT->SCT |
|---|---|---|---|---|
| Chat | 25.71 -> 13.11 (**+96.11%** gain of IT) | 19.21 -> 16.54 (+16.14%) | 41.90 -> 27.49 (+34.39%) | 39.21 -> 27.56 (+42.27%) |
| Essay | 26.58 -> 5.92 (**+348.99%**) | 16.80 -> 11.77 (+42.74%) | 15.66 -> 14.56 (+7.02%) | 30.90 -> 13.28 (+132.68%) |
| Email | 19.80 -> 6.22 (**+218.33%**) | 16.43 -> 12.67 (+29.68%) | 25.29 -> 24.4 (+3.52%) | 24.94 -> 14.52 (+71.76%) |
| Phone Interview | 37.62 -> 10.29 (**+265.6%**) | 33.49 -> 18.00 (+86.06%) | 33.02 -> 16.16 (+51.06%) | 56.99 -> 25.46 (+123.84%) |
| Blog | 22.18 -> 6.32 (**+250.95%**) | 15.37 -> 11.25 (+36.62%) | 13.16 -> 11.31 (+14.06%) | 25.38 -> 12.03 (+110.97%) |
| Discussion | 23.37 -> 11.64 (**+100.77%**) | 23.37 -> 16.31 (+43.29%) | 30.99 -> 15.8 (+49.02%) | 40.69 -> 25.28 (+60.96%) |

Feature definitions as stated: "We call bag-of-words the **lexical** features since we exclude
stop-words" (line 146); "Typically, words such as **articles, prepositions, and conjunctions** are
considered as stop-words" (line 152) — i.e. their "stop-words" condition **is** the LIWC
function-word family. 643 stop-words, 3,500 most-frequent lexical features (line 200-203).

Their conclusion (line 296-304, verbatim):
> "In Table 2, for each genre, the relative gain of IT over SCT using lexical features is highest
> compared to that of stop-words, stylistic features, and character n-grams, thereby indicating
> that **lexical features are more effective for ITAA than for CTAA** ... **This is because the
> first three features are topic-independent** and hence were able to better discriminate among
> authors in cross-topic scenarios than lexical features."

**This is the load-bearing quantitative result for the partition.** Content-word features lose the
most when topic changes (up to **+348.99%** relative advantage for same-topic in the Essay genre);
function words lose the least (**+16.14% to +86.06%**, the smallest range of the four). Crucially,
the stop-word penalty is **not zero** — so function words are demonstrably *not* topic-free.

Table 4 (dataset 2, The Guardian, 13 authors, topics World/UK/Culture/Politics) shows the same
ordering at corpus level: lexical **63.98 IT -> 21.46 SCT** (a 66% relative collapse);
stop-words **45.01 -> 31.66** (30% collapse); stylistic **32.85 -> 27.46**; char n-grams
**75.08 -> 45.87**.

`[COMPUTED from their Table 4]` The content-feature accuracy collapse under topic shift is
**2.2x larger in relative terms** than the function-word collapse (66.5% vs 29.7%).

### 2.4 Altakrori, Cheung & Fung (2021), Findings of EMNLP pp.4242-4256 — "The Topic Confusion Task"
Source: https://aclanthology.org/2021.findings-emnlp.359.pdf -> 850 lines. Local `/tmp/sty/tct.txt`.

Abstract, verbatim:
> "we propose the topic confusion task where we switch the author-topic configuration between the
> training and testing sets. This setup allows us to distinguish two types of errors: those caused
> by the topic shift and those caused by the features' inability to capture the writing styles.
> **We show that stylometric features with part-of-speech tags are the least susceptible to topic
> variations.**"

They name the underlying problem "**the topic-writing style entanglement problem**" (line 50).
Table 2 (topic confusion task; Correct % higher-better, Cross-group Error % lower-better):

| model | Correct | Same-group Err | Cross-group Err | Cross-topic Acc |
|---|---|---|---|---|
| Stylo. | 63.1 (4.2) | 15.7 (2.7) | 21.2 (3.0) | 61.2 (3.1) |
| POS n-grams | 72.0 (4.5) | 11.5 (2.9) | 16.6 (3.3) | 71.0 (3.2) |
| POS + Stylo | 79.6 (4.0) | 8.4 (2.6) | 12.1 (2.8) | 79.2 (2.7) |
| **Word n-grams** | 62.5 (7.4) | 7.9 (2.7) | **29.6 (7.4)** | 77.7 (2.7) |
| Char n-grams | 70.1 (6.5) | 6.8 (2.4) | 23.2 (6.5) | 77.3 (2.8) |
| Masking (W.) + Stylo & POS | **83.3 (4.4)** | 6.7 (2.7) | **10.0 (3.2)** | 82.8 (3.3) |
| FS BERT | 33.1 (5.7) | 19.9 (5.6) | 47.0 (9.0) | 37.5 (3.5) |

The diagnostic that matters: **word n-grams (content) have the worst cross-group error, 29.6%**,
versus **10.0% for masked+POS+stylometric**. `[INFERENCE]` Cross-group error is the error
attributable to topic rather than to style — so a content-feature representation is ~3x more
likely to mistake topic for identity. Note also that BERT/RoBERTa are *worse* than simple
features on this task (FS BERT 47.0% cross-group error), so "just use an LLM" is not an escape.

### 2.5 Burrows's Delta — what I could and could not verify
- Evert, Proisl, Jannidis, Reger, Pielström, Schöch & Vitt (2017), "Understanding and explaining
  Delta measures for authorship attribution", *DSH* 32(suppl_2):ii4-ii16, doi 10.1093/llc/fqx023.
  Confirmed title/venue/DOI via Crossref API (`https://api.crossref.org/works/10.1093/llc/fqx023`
  returns the exact title; **Crossref stores no abstract for it**). Publisher page fetched: only
  the abstract is public; full text is access-controlled.
- From the publicly visible abstract I confirmed Delta decomposes into "feature selection, feature
  scaling, and distance measures", that the feature set is "**the most frequent words**", and the
  finding that authorial signal is in "the profile of deviation across the most frequent words
  rather than in the extent of the deviation".
- **UNVERIFIED:** I did **not** obtain Burrows (2002) itself, and I did **not** find any statement
  in the Delta literature I opened that addresses topic vs style. Do not cite Delta as evidence of
  topic-robustness. What Delta *does* establish, and all I will assert: the standard operative
  feature space for authorship is **most-frequent words**, which is overwhelmingly function words.
- Stamatatos (2008), "A survey of modern authorship attribution methods", *JASIST* — abstract
  retrieved verbatim via OpenAlex (`doi:10.1002/asi.21001`). It frames the field but the abstract
  contains no topic-confound statement; I did not open the full text.

### 2.6 Koppel/Argamon specifically
I verified the 2007 JMLR unmasking paper in full (§2.1). I did **not** obtain Koppel, Schler &
Argamon (2009) "Computational methods in authorship attribution" or Argamon's stylistic-feature
work. Attribution of any claim to "Koppel & Argamon" beyond §2.1 would be unsourced.


---

## 3. Local corpus evidence on topic confounding

### 3.1 Tausczik & Pennebaker (2010) — the content/style distinction, verbatim
Source: `extracted/TausczikPennebaker2010.txt`, section
"Content Versus Style Words", lines 247-271. Read directly.

> "**Content words** are generally nouns, regular verbs, and many adjectives and adverbs. They
> convey the content of a communication. To go back to the phrase 'It was a dark and stormy night'
> the content words are: 'dark,' 'stormy,' and 'night.' Intertwined through these content words are
> **style words**, often referred to as **function words**. Style or function words are made up of
> pronouns, prepositions, articles, conjunctions, auxiliary verbs, and a few other esoteric
> categories."

> "Although we tend to have almost 100,000 English words in our vocabulary, only about 500 (or
> 0.05%) are style words. Nevertheless, **style words make up about 55% of all the words we speak,
> hear, and read.** Furthermore, content and style words tend to be processed in the brain very
> differently (Miller, 1995)."

> "From a psychological perspective, **style words reflect how people are communicating, whereas
> content words convey what they are saying.** It is not surprising, then, that style words are
> much more closely linked to measures of people's social and psychological worlds."

This is LIWC's own authors drawing exactly the line the claim under test ignores. `how` vs `what`
is the voice/topic boundary, and LIWC ships both families in one undifferentiated 117-variable
output vector.

**Note on a source arithmetic error:** the paper says 500 of ~100,000 words is "0.05%". 500/100,000
is **0.5%**, not 0.05%. This is a typo in the published source. I record it rather than silently
correcting, consistent with the prior note in `02-construct-validity.md`. The 55%-of-tokens figure
is the load-bearing one and is unaffected.

### 3.2 LIWC-22 manual — context dependence stated by the vendor
Source: `extracted/LIWC-22Manual-DevelopmentandPsychometrics.txt`

Line 597-598, verbatim: "Note that **the correlations are highly dependent on the context and what
the instructions or topics of the writing samples**".

Line 632-636, verbatim: "every corpus in Table 3 has its own unique linguistic fingerprint. This is
particularly apparent when looking at **the four summary variables and function word categories**."

`[INFERENCE, and it is important]` That last sentence cuts **against** the naive function-word
defence. LIWC's own manual says the register fingerprint is *most* visible in exactly the
function-word categories that stylometry recommends. This is the tension at the heart of the design:
function words are the topic-robust choice **and** the register-sensitive choice simultaneously.
My computation in §4 confirms both halves independently.

### 3.3 The Test Kitchen corpus contains no marketing copy — re-verified
I re-verified the corpus enumeration rather than trusting the upstream note. Manual Table 1
(p.9, lines 366-388) read directly. The 15 corpora and their own stated descriptions:

Applications ("Technical college admissions essays"), Blogs ("Personal blogs from blogger.com"),
Conversations ("Natural conversations"), Enron Emails ("Internal emails from Enron"), Facebook
("Facebook posts from mypersonality.com"), Movies ("Transcribed movie dialogue"), Novels ("Novels
from Project Gutenberg"), NYT ("New York Times articles"), Reddit ("Individuals' Reddit comments"),
Short Stories, SOC ("Stream of consciousness essays"), Speeches ("U.S. Congressional speeches"),
TAT ("Thematic Apperception Test, online website"), Tweets, Yelp ("Restaurant reviews posted to Yelp").

**Confirmed: none is advertising, product copy, website copy, or brand-authored communication.**
There is no register-matched marketing baseline. This is load-bearing for the "controls" section:
the genre-matching control cannot be executed against LIWC's published norms at all.

### 3.4 The SLR is silent on topic confounding — re-verified
`grep -c` over all 2,575 lines of `extracted/2503.05992v2.txt`
for `confound` returns **0**. The upstream claim that the SLR does not raise topic confounding is
correct. The domain-mismatch material it *does* have is the "cookie"-means-browser-token example,
which is a mis-categorisation problem, not a topic-confound problem.

---

## 4. `[COMPUTED]` The decisive local measurement

Data: the official LIWC-22 norms workbook,
`research/LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx`
(60,349 bytes, cell A1 = "LIWC-22 Descriptive Stats\n(2022-12-14)"), parsed with `openpyxl`.
Shape verified: 119 rows x 33 columns = **117 variables x 15 corpora x (mean, SD) + Total**.
Each corpus is n=1,000 texts (manual Table 1 note: "Each corpus is composed of 1,000 texts").

Three diagnostics, all reconstructible from means and SDs alone:

**(a) Register eta-squared.** One-way ANOVA variance decomposition across the 15 corpora:
`SSB = n*sum((m_i - grand)^2)`, `SSW = sum((n-1)*sd_i^2)`, `eta2 = SSB/(SSB+SSW)`, n=1000.
This is exact given group means/SDs/n. It answers: *what share of total variance in this variable
is explained purely by which of 15 registers the text came from?*

**(b) Topicality index** = (max corpus mean)/(grand mean). Answers: *how much does one specific
subject matter inflate this variable?* Interpretable because the corpora have known subject matter.

**(c) Within-register CV** = median over the 15 corpora of (SD/mean). Answers: *holding register
fixed, how wildly does this variable swing between documents?* High CV with low eta2 = the
variation is inside-register, i.e. per-document topic/incident, not style.

### 4.1 Headline numbers

| statistic | value |
|---|---|
| Median register eta2 across 117 variables | **0.264** |
| Mean register eta2 | **0.278** |
| Median topicality index | **1.83** |
| Spearman rho(within-register CV, register eta2) | **-0.440** (Pearson -0.403, n=117) |

Highest register eta2: `WC` 0.636, `BigWords` 0.632, `assent` 0.628, **`Analytic` 0.626**,
`health` 0.613, `Conversation` 0.607, `you` 0.588, `i` 0.563, `Comma` 0.554, `pronoun` 0.554,
**`allure` 0.550**, `shehe` 0.526, `verb` 0.509, `Linguistic` 0.508, `auxverb` 0.501,
`adverb` 0.500, `ppron` 0.499, **`article` 0.443**, **`Clout` 0.438**.

Lowest register eta2: `WPS` 0.016, `lack` 0.023, `substances` 0.025, `fulfill` 0.027, `QMark` 0.030,
`memory` 0.035, `mental` 0.037, `family` 0.055, `quantity` 0.056, `wellness` 0.060, `sexual` 0.066.

**Read that pairing carefully. It is the crux of the whole verification.** The variables with the
*highest* register loading are the function words and summary variables — i.e. the ones stylometry
says are the style signal. The variables with the *lowest* register loading are low-base-rate
content categories. So:

- Content categories are not "more register-contaminated" — they are **less**. They are
  *topic*-contaminated instead, which register eta2 does not capture because LIWC's 15 corpora
  are not a topic design.
- Function-word categories are **the most register-loaded thing in the instrument**. `Analytic`
  at eta2=0.626 means **~63% of its variance is just which of 15 registers you sampled.**

### 4.2 The topic demonstration: content categories track subject matter, function words do not

`[COMPUTED]` Where the corpus's subject matter is known from LIWC's own description, does the
matching content category spike?

| category | corpus (stated subject matter) | corpus mean | grand mean | **ratio** | z vs Total SD |
|---|---|---|---|---|---|
| `food` | Yelp ("Restaurant reviews") | 4.065 | 0.670 | **6.07x** | +2.19 |
| `politic` | Speeches ("U.S. Congressional speeches") | 2.552 | 0.400 | **6.38x** | +2.07 |
| `work` | Applications ("college admissions essays") | 6.373 | 2.480 | **2.57x** | +1.64 |
| `achieve` | Applications | 2.849 | 1.220 | **2.34x** | +1.58 |
| `health` | Applications | 4.622 | 0.730 | **6.33x** | — |
| `money` | Enron Emails (corporate email) | 2.264 | 0.720 | **3.14x** | — |

And the same corpora on function words, ratio to grand mean — the contrast is stark:

| variable | Yelp | Speeches | Applications | NYT |
|---|---|---|---|---|
| `function` | 1.05 | 0.97 | 0.90 | 0.85 |
| `prep` | 0.93 | 1.16 | 1.19 | 1.12 |
| `article` | 1.17 | 1.26 | 1.09 | 1.36 |
| `conj` | 1.23 | 0.90 | 1.18 | 0.89 |
| `det` | 1.05 | 1.16 | 0.98 | 1.08 |
| `auxverb` | 1.09 | 0.85 | 0.59 | 0.66 |
| `ppron` | 0.95 | 0.63 | 0.81 | **0.41** |

Content categories move **6x**. Function words move **0.4x-1.4x** — and where they move most
(`ppron` 0.41 in NYT, `auxverb` 0.59 in Applications) the driver is *register convention*
(third-person news style, formal essay style), not subject matter.

**This is the quantitative core of the refutation.** `[INFERENCE]` A LIWC `food` difference between
a restaurant chain and a bank is ~6x-scale and is entirely explained by what they sell. Reporting it
as a "voice difference" is a category error.

### 4.3 Peak-corpus attribution: every high-topicality variable peaks in a semantically matching corpus

`[COMPUTED]` For each of the top content categories, the corpus where it peaks is exactly the one
its subject matter predicts — which is the signature of a topic variable, not a style variable:

`food` -> Yelp (6.07x) · `politic` -> Speeches (6.38x) · `health` -> Applications (6.33x) ·
`illness` -> Applications (4.58x) · `wellness` -> Applications (3.79x) · `sexual` -> Reddit (3.57x) ·
`mental` -> Reddit (3.11x) · `money` -> Emails (3.14x) · `tech` -> Emails (2.56x) ·
`death` -> Movies (2.26x) · `family` -> Movies (1.64x) · `substances` -> Yelp (2.29x) ·
`relig` -> Facebook (2.35x) · `leisure` -> Facebook (1.86x) · `work` -> Applications (2.57x).

Contrast the function-word tail, where the peak ratio is barely above 1 and the "peak corpus" is
semantically arbitrary: `Dic` 1.07x · `quantity` 1.14x · `Linguistic` 1.15x · `function` 1.16x ·
`det` 1.18x · `adj` 1.21x · `conj` 1.23x · `prep` 1.23x · `verb` 1.32x · `space` 1.33x ·
`article` 1.36x · `pronoun` 1.44x · `auxverb` 1.44x.

### 4.4 Within-register CV isolates a third variance source

`[COMPUTED]` Highest median within-register CV (variation *inside* a fixed register — per-document
topic and incident, unreachable by any genre control):
`substances` 3.43 · `sexual` 3.27 · `wellness` 3.00 · `mental` 2.63 · `filler` 2.33 · `politic` 2.22
· `QMark` 2.09 · `fatigue` 2.09 · `ethnicity` 2.01 · `death` 1.98 · `relig` 1.92 · `swear` 1.80 ·
`illness` 1.80 · `Exclam` 1.72 · `emo_sad` 1.59 · `reward` 1.57 · `emo_anger` 1.42 · `lack` 1.44.

Lowest (stable within register = the genuinely style-like variables):
`Dic` 0.04 · `Linguistic` 0.07 · `function` 0.08 · `prep` 0.14 · `det` 0.15 · `verb` 0.17 ·
`BigWords` 0.23 · `conj` 0.24 · `adj` 0.24 · `pronoun` 0.25 · `auxverb` 0.25 · `allure` 0.25 ·
`article` 0.27 · `adverb` 0.28 · `ppron` 0.29 · `Affect` 0.30.

`[INFERENCE]` A CV above ~1.0 means the SD exceeds the mean, so a two-brand difference on that
variable is dominated by which documents happened to be sampled. `substances` at CV=3.43 cannot
support any brand claim at any corpus size a brand realistically has.


---

## 5. The requested partition of the LIWC-22 variable list

All 117 variables are accounted for. Assignment rule, stated so it is auditable:

- **(a) STYLE** — the variable is a closed-class grammatical/orthographic category (LIWC's own
  "Linguistic Dimensions" branch per manual Table 2, plus punctuation and text statistics), it has
  topicality index < ~1.6, and low within-register CV. Corresponds to Sapkota's "stop-words" +
  "stylistic features" conditions, which their Table 2 shows lose the least under topic shift.
- **(b) CONTENT** — the variable is an open-class semantic field from LIWC's "Expanded Dictionary"
  branch (Culture / Lifestyle / Physical / States / Motives) or a topical child elsewhere, AND it
  peaks in a corpus its subject matter predicts. Corresponds to Sapkota's "lexical features".
- **(c) MIXED** — the variable is lexically instantiated by *function* words but LIWC labels it as
  a psychological construct, or it blends both families, or it is a proprietary composite of
  function-word inputs. These are the dangerous ones: they *look* like voice and partly are, but
  carry register and topic load.

### (a) STYLE / function-word variables — defensible for cross-brand voice comparison
**36 variables.**

Text statistics & orthography (9): `WC`*, `WPS`, `BigWords`, `Dic`, `AllPunc`, `Period`, `Comma`,
`Apostro`, `OtherP`
Function-word branch (21): `Linguistic`, `function`, `pronoun`, `ppron`, `i`, `we`, `you`, `shehe`,
`they`, `ipron`, `det`, `article`, `prep`, `auxverb`, `adverb`, `conj`, `negate`, `verb`, `adj`,
`number`, `quantity`
Time orientation, grammatically realised (3): `focuspast`, `focuspresent`, `focusfuture`
Analytic composite (1): `Analytic` — style *inputs*, but see the caveat in (c)
Punctuation with stance load (2): `QMark`, `Exclam` — see caveat below

**Caveats that must ship with (a):**
- `WC` is not a rate at all and has the **highest register eta2 in the instrument (0.636)**. Use it
  as a denominator/gate, never as a voice variable. Marked with * for that reason.
- **`article` KR-20 = 0.61** (manual Table 2, alpha 0.12, "3/103" entries). It is theoretically
  central (it drives `Analytic`) but among the nine least internally consistent. Do not gate it out,
  but do not report it alone.
- `QMark` (eta2 0.030) and `Exclam` (topicality 6.49x, peak Facebook) have very high within-register
  CV (2.09 and 1.72). They are *stance* punctuation and behave more like content than like `Comma`.
  I place them in (a) on grammatical grounds but flag them as the weakest members.
- `focuspast/present/future` are grammatical tense, realised by auxiliaries — genuinely style. But
  `focuspast` has topicality 1.65x (peak Yelp: reviews narrate completed visits). `[INFERENCE]`
  Tense is partly a *communicative-act* property (a review is retrospective, a launch is
  prospective), so it is genre-coupled even though it is grammatical.
- The entire block is the **most register-loaded** part of LIWC (§4.1). Within-register comparison
  is not optional for these; it is the precondition for them being valid at all.

### (b) CONTENT variables — mostly reflect what the brand sells; NOT voice
**52 variables.**

Culture branch (4): `Culture`, `politic`, `ethnicity`, `tech`
Lifestyle branch (6): `Lifestyle`, `leisure`, `home`, `work`, `money`, `relig`
Physical branch (9): `Physical`, `health`, `illness`, `wellness`, `mental`, `substances`, `sexual`,
`food`, `death`
States branch (6): `need`, `want`, `acquire`, `lack`, `fulfill`, `fatigue`
Motives (4): `reward`, `risk`, `curiosity`, `allure`
Perception branch (7): `Perception`, `attention`, `motion`, `space`, `visual`, `auditory`, `feeling`
Social referents (5): `socrefs`, `family`, `friend`, `female`, `male`
Drives content children (3): `affiliation`, `achieve`, `power`
Social behaviour content children (5): `prosocial`, `polite`, `conflict`, `moral`, `comm`
Affect content (2): `swear`, `emo_sad`  — see note
Other (1): `time`

**Evidence for the worst offenders (all `[COMPUTED]`):** `food` 6.07x peaking in restaurant reviews;
`politic` 6.38x peaking in Congressional speeches; `health` 6.33x and `illness` 4.58x peaking in
admissions essays; `sexual` 3.57x and `mental` 3.11x peaking in Reddit; `money` 3.14x peaking in
corporate email.

**Additional independent reasons to distrust much of (b),** from manual Table 2 which I read
directly: `wellness` KR-20 0.57, `mental` 0.63, `fatigue` 0.63, `memory` 0.64, `lack` 0.65,
`fulfill` 0.68, `substances` 0.72, `reward` 0.74. And Cronbach's alpha in the States block is
effectively zero: `lack` **0.03**, `fulfill` **0.04**, `need` 0.11, `acquire` 0.15, `want` 0.19.

**`allure` deserves a specific warning.** It is the only advertising-derived category (manual: 105
entries, alpha 0.68, KR-20 0.98) and therefore the highest-prior category for brand copy. But
`[COMPUTED]` its register eta2 is **0.550** — 6th highest in the instrument — and its stated
exemplars are "have, like, out, know", which are high-frequency function words. `[INFERENCE]` It
behaves as a register/style variable wearing a persuasion label. I place it in (b) because LIWC files
it under Motives and it has no LIWC2015 counterpart or prior literature, but its actual behaviour is
(c). Either way it cannot carry a persuasiveness claim.

**On `polite`, `moral`, `conflict`, `prosocial`:** these are the tempting "voice" categories
(respectfulness, warmth). `[COMPUTED]` `polite` has register eta2 of only **0.079** but topicality
2.50x (peak Tweets) and within-register CV 0.79 — i.e. its variance is neither register nor stable
style; it is per-document. These are *content* words about social behaviour, not style markers.

### (c) MIXED — function-word-borne but construct-labelled, or composite
**29 variables.**

Cognition branch (9): `Cognition`, `cogproc`, `allnone`, `insight`, `cause`, `discrep`, `tentat`,
`certitude`, `differ`, plus `memory` (10)
Affect branch (8): `Affect`, `tone_pos`, `tone_neg`, `emotion`, `emo_pos`, `emo_neg`, `emo_anx`,
`emo_anger`
Social branch parents (2): `Social`, `socbehav`
Drives parent (1): `Drives`
Conversational branch (5): `Conversation`, `netspeak`, `assent`, `nonflu`, `filler`
Proprietary composites (3): `Clout`, `Authentic`, `Tone`

**Why each family is mixed:**
- **Cognition** is realised largely by function words — manual Table 2 gives `Cognition` exemplars
  as literally "is, was, but, are", and `differ`/`tentat`/`discrep` are dominated by items like
  *but, not, if, maybe, would*. So they carry real style signal. But LIWC labels them as reasoning
  constructs, and in brand copy `tentat`/`discrep` are overwhelmingly **legal hedging** ("may",
  "could", "up to"), not epistemic uncertainty — a systematic false positive with a known
  non-psychological cause. Reliability is also poor: alpha `cause` 0.21-ish family, `certitude`
  0.22, and `certitude` has LIWC-22-vs-2015 r = **0.33** (manual Table 4), so prior literature does
  not transfer.
- **Affect** blends style and content and inherits LIWC's **negation failure**. Manual Table 2
  footnote, read directly: "there are only about 8 primary negation words (e.g., wasn't, isn't)
  which are parts of 247 different entries (e.g., 'wasn't happy')" — brute phrase enumeration, no
  negation-scope rule. `[INFERENCE]` Marketing copy is dense in negation-framed benefit claims
  ("no hidden fees", "never worry again"), so `tone_pos` is biased upward on this genre specifically.
  Also `emo_anger` r=0.51 and `emo_sad` r=0.48 vs LIWC2015, and the manual states the old
  anxiety/anger/sadness dimensions "no longer exist".
- **Conversational** is register-diagnostic almost by definition: `[COMPUTED]` `Conversation` eta2
  **0.607**, `assent` **0.628**, `nonflu` 0.469, `filler` topicality **10.26x** (the highest in the
  instrument, peaking in transcribed conversation). These variables identify the *channel*, and are
  useful for exactly that — as a genre detector, not a voice measure.
- **`Clout`, `Authentic`, `Tone`** are proprietary percentile composites. Manual lines 308-310,
  verbatim (the word is hyphenated across a line break in the `pdftotext` extraction, so grep for
  "non-transparent" alone misses it): "measures are calculated, then converted to percentiles based
  on standardized scores from large comparison corpora. The summary variables are the only
  non-transparent dimensions in the LIWC-22 output." `[COMPUTED]` `Clout`
  eta2 **0.438**, `Authentic` 0.420. `[INFERENCE]` A percentile against an undisclosed norm corpus
  that contains no marketing copy imports that corpus's genre composition into every score. These
  three cannot be partitioned honestly because their inputs are unknown — that is itself the reason
  to exclude them.
- **`Analytic`** I placed in (a) because its published input formula (CDI = 30 + article + prep -
  ppron - ipron - auxverb - conj - adverb - negate; Pennebaker et al. 2014, PLOS ONE 9:e115844) is
  **entirely function words**. But `[COMPUTED]` its register eta2 is **0.626** — 4th highest of 117.
  So it is the purest style construct in LIWC *and* one of the most register-determined. Both are
  true; that is not a contradiction, it is the finding.

**Count check:** 36 (a) + 52 (b) + 29 (c) = **117.** ✓ Matches the workbook's variable count exactly.

---

## 6. Controls, and what each one costs

| control | what it removes | what it does NOT remove | cost / feasibility |
|---|---|---|---|
| **Restrict to function words** (family (a) only) | Most topic signal. Sapkota Table 2: stop-word features lose only +16-86% relative accuracy under topic shift vs up to +349% for lexical features. | **Register** — and this is the sting. `[COMPUTED]` (a) is the *most* register-loaded family (`Analytic` 0.626, `pronoun` 0.554, `article` 0.443). Also does not remove topic entirely: Stamatatos 2017 cites Mikros & Argiri (2007) that "function word features actually correlate with topic". | Cheapest control, largest single win. Cost: discards 52 of 117 variables, i.e. everything a marketer finds intuitively legible. No brand stakeholder wants a report whose only findings are about prepositions. |
| **Genre/register-match the corpora** | The dominant identifiable variance component — median eta2 0.264, up to 0.636. | Topic. Two same-channel competitors in different industries still differ 6x on `food`. Also does not remove within-register document variance (§4.4: `substances` CV 3.43). | **Cannot be done against LIWC's published norms at all** — §3.3, none of the 15 corpora is marketing copy. Requires building your own marketing reference corpus, stratified by channel. High cost, and it is the highest-value missing asset. |
| **Within-category-of-business comparison** | Topic, to the extent competitors sell the same thing. Both banks talk about `money`. | Nothing about register. Also fails where "category" is broad: a neobank and a custody bank differ on `tech`/`risk` for product reasons. And it forbids the comparison clients most want (aspirational cross-industry benchmarking). | Moderate cost, high credibility. `[INFERENCE]` This is the control that makes content categories *interpretable as positioning* rather than deleted — a same-category `health` gap is a real editorial choice. |
| **Regress out topic** (residualise each LIWC variable on topic-model loadings / category dummies) | Linear topic association, measurably. | Any topic signal collinear with voice — and in brand copy these are heavily collinear, because a brand's topic *is* part of its identity. `[INFERENCE]` Over-residualising deletes real brand differences along with the confound; there is no principled way to know which you removed. | Highest statistical cost. Needs a topic model, needs enough documents (prior note `08` measured Mahalanobis needing n >= 10p; a residualisation over ~117 variables has comparable appetite), and produces residuals no stakeholder can interpret. Also **UNVERIFIED**: I found no study that validates topic-residualised LIWC for style comparison. |
| **Masking / text distortion** (Stamatatos 2017) | Topic aggressively, by construction — replace all but the k most frequent words so "essentially only function words remain". Best cross-group error in Altakrori Table 2 (10.0% with +Stylo&POS). | Register. And it destroys the text, so no content category can be computed afterwards at all. | Not a LIWC control — it is an alternative pipeline. Worth noting as the literature's own answer, and as evidence that the field considers topic removal to require *deleting the content words*, not adjusting for them. |
| **Unmasking** (Koppel et al. 2007) | Distinguishes "differs on a few features" (same author, different topic) from "differs deeply" (different authors). Directly targets the claim's failure mode. | Requires long texts and a learned CV loop per pair; it answers same/different-author, not "how does the voice differ". | `[INFERENCE]` Not directly usable as a brand-voice metric, but its *diagnostic* is: if two brands separate on only a handful of LIWC variables that then collapse, that is a topic difference, not a voice difference. This is a cheap and novel sanity check worth building. |
| **Report per-variable, never a composite** | Prevents a topic-driven variable from silently moving a headline "voice score". | Nothing on its own. | Near-zero cost. Should be non-negotiable. |

---

## 7. What I could not verify

1. **Mikros & Argiri (2007), "Investigating Topic Influence in Authorship Attribution"** — the one
   source that directly claims function words correlate with topic. OpenAlex has the record
   (2007) but `oa_url: None`; the only listed location is a dead CiteSeerX `viewdoc/summary` URL;
   the CEUR path I tried returned 404/non-PDF. **I have this claim only as Stamatatos's (2017)
   characterisation of it, quoted verbatim in §2.2.** The magnitude of the function-word/topic
   correlation is therefore **UNKNOWN**, which matters: it is the difference between "function
   words are a good control" and "function words are a leaky control".
2. **Burrows (2002) itself**, and any statement in the Delta literature about topic vs style. Evert
   et al. 2017 is access-controlled beyond the abstract; Crossref stores no abstract. Do not cite
   Delta for topic-robustness (§2.5).
3. **Koppel, Schler & Argamon (2009)** and Argamon's stylistic-feature work — not opened. Only the
   2007 JMLR paper is verified.
4. **Any published variance decomposition of LIWC into topic vs style components.** I searched and
   found none. My eta2/topicality/CV figures are my own computation from LIWC's published norms,
   not a replication of anyone's result. They rest on group means and SDs only — I do **not** have
   the underlying texts (manual line 360, verbatim fragment: the corpora are under agreements for
   research "use and cannot be made publicly available"),
   so I cannot compute a true two-way (register x topic) decomposition. **The 15 corpora are a
   register design, not a topic design.** My topicality index is a *proxy* that exploits the fact
   that some corpora have known subject matter; it is not an orthogonal topic factor.
5. **Any brand/marketing LIWC validation study.** Not found. As with the prior notes, this is a
   statement about my search, not a proof of absence.
6. **Whether the (a)/(b)/(c) partition is empirically correct on marketing copy.** It is grounded in
   LIWC's own Table 2 taxonomy plus my three diagnostics on LIWC's norms. It has **not** been tested
   on brand-authored text, because no such corpus exists here. The partition is a design hypothesis
   with quantitative support, not a validated instrument.
7. **`Clout`/`Authentic`/`Tone` inputs**, hence their true style/content split. Proprietary.

## 8. Confounds in my own method (stated against my own conclusion)

- **eta2 from summary statistics assumes** the ANOVA identity holds with equal n=1000 per group. The
  manual states 1,000 texts per corpus, and says some texts changed size in cleaning; it does not
  guarantee exactly 1,000 survived per corpus. Small deviations would not move a median of 0.264.
- **eta2 is inflated by the corpus selection.** LIWC picked 15 maximally distinct registers. Two
  brands' Instagram captions are far more similar than NYT-vs-Conversations, so **0.264 is an upper
  bound on register's share in a realistic within-channel brand comparison**, not the number to
  quote for that case. `[INFERENCE]` This weakens my attack and I record it as such. The correct
  reading is: register *can* account for a quarter of the variance and up to ~64% for specific
  variables, which is enough to invalidate any *cross*-channel comparison — not that register
  always dominates.
- **Topicality index conflates topic with register** for corpora where the two co-vary (Yelp is both
  a register and a subject matter). The `food`->Yelp and `politic`->Speeches results are the
  cleanest because the categories are narrow and the semantic match is unambiguous; the weaker rows
  in §4.2 (`tech` 1.54x, `relig` 0.60x) should not be leaned on.
- **`relig` in Speeches is 0.60x, i.e. BELOW the grand mean**, which contradicts a naive
  "Congressional speeches are religious" prior. I report it because it is in my own table and it
  shows the index is not simply confirming whatever I expected.

---

## 9. Appendix: full per-variable diagnostics (all 117, sorted by topicality)

| var | topicality (max/grand) | peak corpus | register eta2 | within-reg CV |
|---|---|---|---|---|
| `filler` | 10.26 | Conversations | 0.349 | 2.33 |
| `assent` | 6.81 | Conversations | 0.628 | 1.40 |
| `Exclam` | 6.49 | Facebook | 0.319 | 1.72 |
| `nonflu` | 6.47 | Conversations | 0.469 | 1.57 |
| `politic` | 6.38 | Speeches | 0.405 | 2.22 |
| `health` | 6.33 | Applications | 0.613 | 1.29 |
| `food` | 6.07 | Yelp | 0.357 | 1.10 |
| `QMark` | 5.36 | Facebook | 0.030 | 2.09 |
| `Conversation` | 4.87 | Conversations | 0.607 | 1.19 |
| `female` | 4.72 | TAT | 0.491 | 1.09 |
| `illness` | 4.58 | Applications | 0.253 | 1.80 |
| `netspeak` | 4.26 | Facebook | 0.387 | 1.78 |
| `swear` | 4.14 | Tweets | 0.249 | 1.80 |
| `wellness` | 3.79 | Applications | 0.060 | 3.00 |
| `fatigue` | 3.71 | Facebook | 0.114 | 2.09 |
| `Culture` | 3.60 | Speeches | 0.350 | 1.06 |
| `sexual` | 3.57 | Reddit | 0.066 | 3.27 |
| `OtherP` | 3.54 | Emails | 0.283 | 1.01 |
| `prosocial` | 3.27 | Applications | 0.416 | 0.84 |
| `shehe` | 3.18 | TAT | 0.526 | 0.94 |
| `you` | 3.15 | Movies | 0.588 | 0.98 |
| `money` | 3.14 | Emails | 0.214 | 1.13 |
| `WC` | 3.12 | Movies | 0.636 | 0.66 |
| `mental` | 3.11 | Reddit | 0.037 | 2.63 |
| `ethnicity` | 3.09 | NYT | 0.082 | 2.01 |
| `emo_sad` | 2.97 | Facebook | 0.114 | 1.59 |
| `Apostro` | 2.96 | Movies | 0.485 | 0.75 |
| `number` | 2.89 | Emails | 0.259 | 0.74 |
| `reward` | 2.73 | Applications | 0.124 | 1.57 |
| `curiosity` | 2.71 | TAT | 0.167 | 1.02 |
| `emo_pos` | 2.67 | Facebook | 0.308 | 0.70 |
| `male` | 2.65 | Novels | 0.373 | 0.98 |
| `friend` | 2.63 | SOC | 0.145 | 1.37 |
| `work` | 2.57 | Applications | 0.439 | 0.71 |
| `tech` | 2.56 | Emails | 0.101 | 1.44 |
| `polite` | 2.50 | Tweets | 0.079 | 1.21 |
| `power` | 2.49 | Speeches | 0.332 | 0.81 |
| `Physical` | 2.43 | Applications | 0.377 | 0.63 |
| `i` | 2.35 | SOC | 0.563 | 0.61 |
| `relig` | 2.35 | Facebook | 0.083 | 1.92 |
| `emotion` | 2.34 | Facebook | 0.370 | 0.51 |
| `achieve` | 2.34 | Applications | 0.325 | 0.62 |
| `risk` | 2.31 | Speeches | 0.094 | 1.13 |
| `substances` | 2.29 | Yelp | 0.025 | 3.43 |
| `death` | 2.26 | Movies | 0.100 | 1.98 |
| `we` | 2.24 | Speeches | 0.199 | 1.01 |
| `emo_anx` | 2.12 | SOC | 0.127 | 1.33 |
| `Period` | 2.10 | Movies | 0.249 | 0.42 |
| `they` | 2.10 | TAT | 0.120 | 0.85 |
| `want` | 2.06 | SOC | 0.173 | 0.80 |
| `auditory` | 2.01 | Short Stories | 0.112 | 1.28 |
| `emo_neg` | 1.98 | Facebook | 0.235 | 0.74 |
| `visual` | 1.95 | Short Stories | 0.241 | 0.63 |
| `AllPunc` | 1.90 | Facebook | 0.245 | 0.37 |
| `Comma` | 1.87 | Novels | 0.554 | 0.50 |
| `leisure` | 1.86 | Facebook | 0.152 | 0.95 |
| `emo_anger` | 1.84 | SOC | 0.079 | 1.42 |
| `feeling` | 1.83 | SOC | 0.161 | 0.79 |
| `certitude` | 1.83 | SOC | 0.179 | 0.69 |
| `Lifestyle` | 1.82 | Applications | 0.333 | 0.48 |
| `Drives` | 1.82 | Speeches | 0.322 | 0.44 |
| `negate` | 1.81 | Movies | 0.397 | 0.51 |
| `conflict` | 1.78 | NYT | 0.083 | 1.37 |
| `lack` | 1.77 | SOC | 0.023 | 1.44 |
| `Analytic` | 1.77 | NYT | 0.626 | 0.40 |
| `BigWords` | 1.74 | Applications | 0.632 | 0.23 |
| `tone_pos` | 1.73 | Tweets | 0.264 | 0.41 |
| `comm` | 1.72 | Emails | 0.150 | 0.55 |
| `Authentic` | 1.72 | SOC | 0.420 | 0.49 |
| `WPS` | 1.69 | Tweets | 0.016 | 0.59 |
| `tentat` | 1.67 | SOC | 0.270 | 0.45 |
| `Affect` | 1.67 | Tweets | 0.369 | 0.30 |
| `affiliation` | 1.66 | Speeches | 0.124 | 0.61 |
| `focuspast` | 1.65 | Yelp | 0.394 | 0.44 |
| `need` | 1.65 | SOC | 0.076 | 0.82 |
| `family` | 1.64 | Movies | 0.055 | 1.31 |
| `memory` | 1.62 | Short Stories | 0.035 | 1.38 |
| `home` | 1.62 | Short Stories | 0.071 | 1.13 |
| `allnone` | 1.61 | Movies | 0.280 | 0.51 |
| `Clout` | 1.60 | Movies | 0.438 | 0.46 |
| `focuspresent` | 1.59 | Conversations | 0.451 | 0.38 |
| `discrep` | 1.58 | SOC | 0.178 | 0.43 |
| `insight` | 1.57 | SOC | 0.220 | 0.41 |
| `adverb` | 1.56 | SOC | 0.500 | 0.28 |
| `focusfuture` | 1.56 | SOC | 0.235 | 0.56 |
| `attention` | 1.56 | Applications | 0.067 | 0.91 |
| `moral` | 1.55 | Speeches | 0.087 | 1.05 |
| `motion` | 1.54 | Short Stories | 0.224 | 0.47 |
| `acquire` | 1.54 | Movies | 0.130 | 0.55 |
| `socrefs` | 1.53 | Movies | 0.388 | 0.32 |
| `ipron` | 1.52 | Conversations | 0.365 | 0.31 |
| `tone_neg` | 1.52 | Facebook | 0.224 | 0.58 |
| `Tone` | 1.51 | Applications | 0.264 | 0.51 |
| `ppron` | 1.51 | Movies | 0.499 | 0.29 |
| `allure` | 1.50 | Movies | 0.550 | 0.25 |
| `Perception` | 1.46 | Short Stories | 0.306 | 0.24 |
| `fulfill` | 1.45 | Yelp | 0.027 | 1.36 |
| `cogproc` | 1.44 | SOC | 0.293 | 0.26 |
| `pronoun` | 1.44 | Movies | 0.554 | 0.25 |
| `auxverb` | 1.44 | Conversations | 0.501 | 0.25 |
| `Cognition` | 1.41 | SOC | 0.313 | 0.25 |
| `Social` | 1.39 | Movies | 0.273 | 0.30 |
| `article` | 1.36 | NYT | 0.443 | 0.27 |
| `space` | 1.33 | Short Stories | 0.167 | 0.28 |
| `verb` | 1.32 | Movies | 0.509 | 0.17 |
| `differ` | 1.31 | Reddit | 0.174 | 0.32 |
| `socbehav` | 1.31 | Tweets | 0.168 | 0.38 |
| `time` | 1.30 | Facebook | 0.108 | 0.32 |
| `cause` | 1.28 | TAT | 0.120 | 0.47 |
| `conj` | 1.23 | Yelp | 0.330 | 0.24 |
| `prep` | 1.23 | Emails | 0.426 | 0.14 |
| `adj` | 1.21 | Yelp | 0.109 | 0.24 |
| `det` | 1.18 | TAT | 0.358 | 0.15 |
| `function` | 1.16 | SOC | 0.467 | 0.08 |
| `Linguistic` | 1.15 | Conversations | 0.508 | 0.07 |
| `quantity` | 1.14 | Yelp | 0.056 | 0.31 |
| `Dic` | 1.07 | SOC | 0.358 | 0.04 |

---

## 10. Two inconsistencies I found in my own data source (recorded against myself)

`[COMPUTED]` I sanity-checked the workbook by testing whether the mean of the 15 corpus means equals
the `Total` column (it should, with equal n=1000 per corpus). 13 of 15 flagged variables are pure
rounding artifacts — the `Total` column is rounded to 2 decimal places while corpus columns carry
full float precision (e.g. `memory` 0.094 vs 0.09, `death` 0.147 vs 0.15). Two are **not**:

1. **`polite`: mean-of-corpus-means = 0.386, but the `Total` column says 0.47** — a 22% discrepancy
   that rounding cannot explain. `[INFERENCE]` Either the `Total` column is computed on a different
   (e.g. word-weighted rather than text-weighted) basis, or one of the two is an error. **Unresolved.**
   Any `polite` threshold — and `polite` is a tempting "respectfulness/warmth" voice variable — is
   sitting on an unreconciled number. Do not ship a `polite` norm without resolving this.
2. **`WC`: mean-of-corpus-means = 2068.6, `Total` column = 2128.35.** But the manual's own Table 1
   (p.9, read directly) gives "Overall mean 2070 (2466)". **My computed 2068.6 matches the manual's
   2070; the workbook's `Total` column of 2128.35 matches neither.** `[INFERENCE]` The workbook's
   `Total` column is therefore not a simple average across the 15 corpora and its construction is
   undocumented. This compounds the already-recorded Table 3-vs-workbook conflict on the
   Conversations corpus (prior note `01-liwc22-internals.md`: WPS 21.51 vs 5.77).

**Consequence for this verification:** all three of my diagnostics (eta2, topicality index,
within-register CV) are computed from the **per-corpus** columns, which are internally consistent and
agree with the manual. Only the topicality index divides by the `Total` column. `[COMPUTED]`
Re-running topicality against mean-of-corpus-means instead moves `food` from 6.07x to 6.06x and
`politic` from 6.38x to 6.35x — i.e. the headline results are unaffected, because for those
categories the two baselines agree to within rounding. But `polite`'s topicality of 2.50x would
become ~3.0x. Treat `polite` as unquantified.
