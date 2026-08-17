# Extraction: Humphreys & Wang (2018), "Automated Text Analysis for Consumer Research"

**Source PDF:** `<PAPERS_DIR>/JCRAutomatedTextAnalysisforConsumerResearch.pdf`
**Citation:** Humphreys, Ashlee and Rebecca Jen-Hui Wang (2018), "Automated Text Analysis for Consumer Research," *Journal of Consumer Research*, 44 (6), 1274–1306. DOI: 10.1093/jcr/ucx104. Advance Access publication September 29, 2017.
**Pages in PDF:** 33 (journal pages 1274–1306). Includes an in-article APPENDIX ("PRIOR TEXTUAL ANALYSES") and REFERENCES. **The "web appendix" (a demonstration of dictionary-based and classification approaches applied to word of mouth following a product launch) is NOT in this PDF** — it is supplementary material hosted online. Any numbers from that demonstration are unavailable here.
**Extraction method:** `pdftotext -layout` + `pdftotext` (no layout) + page rasterisation (`pdftoppm`) for Figure 1 and Table 1, read visually. Table 1 transcribed from the rasterised pages 12–13 to preserve cells.

---

## TARGET 1 — THE DICTIONARY-CONSTRUCTION PROCEDURE

### 1a. Important correction to our notes: the SIX STAGES are NOT the dictionary-construction procedure

Our notes say "six-stage procedure." That is **half right and it matters**. The paper's six stages are the **stages of the whole automated-text-analysis research project**, not the stages of building a dictionary. Verbatim (p. 1275):

> "The rest of the article is organized around the roadmap in figure 1. This chart presents a series of decisions a researcher faces when analyzing text. We outline six stages: (1) developing a research question, (2) identifying the constructs, (3) collecting data, (4) operationalizing the constructs, (5) interpreting the results, and (6) validating the results. Although text analysis need not necessarily unfold in this order (for instance, construct definition will sometimes occur after data collection), researchers have generally followed this progression (Lee and Bradlow 2011)."

Section headings as printed:
- STAGE 1: DEVELOP A RESEARCH QUESTION
- STAGE 2: IDENTIFY THE CONSTRUCT
- STAGE 3: COLLECT THE DATA
- STAGE 4A: CHOOSE AN OPERATIONALIZATION APPROACH
- STAGE 4B: EXECUTE OPERATIONALIZATION
- STAGE 5: INTERPRET AND ANALYZE THE RESULTS
- STAGE 6: VALIDATE THE RESULTS

Note Stage 4 is split into 4A and 4B in the body but is a single stage in Figure 1.

The **dictionary-construction procedure proper** sits inside Stage 4B and is a **four-part sub-procedure**, printed with these italic run-in headings:
1. *Standardized Dictionary* (decide standard vs. custom)
2. *Dictionary Creation* (build the word list)
3. *Dictionary Validation* (pre-measurement / validate the list itself)
4. *Post-Measurement Validation* (validate the applied output)

**INFERENCE (mine, flagged):** if you want a "six-stage dictionary procedure" for our own docs, the honest mapping is: decide-standard-vs-custom → develop word list (3 alternative routes) → expand → prune → validate the list → validate the output. That is my reconstruction, not their numbering.

### 1b. Figure 1 — "STAGES OF AUTOMATED TEXT ANALYSIS" (transcribed from the rasterised decision tree, p. 1276)

This is a decision tree read off the figure image. Transcribed as an indented tree:

```
Stage 1: Research question
    Does my research question lend itself to textual analysis?
        yes -> Stage 2
        no  -> Experiment, Ethnography, Survey  [i.e. exit text analysis]

Stage 2: Construct identification
    Do I know the constructs?
        yes -> (left branch, top-down)
        no  -> Do I have a priori classes of data?      [right branch, bottom-up]

Stage 3 / Stage 4 (left, top-down branch)
    Do I know how to operationalize the constructs?
        yes -> Is there a standardized dictionary for them?
                   yes -> Apply dictionary (LIWC, VADAR, etc.)   [sic: "VADAR" is a typo for VADER in the figure]
                   no  -> Theoretical Dictionary Development
        no  -> Do I want narrow, theoretically-driven or broad, data-driven results?
                   theory -> Pull sample and code
                   data   -> Concordance

Stage 3 / Stage 4 (right, bottom-up branch)
    Do I have a priori classes of data?
        yes -> Classification -> { Naive Bayes | Logistic Regression | Tree }
        no  -> Topic Discovery -> { LDA | K-means }

    "Dictionary validation" node sits between the Stage-4 dictionary routes
    (Theoretical Dictionary Development, Pull sample and code, Concordance)
    and Stage 5, receiving arrows from those routes.

Stage 5: Interpretation and analysis
    { Comparison | Correlation | Prediction }
    (Comparison/Correlation fed from the dictionary branch;
     Prediction fed from the classification/topic-discovery branch)

Stage 6: Validation
    Comparison  -> Multiple operationalization
    Correlation -> Triangulation
    Prediction  -> Hold-out sample
```

**Load-bearing detail for us:** Figure 1 shows exactly three routes into a custom dictionary — "Theoretical Dictionary Development", "Pull sample and code", and "Concordance" — and all three funnel through a single mandatory **"Dictionary validation"** node before Stage 5. There is no path from a hand-built dictionary to analysis that bypasses validation.

### 1c. Stage 4B, part 1 — *Standardized Dictionary*: decide standard vs. custom (p. 1288, verbatim)

> "If one chooses a dictionary-based approach, the next question is whether to use a standardized dictionary or to create one."

> "If one is measuring a construct such as sentiment that has multiple standard dictionaries, it is advisable to test the results using two or more measures, as one might employ multiple operationalizations."

> "These dictionaries have been validated with a large and varied number of text corpora, and because operationalization does not change, standard dictionaries enable comparison across research, enhancing concurrent validity amongst studies."

> "For this reason, if a standard dictionary exists, researchers should use it if at all possible to enhance the replicability of their study. If they wish to create a new dictionary for an existing construct, researchers should run and compare the new dictionary to any existing dictionary for the construct, just as one would with a newly developed scale (Churchill 1979)."

> "In some cases, a standard dictionary may not be available to measure the construct, or semantic analyses may require greater precision to measure culturally or socially specific categories. For example, Eritimur and Coskuner-Balli (2015) use a custom dictionary to measure the presence of different institutional logics in the market emergence of yoga in the United States."

**This is a direct hit on our situation and it cuts against us.** They state a normative default: use a standard dictionary if one exists; if you build a new one for an existing construct, **you must run and compare it against the existing dictionary**, "just as one would with a newly developed scale (Churchill 1979)." Our LIWC-free constraint makes the comparison run legally awkward but the paper's protocol requires it.

### 1d. Stage 4B, part 2 — *Dictionary Creation*: three routes (p. 1288, verbatim, operational detail)

> "To create a dictionary, researchers first develop a word list, but here there are several potential approaches (figure 1)."

**Route A — theoretical dictionary development**
> "For theoretical dictionary development, one can develop the word list from previous operationalization of the construct, scales, and by querying experts. For example, Pennebaker et al. (2007) use the Positive and Negative Affect Schedule, or PANAS (Watson, Clark, and Tellegen 1988), to develop dictionaries for anger, anxiety, and sadness. To ensure construct validity, however, it is crucial to examine how these constructs are expressed in the text during post-measurement validation."

**Route B — empirically guided (read and code a subsample)**
> "If empirically guided, a dictionary is created from reading and coding the text. The researcher selects a random subsample from the corpus in order to create categories using the inductive method (Katz 2001). If the data is skewed (i.e., if there are naturally more entries from one category than others), a stratified random sampling should be used to ensure that categories will evenly apply to the corpus. Generally sampling **10–20% of the entire corpus** for qualitative dictionary development is sufficient (Humphreys 2010). Alternatively, one can determine the size of the subsample as the dictionary is developed using a saturation procedure (Weber 2005). To do this, **one codes 10 entries at a time until a new set of 10 entries yields no new information.** Corbin and Strauss (1990) discuss methods of grounded theory development that can be applied here for dictionary creation."

