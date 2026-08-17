# Verified Citations

Every entry below was resolved live against the Crossref REST API (`api.crossref.org/works/<DOI>`),
the arXiv Atom API (`export.arxiv.org/api/query`), and OpenAlex (`api.openalex.org`) for
open-access status. Metadata is transcribed from the API response, not from memory.

**Resolution date:** 2026-08-03

**OA status vocabulary** (OpenAlex/Unpaywall convention):

| Term | Meaning |
|---|---|
| `gold` | published in a fully open-access journal, open at the publisher |
| `diamond` | as gold, but no author-facing article processing charge |
| `hybrid` | open at the publisher under an explicit open licence, in a subscription journal |
| `bronze` | free to read at the publisher, but **no open licence** — publisher may revoke |
| `green` | closed at the publisher; an open copy exists in a repository or on arXiv |
| `closed` | no open copy located |

`bronze` and `green` matter for this project: bronze grants no reuse rights, and green
copies are frequently the preprint/accepted manuscript, so page numbers and final
wording can differ from the version of record.

> **Note on Unpaywall.** The prescribed `api.unpaywall.org/v2/<DOI>?email=research@example.com`
> endpoint returns `{"error": true, "message": "Please use your own email address in API calls"}`
> for every DOI — the placeholder address is rejected outright, so it yielded zero data.
> OA status below therefore comes from OpenAlex, which ingests the same Unpaywall
> corpus and needs no registered address.

---

## 1. Core LIWC formulas

| # | Authors | Year | Title | Venue | Vol/Pages | DOI | OA status |
|---|---|---|---|---|---|---|---|
| 1 | Pennebaker, J. W.; Chung, C. K.; Frazee, J.; Lavergne, G. M.; Beaver, D. I. | 2014 | When Small Words Foretell Academic Success: The Case of College Admissions Essays | PLoS ONE | 9(12), e115844 | 10.1371/journal.pone.0115844 | **open** — gold, CC-BY; also in Europe PMC |
| 2 | Kacewicz, E.; Pennebaker, J. W.; Davis, M.; Jeon, M.; Graesser, A. C. | **2014** (print); 2013 (online 19 Sep) | Pronoun Use Reflects Standings in Social Hierarchies | Journal of Language and Social Psychology | 33(2), 125–143 | 10.1177/0261927X13502654 | closed |
| 3 | Newman, M. L.; Pennebaker, J. W.; Berry, D. S.; Richards, J. M. | 2003 | Lying Words: Predicting Deception from Linguistic Styles | Personality and Social Psychology Bulletin | 29(5), 665–675 | 10.1177/0146167203029005010 | closed |
| 4 | Cohn, M. A.; Mehl, M. R.; Pennebaker, J. W. | 2004 | Linguistic Markers of Psychological Change Surrounding September 11, 2001 | Psychological Science | 15(10), 687–693 | 10.1111/j.0956-7976.2004.00741.x | closed |
| 5 | Tausczik, Y. R.; Pennebaker, J. W. | **2010** (print); 2009 (online 8 Dec) | The Psychological Meaning of Words: LIWC and Computerized Text Analysis Methods | Journal of Language and Social Psychology | 29(1), 24–54 | 10.1177/0261927X09351676 | closed |

Item 5 is the same work as the "Tausczik & Pennebaker 2010" title-search request; it is
listed once here and cross-referenced in §7.

---

## 2. Marketing / brand linguistics

