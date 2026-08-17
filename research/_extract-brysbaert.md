# Extraction: Brysbaert, Warriner & Kuperman (2013/2014) — Concreteness ratings for 40 thousand generally known English word lemmas

**Source file:** `<PAPERS_DIR>/Brysbaert-BRM-2013.pdf`
**Citation as printed:** Behav Res, DOI 10.3758/s13428-013-0403-5. e-ISSN 1554-3528. "Published online: 19 October 2013". Journal cover on the offprint page 1 reads "VOLUME 45, NUMBER 3 ■ SEPTEMBER 2013".
**PDF identity:** 10 pages. This is a **Springer "Author's personal copy" e-offprint**, not the publisher's final web PDF. Every page 3–10 carries the running header "Author's personal copy". Page 1 = Springer offprint cover, page 2 = Springer copyright notice page, pages 3–10 = the article.
**Extraction method:** `pdftotext -layout`, `pdftotext` (raw), `pdftotext -f N -l N`, `pdftotext -bbox`, direct `Read` of pages 1–3 and 6–9 as images, plus raw PDF-object inspection (`/URI` annotations, XMP metadata, `/Annots` arrays mapped to the `/Type/Pages` `/Kids` order) to confirm absences.

---

## TARGET 1 — LICENCE / TERMS OF USE / AVAILABILITY

### 1a. Verdict

**There is NO licence in this paper. No Creative Commons statement of any kind. No open-data statement. No "free to use", no "may be redistributed", no terms-of-use clause, no data-availability policy beyond a pointer to Springer-hosted supplementary material.**

I searched: cover page, Springer copyright page, article title block, abstract, footnotes (there are exactly three: `1`, `2`, `3` — all substantive, none licence-related), the "Availability" section, the References, and the raw PDF byte stream + XMP metadata. Grepping the full text for `licen`, `creative commons`, `reuse`, `redistribut`, `freely`, `permission`, `open access` returns **zero hits** other than the Springer boilerplate quoted below. There is **no Acknowledgements section and no Author Note** in this paper (footnote 2 is the only thanks: "We thank an anonymous reviewer for pointing us to this literature."). There is **no appendix**.

### 1b. The exact copyright lines, verbatim

**(i) Article copyright line, page 3 (article p. 1), immediately below the author block:**

> © Psychonomic Society, Inc. 2013

(`pdftotext` renders the © glyph as `#`; the page image confirms it is `©`.)

That is the whole line. It grants nothing. It is a bare assertion of reservation of rights by the Psychonomic Society.

**(ii) Springer e-offprint notice, the entirety of page 2 — verbatim:**

> Your article is protected by copyright and all rights are held exclusively by Psychonomic Society, Inc.. This e-offprint is for personal use only and shall not be self-archived in electronic repositories. If you wish to self-archive your article, please use the accepted manuscript version for posting on your own website. You may further deposit the accepted manuscript version in any repository, provided it is only made publicly available 12 months after official publication or later and provided acknowledgement is given to the original source of publication and a link is inserted to the published article on Springer's website. The link must be accompanied by the following text: "The final publication is available at link.springer.com".

**What this grants:** nothing to a third party. It is a **green open-access self-archiving permission addressed to the authors only** ("If you wish to self-archive **your** article"), covering the *accepted manuscript version* of the *article text*, after a *12-month embargo*, with attribution + link. It says nothing whatsoever about the ratings data. The double period in "Psychonomic Society, Inc.." is in the original.

**(iii) Electronic supplementary material notice, page 3, in the left-column footnote block — verbatim:**

> **Electronic supplementary material** The online version of this article (doi:10.3758/s13428-013-0403-5) contains supplementary material, which is available to authorized users.

**This is the only statement in the paper that bears on obtaining the data, and it is a restriction, not a grant.** The operative phrase is **"available to authorized users"** — i.e. Springer subscribers/entitled users. The DOI in this sentence is a live hyperlink in the PDF (`/URI(http://dx.doi.org/10.3758/s13428-013-0403-5)`, annot object 328, PDF page 3).