**Route C — purely inductive (concordance)**
> "If the approach to dictionary development is purely inductive, researchers can build the word list from a concordance of all words in the text, listed according to frequency (Chung and Pennebaker 2013). In this way, the researcher acts as a sorter, grouping words into common categories, a task that would be performed by the computer in bottom-up analysis. One advantage of this approach is that it ensures that researchers do not miss words that occur in the text that might be associated with the construct."

**Then, common to all routes — expand, then prune:**
> "After dictionary categories are developed, the researcher should expand the category lists to include relevant synonyms, word stems, and tenses. The dictionary should avoid homonyms (e.g., river 'bank' vs. money 'bank') and other words where the reference is unclear (see Rothwell 2007 for a guide). Weber (2005) suggests using the semiotic square to check for completeness of concepts included. For example, if 'wealth' is included in the dictionary, perhaps 'poverty' should also be included."

> "Because measurement is taken from words, one must attend to and remove words that are too general and thus produce false positives. For example, 'pretty' can be used as a positive adjective (e.g., 'pretty shirt') or for emphasis (e.g., 'that was pretty awful'). Alternatively, a rule-based approach can be used to work around critical words that cause false positives in a dictionary. **It is then important that rules for inclusion and exclusion be reported in the final analysis.**"

**Vernacular / other-language warning (relevant to us, see Target 7):**
> "Languages other than English can also produce challenges in dictionary creation. If researchers are developing a dictionary in a language or vernacular where there are several spellings or terms for one concept, for example, they should include those in the dictionary. Arabic, for example, is characterized by three different vernaculars within the same language—Classical Arabic in religious texts, Modern Standard Arabic, and a regional dialect (Farghaly and Shaalan 2009). Accordingly, researchers should be mindful of these multivalences, particularly when developing dictionaries in other languages **or even other vernaculars within English (e.g., internet discourse)**."

### 1e. Stage 4B, part 3 — *Dictionary Validation* (validating the word list itself) (p. 1288–1289, verbatim)

> "After one has developed a preliminary dictionary, its construct validity should be assessed. Does each word accurately represent the construct? Researchers have used a variety of validation techniques."

**Method 1 — three-coder vote (this is the operational recipe an engineer can implement):**
> "One method of dictionary validation is to use human coders to check and refine the dictionary (Pennebaker et al. 2007). To do this, the dictionary is circulated to **three research assistants** who vote to either include or exclude a word from the category and note words they believe should be included in the category. Words are included or excluded based on the following criteria: (1) if two of the three coders vote to include it, the word is included; (2) if two of the three coders vote to exclude it, the word is excluded; (3) if two of the three coders offer a word that should be included, it is added to the dictionary."

**Method 2 — survey-based, produces a weighted dictionary:**
> "A second option for dictionary validation is to have participants play a more involved role in validating the dictionary through survey-based instruments. Kovacs et al. (2013), for example, develop a dictionary by first generating a list of potential synonyms and antonyms to their focal construct, authenticity, and then conducting a survey in which they have participants choose the word closest to authenticity. They then use this data to rank words from most to least synonymous, **assigning each a score from 0 to 1**. This allows dictionary words to be weighted as more or less part of the construct rather than either-or indicators."

**Method 3 — regression-derived weights:**
> "Another option for creating and validating a weighted dictionary is to regress textual elements on a dependent variable like star rating to get predictors of, say, sentiment. This approach would be similar to the bottom-up approach of classification (Tirunillai and Tellis 2012)."

### 1f. Stage 4B, part 4 — *Post-Measurement Validation* (validating the applied output) (p. 1289, verbatim in full — this is the core of Target 2/3)

> "After finalizing the dictionary and conducting a preliminary analysis, the researcher should examine the results to ensure that operationalization of the construct in words occurred as expected, and this can be an iterative process with dictionary creation."

**Option 1 — human-coder comparison + Krippendorff's alpha:**
> "The first method of post-measurement validation uses comparison with a human coder. To do this, select a subsample of the data, **usually about 20 entries per concept**, and compare the computer coding with ratings by a human coder. Calculate Krippendorff's alpha to assess agreement between the human coder and the computer coder (Krippendorff 2007, 2010). Traditional criteria for reliability apply; **Krippendorff's alpha for each category should be no lower than 70%**, and the researcher should calculate Krippendorff's alpha for each category **and as an average for all categories** (Weber 2005). Packard and Berger (2016) conduct this type of validation, finding **94% agreement** between computer- and human-coded reviews."

Advantages and — importantly — their own three objections to it:
> "The advantages of using a human coder for post-measurement validation are that results can be compared to other traditional content analyses and that this method separates validation from the researcher. However, there are several disadvantages. First, it is highly variable because it depends on the expertise and attentiveness of one or more human coders. Secondly, traditional measures of intercoder reliability, such as Krippendorf's alpha, were intended to address the criteria of replicability (Hughes and Garrett 1990; Krippendorff 2004), the chance of getting the same results if the analysis were to be repeated. Because replicability is not an issue with automated text analysis—the use of a specific word list ensures that repeated analyses will have exactly the same results—**measures of intercoder agreement are largely irrelevant**. While it is important to check the output for construct validity, the transparency of the analysis means that traditional measures of agreement are not always required or helpful. Lastly, and perhaps most importantly, the human coder will likely be more sensitive to subtleties in the text, and may therefore overcode categories or may miscode due to unintentional mistakes or biases. After all, one reason the researcher selects automated text analysis is to capture aspects humans cannot detect."

**Option 2 — self/expert saturation check with hit rate and false hit rate:**
> "The second alternative for validation is to perform a check oneself or to have an expert perform a check on categories using a saturation procedure. Preliminarily run the dictionary on the text and **examine 10 instances at a time**, checking for agreement with the construct or theme of interest and noting omissions and false positives (Weber 2005). The dictionary can then be iteratively revised to reduce false positives and include observed omissions. **A hit rate, the percent of accurately coded categories, and a false hit rate, the percent of inaccurately coded categories, can be calculated and reported. Thresholds for acceptability using this method of validation are a hit rate of at least 80% and a false hit rate of less than 10%** (Wade, Porac, and Pollock 1997; Weber 2005)."

**Closing framing on measurement error:**
> "As with any quantitative research technique, there will always be some level of measurement error. Undoubtedly, words will be occasionally miscategorized; such is the nature of language. The goal of validation is to ensure that measurement error is low enough relative to the systematic variation so that the researcher can make reliable conclusions from the data."

---

## TARGET 2 — THE CONSTRUCT-VALIDITY PROTOCOL

Stage 6 ("VALIDATE THE RESULTS") has a subsection "Types of Validity." Framing sentence, verbatim (p. 1294):

> "Automated text analysis, like any method, has strengths and weaknesses. While lab studies may be able to achieve internal validity in that they can control for a host of alternative factors in a lab setting, they are, of course, somewhat weaker on external validity (Cook et al. 1979). Automated text analysis, on the other hand, lends researchers claim to external validity, and particularly ecological validity, as the data is observed in organically produced consumer texts (Mogilner et al. 2011). Beyond this, other types of validity, such as construct, convergent, concurrent, discriminant, and predictive validity, are addressable through a variety of techniques (McKenny, Short, and Payne 2013)."

### The validity types they NAME, and the exact evidence they require