| # | Authors | Year | Title | Venue | Vol/Pages | DOI | OA status |
|---|---|---|---|---|---|---|---|
| 6 | Packard, G.; Berger, J. | **2021** (print, 20 Jan); 2020 (online 18 Jul) | How Concrete Language Shapes Customer Satisfaction | Journal of Consumer Research | 47(5), 787–806 | 10.1093/jcr/ucaa038 | **open** — hybrid, CC-BY-NC |
| 7 | Packard, G.; Berger, J. | 2017 | How Language Shapes Word of Mouth's Impact | Journal of Marketing Research | 54(4), 572–588 | 10.1509/jmr.15.0248 | closed |
| 8 | Packard, G.; Berger, J. | 2020 | Thinking of You: How Second-Person Pronouns Shape Cultural Success | Psychological Science | 31(4), 397–407 | 10.1177/0956797620902380 | closed |
| 9 | Humphreys, A.; Wang, R. J.-H. | **2018** (print, 1 Apr); 2017 (online 29 Sep) | Automated Text Analysis for Consumer Research | Journal of Consumer Research | 44(6), 1274–1306 | 10.1093/jcr/ucx104 | closed |
| 10 | Aaker, J. L. | 1997 | Dimensions of Brand Personality | Journal of Marketing Research | 34(3), 347 (start page; JSTOR record gives no end page) | 10.2307/3151897 | closed |
| 11 | Geuens, M.; Weijters, B.; De Wulf, K. | 2009 | A new measure of brand personality | International Journal of Research in Marketing | 26(2), 97–107 | 10.1016/j.ijresmar.2008.12.002 | closed |
| 12 | Berger, J.; Packard, G. | **2023** (print, Jan); 2022 (online Dec) | Wisdom from words: The psychology of consumer language | Consumer Psychology Review | 6(1), 3–16 | 10.1002/arcp.1085 | closed |
| 13 | Malär, L.; Krohmer, H.; Hoyer, W. D.; Nyffenegger, B. | 2011 | Emotional Brand Attachment and Brand Personality: The Relative Importance of the Actual and the Ideal Self | Journal of Marketing | 75(4), 35–52 | 10.1509/jmkg.75.4.35 | closed |

Item 10 is the same work as the "Aaker 1997" title-search request. Note the DOI is a
JSTOR (`10.2307/`) DOI, not a SAGE one; Crossref returns only the start page 347 for it.
The conventional page range cited in the literature is 347–356 — that range is **not**
attested by the Crossref record and should be taken from the PDF if precision matters.

Note on item 12: cited as "Berger & Packard 2022" in much of the literature (online-first
year), but the version of record is volume 6, issue 1, dated January **2023**.

---

## 3. Metrics and psycholinguistic norms

| # | Authors | Year | Title | Venue | Vol/Pages | DOI | OA status |
|---|---|---|---|---|---|---|---|
| 14 | Brysbaert, M.; Warriner, A. B.; Kuperman, V. | **2014** (print); 2013 (online 19 Oct) | Concreteness ratings for 40 thousand generally known English word lemmas | Behavior Research Methods | 46(3), 904–911 | 10.3758/s13428-013-0403-5 | **free to read** — bronze (no open licence); green preprint at Ghent University |
| 15 | Warriner, A. B.; Kuperman, V.; Brysbaert, M. | **2013** | Norms of valence, arousal, and dominance for 13,915 English lemmas | Behavior Research Methods | 45(4), 1191–1207 | **10.3758/s13428-012-0314-x** (CORRECTED — see §8) | **free to read** — bronze (no open licence) |
| 16 | McCarthy, P. M.; Jarvis, S. | 2010 | MTLD, vocd-D, and HD-D: A validation study of sophisticated approaches to lexical diversity assessment | Behavior Research Methods | 42(2), 381–392 | 10.3758/BRM.42.2.381 | closed |
| 17 | Heylighen, F.; Dewaele, J.-M. | **2002** | Variation in the Contextuality of Language: An Empirical Measure | Foundations of Science | 7(3), 293–340 | 10.1023/A:1019661126744 | closed |
| 18 | Dodds, P. S.; Harris, K. D.; Kloumann, I. M.; Bliss, C. A.; Danforth, C. M. | 2011 | Temporal Patterns of Happiness and Information in a Global Social Network: Hedonometrics and Twitter | PLoS ONE | 6(12), e26752 | 10.1371/journal.pone.0026752 | **open** — gold, CC-BY; also arXiv + UVM ScholarWorks |
| 19 | Garten, J.; Hoover, J.; Johnson, K. M.; Boghrati, R.; Iskiwitch, C.; Dehghani, M. | **2018** (print); 2017 (online 31 Mar) | Dictionaries and distributions: Combining expert knowledge and large scale textual data content analysis *(subtitle: Distributed dictionary representation)* | Behavior Research Methods | 50(1), 344–361 | 10.3758/s13428-017-0875-9 | **free to read** — bronze (no open licence) |
| 20 | Monroe, B. L.; Colaresi, M. P.; Quinn, K. M. | 2008 | Fightin' Words: Lexical Feature Selection and Evaluation for Identifying the Content of Political Conflict | Political Analysis | 16(4), 372–403 | 10.1093/pan/mpn018 | **open** — hybrid at Cambridge, public-domain licence |

