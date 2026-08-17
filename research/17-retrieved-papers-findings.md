# Consolidated Findings: Seven Retrieved Papers

Six parallel extractors read seven papers end to end. This note records what **changes** as a
result. It does not restate the papers; the per-paper detail lives in the extraction files, and
every claim below points at one of them.

| Paper | Extraction file |
|---|---|
| Humphreys & Wang (2018), *JCR* 44(6):1274–1306 | [`_extract-humphreys.md`](_extract-humphreys.md) |
| Brysbaert, Warriner & Kuperman (2013), *Behav Res Methods* | [`_extract-brysbaert.md`](_extract-brysbaert.md) |
| Pietraszkiewicz et al. (2019), *EJSP* 49(5):871–887 | [`_extract-pietraszkiewicz.md`](_extract-pietraszkiewicz.md) |
| Grieve (2007), *LLC* 22(3):251–270 | [`_extract-grieve.md`](_extract-grieve.md) |
| Cruz, Leonhardt & Pezzuti (2017), *J. Interactive Marketing* 39:104–116 | [`_extract-cruz.md`](_extract-cruz.md) |
| Berger & Milkman (2012), *JMR* 49(2):192–205 | [`_extract-berger-kronrod.md`](_extract-berger-kronrod.md) |
| Kronrod & Danziger (2013), *JCR* 40(4):726–739 | [`_extract-berger-kronrod.md`](_extract-berger-kronrod.md) |

Throughout, statements the papers make are marked as such, and inferences drawn by us or by the
extractors are marked `[OURS]`. Where an extractor reported a target as absent from a paper, that
absence is recorded as a finding, because an absence tells us what we cannot cite.

---

## 1. What changed

Ordered by consequence. Each item is a decision that is different today than it was yesterday.

**1. Our invented validation protocol is replaced by a peer-reviewed one.** Humphreys & Wang give a
quotable acceptance gate for a hand-built dictionary, and it is materially different from what we
wrote in `BRAND_VOICE_METRICS.md` §6. Their gate is Krippendorff's alpha of no lower than 70% per
category *and* averaged across categories, on a subsample of "usually about 20 entries per concept";
or, as an alternative path, a saturation check in blocks of ten instances with "a hit rate of at
least 80% and a false hit rate of less than 10%". Our §6 currently sets a single inter-rater
threshold of α ≥ 0.80 and does not distinguish inter-rater reliability of the human ground truth
from human-versus-tool agreement. Those are two different measurements and the paper only prescribes
the second. Section 3 below transcribes their protocol in enough detail to substitute directly, and
names the two places we intend to keep our own, stricter position.

