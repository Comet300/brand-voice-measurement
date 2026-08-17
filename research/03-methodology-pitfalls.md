# 03 — Methodological Rulebook: Applying Psycholinguistic Text Analysis Correctly

**Purpose:** the design-constraint list for a brand voice analysis tool, derived from a systematic
review of a field (software engineering) that applied LIWC *outside its validation base* — structurally
the same situation a brand voice tool is in.

**Primary source:** `extracted/2503.05992v2.txt` —
Sajadi, Damevski & Chatterjee (2025), *"Psycholinguistic Analyses in Software Engineering Text: A
Systematic Literature Review"*, preprint submitted to *Information and Software Technology*,
arXiv:2503.05992v2 (17 Apr 2025). 80 printed pages / 2575 extracted lines. **Read in full.**

Citations below are given as `[SLR:L<line>]` for line numbers in the extracted text, with printed
page in parentheses where it is unambiguous. Other corpus files are cited as `[LIWC22:L…]`,
`[TP2010:L…]`, `[LIWC2001:L…]`. External sources get full URLs.

---

## 0. CRITICAL FRAMING — read before using anything below

Three things about the primary source that materially change how it should be used. Getting these
wrong would cause the team to over-claim what the review established.

### 0.1 The SLR's own "Threats to Validity" section is NOT about psycholinguistic method
Section 8 "Threats to Validity" `[SLR:L1684–1728]` (pp. 53–54) discusses **only the validity of the
literature review process itself**: manual paper-selection error, search-query naming conventions,
opacity of digital-library indexing, English-only inclusion criteria. It contains **zero** content
about the validity of applying LIWC to text.

The methodological critique the team wants is located instead in:
- **RQ4 / Section 5.4** `[SLR:L1265–1350]` (pp. 39–42) — evaluation practice (or absence of it)
- **RQ5 / Section 5.5 + Table 9** `[SLR:L1352–1493]` (pp. 42–46) — concerns and limitations
- **Section 6 Discussion** `[SLR:L1495–1516]` (p. 47) — the review's own verdict

### 0.2 The review's critique is a *short list*, not the comprehensive one the task assumes
Table 9 `[SLR:L1366–1380]` (p. 43) is the complete inventory of limitations the 43 reviewed papers
raised. It has **exactly seven** entries, and one of them is "no concern expressed":

| Limitation of LIWC (verbatim) | # studies | Studies |
|---|---|---|
| No concern or limitation expressed | 29 | S1, S3, S4, S5, S6, S8, S11, S12, S13, S14, S15, S16, S18, S20, S22, S23, S24, S25, S28, S30, S33, S35, S36, S37, S39, S40, S41, S42, S43 |
| Domain specificity (e.g., lack or misrepresentation of SE words) | 9 | S2, S10, S19, S26, S27, S31, S32, S34, S38 |
| Language limitation (e.g., English lexicon) | 1 | S7 |
| Bias against non-native speakers | 1 | S27 |
| Lack of qualitative analysis | 1 | S21 |
| Limited sentiment analysis capabilities on informal communications | 1 | S9 |
| Inability to account for negation | 1 | S29 |

So: **29 of 43 papers (67%) raised no limitation at all**, and the most-cited concern was raised by
only 9 papers `[SLR:L1358–1360]` (p. 42): *"29 out of the 43 papers refrain to acknowledge potential
limitations of using LIWC."*

### 0.3 Several threats the task asks about are NOT in this source — I verified this by exhaustive grep
I grepped the full extracted text for: `confound`, `multiple comparison`, `bonferroni`, `p-value`,
`effect size`, `interval`, `normali[sz]`, `percentile`, `standardi`, `aggregat`, `per-author`,
`length`, `too short`, `minimum`, `number of words`, `word limit`, `readab`, `Flesch`, `stopword`,
`lemmat`, `stem`, `topic model`, `register`, `genre`, `parser`, `syntac`, `part-of-speech`.

**Not addressed anywhere in the SLR:**
- minimum word count / text-length effects on category stability
- aggregation level (per-document vs per-author vs per-corpus)
- confounding by topic
- base-rate variation across registers as a threat (it never discusses register/genre baselines)
- treating percentages as interval-scaled psychological quantities
- multiple-comparisons / familywise error across 100+ correlated variables
- causal-language-over-correlational-findings (the word "causal" appears once, in a cited title)
- preprocessing decisions of any kind (code snippets, URLs, stopwords, lemmatisation)
- readability tools
- combining dictionary counts with parser/syntactic features
- any statement about LIWC version differences affecting cross-study comparability

**This is itself a finding, and arguably the most important one:** the SLR is a *usage census* with a
*narrow* critique. The rigorous constraints the brand voice tool needs are **not** available from the
SLR alone; they come from the LIWC manuals in the corpus and from one specific study the SLR cites
([S8] Calefato & Lanubile 2022) which I retrieved separately. All sections below label which source
each constraint actually rests on. Anything I could not source is marked **UNKNOWN**.

---

## 1. INVENTORY OF PSYCHOLINGUISTIC TOOLS / LEXICONS IN THE REVIEWED STUDIES

The SLR is deliberately LIWC-centric — its inclusion criterion IC4 is *"The study must adopt LIWC to
analyze textual data"* `[SLR:L579]` (p. 19). It is therefore **not** a survey of alternatives, and the
alternative-tool inventory below is thin *because the source is thin*, not because alternatives don't
exist. The SLR explicitly defers to a different review for that: Lin et al., *"Opinion mining for
software development: a systematic literature review"*, TOSEM 31(3) 2022 `[SLR:L2230–2233]`, cited at
`[SLR:L84]` as covering "opinion mining and sentiment analysis tools in SE".

### 1.1 LIWC (Linguistic Inquiry and Word Count) — the subject of the review
- **What it is:** a closed-vocabulary, top-down, dictionary/word-count program. *"In a top-down
  fashion, LIWC's dictionaries categorize words into pre-determined categories, mapping them to
  important psychological constructs and theories"* `[SLR:L223–225]` (p. 8). Originally built by
  Pennebaker et al. to automate analysis of trauma essays `[SLR:L211–214]` (p. 7).
- **What it measures:** three tiers `[SLR:L229–240]` (p. 8):
  1. **Summary Variables** — Analytical thinking, Clout, Authentic, Emotional tone.
  2. **Text Statistics** — Word count, Words per sentence, Big words (≥7 letters), Dictionary words
     (% matched), Total function words.
  3. **Lexical Variables** — the ~40 categories in Table 1 `[SLR:L253–326]` (pp. 9–10): pronoun
     persons, articles, prepositions, adverbs, conjunctions, auxiliary/common verbs, impersonal
     pronouns, numbers, negations, positive/negative emotion, anxiety, anger, sadness, social
     processes, work, achievement, leisure, money, time, past/present/future focus, visual, auditory,
     fillers, insight, drives, discrepancy, tentative, certitude, all-or-none.
- **Suitability verdict from the review:** *"LIWC offers a well-established, interpretable framework
  for extracting psycholinguistic insights, using predefined categories backed by years of validation
  in psychological research"* `[SLR:L1579–1581]` (p. 50) — but *"few papers rigorously evaluated the
  validity of LIWC's outputs for their specific SE contexts; many appeared to assume that the tool's
  general reliability would naturally extend to SE text"* `[SLR:L1503–1506]` (p. 47).
- **Limitations named:** cannot handle negation, sarcasm, irony, context; English-dominant; misses
  domain vocabulary; misassigns domain-polysemous words. Detail in §2.

#### 1.1.1 The Summary Variables are a black box — stated explicitly, twice
> *"The Summary Variables stand as the only non-transparent dimensions within the LIWC program, as
> the precise calculations leading to the values assigned to these categories remain unknown."*
> `[SLR:L234–236]` (p. 8)

Confirmed independently by the LIWC-22 manual: *"The summary variables are the only non-transparent
dimensions in the LIWC-22 output"* `[LIWC22:L309–310]`, and they are *"converted to percentiles based
on standardized scores from large comparison corpora"* `[LIWC22:L308–309]` — i.e. **Analytic, Clout,
Authentic and Tone are percentile ranks against Pennebaker-lab norm corpora, not raw measurements of
the text.** This is load-bearing for the brand voice tool (see C-7).

### 1.2 NRC Emotion Lexicon (EmoLex)
- Used by [S4] Wang & Redmiles (2016) **combined with** LIWC trust-related dimensions to measure a
  baseline of developer trust `[SLR:L957–962]` (p. 29). Source: Mohammad & Turney, *"Crowdsourcing a
  word–emotion association lexicon"*, Computational Intelligence 29(3) 2013 `[SLR:L2477–2478]`.
- **What the review says about it:** essentially nothing evaluative. It notes only that [S4] *"did
  not specify the exact LIWC categories used"* `[SLR:L962–963]` — a reproducibility failure, not a
  tool assessment. **No suitability verdict is offered. Do not claim one.**

### 1.3 NLTK VADER (sentiment)
- The single head-to-head comparison in the whole review. [S9] Hergueux & Kessler (2022) *"performed
  a comparison of LIWC's sentiment analysis performance with another model, NLTK VADER, and found
  them to be perform comparably"* `[SLR:L1322–1324]` (p. 41).
- **Crucial caveat the review itself attaches:** *"However, this was not a formal evaluation of LIWC
  itself, as it simply compared the performance between the two tools without directly assessing
  LIWC's internal accuracy or outputs in isolation."* `[SLR:L1324–1326]` (p. 41).
- **No numbers are given.** The degree of agreement is **UNKNOWN** from this source.
- Note the tension: [S9] is *also* the one study flagged in Table 9 for *"Limited sentiment analysis
  capabilities on informal communications"* `[SLR:L1378]`.

### 1.4 IBM Personality Insights (discontinued)
- LIWC-based (in its earlier incarnation) commercial personality tool. *"[S19] and [S8] examine
  LIWC's ability to infer developers' personalities and compare the tool with the now-discontinued
  LIWC-based tool, IBM Personality Insights. While [S19] finds the two tools to produce consistent
  results, [S8] points out a noticeable level of disagreement between LIWC and IBM Personality
  Insights."* `[SLR:L980–984]` (p. 30).
- **This flat contradiction between two studies on the same question is the single most important
  reliability finding in the review**, and the SLR does not adjudicate it or quantify either side.
  I resolved it by retrieving [S8] directly — see §5.

### 1.5 Personality Recognizer (Mairesse)
- Referenced as a tool whose categories [S8] used `[SLR:L853–854]` (p. 26), hosted at
  `http://s3.amazonaws.com/mairesse/research/personality/recognizer.html` `[SLR:L904–905]`.
- Uses the LIWC dictionary internally — established not by the SLR but by [S8] (see §5.2), which
  matters because it makes LIWC↔PersonalityRecognizer agreement **non-independent**.

### 1.6 NEUROMINER
- A psychometric tool *built on top of* LIWC by Santos et al. [S25], to identify developers'
  preferred representational systems (Visual / Auditive / Kinaesthetic) `[SLR:L929–944]` (pp. 28–29).
  *"NEUROMINER extracts LIWC values from an input text, and performs ANOVA (analysis of variance) to
  detect the preferred representational systems of the top four Apache committers."*
- **Sample size: four committers.** The review reports this without comment. (Inference: an
  n=4 ANOVA on LIWC percentages is not a basis for any product claim.)

### 1.7 Yarkoni / Pennebaker–King / Golbeck LIWC→Big-Five mappings
- Not tools but **published formulae** that convert LIWC category percentages into Big-Five
  personality scores. *"Pennebaker & King [60], Yarkoni et al. [30], and Goldbeck et al. [61] all
  have proposed methods of leveraging LIWC for measuring the personality traits of an author based on
  the widely used Big-Five Factor personality model"* `[SLR:L770–774]` (p. 25).
- **The review attaches its sharpest warning here:** *"However, it should be noted that while the
  original studies that employ LIWC categories to measure personality traits have received
  significant attention, their focus has predominantly centered on general rather than
  domain-specific text, such as software engineering-related content."* `[SLR:L774–778]` (p. 25).
- This is the exact structural risk for a brand voice tool: a *derived index* validated on one
  register, applied to another.

### 1.8 Argulens
- An argumentation-mining framework for usability discussions in issue trackers [S11]; LIWC output is
  *"used alongside other features as an input to the machine learning classi-fiers"*
  `[SLR:L985–1001]` (pp. 29–30). No evaluation of the LIWC contribution in isolation.

### 1.9 General Inquirer, DICTION, Gottschalk–Gleser, TAS/C, WordSmith — historical predecessors
Not from the SLR; from the corpus. `[TP2010:L97–117]`:
- **General Inquirer** (Stone et al. 1966) — first general-purpose computerised text analysis program
  in psychology; **DICTION** (Hart 1984); Martindale's programs. *"One limitation of these approaches
  is that they have relied on the manipulation and weighting of language variables that were not
  visible to the user."* `[TP2010:L104–106]` — the transparency argument that motivated LIWC.
- **Gottschalk–Gleser** — human-judge phrase coding. *"Attempts to translate the original
  Gottschalk–Gleser scoring scheme to a computer program have proven difficult with modest
  correlations to the judge-based 'gold standard'"* `[TP2010:L91–96]`.
- **WordSmith** — discourse-analysis word-count program used as a cross-check during the 1997 LIWC
  revision `[LIWC2001:L640–641]`.
- **Meaning Extraction Helper (MEH)** and **Stanford CoreNLP** — used *inside LIWC-22's own
  development* (§6).

### 1.10 Readability tools
**Not covered.** The SLR mentions readability only as a *future opportunity*: LIWC could be used for
*"enhancing software documentation, by identifying areas of improvements such as readability or
ambiguity"* `[SLR:L1653–1654]` (p. 52). No readability tool (Flesch, Coh-Metrix as a tool, SMOG,
Dale-Chall) is inventoried or assessed. Coh-Metrix appears only as a bibliography entry in
`[TP2010:L1254]`. **Any readability claim for the brand voice tool must be sourced elsewhere.**

### 1.11 Domain-specific tools
The review's headline gap finding: *"our findings show that **no effort has been made to develop
SE-specific dictionaries**, which could address domain-related limitations and improve LIWC's
interpretability for SE-specific text."* `[SLR:L1506–1508]` (p. 47). Its recommendation is §4.5.

---

## 2. THREATS TO VALIDITY — THE DESIGN-CONSTRAINT LIST

Each threat is tagged with **[SLR]** (stated by the primary source), **[CORPUS]** (stated by a LIWC
manual in our corpus), **[EXT]** (stated by an external source I opened), or **[INFERENCE]** (mine).

### T-1. Out-of-domain lexicon application — **[SLR]**, the review's central threat
The whole of §5.5.2 `[SLR:L1434–1482]` (pp. 45–46). Verbatim:

> *"Previous research that has identified numerous correlations between various LIWC categories and a
> wide range of social and psychological phenomena has primarily focused on general text. Given the
> complexities associated with the transition of psychometric tools to other fileds [sic], care should
> be taken when adopting tools such as LIWC in Software Engineering studies."* `[SLR:L1436–1441]`

> *"LIWC's output is as good as its dictionaries and therefore, if the dictionary misses many of the
> words present in the text, the reliability of LIWC's output can be severely questioned."*
> `[SLR:L1444–1446]` (p. 45)

**Quantified:** *"It has been observed that some older versions of LIWC can only capture around **66%**
of the words in software engineering text, discarding words such as API, XML, URI, and HTTP [S2, S31,
S34, S28]"* `[SLR:L1446–1449]` (p. 45).