**Item 17 verified — the note's suspicion was unfounded.** The DOI resolves correctly to
Heylighen & Dewaele's contextuality/formality measure. Two things to correct in prose,
though: the year is **2002**, not the 1999 working-paper date often cited, and the
surname is **Heylighen** (Crossref renders it exactly so; the author more commonly
publishes as "Heylighen, Francis" — some citations misspell it "Heylighen, F." vs
"Heylingen"). The venue is *Foundations of Science*, and the article is unusually long
(48 pages).

**Item 18 caveat:** this DOI is the Dodds et al. *hedonometrics* paper, which is the
paper that **introduces** the labMT 1.0 word list. If the notes wanted a citation for
labMT as a dataset, this is the right paper. If they wanted the later expanded/multilingual
labMT, that is a different publication.

---

## 4. Validation corpora and methods

| # | Authors | Year | Title | Venue | Vol/Pages | DOI | OA status |
|---|---|---|---|---|---|---|---|
| 21 | Pavlick, E.; Tetreault, J. | 2016 | An Empirical Analysis of Formality in Online Communication | Transactions of the Association for Computational Linguistics | 4, 61–74 | 10.1162/tacl_a_00083 | **open** — diamond, CC-BY |
| 22 | Rathje, S.; Mirea, D.-M.; Sucholutsky, I.; Marjieh, R.; Robertson, C. E.; Van Bavel, J. J. | 2024 | GPT is an effective tool for multilingual psychological text analysis | Proceedings of the National Academy of Sciences | 121(34), e2308950121 | 10.1073/pnas.2308950121 | **open** — hybrid, CC-BY; also PubMed Central |
| 23 | Sorlin, S. | 2021 (print, 31 Dec); online 6 Jan 2022 | The Stylistics of 'You': Second-Person Pronoun and its Pragmatic Effects | Cambridge University Press — **monograph**, not a journal article | ISBN 9781108966757 (electronic), 9781108833028 / 9781108964043 (print) | 10.1017/9781108966757 | closed |

Item 23 is a **book**, not an article — it has no volume, issue, or page range, and it
is single-authored by Sandrine Sorlin. Cite it as a monograph.

---

## 5. Stylometry / topic-vs-style

| # | Authors | Year | Title | Venue | Vol/Pages | DOI | OA status |
|---|---|---|---|---|---|---|---|
| 24 | Stamatatos, E. | **2009** (print, Mar); 2008 (online 16 Dec) | A survey of modern authorship attribution methods | Journal of the American Society for Information Science and Technology | 60(3), 538–556 | 10.1002/asi.21001 | closed |
| 25 | Eder, M. | **2015** (print, Jun); 2013 (online 14 Nov) | Does size matter? Authorship attribution, small samples, big problem | Digital Scholarship in the Humanities | 30(2), 167–182 | 10.1093/llc/fqt066 | closed |
| 26 | Grieve, J. | 2007 | Quantitative Authorship Attribution: An Evaluation of Techniques | Literary and Linguistic Computing | 22(3), 251–270 | 10.1093/llc/fqm020 | **preprint available** — green; accepted version in Lirias (KU Leuven) |

Item 25 has a notable print/online gap. The DOI is registered under **Digital Scholarship
in the Humanities**, the journal's current name; the 2013 online-first version appeared
under the former title *Literary and Linguistic Computing*. Citing it as "Eder 2013,
Literary and Linguistic Computing" is defensible for the online version, but the version
of record is 2015, DSH 30(2).

---

## 6. arXiv preprints