| Validity type | Named? | Definition given (verbatim where given) | Required evidence, verbatim |
|---|---|---|---|
| **Internal** | Yes, but only as a contrast | "lab studies may be able to achieve internal validity in that they can control for a host of alternative factors in a lab setting" | None required of text analysis — they concede text analysis is not the tool for it. |
| **External** | Yes | — | Claimed automatically: "Automated text analysis... lends researchers claim to external validity" |
| **Ecological** | Yes | — | Claimed automatically: "particularly ecological validity, as the data is observed in organically produced consumer texts (Mogilner et al. 2011)" |
| **Construct** | Yes | Not formally defined; operationalised as "constructs are operationalized in ways consistent with their conceptual meaning and previous theorization" and "Does each word accurately represent the construct?" | Four named techniques: (1) "one can have experts or human coders evaluate word lists for their construct validity in pretests"; (2) "More elaborately, pretests of the dictionary using a larger sample or survey could also help ensure construct validity (Kovacs et al. 2013)"; (3) "Using an iterative approach, one can equally pull coded instances from the data to ensure that operationalization through the dictionary words makes sense (**Weber 2005 suggests using a saturation procedure to reach 80% accuracy in a training set**)"; (4) for classification, validate the training labels — "One can use external validation or human ratings for calibration. For example, Jurafsky et al. (2009) use human ratings of awkwardness, flirtation, and assertiveness to classify the training data." |
| **Convergent** | Yes | "the degree to which measures of the construct correlate to each other" | "by measuring the construct using **different linguistic aspects**, and by comparing linguistic analysis with **measurements external to text**. For example, one could measure construal level using a semantics-based dictionary (Snefjella and Kuperman 2015) or through pragmatic markers available through LIWC." Also: "Discriminant and convergent validity are relatively easy for researchers to assess after conducting the text analysis **through factor analysis**." |
| **Concurrent** | Yes | "the ability to draw inferences over many studies" | "improved when researchers use **standard, previously used, and thoroughly tested dictionaries**. This allows researchers to draw conclusions across studies, knowing that constructs have been measured with the same list of words. **Bottom-up, classificatory analysis does not afford researchers the same assurance.**" |
| **Discriminant** | Yes | Not separately defined | "relatively easy for researchers to assess after conducting the text analysis through factor analysis. Here, bottom-up methods of classification and similarity are invaluable for measuring the likeness of groups of text and placing this likeness on more than one dimension. Researchers can then **observe consistent patterns of difference** to ascertain discriminant validity." Also flagged earlier (p. 1292, Correlation section): "Researchers often report correlations between textual elements as a preliminary analysis before further comparison either between groups or over time, in order to gain a sense of **discriminant and convergent validity** (Humphreys 2010; Markowitz and Hancock 2015)." |
| **Predictive** | Yes | "the ability of the constructs measured via text to predict other constructs in the nomological net" | Called "perhaps one of the most important types of validity to establish the usefulness of text analysis in social science." Evidence: hold-out sampling / k-fold cross-validation. "**Jurafsky et al. (2014) hold out 20% of the sample for testing; van Laer et al. (2017) save about 10% for testing. The accuracy rate should be greater than the no-information rate, and it should also be relatively consistent across all iterations.**" |
| **Replicability** | Yes, but reframed | "the chance of getting the same results if the analysis were to be repeated" | They argue it is a **non-issue** for dictionary methods: "the use of a specific word list ensures that repeated analyses will have exactly the same results." Enhanced by using a standard dictionary rather than a new one. |
| **Face validity** | **NOT NAMED** — the phrase "face validity" does not appear anywhere in the paper (grep-verified). |
| **Content validity** | **NOT NAMED** — the phrase "content validity" does not appear anywhere in the paper (grep-verified). Nearest analogue is Weber's semiotic-square completeness check under Dictionary Creation. |
| **Criterion validity** | **NOT NAMED** — the phrase "criterion validity" does not appear (grep-verified). "Predictive validity" is the closest thing they name. |
| **Nomological validity** | Not named as a type, but "nomological net" is invoked inside the definition of predictive validity. |

### Method-specific validation requirements (Stage 6, verbatim; also the bottom row of Figure 1)

> "Further validation depends on the particular method of statistical analysis used. For **comparison**, multiple operationalizations using different measures (linguistic and nonlinguistic) can help support the results. If using **correlation**, a researcher can accomplish triangulation by looking at correlations in words or categories that one would expect (Humphreys 2010; Pennebaker and King 1999)."

Figure 1, Stage 6 row: Comparison → Multiple operationalization; Correlation → Triangulation; Prediction → Hold-out sample.

### Closing caution on theory (Stage 6, verbatim)

> "Lastly, text analysis conducted with many categories on a large dataset can potentially yield many possible correlations and many statistically significant comparisons, some of which may not be actionable, and some of which may even be spurious. For research designs that use hypothesis testing, Bonferroni-corrected p-values can be used where there is the possibility of spurious correlation from testing multiple hypotheses (Kern et al 2016). However, some argue that the test is too stringent and offer other alternatives (Benjamini and Hochberg 1995). While text analysis provides ample information, giving meaning to it requires theory. Without theory, findings can be too broad and relatively unexplained, and sheer computing power is never a replacement for asking the right type of research questions, framing the right type of constructs, collecting and merging the right types of dataset(s), or choosing the right operationalization approach (Crawford, Miltner, and Gray 2014)."

> "**Only through repeated testing through multiple operationalizations can we separate the spurious from systematic findings.**"

---

## TARGET 3 — RELIABILITY GUIDANCE

**Every reliability statistic and threshold in the paper:**

| Statistic | Threshold stated | Where / verbatim | Applies to |
|---|---|---|---|
| **Krippendorff's alpha** | "should be no lower than **70%**" — per category **and** as an average across all categories | p. 1289: "Traditional criteria for reliability apply; Krippendorff's alpha for each category should be no lower than 70%, and the researcher should calculate Krippendorff's alpha for each category and as an average for all categories (Weber 2005)." | Human coder vs. computer coder agreement, post-measurement |
| **Hit rate** | "at least **80%**" | p. 1289: "Thresholds for acceptability using this method of validation are a hit rate of at least 80% and a false hit rate of less than 10% (Wade, Porac, and Pollock 1997; Weber 2005)." | Saturation-procedure self/expert check |
| **False hit rate** | "less than **10%**" | same sentence as above | same |
| **Saturation accuracy in training set** | "**80% accuracy**" | p. 1294: "Weber 2005 suggests using a saturation procedure to reach 80% accuracy in a training set" | Construct-validity check via iterative coded-instance pulls |
| **Classification accuracy** | "should be greater than the **no-information rate**, and it should also be relatively consistent across all iterations" | p. 1295 | Hold-out / k-fold validation |
| Reported empirical benchmark, not a threshold | "**94% agreement** between computer- and human-coded reviews" (Packard and Berger 2016) | p. 1289 | example, not a standard |

**Inter-coder agreement standards:** yes, they discuss them, and the coefficient they name is **Krippendorff's alpha**, cutoff **70% (per-category, no lower than)**. **But they then explicitly deprecate it for dictionary work:**

> "Because replicability is not an issue with automated text analysis—the use of a specific word list ensures that repeated analyses will have exactly the same results—measures of intercoder agreement are largely irrelevant. While it is important to check the output for construct validity, the transparency of the analysis means that traditional measures of agreement are not always required or helpful."

**ABSENT:** Cronbach's alpha is never mentioned. Cohen's kappa is never mentioned. Scott's pi, Holsti, percent-agreement-as-a-coefficient — none appear. Test-retest reliability, split-half reliability, internal-consistency reliability of a dictionary category: **not discussed at all**. There is **no guidance on the reliability of a dictionary measure as a scale** (i.e. nothing on whether the words in a category cohere as a measurement instrument). That is a documented gap, and it is exactly the gap our stance categories sit in.

---

## TARGET 4 — SAMPLING AND UNIT OF ANALYSIS

### 4a. Two size questions, explicitly separated (p. 1283, verbatim)

> "Researchers need to account for sample size, and in the case of text analysis, there are two size issues to consider—**the number of documents available, and the amount of content (e.g., number of words and sentences) in each document.** Depending on the context as well as the desired statistical power, the requirements will differ."

### 4b. Corpus size / number of units — every number they give

