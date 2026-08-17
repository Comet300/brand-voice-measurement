# Extraction: Pietraszkiewicz et al. (2019), "The Big Two Dictionaries"

**Source file:** `<PAPERS_DIR>/_system_appendPDF_proof_hi.pdf`
**Citation:** Pietraszkiewicz, A., Formanowicz, M., Gustafsson Sendén, M., Boyd, R. L., Sikström, S., & Sczesny, S. (2019). The Big Two Dictionaries: Capturing agency and communion in natural language. *European Journal of Social Psychology*, 49(5), 871-887. doi:10.1002/ejsp.2561
**Document type:** Wiley accepted-manuscript / peer-review proof, 54 PDF pages, "For Peer Review" watermark on every page. Producer metadata: `Appligent AppendPDF Pro 6.0` / `Aspose.PDF for Java 18.3`, created 2018-11-24.
**Extraction method:** `pdftotext -layout` for prose; per-page `pdftotext` plus direct PDF page rendering (Read tool `pages`) to verify every table cell. Tables 1, 2, 3, 4, 6, A1 were each read off the rendered page image to confirm the layout-mode transcription. Table A2 (the dictionaries) was parsed column-wise by character offset; the resulting counts (192 Agency / 184 Communion) match the counts the paper states in prose, which is the cross-check.

---

## TARGET 1 — Study 2 per-category correspondence with LIWC

### Important framing correction (read this before using the numbers)

**The paper does NOT report correlations between the Agency/Communion dictionaries and LIWC categories.** There is no r, no coefficient of correlation, no shared-variance statistic between dictionary *scores computed on texts*. Study 2 is a **dictionary-to-dictionary comparison of word lists**, not a text-level agreement study. Two metrics are reported:

1. **Direct overlap** = Jaccard similarity coefficient (Intersection over Union) between the two word lists. Verbatim: *"The overlap between each pair of two dictionaries (also called the Intersection over Union, or Jaccard Similarity Coefficient; Kosub, 2016) is defined as the shared number of words that appear in both dictionaries, divided by the total number words in both dictionaries."* Range 0 to 1.
2. **Semantic similarity** = cosine of the angle between LSA vectors representing each *dictionary* (not each text), computed on the English pre-defined semantic space at `www.semanticexcel.com`. Range -1 to 1.

So this paper does **not** answer "what agreement does an independently-built dictionary achieve against LIWC when both are run over the same corpus." It answers "how much do the word lists overlap, and how close are the lists in a semantic space." That distinction is load-bearing for our purposes — see Design Implications.

Also note: word-stem expansion was capped. Verbatim: *"Therefore, we limited the expansion to the 2,500 most common English words in the Google N-grams database, which constitutes almost ninety percent of the words in typical texts."*

### Comparator LIWC2015 categories used (paper's own grouping)

- **Agency-related (6):** Cause (*create, make, affect*), Achievement (*earn, hero, win*), Reward (*approach, confident, earn*), Insight (*think, know, consider*), Power (*up, over, best*), Work (*job, majors, team*)
- **Communion-related (4):** Family (*daughter, husband, aunt*), Friends (*buddy, friend, neighbor*), Social (*hug, honey, pa*), Affiliation (*share, relation, social*)
- **Unrelated / discriminant (3):** Numbers (*second, thousand, first*), Space (*down, in, thin*), Ingestion (*dish, eat, pizza*)

Selection basis, verbatim: *"We based our selection on the theoretical definition of agency and communion provided by Diehl et al. (2004). Our categorization of dictionaries was also compared with Decter-Frain and Frimer's (2016) rankings of the 2007 edition of LIWC dictionaries."* Footnote 1: Decter-Frain and Frimer had *"five coders"* score every LIWC2007 category +1 (agentic), -1 (lack of agency), 0 (neutral), same again for communion; the present authors checked that their related categories scored near 1 and their unrelated categories near 0.

### Table 2 — Percentage of overlap in words common in pairwise dictionaries (FULL, 15x15 lower triangle)

Note (verbatim): *"The percentage of overlap assumes values between 0 (no overlap) and 1 (maximum overlap)."*

| | | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Agency | – | | | | | | | | | | | | | | |
| 2 | Communion | 0 | – | | | | | | | | | | | | | |
| 3 | Cause | .07 | 0 | – | | | | | | | | | | | | |
| 4 | Achievement | **.28** | 0 | .13 | – | | | | | | | | | | | |
| 5 | Power | **.03** | .03 | .06 | .07 | – | | | | | | | | | | |
| 6 | Reward | **.26** | .01 | 0 | .39 | .06 | – | | | | | | | | | |
| 7 | Work | **.06** | .05 | .03 | .13 | .17 | .05 | – | | | | | | | | |
| 8 | Insight | **.07** | .05 | .07 | .03 | .01 | 0 | .04 | – | | | | | | | |
| 9 | Family | 0 | **.06** | 0 | 0 | 0 | 0 | 0 | 0 | – | | | | | | |
| 10 | Friends | 0 | **.15** | 0 | 0 | 0 | 0 | .06 | 0 | .04 | – | | | | | |
| 11 | Social | .01 | **.08** | 0 | 0 | .06 | 0 | .01 | .04 | .13 | .09 | – | | | | |
| 12 | Affiliation | 0 | **.22** | 0 | 0 | .01 | 0 | .05 | .01 | .11 | .17 | .74 | – | | | |
| 13 | Numbers | **0** | **0** | 0 | .01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | – | | |
| 14 | Space | **0** | **0** | 0 | 0 | .03 | 0 | 0 | 0 | 0 | 0 | .01 | 0 | 0 | – | |
| 15 | Ingestion | **0** | **0** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | – |

Bold = the convergent and discriminant cells of interest (columns 1 and 2).