**2. "Agreement with LIWC" is retired as a validation target.** It was our highest-value unclosed
research gap (`BRAND_VOICE_CAPABILITIES.md` line 351, listed as open question #3). The answer is
that the number does not exist. Pietraszkiewicz et al.'s Study 2 — the field's flagship attempt to
validate an independently built dictionary against LIWC — reports no text-level correlation of any
kind. It reports Jaccard word-list overlap and LSA cosine between dictionary vectors. We were
chasing a statistic nobody has computed. This closes the gap as a documented absence rather than as
an answer, and it removes a validation obligation we could never have discharged while LIWC-free.

**3. Concreteness stays blocked, and the block is now confirmed from both channels.** Brysbaert
contains no licence, no Creative Commons statement, and no reuse grant. Its only availability
statement gates the ratings file to Springer "authorized users" under a notice reserving all rights
exclusively to the Psychonomic Society. `research/18-brysbaert-licence-settled.md` already recorded
this; what is new is that the extraction searched the raw PDF bytes, the XMP metadata, all three
footnotes and every embedded URL and confirmed there is nothing we missed. Section 2 states the
outcome plainly and names the next action.

**4. Cruz does not validate a continuous second-person rate.** This is the single most important
correction to a position we held. `BRAND_VOICE_CAPABILITIES.md` line 258 cites Cruz as
"experimental evidence that second-person use raises involvement and brand attitude" supporting
`second_person_rate`. Their field measure is a **binary presence/absence dummy** thresholded at one
hit, computed on individual Facebook posts averaging **24.39 words**. It is never normalised for
length, and the paper gives zero dose-response evidence. Our citation must narrow to "second-person
presence is an outcome-linked feature worth reporting", and our UI must never imply that more
second-person is better.

**5. Grieve promotes our core feature set from "argued" to "ranked first".** The word-and-punctuation
profile is rank 1 of the 34 best-variant rows across 39 measurement types, and Grieve calls it "the
most accurate individual algorithm tested in this entire study" (p. 262). It also gives us a citable
topic-independence claim for exactly our feature core, and a concrete instruction on punctuation
denominators. `research/19-grieve-feature-ranking.md` covers the ranking; §5 below adds the margin
discipline, the denominator audit, and the late-fusion argument that note did not carry.

**6. Two candidate features drop outright: arousal and figurative language.** Neither Berger &
Milkman nor Kronrod & Danziger provides an automatable operationalisation. Berger's arousal is a
theoretical label applied to four **hand-coded** emotions rated by three raters on a five-point
Likert scale; there is no arousal variable in the 6,956-article corpus at all. Kronrod's
figurativeness is 100% human-rated in all four studies, with no lexicon, no algorithm and no
software named anywhere. Per our own rule that we do not ship a construct we cannot compute, both
drop. This is a cheap deletion made before any implementation cost was incurred.

**7. Report distributions, not means, wherever the underlying quantity is a distribution.** Two
independent sources converge here. Grieve: average word-length ranks 31/34 and average sentence
length 32/34 and 33/34, while the *binned distributions* of the same quantities rank 20/34 and
25/34. Brysbaert: the concreteness distribution is bimodal by the authors' own analysis, so a
document mean is a poor summary — a mean near 3 can come from a text with almost no words rated 3.
`research/19` already flagged the first half; the second half makes it a general principle rather
than a one-off.

**8. Our reliability benchmark for hand-authored categories moves down to α = .60–.64.**
Pietraszkiewicz Table 1 reports Cronbach's alpha of **.64 (Agency) and .60 (Communion)** under
percentage-rate scoring, and **.87 / .86** only under binary presence/absence scoring. Percentage
scoring is what we do and what their own Study 4 does. If we ever ship hand-built content
categories, .60–.64 is the bar to beat, not .86.

**9. tf-idf is the wrong normalisation for our feature class, on the record.** Humphreys & Wang,
p. 1292: "Tf-idf is useful for correcting for infrequently occurring words, but there are other
methods one may want to use to compare differences in frequently occurring words like function
words… eliminating all function words may lead to misleading results." Their prescribed alternative
is Monroe et al. (2009): establish prior benchmarks for expected word frequency across a broad
dataset, then combine the log-odds-ratio method with that prior. Our entire feature set is
closed-class function words and punctuation, i.e. precisely the class they exclude from tf-idf.
This is a stronger and more citable statement of a position we held on intuition.

**10. Our validity-ceiling statement needs scoping, and gains a better citation.** We state
~.15–.20 for dictionary-versus-self-report, sourced to LIWC's own manual. Berger's Appendix
correlation matrix shows LIWC emotionality correlating with human ratings of discrete emotion at
**|r| ≤ .06** (awe −.02, anger .04, anxiety .03, sadness .00). That is *worse* than our stated
ceiling, in a top-tier journal, from a third party. Meanwhile Pietraszkiewicz reports r = .58 and
.52 against human ratings, which is *better*. Both are reconcilable, but only if we say which
construction the ceiling applies to. §7 handles this.

---

## 2. The Brysbaert licence outcome, stated plainly

This gates concreteness, which is our highest-value metric on marketing-outcome evidence (Packard &
Berger 2021, *JCR* 47(5)). The answer is negative and the negative is now well documented.

### What the paper grants

**Nothing, to us.** There is no licence, no Creative Commons statement, no open-data statement, no
terms-of-use clause, and no reuse or redistribution grant anywhere in the ten pages. The extractor
searched the full text for `licen`, `creative commons`, `reuse`, `redistribut`, `freely`,
`permission` and `open access` and found zero hits beyond the Springer boilerplate. The search
covered the cover page, the copyright page, the title block, the abstract, all three footnotes, the
Availability section, the references, the raw PDF byte stream and the XMP metadata. There is no
Acknowledgements section, no Author Note, no funding statement and no appendix in which a grant
could be hiding.

The article copyright line is complete and bare:

> © Psychonomic Society, Inc. 2013

### What the paper does grant, to whom, and why it is irrelevant to us

The Springer e-offprint notice on page 2 reads, verbatim:

> "Your article is protected by copyright and all rights are held exclusively by Psychonomic
> Society, Inc.. This e-offprint is for personal use only and shall not be self-archived in
> electronic repositories. If you wish to self-archive your article, please use the accepted
> manuscript version for posting on your own website. You may further deposit the accepted
> manuscript version in any repository, provided it is only made publicly available 12 months after
> official publication or later and provided acknowledgement is given to the original source of
> publication and a link is inserted to the published article on Springer's website."

Read carefully, this is a green open-access self-archiving permission **addressed to the authors**
("if you wish to self-archive **your** article"), covering the **accepted manuscript version of the
article text**, after a **twelve-month embargo**. It says nothing whatsoever about the ratings data.
It confers nothing on a third party and nothing on the dataset. (The doubled period in
"Psychonomic Society, Inc.." is the original's.)

### The one statement that bears on obtaining the data is a restriction, not a grant

Page 3, in the footnote block:

> "**Electronic supplementary material** The online version of this article
> (doi:10.3758/s13428-013-0403-5) contains supplementary material, which is available to authorized
> users."

"Available to authorized users" means Springer subscribers or otherwise entitled users. It is an
access condition, not a reuse permission.

### The Availability section is a file-format description

Page 8, complete:

> "The data discussed in the present article are available in an Excel file, provided as
> supplementary materials."

followed by an eight-column file listing (word; single-word vs two-word expression; mean
concreteness; SD; number who did not know the word; total raters; percentage who knew the word;
SUBTLEX-US frequency on a total of 51 million). No licence, no terms, no URL, no permission.

### There is no repository, and the one link is broken

No URL, no OSF, no Dataverse, no GitHub, no institutional page for these ratings appears anywhere in
the paper. The words "supplementary materials" in the Availability section *are* hyperlinked, but the
annotation is a dangling internal named destination — annotation object 191 carries
`Dest(HypMOESM1)`, and the name `HypMOESM1` occurs exactly once in the whole file and is never
defined, so it resolves to nothing. The paper contains only five distinct URLs: its own DOI, Lynott
& Connell's perceptual-strength norms page, and three reference DOIs. There is no `ugent.be` or
`crr.ugent.be` link; `marc.brysbaert@ugent.be` appears only as an author email.

### Verdict

`[OURS]` The chain of custody is now fully mapped and it closes rather than opens. All rights are
held exclusively by the Psychonomic Society; the data ships as Springer Electronic Supplementary
Material; that material is gated to authorized users. Combined with the separately verified absence
of any Creative Commons notice on the authors' own distribution page
(`research/15-web-researcher-verification.md` §1), **both channels are confirmed silent on
permission.** This is a documented absence of permission, not a permissive default. It is the same
posture that forced us off LIWC, and it should be treated identically.

### Next action, single and specific

Email **marc.brysbaert@ugent.be** requesting written commercial-use permission, and in the same
email **ask explicitly whether the authors or the Psychonomic Society control reuse of the
supplementary dataset.** That question determines everything: if the answer is the authors, this may
resolve in a week; if the answer is the publisher, the request moves to Springer/Psychonomic Society
and becomes a materially slower path with a lower prior of success. Do not ship concreteness until
that is answered in writing.

### The substitution route, and one new caution on it

MRC remains the alternative and the statistical case for it is strong: Brysbaert's own paper reports
**r = .919 on 3,935 overlapping words**, and **r = .898, N = 615** on the Lynott & Connell subset,
restated in the Discussion as "r = .92". On the overlap the two sets are near-interchangeable. The
trade is coverage: MRC has concreteness for **4,292 words** against Brysbaert's **39,954** (37,058
single words plus 2,896 two-word expressions), roughly a tenfold cut.

Two cautions the earlier note did not carry. First, **this paper says nothing about MRC's own
licence**, which remains unverified in our documents and must be established separately — it is not
a corollary of anything here. Second, `[OURS]` if concreteness ever ships from either source, **every
text-level aggregation decision is ours, not inherited.** The paper gives no guidance on document
means, out-of-vocabulary handling, frequency weighting, lemmatisation of running text or minimum
length. That is a documented absence: it is a norming-study report, not an analysis method. Any
doc-mean, OOV policy or weighting we choose is our own construct and must be documented and
validated as ours, exactly like a hand-authored stance category.

Three further specifics that constrain how a concreteness feature would have to be built:

- **Lemma-level lookup is mandatory.** The list contains "no proper names or inflected forms", so
  unlemmatised running text will be massively out-of-vocabulary. But do not over-lemmatise: both
  singular and plural were deliberately retained where the plural dominates or diverges in meaning
  (*eyes*, *glasses*, *aliens*), so collapsing them destroys a distinction the norms encode.
- **Do not frequency-weight.** The paper explicitly decouples frequency from knownness: "some words
  are well known to us because we daily experience the objects they refer to, but we rarely
  communicate about them, making them rather obscure in language corpora." A SUBTLEX weighting would
  suppress precisely the high-concreteness object words.
- **Word-sense ambiguity is the dominant error mode and it hits commercial vocabulary directly.**
  Table 2's largest MRC-versus-Brysbaert residuals include *site* 4.56, *facility* 3.58, *can* 4.55,
  *drop* 4.21, *logos* 4.41, *general* 1.62, *patient* 2.50, *master* 2.63, *buffer* 2.89. A
  type-level lookup will systematically mis-score brand copy. The paper's own gloss is that these
  residuals are "more understandable as the outcome of different interpretations of ambiguous words
  than as differences between perception and action."

One absence worth recording because it limits what we can claim: **there is no reliability
coefficient for these norms.** No split-half, no odd-even, no Cronbach's alpha, no ICC, no
inter-rater agreement statistic appears anywhere. The paper substitutes the MRC r = .92 and calls it
evidence of "reliability". So we cannot state a reliability figure for any concreteness feature we
build. The per-word SD does ship in column 4, and `[OURS]` gating or down-weighting high-SD words is
available to us — but it must be reported as our own precaution, not as the authors'.

---

## 3. Humphreys & Wang's validation protocol, transcribed for substitution

This is the most directly usable material in the seven papers. It is a *Journal of Consumer
Research* methods article, so it is citable at reviewer-grade, and it prescribes an acceptance gate
concrete enough for an engineer to implement. What follows is detailed enough to replace our invented
protocol wholesale; §3.6 names the two points where we deliberately deviate and why.

### 3.0 First, a correction to how we have been describing this paper

Our notes describe a "six-stage procedure" and imply it is the dictionary-construction procedure. That
is half right and the half that is wrong matters. The six stages are the stages of the **whole
automated-text-analysis research project**, verbatim from p. 1275:

> "We outline six stages: (1) developing a research question, (2) identifying the constructs,
> (3) collecting data, (4) operationalizing the constructs, (5) interpreting the results, and
> (6) validating the results."

Stage 4 splits into 4A (choose an operationalisation approach) and 4B (execute it). The **dictionary
procedure proper is a four-part sub-procedure inside Stage 4B**, printed with these run-in headings:

1. *Standardized Dictionary* — decide standard versus custom
2. *Dictionary Creation* — build the word list
3. *Dictionary Validation* — validate the list itself, before measurement
4. *Post-Measurement Validation* — validate the applied output

Figure 1 shows exactly three routes into a custom dictionary (Theoretical Dictionary Development,
Pull sample and code, Concordance) and **all three funnel through a single mandatory "Dictionary
validation" node** before Stage 5. There is no path in their figure from a hand-built dictionary to
analysis that bypasses validation.

### 3.1 Dictionary Creation — three routes, then a common expand-and-prune

**Route A, theoretical.** Verbatim: "one can develop the word list from previous operationalization of
the construct, scales, and by querying experts. For example, Pennebaker et al. (2007) use the
Positive and Negative Affect Schedule, or PANAS… To ensure construct validity, however, it is
crucial to examine how these constructs are expressed in the text during post-measurement
validation."

**Route B, empirically guided.** Take a random subsample of the corpus and code it inductively; use
stratified random sampling if the data is skewed. Two sizing rules, both verbatim: "Generally sampling
**10–20% of the entire corpus** for qualitative dictionary development is sufficient (Humphreys
2010)"; or a saturation procedure — "one codes **10 entries at a time until a new set of 10 entries
yields no new information**."

**Route C, purely inductive.** Build the word list from "a concordance of all words in the text,
listed according to frequency"; the researcher acts as a sorter, grouping words into categories.
Stated advantage: "it ensures that researchers do not miss words that occur in the text that might be
associated with the construct."

**Common to all three routes, expand then prune:**

- Expand to "include relevant synonyms, word stems, and tenses".
- Avoid homonyms — "river 'bank' vs. money 'bank'" — "and other words where the reference is unclear".
- Use Weber's semiotic square as a completeness check: "if 'wealth' is included in the dictionary,
  perhaps 'poverty' should also be included."
- Remove over-general words that generate false positives: "'pretty' can be used as a positive
  adjective (e.g., 'pretty shirt') or for emphasis (e.g., 'that was pretty awful')." A rule-based
  workaround is permitted instead of deletion.
- **Reporting obligation, verbatim:** "It is then important that rules for inclusion and exclusion be
  reported in the final analysis."

### 3.2 Dictionary Validation — the three-coder vote, implementable as written

This validates the **word list**, before any measurement. Verbatim, p. 1288–1289:

> "the dictionary is circulated to **three research assistants** who vote to either include or
> exclude a word from the category and note words they believe should be included in the category.
> Words are included or excluded based on the following criteria: (1) if two of the three coders vote
> to include it, the word is included; (2) if two of the three coders vote to exclude it, the word is
> excluded; (3) if two of the three coders offer a word that should be included, it is added to the
> dictionary."

Two alternatives they offer, both of which produce a **weighted** dictionary rather than an either-or
one:

- **Survey-based weighting.** Kovacs et al. (2013) generated candidate synonyms and antonyms for
  their focal construct, surveyed participants to choose the word closest to it, then ranked words
  from most to least synonymous, "assigning each a score from 0 to 1".
- **Regression-derived weighting.** "regress textual elements on a dependent variable like star
  rating to get predictors of, say, sentiment."

### 3.3 Post-Measurement Validation — the acceptance gate. Pick one of two paths per category.

This is the part that replaces our §6 language. Both paths are verbatim from p. 1289.

**Path 1 — human-coder comparison, gated on Krippendorff's alpha.**

> "select a subsample of the data, **usually about 20 entries per concept**, and compare the computer
> coding with ratings by a human coder. Calculate Krippendorff's alpha to assess agreement between
> the human coder and the computer coder (Krippendorff 2007, 2010). Traditional criteria for
> reliability apply; **Krippendorff's alpha for each category should be no lower than 70%**, and the
> researcher should calculate Krippendorff's alpha **for each category and as an average for all
> categories** (Weber 2005)."

Reported benchmark, not a threshold: Packard & Berger (2016) found **94% agreement** between
computer- and human-coded reviews.

**Path 2 — saturation check by self or expert, gated on hit rate and false hit rate.**

> "Preliminarily run the dictionary on the text and **examine 10 instances at a time**, checking for
> agreement with the construct or theme of interest and noting omissions and false positives (Weber
> 2005). The dictionary can then be iteratively revised to reduce false positives and include
> observed omissions. A hit rate, the percent of accurately coded categories, and a false hit rate,
> the percent of inaccurately coded categories, can be calculated and reported. **Thresholds for
> acceptability using this method of validation are a hit rate of at least 80% and a false hit rate
> of less than 10%** (Wade, Porac, and Pollock 1997; Weber 2005)."

Separately, p. 1294 gives a third figure of the same family: "Weber 2005 suggests using a saturation
procedure to reach **80% accuracy in a training set**."

**Their own three objections to Path 1**, which we should reproduce rather than hide, because a
reviewer will raise them:

> "First, it is highly variable because it depends on the expertise and attentiveness of one or more
> human coders. Secondly… Because replicability is not an issue with automated text analysis—the use
> of a specific word list ensures that repeated analyses will have exactly the same results—measures
> of intercoder agreement are largely irrelevant… Lastly, and perhaps most importantly, the human
> coder will likely be more sensitive to subtleties in the text, and may therefore overcode
> categories or may miscode due to unintentional mistakes or biases."

`[OURS]` The second objection is the load-bearing one and it cuts in our favour on effort but against
us on rigour: they are saying that for a deterministic word-counting tool, human-versus-computer
agreement is a construct-validity check dressed up as a reliability check. We should adopt the gate
but describe it as construct validity, which is what it actually measures.

### 3.4 The validity types they name, and the evidence each requires

Their named set is: internal, external, ecological, construct, convergent, concurrent, discriminant,
predictive, plus replicability reframed. Requirements, verbatim where given:

| Type | What they require |
|---|---|
| **Internal** | Nothing. Conceded to lab studies: "lab studies may be able to achieve internal validity in that they can control for a host of alternative factors". |
| **External** and **ecological** | Claimed automatically for text analysis, "as the data is observed in organically produced consumer texts". |
| **Construct** | Four techniques: experts or coders evaluate word lists in pretests; larger-sample or survey pretests; iterative pulls of coded instances to 80% accuracy in a training set; and for classification, validate the training labels. |
| **Convergent** | "the degree to which measures of the construct correlate to each other" — established "by measuring the construct using **different linguistic aspects**, and by comparing linguistic analysis with **measurements external to text**". Assessable by factor analysis. |
| **Concurrent** | "the ability to draw inferences over many studies" — improved **only** by using standard, previously tested dictionaries. "Bottom-up, classificatory analysis does not afford researchers the same assurance." |
| **Discriminant** | Factor analysis, plus "observe consistent patterns of difference". |
| **Predictive** | "perhaps one of the most important types". Hold-out sampling: "Jurafsky et al. (2014) hold out 20% of the sample for testing; van Laer et al. (2017) save about 10% for testing. **The accuracy rate should be greater than the no-information rate, and it should also be relatively consistent across all iterations.**" |

Method-specific requirements, also the bottom row of their Figure 1: **Comparison → multiple
operationalization; Correlation → triangulation; Prediction → hold-out sample.**

Their closing methodological demand, verbatim: "**Only through repeated testing through multiple
operationalizations can we separate the spurious from systematic findings.**"

### 3.5 Documented absences in their protocol — what we still have to invent ourselves

These are findings, not gaps in the extraction. Each was grep-verified.

- **"Face validity" never appears in the paper.** Nor does **"content validity"**. Nor does
  **"criterion validity"**. Their nearest analogue to content validity is Weber's semiotic-square
  completeness check; their nearest to criterion validity is predictive validity.
- **No scale reliability for a dictionary category.** No Cronbach's alpha, no Cohen's kappa, no
  internal consistency, no test-retest, no split-half anywhere. Reliability is treated *only* as
  human-versus-computer agreement and accuracy. `[OURS]` This is precisely the gap our hand-authored
  stance categories sit in, and it is why Pietraszkiewicz's α = .60–.64 (§4) is the only benchmark we
  have for it.
- **No minimum-word-count formula.** They state the governing principle — "the number of words
  required per unit is largely dependent on the base frequency of dictionary or concept-related
  keywords" — and cite only others' ad hoc floors: Tirunillai & Tellis "discard online reviews that
  have fewer than 10 words"; Kern et al. (2016) suggest "at least 1,000 words per person"; extraversion
  was predicted from "4,000 Facebook users with only 500 words per person". **There is no 336, no 654,
  and no 25,000-word between-group figure in this paper.** Our thresholds remain ours; what we gain is
  their *principle* as the theoretical licence for having derived them empirically.
- **No aggregation hazard warning.** No ecological fallacy, no Simpson's paradox, and no discussion
  of mean-of-per-document-rates versus pooled-rate-over-concatenated-text. Their aggregation guidance
  is purely operational: "Data should be segregated into the smallest units of comparison because the
  output can always be aggregated upward." `[OURS]` The aggregation warning we need for brand-level
  rollups is not in this paper and remains our own responsibility.
- **No domain-transfer section at all.** The terms "domain transfer", "domain adaptation",
  "cross-domain" and "out-of-domain" never appear. There is no treatment of "a dictionary was built on
  corpus A; is it valid on corpus B?" Their nearest content is a within-English warning to be mindful
  of "other vernaculars within English (e.g., internet discourse)", and the instruction that for
  theory-derived dictionaries "it is crucial to examine how these constructs are expressed in the text
  during post-measurement validation." `[OURS]` That last sentence is the paper's implicit answer, and
  we should adopt it explicitly: **any borrowed word list must clear the 70%-alpha or 80%/10% gate on
  our own marketing-copy corpus, not on the corpus it was built on.** The paper does not say this in
  so many words.
- **No discussion of LIWC's Analytic/Clout/Authentic/Tone**, no discussion of LIWC licensing, and no
  mention of the ~.15–.20 validity ceiling. Our ceiling figure comes from LIWC's manual, not from here.
- **No critique of Aaker brand personality.** Table 1 lists the Opoku et al. (2006) Aaker dictionary
  (833 words, 5 categories) as a legitimate standardized "Consumer" dictionary with no adverse
  comment. Our refusal of Aaker is a position this paper neither supports nor contradicts.
- **The web appendix demonstration is not in the PDF**, so any worked numbers from it are unavailable.

### 3.6 Where we deviate from their protocol, and why

Two deliberate deviations, both to be stated in `BRAND_VOICE_METRICS.md` §6 rather than left implicit.

**Deviation 1 — we keep α ≥ 0.80 for the human ground truth, while adopting their 70% for
human-versus-tool agreement.** These are two different measurements and the paper only prescribes the
second. Their 70% floor governs agreement between a human coder and the computer on ~20 entries per
concept. Our existing 0.80 governs the *reliability of the human panel itself* when its ratings are
used as ground truth. Loosening that to 0.67 or 0.70 would loosen a bolt at the base of the whole
validation stack, since every downstream convergent-validity coefficient is bounded by the reliability
of the criterion. `[OURS]` Net position: **α ≥ 0.80 for the human panel as ground truth; α ≥ 0.70 per
category and averaged for human-versus-tool agreement; hit rate ≥ 80% with false hit rate < 10% as
the alternative path per category.**

**Deviation 2 — we cannot ship their head-to-head comparison against a standard dictionary, and must
say so.** This is treated in §7 as a contradiction, because it is one.

Beyond those two, we keep three tests they do not prescribe and which are stronger than anything in
their protocol: the **null test** (split one brand-channel corpus into random halves and require zero
features flagged as differing under a declared FDR correction), the **cross-genre holdout** (fit on
product pages, test on support docs and release notes), and the **length-decay curve**. `[OURS]` The
null test in particular has no analogue in Humphreys & Wang and is the single test most likely to
fail, which is exactly why it stays first.

Three of their prescriptions we should adopt that are not currently in our documents:

- **Report per-category *and* averaged agreement numbers.** Cheap, and it is what the paper asks for.
- **Store at the finest grain and aggregate upward** — "one text file for each unit of analysis or
  document" — which we already do operationally but have not stated as a documented decision.
- **Keep punctuation and special characters rather than stripping them.** Their default advice is to
  strip "wingdings, emoticons, and asterisks", but they carve out an exception exactly where we sit:
  "if the research question pertains to fluency… or users' linguistic habits, spelling mistakes and
  special characters should be kept and analyzed by custom programming." That sentence is a direct
  licence for our seven punctuation rates.

One quotable defence for a hand-built list with known recall gaps, p. 1284: "**Note that when a
dictionary-based approach is used, tests will be conservative.** That is, by predetermining a word
list, one may not pick up all instances of what one wants to measure, but if meaningful patterns
emerge, one can argue that there is an effect, despite the omissions."

---

## 4. The Pietraszkiewicz LIWC-agreement numbers, and what they actually calibrate

### 4.0 The number we wanted does not exist. Record that as the finding.

We logged this as our highest-value unclosed gap: what per-category correlation does an
independently built dictionary achieve against LIWC? The extractor's verdict is unambiguous:

**There are no correlation coefficients between the Agency/Communion dictionaries and any LIWC
category anywhere in the paper.** No r, no coefficient of correlation, no shared-variance statistic
between dictionary scores computed on texts. Study 2 is a **dictionary-to-dictionary comparison of
word lists**, not a text-level agreement study.

What Study 2 does report is two metrics, both computed between *word lists* rather than between
scores over a shared corpus:

1. **Jaccard similarity** (Intersection over Union). Verbatim: "the shared number of words that appear
   in both dictionaries, divided by the total number words in both dictionaries." Range 0 to 1.
2. **LSA cosine** between vectors representing each *dictionary*, computed on the English pre-defined
   semantic space at `semanticexcel.com`. Range −1 to 1.

`[OURS]` So the question "what agreement can an independently built dictionary achieve against LIWC
when both are run over the same corpus" is unanswered by the field's flagship attempt. It is not that
the answer is low; it is that nobody computed it. Stem expansion was also capped in a way that
affects both metrics: "we limited the expansion to the 2,500 most common English words in the Google
N-grams database".

### 4.1 The convergent numbers, exactly as reported

**Jaccard word-list overlap (Table 2).** Agency dictionary versus its six theoretically related LIWC
categories: Achievement **.28**, Reward **.26**, Insight **.07**, Cause **.07**, Work **.06**, Power
**.03**. Communion versus its four: Affiliation **.22**, Friends **.15**, Social **.08**, Family
**.06**. Agency × Communion = **0**, by construction — "because they include different words".

**LSA cosine (Table 3).** Agency versus Achievement **.71**, Reward **.62**, Cause **.42**, Insight
**.42**, Work **.34**, Power **.29**. Communion versus Affiliation **.61**, Social **.55**, Friends
**.27**, Family **.25**. Agency × Communion = **.31**. The only negative cell in the whole table is
Family × Achievement = **−.01**, which the paper does not remark on.

### 4.2 The discriminant numbers, which we should publish alongside ours

Comparators chosen as theoretically unrelated: Numbers, Space, Ingestion.

- **Jaccard: exactly 0 in all six cells.** (The prose gives a finer range, "0 – .003", than Table 2's
  two-decimal cells, which all read 0.)
- **Cosine:** Agency versus Numbers **.03**, Space **.04**, Ingestion **.03**; Communion versus
  Numbers **0**, Space **.07**, Ingestion **.08**.

The paper's conclusion: "the analysis of direct overlap and semantic similarity indicated that the
proposed dictionaries of Agency and Communion both showed satisfactory convergent and discriminant
validity."

### 4.3 The headline finding, which is stronger than what we were looking for

**Two dictionaries built independently for the same nominal construct share at most 28% of their
vocabulary, and typically 3–15%.** The strongest LSA cosine to any single LIWC category is .71.

`[OURS]` This is the most decision-relevant number in the paper and it works in our favour. It is a
citable, peer-reviewed demonstration that **no particular word list is privileged** — including
LIWC's. Two expert committees given the same construct definition produce lexicons that barely
overlap. Being LIWC-free therefore costs far less than it appears, because there is no evidence that
LIWC's specific vocabulary is the correct vocabulary for anything. Cite the Jaccard row as our
primary anti-LIWC-necessity argument.

### 4.4 What agreement against *human judgment* looks like, and why it is not our benchmark

Study 3 correlates dictionary scores against human ratings. Reported verbatim:

- **r(30) = .58, p = .001 for agency**
- **r(30) = .52, p = .003 for communion**

Discriminant cross-cells from Table 4: Agency dictionary × Communion human rating = **.28** (n.s.);
Communion dictionary × Agency human rating = **.34** (n.s.). So the convergent/discriminant separation
is real but modest: **.58 versus .28**, and **.52 versus .34**.

Their LIWC comparators on the identical task: **LIWC agency\* r(30) = .55, p = .002** and **LIWC
communion\* r(30) = .39, p = .034**. So a bespoke, expert-committee, four-round, six-corpus-screened
dictionary **beat an averaged LIWC proxy by .03 on agency and .13 on communion**, on N ≈ 31. That is
the honest cost-benefit of dictionary craftsmanship and it should temper any enthusiasm for building
our own content categories.

**But the construction is not comparable to ours, and this matters.** The dictionary side of Study 3
is **not a word count on texts**. It is an LSA cosine between each single *profession word* and each
dictionary, in a semantic space built from "approximately 800,000 Reuters news messages". The human
side is borrowed: Fiske & Dupree's (2014) competence/warmth ratings from 116 American adults on 42
professions. After exclusions (eleven two-word job titles plus *landscapers*), N ≈ 31 with every
reported df = 30.

`[OURS]` Therefore **.58/.52 is not a benchmark our text-level word-count features must hit.** Our
design — dictionary rate computed over a document, correlated with human ratings of that document —
is methodologically stronger even if the coefficient lands lower. Target r ≈ .5–.6 as an aspiration,
but state the construction difference whenever the number appears, or it will look like we
underperformed.

Two caveats on the Study 3 numbers themselves. The paper's own N is internally inconsistent: prose
says "the 31 professions", every df implies N = 32, and the exclusion arithmetic gives 30. And Table
4's significance flags are not trustworthy: cell 1×6 prints **r = .02** flagged at p < .05 on N ≈ 31,
which is impossible. The extractor verified this from the rendered page image, so it is the paper's
error.

Useful context the paper supplies for calibration: prior work correlating freely generated agentic
and communal content with self-ratings (Uchronski 2008) found **r = .28, p < .02 for communion and a
non-significant r = .11 for agency.** Against that baseline the authors call .58/.52 "relatively
strong".

### 4.5 What this calibrates for our hand-authored categories: reliability, not agreement

Since the LIWC-agreement number does not exist, the transferable calibration is the **internal
consistency** figure. Table 1, Cronbach's alpha averaged across six corpora with a Spearman-Brown
adjustment:

| Scoring method | Agency | Communion |
|---|---|---|
| Standard percentage scoring | **.64** | **.60** |
| Binary (one-hot) presence/absence scoring | **.87** | **.86** |

`[OURS]` **Benchmark our hand-authored stance categories against .60–.64, not .86–.87.** The high
alphas require binary presence/absence scoring, which is *not* how the dictionaries are applied in
their own Study 4 (percentages) and not how we would apply ours. Quoting .87 as the reliability of
this instrument as normally used would be wrong.

Absences worth recording, because they bound what we can claim by analogy:

- **No inter-rater agreement statistic for the judge rating phase.** No kappa, no ICC, no percent
  agreement. The inclusion rule is prose only: "In order for a word to remain in a given dictionary,
  a majority of judges had to agree on its inclusion." The rating task was "goodness of fit" with no
  numeric scale described.
- **No KR-20 anywhere**, no test-retest, no confidence intervals on the alphas.
- **No numbers for the alternative scale-derived dictionaries** (Supplemental Studies 1–4) — only
  directional prose. Those live in the OSF supplement, not the article.
- **No R² for the incremental-validity communion model** in Study 4; only the agency model's R² = .15.
- **No minimum text length and no analysis of score behaviour on short texts.** The only length figure
  in the paper is a corpus-cleaning aside — "we removed non-English blog entries, and observations
  with fewer than 100 words" — applied to the psychometric corpora only and never carried through to
  Study 4's 1,291 advertisements, for which **no word-count descriptives appear anywhere**, not in
  Table 5, not in Table 6.

### 4.6 The construction and register lessons, which are the paper's real gift to us

**Their Study 4 is the register-matched validation template.** One document type (Monster.com job
advertisements), one occupational skill band (ISCO-08 Skill Level 4), 20,000 ads filtered to
**1,291 (6.5%)**, percentage-of-words scoring — the only study in the paper that is a true word-count
rate application. Composition: engineer 342 (26.5%), computer programmer 315 (24.4%), early child
educator 69 (5.3%), registered nurse 565 (43.8%). Results: Agency × Communion r = −.24, p < .001; job
main effect F(1, 1289) = 158.38, p < .001, η² = .11; wording main effect not significant (p = .37);
wording × job interaction F(1, 1289) = 597.31, p < .001, η² = .32. Male-dominated ads scored agency
5.39% (SD 1.89) versus female-dominated 4.28% (SD 2.24), η² = .07; female-dominated communion 6.43%
(SD 2.45) versus male-dominated 3.40% (SD 1.52), η² = .04.

`[OURS]` Copy this design — one document type, a controlled band, ~1,300 documents — **and
additionally report per-document word-count descriptives, which they omit.** That omission is a
visible gap we can close cheaply and it differentiates our validation from theirs.

**Register effects are large and the paper does not discuss them.** Table A1 shows Agency base rates
swinging from **2.00%** (Project Gutenberg books) to **3.85%** (natural speech) — nearly double, on
the same instrument. Twitter Communion has **skew 4.05** and **max 39.46%** against a mean of 2.71%
with SD 1.48. Every cell in the table has **Min = 0**. `[OURS]` The Min = 0 cells and the Twitter skew
are the signature of dictionary rates destabilising on short texts. The paper collected that evidence
and did not analyse it.

**Do not ship their 376 terms.** The published dictionaries are **192 Agency + 184 Communion = 376**
(the extractor independently counted Table A2 column-wise and matched the prose exactly). There is
**no licence statement, no copyright line, no Creative Commons notice and no reuse term** anywhere in
the document — only a "John Wiley & Sons, Ltd" footer and a "For Peer Review" watermark. Table A2
prints every term but confers no rights. Beyond licensing, the Agency list is explicitly built partly
on LIWC's Clout rationale: the committee "included words that are known to be diagnostic of higher
confidence / social standing (as evidenced by 'you' words… also the primary driver of the 'Clout'
LIWC2015 summary measure)". We refuse Clout, so importing its rationale through the back door is
incoherent. If these terms are ever wanted, source and licence-check via `osf.io/p7fzb`.

**One construction warning that lands directly on us.** Their explicit finding from the alternative
scale-derived dictionaries, verbatim: "**the language used to describe the concepts of agency and
communion that are in common use in self-report methodologies are not particularly effective at
capturing the constructs as they are manifest in verbal behavior.**" `[OURS]` If any of our
hand-authored stance categories (certainty, hedging, politeness, positive evaluation, urgency) were
seeded from questionnaire or rating-scale vocabulary, that is a flagged construction risk and should
be audited before those categories ship.

---

## 5. Grieve's feature ranking: it supports our feature set, with three specific corrections

### 5.1 The verdict: support, and strong support

Grieve tested **39 measurement types** across 1,600 texts by 40 authors. Table 9 lists the best
variant of each type, 34 rows. Where our families land, with accuracies at 40 / 20 / 10 / 5 / 4 / 3 /
2 possible authors:

| Our family | Grieve equivalent | Rank | 40 | 20 | 10 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|---|
| **Function words + punctuation** | Word and punctuation mark profile (5-limit) | **1 of 34** | **63** | **72** | **80** | **87** | **89** | **92** | **95** |
| Function words alone | Word profile (5-limit) | 7 of 34 | 48 | 57 | 67 | 77 | 80 | 85 | 88 |
| Punctuation alone | Punctuation mark profile (by character) | 11 of 34 | 34 | 46 | 58 | 72 | 76 | 80 | 89 |
| Word-length distribution | Word-length profile (fifteen 1-char intervals) | 20 of 34 | 18 | 26 | 39 | 54 | 60 | 68 | 79 |
| Vocabulary richness (best) | Tuldava's LN | 24 of 34 | 11 | 18 | 31 | 49 | 55 | 64 | 77 |
| MATTR-nearest | Type–Token ratio | 28 of 34 | 8 | 16 | 27 | 44 | 51 | 61 | 75 |
| Average word length | Average word-length | 31 of 34 | 7 | 12 | 22 | 39 | 46 | 55 | 70 |
| **POS rates / dependency features** | **NOT TESTED** | — | — | — | — | — | — | — | — |

Three quotable claims:

- p. 262: the punctuation-and-word algorithm is "**the most accurate individual algorithm tested in
  this entire study**".
- p. 261: "A common assumption of authorship attribution thus appears to be true: **function words are
  better indicators of authorship than content words.**"
- p. 262: "the frequency of individual punctuation marks is therefore **one of the most potent
  quantitative indicators of authorship**, despite the fact that this measurement has rarely been
  analyzed in attribution studies."

**Topic-independence, which is the single most valuable sentence for our design.** Grieve prefers the
word-and-punctuation profile over the numerically tied character 2-gram profile on exactly this
ground, p. 265: the n-gram's "frequency is also affected by an author's use of such content words as
*england* and *landmine* and *andy* — words which are not usually good indicators of authorship. On
the other hand, **the word and punctuation mark profile is not affected by such thematic patterns.**"
And the general principle, p. 263–264: "**There is no possible way that any textual measurement can be
both a good general indicator of authorship and a good general indicator of subject**, because the
measurement would be unable to distinguish between text written by different authors on the same
subject." That principle independently justifies our refusal of topic categories.

**Punctuation's efficiency argument, p. 262:** the punctuation profile uses "**only eight punctuation
marks**… as opposed to, for example, the **264 graphemes-position pairs** included in the largest
multiposition grapheme profile." Eight features to reach rank 11 of 34.

### 5.2 Correction one: audit our punctuation denominator

Table 6 compares three normalisations of the same eight punctuation counts:

| Denominator | 40 | 20 | 10 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|
| Per character | **34** | **46** | **58** | **72** | **76** | **80** | **89** |
| Per word | 34 | 45 | 57 | 71 | 75 | 80 | 88 |
| Per total punctuation | 30 | 40 | 53 | 67 | 71 | 77 | 86 |

Verbatim, p. 262: "When the relative frequency of each punctuation mark is calculated relative to the
number of punctuation marks in the text, the method does not fare as well as when calculated relative
to the total number of words or characters in the text."

`[OURS]` **Action: if any of our seven punctuation rates is expressed as a share of total
punctuation, change it to per-word.** The composition-profile denominator costs four points at 40
authors and is measurably the worst of the three. Also note for the punctuation-set review that
Grieve's eight marks are `.` `,` `:` `;` `-` `?` `(` `'` — **no exclamation mark.** His set is neither
evidence for nor against our including it.

### 5.3 Correction two: aggregate by late fusion with weights, never one concatenated vector

Grieve explicitly refuses to build one giant profile, p. 266: the measurement sets "**cannot be
combined to make one gigantic textual profile. This is because many of these sets of textual
measurements are in different scales, and it would therefore be inappropriate and ineffective to use
the chi-squared statistic to compare all their values simultaneously.**"

His combination results (Table 10) make the case empirically. A **weighted** combination of 16
algorithms wins all seven tests at 69 / 78 / 85 / 91 / 93 / 95 / 97, i.e. +4 / +6 / +5 / +4 / +4 / +3
/ +2 over the best individual algorithm. But **simple unweighted voting fails at 40 authors** (58
versus 65) because, in his words, "most of the sixteen algorithms performed very poorly at this level,
and so their votes overwhelmed the votes of the few more successful attribution algorithms."

`[OURS]` **Action: aggregate our heterogeneous families (function-word rates, punctuation rates,
dependency-parse rates, readability, MATTR, CDI) by late fusion with performance-based weights, not
by z-scoring everything into one distance.** An equal-weight composite is the configuration Grieve
measured losing to its own best component.

One caveat we must carry when citing the combination result: Grieve flags it himself as post hoc on
the same data, p. 267 — "the evaluation of the two combination algorithms was an unplanned
experiment… it was already very likely that the combination algorithms would outperform the
individual algorithms… **no claim has been made that this specific combination of algorithms is the
most generally applicable combination.**"

### 5.4 Correction three: stop saying word-and-punctuation "decisively beat" everything

It leads the 2-gram profile by exactly **one point** at 10, 5, 4, 3 and 2 authors, and **loses by two
points at 40 authors** (63 versus 65). Grieve's own stated precision floor is ±0.5% ("200 permutation
tests yielded results within 0.5% of the results of 1,000 and 2,000 permutation tests") against
one-point reporting precision.

`[OURS]` **The defensible claim is "tied for best with character 2-grams, and preferred on
topic-independence grounds."** That is still a very strong claim and it is the one that actually
supports our design, since topic-independence is why we chose these features.

### 5.5 Where Grieve undercuts things we do

**More features is not always better for a function-word list.** This is the study's one documented
exception to its own "larger profiles do better" pattern. The **265-word 2-limit** word profile scores
**44** at 40 authors, *below* the smaller 5-limit profile's **48**, because "the largest two-limit
variant does not perform as well as the smaller five-limit and ten-limit variants, presumably because
of a higher percentage of content words" (p. 261). `[OURS]` If we assume a longer function-word list
is a better one, Grieve is the counterexample: the gain comes from *excluding content words*, not from
list size.

**MATTR and readability should be descriptive, not discriminative.** Vocabulary richness peaks at rank
24/34 (Tuldava's LN), TTR at 28/34. Worse, when Grieve tested **raw document length** post hoc as an
authorship indicator it scored 11 / 20 / 33 / 50 / 56 / 65 / 77 — **better than all eleven
vocabulary-richness measures.** And he diagnoses richness measures as topic-contaminated: they are
"too sensitive to a text's subject matter for their value to remain stable across texts that range
across many different topics" (p. 260). `[OURS]` On a corpus where document length correlates with
author, any length-sensitive measure is partly a length detector. Length-match brand samples where
possible, and demote MATTR and readability in the reporting hierarchy.

**Brand voice is multi-author, and Grieve's unit is not.** His unit is a single-author idiolect,
quoting Bloch (1948): "the totality of the possible utterances of one speaker at one time in using a
language to interact with one other speaker." `[OURS]` The 63–95% figures must never be presented as
achievable brand-discrimination accuracy.

**This paper cannot be cited for anything interpretive.** There is no formality, stance, sentiment or
trait dimension anywhere in it. It is a pure discrimination study: it shows features **separate
writers**, never that a feature **means** anything. Using it to shore up construct validity for the
CDI or our stance categories would misrepresent it. Our ~.15–.20 interpretive ceiling is untouched by
Grieve — he is evidence for *signal*, not for *meaning*.

### 5.6 Two absences, one of which is a real gap for us

**Part-of-speech, syntactic, dependency and parse measures are not tested at all.** The extractor
grepped for `part-of-speech`, `POS`, `tag`, `tagger`, `syntactic`, `syntax`, `parse`, `parser`,
`grammatical`, `word class`, `morpholog`, `noun`, `verb`, `adjective` and `preposition` and found zero
body hits. The single occurrence of "syntactic" in the whole file is inside a reference title —
Baayen, van Halteren & Tweedie (1996), *LLC* 11:110–20, "Outside the cave of shadows: using syntactic
annotation to enhance authorship attribution" — cited but never discussed.

`[OURS]` **Our POS-rate and spaCy dependency-parse features get neither support nor contradiction from
Grieve.** He is silent. That is a real evidential gap for roughly a third of our feature set, and the
obvious next retrieval is the Baayen, van Halteren & Tweedie (1996) lead from his own bibliography.

**No accuracy-versus-length experiment, and no minimum-length recommendation.** Length is held roughly
constant by register design ("usually 500–2,000 words", mean ≈ 937 by arithmetic on 1.5 million words
over 1,600 texts) and never varied. But two indirect results corroborate our floors. First, truncating
the Type–Token ratio to the first **119 words** dropped it from 8 / 16 / 27 / 44 / 51 / 61 / 75 to
**3** / 7 / 14 / 27 / 33 / 42 / 59 — i.e. to 3% at 40 authors against a 2.5% chance baseline, which is
noise. Second, Grieve's own 63–95% figures were measured on texts of 500–2,000 words, **above our
~336-word distributional floor and around our 654-word CDI floor.** `[OURS]` State that alignment
explicitly when citing the accuracies: they were obtained in our viable-length band, and the one
truncated measure in the paper collapsed at a length below our floor.

Also absent and worth knowing: **no confidence intervals, standard errors or significance tests on any
accuracy figure**; **no rejection or open-set option** (critical chi-square values are deliberately not
consulted, so every text is assigned to some author); **no machine learning** of any kind, only
nearest-centroid chi-square; and **no cross-register or cross-channel test** — register, dialect, era
and audience are held constant by design, and Grieve advises narrow matching without ever measuring
degradation when it fails. Our per-channel segmentation is consistent with his advice but unvalidated
by his data.

Two internal inconsistencies not to propagate: the 3-gram 10-limit 20-author cell reads **70** in
Table 8 but **72** in Table 9; and Table 9's row labelled "Sentence-length profile (ten intervals of
five words)" carries the numbers of Table 2's *ten-words* row (10/17/28/44/50/59/73), not the
five-word row (11/18/29/44/51/60/74). Quote the source table for those two.

---

## 6. Marketing-outcome effect sizes now verified, and whether we can compute the operationalisation

Three candidate outcome-linked features were checked. **One is computable and small; two are not
computable at all.** In each case the question is not whether the effect is real but whether the thing
they measured is the thing we would ship.

### 6.1 Cruz, Leonhardt & Pezzuti — second person. Computable, but not as a rate, and small.

**Effect sizes, verified.** The paper reports **no standardised effect size anywhere** — no η², no
Cohen's d, no R², no r, in any of three studies. Grep for `eta`, `η`, `Cohen`, `partial`, `R2`,
`variance explained` and `effect size` returns zero substantive hits, and Table 1 (per-brand
descriptives) is the **only table in the paper**. Every standardised figure below is the extractor's
computation from the reported F, marked `[OURS]`.

Study 1, field, N = 4,124 posts across 10 brands, DV = log(likes + shares + comments):

| Outcome | Present | Absent | F(1, 4,119) | η²ₚ `[OURS]` | d `[OURS]` |
|---|---|---|---|---|---|
| Composite involvement | log-M 2.64 (SE .04) | 2.44 (SE .02) | 49.79, p < .001 | .0119 | 0.22 |
| Likes | M 2.48 (SD 1.07) | 2.37 (SD 1.26) | 28.61, p < .001 | .0069 | 0.17 |
| Shares | M 1.11 (SD .86) | .94 (SD .88) | 75.43, p < .001 | .0180 | 0.27 |
| Comments | M 1.62 (SD .85) | 1.21 (SD 1.02) | 117.92, p < .001 | .0278 | 0.34 |

Study 2, N = 208 MTurk: involvement F(3, 204) = 5.21, p < .05, M 3.59 present versus 3.00 absent on a
7-point scale; d ≈ 0.32 `[OURS]`. Study 3, N = 199 Prolific: brand attitude F(3, 195) = 3.78, p < .05,
M 4.62 versus 4.23; involvement F(3, 195) = 4.11, p < .05, M 4.31 versus 3.93; d ≈ 0.28 and 0.29
`[OURS]`.

**Every effect in the paper is small: d ≈ 0.17–0.34, and no more than 2.8% of variance anywhere.**

**Can we compute the operationalisation? Yes for their measure, no for ours.** This is the crux.

- **Their measure is binary, thresholded at one hit, and never length-normalised.** Verbatim: "The
  presence (vs. absence) of **at least one** of these words in the text of a brand post signaled the
  presence (vs. absence) of a second person pronoun", and "coding brand posts without a second person
  pronoun as **0** and those with a second person pronoun as **1**." 77.7% (n = 3,203) scored 0; 22.3%
  (n = 921) scored 1. Note the irony: LIWC's native output *is* a rate, and they dichotomised it at
  zero, discarding all magnitude information. Table 1's per-brand percentages (10% Olympic Games to
  44% Farmers) are **between-post prevalence**, not within-text rates.
- **We can ship their exact word list LIWC-free.** The full 20-term list is printed verbatim in the
  body text on p. 108: "you, youd, you'd, youll, you'll, your, youre, you're, yours, you've, youve,
  thee, thine, thou, thoust, thy, ya, yall, y'all, and ye". Attribute it as "the second person term
  list as printed in Cruz, Leonhardt & Pezzuti (2017), p. 108, after Chung & Pennebaker (2007)". **Do
  not** call it "LIWC's you category" — that invites the EULA problem and is not verifiably identical
  anyway: `yourself`, `yourselves`, `thyself`, `u`, `ur` and `youse` are all missing from the printed
  list. Also note `ya` and `ye` carry high false-positive risk (`ya` for "yeah", `ye` for "ye olde").
- **Their unit of analysis is unmeasurable by our method.** Their corpus averages **24.39 words per
  post** (range 1 to 199, SD 15.82) — far below our ~336-word floor. `[OURS]` This paper is evidence
  *for* our floor, not against it: we should compute second-person rate only on aggregated corpora,
  never per post.
- **There is zero dose-response evidence.** Nothing tests whether two "you"s beat one, or whether a
  high rate beats a low one. The binary threshold structurally cannot detect this. `[OURS]` This is
  the single biggest gap for a rate-based tool, and it means our copy and UI must say the evidence
  supports *using* second person, never *maximising* it.

`[OURS]` **Recommended resolution: report two numbers with two provenances.** Our continuous rate as
the primary measure, plus the share of documents containing at least one second-person term as the
quantity that actually maps onto published evidence. And calibrate the language downward: the field
effect converts to r ≈ .08–.17 `[OURS]`, at or below our own stated dictionary validity ceiling. It
must never be presented as a strong predictor.

Two further constraints. **Do not infer collectivism from text and do not ship a country-level rule.**
The Study 3 moderation is real and large in relative terms — the pronoun effect on involvement runs
**+.81** at −1 SD collectivism (t = 2.99, p < .01), **+.39** at the mean (t = 2.03, p < .05), and
**−.04** at +1 SD (t = −0.15, **p = .88**, null), with conditional indirect effects on brand attitude
of .67 [.20, 1.17], .32 [.01, .64] and −.03 [−.48, .43]. But collectivism was **measured, not
manipulated**, at the individual level, on a US-only sample. The paper's own Managerial Implications
makes exactly the ecological leap to "consumers in more collectivistic cultures, such as those in Asia
and Latin America" and the data do not support it. If we surface this at all, it belongs in prose as a
caveat. **And add a docs note on the T-V distinction:** the paper explicitly flags that Spanish, French
and Chinese formal-versus-informal second person is un-modelled, so a flat second-person rate would
conflate *tu* and *usted* — two features with opposite politeness loadings, intersecting our politeness
stance category.

**Errata that must be footnoted if we cite this paper.** Study 2's reported indirect effect
**B_ab = .05 lies outside its own confidence interval [.12, .98]**, which is impossible; A × B = .59 ×
.92 = .54, and .04 + .54 = .58 = the reported total, so **.05 is a typo for .54** and citing .05 would
propagate an error. All Study 2 and 3 F-tests print numerator df = 3 for single-df effects in a 2×2
(should be F(1, 204) and F(1, 195)). Study 1's error df of 4,119 is inconsistent with the stated 13
covariate df (should be ≈ 4,109), so the models cannot be exactly reconstructed. The C / C' labelling
is inverted from convention — their C is the direct effect, C' the total. And **the practical magnitude
of the headline field result is not recoverable**: the log base is never stated, so 2.64 versus 2.44
could mean ≈1.58× engagement (log₁₀) or ≈1.22× (natural log). Do not quote a percentage uplift from
this paper.

### 6.2 Berger & Milkman — arousal. NOT computable. The construct is never scored on text.

**The effect sizes are real and large-ish, but they attach to hand-coded emotions, not to arousal.**
There is **no arousal variable in the 6,956-article corpus at all**; it does not appear in Table 3's
full predictor list. Arousal is purely the authors' theoretical grouping of four hand-coded emotions
(awe, anger, anxiety high; sadness low, per Barrett & Russell 1998). The arousal level of an article
is never scored.

Hand-coded emotion coefficients, Model 4, n = 6,956 (logistic, day fixed effects, SEs clustered by
day): **Awe .34\*\*\* (.05), Anger .38\*\*\* (.09), Anxiety .24\*\*\* (.07), Sadness −.17\* (.07)**.
Figure 2, percentage change in fitted probability per +1 SD: **Anger 34%, Awe 30%, Anxiety 21%,
Sadness −16%**. Anger's 34% is glossed as "equivalent to spending an additional 2.9 hours as the lead
story on the New York Times website".

**How they were coded, and why we cannot reproduce it.** Verbatim, p. 194: "we relied on human coders
to classify the extent to which content exhibited other, more specific characteristics (e.g., evoked
anger) **because automated coding systems were not available for these variables.**" For each
dimension, "a separate group of **three independent raters** rated each article on a **five-point
Likert scale**" (1 = not at all, 5 = extremely), on n = 2,566 of 6,956 articles, with uncoded articles
imputed at the mean plus a dummy. Interrater reliability is reported only as "all α's > .70" — **no
per-dimension value.** In the lab studies (2a, 2b, 3), arousal is a **three-item seven-point
self-report** (very passive/very active, very mellow/very fired up, very low energy/very high energy;
printed as "α = 82", i.e. .82), not a text measure.

**Absences that close the door.** No arousal lexicon. No ANEW, no Warriner, no Whissell
valence-arousal-dominance norms. No word lists published with the paper. `[OURS]` **There is no
text-derived arousal measure in this paper to reimplement.** Do not attempt an arousal feature on
Berger's authority.

**What *is* automated here is exactly what we cannot ship.** The only automated affect resource is
LIWC2007: "A computer program (LIWC) counted the number of positive and negative words in each article
using a list of **7,630 words** classified as positive or negative by human readers." Positivity =
%positive minus %negative; Emotionality = % words classified as either. Their effect sizes:
**Positivity +13%** and **Emotionality +18%** per +1 SD (Figure 2); logits .16\*\*\* (SE .04) and
.22\*\*\* (SE .04) in the full model. **The LIWC licence is not stated anywhere**; the only access
statement is the p. 192 footnote "Roger Booth and James W. Pennebaker provided access to LIWC" — a
personal courtesy grant, so **no reuse precedent for us.**

Two computable features we do get from this paper, one useful and one a caution:

- **Word count** (from LIWC, but trivially reproducible): M = 1021.35, SD = 668.94. Coefficients
  .52\*\*\* / .71\*\*\* / .57\*\*\* × 10⁻³. Significant in every model.
- **Readability (SMOG Complexity Index): coefficient .05 (SE .04), never significant in any model.**
  `[OURS]` Keep readability in the tool but report it honestly — in the one large-corpus virality study
  that included a readability measure, it did nothing. Do not sell readability as a lever.

**And a caution about our whole automated feature set.** The three most commercially attractive
predictors in Berger are all hand-coded: **Practical utility +30% (logit .34\*\*\*), Interest +25%
(.29\*\*\*), Surprise +14% (.16\*\*)** per +1 SD. They outperform or match every automated feature
(positivity +13%, emotionality +18%, readability null). `[OURS]` The published evidence says the
commercially interesting variance is the part that needed humans. We should not imply our automated
feature set captures it, and we should not add practical utility, interest or surprise to the roadmap.

### 6.3 Kronrod & Danziger — figurative language. NOT computable. Human-rated end to end.

**Effect sizes exist but no standardised effect size does.** No η², no partial η², no Cohen's d, no
R², and no usable confidence interval anywhere in the paper. Experiment 1 (N = 342 MTurk): three-way
goal × language × format interaction F(1, 334) = 4.2, p < .05; in the ad condition a language main
effect F(1, 334) = 6.98, p < .01 (figurative M = 5.4 versus literal M = 4.9); in the review condition
a goal × language interaction F(1, 334) = 8.73, p < .005, with figurative reviews at hedonic M = 6.2
versus utilitarian M = 4.9, F(1, 334) = 21.51, p < .001, while literal reviews showed F < 1 (5.8
versus 5.9). Experiment 2 (N = 198): hedonic choices M = 2.96 figurative versus 2.51 literal, t(1,
196) = 2.63, p < .01. Experiment 3: product type F(1, 6) = 991.30, p < .001 (hedonic M = 4.1 SD 1.94
versus utilitarian M = 2.8 SD 1.73). Experiment 4 (N = 90): t(1, 88) = 2.12, p < .05 (bubbles M = 2.3
versus spoon M = 1.8).

**Figurativeness was detected 100% by humans, in every study.** Experiments 1 and 2 **manipulated** it
with author-written stimuli. Experiment 3 had "**one hundred students**" rate 144 Amazon headlines on a
seven-point scale (1 = not figurative at all, 7 = very figurative) with **no interrater statistic
reported at all**. Experiment 4 used "**two coders** blind to the purpose" on a six-point scale, with
"the intercoder agreement was **98%**" — raw percentage only, no kappa, no alpha, no ICC. The review
extremity coding in Experiment 4 also used two blind coders with **no agreement statistic reported**.

**No computational component whatsoever exists in the paper:** no lexicon, no metaphor-detection
algorithm, no MIP/MIPVU or Steen procedure, no VUAMC, no software package, no annotation guidelines.

`[OURS]` **Drop the figurative-language idea outright.** Two independent reasons. First, per our own
rule, we do not ship a construct we cannot compute. Second and more decisively, **their construct is a
holistic 1–6 or 1–7 intensity rating of a whole text, not token-level labels** — so even an excellent
automated metaphor detector would measure a different quantity, and their effect sizes would not
transfer without fresh validation of our own. Note also `[OURS]` that the 98% agreement figure is weak
evidence: Experiment 4's means were 2.3 and 1.8 on a six-point scale, so nearly all reviews sat at the
floor, chance agreement is high, and no chance-corrected statistic is reported.

**The hedonic/utilitarian axis cannot come from text either, by their design.** Three
operationalisations appear and **none derives from the review text**: scenario manipulation with the
product held constant (the same hotel as "business trip" versus "vacation trip"; the same soap for
"washing a spoon" versus "blowing bubbles"); a product-level pretest (44 students nominated categories,
30 rated them, thresholds "mean on hedonism above 6 and utilitarianism below 2" and vice versa); and
self-report checks. In Experiments 1 and 4 the text is deliberately held constant across the H/U
conditions, which makes text-based H/U classification impossible by construction. At most this is a
catalogue-taxonomy attribute, not a voice feature.

One malformed number not to cite: Experiment 1's PROCESS output prints "effect = .87, SE = .12,
confidence interval: LLCI = .15, ULCI = .34", where the point estimate cannot lie inside the interval.

### 6.4 One length observation that runs across all three papers

Berger's documents average **1021.35 words** (SD 668.94), above our 654-word CDI floor. Cruz's average
**24.39 words**, far below our 336-word floor. Kronrod reports **no text length for any study**, and
the longest natural texts are Amazon headlines. **None of the three states a minimum length for
reliable measurement, and none analyses length sensitivity.** `[OURS]` Our measured 336 / 654 / 25,000-word
constraints are more rigorous than the published marketing literature. That is a differentiator to
state positively, not a limitation to apologise for.

---

## 7. Contradictions with current project positions

Blunt, because a contradiction found now is cheap and one found after implementation is not. Seven of
these, ordered by how much they cost us.

### 7.1 Humphreys & Wang's normative default is the opposite of our LIWC-free position

This is the most serious contradiction in the seven papers, because it comes from the methods paper we
intend to cite as our authority. Verbatim, p. 1288:

> "For this reason, **if a standard dictionary exists, researchers should use it if at all possible**
> to enhance the replicability of their study. **If they wish to create a new dictionary for an
> existing construct, researchers should run and compare the new dictionary to any existing dictionary
> for the construct**, just as one would with a newly developed scale (Churchill 1979)."

And on concurrent validity, p. 1294: it is "improved when researchers use standard, previously used,
and thoroughly tested dictionaries… **Bottom-up, classificatory analysis does not afford researchers
the same assurance.**" They also treat corpus-invariance of a standard dictionary as a *virtue*: "because
operationalization does not change, standard dictionaries enable comparison across research."

Their verdict on LIWC specifically is favourable: "a dictionary like LIWC bases affect measurement on
underlying psychological scales, **which may provide tighter construct validity**." LIWC is the first
named exemplar in their Figure 1 decision tree.

**We cannot ship the head-to-head comparison their protocol requires**, because the LIWC-22 EULA
forbids products built around it. `[OURS]` Two things follow, and both are actions:

1. **We need a defensible substitute for the required comparison.** Options, in order of preference:
   comparison against **open** dictionaries (VADER, ANEW, Harvard IV, Loughran-McDonald — all four are
   catalogued in their own Table 1 as legitimate standard dictionaries), and comparison against a
   **human-coded gold set** on our own corpus. The second is stronger and is what our §6 protocol
   already builds toward.
2. **We must state the departure explicitly in our documents rather than quietly omit it.** "We depart
   from Humphreys & Wang (2018) on the standard-dictionary comparison requirement, for licensing
   reasons, and substitute X." A reviewer who knows this paper will notice the omission; better that we
   raise it first.

One mitigation, and it is a good one: **Pietraszkiewicz supplies the empirical counter-argument that
Humphreys & Wang do not consider.** Two expert-built dictionaries for the same construct share at most
28% of their vocabulary. So "compare against the existing dictionary" presumes a privileged reference
lexicon that the evidence does not support. That is our substantive answer, not just a licensing excuse.

### 7.2 Pietraszkiewicz dismiss our dependency-parse features, with no data

Their Limitations section names syntactic function as an unresolved defect, concedes it "is particularly
problematic, when analyzing textual data of **other-descriptions** (e.g., textual corpora used in Study
3 and 4)" — which is our register exactly, marketing copy describing a product or company — and then
dismisses the remedy, verbatim:

> "this problem could be solved by using an open access algorithm that allows for determining the role
> of a word in the sentence (e.g., Stanford Natural Language Processing…). **Nevertheless, our
> experience is that such incremental methodological refinements usually do not change the main
> results (see Boyd, 2017).**"

`[OURS]` This is an argument against our core differentiator — spaCy dependency-parse features — offered
with **no data**, only an appeal to experience and a book-chapter citation. It is also self-undermining:
they name their own advertisement study as the case where the limitation bites hardest, then wave the
fix away. We should note the contradiction, cite their own concession about other-descriptions as
support for the parse features, and keep them. But we should expect a reviewer to quote that sentence at
us, so it belongs in our docs with the rebuttal attached.

### 7.3 Our .15–.20 validity ceiling is contradicted in both directions and needs scoping

- **Pietraszkiewicz report r = .58 and .52** against human ratings and call the relationship
  "relatively strong". That is far above our stated ceiling.
- **Berger's Appendix reports |r| ≤ .06** between LIWC emotionality and human ratings of discrete
  emotion (awe −.02, anger .04, anxiety .03, sadness .00). That is far below it.

Both are reconcilable and the reconciliation is the fix. Pietraszkiewicz's .58/.52 is a **single-word
LSA cosine on N ≈ 31 against third-party ratings** — not a text-level dictionary rate against a
self-report. Berger's ≤.06 is a **broad valence measure asked to recover narrow discrete emotion
categories** — a construct mismatch, not a ceiling.

`[OURS]` **Rewrite the ceiling statement with its scope attached:** ~.15–.20 applies to *text-level
dictionary rates correlated with self-reports on broad or valence-like constructs*. It does not apply
to single-word semantic-space methods, which score higher, and it is optimistic for narrow emotion
categories, which score near zero. Without that scoping our figure looks simply wrong next to either
paper. And Berger's number is worth promoting to a primary citation: it is stronger, more independent
and in a higher-profile journal than LIWC's own manual.

### 7.4 Pietraszkiewicz actively recommend applying dictionaries to short social-media text

Their Future Research section, verbatim: "our work facilitates the study of agency and communion in
more accessible and sizable data sets (**e.g. Twitter or Facebook posts**) without the need to leverage
significant human and financial resources." No length caveat accompanies it.

This cuts directly against our ~336-word floor. `[OURS]` Their own Table A1 undermines the
recommendation — Twitter shows Communion skew **4.05** and max **39.46%** against a mean of 2.71% with
SD 1.48, the worst-behaved of their six corpora — but **the published recommendation is what a reviewer
will cite at us**, not the table that contradicts it. Prepare the rebuttal: quote Table A1 back.

### 7.5 Our second-person citation was wrong about what Cruz measured

Already covered in §1 item 4 and §6.1, but recorded here as a contradiction because it is one. Our
notes' implicit assumption that the field study's second-person measure is rate-like is **wrong**: it
is a binary presence dummy thresholded at one hit with no length normalisation. Worse, **their measure
is length-confounded in the opposite direction from ours** — longer posts have more chances to trip the
≥1 threshold — and they handled length as a DV-side covariate rather than by normalising the independent
variable, so "controlling for word count" does not remove that bias from the measure itself.

The paper also cannot support anything we might want to claim about first-person, third-person or
formality features. It measures exactly one feature and controls for **zero** other linguistic
features, so first-person pronouns in the same posts are entirely uncontrolled and potentially
confounded.

### 7.6 The "447-term" Big Two figure in our notes does not match the published paper

Our `research/06-oss-lexicon-alternatives.md` and `research/_gaps-lexicons.md` both catalogue
`agency_communion` at **447 terms**. The peer-reviewed count is **376** (192 Agency + 184 Communion),
stated in prose and independently confirmed by counting Table A2 column-wise. **The figure 447 appears
nowhere in the paper**, and the paper mentions no standardized or revised release. The 71-term
discrepancy is unexplained.

`[OURS]` Any position assuming a canonical Big Two lexicon of 447 terms needs correcting or separate
sourcing. The 447 artefact is plausibly a later revision, or the alternative scale-derived dictionaries
bundled in, or a stem-expanded variant — the paper cannot adjudicate. Fix the number in our notes to
376 with the paper as the source, and flag 447 as OSF-sourced and unverified.

### 7.7 Brysbaert's own authors undercut concreteness as a headline dimension

Verbatim from the Discussion: concreteness and abstractness "may be not the two extremes of a
quantitative continuum… but two qualitatively different characteristics", and if so, "this criticism
implies that **not much information can be gained from concreteness information** and that more
fine-grained information is needed about the basic level categories." Also: "collecting a lot of
information about a variable **does not by itself make the variable more 'real.'**"

`[OURS]` If we planned to lean on concreteness as a headline voice dimension, the source paper argues
against that weight. It remains our best marketing-outcome bet via Packard & Berger (2021), but the
norming authors' own scepticism should appear alongside it.

**And do not label it "sensory richness" or "multisensory concreteness".** The instructions explicitly
included action-based experience, yet the result correlates r = .92 with the visually biased MRC norms
and correlates **negatively with auditory strength** (−.259 for their norms, −.234 for MRC; *deafening*
scores 1.41 concreteness against 5.00 auditory strength, *noisy* 1.69 against 4.95). Table 3's full
pattern — Visual .449, Haptic .410, Olfactory .187, Gustatory .023 (n.s.), Auditory −.259 — shows the
measure is roughly **visual-plus-haptic imageability**, not general sensory richness. The authors' own
gloss: "raters cannot take into account several senses at the same time."

### 7.8 One non-contradiction worth recording

**Nothing in Berger or Kronrod contradicts the LIWC-free decision, and Berger reinforces it.** Their
only automated affect resource is LIWC2007, with no licence stated, obtained by personal courtesy from
Pennebaker and Booth. There is no reuse precedent in the literature to lean on. If a *JMR* paper had to
get LIWC by asking its authors nicely, our reading of the EULA is not unusually cautious.

---

## 8. What remains open

Ordered by how much each blocks. Items 1 and 2 are on the critical path.

1. **Brysbaert reuse permission, and who controls it.** One email to marc.brysbaert@ugent.be, asking
   both for written commercial-use permission and **who holds the right** — the authors or the
   Psychonomic Society. Concreteness does not ship until this is answered in writing. If the answer is
   the publisher, the path lengthens materially and MRC becomes the working assumption rather than the
   fallback.
2. **MRC's own licence.** Still unverified in our documents. Brysbaert's paper says nothing about it,
   and MRC's status is not a corollary of anything in these seven papers. This must be established
   independently before MRC can be treated as the shipping source.
3. **MRC out-of-vocabulary rate on real brand copy.** The substitution decision reduces to whether
   4,292 lemmas give adequate coverage against Brysbaert's 39,954. This is an empirical question we can
   answer ourselves, needs nobody's permission, and is the cheapest open item on the list. `[OURS]`
   Expectation: adequate for common nouns, poor for product names, technical terms and neologisms —
   which are exactly the most concrete words — so a brand-dependent downward bias is plausible and must
   be measured, not assumed. If OOV is high, a hybrid that reports coverage alongside the score is
   available.
4. **Independent evidence for our POS-rate and dependency-parse features.** Grieve tested no
   grammatical measure at all, so roughly a third of our feature set has no head-to-head ranking
   evidence. The lead from Grieve's own bibliography is **Baayen, van Halteren & Tweedie (1996), *LLC*
   11:110–20, "Outside the cave of shadows: using syntactic annotation to enhance authorship
   attribution"**. Retrieve it. This is now the highest-value unclosed literature gap, having displaced
   the LIWC-agreement question that §4 closed.
5. **Whether the OSF Big Two deposit carries a licence, and what the 447-term artefact actually is.**
   Check `osf.io/p7fzb` directly (the URL printed in the paper carries a peer-review anonymous view
   token that may no longer resolve). Low priority — we have decided not to ship these terms — but it
   would settle the 376-versus-447 discrepancy in our notes.
6. **The audit of our hand-authored stance categories against Pietraszkiewicz's seeding warning.** Were
   certainty, hedging, politeness, positive evaluation or urgency seeded from rating-scale or
   questionnaire vocabulary? Their finding is that scale-derived language "is not particularly effective
   at capturing the constructs as they are manifest in verbal behavior". This is a self-audit, not a
   retrieval task, and it should happen before those categories ship.
7. **The substitute for Humphreys & Wang's standard-dictionary comparison.** We know the requirement and
   we know we cannot meet it as written. Choosing between the open-dictionary comparison and the
   human-coded gold set — or committing to both — is a decision, not a research question, and it should
   be made and written into `BRAND_VOICE_METRICS.md` §6 rather than left as a known gap.
8. **Whether a brand's own published copy predicts independently measured brand-voice perception.**
   Unchanged and still gating everything. None of the seven papers touches it. The nearest evidence
   remains Xu et al. (ICWSM), where brand-owned copy reached R² ≈ 0.10 and was significantly the
   weakest of three signals — on 14.0-word tweets, below every threshold we have. A documented absence
   would still be a valid finding here: it would mean the premise is untested rather than disproven.