> "One method to avoid overfitting or biases due to small samples is the Laplace correction, which starts to stabilize a binary categorical probabilistic estimate when a sample size reaches **30** (Provost and Fawcett 2013, 74). As a starting rule of thumb, **having at least 30 units is usually needed to make statistical inferences, especially since text data is non-normally distributed.** However, this is an informal guideline, and depending on the detectable effect size, **a power analysis would be required** to determine the appropriate sample size (Corder and Foreman 2014). One should be mindful of the virtues of having a tightly controlled sample for making better inferences (Pauwels 2014). **Big data is not always better data (Borgman 2015).**"

### 4c. Minimum text length per unit — every number they give (p. 1283, verbatim)

> "Regarding the number of words per unit, if one is using a measure that accounts for length of the unit (e.g., words as a percent of the total words), **data can be noisy if units are short, as in tweets.** Tirunillai and Tellis (2012), for example, **discard online reviews that have fewer than 10 words.** However, **the number of words required per unit is largely dependent on the base frequency of dictionary or concept-related keywords**, as we will later discuss. For psychometric properties like personality, Kern et al. (2016) suggest having **at least 1,000 words per person** and a sufficiently large dataset of users to cover variation in the construct. In their case, extraversion could be reliably predicted using a set of **4,000 Facebook users with only 500 words per person.**"

**Direct relevance:** the principle "the number of words required per unit is largely dependent on the base frequency of dictionary or concept-related keywords" is the paper's theoretical licence for our own empirically derived floors (~336 words distributional, 654 words CDI). They give the principle; we give the numbers. **They do NOT state any 336-word or 654-word figure, nor any 25,000-word between-group requirement.** Our thresholds are ours, not theirs.

### 4d. Unit of analysis — explicit instruction, and the aggregation rule (p. 1283, verbatim)

> "After cleaning is complete, a clearly organized file structure should be created. One straightforward way to achieve this organization is to use **one text file for each unit of analysis or 'document.'** If, for example, the unit is one message board post, a text file can be created for each post. **Data should be segregated into the smallest units of comparison because the output can always be aggregated upward.** If, for example, the researcher is conducting semantic analysis of book reviews, a text file can be created for each review, and then aggregated to months or years to assess historical trends or star groupings to compare valence."

> "If the research is comparing by groups (say, by website), separate files should be maintained for each site and then segregated within the file by a hard return between each post."