**Convergent overlap, Agency dictionary vs its 6 theoretically related LIWC categories:** Achievement **.28**, Reward **.26**, Insight **.07**, Cause **.07**, Work **.06**, Power **.03**.
**Convergent overlap, Communion dictionary vs its 4 related LIWC categories:** Affiliation **.22**, Friends **.15**, Social **.08**, Family **.06**.
**Discriminant overlap:** Agency and Communion each show **0** against Numbers, Space, and Ingestion — all six cells are exactly 0.
**Agency x Communion overlap = 0**, by construction. Verbatim: *"The overlap score did not show any overlap between the Agency and Communion dictionaries, because they include different words."*

Cross-lane (divergent) overlap is essentially nil: Agency vs Family/Friends/Affiliation = 0, vs Social = .01; Communion vs Cause/Achievement = 0, vs Reward = .01, vs Work = .05, vs Insight = .05, vs Power = .03.

### Table 3 — Semantic similarity (LSA cosine) between LIWC, Agency and Communion dictionaries (FULL, 15x15 lower triangle)

Note (verbatim): *"The percentage of overlap assumes values between -1 (maximally dissimilar representations) and 1 (maximum semantic similarity), 0 represents unrelated semantic representation"* (the note reuses the word "overlap" but the table is the cosine metric).

| | | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Agency | – | | | | | | | | | | | | | | |
| 2 | Communion | .31 | – | | | | | | | | | | | | | |
| 3 | Cause | .42 | .17 | – | | | | | | | | | | | | |
| 4 | Achievement | **.71** | .28 | .34 | – | | | | | | | | | | | |
| 5 | Power | **.29** | .33 | .24 | .37 | – | | | | | | | | | | |
| 6 | Reward | **.62** | .25 | .28 | .68 | .22 | – | | | | | | | | | |
| 7 | Work | **.34** | **.42** | .22 | .42 | .39 | .22 | – | | | | | | | | |
| 8 | Insight | **.42** | .30 | .34 | .26 | .13 | .20 | .17 | – | | | | | | | |
| 9 | Family | 0 | **.25** | .03 | -.01 | .24 | .05 | .09 | .01 | – | | | | | | |
| 10 | Friends | 0 | **.27** | 0 | .01 | .14 | .04 | .10 | .06 | .33 | – | | | | | |
| 11 | Social | .26 | **.55** | .17 | .16 | .38 | .20 | .25 | .29 | .61 | .46 | – | | | | |
| 12 | Affiliation | .10 | **.61** | .12 | .12 | .26 | .13 | .27 | .11 | .48 | .55 | .68 | – | | | |
| 13 | Numbers | **.03** | **0** | .01 | .04 | .07 | .05 | .05 | .02 | .02 | .10 | .10 | .03 | – | | |
| 14 | Space | **.04** | **.07** | .06 | .09 | .21 | .05 | .06 | .02 | .02 | .02 | .10 | .10 | .21 | – | |
| 15 | Ingestion | **.03** | **.08** | .06 | .01 | .08 | .05 | .06 | .05 | .14 | .05 | .13 | .14 | .10 | .23 | – |

**Convergent cosine, Agency vs its 6 related LIWC categories:** Achievement **.71**, Reward **.62**, Cause **.42**, Insight **.42**, Work **.34**, Power **.29**.
**Convergent cosine, Communion vs its 4 related LIWC categories:** Affiliation **.61**, Social **.55**, Friends **.27**, Family **.25**.
**Discriminant cosine:** Agency vs Numbers **.03**, Space **.04**, Ingestion **.03**. Communion vs Numbers **0**, Space **.07**, Ingestion **.08**.
**Agency x Communion cosine = .31.** Verbatim: *"The semantic similarity score indicated a moderate semantic relation between agency and communion, thus indicating that in natural language they are used in similar context, for example in self- and other evaluations."*

Note the sign anomaly the paper does not comment on: Family x Achievement = **-.01** is the only negative cell in Table 3.

### What the paper says about the pattern (verbatim, condensed)

- *"For Agency, the highest overlap and semantic similarity scores occurred between Achievement and Reward dictionaries, followed by Insight, Cause, Power, and Work. This indicates that Agency is conceptually more similar to Achievement than to Work. For the semantic similarity score, Work was more similar to Communion than Agency. That is, Agency was not as associated with Work and Power as expected."*
- *"For Communion, the overlap and semantic similarity also varied. The highest overlap was with Affiliation, followed by Friends, Social, and Family."*
- *"Finally, the dictionaries assumed to be unrelated to agency and communion (Numbers, Space, Ingestion) showed zero or very close to zero (0 - .003) overlap with the proposed dictionaries, and the lowest semantic similarity cosine score (0 – 0.08)."* — the "(0 - .003)" range is finer-grained than Table 2's two-decimal cells, which all read exactly 0; the cosine range 0-0.08 does match Table 3.
- *"The semantic similarity scores tend to have higher values than the overlap scores."*
- Conclusion: *"the analysis of direct overlap and semantic similarity indicated that the proposed dictionaries of Agency and Communion both showed satisfactory convergent and discriminant validity."*

**Headline number for our purposes:** two dictionaries built independently but for the *same nominal construct* share at most **28%** of their vocabulary (Jaccard .28, Agency vs LIWC Achievement) and typically **3-15%**. The strongest LSA cosine to any single LIWC category is **.71**.

---

## TARGET 2 — Dictionary size and construction

### Size, as published

Verbatim: *"In short, the final Agency dictionary consists of 192 words and the final Communion dictionary consists of 184 words."*

**Total = 376 terms.** I independently parsed Table A2 (pp. 48-51 of the manuscript / PDF pages 51-54) column-wise and counted **192 Agency entries and 184 Communion entries**, matching the prose exactly.

**Does 376 match the "447 terms" figure catalogued for the OSF standardized version? NO.** The published paper is 376 terms (192 + 184). 447 is 71 terms larger. The paper contains no figure of 447 and no mention of a standardized or revised release. **INFERENCE (flagged):** the OSF 447-term artefact is either (a) a later revision, (b) the *alternative* scale-derived dictionaries described in Supplemental Study 1 bundled in, or (c) a stem-expanded / de-asterisked variant. The paper cannot adjudicate this. Anyone relying on the 447 figure must verify against the OSF project directly — the paper's number is 376.