Compare the general-text baseline **[CORPUS]**: LIWC-22 *"captures, on average, between 80% and 90% of
all words people use"* `[LIWC22:L618–619]`; LIWC2001 captured *"on average, 80 percent"*
`[LIWC2001:L695]`. So SE text loses roughly **14–24 percentage points** of dictionary coverage
relative to the validation base. The `Dic` variable is therefore a **domain-fit alarm**, and LIWC-22's
own corpus-construction used it as a hard gate: files needed *"a minimum LIWC 'Dic' score of 65"* to
be eligible for the Test Kitchen `[LIWC22:L1544–1546]`.

### T-2. Domain-polysemous words silently misassigned — **[SLR]**
> *"Certain software engineering-specific terms like "bug", "kill", or "cookie" may not be accurately
> represented in a LIWC dictionary. For instance, the term "cookie," appears in the food category of
> the LIWC-22 dictionary. However, in the context of software development, "cookie" typically refers
> to a type of data transmitted by a website to a user's web browser."* `[SLR:L1456–1463]` (pp. 45–46)

This is worse than T-1: a missing word only depresses `Dic`; a **mis-categorised** word silently
inflates a real category with no detectable signal. `kill` is in LIWC-22's `conflict` and `death`
categories `[LIWC22:L497,538]`; `bug` would plausibly hit illness-adjacent lexicon.

### T-3. Negation is not handled — **[SLR]**, with the canonical example
> *"For instance, according to LIWC, the sentence "This is not good" contains positive emotion, since
> the word "good" is associated with positive emotion in LIWC's dictionary."* `[SLR:L1391–1393]` (p. 43)

Raised by exactly one of 43 studies ([S29]) `[SLR:L1379]`. **[CORPUS]** corroboration: *"Programs such
as LIWC ignore context, irony, sarcasm, and idioms. The word "mad," for example, is currently coded as
an anger word. When people say things such as "I'm mad about him," or "He's as mad as a hatter" the
meaning and intent of their utterances will be miscoded. LIWC, like any computerized text analysis
program, is a probabilistic system."* `[TP2010:L287–291]`.

**Partial mitigation exists and the SLR misses it. [CORPUS]:** LIWC-22 dictionary entries include
phrases, so `negate` has *"only about 8 primary negation words (e.g., wasn't, isn't) which are parts of
247 different entries (e.g., "wasn't happy")"* `[LIWC22:L570–571]`. And LIWC2001 already supported
**conditional categories** keyed on the preceding or following word — `Kind <of>20/12` assigns
*tentative* when followed by "of", else *affect* `[LIWC2001:L247–268]`. So negation handling is
partial and version-dependent, not absent. **The SLR's flat "cannot handle negation" is an
oversimplification.**

### T-4. Sarcasm, irony, idiom, context — **[SLR]** + **[CORPUS]**
*"certain limitations inherent to a dictionary-based approach, such as its inability to account for
sarcasm or negation in text"* `[SLR:L402–403]` (p. 13); *"the inability to account for negation or
understanding the context in a discussion"* `[SLR:L1390–1391]` (p. 43). Same TP2010 quote as T-3.

### T-5. The "big data will wash it out" fallacy — **[SLR]**, and I flag it as a *defect in the review*
The review endorses this reasoning:
> *"as highlighted in the past studies [S29], in practice, when analyzing large corpora of text, the
> sheer abundance of the data can compensate, to a certain extent, for some of the LIWC's
> shortcomings."* `[SLR:L1418–1421]` (p. 44)

**[INFERENCE] — I disagree and the team should treat this as a trap.** Volume averages away *random*
error. Every threat in T-1/T-2 is **systematic and directional**: "cookie"→food is a constant bias
that gets *more* statistically significant with more data, not less. Large corpora convert a bias into
a confidently-wrong result with tight confidence intervals. Do not adopt this sentence as
justification for skipping validation. (This is my judgement, not the source's.)

### T-6. Non-native-speaker bias — **[SLR]**
> *"Non-native speakers often use a more restricted vocabulary in their communications, potentially
> influencing the outcomes generated by LIWC [S7]."* `[SLR:L1406–1409]` (p. 44)

Raised by one study ([S27] per Table 9 `[SLR:L1376]`; attributed to [S7] in prose — the SLR is
internally inconsistent here). **[EXT]** corroboration: Calefato & Lanubile list it as a threat —
*"some developers did not communicate using their native language. A limited vocabulary may have
arguably prevented some lexical cues from emerging from the text"*.

For brand voice this is acute and *inverted*: brand copy is often written by non-native speakers,
localised, or machine-translated, and marketing copy is deliberately vocabulary-restricted.

### T-7. Language coverage — **[SLR]** + **[CORPUS]**
*"LIWC2015 includes a German dictionary as its sole non-English option"*; other translations
(Chinese simplified/traditional, Spanish, Italian, Russian, …) are volunteer-made and *"accessible to
paid users on LIWC's official website"* `[SLR:L1394–1404]` (pp. 43–44).

**[CORPUS]** — the LIWC-22 manual is much stronger and offers an actionable recommendation:
> *"**WARNING:** Translating LIWC into another language sounds deceptively simple. It's not. … often
> requires a team of full-time researchers working exclusively for a year or more … The translation of
> LIWC is not for the faint of heart."* `[LIWC22:L1175–1179]`
> *"Rather than translating the dictionary, we **strongly recommend translating your text samples into
> English** and then running the English LIWC on them."* `[LIWC22:L1180–1182]`

14 translations are listed `[LIWC22:L1156–1170]`, all based on **LIWC2001/2007/2015 — none on
LIWC-22** `[LIWC22:L1171–1172]`. So multilingual + current-dictionary is not available: you pick one.

### T-8. Absence of validation against ground truth — **[SLR]**, quantified
The most usable statistic in the review. Table 8 `[SLR:L1281–1288]` (p. 40) and prose:

| Evaluation approach | n / 43 |
|---|---|
| **No evaluation** | **26** |
| Indirect evaluation (evaluated the *model built with* LIWC, not LIWC) | 16 |
| Comparison with another model (VADER) | 1 |

> *"A notable observation among the papers that used LIWC is that the majority, specifically 26 of 43
> papers, did not formally evaluate LIWC's output … These papers relied on LIWC for various purposes
> and accepted the resulting psychometric measures without any evaluation."* `[SLR:L1276–1292]` (pp. 39–40)

> *"Sixteen of the papers evaluated LIWC indirectly, meaning that instead of evaluating the output of
> LIWC itself, they assessed the tools or models built using LIWC as part of their feature sets … In
> these studies, the focus was on evaluating the overall performance of the models or tools rather
> than directly assessing LIWC's individual output."* `[SLR:L1302–1321]` (pp. 40–41)

> *"So far, **no significant effort has been made to evaluate LIWC directly within software
> engineering**, leaving a gap for future research to address."* `[SLR:L1341–1343]` (p. 42)

And the review names *why* it's hard, which is directly transferable: *"Evaluating LIWC in tasks like
sentiment analysis may be relatively simple, but assessing its measures of psychological concepts,
such as personality or emotions, is more complex and requires validation through psychological
instruments like specific questionnaires or personality tests."* `[SLR:L1337–1341]` (p. 42).

**Translation for brand voice:** "is this text positive?" is cheaply human-checkable. "Is this brand
*authentic*?" is not — it needs an instrument, and we don't have one. Treat the two tiers differently.

### T-9. Reporting incompleteness — **[SLR]**, visible in its own tables
Table 5 `[SLR:L788–895]` (pp. 26–27) contains **"Categories Not Specified"** for [S4], [S12], [S13],
[S3], [S11], [S41] — six studies that used LIWC but never said which categories. Others cite only
*"Categories correlated with personality traits in [60]"* (S2, S20, S23, S35) or `[30]`/`[61]`
(S19, S7, S8), pushing the actual variable list into a second paper.

**[INFERENCE]** These studies are not reproducible. A brand voice tool that emits a score without
naming the exact categories and dictionary version that produced it has the same defect.

### T-10. Ethics, privacy, consent — **[SLR]**
> *"S19 acknowledges concerns regarding the use of personality detection techniques in SE research.
> While such concerns are not specific to LIWC itself, the use of automated psycholinguistic tools
> can raise important questions around privacy, consent, and the interpretation of psychological
> inferences."* `[SLR:L1473–1482]` (p. 46)
> *"We also note that ethical considerations, such as privacy and the potential for misinterpretation
> of psychometric inferences, are rarely addressed."* `[SLR:L1768–1770]` (p. 56)

### T-11. Gaming / adversarial authorship — **[SLR] dismisses this; for brand voice it is LIVE**
> *"A potential concern with psycholinguistic tools is that authors might intentionally manipulate
> their language to influence the analysis. **However, this is largely irrelevant in SE contexts**,
> where communications, such as those on GitHub, are organic and not written with the expectation of
> being psycholinguistically analyzed [S7]. As such, **we do not consider this a meaningful
> limitation** for our review."* `[SLR:L1410–1415]` (p. 44)

**[INFERENCE] — this exemption does not transfer, and it is the sharpest domain-mismatch in the whole
report.** Brand copy is the *paradigm case* of language written to be measured. It is A/B tested,
SEO-tuned, tone-of-voice-guidelined, and increasingly LLM-generated. Once a brand voice score exists,
agencies will optimise against it. Every guarantee the SLR waves through on "organic language"
grounds must be re-derived for brand voice. See C-12.

### T-12. Text length and minimum word counts — **NOT in the SLR**; sourced from **[CORPUS]** + **[EXT]**
The SLR is silent. What we do have:
- **[CORPUS]** LIWC-22's own Test Kitchen corpus required *"a minimum of 100 words"* per file
  `[LIWC22:L350, L1492, L1543–1545]`, and long texts were truncated to 10,000 contiguous words.
  So **the published reliability figures (Table 2) are estimated on 100–10,000-word texts.** They are
  not warranted below 100 words.
- **[CORPUS]** LIWC2001 manual, plainly: *"when attempting to get a reliable picture of language use
  within a given person or situation, **the more and lengthier the text samples, the better**."*
  `[LIWC2001:L516–517]`
- **[EXT]** liwc.app help page (https://www.liwc.app/help/liwc, fetched 2026-07-30): **no numeric
  minimum is published.** For the four summary variables it says they *"depend on the presence of a
  certain amount of information within a text to yield meaningful results"*, that *"you may find that
  several summary measures are not computed for a given text if it lacks the necessary information"*,
  illustrates with a one-word text ("Stop."), and states LIWC-22 *"considers this data as missing
  rather than providing an inaccurate score"*, noting *"This typically occurs with very short texts."*
- **[EXT]** IBM Personality Insights *"recommends providing at least between 600 and 1,200 words to
  enable the analysis"* — reported by Calefato & Lanubile (arXiv:2110.05035v2, §4.3), who add
  *"albeit it is not disclosed what kind of preprocessing is applied."*

**So: an authoritative numeric minimum for LIWC category stability is UNKNOWN.** Defensible anchors
are 100 words (LIWC-22's own corpus floor) and 600–1,200 words (a different tool's published advice).
Do not invent a threshold and attribute it to a source.

**[INFERENCE], arithmetic not opinion:** LIWC-22's `emo_anger` mean in the "Others" corpus is 0.13%
with SD 0.23 `[LIWC22:L704]`. In a 100-word text the measurement grid is 1.0 percentage point — about
**7.7× the population mean and 4.3× its SD**. Anger is therefore quantised to {0%, 1%, 2%…}: a single
matched word moves the text from "zero anger" to roughly the 96th percentile. Any low-base-rate
category is uninterpretable on short text as a matter of arithmetic. Same for `emo_sad` (0.13/0.26),
`emo_anx` (0.14/0.22), `conflict` (0.22/0.32), `mental` (0.04/0.14).

### T-13. Base-rate variation across registers — **NOT a threat in the SLR**; **[CORPUS]** proves it hard
The SLR treats register diversity as a *strength*: *"This diverse set of data sources highlights
LIWC's flexibility in processing different forms of communication in the SE domain."*
`[SLR:L1127–1128]` (p. 35). It analyses Jazz comments, GitHub issues/PRs/code reviews, Jira, Stack
Overflow, Kaggle, product forums, ChatGPT answers, Apache mailing lists, app reviews, IRC chats,
microblogs and written design-task solutions `[SLR:L1026–1068]` (p. 32) **without ever raising
cross-register baseline incomparability.**

**[CORPUS] flatly contradicts that framing:**
> *"The base rate of word use varies considerably depending on what people are talking about and the
> context of their communication."* `[LIWC22:L620–622]`
> *"**In fact, every corpus in Table 3 has its own unique linguistic fingerprint.** This is
> particularly apparent when looking at the four summary variables and function word categories."*
> `[LIWC22:L635–636]`

Magnitudes from LIWC-22 Table 3 `[LIWC22:L649–780]` — same tool, four registers:

| Variable | Twitter | Conversations | Blogs | NYT | spread |
|---|---|---|---|---|---|
| **Analytic** | 42.86 | 11.03 | 38.70 | **87.62** | 8× |
| **Clout** | 49.10 | 61.01 | 29.99 | 53.90 | 2× |
| **Authentic** | 52.33 | 55.20 | 68.08 | 28.90 | 2.4× |
| **Tone** | 68.00 | 63.88 | 44.99 | 37.08 | 1.8× |
| `i` (1st p. sing.) | 5.49 | 3.02 | 6.27 | **0.67** | 9.4× |
| `you` | 3.06 | 4.24 | 1.34 | 0.36 | 12× |
| `article` | 4.62 | 2.80 | 6.06 | 9.26 | 3.3× |
| `Dic` (% matched) | 83.53 | 93.60 | 88.30 | 80.34 | — |
| `emo_pos` | 2.03 | 1.44 | 1.17 | 0.35 | 5.8× |
| `swear` | 1.08 | 0.18 | 0.33 | 0.02 | 54× |
| `assent` | 0.40 | 3.21 | 0.24 | 0.03 | 107× |
| Words/sentence | 30.79 | 5.77 | 14.27 | 19.88 | 5.3× |

LIWC2001 replicates the effect across a different register split (emotion writing / control writing /
books / talking, 43 studies, 1.6M words) and reports the statistical test: *"Simple oneway ANOVAs
indicated that word usage was significantly different across the four settings for **all but one** of
the word categories (religion words)."* `[LIWC2001:L699–704]`.

**Consequence, and it is the most important single number in this file:** the NYT-vs-Conversations gap
in Analytic (87.62 vs 11.03) is ~76 points on a 1–100 scale. Any brand-vs-brand difference a tool
reports is dwarfed by register. Comparing a brand's press releases to a competitor's social replies
measures *channel*, not *voice*.

### T-14. Confounding by topic — **NOT in the SLR**; **[CORPUS]** states it
> *"the correlations are highly dependent on the context and what the instructions or topics of the
> writing samples"* `[LIWC22:L597–598]`
> *"While it may be appropriate to use high rates of words about sex and death in your therapist's
> office, a tactful conversationalist may be less inclined to use the same words at high frequency
> while delivering a toast at their deeply religious grandmother's 105th birthday party."*
> `[LIWC22:L622–625]`
> *"Word use is highly contextual and many of the findings may not hold with different groups of
> people or across a wide range of settings."* `[TP2010:L647–649]`

**[CORPUS], the cleanest demonstration** — the same LIWC variable inverts meaning with context:
*"in a cooperative coordination context, higher total word count may signal better communication and
agreement, whereas in a negotiation context it may signal a breakdown in agreement."*
`[TP2010:L515–517]`. Also `assent`: *"Later in a group task, assents may signal consensus, early
assents may indicate blind agreement by unmotivated group members."* `[TP2010:L450–453]`.

**[INFERENCE]** For brand voice the confound is structural: a fintech brand scores high on `money`, a
healthcare brand on `health`, a games brand on `leisure` — because of what they *sell*, not how they
*speak*. Content categories are near-useless for cross-industry voice comparison; style/function-word
categories are the defensible ones (see T-19).

### T-15. Percentages treated as interval-scaled psychological quantities — **NOT in the SLR**
The SLR states the mechanics — *"The values for Text Statistics and Lexical Variables are calculated
based on the percentage of the words in the text that fall under them"* `[SLR:L231–233]` — and then
throughout treats those percentages as if they *were* psychological quantities, without ever raising
the scaling question. **[CORPUS]** supplies the caution:
> *"Words are rarely normally distributed, they generally have low base rates, and standard measures
> of reliability are not always appropriate."* `[TP2010:L213–215]`
> *"the imprecise measurement of word meaning and psychological states themselves should give pause
> to anyone who relies too heavily on accurately detecting people's true selves through their use of
> words."* `[TP2010:L295–297]`

**[EXT]** Calefato & Lanubile found the assumption empirically violated: Q-Q plots showed self-ratings
and tool predictions *"are not normal, thus violating one of the assumptions to apply Pearson r
correlation"*.

**[INFERENCE]** A percentage is closed-form and compositional: raising one category necessarily lowers others.
Differences are not equal-interval (0.1%→0.2% on `emo_anger` is a doubling; 10.1%→10.2% on `cogproc`
is noise). Ratio/log or rank treatment, plus non-parametric tests, is the defensible default.

### T-16. Aggregation level (per-document vs per-author vs per-corpus) — **NOT in the SLR**
Never discussed. But the SLR's own studies mix levels freely: [S25] ANOVAs LIWC values for **4
committers**; [S24] computes **language style matching** between developer *groups*; [S10] compares
**three countries**; app-review studies pool thousands of *documents*.

**[CORPUS]** shows the LIWC authors made the choice explicitly and it is non-trivial: *"for most
corpora, single texts reflected the writings from a single person. For example, each text from the
Blog or Email corpus included **multiple blog entries or emails from the same person**"*
`[LIWC22:L356–358]`; Twitter/Blogs *"reflect up to 10,000 words selected from 1,000 different
individuals' Twitter or blogging histories"* `[LIWC22:L783–784]`; Reddit *"harvested and **aggregated
by user**"* `[LIWC22:L1628–1630]`.

**[EXT]** Calefato & Lanubile *"aggregated all the email bodies sent by each subject"* → one document
per developer, and tested the alternative: TwitPersonality can run *user-wise* (aggregate then score)
or *post-wise* (score then average); they chose user-wise and report *"our internal tests showed that
the differences between the two modes, when present, are **negligible**"*. **That is one tool, one
corpus, no numbers — do not generalise it.** Whether aggregate-then-score equals score-then-average
for LIWC on brand copy is **UNKNOWN** and must be measured.

**[INFERENCE]** They cannot be equal in general: LIWC percentages are ratios, and a mean of ratios ≠
ratio of sums unless all documents are the same length. With brand copy (a 12-word tagline and a
3,000-word whitepaper) the two aggregations differ by construction, and per-document averaging gives
the tagline 250× the per-word weight.

### T-17. Multiple comparisons across 100+ correlated variables — **NOT in the SLR**, and it *commits*
the error
LIWC-22 emits ~120 variables (Table 2, `[LIWC22:L432–573]`). The SLR's Table 5 shows studies pulling
5–13 categories each, and [S6] using *"Linguistic process, Linguistic categories, Psychological
Processes, relativity, current concerns, spoken categories, and punctuation"* — effectively the whole
output `[SLR:L808–810]`. **No study in the review is reported as correcting for multiple comparisons,
and the SLR never raises it.** Grep for `bonferroni`, `multiple comparison`, `familywise`, `false
discovery`: zero hits.

The variables are also **heavily intercorrelated by construction** — hierarchically nested:
*"All sadness words, by definition, belong to the broader "emo_neg", "emotion", "tone_neg", as well as
the overall "affect" category"* `[LIWC22:L210–211]`, and one word can belong to 10 categories at once
(`cried` → affect, tone_pos, emotion, emo_neg, emo_sad, verbs, focuspast, communication, linguistic,
cognition) `[LIWC22:L206–208]`. Empirically correlated too: emotion words vs articles r=−.33, vs
prepositions r=−.38, vs relativity r=−.40, vs pronouns r=+.29, vs auxiliary verbs r=+.29, vs negation
r=+.32, *"All correlations are highly significant, p < .001"* `[TP2010:L396–402]`.

**[INFERENCE]** ~120 variables at α=.05 yields ~6 false positives per brand by chance. Because
categories are nested, naive Bonferroni over-corrects while no correction at all guarantees spurious
"insights". This is the single largest silent statistical risk in a brand voice product.

### T-18. Causal language over correlational findings — **NOT flagged in the SLR**; the SLR *does it*
The word "causal" never appears as a caution. And the review slips into causal phrasing repeatedly:
*"increasing use of causal and insight words **led to** greater health improvements"*
`[TP2010:L552–553]`, *"using more positive and negative emotion words to describe the violence **led
to** increased feelings of physical pain"* `[TP2010:L390–392]`, *"increased use of first-person
singular by the women **leads to** higher ratings of satisfaction"* `[TP2010:L505–507]`.

**[CORPUS] the counter-statement, from the LIWC authors themselves** — a full paragraph of "we don't
know the direction":
> *"do people who use a high rate of "affiliation" words actually feel a high need for affiliation?
> Are they already well-connected with other people, or are they experiencing a high need due to a
> lack of meaningful social connections? What are the interpersonal effects of a person's high (versus
> low) use of affiliation words?"* `[LIWC22:L580–586]`

And: *"These language features can be used to make predictions about individuals **and also may
underlie causal processes** that create some individual differences"* `[TP2010:L587–589]` — i.e. the
direction is openly unresolved.

### T-19. Content words vs style words have different psychometric properties — **[CORPUS]** only
Absent from the SLR; the most actionable design distinction in the corpus. `[TP2010:L247–271]`:
- **Content words** (nouns, regular verbs, most adjectives/adverbs) = *what* is said.
- **Style / function words** (pronouns, prepositions, articles, conjunctions, auxiliary verbs) = *how*.
- *"only about 500 (or 0.05%) are style words. Nevertheless, style words make up about **55%** of all
  the words we speak, hear, and read."*
- *"style words are much more closely linked to measures of people's social and psychological worlds"*
- *"content and style words tend to be processed in the brain very differently (Miller, 1995)"*

**[INFERENCE]** For "brand *voice*" — as distinct from "brand *topic*" — the function-word categories
are the construct-valid target, and they are also the ones **least** damaged by T-1 (function words
are domain-invariant: `the`, `a`, `we`, `you` are not jargon) and **most** damaged by T-13 (function
words are exactly where the review says register fingerprints show up:
*"particularly apparent when looking at the four summary variables and function word categories"*
`[LIWC22:L636]`). Design implication: **model on function words, but stratify by channel.**

### T-20. Low internal consistency is normal for word categories — and must not be "fixed" — **[CORPUS]**
The trap: an engineer sees Cronbach's α = 0.03 and concludes the category is broken.
> *"One might reasonably assume that it is psychometrically acceptable to calculate the internal
> consistency of a LIWC category in the same way as one might do with a self-report questionnaire;
> **this assumption would be wrong.**"* `[LIWC22:L393–396]`
> *"Once you say something, you generally do not need to say it again … Repeating the same idea over
> and over again is not the rule in verbal behavior, but the exception."* `[LIWC22:L404–408]`
> *"acceptable boundaries for natural language reliability coefficients are lower than those commonly
> seen elsewhere in psychological tests."* `[LIWC22:L409–411]`
> *"the traditional Cronbach's α method, calculated from relative word frequencies, tends to **sorely
> underestimate** reliability in language categories due the highly variable base rates of word usage
> … The Kuder–Richardson Formula 20 should generally be considered to be a more "true" approximation"*
> `[LIWC22:L425–428]`; and *"we recommend that readers focus primarily on the Kuder–Richardson Formula
> 20 (KR-20) values"* `[LIWC22:L572–573]`.

The worked example: `article` = {a, an, the}; in a 2,800-file corpus a–an r=.13, a–the r=.09,
an–the r=.09, **Cronbach's α = .14** `[TP2010:L224–228]`. Articles are obviously a coherent category.

**Published α / KR-20 for categories a brand voice tool would want** `[LIWC22:L432–567]`:

| Category | α | KR-20 |
|---|---|---|
| Linguistic (all) | 0.36 | 1.00 |
| function | 0.28 | 0.99 |
| article | 0.12 | 0.61 |
| conj | 0.11 | 0.89 |
| prep | 0.16 | 0.95 |
| det | **−0.19** | 0.95 |
| negate | 0.49 | 0.92 |
| tone_pos | 0.61 | 0.98 |
| tone_neg | 0.62 | 0.98 |
| emo_anger | 0.30 | 0.82 |
| emo_sad | 0.25 | 0.80 |
| certitude | 0.22 | 0.88 |
| allnone | 0.37 | 0.88 |
| polite | 0.58 | 0.87 |
| prosocial | 0.49 | 0.89 |
| **allure** (advertising-derived) | **0.68** | **0.98** |
| work | 0.74 | 0.95 |
| money | 0.69 | 0.91 |
| swear | 0.79 | 0.93 |
| **lack** | **0.03** | 0.65 |
| **fulfill** | **0.04** | 0.68 |
| **need** | 0.11 | 0.76 |
| **acquire** | 0.15 | 0.85 |
| **wellness** | 0.31 | **0.57** |
| **mental** | 0.40 | **0.63** |
| **memory** | 0.23 | **0.64** |
| **fatigue** | 0.27 | **0.63** |
| **filler** | 0.23 | **0.61** |

The α column is *not* the reliability figure to gate on. The KR-20 column is — and even there
`wellness` (.57), `filler` (.61), `article` (.61), `mental` (.63), `fatigue` (.63), `memory` (.64),
`lack` (.65) sit below the conventional .70 bar. There is a marketing-relevant note: **`allure` is
explicitly derived from advertising** — *"a dimension derived from the world of advertising (Kannan &
Tyagi, 2013) made up of words commonly used in successful ads and persuasive communications"*
`[LIWC22:L962–964]`, α=0.68 / KR-20=0.98, mean 7.0 (SD 3.1) `[LIWC22:L1106]`. Highest-prior category
for brand copy, and it has **no LIWC2015 equivalent** — new in LIWC-22.