| ID | Authors | Year | Title | Status / published venue | OA |
|---|---|---|---|---|---|
| arXiv:1602.06979v1 | Fast, E.; Chen, B.; Bernstein, M. S. | 2016 (22 Feb) | Empath: Understanding Topic Signals in Large-Scale Text | **Published** — CHI '16, Proceedings of the 2016 CHI Conference on Human Factors in Computing Systems. DOI **10.1145/2858036.2858535** | **open** — green; arXiv PDF is the free copy |
| arXiv:1506.02306v2 | Lahiri, S. | 2015 (v1 7 Jun); v2 27 Sep 2016 | SQUINKY! A Corpus of Sentence-level Formality, Informativeness, and Implicature | **Preprint only** — no journal_ref, no registered DOI in arXiv metadata or OpenAlex | **open** — green (arXiv) |
| arXiv:2511.07641v1 | Kandala, R.; Hoemann, K. | 2025 (10 Nov) | LLMs vs. Traditional Sentiment Tools in Psychology: An Evaluation on Belgian-Dutch Narratives | **Preprint only** — no journal_ref, no DOI. cs.CL | **open** — green (arXiv) |
| arXiv:2503.05992v2 | Sajadi, A.; Damevski, K.; Chatterjee, P. | 2025 (v1 8 Mar); v2 17 Apr 2025 | Psycholinguistic Analyses in Software Engineering Text: A Systematic Literature Review | **Preprint only** — no journal_ref, no DOI. Primary cs.SE | **open** — green (arXiv) |

Empath (1602.06979) should be cited to its **CHI 2016 version of record**, not the
preprint. Note the arXiv v1 title differs slightly from the ACM title in some
bibliographies; the arXiv metadata title is transcribed above verbatim.

The three "preprint only" items above have **no peer-reviewed version of record** that
Crossref or OpenAlex can see as of the resolution date. Cite them explicitly as arXiv
preprints, with the arXiv ID and version number, so a reader is not misled into treating
them as reviewed work. This matters most for arXiv:2511.07641 and arXiv:2503.05992, both
recent.

---

## 7. Resolved by title search (no DOI supplied)

| Requested as | Authors | Year | Exact title | Venue | Vol/Pages | DOI | OA status |
|---|---|---|---|---|---|---|---|
| Hamilton et al., EMNLP 2016 | Hamilton, W. L.; Clark, K.; Leskovec, J.; Jurafsky, D. | 2016 | Inducing Domain-Specific Sentiment Lexicons from Unlabeled Corpora | Proceedings of the 2016 Conference on Empirical Methods in Natural Language Processing (EMNLP), Austin, Texas. ACL | 595–605 | **10.18653/v1/D16-1057** | **open** — gold, CC-BY (ACL Anthology); preprint arXiv:1606.02820 |
| Hutto & Gilbert, ICWSM 2014 | Hutto, C.; Gilbert, E. | 2014 | VADER: A Parsimonious Rule-Based Model for Sentiment Analysis of Social Media Text | Proceedings of the International AAAI Conference on Web and Social Media (ICWSM) | 8(1), 216–225 | **10.1609/icwsm.v8i1.14550** | **open** — diamond (AAAI OJS) |
| Covington & McFall, MATTR | Covington, M. A.; McFall, J. D. | 2010 | Cutting the Gordian Knot: The Moving-Average Type–Token Ratio (MATTR) | Journal of Quantitative Linguistics | 17(2), 94–100 | **10.1080/09296171003643098** | closed |
| Boyd & Schwartz | Boyd, R. L.; Schwartz, H. A. | **2021** (print, Jan); 2020 (online 28 Oct) | Natural Language Analysis and the Psychology of Verbal Behavior: The Past, Present, and Future States of the Field | Journal of Language and Social Psychology | 40(1), 21–41 | **10.1177/0261927X20967028** | **open** — hybrid, CC-BY; also PubMed Central |
| Kacewicz et al. — year check | Kacewicz, E.; Pennebaker, J. W.; Davis, M.; Jeon, M.; Graesser, A. C. | see below | Pronoun Use Reflects Standings in Social Hierarchies | Journal of Language and Social Psychology | 33(2), 125–143 | 10.1177/0261927X13502654 | closed |
| Gamache et al. 2015, AMJ | Gamache, D. L.; McNamara, G.; Mannor, M. J.; Johnson, R. E. | 2015 | Motivated to Acquire? The Impact of CEO Regulatory Focus on Firm Acquisitions | Academy of Management Journal | 58(4), 1261–1282 | **10.5465/amj.2013.0377** | **preprint available** — green; submitted version on Figshare (CC-BY) |
| Aaker 1997 | — | — | see §2 item 10 | Journal of Marketing Research | 34(3), 347 | 10.2307/3151897 | closed |
| Pietraszkiewicz et al. 2019 | Pietraszkiewicz, A.; Formanowicz, M.; Gustafsson Sendén, M.; Boyd, R. L.; Sikström, S.; Sczesny, S. | **2019** (print, Aug); online 19 Feb 2019 | The big two dictionaries: Capturing agency and communion in natural language | European Journal of Social Psychology | 49(5), 871–887 | **10.1002/ejsp.2561** | closed |
| Tausczik & Pennebaker 2010 | — | — | see §1 item 5 | Journal of Language and Social Psychology | 29(1), 24–54 | 10.1177/0261927X09351676 | closed |
| Struthers et al. 2025, FSI:DI | — | — | **NOT FOUND — see §8** | — | — | — | — |