Terms are stems with wildcards: *"Note. The asterisk indicates the acceptance of all letters, hyphens, or numbers following its appearance."* Entries include multi-word items (`common good`, `common ground*`, `middle ground`) and function words / pronouns (Agency: `do`, `make`, `take`, `will`, `should*`, `sure`, `you`, `you'*`, `your`, `yours`, `yourself`, `self`, `self-*`, `won't`; Communion: `our`, `ours`, `us`, `we`).

Notable deliberate inclusions, verbatim: *"we deeply relied on the domain expertise of our DCC to make executive decisions to include language that are known to be diagnostic of agency or theoretically-congruent outcomes, including future orientation (words like "will" and "won't"...). Similarly, the committee included words that are known to be diagnostic of higher confidence / social standing (as evidenced by "you" words; Kacewicz et al., 2013). "You" words are also the primary driver of the "Clout" LIWC2015 summary measure..."*

### Construction — the 4 steps (Appendix, verbatim details)

**Step 1. Word Collection.**
- Judges: *"a committee (Dictionary Creation Committee, DCC) of 6 to 8 judges."* Qualifications: *"All members of the committee were experts in social psychology and language analysis (i.e., agency and communion concepts were already known to them), were native English speakers, and were present and active during each stage of the process."*
- Single seed definition — Diehl et al. (2004, pp. 1-2): *"Agency-oriented individuals experience fulfilment through their individual accomplishments and their sense of independence and separateness, whereas communion-oriented individuals experience fulfilment through their relationships with others and their sense of belonging."*
- Generation was independent then merged: *"The DCC members independently generated word lists for each category."*
- **Candidate counts (verbatim):** *"Altogether, the DCC generated 70 initial terms for agency and 291 for communion."*
  - **This is a striking asymmetry that the paper never explains:** the Agency dictionary *grew* from 70 candidates to 192 final terms (net +122), while Communion *shrank* from 291 to 184 (net -107). The growth is presumably via the Step-4 re-evaluation which explicitly admits *"previously unconsidered words"*, but the paper gives no per-round audit trail.

**Step 2. Judge Rating Phase — the rating task and inclusion threshold.**
- Task, verbatim: *"the members of DCC rated each word in each dictionary in terms of "goodness of fit" to the dictionary."*
- **Inclusion threshold, verbatim: *"In order for a word to remain in a given dictionary, a majority of judges had to agree on its inclusion."*** No numeric rating scale is described, no inter-rater agreement statistic (no kappa, no ICC, no percent agreement) is reported anywhere in the paper.
- Dispute handling: *"In case of disputes, several online sources and corpora were referenced to determine a words common use, inflection, and meaning. We removed words from the dictionaries for which judges could not decide on appropriate category placement."*

**Step 3. Psychometric analyses.** Six corpora, verbatim: *"37, 214 blogs written by several thousand individuals (see Schler, Koppel, Argamon, & Pennebaker, 2006), all books from Project Gutenberg (N = 25,792), New York Times articles (N = 33,313), natural speech transcriptions (N = 2,968), public Twitter user timelines (N = 10,707), and a large collection of expressive writing samples (N = 5,976)."* (The "37, 214" typo for 37,214 is in the original.) Tooling: *"We used the Meaning Extraction Helper software (MEH; Boyd, 2017)."* Word-level intra-correlations tested internal consistency; word-level inter-correlations against non-dictionary common words informed exclusion.

**Step 4. Re-evaluation.** Criteria, verbatim: *"threat to internal consistency based upon statistical performance (exclusion criterion), conceptual fit within the construct domain (inclusion criterion), sufficiently low base-rates in test corpus, suggesting statistical and/or semantic unreliability (exclusion criterion), and previously unconsidered words that showed agreed-upon conceptual fit in the construct domain (inclusion criterion)."* Voting: *"The DCC voted on each word, considering factors such as conceptual fit (i.e., whether a word possessed face validity for agency/communion categories) and its statistical properties (e.g., whether the word was strongly negatively correlated with the WIP category totals). It took two rounds until the re-evaluation cycle stopped and all DCC judges agreed that both dictionaries were an adequate reflection of the constructs."*

### Table A2 — the full dictionaries as published

**Agency Dictionary (192 terms), verbatim, in the paper's alphabetical order:**

able, accomplish\*, accurac\*, accurate\*, achiev\*, acquir\*, actualiz\*, adaptab\*, adept\*, ambition\*, ambitious\*, aptitude\*, aptly, aptness, aspiration\*, aspire\*, aspiring, assert\*, attain\*, authoritative\*, autonomous\*, autonomy, capab\*, careful\*, choice, choices, clever\*, compet\*, completion, confident, confidently, conquer\*, conscientious\*, contemplat\*, contend\*, contest\*, decid\*, decision\*, decisive\*, defeat\*, deliberat\*, dependable, determin\*, difficult\*, do, doable, doing, eager\*, earn, earned, earning, earns, easiness, easy, effective\*, efficien\*, effort\*, empowered, enact\*, endeavor\*, establish, established, establishes, establishing, exact\*, expert\*, fail\*, fluen\*, freedom\*, freely, goal, goal-oriented, goals, importan\*, independ\*, individualist, insight\*, intent\*, intuition, intuitive\*, keen\*, know\*, liberties, liberty, logic\*, loner\*, made, make, makes, making, mastered, masterful\*, mastering, mastery, motivat\*, need, needed, needing, needs, objectiv\*, obtain\*, opportun\*, overcame, overcome, overcomes, overcoming, persever\*, persist\*, persistent, pioneer\*, practic\*, pragmat\*, prevail\*, pride, prideful\*, priorit\*, proactive\*, productive\*, productivity, proficien\*, prosper\*, proud\*, purpose\*, pursu\*, rational\*, realiz\*, rebel\*, recog\*, reliab\*, reputation\*, resilien\*, resolute\*, resolution, resolv\*, responsib\*, reward\*, risk\*, savv\*, score, scored, scores, scoring, self, self-\*, should\*, significant\*, skill, skilled, skillful\*, skills\*, smart, smartly, steadfast\*, strive\*, striving\*, struggl\*, stubborn\*, succeed\*, success\*, sure, take, takes, taking, tenac\*, think\*, thought, took, tried, tries, triumph\*, trying, unaided, unyielding\*, vanquish\*, victor\*, will, willing\*, willpower, win, winner\*, winning\*, wins, wit, wits, witting\*, won, won't, you, you'\*, your, yours, yourself