### T-21. Validity correlations are modest, and this is the ceiling — **[CORPUS]**
The numbers a brand voice tool's accuracy expectations must be set against:
> *"In the dozens of studies from our own labs, **correlations between LIWC affect or emotion
> categories from texts people write and their self-reports of the relevant affective feelings
> typically range from .05 to .40, averaging around ~.15 to ~.20.** The correlations between judges'
> ratings of people's writing samples and the LIWC scores of the authors' writing samples are
> typically a bit higher, **in the .15 to .30 range** (a range similar to the correlation between
> people's self-reported and judges' ratings). We find slightly higher correlations among
> self-reports, judges' ratings, and LIWC for cognitive and social processes."* `[LIWC22:L590–597]`

And the explicit disclaimer that low agreement is not necessarily failure:
> *"One should **not** necessarily expect self-report questionnaires and LIWC scores of the same
> constructs to correlate strongly or, in some cases, **even at all.** Indeed, different approaches to
> measuring a construct are often not correlated, but still validly reflect different (but equally
> valid) aspects of human psychology."* `[LIWC22:L606–609]`
> *"verbal behavior — and thus, LIWC measures derived from such behavior — are best suited to
> capturing some aspects of human psychology better than others."* `[LIWC22:L604–606]`

r≈.15–.20 is **~2–4% of variance explained**. Any product copy implying LIWC "measures" a brand's
personality is unsupportable at that effect size.

### T-22. The 2001-era judge-validation correlations, per category — **[CORPUS]**
LIWC2001 Table 1 `[LIWC2001:L744–830]` gives per-category LIWC↔human-judge correlations. Judge 1 =
overall rating across 210 essays; Judge 2 = *"the mean within-condition correlation – a much more
stringent test"* `[LIWC2001:L671–675]`:

| Category | Judge 1 | Judge 2 (stringent) |
|---|---|---|
| Total first person (Self) | .78 | .47 |
| Positive emotions | .63 | **.33** |
| Optimism/energy | .37 | **.22** |
| Negative emotions | .75 | **.38** |
| Anxiety | .57 | .40 |
| Anger | .57 | .41 |
| Sadness | .66 | **.29** |
| Causation | .39 | .31 |
| Insight | .73 | **.23** |
| Discrepancy | .53 | **.20** |
| Tentative | .49 | **.21** |
| Friends | .74 | .69 |
| Family | .81 | .80 |
| Past tense | .75 | .75 |
| School | .27 | .25 |
| Body | .45 | .61 |

**The pattern is the finding:** correlations collapse under the stringent within-condition test for
exactly the *psychological/inferential* categories (Insight .73→.23, Discrepancy .53→.20, Tentative
.49→.21, Positive emotions .63→.33), while *concrete/objective* categories hold (Family .81→.80, Past
tense .75→.75, Friends .74→.69).

**[INFERENCE]** Read as: LIWC reliably detects *what the text is literally about*; it detects *the
author's inferred mental state* only weakly once you remove between-condition variance. Brand voice
constructs (confidence, warmth, authenticity) are in the weak tier.

### T-23. Register/context asymmetries in the validation corpus itself — **[CORPUS]**
The corpus the reliability figures rest on is skewed, and the manual says so:
> *"The final set over-represents texts written in the 21st century (13 of the 15 corpora), recent
> social media platforms (5 sets), authors under the age of 30 (likely the majority of cases in 7
> sets), and the language of college students (3). For most data sets, age, sex, ethnicity, and
> education were not available"* `[LIWC22:L1539–1542]`

And TP2010: *"More of the research results have come from labs in the United States working with
college-aged students, often in highly contrived settings. **Very little work has explored the
differences between spoken and written language.**"* `[TP2010:L649–654]`

**Zero marketing/advertising/brand corpora in the Test Kitchen** (`[LIWC22:L366–388]`: admissions
essays, blogs, conversations, Enron emails, Facebook, movies, novels, NYT, Reddit, short stories,
stream-of-consciousness, Congressional speeches, TAT, tweets, Yelp reviews). Yelp reviews are
*consumer* language about products; nothing is *brand-authored* copy. **Brand voice is as
out-of-domain for LIWC as software engineering is.** That is the whole reason this SLR is our analogue.

### T-24. The corpus is not reproducible — **[CORPUS]**
> *"Due to the nature of several of the data sources, the Test Kitchen corpus is not readily available
> for research use and cannot be made publicly available."* `[LIWC22:L358–360]`; repeated at
> `[LIWC22:L1483–1488]` with the condition that sharing is *"at the sole discretion of the first and
> last authors."*

**[INFERENCE]** We cannot independently verify any published α, KR-20, mean or SD, and we cannot
compute brand-relevant norms against the same baseline the summary variables are percentiled against.
The Analytic/Clout/Authentic/Tone percentiles are therefore *uninspectable by us in principle*.

### T-25. Selective category reporting / fishing — **[SLR]** describes it approvingly
> *"commonly, studies select specific categories, tailored to the needs of their particular analytical
> objectives, for close examination."* `[SLR:L1552–1553]` (p. 48)

The review frames this as under-utilisation and urges using *more* categories `[SLR:L1548–1564]`.
**[INFERENCE]** Post-hoc category selection with no pre-registration and no multiple-comparison
correction (T-17) is textbook fishing. The review's remedy (use more categories) makes T-17 worse
unless paired with correction.

### T-26. Reviewer/coder reliability in the review itself — **[SLR]**, for completeness
Cohen's κ = **0.61** for SE activities and BSE concepts, **1.00** for the other six coding dimensions
`[SLR:L700–713]` (pp. 22–23). 0.61 is "substantial" per Landis & Koch but is barely above their own
0.6 threshold, and they refined by discussion until it cleared. Paper selection used one primary coder
with an independent verifier, which *"does not fully replicate having two authors review every paper"*
`[SLR:L1690–1692]` (p. 53).