### Kacewicz year: 2014 print, 2013 online — confirmed

The Crossref record settles it:

- `published-online`: **2013-09-19**
- `published-print`: **2014-03**
- Issue of record: **volume 33, issue 2, pages 125–143**

So "Kacewicz et al. 2014" is correct for the version of record, and "Kacewicz et al.
2013" refers to the online-first release. APA convention is to cite the version of
record, i.e. **2014**. Pick one and use it consistently; do not mix the two across the
document, as they are the same paper.

---

## 8. UNRESOLVED / CORRECTED

### 8.1 CORRECTED — wrong DOI in our notes

**Item 15, Warriner VAD norms.** The DOI in the notes resolves, but **to the wrong
paper**. This is the more dangerous class of error: nothing fails, so nothing warns you.

| | |
|---|---|
| DOI as listed in notes | `10.3758/s13428-012-0210-4` |
| What it *actually* resolves to | **Kuperman, V.; Stadthagen-Gonzalez, H.; Brysbaert, M. (2012). Age-of-acquisition ratings for 30,000 English words.** *Behavior Research Methods*, 44(4), 978–990 |
| Correct DOI for Warriner VAD | **`10.3758/s13428-012-0314-x`** |
| Correct full citation | Warriner, A. B.; Kuperman, V.; Brysbaert, M. (2013). Norms of valence, arousal, and dominance for 13,915 English lemmas. *Behavior Research Methods*, 45(4), 1191–1207 |
| OA status of the correct paper | free to read — bronze, no open licence |

The confusion is understandable — same journal, adjacent years, overlapping author sets
(Kuperman and Brysbaert appear on both) — but they are different norm sets measuring
different constructs (age-of-acquisition vs valence/arousal/dominance). Anywhere the
notes cite `...0210-4` for affective norms, the citation is wrong. Note also the year:
the Warriner paper is **2013**, not 2012.

### 8.2 UNRESOLVED — no such work found

**Struthers et al. 2025, "LIWC precision/recall", Forensic Science International:
Digital Investigation.** No such record exists. Searches run:

1. Crossref `query.author=Struthers` + `query.container-title=Forensic Science International` — no match
2. Crossref `query.bibliographic=Struthers LIWC` — no match
3. Crossref journal-scoped query on ISSN **2666-2817** (FSI: Digital Investigation) with `query.author=Struthers` — **`total-results: 0`**, i.e. that journal has published nothing by any Struthers
4. Crossref journal-scoped query on 2666-2817 for LIWC-related titles — only unrelated papers
5. OpenAlex free-text `LIWC precision recall` filtered to 2024–2026 — no Struthers
6. OpenAlex `Struthers LIWC dictionary validation` — no match

**Probable intended source.** The search surfaced a 2025 paper that matches the
*description* precisely — a LIWC precision/recall evaluation in a forensic context — but
with different authors and a different journal:

> **Hunter, M.; Grant, T. (2025).** Is LIWC reliable, efficient, and effective for the
> analysis of large online datasets in forensic and security contexts? *Applied Corpus
> Linguistics*, 5(1), 100118. DOI **10.1016/j.acorp.2025.100118**.
> OA: **open** — hybrid, CC-BY-NC at Elsevier; submitted version at Aston Publications
> Explorer.