**Warnings about aggregation.** There is **no warning against aggregation as a statistical hazard** (no ecological-fallacy discussion, no Simpson's-paradox discussion, no warning that per-document rates and pooled-corpus rates differ). The aggregation guidance is one-directional and operational: **store at the finest grain, aggregate upward later.** The only aggregation-adjacent cautions in the paper are:
- a **sociological** caution about aggregating cultural products to represent a group (p. 1281): "the presence of a concept in public discourse does not mean that it directly reflects attitudes of all individuals in the group. In fact, many cultural products often depict fantasy or idealized representations that are necessarily far from reality (Jameson 1981)."
- an **ethical** caution (p. 1295): "aggregated data being less sensitive than individualized data"; "With large enough sample sizes, aggregated data is less vulnerable to identifiability, although in cases where there are extreme outliers or sparse data, individuals may be identifiable."

**INFERENCE (mine, flagged):** the aggregation warning we need for brand-level rollups is **not in this paper**. If we aggregate word rates across documents to a brand level, the choice between "mean of per-document rates" and "pooled rate over concatenated text" is unaddressed here.

### 4e. Sampling frame — two internet-specific biases they name (p. 1282, verbatim)

> "In principle, these concerns are no different from those present in traditional content analysis (see Krippendorff 2004 for a discussion of sampling procedures). However, sampling from internet data presents **two unique issues**."

**Issue 1 — filtering/promotion:**
> "First, filtering and promotion on websites can push some posts to the top of a list. On the one hand, this makes them more visible—and perhaps more influential—but on the other hand, they may be systematically different from typical posts. These selection biases are known to media scholars and political scientists... For example, Earl et al. (2004) draw from methods previously used in survey research to measure nonresponse bias through imputation (Rubin 1987). Researchers can sample evenly or randomly from categories on the site to obviate the problem of filtering on the website itself (Moore 2015)."

**Issue 2 — keyword search bias:**
> "The second issue is that keyword search can also introduce systematic bias. Reflecting on the issues introduced by semantic framing, researchers may miss important data because they have the wrong phrasing or keyword. For instance, Martin, Pfeffer, and Carley (2013) find that although the conceptual map for interviews and the text of newspaper articles about a given topic largely overlaps, article keywords—which are selected by the authors and tend to be more abstract—do not. There are at least two ways to correct for this. First, researchers can skip using keyword search altogether and sample using site architecture or time (Krippendorff 2004). Second, if keywords are necessary, researchers can first search multiple keywords and provide information about search numbers and criteria for selection, providing, if required, analyses of alternative keyword samples."

**Stratification rule:**
> "If, for example, categories such as different groups or time periods are under study, a random stratified sampling procedure should be considered. If the website offers categories, the researcher may want to stratify by these existing categories."

**Sampling-frame heuristic:**
> "As a general guide, being aware of the place and context of the discourse—including its senders, medium, and receivers (Hall 1980)—can resolve many issues (Golder 2000)."

**Also:** metadata should be captured at collection time for later robustness tests — "At the data collection stage, metadata can also be collected and later used to test alternative hypotheses introduced by selection bias (e.g., age)."

### 4f. Data preparation instructions (p. 1283, verbatim)

> "Spell-checking is often a necessary step because text analysis assumes correct, or at least consistent, spelling (Mehl and Gill 2008). Problematic characters such as wingdings, emoticons, and asterisks should be eliminated or replaced with characters that can be counted by the program (e.g., 'smile'). On the other hand, **if the research question pertains to fluency (Jurafsky et al. 2009) or users' linguistic habits, spelling mistakes and special characters should be kept and analyzed by custom programming.**"

> "Data cleaning—which includes looking through the text for irrelevant text or markers—is important, as false inferences can be made if there is extraneous text in the document. For example, in a study of post-9/11 text, Back, Küfner, and Egloff (2010) initially reported a falsely inflated measurement of anger because they did not clean automatically generated messages ('critical' error) in their data (Back, Küfner, and Egloff 2011; Pury 2011)."

**This is a direct hit for our punctuation-rate features:** their default advice is to strip special characters, but they carve out an exception exactly where we sit — if the construct is linguistic habit, keep them and write custom code.

---

## TARGET 5 — STATISTICAL GUIDANCE

All of this is in Stage 5, under "Issues with Comparison," "Issues with Correlation," and "Issues with Prediction."

### 5a. Non-normality and the tests it breaks (p. 1292, verbatim)

> "Because word frequency matrices can contain a lot of zeros (i.e., each document may contain only a few instances of a keyword), researchers should use caution when making comparisons between word frequencies of different groups. In particular, **the lack of normally distributed data violates the assumptions for tests like analysis of variance (ANOVA), and simple comparative methods like Pearson's Chi-squared tests and z-score tests might yield biased results.** Alternative comparative measures, such as **likelihood methods or linear regression**, may be more appropriate (Dunning 1993). Another alternative is using **nonparametric tests** that do not rely on the normality assumption. For instance, the nonparametric equivalent of a one-way ANOVA is the **Kruskal-Wallis test**, whose test statistic is based on ordered rankings rather than means."

### 5b. Transformation (p. 1292, verbatim, formula transcribed from rasterised page)

> "Many text analysis algorithms take word counts or the term-frequency (tf) matrix as an input, but **because word frequencies do not follow a normal distribution (Zipf 1932)**, many researchers transform the data prior to statistical analysis. Transformation is especially helpful in comparison because **often the goal is to compare ordinally, as opposed to numerically** (e.g., document A contains more pronouns than document B). Typically, a **Box-Cox transformation**, which is a general class of power-based transformation function ( x' = (x^λ − 1) / λ ), can reduce a variable's distribution skewness. One easy transformation is arbitrarily **setting λ = 0, which is equivalent to taking the logarithmic of the variable for any x greater than 0** (Box and Cox 1964; Osborne 2010)."

Note: `pdftotext` renders the exponent as `k`; the rasterised page confirms it is **lambda (λ)**. Formula as printed: x′ = (x^λ − 1)/λ.

### 5c. Normalisation (p. 1292, verbatim — this is our percentage-rate question answered)

> "To further account for the overall frequency of words in the text, researchers will also often transform the word- or term-frequency matrix into a normalized measure such as **the percent of words in the unit** (Kern et al. 2016; Pennebaker and King 1999) **or a Term-Frequency Inverse Document Frequency (tf-idf; Spärck Jones 1972)**."

> "Common words may not be very diagnostic, and so researchers will often want to weight rare words more heavily because they are more predictive (Netzer et al 2012). To address this, tf-idf accounts for the total frequency of a word in the dataset. Specifically, one definition of tf-idf is:"

tf-idf (word *w*, document *d*, corpus *D*) = [1 + log(number of occurrences of *w* in *d*)] × log( total number of documents in *D* / number of documents containing *w* )

> "If the number of occurrences of a word is 0, then it is set to 0 (Manning and Hinrich 1999). After the tf-idf is calculated for all keywords in every document, the resulting matrix is used as measures of (weighted) frequency for statistical comparison. This method gives an extra boost to rare word occurrences in an otherwise sparse matrix, and thus statistical comparisons can leverage the additional variability for testing the hypotheses."

### 5d. **CRITICAL FOR US — tf-idf is the wrong tool for function words** (p. 1292, verbatim)

> "Tf-idf is useful for correcting for infrequently occurring words, but **there are other methods one may want to use to compare differences in frequently occurring words like function words.** For example, Monroe et al. (2009) compare references to gender in speeches from Republican and Democratic candidates. In this context, **eliminating all function words may lead to misleading results** because a function word like 'she' or 'her' can be indicative of the Democratic Party's policies on women's rights. Specifically, Monroe et al. (2009) first observe distribution of word occurrences in their entire dataset of Senate speeches that address a wide range of topics **to form prior benchmarks for how often a word should occur**. Then they **combine the log-odds-ratio method with that prior belief** to examine the differences between Republican and Democrat speeches on the topic of abortion. **Such methods that incorporate priors account for frequently occurring words and thus complement tf-idf.**"

This is the single most actionable statistical paragraph in the paper for a function-word-based tool. Our entire feature set is closed-class function words and punctuation — i.e. exactly the "frequently occurring words" class for which they say tf-idf is inappropriate and a **prior-informed log-odds-ratio** is the right comparator.

### 5e. Comparing across corpora of different sizes (p. 1291–1292, verbatim)

> "One can also **compare observed frequency in a dataset to a large corpus such as the standard Corpus of American English or the Brown Corpus** (Conrad 2002; Neuman et al. 2012; Pollach 2012; Wood and Kroger 2000). In this way, researchers can assess if frequencies are **higher than 'typical' usage in English**, not just relative to other conditions in their own text."

This is their only explicit method for cross-corpus comparison: benchmark against a reference corpus rather than only within-study. They do **not** give a size-correction formula for comparing two unequal corpora directly; the normalisation answer is percent-of-words or tf-idf (5c) and the prior-benchmark log-odds approach (5d).

### 5f. Multiple comparisons (two places, verbatim)

p. 1293, "Issues with Correlation":
> "Another issue that arises in correlation, particularly with a large number of categories, is that there may be many correlations, but not all of them theoretically meaningful. To account for the presence of multiple significant correlations, some of which may be spurious or due to chance, Kern et al. (2016) suggest **calculating Bonferroni-corrected p-values and including only correlations with small p-values (e.g., p < .001)**."

p. 1295, Stage 6:
> "For research designs that use hypothesis testing, **Bonferroni-corrected p-values** can be used where there is the possibility of spurious correlation from testing multiple hypotheses (Kern et al 2016). **However, some argue that the test is too stringent and offer other alternatives (Benjamini and Hochberg 1995).**"

So: Bonferroni with an illustrative p < .001 cutoff, with Benjamini–Hochberg (FDR) named as the less-stringent alternative.

### 5g. Co-occurrence / similarity measures and their bias (p. 1293, verbatim)

> "It is also important to note that the interpretation of co-occurrence as a measure of correlation **can be biased toward frequent words**—words that occur in more documents may inherently co-occur more frequently than other words. Therefore, methods such as z-scores or simple co-occurrence counts may be inappropriate, and extant literature suggests **normalizing the occurrence counts by calculating lift or point-wise mutual information (PMI)** using relative frequencies of occurrences, for example (Netzer et al. 2012). However, one criticism against mutual information type measurements is that, **particularly in smaller datasets, they may overcorrect for word frequency and thus bias the analysis toward rare words.** In these cases, **a log-likelihood test provides a balance 'between saliency and frequency'** (Pollach 2012, 8)."

### 5h. Required robustness checks for correlation analysis (p. 1293, verbatim)

> "Well-designed correlation analysis requires a series of robustness checks—that is, performing similar or related analyses using alternative methodologies to ensure results from these latter analyses are congruent with the initial findings. Some of the robustness checks include: (1) using a random subset of the data and repeating the analyses; (2) examining or checking for any possible effects due to heterogeneity; and (3) running additional correlation analyses using various types of similarity measures, such as **lift, Jaccard distance, cosine distance, tf-idf co-occurrence, Pearson correlation** (Netzer et al. 2012), **Euclidean distance, Manhattan distance, and edit distance.**"

> "Generally speaking, results should be congruent regardless of which subset of data or distance measure is used. However, some distance measures may inherently be more appropriate than others, depending on the underlying assumption the distance represents. Netzer et al. (2012) provide an instructive example of robustness check within the context of mapping automobile brands to product attributes. Using and comparing multiple methods of similarity, they find that **Jaccard, cosine, and tf-idf co-occurrence distance measures yield similar results as their original findings. Pearson correlation, on the other hand, yields less meaningful results due to sparseness of the data.**"

### 5i. Prediction issues (p. 1293–1294, verbatim)

> "When using textual variables for prediction, researchers should recognize **endogeneity due to selection bias, omitted variable bias, and heterogeneity issues.** As previously discussed, samples of text can be biased in various ways and therefore may not generalize if the sample differs markedly from the population."

> "When analyzing observational data such as tweets or review posts, a researcher almost certainly encounters selection bias because **the text is not generated by a random sample of the population nor is a random set of utterances.**"

> "**Overfitting** is another common problem with prediction in text analysis. Because there are often many independent variables (i.e., words or categories) relative to the number of observations, results can be overly specific to the data or training set. Kern et al. (2016) have suggestions for addressing the issue by reducing the number of predictors, such as applying **principle component analysis (PCA)** to the predictors and **k-fold cross-validation on hold-out sample(s)**. In general, developing and reducing a model on a training set and then testing on a sufficient hold-out sample can increase generalizability and reduce problems with overfitting."

Remedies named for selection bias: **regression discontinuity** ("comparing responses right before and after the treatment") and **matching** ("a method that creates a pseudo-control group using observational data").

---

## TARGET 6 — THREATS AND PITFALLS (their critique, in full)

### 6a. Three purposes for which text analysis is INAPPROPRIATE (Stage 1, p. 1276–1277, verbatim)

> "Contemplating whether text analysis is suitable for the research context is perhaps the most important decision to consider, and **there are at least three purposes for which text analysis would be inappropriate.**"

**(1) Causal inference from observational data:**
> "First, much real-world textual content is observational data that occurs without the controlled conditions of an experiment or even a field test. Depending on the context and research question, **automated text analysis alone would not be the best method for inferring causation when studying a psychological mechanism.** If the researcher needs precise control to compare groups, introduce manipulations, or rule out alternative hypotheses through random assignment protocols (Cook, Campbell, and Day 1979), textual analysis would be of limited use."

**(2) Behavioural or unarticulated constructs:**
> "Secondly, if the research question concerns data at the behavioral or unarticulated level (e.g., response time, skin conductance, consumer practices), text analysis would not be appropriate. Neural mechanisms that govern perception or attention, for example, would be ill suited for the method. Equally, if one needs a behavioral dependent variable, text analysis would not be appropriate to measure it... **Studying text is simply no substitute for studying behavior. Not all constructs lend themselves to examination through text, and these constructs tend to be behaviorally oriented.**"

**(3) Fine shades of meaning; stigma/social desirability:**
> "Lastly, there are many contexts in which some form of text analysis would be valuable, but automated text analysis would be insufficient. **Identifying finer shades of meaning, such as sarcasm, and differentiating amongst complex concepts, rhetorical strategies, or complex arguments are often not possible via automated processes.** Additionally, studies that employ text analysis often sample data from public discourse in the form of tweets, message boards, or posts, and **there is a wide range of expression that consumers may not pursue in these media because of stigma or social desirability.**"

> "Although automated text analysis could be a companion to these methods, **it cannot be a standalone approach for understanding this kind of richer, deeper, and culturally laden meaning.**"

### 6b. Bag-of-words assumption is explicitly flagged as strong (p. 1284, verbatim)

> "One of the simplest measurements used in dictionary-based analysis is frequency, which is calculated based on the assumption that word order does not matter. These methods, also called the 'bag of words' approach, assume that the meaning of a text depends only on word occurrence, as if the words are drawn randomly from a bag. **While these methods are based on the strong assumption that word order is irrelevant**, they can be powerful in many circumstances for marking patterns of attentional focus and mapping semantic networks."

### 6c. Dictionary tests are CONSERVATIVE — the useful defence (p. 1284, verbatim)

> "**Note that when a dictionary-based approach is used, tests will be conservative.** That is, by predetermining a word list, one may not pick up all instances of what one wants to measure, but if meaningful patterns emerge, one can argue that there is an effect, despite the omissions."

This is the paper's best rhetorical protection for a hand-built dictionary with known recall gaps, and it is quotable in our docs.

### 6d. False positives from over-general words (p. 1289, verbatim — already quoted in 1d)

> "Because measurement is taken from words, one must attend to and remove words that are too general and thus produce false positives. For example, 'pretty' can be used as a positive adjective (e.g., 'pretty shirt') or for emphasis (e.g., 'that was pretty awful')."

Plus the homonym warning ("river 'bank' vs. money 'bank'").

### 6e. Data-cleaning failure produces false findings (p. 1283 — the Back et al. 9/11 anger case, quoted in 4f)

The single best cautionary tale in the paper: uncleaned automated messages containing "critical" produced "a falsely inflated measurement of anger."

### 6f. Sampling biases (Target 4e) — filtering/promotion and keyword search

### 6g. Cultural-representation gap (p. 1281, verbatim)

> "However, some caution is warranted when cultural products are used to represent the attitudes and emotions of a social group. Sociologists and critical theorists acknowledge **a gap between cultural representation and social reality** (Holt 2004; Jameson 1981). That is, **the presence of a concept in public discourse does not mean that it directly reflects attitudes of all individuals in the group.** In fact, many cultural products often depict fantasy or idealized representations that are necessarily far from reality (Jameson 1981). For this reason, as we will discuss, sampling and an awareness of the source's place in the larger media system are particularly important when one is conducting this kind of sociocultural analysis."

**Highly relevant to us:** marketing copy is a cultural product. This paragraph is the paper's warning that measuring the language of a brand's copy is not measuring the brand's or its audience's actual attitudes.

### 6h. Statistical pitfalls (Target 5) — sparse zero-heavy matrices; non-normality breaking ANOVA/chi-square/z-tests; frequency bias in co-occurrence; PMI overcorrecting toward rare words in small datasets; tf-idf being wrong for function words; multiple-comparison inflation

### 6i. Prediction pitfalls (Target 5i) — selection bias / endogeneity, omitted-variable bias, heterogeneity, overfitting

### 6j. "Black box" methods are unsuitable for insight (p. 1290, verbatim)

> "There are other classification methods, such as neural networks (NN) or k-nearest neighbor (k-NN), that are more suitable for prediction purposes, but less so for interpreting insights. However, these types of 'black box' methods can be considered if the researcher requires prediction (e.g., positive or negative sentiments), but not enumeration of patterns underlying the prediction."

### 6k. Topic labelling is the researcher's job, not the algorithm's (p. 1291, verbatim)

> "Labeling the topics is the last, and perhaps the most critical, step in topic discovery. It is important to note that, despite the increasing availability of big data and machine learning algorithms and tools, **the results obtained from these types of discovery models are simply sets of words or documents grouped together to indicate that they constitute a topic.** However, the researcher can determine what that topic is or represents **only by applying theory and context-specific knowledge or expertise** when interpreting the results."

Also: "sometimes this approach will produce groupings that don't semantically hang together or groupings that are too obviously repetitive."

### 6l. Theory-free analysis is the meta-pitfall (p. 1295, quoted in Target 2 closing)

> "Without theory, findings can be too broad and relatively unexplained, and **sheer computing power is never a replacement for asking the right type of research questions, framing the right type of constructs, collecting and merging the right types of dataset(s), or choosing the right operationalization approach** (Crawford, Miltner, and Gray 2014)."

### 6m. Non-English / non-Latin unitisation (p. 1283, verbatim)

> "Most natural-language processing tools and methodologies that exist today focus on English, a language from a low-context culture composed of individual words that, for the most part, have distinct semantics, specific grammatical functions, and clear markers for discrete units of meaning based on punctuation. However, grammar and other linguistic aspects can meaningfully affect unitization decisions. For example, analysis of character-based languages like Chinese requires first segmenting characters into word units and then dividing sentences into meaningful sequences before a researcher can perform part-of-speech tagging or further analyses."

### 6n. Ethics / legal pitfalls (p. 1295–1296)

- Public/private boundary: "Given the criteria laid out by the Common Rule, internet discourse is usually deemed to be public because individuals cannot 'reasonabl[y] expect that no observation or recording is taking place' (HHS 2013, 5)." But: "technical and socially constructed barriers, such as password-protected groups, gatekeepers, and interpersonal understandings of trust, also define participants' expectations of privacy"; judgments should follow "contextual integrity."
- De-identification: "Identification such as screen name should be deleted for those who are not public figures"; "when presenting individual excerpts, some researchers will choose to remove words or paraphrase in order to reduce searchability."
- Re-identification: "even in large datasets, researchers have demonstrated that anonymized data can be made identifiable through metadata such as location, time, or other variables (Narayanan and Shmatikov 2008, 2010), so data security is of primary importance."
- **Terms of service:** "Many terms of service (ToS) agreements prohibit scraping of data, and while some platforms offer APIs to facilitate paid or metered access, others do not. While the legalities of ownership are relatively clear, albeit legally untested, some communications researchers have argued that control over this data constitutes an unreasonable obstacle to research that is in the public interest (Waters 2011)."

The ToS paragraph is worth noting alongside our LIWC-EULA constraint: the paper acknowledges licence/ToS constraints as a real research obstacle but offers no workaround beyond "clearing permission with the service provider."

---

## TARGET 7 — DOMAIN TRANSFER

**Verdict: they do NOT have a section on domain transfer, and they never use the terms "domain transfer," "domain adaptation," "cross-domain," or "out-of-domain." There is no explicit treatment of the problem "a dictionary was built on corpus A; is it valid on corpus B?"** That is a documented absence and it is a significant gap in our touchstone.

What the paper does contain that bears on it, in descending order of usefulness:

**(1) The strongest statement, and it is pro-transfer (p. 1288, verbatim):**
> "These dictionaries have been validated with a large and varied number of text corpora, and **because operationalization does not change, standard dictionaries enable comparison across research, enhancing concurrent validity amongst studies.**"

They treat corpus-invariance of a standard dictionary as a **virtue**, not a hazard. Combined with "if a standard dictionary exists, researchers should use it if at all possible," the paper's stance is closer to "reuse the standard dictionary across domains" than to "beware of transfer."

**(2) The counterweight — build custom when the domain is culturally specific (p. 1288, verbatim):**
> "In some cases, a standard dictionary may not be available to measure the construct, or **semantic analyses may require greater precision to measure culturally or socially specific categories.**"

This is the paper's licence for a domain-specific dictionary, but it is framed as a *precision* argument, not a *validity-transfer* argument.

**(3) The vernacular warning — closest thing to a transfer warning (p. 1289, verbatim):**
> "researchers should be mindful of these multivalences, particularly when developing dictionaries in other languages **or even other vernaculars within English (e.g., internet discourse).**"

They name a within-English register/vernacular problem. They do not extend it to "a dictionary validated on personal writing applied to marketing copy," but that is the same class of problem.

**(4) Their examples show domain-built dictionaries by construction, without comment:**
- Loughran and McDonald Sentiment (Table 1): "Word lists for textual analysis in **financial analyses**... **Dictionary was constructed from all 10k documents from 1994 to 2014.**" — a domain-built sentiment dictionary, 85,132 words.
- VADER: "includes... special characters such as emoticons and cultural acronyms (e.g., LOL), **which makes it advantageous for social media jargon.**" — an explicit domain-fit claim.
- Diction: "developed to study public communication such as political speeches."
- Body Type, Orders of Worth, Policy Position, Environmental — all domain-specific.

**(5) The one procedural requirement that functions as a transfer check (p. 1288, verbatim):**
> "To ensure construct validity, however, **it is crucial to examine how these constructs are expressed in the text during post-measurement validation.**"

Said of theoretically developed dictionaries (from PANAS-type scales). **INFERENCE (mine, flagged):** this sentence is the paper's implicit answer to domain transfer — a dictionary derived from a scale/theory built elsewhere is only construct-valid for your corpus once you have checked, in your corpus, that the construct is actually expressed by those words. Applying that to us: any borrowed word list (or borrowed weighting scheme) must clear the 70%-alpha or 80%/10% hit-rate gate **on our own marketing-copy corpus**, not on the corpus it was built on. The paper does not say this in so many words.

**(6) Reference-corpus benchmarking (p. 1291–1292, quoted in 5e)** — comparing your corpus's frequencies against the Corpus of American English or Brown Corpus is the only cross-corpus normalisation they offer, and it is about "typical usage in English," not about domain-specific base rates.

**(7) Not present anywhere:** any discussion of function-word base rates differing by genre or register; any warning that formality/CDI-type indices calibrated on one genre may shift baseline in another; any recommendation to re-estimate per-domain norms.

---

## TARGET 8 — TOOLS AND DICTIONARIES NAMED AND ASSESSED

### 8a. What they say about LIWC specifically (every mention, verbatim)

**Table 1 entry (p. 1285):** LIWC, under "General": "A broad dictionary to measure parts of speech, but also psychological and social categories and processes." Example categories: "Sadness, negative emotion, overall affect, verb, and past focus." Year 2015. **6,400 words. 13 categories, 68 subcategories.** Citation: Pennebaker et al. 2015.

**Figure 1:** LIWC is the first named exemplar in the leaf node "Apply dictionary (LIWC, VADAR, etc.)" — i.e. LIWC is presented as the default off-the-shelf choice.

**Construct-validity assessment (p. 1288):**
> "While some dictionaries, like LIWC, are based on existing psychometrically tested scales such as PANAS (Positive and Negative Affect Schedule)... **However, a dictionary like LIWC bases affect measurement on underlying psychological scales, which may provide tighter construct validity.**"

That is the paper's substantive verdict on LIWC: **it has tighter construct validity than survey/human-score-derived alternatives because its affect categories are anchored to established psychological scales.**

**As a source of validated categories (p. 1288):**
> "In addition to standardized dictionaries for measuring sentiment, there are a range of psychometrically tested dictionaries for concepts like construal level (Snefjella and Kuperman 2015), **cognitive processes, tense, and social processes (LIWC; Pennebaker, Francis, and Booth 2001)**."

**As a convergent-validity instrument (p. 1294):**
> "one could measure construal level using a semantics-based dictionary (Snefjella and Kuperman 2015) **or through pragmatic markers available through LIWC.**"

**As a component of VADER (p. 1288):**
> "VADER (Hutto and Gilbert 2014) **includes the word banks of established tools like LIWC, ANEW, and GI**, as well as special characters such as emoticons and cultural acronyms (e.g., LOL)."

**As a program (p. 1286):**
> "WordStat (Péladeau 2016), **Linguistic Inquiry and Word Count (LIWC; Pennebaker, Francis, and Booth 2007)**, Diction (North, Iagerstrom, and Mitchell 1999), Yoshikoder (Lowe 2006), and Lexicoder (Daku, Young, and Soroka 2011) are all commonly used programs for dictionary-based analysis, although it is also possible with more advanced packages such as R and Python."

**Implicitly criticised (p. 1291):** in the word-embedding discussion —
> "The categories taken from large amounts of previously observed data can be more comprehensive as well as **more granular than the categories specified by existing dictionaries such as LIWC's sentiments.**"

**NOT discussed anywhere:** LIWC's Analytic / Clout / Authentic / Tone summary variables; LIWC's licensing or EULA; the ~.15–.20 dictionary-vs-self-report correlation ceiling. Those are absent. Our validity-ceiling figure comes from LIWC's own manual, not from this paper.

### 8b. Table 1 — STANDARDIZED DICTIONARIES (pp. 1285–1286), transcribed in full

Every row and cell preserved. Section headers (Consumer / General / Psychological / Sentiment / Sociological) shown as they appear in the "Dictionary" column.

| Dictionary | Description | Example categories | Year | No. of words | No. of categories | Citation |
|---|---|---|---|---|---|---|
| **Consumer** | | | | | | |
| Authenticity | A weighted word list used to measure authenticity developed from 35 participants | NA | 2013 | 90 | 1 | Kovács et al. 2013 |
| Brand Personality | Word list to measure Aaker's (1997) five traits of brand personality | Sincerity, excitement, competence, sophistication, ruggedness | 2006 | 833 | 5 | Opoku et al. 2006 |
| Environmental | Measures value systems related to discussion of the natural environment | Aesthetic, utilitarian, life support, moral | 1995 | 612 | 4 | Xu and Bengston 1997 |
| **General** | | | | | | |
| LIWC | A broad dictionary to measure parts of speech, but also psychological and social categories and processes | Sadness, negative emotion, overall affect, verb, and past focus | 2015 | 6,400 | 13 categories, 68 subcategories | Pennebaker et al. 2015 |
| Diction | Measures verbal tone, developed to study public communication such as political speeches | Certainty, activity, optimism, realism, commonality | 2015 | 10,000 | 5 categories, 36 subcategories | Yadav et al. 2007; Zachary et al. 2011 |
| Roget | Word list based on Roget's (1911) thesaurus, which includes six broad categories such as words related to space or matter | Space matter, intellectual facilities, voluntary powers, spiritual or moral powers | 1999 | 100,685 | 6 categories, 1,042 subcategories | Roget 1911; Yarowsky 1992 |
| WordNet | A large lexical dictionary that categories a variety of objects, feelings, and processes | Feeling, adverbs, possession, animal | 2005 | 117,659 synsets; 147,278 unique words | 44 | Fellbaum 2005; Miller 1995 |
| Harvard IV Psychological Dictionary | A large dictionary that captures a wide variety of semantic and pragmatic aspects of language as well as individually relevant and institutionally relevant words | Positive, negative, active, passive, pleasure, pain, virtue, vice, economy, legal, academic | 1977 | 11,789 | 184 | Stone 1966 |
| Values | Often referred to as "Lasswell's dictionary," this word list contains words associated with deference and welfare; it is often combined with the Harvard IV | Power, respect, affiliation, wealth, well-being | 1969/1998 | 10,628 | 8 categories, 68 subcategories | Lasswell and Namenwirth 1969 |
| **Psychological** | | | | | | |
| Concreteness | A weighted word list to measure concreteness based on 4,000 participants' ratings of the concreteness of many common words | NA | 2013 | 37,058 words and 2,896 two-word expressions | 8 | Brysbaert et al. 2014 |
| Regressive Imagery Dictionary | Measures words associated with Martindale's (1975) primary or secondary processes | Need, sensation, abstract thought | 1975, 1990 | 3,200 | 43 | Martindale 1975 |
| Communication Vagueness | Measures vagueness in verbal and written communication | Anaphore, probability and possibility, admission of error, ambiguous designation | 1971 | 196 | 10 | Hiller 1971 |
| Body Type | Operationalizes Fisher and Cleveland's (1958) theory of self-boundary strength | Transparency, container, protective surface | 2006 | 515 | 12 | Wilson 2005 |
| **Sentiment** | | | | | | |
| Loughran and McDonald Sentiment | Word lists for textual analysis in financial analyses. Each word is labeled with sentiment categories, whether the word is an irregular verb, and number of syllables. Dictionary was constructed from all 10k documents from 1994 to 2014. | Negative, positive, uncertainty, litigious, modality | 2014 | 85,132 | 9 | Loughran and McDonald 2014 |
| VADER | A dictionary- and rule-based tool for measuring sentiment | Negative, neutral, positive, compound | 2015 | 9,000 | 4 | Hutto and Gilbert 2014 |
| ANEW | Affective ratings of everyday words based on surveys | Pleasure, pain, arousal, dominance | 1999 | 1,033 | 4 | Bradley and Lang 1999 |
| Senti WordNet | A large sentiment dictionary based on the WordNet dictionary. Each mark is marked by a positive sentiment and negative sentiment score | Positive sentiment, negative sentiment, objective language | 2010 | 117,659 synsets | 3 | Baccianella et al. 2010 |
| **Sociological** | | | | | | |
| Orders of Worth | Operationalizes Boltanski and Thevenot's (2006) orders of worth | Civic, market, industrial, spiritual, and domestic orders of worth | 2012 | 344 | 5 | van Bommel 2014; Weber 2005 |
| Policy Position | Measures political position in public policy or other politically oriented texts | Liberal, conservative, pro-environment, con-environment | 2000 | 415 | 19 | Laver and Garry 2000 |

Nothing omitted from Table 1. Note the "Concreteness" row is printed at the end of page 1285 under the "Psychological" header and the remaining Psychological rows continue on page 1286; I have merged them under one header. Note also the internal inconsistency in the paper's own citations: the Table 1 Concreteness row says "2013" in the Year column but cites Brysbaert et al. **2014**; the Values row says "1969/1998" and cites Lasswell and Namenwirth 1969 while the body text cites "Lasswell and Leites 1949; Namenwirth and Weber 1987." Reproduced as printed.

### 8c. Software named (p. 1286, verbatim)

> "A word processing program is used to prepare the text files, an analysis program is needed to count the words, and a statistical package is often necessary to analyze the output. **WordStat (Péladeau 2016), Linguistic Inquiry and Word Count (LIWC; Pennebaker, Francis, and Booth 2007), Diction (North, Iagerstrom, and Mitchell 1999), Yoshikoder (Lowe 2006), and Lexicoder (Daku, Young, and Soroka 2011)** are all commonly used programs for dictionary-based analysis, although it is also possible with more advanced packages such as **R and Python**."

Data-handling tools (p. 1284): "the base, quanteda, and tm packages in R, or Python's natural-language processing toolkit, **NLTK**."
Web scrapers (p. 1282): Newsprosoft 2012; Pagescrape 2006; Velocityscape 2006; Wilson 2009. Archives: ProQuest; Factiva.
Embeddings (p. 1291): "pretrained layers such as **word2vec** by Google (Mikolov et al. 2013) or **GloVe** by Stanford University (Pennington, Socher, and Manning 2014)."

### 8d. Assessments of specific sentiment tools (p. 1288, verbatim)

VADER, with the one accuracy figure in the methods discussion:
> "VADER (Hutto and Gilbert 2014) includes the word banks of established tools like LIWC, ANEW, and GI, as well as special characters such as emoticons and cultural acronyms (e.g., LOL), which makes it advantageous for social media jargon. Additionally, VADER's model incorporates syntax and punctuation rules, and is validated with human coding, **making its sentence prediction 55–96% accurate, which is on par with Stanford Sentiment Treebank**, a method that incorporates a more complex computational algorithm (Hutto and Gilbert 2014)."

ANEW:
> "others, such as ANEW (Bradley and Lang 1999), have been created based on previous classification applied to offline and/or online texts and human scoring of sentences (Nielsen 2011)."

Sentiment dictionaries listed (p. 1288):
> "Sentiment, for example, has been measured using many dictionaries: Linguistic Inquiry Word Count (LIWC), ANEW (Affective Norms for English Words), the General Inquirer (GI), SentiWordNet, WordNet-Affect, and VADER (Valence Aware Dictionary for Sentiment Reasoning)."

### 8e. Note on Aaker brand personality

Table 1 lists the Opoku et al. (2006) Aaker brand-personality dictionary (833 words, 5 categories) **without any critical assessment** — it appears as a legitimate standardized "Consumer" dictionary. The paper offers **no critique of Aaker brand personality**. Our project's refusal of Aaker is therefore a position the paper neither supports nor contradicts; it simply catalogues the dictionary as available.

---

## Other numbers in the paper worth having on record

| Number | Verbatim context |
|---|---|
| **~40%** | "In fact, about 40% of language is composed of these functional markers (Zipf 1932)." (p. 1280) — the theoretical justification for a function-word-centred tool. |
| 51–72% → 60–75% | "by incorporating dyadic interaction versus analyzing senders and receivers in isolation, Jurafsky et al. (2009) improve accuracy in their identification of flirtation, awkwardness, and friendliness from a range of 51–72% to 60–75%, with the prediction for women being the most improved." (p. 1281) |
| 10% | "some platforms like Twitter offer access to a 10% random sample of the full 'firehose'" (p. 1282) |
| 4% | Google Books is "4% of what has been published" (Michel et al. 2011) (p. 1281) |
| 350,000 | "Tirunillai and Tellis (2014) analyze 350,000 consumer reviews with LDA" (p. 1291) |
| 12,000 | Anderson and Simester (2014) "identify a set of product reviews that are written by 12,000 'users' who did not seem to have purchased the products" (p. 1293) |
| 2GB | "some 32-bit text software caps the file size at 2GB" (p. 1283) |

---

## Summary of documented ABSENCES (what our touchstone does NOT give us)

1. **No domain-transfer section.** No treatment of validity when a dictionary crosses genres/registers. The closest is a within-English "vernaculars" warning and the general instruction to re-check construct expression in your own corpus at post-measurement validation.
2. **No face validity, no content validity, no criterion validity** — those terms never appear. Their named set is: internal, external, ecological, construct, convergent, concurrent, discriminant, predictive (plus replicability, reframed).
3. **No scale-reliability guidance for dictionary categories.** No Cronbach's alpha, no internal consistency, no test-retest, no split-half. Reliability is treated purely as human-vs-computer agreement (Krippendorff's alpha ≥70%) and accuracy (hit rate ≥80% / false hit rate <10%).
4. **No minimum-word-count formula.** They state the governing principle ("largely dependent on the base frequency of dictionary or concept-related keywords") and cite others' ad hoc floors (<10 words discarded; 1,000 words/person; 500 words/person with 4,000 users). No 336, no 654, no 25,000.
5. **No aggregation hazard warning.** No ecological fallacy, no Simpson's paradox, no per-document-mean vs. pooled-rate discussion. Their aggregation guidance is purely operational (store finest-grain, roll up later).
6. **No formula for comparing two corpora of unequal size directly.** Percent-of-words, tf-idf, reference-corpus benchmarking, and prior-informed log-odds are offered; no size-correction.
7. **No discussion of LIWC's Analytic/Clout/Authentic/Tone summary variables**, and no discussion of LIWC licensing.
8. **No critique of Aaker brand personality** — it is listed as a legitimate dictionary.
9. **The web appendix demonstration is not in this PDF.** Any worked numbers from it are unavailable.