---

## 3. GOOD PRACTICE — WHAT THE REVIEW AND CORPUS RECOMMEND

### 3.1 The SLR's own recommendations (explicit)

**R-1. Replicate the validation studies in your own domain.** The clearest actionable
recommendation in the paper:
> *"it can be argued that, so far the assessment of LIWC's direct interpretability for psychological
> concepts and human factors has been mostly limited to general text. Therefore, to genuinely assess
> the tool's reliability for domain-specific text, **it is imperative to replicate studies exploring
> the correlations between LIWC's output and psychological concepts using software engineering text**
> such as, developers' mailing lists and code reviews. Such an approach could help mitigate the
> performance loss in tasks, such as personality detection, that involve understanding domain-specific
> communication nuances [S19]."* `[SLR:L1464–1472]` (p. 46)

Translated: before shipping a brand voice construct, re-run the original validation design (LIWC score
vs human/instrument judgement) **on brand copy**. This is the review's #1 ask and it is unmet in SE.

**R-2. Build domain-specific dictionaries.** §6.1 `[SLR:L1518–1542]` (p. 48):
> *"The answer to this problem may lie in the creation of software-specific LIWC dictionaries … While
> creating any LIWC dictionary demands a notable investment of time and effort, once created, it can
> present new opportunities"*, and dictionaries *"could be defined with specific software engineering
> constructs, such as Team Management or Quality Assurance, in mind to more accurately capture the
> language patterns and psychological markers relevant to each activity."*

LIWC-22 supports this: it ships a *"dictionary workbench designed to streamline the cumbersome process
behind the creation of custom dictionaries"* `[SLR:L346–348]` (p. 11), and can compute Cronbach's α for
a user dictionary *"on a dataset of their choosing"* `[LIWC22:L134]`. **Caveat [EXT]:** custom
dictionaries break the summary variables — *"calculation of the "Analytic Thinking" summary measure
relies on LIWC-22's internal dictionaries"* (https://www.liwc.app/help/liwc).

**R-3. Validate psychological constructs against psychological instruments, not intuition.**
`[SLR:L1337–1341]` (p. 42) — see T-8. Sentiment can be checked with labels; personality/emotion needs
*"specific questionnaires or personality tests."*

**R-4. Ground truth via expert assessment or established ground-truth data.** The review's own
definition of what counts as evaluation:
> *"Such evaluations could involve expert assessments, for example, **a psychologist reviewing whether
> LIWC is accurately capturing relevant psycholinguistic signals**, or comparisons between LIWC output
> and established ground truth data."* `[SLR:L1270–1273]` (p. 39)

Note the bar: a *domain-qualified expert*, not a general annotator.

**R-5. Report a labelled-subset accuracy figure.** The one indirect-evaluation exemplar with a number:
[S38] *"combined LIWC's negative words with other lexicons to create a tool that detects 'expectation
violations' in mobile app reviews, yielding an accuracy of **96% on a manually labeled subset of 400
data points**"* `[SLR:L1309–1319]` (pp. 40–41). Pattern to copy: manually label a few hundred items,
report accuracy on them, state the subset size.

**R-6. Tool triangulation.** The review's only triangulation instances are [S9] (LIWC vs VADER,
"comparable", no numbers) `[SLR:L1322–1328]`, and [S4] (LIWC + NRC) `[SLR:L957–968]`. It also
recommends combining LIWC with LLMs / deep learning for both performance and interpretability
`[SLR:L1584–1608]` (pp. 49–50) and *"LIWC features could even be incorporated into ensemble
classifiers"* `[SLR:L1598–1600]`. **The review does not prescribe a triangulation protocol** — no
guidance on what disagreement threshold should block a report. That is ours to define (C-9).

**R-7. Prefer transparent tools over black boxes — the review's core argument for LIWC.**
> *"unlike LIWC, LLMs operate as black-box models, making their decision-making processes difficult to
> interpret … In contrast, LIWC offers a well-established, interpretable framework … using predefined
> categories backed by years of validation"* `[SLR:L1568–1581]` (pp. 49–50)

**[INFERENCE]** This argument is only valid for the *transparent* part of LIWC. It does **not** cover
Analytic/Clout/Authentic/Tone, which are explicitly non-transparent (§1.1.1). A tool that leans on the
transparency argument while reporting summary variables is self-contradictory.

**R-8. Report ethical posture.** `[SLR:L1473–1482]`, `[SLR:L1768–1770]` — privacy, consent,
misinterpretation risk should be addressed, not "rarely addressed".