**(iv) The "Availability" section, page 8 (article p. 6) — verbatim, complete:**

> **Availability**
>
> The data discussed in the present article are available in an Excel file, provided as supplementary materials. The file contains eight columns:
>
> 1. The word
> 2. Whether it is a single word or a two-word expression
> 3. The mean concreteness rating
> 4. The standard deviation of the concreteness ratings
> 5. The number of persons indicating they did not know the word
> 6. The total number of persons who rated the word
> 7. Percentage participants who knew the word
> 8. The SUBTLEX-US frequency count (on a total of 51 million; Brysbaert & New, 2009)

That is the *entire* Availability section. **It contains no licence, no terms, no URL, and no permission.** It is a file-format description.

### 1c. Interpretive note (marked as MY INFERENCE, not the paper's statement)

The three-way combination — "all rights are held exclusively by Psychonomic Society, Inc.", data delivered as Springer **Electronic Supplementary Material**, and ESM gated to **"authorized users"** — means the paper's own chain of custody puts the ratings file under **Springer/Psychonomic Society all-rights-reserved**, with access (not reuse) conditioned on subscription entitlement. Combined with the already-verified absence of any Creative Commons statement on the authors' distribution page, **the paper closes the door: there is no documented reuse grant for this dataset from either channel.** This is a documented absence of permission, not a permissive default.

---

## TARGET 2 — WHERE THE DATA IS SAID TO LIVE

**No URL, no repository, no OSF/Dataverse/GitHub/institutional link is given for the concreteness ratings anywhere in the paper.**

The paper says only: "available in an Excel file, provided as **supplementary materials**" (Availability section, p. 8) and "The online version of this article (doi:10.3758/s13428-013-0403-5) contains supplementary material" (p. 3).

Raw-PDF confirmation: the words "supplementary materials" in the Availability section are hyperlinked, but the annotation is a **dangling internal named destination, not a URL** — annot object 191 on PDF page 8 is `<</F 4/Type/Annot/Dest(HypMOESM1)/Border[0 0 0]/Subtype/Link/Rect[405.411011 217.134003 504.509979 227.112015]>>`. The name `HypMOESM1` occurs exactly once in the whole file (in that annotation) and is **never defined**, so the link resolves to nothing in this offprint.

**Complete list of every URL embedded anywhere in the PDF** (all 7 `/URI` annotations, deduplicated to 5 distinct targets, mapped to page order):

| PDF page | URL | What it is |
|---|---|---|
| 3 | `http://dx.doi.org/10.3758/s13428-013-0403-5` | the paper's own DOI, in the ESM notice |
| 6 | `http://personalpages.manchester.ac.uk/staff/louise.connell/lab/norms.html` | **Lynott & Connell's** perceptual-strength norms (not this paper's data) |
| 9 | `http://dx.doi.org/10.1371/journal.pone.0067090` | reference DOI (Ghio et al. 2013) |
| 9 | `http://dx.doi.org/10.3389/fpsyg.2010.00174` | reference DOI (Keuleers et al. 2010) |
| 9 | `http://dx.doi.org/10.1371/journal.pone.0029484` | reference DOI (Kloumann et al. 2012) |

The **only** third-party data URL the paper prints in running text is Lynott & Connell's, quoted verbatim from p. 6: "downloaded on May 1, 2013 from http://personalpages.manchester.ac.uk/staff/louise.connell/lab/norms.html".