**Communion Dictionary (184 terms), verbatim, in the paper's order (note: `inclusiv*` appears last, out of alphabetical order, in the original):**

accept\*, accommodat\*, accompan\*, accord, affab\*, affection\*, affiliat\*, affinity, agree\*, aid, aided, aiding, allegian\*, alliance\*, allies, ally, altruis\*, amenab\*, amiab\*, amicab\*, amigo\*, apolog\*, appreciat\*, assist\*, benevolen\*, buddies, buddy, care, cared, cares, caring\*, ceremon\*, charit\*, chat, chats, chatted, chatting, civic, civil\*, closeness, collab\*, colleague\*, collective\*, common good, common ground\*, commun\*, companion\*, compassion\*, compromis\*, concert\*, confer\*, congrat\*, consen\*, considerate\*, contribut\*, conversat\*, converse, conversed, converses, conversing, cooperat\*, counsel\*, courteous\*, crew, democr\*, dialogue\*, discuss\*, educat\*, empath\*, equitab\*, familial, families, family, familys', family's, fellow\*, festiv\*, forgave, forgiv\*, frat\*, friend\*, generos\*, generous\*, grateful\*, gregarious\*, group\*, guidanc\*, harmon\*, help\*, honest\*, hospitab\*, hospitality, human\*, impartial\*, interpersonal\*, intima\*, justice, justly, kin, kindly, kindness, kinship, law, lawful\*, laws, learn\*, love\*, loving\*, loyal\*, magnanimous\*, marriag\*, matrimon\*, member\*, middle ground, mingl\*, mutual\*, negotiat\*, neighbor\*, nurtur\*, offer\*, oneness, open-mind\*, our, ours, pal, pals, participat\*, partied, parties, partner\*, party\*, philanth\*, pluralis\*, polite\*, public, publicly, recipr\*, recommend\*, reconcil\*, relationship\*, request\*, respect\*, ritual\*, roommate\*, sacrific\*, selfless\*, servic\*, share, shared, shares, sharing, sincer\*, socia\*, societ\*, solidarity, soror\*, squad\*, suggest\*, support\*, sympath\*, talk\*, taught, teach\*, team\*, thank\*, together\*, tradition\*, treatise\*, treaty, tribe\*, trust\*, truth\*, unanim\*, unif\*, unite\*, uniting, unity, unselfish\*, us, volunt\*, we, welcom\*, welfare, inclusiv\*

---

## TARGET 3 — Study 3, subjective ratings (convergent validity vs human judgment)

### What was correlated with what

Human ratings came from a **secondary dataset**, not collected here: Fiske & Dupree (2014). Verbatim: *"Fiske and Dupree (2014) asked 116 American adults (65 men; M<sub>age</sub> = 37.91, SD = 13.57) to evaluate a list of 42 common American professions on the dimensions of competence and warmth (which will be subsequently referred to as agency and communion, Abele et al., 2008)."*

**The dictionary side is NOT a word-count on texts.** It is an LSA cosine between each single profession *word* and each dictionary. Verbatim: *"we measured the semantic similarity between the Agency and Communion dictionaries and individual words from the list of selected professions."* Semantic space built from *"a media news corpus containing approximately 800,000 Reuters news messages published in 1996 and 1997."*

Exclusions, verbatim footnote 3: *"As the tool semanticexel.com is unable to analyze two-word expressions, we had to exclude the following jobs from the analysis: taxi driver, truck driver, bus driver, factory worker, fast food worker, garbage collector, customer service, retail worker, construction worker, office clerk, and child care worker. For landscapers we did not received any results, probably because this word did not appear often in the analyzed textual corpus."* — 42 minus 11 minus landscapers. The paper elsewhere says *"the 31 professions"* while every reported df is 30 (implying N = 32). **INFERENCE (flagged): the reported N is internally inconsistent by 1-2 cases.**

### Headline coefficients (verbatim)

- *"The correlation coefficients between the semantic similarity scores and the self-reported ratings were **r(30) = .58, p = .001 for agency** and **r(30) = .52, p = .003 for communion**."*
- LIWC-based comparison indices: *"All five semantic similarity scores for agency and four semantic similarity scores for communion were averaged to form LIWC agency\* and LIWC communion\* scores."* (Paper says "five" here but lists six agency categories — Achievement, Cause, Insight, Power, Reward, Work — and says "the six scores for agency" in Study 4. **Internal inconsistency, flagged.**)
- *"The correlations between these semantic similarity scores and the self-reported ratings were significant, but slightly lower in comparison to the correlations reported in the previous paragraph, that is **r(30) = .55, p = .002 for LIWC agency\*** and **r(30) = .39, p = .034 for LIWC communion\***."*
- Conclusion: *"the newly created dictionaries correlated higher with self-reported agency and communion from Fiske and Dupree (2014) than with existing LIWC dictionaries capturing semantically similar content."*

### Table 4 — Pairwise Pearson r between the semantic similarity scores for the six word lists used in Study 3 (FULL)

Note (verbatim): *"\* p < .05; \*\* p < .01"*

| Variable | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| 1. Agency (dictionary) | .45\* | **.58\*\*** | .28 | .74\*\* | .02\* |
| 2. Communion (dictionary) | | .34 | **.52\*\*** | .42\* | .47\*\* |
| 3. Agency (mean rating) | | | .43\* | .55\*\* | -.10 |
| 4. Communion (mean rating) | | | | .33 | .39\* |
| 5. LIWC Agency\* | | | | | .22 |
| 6. LIWC Communion\* | | | | | |