Note the journal is *Applied Corpus Linguistics*, **not** *Forensic Science International:
Digital Investigation* — "forensic" appears in the paper's title and subject matter,
which is a plausible route to the mis-citation. I have **not** confirmed that this is the
paper the notes meant, and I have **not** checked whether its reported precision/recall
figures match the numbers quoted in our notes. Someone must open the PDF and verify the
numbers before this substitution is accepted.

**Corroborating signal:** `research/12-dossier-reconciliation.md:256` already lists
"Struthers 2025 precision/recall numbers" under *"Not verified from the dossier (its own
figures, plausible, unchecked here)"*. That instinct was right. The citation appears to
have been carried into our notes from an upstream dossier without ever being checked, and
it does not survive checking.

### 8.3 Not an error, but worth flagging

- **Item 17 (Heylighen & Dewaele)** was flagged in the request as *"verify, may be wrong."* It is **correct**. The DOI resolves to the intended contextuality-measure paper. Fix only the year (**2002**) if the notes say otherwise.
- **Item 5 and "Tausczik & Pennebaker 2010"** are the same work, requested twice (once by DOI, once by title). Not an error, but de-duplicate the bibliography.
- **Item 10 and "Aaker 1997"** are likewise the same work requested twice.
- **Item 2 and the "Kacewicz et al. year check"** are likewise the same work requested twice; the year question is answered above.
- **Item 10's page range**: Crossref gives only the start page (347). The commonly cited 347–356 is unverified by the API.
- **Eight of the twenty-six DOI items have a print year later than their online year** (2, 5, 6, 9, 12, 14, 19, 24, 25). Any citation checker comparing our years against publisher records will flag these unless a convention is fixed. Recommend citing the version of record (print) throughout.

---

## 9. Summary counts

| Metric | Count |
|---|---|
| Works requested | 40 (26 DOIs + 4 arXiv IDs + 10 title searches) |
| Requests that were duplicates of each other | 3 — Tausczik (item 5), Aaker (item 10), and Kacewicz (item 2) were each requested once by DOI and again by title |
| Distinct works requested | **37** |
| Successfully resolved | **36** |
| DOIs supplied that resolved to the correct work | 25 of 26 |
| DOIs supplied that resolved to the **wrong** work | **1** (item 15 — corrected in §8.1) |
| DOIs that failed to resolve at all | 0 |
| arXiv IDs resolved | 4 of 4 |
| Title searches resolved | 9 of 10 |
| **Unresolved / non-existent** | **1** (Struthers et al. 2025 — §8.2) |

The 36 resolved works break down as: 26 from the DOI list, 4 arXiv preprints, and 6 newly
identified by title search (Hamilton; VADER; Covington & McFall; Boyd & Schwartz; Gamache;
Pietraszkiewicz).

### Open-access tally (36 resolved works)

| Category | Count | Items |
|---|---|---|
| **Open** (gold / diamond / hybrid, explicit licence) | **9** | 1, 6, 18, 20, 21, 22, Hamilton, VADER, Boyd & Schwartz |
| **Free to read, no licence** (bronze) | **3** | 14, 15 (corrected DOI), 19 |
| **Preprint / repository copy only** (green) | **6** | 26 (Grieve), Gamache, and all 4 arXiv items |
| **Closed** | **18** | 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 16, 17, 23, 24, 25, Covington & McFall, Pietraszkiewicz |

Freely obtainable in some form: **18 of 36**. Fully closed: **18**.

Hunter & Grant (10.1016/j.acorp.2025.100118, open/hybrid CC-BY-NC) is excluded from these
counts — it was not on the requested list, and surfaced only as the probable intended
source behind the unresolved Struthers citation (§8.2).

Bronze items (14, 15, 19 — all *Behavior Research Methods*) are currently readable at
Springer but carry **no open licence**, so they cannot be redistributed and access could
be withdrawn. If any of these norm sets is a build dependency, the *dataset* licence is a
separate question from the *paper's* OA status and needs checking at the supplementary-
material level — the article being free to read says nothing about the norms file being
reusable.