**No `ugent.be` URL, no `crr.ugent.be`, no author-lab link for the concreteness data appears in the paper.** (Note: `marc.brysbaert@ugent.be` appears as an *email address* in the author affiliation block, p. 3. That is the paper's only pointer to the authors, and footnote 1 says: "Indeed, M.B. would appreciate receiving suggestions of missing words that should have been included.")

---

## TARGET 3 — THE NORMS THEMSELVES

### 3a. How many lemmas exactly

| Quantity | Value (verbatim) | Where |
|---|---|---|
| **Released ratings — single words** | **37,058** English words | Abstract; "Final list", p. 6 |
| **Released ratings — two-word expressions** | **2,896** two-word expressions | Abstract; "Final list", p. 6 |
| **Released total** | **"a total of 39,954 stimuli"** | "Final list", p. 6; also Fig. 1 caption "(N =39,954)" |
| Stimuli **presented** — words | 60,099 English words | Materials, p. 5 |
| Stimuli **presented** — two-word expressions | 2,940 two-word expressions | Materials, p. 5 |
| Stimuli **presented** — total lemma list | "a list of **63,039** English lemmas" | Introduction, p. 4 |

So the title's "40 thousand" = 39,954. Attrition from 63,039 → 39,954 is the 85 %-known cutoff; the Discussion (p. 8) states "such a big list contains about **one third** of words not known to enough native speakers to warrant further inclusion in rating studies".

Examples of the two-word expressions given in the paper: *zebra crossing*, *zoom in* (Abstract); *eye drops*, *insect repellent*, *lawn mower* (compound nouns); *give away*, *give in*, *give up* (phrasal verbs).

### 3b. Rating scale — endpoints and labels, verbatim

**5-point scale.** The scale as printed to participants (p. 5), transcribed exactly:

| Abstract (language based) | | | Concrete (experience based) |
|---|---|---|---|
| 1 | 2 | 3 | 4 &nbsp;&nbsp;&nbsp;&nbsp; 5 |

(The original is a single anchored row: the label "Abstract (language based)" sits over `1`, "Concrete (experience based)" sits over `4 5`, with `1 2 3 4 5` beneath. Plus the line: "N = I do not know this word well enough to give a rating.")

Fig. 1's caption gives the endpoint labels for the *data*: "**1=very abstract (language-based), 5=very concrete (experience-based)**".

Key instruction wording, verbatim (p. 5):
- "We want you to indicate how concrete the meaning of each word is for you by using a **5-point rating scale going from abstract to concrete**."
- "A **concrete** word comes with a **higher** rating and refers to something that exists in reality; you can have immediate experience of it through your senses (smelling, tasting, touching, hearing, seeing) **and the actions you do**."
- "An **abstract** word comes with a **lower** rating and refers to something you cannot experience directly through your senses or actions. Its meaning depends on language."
- "Please indicate when you don't know a word by using the letter N (or n)."

Rationale for 5 points, verbatim: "We used a 5-point rating scale based on Laming's (2004) observation that **5 is the maximum number of categories humans can distinguish consistently**."

### 3c. Raters and ratings per word

| Quantity | Value (verbatim) | Where |
|---|---|---|
| Participants (abstract wording) | "obtained from **over 4,000 participants**" | Abstract |
| Valid workers | "These data came from **4,237 workers**" | Results, p. 6 |
| Assignments completed | "completing **6,076 assignments**" | Results, p. 6 |
| Total ratings collected | "Altogether **2,385,204** ratings were collected." | Results, p. 6 |
| Numeric ratings retained | "**1,676,763** were numeric ratings" | Results, p. 6 |
| "word not known" responses retained | "**319,885** were 'word not known' responses" | Results, p. 6 |
| Target per list | "We aimed at **30 respondents per list**." | p. 6 |
| Achieved floor | "missing values due to subsequent exclusion criteria resulted in some words having **less than 20 valid ratings**. Several of the lists were reposted until the vast majority of words reached **at least 25 observations per word**." | p. 6 |
| Working average used for the cutoff | "an **average of 25 raters**" | Final list, p. 6 |
| Design | "**210 lists of 300 words**. Each list additionally included **10 calibrator words** and **29 control words**." | p. 5 |
| Recruitment | Amazon Mechanical Turk; "Responders were restricted to those who self-identified as **current residents of the U.S.**" | p. 5 |
| Pay / duration | "assignments were completed in approximately **14 min**. Participants received **75 U.S. cents** per completed assignment." | p. 6 |
| Data collection window | "began **January 25, 2013** and was completed by **mid April 2013**." | p. 6 |
| Gender | "more valid data from **female participants (57 %)** than from male participants" | p. 6 |
| Age | "**1,542 (36 %)** were of the typical student age (17–25 years old) and **40 (1 %)** were older than 65 years" | p. 6 |

The 10 calibrator words, verbatim: *shirt, infinity, gas, grasshopper, marriage, kick, polite, whistle, theory, sugar*.

Data trimming, verbatim (p. 6): "**Around 4 %** of the data were removed due to missing responses, lack of variability in responses (i.e., providing the same rating for all words in the list), or the completion of fewer than 100 ratings per assignment. Further cleaning involved lists for which the correlation with the MRC ratings of the control words was between − .5 and .2. (The ones with correlations below − .5 were assumed to come from participants who misunderstood the instructions and used the opposite ordering; these scores were converted. This was the case for **149 assignments or 2.5 %** of the total number.) Nonnative English speakers were also removed. Finally, assignments for which the correlation across the entire list was **less than .1** with the average of the other raters were removed."

### 3d. Inclusion criterion — "known to 85 % of raters": **VERIFIED, with a precision**

Verbatim, "Final list", p. 6:

> Because ratings are only useful for well known words, we used a **cutoff score of 85 % known**. In practice, this meant that **not more than 4 participants out of the average of 25 raters** indicated that they did not know the word well enough to rate it. This left us with a list of 37,058 words and 2,896 two-word expressions (i.e., a total of 39,954 stimuli).

Abstract wording, verbatim: "The reported data set is a subset of a comprehensive list of English lemmas and contains **all lemmas known by at least 85 % of the raters**."

So your note is correct: **≥ 85 % known**, operationalised as ≤ 4 "don't know" out of ~25 raters. Note the criterion is per-word "known", *not* a rating-count threshold — the released file ships column 7 ("Percentage participants who knew the word") so a stricter cutoff can be applied downstream.

### 3e. Distribution shape (relevant to any thresholding you do)

The paper states the concreteness distribution is **bimodal**: "the distribution of concreteness ratings is bimodal, with separate peaks for concrete and abstract words, whereas ratings on a single, quantitative dimension usually are unimodal, with the majority of observations in the middle (Della Rosa et al., 2010; Ghio, Vaghi, & Tettamanti, 2013). As Fig. 1 shows, **the bimodality of the distribution is true even for the large data set we collected, although it seems to be less extreme** than reported by Della Rosa et al."

*Reading off the Fig. 1 chart (explicitly flagged: this is my read of a histogram, not a printed number)*: y-axis "Frequency" ticks at 0 / 2000 / 4000 / 6000; the tallest bar is just above 2 on the x-axis at roughly 6,000+, with a secondary rise toward 4–5 at roughly 4,000; the bin at 1 is lowest (~1,000). No bin counts are printed in the paper.

---

## TARGET 4 — RELIABILITY

**There is NO split-half reliability figure, NO odd–even reliability, NO Cronbach's alpha, NO intraclass correlation, and NO inter-rater agreement statistic reported anywhere in this paper.** Grepping the full text for `reliab`, `split`, `odd-even`, `consistenc`, `cronbach`, `alpha`, `ICC` yields only the single sentence below. This is a real gap: unlike the companion Warriner et al. valence/arousal/dominance paper, this one reports no internal-consistency estimate.

The paper's only reliability *claim*, verbatim (Discussion, p. 7), substitutes the MRC convergent correlation for a reliability coefficient:

> The high correlation between our ratings and those included in the MRC database (r =.92) attests to both the **reliability** and the validity of our ratings (for similar findings with AMT vs. lab-collected ratings, see also Kuperman et al., 2012; Warriner et al., in press).

Two adjacent quantities exist but are **not** reliability estimates and should not be reported as such:
1. The **exclusion rule** "assignments for which the correlation across the entire list was less than .1 with the average of the other raters were removed" (p. 6) — a floor on rater–consensus agreement, not a measured reliability.
2. The released file's **column 4, "The standard deviation of the concreteness ratings"** — per-word dispersion, from which a per-word reliability proxy could be built, but the paper computes none.

---

## TARGET 5 — CORRELATION WITH OTHER NORM SETS

**Yes.** Two comparison sets: the MRC concreteness norms, and Lynott & Connell's perceptual-strength norms.

### 5a. Versus MRC concreteness (Coltheart, 1981) — the headline numbers

| Comparison | Coefficient (verbatim) | N (verbatim) | Where |
|---|---|---|---|
| Ours vs. MRC concreteness, full overlap | **r = .919** | **3,935 overlapping words** | Validation, p. 6 |
| Ours vs. MRC concreteness, restricted to the Lynott & Connell subset | **r = .898** | **N = 615** | Validation, p. 6 |
| Same, as restated in the Discussion | **r = .92** | — | Discussion, p. 7 |

Verbatim, p. 6: "There were 3,935 overlapping words (the nonoverlapping words were mostly words not known to a substantial percentage of participants in our study, inflected forms, and words differing in spelling between British and American English). **The correlation between both measures was r =.919**, which is surprising given that our instructions emphasized—to a larger extent than the MRC instructions—the importance of action-related experiences."

Verbatim, p. 6: "Of the 1,001 words for which ratings were available, 615 had concreteness ratings in the MRC database and in our database. **The correlation between the two concreteness ratings was very similar to that of the complete database (r =.898, N =615).**"

Discussion, p. 7: "The fact that our concreteness ratings are **very similar to the existing norms** (albeit for a much larger and more systematically collected stimulus sample) means that other criticisms recently raised against the ratings apply to our data set as well."

**Substitutability read (flagged as MY INFERENCE):** at r = .919 on ~3,935 words, the two sets are near-interchangeable *on their overlap*. The blocker is coverage, not correlation — the paper states MRC has concreteness for **4,292 words** and imageability for **8,900 words** (Introduction, p. 4), against 39,954 here. Any MRC substitution buys open-ish provenance at roughly a 10× coverage loss, and MRC's own licence status is not addressed by this paper.

### 5b. Table 3 (p. 7) — versus Lynott & Connell perceptual strength — transcribed in full

**Table 3** Correlations between concreteness ratings and the perceptual strength ratings collected by Connell and Lynott (2009, in press)

| | Concreteness_Our | Concreteness_MRC |
|---|---|---|
| Auditory strength | −.259** | −.234** |
| Gustatory strength | .023 | .054 |
| Haptic strength | .410** | .364** |
| Olfactory strength | .187** | .243** |
| Visual strength | .449** | .399** |
| Maximal strength | .495** | .440** |

`** p <.001`

(Complete table, all 12 cells transcribed. Note the table caption in the original reads "Connell and Lynott (2009, in press)" while the References list the 2009 and in-press papers under "Lynott, D., & Connell, L." — the author-order inversion is the original's.)

Ratings source and date, verbatim: "downloaded on May 1, 2013 from http://personalpages.manchester.ac.uk/staff/louise.connell/lab/norms.html". Lynott & Connell (2009) = "Modality exclusivity norms for 423 object properties"; Lynott & Connell (in press) = "Modality exclusivity norms for 400 nouns". The overlap pool was "**1,001 words** for which ratings were available".

Interpretation, verbatim (p. 7): "both concreteness ratings **correlate best with haptic and visual strength** and show a **negative correlation with auditory strength**." And in the Discussion: "**Gustatory strength was not taken into account and auditory strength even correlated negatively**, because words such as *deafening* and *noisy* got low concreteness ratings (**1.41** and **1.69**, respectively) but high auditory strength ratings (**5.00** and **4.95**). Apparently, raters cannot take into account several senses at the same time (Connell & Lynott, 2012)."

### 5c. Table 2 (p. 7) — largest MRC-vs-ours residuals — transcribed in full

Useful as a concrete list of items where the norm is unstable across ambiguous senses. **MRC values are on the MRC integer scale (100–700); "OUR" values are on the 1–5 scale** — the scale difference is not stated in the table or its caption; I am inferring it from the value ranges. Do not treat MRC and OUR columns as comparable magnitudes.

**Table 2** Differences between the MRC ratings and the present ratings of concreteness: The 20 words with the largest negative and positive residuals

| Words much lower in our ratings — WORD | MRC | OUR | Words much higher in our ratings — WRD | MRC | OUR |
|---|---|---|---|---|---|
| concern | 509 | 1.70 | site | 408 | 4.56 |
| general | 408 | 1.62 | on | 262 | 3.25 |
| originator | 491 | 2.52 | stop | 308 | 3.68 |
| outsider | 468 | 2.33 | grate | 432 | 4.82 |
| patient | 487 | 2.50 | flow | 311 | 3.72 |
| chic | 454 | 2.26 | lighter | 400 | 4.53 |
| master | 498 | 2.63 | himself | 285 | 3.50 |
| conspirator | 464 | 2.37 | pour | 356 | 4.14 |
| dreamer | 442 | 2.19 | devil | 274 | 3.41 |
| gig | 525 | 2.89 | sear | 292 | 3.59 |
| ally | 485 | 2.61 | their | 257 | 3.34 |
| gloom | 399 | 1.86 | precipitate | 350 | 4.19 |
| mortal | 406 | 1.96 | facility | 279 | 3.58 |
| religion | 375 | 1.71 | dozen | 396 | 4.66 |
| equality | 342 | 1.41 | month | 345 | 4.20 |
| buffer | 509 | 2.89 | can | 365 | 4.55 |
| connoisseur | 483 | 2.70 | drop | 320 | 4.21 |
| evaluate | 388 | 1.85 | logos | 299 | 4.41 |
| forelock | 565 | 3.28 | tush | 287 | 4.45 |
| earl | 500 | 2.85 | concert | 252 | 4.35 |

(Complete table: 20 rows × 2 halves, all 80 cells transcribed. The column header "WRD" for the right-hand half is the original's typo for "WORD".)

Paper's gloss, verbatim: "when we look at the stimuli with the largest residuals between MRC and our ratings (Table 2), we see that they are **more understandable as the outcome of different interpretations of ambiguous words** than as differences between perception and action."

Other individual values stated in the Discussion (p. 8): *myth* concreteness **2.17** vs. perceptual strength **4.06**; *atom* concreteness **3.34** vs. perceptual strength **1.37**; *loving* **1.73** vs. *sailing* **4.17**.

### 5d. Other norm sets mentioned but NOT correlated

No coefficient is reported against: MRC **imageability** (8,900 words — mentioned as existing, never correlated); Della Rosa et al. (2010) Italian mode-of-acquisition norms; Ghio et al. (2013); Rubin (1980); Clark & Paivio (2004); Spreen & Schulz (1966); Paivio, Yuille & Madigan (1968); Altarriba et al. (1999); Schock et al. (2012); Stadthagen-Gonzalez & Davis (2006); Warriner et al. valence/arousal/dominance. **Documented absence.**

### 5e. Table 1 (p. 6) — participant education, transcribed in full (for completeness; not a target)

**Table 1** Distribution of the educational levels of the valid respondents

| Level | N |
|---|---|
| Some high school | 46 |
| High school graduate | 355 |
| Some college–no degree | 1,438 |
| Associates degree | 442 |
| Bachelors degree | 1,389 |
| Masters degree | 422 |
| Doctorate | 112 |
| Educational level not specified | 33 |

(Sums to 4,237 = the stated worker count. Complete table.)

---

## TARGET 6 — GUIDANCE ON APPLYING THE NORMS TO A TEXT

**ABSENT. Completely.** The paper gives **no** guidance on:
- averaging concreteness over the words of a document or utterance;
- handling out-of-vocabulary / unlisted words;
- weighting by word frequency;
- lemmatisation of running text before lookup;
- handling word-sense ambiguity in application (it is *diagnosed* via Table 2 residuals but no remedy is offered);
- minimum text length, sampling, or any normalisation.

This is a **norming-study report**, not an analysis method. Its stated purpose is word-level psycholinguistic research: "it provides researchers with values of an existing, much researched variable for an exhaustive word sample" and "It can be used in future research as a reference list of generally known English lemmas."

The only application-adjacent facts, and they are properties of the *list*, not instructions:

1. **Lemma-level, no inflections, no proper names.** "This list does not contain proper names or inflected forms." (p. 4) Inflected forms were resolved by POS-frequency: "The simplest criterion to disambiguate such cases is to verify whether the word is used more often as an adjective/noun than as a verb form." *Implication (MY INFERENCE): running text must be lemmatised before lookup, or inflected tokens will be OOV.*
2. **Both singular and plural retained where the plural dominates or diverges in meaning.** "some nouns are used more frequently in plural form than in singular form (e.g., *eyes*) or have different meanings in singular and plural (*glasses*, *aliens*). For these words, **both forms were included**." (p. 4) *Implication (MY INFERENCE): aggressive lemmatisation can destroy a real distinction the norms encode.*
3. **Multiword entries exist and must be matched before single-word tokenisation** if you want them: 2,896 two-word compound nouns and phrasal verbs.
4. **A frequency column ships with the data** — "The SUBTLEX-US frequency count (on a total of 51 million; Brysbaert & New, 2009)" — so frequency weighting is *possible*, but the paper never proposes it.
5. **Frequency is explicitly decoupled from knownness**, which cuts against a frequency-weighted scheme: "our research shows that some of the well-known words have low frequencies, as measured nowadays… Apparently, some words are well known to us because we daily experience the objects they refer to, but we rarely communicate about them, making them rather obscure in language corpora." (p. 8) Examples given: *canola, lollypop, nectarine, nightshirt, thimble, wineglass, bandanna*; *bloodlessness, borrowable, brutalization*; *birdbath, birdseed*.
6. **The construct itself is contested by the authors.** Discussion, verbatim: "concreteness and abstractness may be not the two extremes of a quantitative continuum… but two qualitatively different characteristics", and "concrete and abstract may not be basic level categories but superordinate categories (or maybe even ad hoc categories; Barsalou, 1983)… If true, this criticism implies that **not much information can be gained from concreteness information** and that more fine-grained information is needed about the basic level categories." Also: "collecting a lot of information about a variable **does not by itself make the variable more 'real.'**"

---

## Consolidated absence log (things I looked for and confirmed are not in this paper)

| Looked for | Result |
|---|---|
| Creative Commons statement | **Absent** |
| Any licence/terms-of-use/reuse/redistribution clause for the data | **Absent** |
| Data-availability statement beyond "supplementary materials" | **Absent** |
| A URL or repository for this paper's ratings | **Absent** (only a dangling internal link `Dest(HypMOESM1)`, never defined) |
| Acknowledgements section | **Absent** (only footnote 2 thanking a reviewer) |
| Author Note / funding statement / conflict-of-interest statement / ethics statement | **Absent** |
| Appendix | **Absent** |
| Split-half or any inter-rater reliability coefficient | **Absent** |
| Cronbach's alpha / ICC | **Absent** |
| Correlation with MRC imageability | **Absent** (imageability mentioned, never correlated) |
| Any text-level application guidance (averaging, OOV, frequency weighting) | **Absent** |
| Printed bin counts for Fig. 1 | **Absent** (histogram only) |
| Mean/SD of the concreteness distribution as a whole | **Absent** (per-word SD ships in the file; no aggregate is printed) |