Column key: 2 = Communion (dictionary), 3 = Agency (mean rating), 4 = Communion (mean rating), 5 = LIWC Agency\*, 6 = LIWC Communion\*.

**Convergent cells (bold):** Agency dictionary x Agency human rating = **.58\*\***; Communion dictionary x Communion human rating = **.52\*\***.
**Discriminant / cross cells:** Agency dictionary x Communion human rating = **.28** (n.s.); Communion dictionary x Agency human rating = **.34** (n.s.). Discriminant separation is therefore real but modest — .58 vs .28 and .52 vs .34.
**LIWC comparators:** LIWC Agency\* x Agency rating = .55\*\*; LIWC Communion\* x Communion rating = .39\*. The two proposed dictionaries beat their LIWC counterparts by **.03** (agency) and **.13** (communion) — a thin margin on N ≈ 31.
**Human ratings of agency and communion themselves correlate .43\*** with each other, i.e. the two "orthogonal" human dimensions are not orthogonal in this dataset.
**Table 4 data anomaly:** cell 1x6, **Agency (dictionary) x LIWC Communion\* = .02\***, is flagged as p < .05 despite r = .02 on N ≈ 31 (which cannot be significant). This is verified from the rendered page image, so it is the paper's error, not an extraction error. Treat Table 4's significance flags with suspicion.

### The paper's own benchmark against prior human-judge work (verbatim)

*"These results are promising in light of past findings which assessed agentic and communal content generated freely by participants and participants' self-ratings (Uchronski, 2008), which showed low correlation for communion (r = .28, p < .02) and non-significant correlation for agency (r = .11, p = ns)."*

Also verbatim: *"The relationship appeared to be relatively strong, particularly in comparison to general small effects of language reported in previous studies (e.g., Formanowicz, Cisłak, Horvath, & Sczesny, 2015; Merkel, Maass, & Frommelt, 2012)."*

---

## TARGET 4 — Study 4, advertisements (register-matched validation)

### Corpus

- Source, verbatim: *"a data set of job advertisements published on one of the most popular U.S. online job boards, namely Monster.com. Our input dataset consisted of 20,000 job advertisements published in 2016 and collected utilizing a computerized tool."*
- Filtering: job titles screened *"with the help of a computer algorithm"*; occupations restricted to one ISCO-08 skill band, verbatim: *"we included professions that belong to the same skill-level group (i.e., "Professionals", Skill Level 4) which enabled us to control for the particular capacities that are required to successfully work in any specific job."*
- Occupations and their sex composition, verbatim: *"The male-dominated jobs were engineer (95.3% men) and computer programmer (74% men); the female-dominated jobs were early childhood educator (88% women) and registered nurse (90% women)."*
- **Analysed sample, verbatim: *"The final sample consisted of 1,291 real-world job advertisements (6.5% out of 20,000), including 50.9% male-dominated and 49.1% female-dominated ads."***

### Table 5 — Composition of coded advertisements in Study 4 (FULL)

| Professions | N | % |
|---|---|---|
| **Male-dominated** | | |
| Engineer | 342 | 26.5 |
| Computer programmer | 315 | 24.4 |
| **Female-dominated** | | |
| Early child educator | 69 | 5.3 |
| Registered nurse | 565 | 43.8 |

(Sums to 1,291 and 100.0%. Note the extreme cell imbalance: registered nurse is 43.8% of the corpus, early child educator only 5.3% — so "female-dominated" is nearly synonymous with "nursing ads" here.)

### What was measured

Verbatim: *"We used a previously developed computerized tool (Pietraszkiewicz, Soppe, & Formanowicz, 2017) to analyze the data. First, we calculated the total number of words for every job description. ... Then, we gave each advertisement agency and communion scores, representing the percentage of total agentic and communal words in each."* So Study 4 **is** a true word-count-rate application — the only study in the paper that is.