**R-9. Don't cherry-pick categories; consider the whole output** — §6.2 `[SLR:L1548–1564]` (pp. 48–49),
with `assent` given as a specific under-used category (*"known to correlate with agreement and
passivity"*). Pair with T-17/C-4 or it becomes fishing.

### 3.2 Good practice from the LIWC manuals (not in the SLR)

**R-10. Use "keywords in context" to audit what a category is actually catching.**
> *"the best way to do this is to look at how words are being used in their broader context; this
> approach is often referred to as "keywords in context." The Contextualizer module offers a simple way
> to extract words and their immediate context. For example, if we want to better understand what the
> word "love" is conveys in a dataset, we can extract a set number of words before and after each
> appearance"* `[LIWC22:L180–186]`

This is the direct mitigation for T-2 (`cookie`→food) and it is a *procedure we can implement
ourselves* without a LIWC licence: for every category we report, sample n matched tokens with ±k words
of context and have a human confirm the sense.

**R-11. Report `Dic` (dictionary-coverage %) always, and gate on it.** LIWC-22's corpus required
Dic ≥ 65 `[LIWC22:L1544–1546]`; general-text norms are 80–90% `[LIWC22:L618–619]`; SE text ran ~66%
`[SLR:L1447]`. `Dic` is the single cheapest domain-mismatch detector available.

**R-12. Use KR-20, not Cronbach's α, when judging category reliability.** `[LIWC22:L423–428, L572–573]`
— see T-20.

**R-13. Machine-translate the text, don't translate the dictionary.** `[LIWC22:L1180–1186]` — see T-7.
Cited support: Barbosa et al. 2021, Meier et al. 2021, Windsor et al. 2019.

**R-14. One text sample per file; never concatenate distinct samples silently.**
> *"Separate files for separate text samples. LIWC2001 analyzes data one file at a time. If participants
> write responses to two questions or perhaps write on two separate days, each question or day should be
> a separate file. If responses to both questions … are within the same file, LIWC2001 will analyze them
> as a **single writing sample**."* `[LIWC2001:L302–306]`

**R-15. Longer and more samples beat single short ones.** *"the more and lengthier the text samples, the
better"* `[LIWC2001:L516–517]`.

**R-16. Expect and disclose modest effect sizes.** `[LIWC22:L590–612]` — see T-21.

**R-17. Interpret against a matched register baseline, not an absolute scale.** Implied by Table 3's
"unique linguistic fingerprint" finding `[LIWC22:L632–636]` and by LIWC's own decision to percentile
the summary variables against comparison corpora `[LIWC22:L308–309]`.

**R-18. Distinguish "different but equally valid measurement" from "wrong".** `[LIWC22:L606–612]` —
low LIWC↔human agreement may reflect two valid constructs, not tool failure. Requires stating in
advance which one is the target.

---

## 4. PREPROCESSING — CONCRETE HANDLING AND WHAT CHANGED RESULTS

### 4.1 The SLR reports no preprocessing at all
I grepped `preprocess`, `clean`, `stopword`, `lemmat`, `stem`, `code snippet`, `URL`, `tokeni`: no hits
in a methods sense. Across 43 studies analysing GitHub issues, PRs, code reviews, Jira, Stack Overflow,
IRC chats and mailing lists — **text types saturated with code blocks, stack traces, URLs, quoted
replies, signatures and markdown** — the review never records how any study handled them.

**[INFERENCE] This is a serious reproducibility gap and the review does not flag it.** SE text without
code-stripping is a different corpus from SE text with it; the 66% `Dic` figure `[SLR:L1447]` is almost
certainly measured on un-stripped text (identifiers, `HTTP`, `XML` are exactly what's discarded).

### 4.2 The concrete pipeline that DOES exist — Calefato & Lanubile [S8] **[EXT]**
From arXiv:2110.05035v2 §4.3, ordered:
1. **`email-reply-parser`** — retain only text written by the author, *"discarding the signature and
   any text coming from replying and forwarding."*
2. **`NLoN`** (Mäntylä et al.) — *"removed the lines of code"*; NLoN *"was trained and tested on various
   email corpora—including one from Apache developers—with good results."*
3. **`polyglot`** — *"remove any non-English words."*
4. **Lower-case.**
5. **`NLTK` stopword removal.**
Separately, for privacy they removed *"email and mail addresses, URLs, names, pieces of code, numbers,
and stop words (we used three Python libraries, clean-text, scrubadub, and NLTK)."*

**Effect on the data:** 50 developers, 1,543 emails (mean 30.86/dev, min 15, max 55, median 33, SD 8.45);
after cleaning, **mean 1,111.04 words per developer (min 747, max 1,764, median 1,098, SD 180.14).**

**CRITICAL WARNING — step 5 is dangerous and, [INFERENCE], probably a defect in that study.**
NLTK's stopword list *is* essentially the function-word inventory: pronouns, articles, prepositions,
conjunctions, auxiliary verbs. Those are (a) ~55% of all words `[TP2010:L259–260]`, (b) *"much more
closely linked to measures of people's social and psychological worlds"* `[TP2010:L262–265]`, and (c)
the substrate of LIWC's `function`, `pronoun`, `ppron`, `i`, `we`, `you`, `article`, `prep`, `auxverb`,
`conj`, `negate`, `ipron`, `det` categories and of the Analytic and Clout summary variables. **Removing
stopwords before LIWC destroys the style-word signal and changes every percentage denominator.** The
paper reports LIWC's worst MAE/RMSE of the four tools on openness (MAE 2.643, RMSE 7.441 — see §5.1);
I cannot prove causation, but stopword removal ahead of a function-word-dependent tool is a plausible
contributor. **UNVERIFIED — the paper does not test the pipeline's effect on LIWC scores.**

**Constraint for us:** never stopword-filter or lemmatise input to a LIWC-style analyser. LIWC does its
own matching, including stems (`hungr*`) `[LIWC22:L212–215]` and multiword phrases.

### 4.3 LIWC's own cleaning rules — the authoritative list **[CORPUS]**
LIWC-22 Test Kitchen `[LIWC22:L1556–1559]`: *"standard cleaning methods were applied, including removal
of email addresses, urls, high numbers (>5) letters or punctuation marks in a row, html or related tags
or code, etc. It should be noted that on rare occasions, this reduced the word count of a file to fewer
than 100 words (less than 0.1 percent of files had fewer than 95 words)."*
Twitter: *"Hashtags, URLs, and usernames were removed from all tweet texts prior to aggregation"*
`[LIWC22:L1665]`. Movies: *"removing all text unrelated to the dialog such as timestamps"*
`[LIWC22:L1614–1615]`. Emails: *"automated informational emails were deleted"* `[LIWC22:L1547–1548]`.
Reddit/Twitter: *"Additional screening … to exclude files populated by bots"* `[LIWC22:L1546–1547]`.

So the LIWC authors themselves strip: URLs, emails, HTML/code, timestamps, hashtags, usernames,
character-runs >5, bots, autogenerated text. **They do not strip stopwords, do not lemmatise, do not
spell-normalise (in LIWC-22), and do not lower-case as a user step (the engine handles case).**

### 4.4 LIWC2001's explicit typing conventions — where choices demonstrably change results **[CORPUS]**
`[LIWC2001:L316–380]`, and these are the documented result-changing decisions:

| Decision | Rule | Why it changes results |
|---|---|---|
| Spelling | *"Correct all spelling errors"*; prefer US spelling (British mostly included) | Misspellings *"are usually not in the dictionaries"* `[LIWC2001:L319`] → depress `Dic` and every category |
| Case | *"LIWC2001 converts all text files to lower case before processing"* → *"grammar, capitalization, and sentence structure do not need to be corrected"* `[LIWC2001:L294–296]` | none — engine handles it |
| Abbreviations | *"Meaningful abbreviations should be spelled out. "Jan" should be January"*; `AT&T` may remain | affects `Dic` and word count |
| **`U.S.` → `US`** | *"the United States, or "U.S.", becomes **US (1st person plural pronoun)** when the periods are removed"* — change to `USA` | **A period-stripping step silently inflates `we`/1st-person-plural.** Textbook case of preprocessing altering a psychological variable |
| **`a.m.` → `am`** | *"Because "a.m." without the periods is a verb, "am", change time to 6am or 7:30pm"* | silently inflates auxiliary verbs / present focus |
| Sentence markers | *"All periods (.), question marks, and exclamation points are counted as end of sentence marks"*; abbreviations like `Dr.` *"will be counted as multiple sentences unless the periods are removed"* | directly corrupts **words-per-sentence** and `Qmarks` |
| Hyphens | `self-esteem` is a dictionary word; `this-or-that` won't match → *"change "this-or-that" to "this - or - that""*; `store-I` reads as one word | changes word count and matches |
| Other punctuation | *"LIWC2001 ignores all other punctuation marks: commas, colons, semi-colons, quotation marks, asterisks, pound signs, as well as @, #, $, %, ^, &, (, ), +, =, etc. unless they represent emoticons"* `[LIWC2001:L362–365]` | note LIWC-22 **does** count punctuation as variables `[LIWC22:L774–780]` — a version difference |
| Contractions | `don't, won't, I'm, we're…` are in the dictionary; others counted as possessive nouns — *"Sally's shoes" will be counted the same way as "Sally's going to the store." In the second case, change "Sally's" to "Sally is.""* | possessive/verb ambiguity mis-assigns |
| Substitutions | `w/`→with, `b/`→between, `&`→and, `'cause`→because, `gotta`→got to, `lotta`→lot of, `and/or`→`and - or`, `mos`→months, `sec`→second, `@`→at `[LIWC2001:L368–379]` | each is a category assignment |
| Numerals / abbrevs / emoticons | user-configurable: *"Ignore them"* / *"List them separately"* / add to a category `[LIWC2001:L159–166]` | **a user setting that changes the output** |
| Spoken text | `Hm, hmm, uh, uhh, uhm, um, umm, er` are nonfluencies; `ooooh`→`um`; `uh-uh`→no; `uh-huh`→yes; `Huh?`→`what?`; stutters→`Uh,`; fillers collapsed to single tokens `youknow`, `Imean`, `Idontknow`, `like`→`rrlike` (all `rr*` = nonfluency) `[LIWC2001:L387–412]` | large, judgement-dependent; *"The transcriber will have to decide how many uh's would be appropriate"* |
| Transcriber comments | *"[subject laughs], [shaky voice], [whispers]. We recommend removing these"*; unintelligible → `xxxx`, which *"will count the xxxx as a spoken word but not assign it to a dictionary"* | deliberately depresses `Dic` without inflating categories |

### 4.5 The one measured preprocessing sensitivity test in the whole corpus **[CORPUS]**
LIWC2001 ships `HUCKRAW.TXT` and `HUCKCLN.TXT` — the same Huckleberry Finn passage raw and
*"translated into 'proper' American English"* — expressly so *"the researcher [can get] a sense of how
extensive editing can change the output (**not as much as you might think**)"* `[LIWC2001:L458–461]`.

The published output `[LIWC2001:L489–500]`:

| | WC | WPS | Qmarks | Unique | **Dic** | Sixltr | Pronoun | I | We | Self |
|---|---|---|---|---|---|---|---|---|---|---|
| Huckraw | 654 | 21.8 | 10 | 46.94 | **66.97** | 8.1 | 13.91 | 2.75 | 1.07 | 3.82 |
| Huckcln | 603 | 21.54 | 10.71 | 44.61 | **75.12** | 8.79 | 14.93 | 2.49 | 1.16 | 3.65 |

**Deltas from heavy normalisation:** `Dic` **+8.15 points (66.97→75.12, +12% relative)**; WC −51 (−7.8%);
Unique −2.33; Pronoun +1.02; `I` −0.26; Sixltr +0.69; WPS −0.26.

**[INFERENCE]** So the manual's "not as much as you might think" is fair for *style* variables
(pronouns, WPS move <1 point) but **wrong for `Dic`**, which moved 8 points — the very variable used as
the domain-fit gate. Note also that Huckraw's un-normalised `Dic` of 66.97 is almost exactly the ~66%
reported for SE text `[SLR:L1447]`: **dialect/jargon and non-standard orthography produce the same
coverage signature.** For brand copy this predicts that product names, SKUs, camelCase, hashtags,
emoji and invented brand words will push `Dic` into the same danger zone.

### 4.6 What a version change does to preprocessing capability **[CORPUS]**
LIWC-22 rebuilt the engine so *"Dictionaries can now accommodate numbers, punctuation, short phrases,
and even regular expressions. These additions allow the user to read "netspeak" language that is common
in Twitter and Facebook posts, as well as SMS … For example, "b4" is coded as a preposition and ":)" is
coded as a positive tone word."* `[LIWC22:L222–228]`.
So the LIWC2001 hand-normalisation table (§4.4) is partly obsolete under LIWC-22 — **which means the
correct preprocessing depends on the version, and a pipeline tuned for one version is wrong for the
other.**

---

## 5. RELIABILITY AND REPRODUCIBILITY — WHERE TOOLS DISAGREED, AND BY HOW MUCH

### 5.0 What the SLR gives us: a contradiction with no numbers
> *"[S19] and [S8] examine LIWC's ability to infer developers' personalities and compare the tool with
> the now-discontinued LIWC-based tool, IBM Personality Insights. While **[S19] finds the two tools to
> produce consistent results, [S8] points out a noticeable level of disagreement** between LIWC and IBM
> Personality Insights."* `[SLR:L980–984]` (p. 30)

The review reports the contradiction and moves on: no magnitudes, no adjudication. **[S9] vs VADER**
is likewise qualitative only — *"found them to be perform comparably"* `[SLR:L1323–1324]`, no statistic.
**From the SLR alone, the magnitude of inter-tool disagreement is UNKNOWN.**

### 5.1 Resolved by retrieving [S8] directly **[EXT]**
Calefato, F. & Lanubile, F. (2022), *"Using Personality Detection Tools for Software Engineering
Research: How Far Can We Go?"*, ACM TOSEM 31(3), DOI 10.1145/3491039, preprint
**https://arxiv.org/abs/2110.05035v2** (this is the SLR's [S8], `[SLR:L1832–1835]`).

Design: 50 Apache developers, 631–1,543 emails, self-reported Big Five (questionnaire) as gold
standard (GS); four tools — **LIWC** (Yarkoni formulae), **IBM Personality Insights**, **Personality
Recognizer** (Mairesse, LIWC-dictionary-based), **TwitPersonality**.

**Table 5 — Pearson r, tool vs gold standard and tool vs tool** (O/C/E/A/N):

| Pair | O | C | E | A | N |
|---|---|---|---|---|---|
| GS – LIWC | −0.063 | −0.057 | **−0.325** | −0.151 | −0.090 |
| GS – IBM PI | −0.050 | 0.016 | −0.156 | −0.001 | −0.073 |
| GS – Pers.Rec. | −0.036 | −0.028 | 0.063 | −0.120 | 0.142 |
| GS – TwitPers. | 0.016 | −0.148 | −0.114 | 0.150 | – |
| LIWC – IBM PI | −0.169 | 0.046 | 0.112 | −0.144 | 0.173 |
| LIWC – Pers.Rec. | 0.212 | −0.185 | −0.025 | **0.310** | −0.175 |
| LIWC – TwitPers. | 0.055 | −0.006 | **0.343** | −0.023 | – |
| IBM PI – Pers.Rec. | −0.037 | −0.072 | 0.191 | −0.064 | −0.003 |
| IBM PI – TwitPers. | −0.195 | −0.224 | −0.050 | −0.104 | – |
| Pers.Rec. – TwitPers. | −0.073 | −0.043 | −0.175 | 0.090 | – |

Verbatim findings:
- *"no pair does consistently better than any other in terms of either correlation coefficient."*
- *"the highest r coefficient is computed between LIWC and TwitPersonality for the extraversion trait
  (r = .34). However, **most coefficients are approximately equal to .10 or smaller, and several are
  negative.**"*
- Largest r between all pairs across all traits ≈ **.05–.34**, vs **≈.40–.60 in prior work** (their
  Table 3). Spearman ρ ≈ **.10–.34** vs **≈.60–.70** in prior work.
- *"Concerning the correlations between the gold standard and the tools, **we cannot identify any
  pattern**."*
- The non-independence caveat: *"most of the largest r and ρ coefficients are obtained for pairs
  including LIWC. In the case of LIWC and Personality Recognizer, this result is not surprising since
  **the latter uses the LIWC dictionary** to build the prediction model and, therefore, the two tools
  share some linguistic features."*
- **GS–LIWC on extraversion is r = −0.325: the tool is substantially *anti*-correlated with the
  questionnaire.**

**Table 6 — MAE / RMSE vs gold standard:**

| Tool | MAE O | C | E | A | N | RMSE O | C | E | A | N |
|---|---|---|---|---|---|---|---|---|---|---|
| LIWC | **2.643** | 1.268 | 0.709 | 0.668 | 1.200 | **7.441** | 2.146 | 0.759 | 0.653 | 2.059 |
| IBM PI | 0.554 | 0.632 | 0.720 | 0.678 | 0.798 | 0.424 | 0.632 | 0.800 | 0.674 | 0.952 |
| Pers. Rec. | 0.955 | 0.628 | 1.011 | 0.770 | 0.767 | 1.233 | 0.650 | 1.376 | 0.795 | 0.925 |
| TwitPers. | 0.566 | 0.611 | 0.882 | 0.676 | 0.769 | 0.431 | 0.606 | 1.065 | 0.663 | 0.889 |

*"there is no best tool in absolute … LIWC does better for the extraversion and agreeableness traits;
TwitPersonality performs better at estimating conscientiousness and neuroticism"*, but *"the best
results in this study (MAE ≈ .55 − .77, RMSE ≈ .42 − .90) are considerably larger (worse) than the
values found in prior work … (MAE ≈ .10 − .18, RMSE ≈ .16 − .88)."*
Note LIWC's openness MAE of **2.643 on a 1–5 scale** — an error larger than half the scale range.

Phase-1 conclusion, verbatim:
> *"When off-the-shelf personality detection tools are applied out of domain, their performance is far
> from acceptable. Indeed, the tools **neither agree with self-reported ratings nor with each other**
> when used for software engineering research. In addition, their prediction accuracy is considerably
> worse as compared to the results from prior work on automatic personality detection from text."*

**Degenerate-output failure mode worth designing against:** *"TwitPersonality issues predictions for
each score that are clustered around the mean, and **even constant in the case of neuroticism**"* — so
constant that *"correlation coefficients could not be calculated for neuroticism."* A tool can emit a
confident-looking number that carries zero information. Also: *"a known limitation of MAE and RMSE is
failing to capture the performance accurately when distributions containing observations that are
mostly clustered around the mean."*

### 5.2 Reproducibility: swapping the tool reversed published conclusions **[EXT]**
Phase 2 = two *exact dependent replications*, same setup, **only the tool changed** (IBM PI → LIWC):
- **Iyer et al. replication:** *"we have been unable to confirm any of the findings concerning the
  effect of specific personality traits on the likelihood of merging pull requests in GitHub."*
  Concretely, odds ratios **flipped direction**: conscientiousness **0.77 vs 1.05**, extraversion
  **1.31 vs 0.94** — *"we find a significant yet **opposite effect**"*. Agreeableness and neuroticism
  became significant (1.39 / 0.81) where the original found nothing. On RQ2, conscientiousness
  significant in both *"albeit with an opposite direction (0.92 vs. …)"*.
- **Calefato et al. replication:** *"we have found consistent results only for **three out of six**
  research questions"* — and the three that replicated were precisely the **null** ones
  (*"those research questions that failed to find differences in the distributions of median trait
  scores between subgroups"*). Every regression-based positive finding failed.
- Their verdict: *"the disagreement among tool predictions can lead to diverging conclusions, **making
  it impossible to replicate previously published results when different personality detection tools
  are used**"*, and *"the validity of previous studies … should be questioned and possibly
  reassessed."*

**[INFERENCE]** Directly transferable: if a brand voice tool's ranking of two brands flips when the
lexicon or dictionary version changes, the ranking was never a property of the brands.

### 5.3 Within-LIWC dictionary-version agreement **[EXT]**
Same paper, §4.1.1: they used LIWC2007 (to match Yarkoni's formulae) and checked 2015 —
*"despite a few differences among the categories defined, in our internal tests, the scores generated
with the two dictionaries have very strong Pearson correlations (between **.92 and .97**)."*
Scope: **2007 vs 2015, on the derived Big-Five scores, on their email corpus.** Not raw categories, not
LIWC-22. Do not over-extend.

### 5.4 LIWC-22 vs LIWC2015 raw-category agreement **[CORPUS]** — this is §7's evidence
See §7 for the full table. Headline: correlations range **0.29 to 1.00**.

### 5.5 Human-judge reliability is itself poor — the baseline is not 1.0 **[CORPUS]**
> *"Relying on judges' ratings yielded three important findings: (a) **even with in-depth training,
> judges do not agree with each other in rating most dimensions** when evaluating a broad range of
> deeply personal stories; (b) rating essays by multiple judges is extremely slow and expensive; and
> (c) judges tend to get depressed when reading depressing stories."* `[TP2010:L131–135]`

And LIWC-22: judge↔LIWC correlations (.15–.30) are *"a range similar to the correlation between
people's self-reported and judges' ratings"* `[LIWC22:L593–595]` — i.e. **LIWC agrees with judges about
as well as judges agree with self-reports.** The ceiling on any human-validation exercise is low.

### 5.6 Attempts I made and could not complete
- **[S19] Van Mil, Rastogi & Zaidman (2021)** *"Promises and Perils of Inferring Personality on GitHub"*
  (ESEM, DOI 10.1145/3475716.3475775) `[SLR:L1908–1914]` — the study claiming LIWC and IBM PI *agree*.
  **I did not retrieve it.** Its agreement statistics are **UNKNOWN**, so the [S19]/[S8] contradiction
  is resolved only from [S8]'s side. This is a real gap: I have one side's numbers.
- **[S9] Hergueux & Kessler (2022)** LIWC-vs-VADER magnitudes — **not retrieved, UNKNOWN.**
- I have not verified any figure in §5.1–5.3 against the published TOSEM version of record; all
  quotations are from the arXiv v2 preprint PDF (extracted locally with `pdftotext -layout`).

---

## 6. COMBINING DICTIONARY COUNTS WITH SYNTACTIC / PARSER-BASED FEATURES

### 6.1 The SLR: essentially nothing
No study is reported as combining LIWC with a parser, POS tagger or dependency features. Grep for
`parser`, `syntac`, `part-of-speech`, `CoreNLP`, `dependency`: no methodological hits. The closest
things are:
- **Feature-set concatenation with metadata** (not syntax). [S1] Correa & Sureka: *"a classification
  model trained on **47 features**, some of which were created using the textual contents … Within
  these features were **11 LIWC categories** such as Relativity, Cognitive, Inclusive, and Social …
  Using these features, a prediction model with **66% accuracy** was developed"* `[SLR:L912–928]`
  (p. 28). Reused by [S39] `[SLR:L925–928]`.
- **LIWC + other lexicons.** [S4] LIWC + NRC `[SLR:L957–968]`; [S38] LIWC negative words + other
  lexicons → 96% on 400 labelled points `[SLR:L1317–1319]`.
- **LIWC + metadata into ML.** *"LIWC categories have already been utilized as input in various machine
  learning models, often in combination with other features such as metadata from sources like Stack
  Overflow posts or GitHub repositories"* `[SLR:L1586–1589]` (p. 50); *"LIWC features could even be
  incorporated into ensemble classifiers"* `[SLR:L1598–1600]`.
- **LIWC → ANOVA.** NEUROMINER `[SLR:L940–941]`.
- **Language Style Matching (LSM).** [S24] Han et al. (2023) *"Cross-status communication and project
  outcomes in OSS development: A language style matching perspective"* `[SLR:L1945–1947]` — uses **12
  LIWC categories** *"to compute the similarities of the language styles used by different groups of
  developers"* `[SLR:L974–979]` (p. 30). Table 5 lists them: *"Personal pronouns, Impersonal Pronouns,
  Articles, Prepositions, Auxiliary verbs, Common adverbs, Conjunctions, Negations, Analytical
  Thinking, Clout, Authentic, and Emotional Tone"* `[SLR:L827–830]`. **This is the closest thing in the
  review to a "voice similarity" metric and it is built almost entirely on function words** — a
  directly reusable design for brand-voice consistency. The SLR gives no formula; **the LSM formula is
  UNKNOWN from this source.**
- **A near-miss the SLR notes but nobody did:** `[SLR:L1675–1678]` (p. 52) recommends *"combining LIWC
  with deep learning or language models"* for *"both improved classification performance and more
  interpretable results."* Future work, not evidence.

### 6.2 Parsers ARE used — but inside LIWC's construction, not alongside its output **[CORPUS]**
> *"For several linguistic categories (e.g., verbs, adjectives), **Stanford's CoreNLP** and custom-made
> analytic software was used to identify high base rate exemplars that were treated as candidates for
> inclusion (see: Boyd, 2020; Manning et al., 2014)."* `[LIWC22:L273–276]`

Also **Meaning Extraction Helper (MEH; Boyd, 2018)** for base-rate analysis across the Test Kitchen
`[LIWC22:L263–266]`. So a parser informed *which words go in which category*; it does not run at scoring
time. LIWC-22's scoring is still bag-of-words-plus-phrases with regex support `[LIWC22:L222–224]`.

### 6.3 Parser-adjacent features LIWC exposes natively **[CORPUS]**
Not syntax, but syntax-correlated and available without a parser:
- `WPS` (words per sentence) — but note it depends entirely on end-of-sentence detection, which
  abbreviations corrupt `[LIWC2001:L339–349]`.
- `BigWords` (% ≥7 letters); in LIWC2001 it was ≥6 letters (`Sixltr`) `[LIWC2001:L752]` — **a silent
  definitional change across versions.**
- Full POS-ish function-word inventory: `det`, `article`, `prep`, `auxverb`, `adverb`, `conj`, `verb`,
  `adj`, `quantity`, `number`, `negate`, `ipron`, pronoun persons `[LIWC22:L447–467]`. LIWC-22 newly
  added **determiners** as a category *"a standard part of speech used by linguists"* `[LIWC22:L807–810]`.
- Punctuation counts (LIWC-22 only): AllPunc, Period, Comma, QMark, Exclam, Apostro, OtherP
  `[LIWC22:L774–780]`.
- `Unique` (type/token ratio) — **LIWC2001 only** `[LIWC2001:L750]`; **absent from the LIWC-22 table.**

### 6.4 Where the field says it's heading **[CORPUS]**
> *"LIWC represents only a **transitional** text analysis program … Newer text analysis will be able to
> analyze more complex language structure while retaining LIWC's transparency. Studies have begun to
> look at **n-grams**, groups of two or more words together in the same way we have used LIWC to look at
> frequencies of single words (Oberlander & Gill, 2006)."* `[TP2010:L673–678]`

**[INFERENCE] Net answer to the question asked:** neither the SLR nor the corpus provides evidence that
combining dictionary counts with parser features improves psycholinguistic measurement. What the corpus
shows is (a) parsers are useful for *building* dictionaries, and (b) LIWC's phrase entries and
conditional rules `[LIWC2001:L221–268]` are a cheap partial substitute for syntax. Any claim that "add
a dependency parser and the scores get better" is **unsupported by anything I read.**

---

## 7. LIWC VERSION DIFFERENCES AND CROSS-STUDY COMPARABILITY

### 7.1 The SLR: acknowledges versions exist, never warns about comparability
It documents the growth — *"LIWC2015, for instance, uses dictionaries with as many as **4500 words**,
while LIWC-22's internal dictionary contains **12000 words**"* `[SLR:L341–344]` (p. 11); LIWC-22 adds
*"narrative arc, word frequency and word clouds, and a dictionary workbench"* `[SLR:L345–348]`; each
version has *"a larger dictionary and a more extensive set of interpretable dimensions"*
`[SLR:L340–342]`; and it points readers to the per-version manuals
(`https://www.liwc.app/help/psychometrics-manuals`) `[SLR:L348–350]`.

It also notes that limitations were measured on *"some **older versions** of LIWC"* (the 66% figure)
and that *"LIWC's developers have been extending its dictionaries on each new release"*
`[SLR:L1446–1452]` (p. 45).

**But: the SLR spans studies from 2007 to 2024** `[SLR:L622–648]` (p. 20) — i.e. LIWC2001, 2007, 2015
and 22 all in one synthesis — **and never once states that scores or findings from different versions
may not be comparable.** Its Table 1 explicitly restricts itself to *"categories directly mentioned in
our selected studies that are still available in the 2022 version"* `[SLR:L227–228]`, silently dropping
categories that studies actually used (e.g. Relativity, Inclusive, Inhibition, Optimism appear in
Table 5 but not Table 1). **This is a comparability hazard the review creates and does not flag.**
Verdict: **the SLR makes no explicit statement about version differences affecting comparability of
results across studies.** That is a negative finding.

### 7.2 The LIWC-22 manual DOES make the statement, forcefully **[CORPUS]**
> *"Virtually every aspect of LIWC-22 has undergone **moderate-to-large changes** and updates from
> previous versions. Certainly, the current iteration of LIWC has been updated to a far greater extent
> than any previous version."* `[LIWC22:L792–794]`

> *"This means that **many of the dictionaries in previous LIWC versions may have the same name, but the
> words making up the dictionaries have been altered**"* `[LIWC22:L233–235]`

> *"For users of LIWC2015, a new edition of LIWC that uses a different dictionary can be an **unsettling
> experience**. Most of the older dictionaries have been slightly changed, some have been substantially
> reworked (e.g., social words, cognitive process words), and several others have been removed or
> added."* `[LIWC22:L984–987]`

> *"To get a sense of how much a dictionary has changed from the LIWC2015 to the LIWC-22 versions, look
> at the "LIWC-22/2015 Correlation" column. **The lower the correlation, the more change across the two
> versions.**"* `[LIWC22:L992–994]`

### 7.3 The magnitudes — Table 4, LIWC-22 vs LIWC2015 on the same 15,000 texts `[LIWC22:L998–1129]`

**Effectively identical (r ≥ .98):** WC 1.00, WPS 1.00, BigWords 1.00, pronoun/ppron/i/we/you/shehe/they
1.00, article 1.00, number 1.00, prep 1.00, female 1.00, male .99, auxverb .99, verb .99, negate .99,
Analytic .99, ipron .98, swear .98, assent .98, focuspast .98, and all punctuation 1.00.

**Materially changed — these break cross-version comparison:**

| Variable | LIWC-22 mean (SD) | LIWC2015 mean (SD) | r |
|---|---|---|---|
| **reward** | 0.2 (0.3) | 1.5 (1.0) | **0.29** |
| **certitude** (was `certainty`) | 0.6 (0.6) | 1.5 (0.8) | **0.33** |
| **emo_sad** (was `sad`) | 0.1 (0.2) | 0.4 (0.4) | **0.48** |
| **emo_anger** (was `anger`) | 0.1 (0.2) | 0.6 (0.7) | **0.51** |
| **Perception** | 9.3 (2.9) | 2.5 (1.4) | **0.53** |
| **quantity** | 4.0 (1.7) | 2.0 (0.9) | **0.56** |
| **risk** | 0.2 (0.3) | 0.5 (0.5) | **0.63** |
| **auditory** (was `hear`) | 0.3 (0.4) | 0.7 (0.7) | 0.65 |
| **allnone** | 1.3 (0.9) | (from `certainty`) | 0.65 |
| **friend** | 0.2 (0.3) | 0.4 (0.4) | 0.67 |
| **emo_neg** | 0.7 (0.6) | — | 0.68 |
| **illness** | 0.2 (0.4) | (from `health`) | 0.69 |
| **emo_anx** (was `anx`) | 0.1 (0.2) | 0.3 (0.3) | 0.69 |
| **power** | 1.3 (1.3) | 2.5 (1.4) | 0.71 |
| **adj** | 6.0 (1.7) | 4.5 (1.5) | 0.74 |
| **emo_pos** | 1.1 (1.2) | — | 0.74 |
| **emotion** | 1.9 (1.5) | — | 0.75 |
| **sexual** | 0.1 (0.3) | 0.2 (0.3) | 0.76 |
| **space** | 6.0 (2.0) | 6.8 (2.1) | 0.78 |
| **motion** | 1.7 (0.9) | 2.1 (1.0) | 0.79 |
| **Drives** | 4.4 (2.3) | 7.5 (2.5) | 0.79 |
| **discrep** | 1.7 (1.0) | 1.6 (0.9) | 0.82 |
| **Tone** (summary) | 48.2 (26.4) | 55.9 (28.3) | **0.84** |
| **leisure** | 0.6 (0.8) | 1.2 (1.1) | 0.84 |
| **tone_neg** (was `negemo`) | 1.5 (1.1) | 1.8 (1.2) | 0.84 |
| **focusfuture** | 1.5 (1.1) | 1.4 (0.9) | 0.86 |
| **tone_pos** (was `posemo`) | 3.5 (2.2) | 3.7 (2.1) | 0.86 |
| **Affect** | 5.4 (2.6) | 5.6 (2.4) | 0.87 |
| **Clout** (summary) | 49.6 (28.4) | 62.5 (22.1) | **0.95** |
| **Authentic** (summary) | 50.0 (28.0) | 42.7 (26.9) | **0.94** |

Worst cases in words: **`reward` r=.29 with the mean dropping 1.5→0.2 (a 7.5× shrink)**;
**`certitude` r=.33, mean 1.5→0.6**; **`Perception` r=.53 with the mean *rising* 2.5→9.3 (3.7×)**;
**`emo_anger` r=.51, mean 0.6→0.1 (6× shrink)**. And the summary variables all shifted: Clout mean
62.5→49.6, Tone 55.9→48.2, Authentic 42.7→50.0, Analytic 59.5→49.6.

### 7.4 Why they changed — semantic, not cosmetic **[CORPUS]**
- **`certainty` was split in two.** *"the LIWC2015 variable "certainty" proved to be measuring two
  overlapping constructs, all-or-none thinking (or "allnone") and a form of grandiose talking, which we
  now call "certitude""* `[LIWC22:L1133–1135]`; theoretical basis: Al-Mosaiwi & Johnstone 2018 on
  absolutist language and depression `[LIWC22:L817–824]`. `certitude` now *"appears to reflect a degree
  of bravado, boasting of certainty that often reveals an insecurity"* `[LIWC22:L826–830]`.
  **So a 2015 "certainty" finding and a 2022 "certitude" finding are about different constructs with
  similar names.**
- **Emotion vs sentiment were separated.** *"traditionally, we have not distinguished between the
  constructs of "emotion words" and "sentiment.""* `[LIWC22:L844–845]`. Now `tone_pos`/`tone_neg` =
  sentiment (includes associated words like *birthday, beautiful, kill, funeral*)
  `[LIWC22:L847–853]`, while `emotion`/`emo_*` are *"restricted to true emotion labels"* and
  *"consequently, the LIWC-22 emotion words are much more "pure" and have **lower base rates** than
  previous LIWC editions"* `[LIWC22:L855–860]`. Explicitly: *"the old anxiety, anger, and sadness
  dimensions were sentiment-based and **no longer exist**"* `[LIWC22:L1140]`.
- **Swear words were re-parented on empirical grounds.** *"In the 1990s, swear words were overwhelmingly
  used to express anger. They now are as likely or, particularly in informal contexts, more likely to
  reflect positive sentiment."* Now only under `affect`/`tone`, not pos/neg `[LIWC22:L862–867]`.
  **A language-change-over-time effect baked into the dictionary.**
- **`social` was rebuilt.** *"the old social dimension was based primarily on social referents"*
  `[LIWC22:L1143–1145]`; LIWC-22 adds `socbehav`, `prosocial`, `polite`, `conflict`, `moral`, `comm`.
- **`health` split into health/illness/wellness/mental/substances** `[LIWC22:L912–923, L1146–1148]`.
- **Categories deleted outright:** *"Comparison words (greater, best, after)"*, *"Interrogatives (who,
  what, where)"*, *"Relativity (sum of time, space, motion words)"*, and *"Certain low base-rate
  punctuation (colons, semicolons, dashes, quotation marks, parentheses)"* — removed *"due to their
  consistently low base rates, low internal reliability, or their infrequent use"* `[LIWC22:L968–978]`.
  **`Relativity` and `Inclusive` are exactly what [S1]/[S39] built their Stack Overflow deletion models
  on** `[SLR:L874–877]` — those studies are **not reproducible on LIWC-22 at all.**
- **Whole new blocks added:** Culture (politic/ethnicity/tech), States (need/want/acquire/lack/
  fulfill/fatigue), Motives (+curiosity, +**allure**), Cognition supercategory, memory, determiners
  `[LIWC22:L806–964]`.
- **`BigWords` ≥7 letters (LIWC-22) vs `Sixltr` ≥6 letters (LIWC2001)** — `[LIWC22:L445]` vs
  `[LIWC2001:L752]`. Same idea, different threshold, r reported as 1.00 vs 2015 (which also used 7).

### 7.5 The mitigation LIWC ships **[CORPUS]**
> *"Note that the LIWC-22 application comes with the original internal dictionaries for both LIWC2001,
> LIWC2007, and LIWC2015 for those who want to rely on older versions of the dictionary **as well as to
> compare LIWC-22 analyses with those provided by older versions** of the software."* `[LIWC22:L980–983]`

So exact cross-version comparison is possible **only if you own LIWC-22 and deliberately re-run the old
dictionary.** Otherwise cross-version numbers are not comparable for the ~30 variables in §7.3.

Also relevant: the summary variables *"have been adjusted against **new norms** but are conceptually
consistent with the scores calculated in LIWC2015"* `[LIWC22:L310–311]` — the percentile reference
population changed, which is why Clout's mean moved 13 points on identical text.

### 7.6 Empirical counterpoint, and its narrow scope **[EXT]**
Calefato & Lanubile's internal test found LIWC**2007** vs LIWC**2015** derived Big-Five scores
correlated **.92–.97** (§5.3). Two caveats: (a) that's 2007↔2015, **not** 2015↔22, which is where the
large changes are; (b) it's on *aggregated derived indices*, which average over many categories and
therefore hide per-category divergence. **Not evidence that versions are interchangeable.**


---

## 8. MANDATORY CONSTRAINTS FOR A BRAND VOICE TOOL

Each constraint is testable, and cites the finding it derives from. **Tier A** = correctness-critical
(shipping without it produces defensibly wrong output). **Tier B** = credibility-critical.
Where a threshold is a judgement call rather than a sourced number, it says so explicitly.

### Tier A — correctness-critical

**C-1. Refuse to emit any category score for texts below 100 words; mark it missing, never zero.**
- *Because:* every published LIWC reliability figure (α, KR-20, means, SDs) was estimated on texts of
  **100–10,000 words** — the Test Kitchen eligibility floor `[LIWC22:L350, L1492, L1543–1545]`. Below
  100 words there is no published warrant. LIWC-22 itself withholds summary measures on short text
  rather than emit a bad number: *"LIWC-22 considers this data as missing rather than providing an
  inaccurate score"* (https://www.liwc.app/help/liwc).
- *Also because:* at 100 words the measurement grid is 1.0 pp, versus an `emo_anger` population mean
  of 0.13% (SD 0.23) `[LIWC22:L704]` — one matched word jumps the text ~4 SD. **[INFERENCE, arithmetic]**
- *Test:* feed a 99-word and a 101-word doc; assert `null`/`insufficient_text` vs a value. Assert a
  0-match category on a short doc returns `null`, not `0.0`.
- *Honesty:* **100 is LIWC's corpus floor, not a published reliability threshold.** No authoritative
  minimum exists (§T-12). A stricter floor of 600–1,200 words has precedent from a *different* tool
  (IBM PI, via arXiv:2110.05035v2 §4.3). Pick one, document which, don't cite a source that doesn't
  say it.

**C-2. Refuse to report low-base-rate categories at any length below a per-category floor derived from
that category's own mean and SD.**
- *Because:* base rates differ by two orders of magnitude across categories `[LIWC22:L649–780]` —
  `cogproc` ~10.5% but `mental` 0.04%, `memory` 0.09%, `emo_sad` 0.13%. A single length threshold is
  wrong for both. **[INFERENCE]**
- *Test:* for each category, assert `min_words >= 1 / (published_mean_fraction)` (i.e. enough words that
  one match is ≤ the population mean). `mental` at 0.04% ⇒ ~2,500 words. Assert the tool refuses
  `mental` on a 500-word doc.

**C-3. Never report a category whose KR-20 is below 0.70 without a reliability flag; never gate on
Cronbach's α.**
- *Because:* *"the traditional Cronbach's α method … tends to sorely underestimate reliability in
  language categories"* and *"we recommend that readers focus primarily on the Kuder–Richardson Formula
  20 (KR-20) values"* `[LIWC22:L425–428, L572–573]`. `article` has α=.14 but is obviously coherent
  `[TP2010:L224–228]`; `det` has α=**−0.19** but KR-20=.95 `[LIWC22:L457]`.
- *Test:* ship the published KR-20 table (§T-20) as data. Assert `wellness` (.57), `filler` (.61),
  `article` (.61), `mental` (.63), `fatigue` (.63), `memory` (.64), `lack` (.65) are all flagged.
  Assert no code path uses α as a gate.

**C-4. Never report a "finding" from an uncorrected scan of the full variable set. Pre-declare the
category set per analysis, and correct for multiplicity accounting for the category hierarchy.**
- *Because:* ~120 variables `[LIWC22:L432–573]`, nested by construction (`cried` is in 10 categories
  simultaneously `[LIWC22:L206–208]`; sadness ⊂ emo_neg ⊂ emotion ⊂ tone_neg ⊂ affect
  `[LIWC22:L210–211]`) and empirically intercorrelated at r=.29–.40, all p<.001 `[TP2010:L396–402]`.
  **No study in the 43-paper review is reported as correcting, and the SLR never raises it** (§T-17).
  Meanwhile the SLR *encourages* scanning more categories `[SLR:L1548–1564]` (§T-25).
- *Test:* the analysis API must require an explicit `categories=[...]` list; a "scan everything" mode
  must return adjusted p-values (or effect sizes + CIs only) and must be labelled exploratory. Assert
  that on random noise input, the number of reported "significant" findings is ≈0, not ≈6.

**C-5. Never compare brands across different channels/registers. Stratify by channel, always.**
- *Because:* register effects dwarf any plausible brand effect. Same tool, four registers: Analytic
  **11.03 (conversations) → 87.62 (NYT)**, `i` 0.67→6.27 (9.4×), `assent` 0.03→3.21 (107×), `swear`
  0.02→1.08 (54×) `[LIWC22:L649–780]`. *"every corpus in Table 3 has its own unique linguistic
  fingerprint … particularly apparent when looking at the four summary variables and function word
  categories"* `[LIWC22:L632–636]`. LIWC2001 replicates: ANOVAs significant across four registers for
  *"all but one"* of the categories (religion) `[LIWC2001:L699–704]`.
- *Contrast:* the SLR pools Jazz comments, GitHub issues/PRs/reviews, Jira, Stack Overflow, forums,
  mailing lists, app reviews, IRC and microblogs and calls the diversity a *"flexibility"* strength
  `[SLR:L1026–1068, L1127–1128]` — never raising baseline incomparability. **Do not copy that.**
- *Test:* every score record carries a `channel` field; the comparison API rejects mixed-channel
  comparisons with an explicit error. Assert brand A's press releases cannot be compared to brand B's
  social posts.

**C-6. Report `Dic` (dictionary coverage %) with every result, and hard-block below 65%.**
- *Because:* SE text scored *"around 66%"* vs 80–90% for general text `[SLR:L1447]` vs
  `[LIWC22:L618–619]`, and *"LIWC's output is as good as its dictionaries and therefore, if the
  dictionary misses many of the words present in the text, the reliability of LIWC's output can be
  severely questioned"* `[SLR:L1444–1446]`. LIWC's own corpus used **Dic ≥ 65** as an eligibility gate
  `[LIWC22:L1544–1546]`. Non-standard orthography reproduces the signature exactly: Huckraw
  Dic=66.97 → cleaned 75.12 `[LIWC2001:L489–500]`.
- *Test:* assert output always contains `dic`. Feed a doc padded with SKUs/camelCase/hashtags/emoji;
  assert `dic` drops and the result is blocked or flagged. **65 is sourced** — cite `[LIWC22:L1544–1546]`.

**C-7. Never rank brands on Analytic, Clout, Authentic or Tone — and never present them as measurements
of the text.**
- *Because:* they are the **only non-transparent outputs**, said so twice: *"the precise calculations
  leading to the values assigned to these categories remain unknown"* `[SLR:L234–236]`; *"The summary
  variables are the only non-transparent dimensions in the LIWC-22 output"* `[LIWC22:L309–310]`.
- *And because they are percentile ranks against an unavailable norm corpus:* *"measures are calculated,
  then converted to percentiles based on standardized scores from large comparison corpora"*
  `[LIWC22:L308–309]`; that corpus *"cannot be made publicly available"* `[LIWC22:L358–360, L1483–1488]`.
  A brand's Clout of 60 means "60th percentile of Pennebaker-lab norms", **not** "60% confident".
- *And because the norms moved between versions on identical text:* Clout mean 62.5→49.6, Tone
  55.9→48.2, Analytic 59.5→49.6, Authentic 42.7→50.0 `[LIWC22:L1005–1008]`.
- *And because* the review's own case for preferring LIWC over LLMs is transparency
  `[SLR:L1568–1581]` — leaning on that argument while shipping black-box summary variables is
  self-contradictory. **[INFERENCE]**
- *Test:* assert summary variables are absent from any leaderboard/ranking endpoint; assert their UI
  label reads "percentile vs general-English norms", not a unit.

**C-8. Pin the dictionary version in every stored record; refuse to compare or trend across versions
for the ~30 variables known to have changed.**
- *Because:* *"many of the dictionaries in previous LIWC versions may have the same name, but the words
  making up the dictionaries have been altered"* `[LIWC22:L233–235]`, and Table 4 quantifies it:
  `reward` r=**0.29** (mean 1.5→0.2), `certitude` r=**0.33** (1.5→0.6), `emo_sad` r=**0.48**,
  `emo_anger` r=**0.51** (0.6→0.1), `Perception` r=**0.53** (2.5→9.3), `quantity` r=**0.56**,
  `risk` r=**0.63**, Tone r=0.84 `[LIWC22:L998–1129]`.
- *And because constructs were redefined, not just re-worded:* `certainty` split into
  `allnone`+`certitude` `[LIWC22:L1133–1135]`; emotion vs sentiment separated so *"the old anxiety,
  anger, and sadness dimensions … no longer exist"* `[LIWC22:L1140]`; swear words re-parented because
  *"In the 1990s, swear words were overwhelmingly used to express anger. They now are … more likely to
  reflect positive sentiment"* `[LIWC22:L862–867]`; `Relativity`, `Inclusive`, `Comparison`,
  `Interrogatives` **deleted** `[LIWC22:L968–978]` — which are exactly what [S1]/[S39] modelled on
  `[SLR:L874–877]`.
- *And because the SLR does the wrong thing here:* it synthesises 2007→2024 studies across four LIWC
  generations `[SLR:L622–648]` and **never warns that results may not be comparable** (§7.1).
- *Test:* schema requires `dictionary_version`. Assert a trend query spanning two versions errors (or
  re-runs the older dictionary — LIWC-22 ships 2001/2007/2015 dictionaries for exactly this
  `[LIWC22:L980–983]`). Assert `reward`, `certitude`, `emo_*`, `Perception`, `quantity`, `risk` are on
  the no-cross-version list.

**C-9. Triangulate with ≥2 independent lexicons; if they disagree beyond a declared threshold, report
"indeterminate" rather than a number.**
- *Because:* out-of-domain, tools *"neither agree with self-reported ratings nor with each other"*
  (arXiv:2110.05035v2, Phase-1 summary). Concretely: inter-tool Pearson r **≈.05–.34, "most … equal to
  .10 or smaller, and several are negative"**, vs ≈.40–.60 in-domain in prior work. GS–LIWC extraversion
  r = **−0.325** — anti-correlated with the questionnaire.
- *And because the SLR leaves this unresolved:* [S19] says LIWC and IBM PI agree, [S8] says they don't
  `[SLR:L980–984]`, and the review neither quantifies nor adjudicates.
- *Independence caveat, mandatory:* Personality Recognizer *"uses the LIWC dictionary to build the
  prediction model and, therefore, the two tools share some linguistic features"* (ibid.) — so
  LIWC↔PersonalityRecognizer agreement is **not** independent evidence. NRC EmoLex is genuinely
  independent `[SLR:L2477–2478]`; VADER is `[SLR:L1322–1324]`.
- *Test:* assert the pipeline refuses to designate two lexicons as "independent" if one is derived from
  the other. Assert a disagreement above threshold yields `indeterminate`.
- *Honesty:* **no source prescribes a disagreement threshold** (§R-6). We must set and document it.

**C-10. Never stopword-filter, lemmatise or stem input. Strip only: URLs, emails, HTML/code, boilerplate,
signatures, quoted replies, character-runs >5, timestamps, bot/autogenerated text.**
- *Because* the strip-list is exactly what LIWC's own authors do `[LIWC22:L1556–1559, L1546–1548,
  L1614–1615, L1665]` — and they do **not** remove stopwords, lemmatise, or stem.
- *Because stopword removal destroys the signal:* function words are ~0.05% of vocabulary but ~**55% of
  all words used**, and *"style words are much more closely linked to measures of people's social and
  psychological worlds"* `[TP2010:L258–265]`. NLTK's stopword list ≈ the function-word inventory, i.e.
  the substrate of `function`, `pronoun`, `ppron`, `i`, `we`, `you`, `article`, `prep`, `auxverb`,
  `conj`, `negate`, `ipron`, `det`, plus Analytic and Clout. Removing them also changes every
  percentage's denominator. **[INFERENCE]** — and note that [S8] *did* stopword-filter before LIWC
  (arXiv:2110.05035v2 §4.3) and reported LIWC's worst error of four tools (openness MAE 2.643 on a 1–5
  scale). Causation **UNVERIFIED**, but the mechanism is clear.
- *Because lemmatising is redundant and harmful:* LIWC matches stems natively (`hungr*` → hungry,
  hungrier, hungriest `[LIWC22:L212–215]`) and multiword phrases (`negate` = 8 keywords across **247
  entries** like *"wasn't happy"* `[LIWC22:L570–571]`). Lemmatising breaks phrase matching.
- *Test:* golden-file test — same doc with and without stopword removal; assert `function` and `i`
  change materially, and assert the production pipeline contains no stopword/lemma step.

**C-11. Preprocessing must be versioned, logged per record, and covered by a sensitivity test. Never
strip periods from abbreviations.**
- *Because specific normalisations silently change psychological variables:* **`U.S.` → `US` becomes
  "US (1st person plural pronoun)"** `[LIWC2001:L346–348]` — a period-strip inflates `we`.
  **`a.m.` → `am` becomes an auxiliary verb** `[LIWC2001:L350–351]`. Abbreviations left with periods
  *"will be counted as multiple sentences"*, corrupting words-per-sentence `[LIWC2001:L343–345]`.
  Hyphens: `this-or-that` fails to match; `store-I` reads as one word `[LIWC2001:L352–361]`.
- *Because the measured sensitivity is not uniformly small:* Huckraw vs Huckcln — `Dic` **+8.15 points**
  (66.97→75.12) and WC −7.8%, while pronouns/WPS moved <1.1 `[LIWC2001:L489–500]`. The manual's *"not
  as much as you might think"* `[LIWC2001:L461]` holds for style variables and **fails for `Dic`** —
  the very variable C-6 gates on. **[INFERENCE]**
- *Because the right preprocessing is version-dependent:* LIWC-22 handles netspeak natively (`b4` →
  preposition, `:)` → positive tone `[LIWC22:L222–228]`), so LIWC2001-era hand-normalisation is now
  partly wrong; and LIWC-22 counts punctuation as variables `[LIWC22:L774–780]` where LIWC2001
  *"ignores all other punctuation"* `[LIWC2001:L362–365]`.
- *Test:* CI test asserting `Dic` shift between raw and normalised fixtures stays within a declared
  tolerance; assert `pipeline_version` on every record; assert `U.S.`/`a.m.`/`Dr.` survive intact.

**C-12. Treat the input as adversarial. Do not reuse the review's "organic language" exemption.**
- *Because* the SLR explicitly waives gaming: *"authors might intentionally manipulate their language …
  However, this is largely irrelevant in SE contexts, where communications … are organic and not written
  with the expectation of being psycholinguistically analyzed. As such, we do not consider this a
  meaningful limitation"* `[SLR:L1410–1415]`.
- *And because brand copy is the exact inverse:* it is written to be measured, A/B-tested, guideline-
  constrained, and increasingly LLM-generated. **[INFERENCE — this is the sharpest domain mismatch in
  the whole report.]** The SLR itself shows LLM text is linguistically distinguishable —
  *"LLM-generated content tends to be more formal, analytic, and positive in language"* [S43]
  `[SLR:L1611–1614]` — so an LLM-drafted brand will score differently for reasons unrelated to brand
  voice.
- *Test:* an adversarial fixture set (keyword-stuffed for `allure`, `prosocial`, `polite`) with an
  assertion that scores are flagged or capped, plus a documented gaming-resistance review per metric.

**C-13. Decide, document and test the aggregation level; never mix aggregate-then-score with
score-then-average in one comparison.**
- *Because* the SLR never discusses it while its studies silently mix levels — 4 committers ([S25]),
  developer groups ([S24]), 3 countries ([S10]), thousands of documents (app-review studies) (§T-16).
- *Because LIWC's own corpus made the choice deliberately:* *"each text from the Blog or Email corpus
  included multiple blog entries or emails from the same person"* `[LIWC22:L356–358]`; Reddit
  *"aggregated by user"* `[LIWC22:L1628–1630]`; and LIWC2001 warns that co-located samples are analysed
  *"as a single writing sample"* `[LIWC2001:L302–306]`.
- *Because the two are not mathematically equal:* percentages are ratios, so mean-of-ratios ≠
  ratio-of-sums unless documents are equal length. With a 12-word tagline and a 3,000-word whitepaper,
  per-document averaging gives the tagline 250× the per-word weight. **[INFERENCE]**
- *Honesty:* the only empirical datapoint says the difference is *"negligible"* — but that is one tool
  (TwitPersonality), one corpus, no numbers (arXiv:2110.05035v2 §4.1.4). **For LIWC on brand copy it is
  UNKNOWN and must be measured.**
- *Test:* compute both for a corpus with high length variance; assert the documented delta; assert the
  API records `aggregation_level` and rejects mixed comparisons.

### Tier B — credibility-critical

**C-14. Always report a confidence interval or an explicit uncertainty band; never a bare point score.**
- *Because* the validity ceiling is low and published: LIWC↔self-report r = **.05–.40, averaging ~.15–.20**;
  LIWC↔judges **.15–.30** `[LIWC22:L590–597]` — ~2–4% of variance. And *"One should not necessarily
  expect self-report questionnaires and LIWC scores of the same constructs to correlate strongly or, in
  some cases, even at all"* `[LIWC22:L606–609]`.
- *Because* human ground truth is itself unreliable: *"even with in-depth training, judges do not agree
  with each other in rating most dimensions"* `[TP2010:L131–133]`, and LIWC↔judge agreement is *"a range
  similar to the correlation between people's self-reported and judges' ratings"* `[LIWC22:L593–595]`.
- *Test:* assert every numeric output ships with an interval; assert no UI surface renders a score
  without it.

**C-15. Prefer style/function-word metrics over content-category metrics for anything called "voice";
never compare content categories across industries.**
- *Because* content vs style have different psychometrics and style carries the social/psychological
  signal `[TP2010:L247–271]` (§T-19); function words are also domain-robust (immune to T-1: `the`, `we`,
  `you` are never jargon).
- *Because content categories are topic-confounded:* base rates depend on subject matter
  `[LIWC22:L620–625]`, and a fintech scores `money`, a health brand `health`, a games brand `leisure`
  because of what they sell. **[INFERENCE]**
- *Precedent:* the review's own language-style-matching study [S24] uses 12 categories that are almost
  all function words / summary variables `[SLR:L827–830]` — the nearest thing to a voice-similarity
  metric in the literature.
- *Caveat:* function words are also where register fingerprints are strongest `[LIWC22:L636]`, so C-15
  requires C-5.
- *Test:* assert cross-industry comparison endpoints expose only style metrics; content categories
  require same-industry (or are reported as topic descriptors, not voice).

**C-16. Validate against human judgement on brand copy before shipping any construct, and publish the
agreement figure.**
- *Because* this is the review's #1 recommendation: *"it is imperative to replicate studies exploring
  the correlations between LIWC's output and psychological concepts using software engineering text"*
  `[SLR:L1464–1472]`.
- *Because the counterfactual is documented:* **26 of 43 papers did no evaluation at all**
  `[SLR:L1276–1292]`; 16 evaluated only the downstream model, not LIWC `[SLR:L1302–1321]`;
  *"no significant effort has been made to evaluate LIWC directly within software engineering"*
  `[SLR:L1341–1343]`. And when someone finally did check out-of-domain, performance was *"far from
  acceptable"* (arXiv:2110.05035v2).
- *Bar to meet:* expert assessment or established ground truth `[SLR:L1270–1273]`; psychological
  constructs need instruments, not intuition `[SLR:L1337–1341]`; and a labelled-subset accuracy figure
  is the reportable form — cf. [S38]'s *"96% on a manually labeled subset of 400 data points"*
  `[SLR:L1317–1319]`.
- *Test:* a gate in the release checklist: no construct ships without (a) an n≥400 human-labelled
  subset of brand copy, (b) a published agreement statistic, (c) a stated instrument for anything
  psychological.

**C-17. Audit every reported category with keywords-in-context before it ships, and re-audit on
dictionary change.**
- *Because* mis-categorisation is silent and undetectable from scores alone: *"the term "cookie," appears
  in the food category of the LIWC-22 dictionary. However, in the context of software development,
  "cookie" typically refers to a type of data"* `[SLR:L1456–1463]`; also `bug`, `kill`.
- *Because* LIWC's authors prescribe the fix: *"the best way to do this is to look at how words are being
  used in their broader context; this approach is often referred to as "keywords in context""*
  `[LIWC22:L180–186]`.
- *Brand-copy analogues to check first:* `cookie` (food), `kill` (conflict/death `[LIWC22:L497,538]`),
  `Apple`/`Orange`/`Amazon`/`Shell`/`Visa` (food/nature/ethnicity), `like`/`share`/`follow` (social),
  `free` (money vs adjective), `sale`, `native`, `cloud`, `plus`.
- *Test:* for each shipped category, sample ≥50 matched tokens with ±5 words context; require a human
  sign-off record; make the audit a fixture that re-runs on dictionary/version bump.

**C-18. Use correlational language only. Ban causal verbs in output copy.**
- *Because* the direction of effect is openly unresolved by LIWC's own authors: *"do people who use a
  high rate of "affiliation" words actually feel a high need for affiliation? Are they already
  well-connected with other people, or are they experiencing a high need due to a lack of meaningful
  social connections?"* `[LIWC22:L580–586]`; and *"may underlie causal processes"* `[TP2010:L587–589]`.
- *Because the literature models the bad habit:* *"increasing use of causal and insight words **led to**
  greater health improvements"* `[TP2010:L552–553]` and similar (§T-18) — from a correlational reanalysis.
- *Test:* a lint rule over user-facing strings and generated narrative banning "leads to", "causes",
  "drives", "results in", "because of" between a metric and an outcome. Assert LLM-generated summaries
  pass it.

**C-19. Never reduce a brand to a single summary score or leaderboard position.**
- *Because* the only non-transparent variables are precisely the composite ones (C-7), their norms are
  unavailable `[LIWC22:L358–360]`, they shifted across versions `[LIWC22:L1005–1008]`, and register
  moves Analytic by ~76 points `[LIWC22:L655]` — larger than any brand effect.
- *Because* the review's own warning about derived indices applies: LIWC→Big-Five formulae were built on
  *"general rather than domain-specific text"* `[SLR:L774–778]`, and when applied out of domain the
  derived scores were anti-correlated with ground truth (GS–LIWC extraversion r=−0.325,
  arXiv:2110.05035v2 Table 5).
- *And because a composite index hides degenerate components:* TwitPersonality emitted a **constant**
  for neuroticism, so *"correlation coefficients could not be calculated"* (ibid.) — a confident number
  with zero information.
- *Test:* assert no endpoint returns a scalar `brand_voice_score`; assert per-category vectors with
  reliability flags and CIs. Add a degeneracy check: assert variance>0 and flag any metric whose SD
  across the corpus is below a declared floor.

**C-20. Record and expose full provenance for every score: dictionary version, exact category list,
preprocessing version, channel, aggregation level, word count, `Dic`.**
- *Because* six of the 43 reviewed studies report *"Categories Not Specified"* `[SLR:L788–895]` and
  others cite only *"categories correlated with personality traits in [60]"* — making them
  irreproducible (§T-9). **[INFERENCE]**
- *Because* every one of C-1, C-5, C-6, C-8, C-11, C-13 is unenforceable without these fields.
- *Test:* schema test asserting all seven fields are non-null on every persisted score; assert a score
  missing any of them cannot be served.

**C-21. Never claim multilingual parity. If non-English is in scope, machine-translate to English and
label it.**
- *Because* *"LIWC2015 includes a German dictionary as its sole non-English option"* and other
  translations are volunteer-made `[SLR:L1394–1404]`; *"Translating LIWC into another language sounds
  deceptively simple. It's not"* … *"often requires a team of full-time researchers working exclusively
  for a year or more"* `[LIWC22:L1175–1179]`; and the vendor's recommendation is *"translating your text
  samples into English and then running the English LIWC on them"* `[LIWC22:L1180–1182]`.
- *Because all 14 listed translations are LIWC2001/2007/2015-based — none LIWC-22* `[LIWC22:L1171–1172]`:
  multilingual and current-dictionary are mutually exclusive today.
- *Because* restricted vocabulary from non-native authors already biases output `[SLR:L1406–1409]`,
  which is the normal case for global brand copy.
- *Test:* assert every score carries `source_language` and `translated: bool`; assert cross-language
  comparisons are blocked or explicitly caveated.

**C-22. State the ethical posture and support opt-out; never infer individuals' psychology from brand
copy.**
- *Because* *"the use of automated psycholinguistic tools can raise important questions around privacy,
  consent, and the interpretation of psychological inferences"* `[SLR:L1473–1482]`, and such concerns are
  *"rarely addressed"* `[SLR:L1768–1770]`.
- *Because* brand copy has named human authors; a "brand voice" score is trivially re-attributable to a
  copywriter. **[INFERENCE]**
- *Test:* assert the tool refuses author-level psychological inference; assert a documented data-retention
  and opt-out path.

**C-23. Do not rely on corpus size to cancel domain bias.**
- *Because* the SLR endorses exactly this — *"the sheer abundance of the data can compensate, to a certain
  extent, for some of the LIWC's shortcomings"* `[SLR:L1418–1421]` — and it is wrong for the biases at
  issue. `cookie`→food is systematic and directional; volume shrinks the CI around a biased estimate,
  producing confident wrongness. **[INFERENCE — my judgement, explicitly against the source.]**
- *Test:* a fixture with a known injected bias (a domain term mapped to the wrong category); assert the
  bias magnitude does **not** decrease as corpus size grows, and assert this is documented in the
  methodology page.

### 8.1 Constraint → source-strength map

| Constraint | Rests on | Strength |
|---|---|---|
| C-1, C-2 | LIWC-22 manual corpus floor + arithmetic | thresholds are **inferred**, floor is sourced |
| C-3 | LIWC-22 manual, explicit recommendation | **strong, directly stated** |
| C-4 | Absence in SLR + LIWC-22 structure + TP2010 correlations | **inference from strong evidence** |
| C-5 | LIWC-22 Table 3 + LIWC2001 ANOVAs | **strong, quantified** |
| C-6 | SLR 66% + LIWC-22 80–90% + Dic≥65 gate | **strong, quantified** |
| C-7 | SLR + LIWC-22, both explicit | **strong, directly stated twice** |
| C-8 | LIWC-22 Table 4 + change notes | **strong, quantified** |
| C-9 | Calefato & Lanubile (external) | **strong, quantified**; threshold is ours |
| C-10 | TP2010 style-word evidence + LIWC cleaning practice | **strong**; the [S8]-caused-error link is UNVERIFIED |
| C-11 | LIWC2001 rules + Huck fixture | **strong, quantified** |
| C-12 | SLR's own exemption, inverted | **inference**, but the mismatch is explicit |
| C-13 | Absence in SLR + ratio arithmetic | **inference**; magnitude UNKNOWN |
| C-14 | LIWC-22 validity correlations | **strong, quantified** |
| C-15 | TP2010 content/style + topic confound | **strong** for the distinction; industry claim is inference |
| C-16 | SLR RQ4 + its explicit recommendation | **strong, directly stated** |
| C-17 | SLR `cookie` example + LIWC-22 Contextualizer | **strong, directly stated** |
| C-18 | LIWC-22 causal-ambiguity paragraph | **strong, directly stated** |
| C-19 | C-7 + SLR derived-index warning + Calefato | **strong** |
| C-20 | SLR reporting gaps | **inference**, obvious |
| C-21 | SLR + LIWC-22 translation warning | **strong, directly stated** |
| C-22 | SLR ethics passages | **strong, directly stated** |
| C-23 | Contradicts the SLR | **my judgement, flagged as such** |

---

## 9. OPEN QUESTIONS / UNVERIFIED

1. **No authoritative minimum word count exists** for LIWC category stability. LIWC's corpus floor is
   100 words `[LIWC22:L350]`; the vendor help page gives no number
   (https://www.liwc.app/help/liwc); IBM PI's 600–1,200 is a *different tool*. **UNKNOWN.**
2. **[S19] Van Mil et al. (2021)'s agreement statistics** — the study claiming LIWC and IBM PI *agree*
   `[SLR:L980–984]` — **not retrieved.** The [S19]/[S8] contradiction is resolved only from [S8]'s side.
3. **[S9]'s LIWC-vs-VADER magnitudes** — *"perform comparably"* with no numbers `[SLR:L1323–1324]`.
   **UNKNOWN.**
4. **The LSM (language style matching) formula** used by [S24] on 12 LIWC categories — **not in the SLR.**
   This is the most directly reusable brand-voice-consistency method and I could not obtain its
   definition.
5. **LIWC-22 vs LIWC2015 correlations for the *summary* variables on brand-like text** — Table 4's
   figures are on the Test Kitchen (no marketing corpus).
6. **Whether aggregate-then-score ≡ score-then-average for LIWC** on length-heterogeneous brand copy.
   One "negligible" datapoint exists for a different tool. **UNKNOWN, must be measured.**
7. **Whether [S8]'s stopword removal caused LIWC's poor showing** (openness MAE 2.643). Mechanism is
   clear; the paper does not test it. **UNVERIFIED.**
8. **LIWC-22 licensing/pricing** — not investigated here; the corpus states only that translated
   dictionaries are *"accessible to paid users"* `[SLR:L1403–1404]` and the repository is *"available to
   academic users"* `[LIWC22:L1173–1174]`. Commercial terms **UNKNOWN**.
9. **Readability tooling** — no source in this corpus assesses any readability metric. Must be sourced
   elsewhere.
10. **Whether adding parser/syntactic features improves psycholinguistic measurement** — no evidence
    either way in anything I read (§6.4). Parsers appear only in dictionary *construction*.
11. **I did not verify §5.1–5.3 figures against the TOSEM version of record** — all from the arXiv v2
    preprint.
12. **The SLR's internal inconsistency on non-native-speaker bias** (Table 9 attributes it to [S27],
    prose to [S7] — `[SLR:L1376]` vs `[SLR:L1409]`). Unresolved; minor.

---

## Sources

### Local corpus (opened and read)
1. **`extracted/2503.05992v2.txt`** — Sajadi, A., Damevski, K., &
   Chatterjee, P. (2025). *"Psycholinguistic Analyses in Software Engineering Text: A Systematic
   Literature Review."* Preprint submitted to Information and Software Technology, arXiv:2503.05992v2,
   17 Apr 2025. 80 pp / 2575 lines. **Read in full (lines 1–2575).** Replication package:
   https://figshare.com/articles/dataset/Psycholinguistic_Analyses_in_Software_Engineering_Text_A_Systematic_Literature_Review/28774319
   (referenced `[SLR:L665–666]`, not opened).
2. **`extracted/LIWC-22Manual-DevelopmentandPsychometrics.txt`** —
   Boyd, R. L., Ashokkumar, A., Seraj, S., & Pennebaker, J. W. (2022). *"The Development and Psychometric
   Properties of LIWC-22."* Austin, TX: University of Texas at Austin. 48 pp / 2095 lines.
   **Read: L180–1230 (dictionary development, psychometrics Tables 1–2, descriptive statistics Table 3,
   version-change notes, Table 4 LIWC-22/2015 comparison, translations), L1470–1730 (Appendix A Test
   Kitchen corpus, Appendix B reading list).**
3. **`extracted/TausczikPennebaker2010.txt`** — Tausczik, Y. R., &
   Pennebaker, J. W. (2010). *"The Psychological Meaning of Words: LIWC and Computerized Text Analysis
   Methods."* Journal of Language and Social Psychology, 29(1), 24–54. 31 pp / 1379 lines.
   **Read: L60–720 (history of text analysis, LIWC development, psychometrics of word usage, content vs
   style words, caveats, social/psychological meaning of words, individual differences, conclusion,
   Appendix summary table).**
4. **`extracted/Linguistic_inquiry_and_word_count_LIWC.txt`** —
   Pennebaker, J. W., Francis, M. E., & Booth, R. J. (2001). *"Linguistic Inquiry and Word Count:
   LIWC 2001."* Mahwah, NJ: Lawrence Erlbaum Associates. 23 pp / 946 lines.
   **Read: L110–950 (output handling, numerals/abbreviations/emoticons settings, custom dictionaries,
   conditional categories, "Preparing Written Text" preprocessing rules, typing conventions, oral
   transcript conventions, sample-file walkthrough incl. Huckraw/Huckcln, dictionary development,
   external validity Table 1 judge correlations, base rates Tables 2–3).**

### External sources (opened)
5. **https://www.liwc.app/help/liwc** — LIWC-22 vendor help page. Fetched 2026-07-30 via WebFetch.
   Used for: absence of a published minimum word count; summary-measures-missing-on-short-text behaviour;
   custom dictionaries disabling Analytic Thinking; absence of cross-version comparability guidance.
6. **https://arxiv.org/abs/2110.05035v2** and **https://arxiv.org/pdf/2110.05035v2** — Calefato, F., &
   Lanubile, F. (2022). *"Using Personality Detection Tools for Software Engineering Research: How Far
   Can We Go?"* ACM TOSEM 31(3), Article 1. DOI: 10.1145/3491039. This is the SLR's **[S8]**
   (`[SLR:L1832–1835]`). PDF fetched and extracted locally with `pdftotext -layout` to `/tmp/calefato2022.txt`
   (2388 lines). **Read: §4.1 tool setups (L440–515), §4.3 corpus construction & preprocessing (L585–615),
   §4.4–4.5 evaluation metrics and results incl. Tables 5 & 6 (L620–860), §4.6 threats to validity
   (L860–900), §5 Phase-2 replications (L1040–1080), §7 discussion of replications (L1700–1745),
   §8 conclusions (L1812–1840).**
7. **http://export.arxiv.org/api/query** — arXiv API, used only to resolve the [S8] identifier.

### Referenced but NOT opened (cited here only as the primary source describes them)
- Lin, B., Cassee, N., Serebrenik, A., Bavota, G., Novielli, N., & Lanza, M. (2022). *"Opinion mining for
  software development: a systematic literature review."* TOSEM 31(3) — the SLR's designated companion
  review for sentiment/opinion tools `[SLR:L2230–2233]`.
- Van Mil, F. C. J., Rastogi, A., & Zaidman, A. (2021). *"Promises and Perils of Inferring Personality on
  GitHub."* ESEM. DOI: 10.1145/3475716.3475775 — the SLR's **[S19]** `[SLR:L1908–1914]`. **Not retrieved;
  see Open Question 2.**
- Han, Y. et al. (2023). *"Cross-status communication and project outcomes in OSS development: A language
  style matching perspective."* EMSE 28(3):78 — the SLR's **[S24]** `[SLR:L1945–1947]`. **Not retrieved;
  see Open Question 4.**
- Hergueux, J., & Kessler, S. (2022). CHI — the SLR's **[S9]**, LIWC-vs-VADER `[SLR:L1838–1841]`.
  **Not retrieved; see Open Question 3.**
- Yarkoni, T. (2010); Pennebaker & King (1999); Golbeck et al. (2011) — the LIWC→Big-Five formulae
  `[SLR:L2298–2300, L2433–2435, L2437–2439]`. **Not retrieved.**
- Mohammad & Turney (2013), NRC Emotion Lexicon `[SLR:L2477–2478]`. **Not retrieved.**
- Pennebaker, Boyd, Jordan & Blackburn (2015), *LIWC2015 development manual* `[SLR:L2262–2263]`.
  **Not in our corpus; would be needed to fully audit 2015→22 changes.**
- LIWC-22 descriptive statistics spreadsheet:
  https://www.liwc.app/static/documents/LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx
  `[LIWC22:L642–643]`. **Not downloaded** — would give full per-corpus means/SDs for register baselines
  (relevant to C-5).