Verbatim: *"Agency and communion scores were moderately, negatively correlated, r(1291) = -.24, p < .001."* (df is written as 1291, not 1289; **the paper's df is off by 2** — flagged.)

### Table 6 — Descriptive statistics for the variables used in Study 4 (FULL)

Note (verbatim): *"Agency and Communion scores represent the percent of words from each category that were found in male-dominated or female-dominated job advertisements."*

| | Variable | M | SD | Mdn | Skew | Min | Max |
|---|---|---|---|---|---|---|---|
| **Male-dominated** | Agency | 5.39 | 1.89 | 5.79 | 0.57 | 0 | 13.41 |
| | Communion | 3.40 | 1.52 | 3.09 | 0.62 | 0 | 9.91 |
| **Female-dominated** | Agency | 4.28 | 2.24 | 4.23 | 0.52 | 0 | 11.94 |
| | Communion | 6.43 | 2.45 | 6.14 | 0.43 | 0 | 18.37 |

Note the **Min = 0 in all four cells** — at least one advertisement in every cell scored zero agentic (or zero communal) words. The paper never remarks on this or on ad length. See Target 6.

### Effect sizes — mixed-design ANOVA (verbatim)

Design: *"a mixed-design ANOVA with jobs (male-dominated, female-dominated) as a between-subjects factor and wording (agency score, communion score) as a within-subjects factor."*

| Effect | Statistic (verbatim) |
|---|---|
| Main effect of job | **F(1, 1289) = 158.38, p < .001, η² = .11** |
| Main effect of wording | **not significant (p = .37)** |
| wording × job title interaction | **F(1, 1289) = 597.31, p < .001, η² = .32** |

Pairwise comparisons, Bonferroni-adjusted (verbatim):

| Contrast | Means | p | η² |
|---|---|---|---|
| Agentic words: male-dominated > female-dominated | M = 5.39%, SD = 1.89% vs. M = 4.28%, SD = 2.24% | p < .001 | **η² = .07** |
| Communal words: female-dominated > male-dominated | M = 6.43%, SD = 2.45% vs. M = 3.40%, SD = 1.52% | p < .001 | **η² = .04** |
| Within male-dominated: agentic > communal | M = 5.39%, SD = 1.89% vs. M = 3.40%, SD = 1.52% | p < .001 | **η² = .018** |
| Within female-dominated: communal > agentic | M = 6.43%, SD = 2.45% vs. M = 4.28%, SD = 2.45% | p < .001 | **η² = .02** |

**Reporting error, flagged:** the last row's agency SD is printed as **2.45%** in the text but Table 6 gives **2.24** for female-dominated Agency. Table 6 (verified from the page image) is the authoritative value. Also note the pairwise η² values (.018-.07) are all *smaller* than the omnibus interaction η² = .32, which is unusual and suggests the η² are computed on different error terms; the paper does not explain.

### Continuous dose-response — regression on percent men (verbatim)

Method: *"we conducted a regression analysis using the Maximum Likelihood Robust estimator in Mplus 7 (Muthén & Muthén, 1998-2012)"*, with percent men per occupation taken from *"the United States Department of Labor, 2016"*.

| Outcome | β | SE | p | R² | SE(R²) | p(R²) |
|---|---|---|---|---|---|---|
| Agency score | **.30** | 0.03 | < .001 | **.09** | 0.02 | < .001 |
| Communion score | **-.60** | 0.02 | < .001 | **.36** | 0.02 | < .001 |

Verbatim: *"the higher the percentage of men in the profession the more agentic and the less communal words were used in the job descriptions. The relationship however was stronger for communion as indicated by the R²."*

### Incremental validity over LIWC (verbatim)

Both analyses predict **percent men** from the proposed dictionary score **plus** the averaged LIWC comparator score (LIWC agency\* = mean of Achievement, Cause, Insight, Reward, Power, Work; LIWC communion\* = mean of Family, Friend, Social, Affiliation).

- Agency model: *"The proposed Agency dictionary and LIWC agency\* score significantly predicted the percentage of men in the professions (**R² = .15; β = .24, p < .001** for the proposed dictionary and **β = .25, p < .001** for the LIWC agency\* score)."* — i.e. the two predictors carry **essentially equal weight** (.24 vs .25).
- Communion model: *"The proposed Communion dictionary and LIWC communion\* score significantly predicted the percentage of men in the professions (**β = -.69, SE = 0.03, p < .001** for the proposed dictionary and **β = .14, SE = 0.03, p < .001** for the LIWC communion\* score)."* No R² is reported for the communion model.
- Verbatim: *"The proposed dictionaries predicted a negative correlation with communion when the percentage of males in a job were higher, while the existing LIWC dictionaries (Family, Friend, Social and Affiliation) predicted a positive relationship."* — the two instruments point in **opposite directions** on the same data.

### The paper's own causal caveat (verbatim)

*"However, the obtained results only suggest an association between agentic and communal content in everyday communication and gender role-congruency in job advertisements – they do not yet imply causal relationships."*

---

## TARGET 5 — Reliability / internal consistency

### Table 1 — The internal consistency of Agency and Communion dictionaries (FULL)

| Internal consistency | Agency | Communion |
|---|---|---|
| Standard scoring method | **.64** | **.60** |
| Binary (one hot) scoring method | **.87** | **.86** |

Note, verbatim in full: *"Agency and Communion scores represent Cronbach's alphas that were calculated using raw percentages scores (standard scoring method) or the presence/absence of a word in a given text (binary scoring method). Internal consistency was calculated separately across each of the 6 datasets i.e., Project Gutenberg (N = 25,792), New York Times articles (N = 33,313), natural speech transcriptions (N = 2,968), public Twitter user timelines (N = 10,707), and a large collection of expressive writing samples (N = 5,976) using standard Pearson correlations. These correlations were then averaged across all six datasets; internal consistency was calculated using the Spearman-Brown adjustment formula when collapsing across each dataset's internal consistency score."*

(The note says "the 6 datasets" but enumerates only 5 — the blogs corpus, N = 37,214, is missing from the list. Flagged.)

**No KR-20 is reported. No test-retest, no inter-rater reliability, no alpha confidence intervals.** The paper's only comparative claim is prose: *"Across six large, broadly representative corpora of text, both dictionaries were found to possess strong psychometric properties, with internal consistency metrics on a par with or exceeding other mainstream psychological text analysis dictionaries."* No comparison figures for those other dictionaries are given.

**Practical read:** the usable alphas are **.60-.64** under normal percentage scoring. The .86-.87 figures require a binary presence/absence scoring method, which is not how the dictionaries are applied in Study 4 (Study 4 uses percentages). Do not quote .87 as the reliability of the instrument as normally used.

### Table A1 — Descriptive statistics of completed dictionaries in relation to the six media sources (FULL)

Note (verbatim): *"Agency and Communion scores represent the percent of words from each category that were found across each text."*

| Dataset | M Agency | M Communion | SD Agency | SD Communion | Min Agency | Min Communion | Max Agency | Max Communion | Skew Agency | Skew Communion |
|---|---|---|---|---|---|---|---|---|---|---|
| Blogs | 2.87 | 2.30 | .95 | 1.16 | 0 | 0 | 9.23 | 14.29 | .79 | 1.43 |
| Books | 2.00 | 1.95 | .55 | .71 | 0 | 0 | 7.05 | 10.73 | -.01 | 1.15 |
| NYT | 2.04 | 2.17 | 1.09 | 1.30 | 0 | 0 | 15.95 | 14.15 | 1.06 | 1.12 |
| Natural Speech | 3.85 | 1.99 | 1.41 | 1.10 | 0 | 0 | 11.01 | 10.79 | .70 | 1.12 |
| Twitter | 2.68 | 2.71 | .85 | 1.48 | 0 | 0 | 10.69 | 39.46 | -.92 | 4.05 |
| Expressive | 3.46 | 2.53 | 1.92 | 1.86 | 0 | 0 | 20.55 | 14.81 | 1.01 | 1.38 |

**This table is the strongest register-sensitivity evidence in the paper, and it is not discussed.** Agency base rates swing from **2.00%** (Books) to **3.85%** (Natural Speech) — nearly double. Twitter Communion has **skew = 4.05** and **max = 39.46%** against a mean of 2.71% with SD 1.48 — i.e. on short texts the distribution is grossly non-normal and heavy-tailed. Twitter is also the only corpus where Agency skew goes negative (-.92). Every cell has **Min = 0**.

---

## TARGET 6 — Text length

**There is no stated minimum text length for applying the dictionaries, and no analysis of score behaviour as a function of text length. This is a documented absence.**

The only length-related statement in the entire paper, verbatim (Appendix, Step 3, about corpus cleaning): *"In some cases, we expanded the datasets to include new observations, whereas we cleaned other datasets by removing problematic observations (e.g., we removed non-English blog entries, and observations with fewer than 100 words)."*

That is a *data-cleaning* decision for the psychometric corpora, framed as removing "problematic observations". It is **not** presented as a validity threshold, is not carried through to Study 4 (no minimum length is applied or reported for the 1,291 advertisements), and is never justified.

Study 4 states *"First, we calculated the total number of words for every job description"* but **no descriptive statistics for advertisement length appear anywhere** — not in Table 5, not in Table 6. There is no word-count mean, median, or range for the ad corpus. So the register-matched validation cannot be checked for length adequacy from the paper alone.

**INFERENCE (flagged, not stated by the paper):** the Min = 0 cells throughout Table 6 and Table A1, plus the Twitter skew of 4.05, are exactly the signature of dictionary rates destabilising on short texts. The paper collected the evidence and did not analyse it.

---

## TARGET 7 — Data availability, OSF link, licence

### Verbatim statements (all three occurrences)

1. Acknowledgments section: *"The data used in this research and supplemental materials are available on our Online Science Framework (OSF) project site (https://osf.io/p7fzb/?view_only=a550602040ac4778a09e39302e7048a5)."*
2. Overview of the Present Research: *"The supplemental materials and the data used in this work are available on our Online Science Framework (OSF) project site (https://osf.io/p7fzb/?view_only=a550602040ac4778a09e39302e7048a5)."*
3. Study 3 Results: *"We provided the list of professions with obtained semantic similarity scores in the Supplemental Online Material (SOM) on our OSF project site."* Study 4 Method: *"The final dataset is provided in the SOM."*

**OSF project: `https://osf.io/p7fzb/`** — the URL as printed carries an anonymised-view token (`?view_only=a550602040ac4778a09e39302e7048a5`), which is a **peer-review anonymous link**, consistent with this being the review proof. **INFERENCE (flagged):** the token may or may not still resolve; the bare `osf.io/p7fzb` should be checked independently.

### Licence / reuse terms

**There is NO licence statement, no copyright line, no Creative Commons notice, and no reuse or redistribution terms anywhere in this document.** I searched the full extracted text for "licen", "copyright", "permission", "Creative Commons", "reuse", "accepted manuscript" — zero hits other than the "John Wiley & Sons, Ltd" footer on every page and the "For Peer Review" watermark. This is a **documented absence**.

**What IS stated (ethics, not licensing), verbatim:** *"The authors declare that there are no potential conflicts of interest with respect to the research, authorship, and/or publication of this article. The manuscript adheres to ethical guidelines specified in the APA Code of Conduct. In addition, all studies conformed the ethical principles of the national scientific organizations of the countries in which the authors conducted their work, that is American Psychological Association (United States), Schweizerischer Nationalfonds (Switzerland) and Sveriges Psykologförbund (Sweden). Studies were conducted ethically, results are reported honestly, work is original and not (self-plagiarized, and authorship reflects individuals' contributions."*

Funders named: Swiss National Science Foundation (164512); NIH (5R01GM112697-02); John Templeton Foundation (48503); NSF (IIS-1344257); Swedish Research Council (2017-02941, 2015-01229); Kamprad Family Foundation (20180281); Swedish Research Council for Health, Working Life (2014-2640, 2017–00418).

**Practical read for us:** the *word lists themselves* are printed in full in Table A2 of a Wiley journal article with no open licence attached, and the paper positions the dictionaries as *"a complement to the Linguistic Inquiry and Word Count (LIWC ... ) dictionary"* and *"supplementing the current version of LIWC"*. Anyone wanting to redistribute these 376 terms in a product needs to establish provenance and terms from the OSF deposit (or from the authors), not from the article PDF. The article gives no permission.

---

## TARGET 8 — Stated limits of dictionary approaches, and out-of-domain application

The Limitations section is short and entirely verbatim-quotable. Three limitations are named, plus one important scope caveat elsewhere.

### 8a. Context insensitivity, irony, sarcasm, idiom

*"One limitation of word count analysis is that it is context insensitive. Besides context it also ignores irony, sarcasm, and idioms. For instance, computer programs such as LIWC are inadequate for distinguishing between different meanings of the same word (Chung & Pennebaker, 2007). The word mad, for example, belongs to the LIWC Anger dictionary. But when speakers say things like "I'm mad about him," or "He's as mad as a hatter" the meaning and intent of their utterances will be miscoded (Tausczik & Pennebaker, 2010). **This limitation refers also to the proposed dictionaries of Agency and Communion.**"*

### 8b. No syntactic function — and this bites hardest on *other*-descriptions

*"Furthermore, frequency counts as a method of texts analysis do not allow for monitoring the linguistic function of a word in the sentence. In the sentence "He is a strong man", for instance, the adjective strong refers to a man. However, in the sentence, "He walks through a strong wind", strong refers to the wind, not to the man. **This is particularly problematic, when analyzing textual data of other-descriptions (e.g., textual corpora used in Study 3 and 4).** In future studies, this problem could be solved by using an open access algorithm that allows for determining the role of a word in the sentence (e.g., Stanford Natural Language Processing (NLP): Manning et al., 2014). This methodological approach increases the probability that agentic or communal words included in the sentence refer to the subject whose descriptions we would like to evaluate (e.g., professions in Study 3). **Nevertheless, our experience is that such incremental methodological refinements usually do not change the main results (see Boyd, 2017).**"*

Two things worth flagging about this passage. First, the authors **explicitly name their own Study 3 and Study 4 as the cases where the limitation bites** — i.e. they concede the register-matched validation (Study 4, advertisements) is the *most* exposed analysis in the paper. Second, the final sentence is an unsupported dismissal ("our experience is that...", cited to a book chapter, no data), and it argues *against* the dependency-parse approach our tool takes. See Contradicts Us.

### 8c. The construct is bounded by one definition

*"Finally, the Agency and Communion dictionaries presented in this reading were only based on one definition (i.e., Diehl et al., 2004) provided to the Dictionary Creation Committee, although many conceptualizations of Big Two have been developed. **Thus, this particular definition limits their content.**"*

They then report an explicit alternative-construction test (Supplemental Studies 1-4, in the SOM, not in this PDF): dictionaries built from the item pools of prior agency/communion *rating scales* (Abele & Wojciszke, 2014, pp. 199-200). Verbatim outcomes: *"The results indicated that the alternative dictionaries have less overlap and semantic similarity with the connected LIWC-dictionaries than Agency and Communion dictionaries"*; *"the correlation coefficients between the semantic similarity scores with alternative dictionaries and the self-reported ratings of competence and warmth ... were lower"*; *"the alternative dictionaries were less able to capture the differences in how male- and female-dominated jobs were advertised."* No numbers for the alternative dictionaries appear in this document.

Their conclusion is a strong and directly relevant claim, verbatim: *"we find that **the language used to describe the concepts of agency and communion that are in common use in self-report methodologies are not particularly effective at capturing the constructs as they are manifest in verbal behavior.**"*

### 8d. Out-of-domain application — what the paper does and does not say

**The paper never states a domain-of-validity boundary and never warns against applying the dictionaries outside the validation register.** There is no such caveat. On the contrary, the Future Research section actively encourages transfer to new registers, verbatim: *"our work facilitates the study of agency and communion in more accessible and sizable data sets (e.g. Twitter or Facebook posts) without the need to leverage significant human and financial resources."* That recommendation is made despite Table A1 showing Twitter to be the worst-behaved of the six corpora (Communion skew 4.05, max 39.46%).

The one adjacent caution is about *LIWC* being used as a proxy for the Big Two, verbatim: *"past research has used LIWC to indirectly investigate agency and communion in natural language (e.g., Decter-Frain & Frimer, 2016). **However, these results should be interpreted with caution as none of the current LIWC2015 dictionaries was developed to measure actual agentic and communal content and thus only offer proxy measures of both dimensions.**"* This is a construct-validity warning about borrowing an off-the-shelf category for a purpose it was not built for — the same failure mode as out-of-domain application, but the authors apply it only to LIWC, not to their own instrument.

They also flag the need for replication under other methods, verbatim: *"it would be highly recommended to verify whether the reported findings in this manuscript are replicable utilizing broader machine learning algorithms."*

---

## Internal inconsistencies found in the paper (all verified against rendered pages)

Recording these because they bear on how much weight the numbers can carry.

1. **Table 4, cell 1x6:** r = **.02** flagged **\*** (p < .05) on N ≈ 31. Impossible. Verified from page image.
2. **Study 3 N:** prose says *"the 31 professions"*; every df is 30 (implies N = 32); the exclusion arithmetic (42 − 11 − landscapers) gives 30.
3. **Study 3 LIWC agency\*:** *"All five semantic similarity scores for agency"* vs six categories listed (Achievement, Cause, Insight, Power, Reward, Work) vs *"the six scores for agency"* in Study 4.
4. **Study 4 df:** *"r(1291) = -.24"* should be r(1289); the ANOVA correctly uses F(1, 1289).
5. **Study 4 SD:** female-dominated Agency SD printed as **2.45%** in prose, **2.24** in Table 6.
6. **Table 1 note:** says *"each of the 6 datasets"* then lists 5 (blogs, N = 37,214, omitted).
7. **Appendix typo:** *"37, 214 blogs"*.
8. **Study 2 discriminant range:** prose *"(0 - .003) overlap"* vs Table 2 cells all reading exactly 0 at two decimals.
9. **Study 4 η²:** pairwise η² (.018-.07) all smaller than the omnibus interaction η² = .32, unexplained.
10. **Duplicate reference:** Abele, Uchronski, Suitner & Wojciszke (2008) appears twice in the reference list; a duplicated sentence about LIWC validation also appears twice on manuscript p. 4.
11. **Communion dictionary ordering:** `inclusiv*` is the final entry, out of alphabetical sequence — suggests a late manual addition.

---

## Bottom line for the brand-voice tool

- The single most decision-relevant number: **two dictionaries independently built for the same construct share at most 28% of their vocabulary (Jaccard) and typically 3-15%.** Lexicon-level agreement between independently constructed dictionaries for nominally identical constructs is *low*. This is a strong, citable, LIWC-free argument that no particular word list is privileged — including LIWC's.
- Against **human judgment**, this instrument achieves **r = .58 (agency)** and **r = .52 (communion)** — but via LSA cosine on single profession words against a Reuters space, on N ≈ 31, using *someone else's* ratings. Not a text-level word-count validation. Do not treat .58/.52 as a benchmark our word-count-rate features must hit.
- Their LIWC comparators hit **.55** and **.39** on the same task. The new dictionaries beat LIWC by **.03** and **.13**. A bespoke, expert-committee, four-round dictionary bought a **.03** improvement on agency over an averaged LIWC proxy. That is the honest cost/benefit of dictionary craftsmanship.
- **Reliability as normally applied is α = .60-.64**, not .86-.87. The high figures require binary presence/absence scoring.
- Register effects are large and undiscussed: Agency base rate **2.00%** in books vs **3.85%** in speech.
- **No text-length guidance exists.** The only number is a 100-word cleaning cut in the psychometric corpora, not applied to their own advertisement study. Our measured ~336-word floor is not contradicted, and is not supported either — the question is simply unaddressed by the field's flagship dictionary paper.
- **No licence.** Table A2 gives all 376 terms but the document confers no reuse rights.
