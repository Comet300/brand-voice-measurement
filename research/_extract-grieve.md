# Extraction: Grieve (2007), "Quantitative Authorship Attribution: An Evaluation of Techniques"

**Source file:** `<PAPERS_DIR>/llc%2Ffqm020.pdf`
**Citation:** Grieve, J. (2007). Quantitative Authorship Attribution: An Evaluation of Techniques. *Literary and Linguistic Computing* 22(3): 251–270. doi:10.1093/llc/fqm020. Advance Access 26 July 2007.
**Pages in PDF:** 20 (journal pp. 251–270). Extracted with `pdftotext -layout` and re-verified per-page with plain `pdftotext -f N -l N` for every table.
**Extraction date:** 2026-08-05

All numbers below are transcribed verbatim from the paper. Values are **percentages of texts correctly attributed**. Column headings are the **number of possible authors** being discriminated (40, 20, 10, 5, 4, 3, 2).

Statements marked **[INFERENCE]** are mine, not the paper's.

---

## 0. HEADLINE FOR OUR PURPOSES

The single most decision-relevant sentence in the paper (p. 262, §4.5):

> "The punctuation and (5-limit) word algorithm performs even better: it is **the most accurate individual algorithm tested in this entire study**, successfully distinguishing between up to ten possible authors and achieving 95% accuracy when distinguishing between two possible authors."

That algorithm is: **relative frequency of 8 punctuation marks + relative frequency of the high-frequency word set that survives a 5-text-per-author cutoff (i.e. mostly function words).** That is, near-exactly our feature core (function-word rates + punctuation rates) — minus POS.

And p. 261, §4.4:

> "A common assumption of authorship attribution thus appears to be true: **function words are better indicators of authorship than content words.**"

And p. 262, §4.5:

> "Overall, the frequency of individual punctuation marks is therefore **one of the most potent quantitative indicators of authorship**, despite the fact that this measurement has rarely been analyzed in attribution studies."

---

## TARGET 1 + 2. THE RANKING OF TECHNIQUES AND THE BEST PERFORMERS

### What "39" means (important correction to our notes)

Our notes say "39 measurement types were evaluated." The paper's own wording (p. 251, abstract; p. 251 §2): "a comparison of **thirty-nine different types** of textual measurements" / "the **thirty-nine sets** of textual measurements."

The 39 is the count of measurement **types**, broken out by section as:

| §     | Category                        | Types tested (paper's own count) |
|-------|---------------------------------|----------------------------------|
| 2.2.1 | Word-length                     | 2 ("Two word-length measurements are tested") |
| 2.2.2 | Sentence-length                 | 4 ("Four sentence-length measurements are tested") |
| 2.2.3 | Vocabulary richness             | 11 ("Eleven vocabulary richness measurements are tested") |
| 2.2.4 | Grapheme frequency              | 4 ("Four grapheme frequency measurements are tested") |
| 2.2.5 | Word frequency                  | 3 ("Three word frequency measurements are tested") |
| 2.2.6 | Punctuation mark frequency      | 5 ("Five punctuation frequency measurements are tested") |
| 2.2.7 | Collocation frequency           | 2 ("Two collocation measurements are tested") |
| 2.2.8 | Character-level n-gram freq.    | 8 ("Eight character-level n-gram measurements are tested") |
| **Total** |                             | **39** |

**[INFERENCE]** Each type was tested in multiple **variants**, so the number of algorithm×test runs is larger than 39. Counting rows in Tables 2–8: 13 + 12 + 13 + 8 + 7 + 14 + 24 = **91 individual algorithm variants**, plus 2 post hoc combination algorithms (Table 10) and 1 post hoc text-length algorithm. Table 9 (the "ranked list") shows only **34 rows** — "only the most successful variants of each basic type are listed" (p. 264).

### THE MASTER RANKING — Table 9, transcribed in full (34 rows, no omissions)

Verbatim from p. 265. Row numbers in the left column are **[INFERENCE]** (mine, added for reference); the paper prints no rank numbers.

| # | Textual measurement (Variant) | 40 | 20 | 10 | 5 | 4 | 3 | 2 |
|---|-------------------------------|----|----|----|---|---|---|---|
| 1 | **Word and punctuation mark profile (5-limit)** | **63** | **72** | **80** | **87** | **89** | **92** | **95** |
| 2 | 2-gram profile (10-limit) | 65 | 72 | 79 | 86 | 88 | 91 | 94 |
| 3 | 3-gram profile (10-limit) | 61 | 72 | 78 | 85 | 88 | 91 | 94 |
| 4 | 4-gram profile (10-limit) | 55 | 64 | 73 | 83 | 85 | 89 | 93 |
| 5 | **Grapheme and punctuation mark profile** | 50 | 60 | 70 | 81 | 84 | 87 | 93 |
| 6 | Multiposition graph profile (first and last six in word) | 49 | 58 | 68 | 79 | 82 | 86 | 92 |
| 7 | **Word profile (5-limit)** | 48 | 57 | 67 | 77 | 80 | 85 | 88 |
| 8 | 5-gram profile (10-limit) | 47 | 55 | 66 | 76 | 79 | 84 | 90 |
| 9 | Multiposition grapheme profile (first six in word) | 43 | 53 | 64 | 76 | 79 | 84 | 90 |
| 10 | Multiposition grapheme profile (last six in word) | 42 | 52 | 63 | 74 | 79 | 83 | 90 |
| 11 | **Punctuation mark profile (by character)** | 34 | 46 | 58 | 72 | 76 | 80 | 89 |
| 12 | 6-gram profile (10-limit) | 35 | 45 | 56 | 68 | 72 | 78 | 86 |
| 13 | Word-internal grapheme profile | 28 | 39 | 51 | 65 | 70 | 76 | 85 |
| 14 | Single-position grapheme profile (last in word) | 27 | 36 | 49 | 63 | 68 | 73 | 84 |
| 15 | Grapheme profile | 25 | 35 | 47 | 62 | 67 | 74 | 83 |
| 16 | 7-gram profile (2-limit) | 34 | 42 | 45 | 59 | 64 | 69 | 81 |
| 17 | Single-position graph profile (2nd to last in word) | 23 | 31 | 43 | 57 | 63 | 70 | 81 |
| 18 | Single-position grapheme profile (1st in word) | 20 | 30 | 41 | 56 | 62 | 69 | 80 |
| 19 | Multiposition word profile (first four in sentence) | 22 | 31 | 41 | 55 | 60 | 67 | 77 |
| 20 | **Word-length profile (fifteen intervals of one character)** | 18 | 26 | 39 | 54 | 60 | 68 | 79 |
| 21 | Single-position word profile (1st word in sentence) | 17 | 30 | 36 | 50 | 56 | 64 | 75 |
| 22 | 8-gram profile (2-limit) | 18 | 24 | 36 | 50 | 55 | 62 | 74 |
| 23 | 2-word collocation profile | 17 | 24 | 34 | 48 | 54 | 61 | 74 |
| 24 | Tuldava's LN | 11 | 18 | 31 | 49 | 55 | 64 | 77 |
| 25 | Sentence-length profile (twelve intervals of twenty-five characters) | 12 | 20 | 31 | 46 | 53 | 62 | 74 |
| 26 | Sentence-length profile. (ten intervals of five words) | 10 | 17 | 28 | 44 | 50 | 59 | 73 |
| 27 | 9-gram profile (2-limit) | 12 | 18 | 28 | 41 | 46 | 55 | 68 |
| 28 | Type–Token ratio | 8 | 16 | 27 | 44 | 51 | 61 | 75 |
| 29 | Herdan's C | 7 | 14 | 25 | 42 | 49 | 59 | 73 |
| 30 | Guiraud's R | 7 | 13 | 24 | 41 | 48 | 58 | 73 |
| 31 | **Average word-length** | 7 | 12 | 22 | 39 | 46 | 55 | 70 |
| 32 | Average sentence-length (in characters) | 6 | 12 | 22 | 39 | 45 | 53 | 70 |
| 33 | Average sentence-length (in words) | 6 | 11 | 21 | 37 | 44 | 53 | 69 |
| 34 | Yule's K and Simpson's D | 6 | 10 | 18 | 33 | 38 | 49 | 65 |

**[INFERENCE]** Table 9's ordering is essentially the **5-possible-author column, descending** (that column is monotone except for two 1-point inversions: row 24 = 49 > row 23 = 48, and row 28 = 44 > row 27 = 41). It is NOT ordered by the 40-author column (row 1 = 63 < row 2 = 65; row 11 = 34 < row 12 = 35; row 16 = 34 appears at position 16 despite beating rows 11–15 at 40 authors).

**Two internal inconsistencies I found between Table 9 and the source tables** (paper's own, not extraction error — I re-extracted both pages twice):
1. **3-gram profile (10-limit) at 20 authors:** Table 8 (p. 264) says **70**; Table 9 (p. 265) says **72**. Neither matches the 20-limit variant (71). Unresolved in the paper.
2. **Sentence-length in words row (Table 9 row 26):** label reads "(ten intervals of five words)" — which should be the Table 2 row `five words / 1–50 words` = 11/18/29/44/51/60/74. But the printed numbers 10/17/28/44/50/59/73 are the Table 2 row `ten words / 1–50 words`. Label and numbers disagree.

### WHERE OUR TARGET FEATURE FAMILIES RANK

Using the Table 9 positions above (rank out of 34 listed best-variants):

| Our feature family | Best Grieve equivalent | Rank in Table 9 | 40-auth | 10-auth | 5-auth | 2-auth |
|---|---|---|---|---|---|---|
| **Function words + punctuation together** | Word and punctuation mark profile (5-limit) | **1 of 34** | 63 | 80 | 87 | 95 |
| **Punctuation alone** | Punctuation mark profile (by character) | **11 of 34** | 34 | 58 | 72 | 89 |
| **Punctuation + character features** | Grapheme and punctuation mark profile | **5 of 34** | 50 | 70 | 81 | 93 |
| **Function words alone** | Word profile (5-limit) | **7 of 34** | 48 | 67 | 77 | 88 |
| **Character-level (n-grams)** | 2-gram profile (10-limit) | **2 of 34** | 65 | 79 | 86 | 94 |
| **Character-level (letter/position)** | Multiposition graph profile (first + last six in word) | **6 of 34** | 49 | 68 | 79 | 92 |
| **Word-length distribution** | Word-length profile (fifteen 1-char intervals) | **20 of 34** | 18 | 39 | 54 | 79 |
| **Word-length, single scalar** | Average word-length | **31 of 34** | 7 | 22 | 39 | 70 |
| **Part-of-speech / POS rates** | *NOT TESTED — see Target-absent section* | — | — | — | — | — |
| Sentence-length distribution (best) | Sentence-length profile (twelve 25-char intervals) | 25 of 34 | 12 | 31 | 46 | 74 |
| Vocabulary richness (best) | Tuldava's LN | 24 of 34 | 11 | 31 | 49 | 77 |
| MATTR-nearest (a TTR variant) | Type–Token ratio (unrestricted) | 28 of 34 | 8 | 27 | 44 | 75 |

### Punctuation's efficiency argument — quote it (p. 262)

> "These results are particularly impressive because there are **only eight punctuation marks** included in the punctuation profile, as opposed to, for example, the **264 graphemes-position pairs** included in the largest multiposition grapheme profile. Overall, the frequency of individual punctuation marks is therefore one of the most potent quantitative indicators of authorship, despite the fact that this measurement has rarely been analyzed in attribution studies. Punctuation mark frequency is probably a good indicator of authorship because there is so much opportunity for variation in usage: an author can reasonably avoid using every punctuation mark save the period and perhaps the comma and question mark."

**The 8 punctuation marks used (p. 254, §2.2.6), verbatim:** `. , : ; - ? ( '` — printed as "eight punctuation marks (. , : ; - ? (')". Our tool has 7 punctuation rates; **[INFERENCE]** Grieve's set is essentially period, comma, colon, semicolon, dash/hyphen, question mark, parenthesis, apostrophe/quote — note he has **no exclamation mark** in the punctuation profile (the exclamation mark appears only in his sentence-boundary definition).

### THE WINNING MARGIN — how much over the others?

Stated by the paper (p. 265, §4.8):

> "The most successful algorithm tested in this study is based on the **word and punctuation mark profile**. This method has **never been tested before**, but on this corpus of possible authors it **outperforms all other methods**. The only other algorithms that have successfully distinguished between up to ten possible authors are based on 2- and 3-gram profiles."

Margins **[INFERENCE, arithmetic on Table 9]**:
- Word+punctuation (rank 1) vs 2-gram (rank 2): **+1 at 10 authors** (80 vs 79), **+1 at 5** (87 vs 86), **+1 at 2** (95 vs 94), but **−2 at 40** (63 vs 65). Essentially a tie with character 2-grams; the paper's preference for word+punctuation is argued on **topic-independence grounds**, not on margin (see Target 6).
- Word+punctuation (rank 1) vs punctuation alone (rank 11): +22 at 40 authors (63 vs 34), +22 at 10 (80 vs 58), +15 at 5 (87 vs 72), +6 at 2 (95 vs 89).
- Word+punctuation (rank 1) vs function words alone (rank 7): +15 at 40 (63 vs 48), +13 at 10 (80 vs 67), +10 at 5 (87 vs 77), +7 at 2 (95 vs 88).
- Function words alone (48 @ 40 authors) vs punctuation alone (34 @ 40 authors): **function words beat punctuation by 14 points at 40 authors**, 9 at 10 authors, 5 at 5 authors, but punctuation-by-character **beats** the 5-limit word profile at 2 authors (89 vs 88).
- Best (word+punct, 95 @ 2 authors) vs worst listed (Yule's K / Simpson's D, 65 @ 2 authors): **+30 points**.
- The single worst algorithm in the whole study is the **3-word collocation profile** (Table 7): 3 / 6 / 11 / 21 / 27 / 35 / 53. Paper: "which is the least successful of all the algorithms tested in this study" (p. 263).

### Success threshold used by the paper (p. 258, §4)

> "if a particular attribution algorithm achieves **at least 75% accuracy** on a particular test, then that algorithm is deemed to have performed successfully on that test."

The paper also concedes this is arbitrary: "would still be considered successful even if the arbitrary 75% accuracy was raised" (p. 264).

Only **3 individual algorithms** cleared 75% at 10 possible authors: word+punctuation 5-limit (80), 2-gram 10-limit (79), 3-gram 10-limit (78). **No individual algorithm cleared 75% at 20 or 40 authors.**

---

### Source tables, transcribed in full

#### Table 2 — Word- and sentence-length results (p. 259). All 13 rows.

| Type | Variant: Unit | Variant: Range | 40 | 20 | 10 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|---|
| Average word-length | Grapheme | | 7 | 12 | 22 | 39 | 46 | 55 | 70 |
| Average sentence-length | Word | | 6 | 11 | 21 | 37 | 44 | 53 | 69 |
| Average sentence-length | Grapheme | | 6 | 12 | 22 | 39 | 45 | 53 | 70 |
| Word-length profile | one grapheme | 1–15 characters | 18 | 26 | 39 | 54 | 60 | 68 | 79 |
| Word-length profile | one grapheme | 1–5 characters | 11 | 18 | 29 | 45 | 51 | 60 | 74 |
| Sentence-length profile | five words | 1–50 words | 11 | 18 | 29 | 44 | 51 | 60 | 74 |
| Sentence-length profile | five words | 1–30 words | 8 | 16 | 26 | 41 | 47 | 57 | 71 |
| Sentence-length profile | ten words | 1–50 words | 10 | 17 | 28 | 44 | 50 | 59 | 73 |
| Sentence-length profile | ten words | 1–30 words | 8 | 14 | 24 | 38 | 45 | 54 | 70 |
| Sentence-length profile | twenty-five characters | 1–300 characters | 12 | 20 | 31 | 46 | 53 | 62 | 74 |
| Sentence-length profile | twenty-five characters | 1–200 characters | 10 | 17 | 28 | 43 | 50 | 59 | 73 |
| Sentence-length profile | fifty characters | 1–300 characters | 11 | 19 | 30 | 45 | 52 | 61 | 74 |
| Sentence-length profile | fifty characters | 1–200 characters | 9 | 16 | 26 | 41 | 48 | 57 | 72 |

Paper's commentary (p. 259):
> "The first three algorithms, which are based on the value of a single measurement of average word- or sentence-length, would appear to be of **little use to investigators of authorship**. The multivariate algorithms did not perform much better: only the larger variant of the word-length distribution algorithm proves to be capable of distinguishing between two possible authors with any degree of success. Of the two types of multivariate sentence-length algorithms tested here, those that measure sentence-length in characters were slightly more successful than those that measure sentence-length in words. ... Overall, **the larger multivariate algorithms were more successful than those based on fewer measurements.** Finally, there may be many reasons why the word-length algorithms have achieved slightly better results than the sentence-length algorithms, but perhaps the most important is that **a text is composed of far more words than sentences, and hence any measurement of word-length will be based on far more observations** than any measurement of sentence-length."

#### Table 3 — Vocabulary richness results (p. 260). All 12 rows.

| Textual measurement | 40 | 20 | 10 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|
| Unrestricted Type–Token ratio | 8 | 16 | 27 | 44 | 51 | 61 | 75 |
| Restricted Type–Token ratio | 3 | 7 | 14 | 27 | 33 | 42 | 59 |
| Yule's K and Simpson's D | 6 | 10 | 18 | 33 | 38 | 49 | 65 |
| Guiraud's R | 7 | 13 | 24 | 41 | 48 | 58 | 73 |
| Herdan's C | 7 | 14 | 25 | 42 | 49 | 59 | 73 |
| Dugast's k | 8 | 14 | 24 | 41 | 48 | 56 | 72 |
| Honoré's H | 7 | 13 | 23 | 38 | 45 | 54 | 70 |
| Sichel's S and Michéa's M | 4 | 9 | 16 | 29 | 35 | 45 | 61 |
| Entropy | 8 | 14 | 24 | 40 | 47 | 56 | 72 |
| Tuldava's LN | 11 | 18 | 31 | 49 | 55 | 64 | 77 |
| W (a = 0.165) | 11 | 17 | 26 | 40 | 46 | 53 | 68 |
| W (a = 0.172) | 11 | 17 | 26 | 40 | 45 | 52 | 67 |

Note: the eleventh vocabulary-richness type is the **limited Type–Token Ratio** — "based on only the first *n*-number of words in every text, where *n* is the number of words in the shortest writing sample" (p. 253); the **Restricted Type–Token ratio** row is that measure, and the paper states it is "based on the **first 119 words** of each text" (p. 259).

#### Table 4 — Grapheme frequency results (p. 260). All 13 rows.

| Type | Variant | 40 | 20 | 10 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|
| Grapheme profile | | 25 | 35 | 47 | 62 | 67 | 74 | 83 |
| Single-position grapheme profile | 1st grapheme in word | 20 | 30 | 41 | 56 | 62 | 69 | 80 |
| Single-position grapheme profile | 2nd grapheme in word | 20 | 29 | 41 | 56 | 62 | 69 | 80 |
| Single-position grapheme profile | 3rd grapheme in word | 16 | 24 | 35 | 49 | 55 | 63 | 75 |
| Single-position grapheme profile | Last grapheme in word | 27 | 36 | 49 | 63 | 68 | 73 | 84 |
| Single-position grapheme profile | 2nd to last graph in word | 23 | 31 | 43 | 57 | 63 | 70 | 81 |
| Single-position grapheme profile | 3rd to last graph in word | 19 | 28 | 41 | 56 | 61 | 69 | 80 |
| Multiposition grapheme profile | 1st three graphemes in word | 34 | 44 | 56 | 69 | 73 | 79 | 87 |
| Multiposition grapheme profile | 1st six graphemes in word | 43 | 53 | 64 | 76 | 79 | 84 | 90 |
| Multiposition grapheme profile | Last three graphs in word | 31 | 41 | 53 | 67 | 72 | 77 | 86 |
| Multiposition grapheme profile | Last six graphs in word | 42 | 52 | 63 | 74 | 79 | 83 | 90 |
| Multiposition grapheme profile | First and last six graphs | 49 | 58 | 68 | 79 | 82 | 86 | 92 |
| Word-internal grapheme profile | | 28 | 39 | 51 | 65 | 70 | 76 | 85 |

Paper's commentary (p. 261): "perhaps the most important property of graphemes is that they are the **most frequent potential indicator of authorship in any English text**, and as such any patterns in their usage will have a better chance to emerge."

#### Table 5 — Word frequency results (p. 261). All 8 rows. **This is the function-word evidence.**

| Type | Limit | 40 | 20 | 10 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|
| Word profile | In at least two texts per author | 44 | 53 | 63 | 73 | 77 | 82 | 88 |
| **Word profile** | **In at least five texts per author** | **48** | **57** | **67** | **77** | **80** | **85** | **88** |
| Word profile | In at least ten texts per author | 45 | 54 | 64 | 75 | 79 | 84 | 90 |
| Word profile | In at least fifteen texts per author | 40 | 50 | 61 | 73 | 77 | 81 | 88 |
| Word profile | In at least twenty texts per author | 39 | 48 | 59 | 71 | 75 | 80 | 88 |
| Word profile | In at least twenty-five texts per author | 36 | 46 | 58 | 70 | 74 | 80 | 87 |
| Word profile | In at least thirty texts per author | 33 | 44 | 56 | 70 | 74 | 79 | 87 |
| Word profile | In at least forty texts per author | 16 | 23 | 35 | 50 | 57 | 64 | **57** |

*(The last row's 2-author cell, 57, is lower than its 3-author cell, 64 — an anomaly printed in the paper; verified in both `-layout` and raw extraction. That profile contains only five words.)*

**Feature-set sizes stated by the paper (p. 261):**
- 2-limit profile = **265 words** occurring in at least two of every author's forty texts. "roughly half of the original 265 words are content words."
- 10-limit profile: "the only content words left in the 10-limit profile are *made, said, time* and *people*."
- 40-limit profile = **only five words** (*and, the, to, a, of*) occurring in all 1,600 texts.
- The 5-limit profile size is **not stated**.

**Key quotes (p. 261):**
> "The most accurate word frequency algorithms are based on the 5- and 10-limit word profiles. **These two profiles contain most of the function words, but most of the content words have been stripped away.** Both variants successfully distinguish between up to five possible authors ... Higher limit algorithms do not fare as well, probably because function words, as opposed to content words, are being removed from the profiles. **A common assumption of authorship attribution thus appears to be true: function words are better indicators of authorship than content words.** For this reason, unlike most of the attribution algorithms tested in this study, **larger word profiles do not lead to better results**: the largest two-limit variant does not perform as well as the smaller five-limit and ten-limit variants, presumably because of a higher percentage of content words."

#### Table 6 — Punctuation mark frequency results (p. 262). All 7 rows. **This is the punctuation evidence.**

| Type | Variant/limit | 40 | 20 | 10 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|
| Punctuation mark profile | By punctuation marks | 30 | 40 | 53 | 67 | 71 | 77 | 86 |
| Punctuation mark profile | By words | 34 | 45 | 57 | 71 | 75 | 80 | 88 |
| **Punctuation mark profile** | **By characters** | **34** | **46** | **58** | **72** | **76** | **80** | **89** |
| Grapheme and punctuation profile | | 50 | 60 | 70 | 81 | 84 | 87 | 93 |
| **Word and punctuation profile** | **In at least five texts per author** | **63** | **72** | **80** | **87** | **89** | **92** | **95** |
| Word and punctuation profile | In at least ten texts per author | 61 | 69 | 77 | 86 | 88 | 91 | 95 |
| Word and punctuation profile | In at least twenty texts per author | 57 | 66 | 75 | 80 | 83 | 87 | 94 |

**Normalization finding directly relevant to our punctuation rates (p. 262):**
> "When the relative frequency of each punctuation mark is calculated relative to the **number of punctuation marks** in the text, the method does not fare as well as when calculated relative to the total number of **words or characters** in the text."

Per-character (34/46/58/72/76/80/89) ≈ per-word (34/45/57/71/75/80/88) > per-punctuation-mark (30/40/53/67/71/77/86). Per-character beats per-word by 0–1 point everywhere. **[INFERENCE]** For us this means normalizing punctuation counts by total words (or characters) is right, and normalizing by total punctuation (a composition profile) is measurably worse — 4 points at 40 authors.

#### Table 7 — Positional stylometry results (p. 263). All 14 rows.

| Type | Variant | 40 | 20 | 10 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|
| Single-position word profile | 1st word in sentence | 17 | 30 | 36 | 50 | 56 | 64 | 75 |
| Single-position word profile | 2nd word in sentence | 11 | 18 | 27 | 41 | 47 | 56 | 69 |
| Single-position word profile | 3rd word in sentence | 7 | 13 | 21 | 35 | 41 | 50 | 64 |
| Single-position word profile | 4th word in sentence | 6 | 10 | 17 | 30 | 35 | 45 | 59 |
| Single-position word profile | Last word in sentence | 4 | 7 | 13 | 25 | 30 | 39 | 56 |
| Single-position word profile | 2nd to last word in sentence | 6 | 11 | 18 | 31 | 37 | 46 | 61 |
| Single-position word profile | 3rd to last word in sentence | 6 | 10 | 17 | 29 | 35 | 43 | 59 |
| Single-position word profile | 4th to last word in sentence | 7 | 11 | 19 | 31 | 36 | 45 | 60 |
| Multi-position word profile | First four words in sentence | 22 | 31 | 41 | 55 | 60 | 67 | 77 |
| Multi-position word profile | First eight words in sentence | 19 | 27 | 38 | 51 | 57 | 63 | 75 |
| Multi-position word profile | Last four words in sentence | 10 | 15 | 24 | 37 | 43 | 51 | 65 |
| Multi-position word profile | Last eight words in sentence | 11 | 16 | 25 | 38 | 43 | 52 | 65 |
| Collocation profile | two words | 17 | 24 | 34 | 48 | 54 | 61 | 74 |
| Collocation profile | three words | 3 | 6 | 11 | 21 | 27 | 35 | 53 |

Paper's verdict (p. 263):
> "Positional stylometry has often been criticized in the past, and based on these results it would appear that the critics have been justified: **positional stylometry measurements have proven to be poor indicators of authorship.**"

And the length/frequency explanation: "Like measures of sentence-length, this lack of success is probably because these measurements are based on the frequency of **fairly infrequent** strings of characters." The 2-word collocation profile "contains 102 collocations"; the only 3-word collocation frequent enough to enter the profile was *one of the*.

#### Table 8 — N-gram frequency results (p. 264). All 24 rows.

| Type | Limit | 40 | 20 | 10 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|
| 2-gram profile | In at least two texts per author | 58 | 69 | 77 | 84 | 86 | 89 | 94 |
| **2-gram profile** | **In at least ten texts per author** | **65** | **72** | **79** | **86** | **88** | **91** | **94** |
| 2-gram profile | In at least twenty texts per author | 60 | 69 | 77 | 85 | 87 | 90 | 94 |
| 3-gram profile | In at least two texts per author | 56 | 68 | 75 | 82 | 85 | 89 | 92 |
| 3-gram profile | In at least ten texts per author | 61 | **70** | 78 | 85 | 88 | 91 | 94 |
| 3-gram profile | In at least twenty texts per author | 61 | 71 | 77 | 85 | 88 | 91 | 94 |
| 4-gram profile | In at least two texts per author | 56 | 64 | 72 | 81 | 84 | 88 | 92 |
| 4-gram profile | In at least ten texts per author | 55 | 64 | 73 | 83 | 85 | 89 | 93 |
| 4-gram profile | In at least twenty texts per author | 49 | 58 | 68 | 78 | 82 | 86 | 91 |
| 5-gram profile | In at least two texts per author | 45 | 54 | 66 | 77 | 80 | 84 | 90 |
| 5-gram profile | In at least ten texts per author | 47 | 55 | 66 | 76 | 79 | 84 | 90 |
| 5-gram profile | In at least twenty texts per author | 34 | 43 | 54 | 67 | 71 | 78 | 85 |
| 6-gram profile | In at least two texts per author | 35 | 46 | 57 | 70 | 73 | 78 | 86 |
| 6-gram profile | In at least ten texts per author | 35 | 45 | 56 | 68 | 72 | 78 | 86 |
| 6-gram profile | In at least twenty texts per author | 23 | 31 | 42 | 56 | 61 | 68 | 79 |
| 7-gram profile | In at least two texts per author | 34 | 42 | 45 | 59 | 64 | 69 | 81 |
| 7-gram profile | In at least ten texts per author | 19 | 26 | 38 | 52 | 57 | 65 | 75 |
| 7-gram profile | In at least twenty texts per author | 12 | 19 | 29 | 44 | 49 | 58 | 71 |
| 8-gram profile | In at least two texts per author | 18 | 24 | 36 | 50 | 55 | 62 | 74 |
| 8-gram profile | In at least ten texts per author | 9 | 16 | 25 | 40 | 46 | 54 | 68 |
| 8-gram profile | In at least twenty texts per author | 7 | 12 | 21 | 35 | 41 | 49 | 66 |
| 9-gram profile | In at least two texts per author | 12 | 18 | 28 | 41 | 46 | 55 | 68 |
| 9-gram profile | In at least ten texts per author | 6 | 11 | 19 | 32 | 38 | 46 | 62 |
| 9-gram profile | In at least twenty texts per author | 4 | 8 | 15 | 28 | 33 | 42 | 60 |

---

## TARGET 3. THE METHOD

### Corpus

**Name:** The Telegraph Columnist Corpus (Table 1, p. 258).

| Parameter | Value (verbatim from paper) |
|---|---|
| Authors | **forty** ("each author-based corpus contains forty columns"; "the Telegraph Columnist Corpus contains 1.5 million words spread out over 1600 texts written by forty authors") |
| Texts per author | **40** ("each author-based corpus contains forty columns") |
| Total texts | **1600** |
| Total words | **1.5 million** |
| Text length | **"usually 500–2,000 words"** (p. 256) — "The newspaper opinion column register also provides texts that are carefully written, of a comparable length, and that are short enough (usually 500–2,000 words) to provide a challenging test for the algorithms." |
| Shortest text in corpus | **119 words** — inferable from p. 259: the restricted TTR is "based on the first 119 words of each text", and p. 253 defines *n* as "the number of words in the shortest writing sample" |
| Genre / register | *Daily Telegraph* (London) regular opinion columns — a single register, deliberately narrow |
| Time span | Texts written 2000–2005; "For most columnists this requires that texts be sampled from a one-year time span. Usually this time span ranges from January 2004 to January 2005, but in all cases the columns were written between the years 2000 and 2005." |
| Per-author corpus size | **24,750 words (Frank Johnson) to 53,891 words (Matthew d'Ancona)** — full table below |
| Author homogeneity controls | dialect, register, era, audience, subject; authors "middle-aged, conservative, Anglo-Saxon, upper-middle-class, well-educated, British" |

**[INFERENCE]** Mean text length = 1,500,000 / 1600 = **~937 words per text**. Mean author corpus = ~37,500 words. This is directly comparable to our own thresholds: Grieve's per-author sample (~24.7k–53.9k words) straddles our ~25,000-words-per-brand-per-channel between-brand comparison threshold, and his per-text lengths (500–2,000, mean ~937) sit above our ~336-word distributional floor and around our 654-word CDI floor.

#### Table 1 — The Telegraph Columnist Corpus (p. 258). All 40 rows.
Subject key (p. 257): B: British Politics, W: World Affairs, C: Culture, A: Art, S: Sport, E: Economics, R: Religion, H: Health. *(Note: the key defines "B: British Politics" but the Subject column uses "P"; the paper is internally inconsistent here — the codes printed are P/W/C/A/S/E/R/H.)*

| Name | Date | Word | Subject |
|---|---|---|---|
| Barbara Amiel | May 2003–May 04 | 47,715 | WPCR |
| Craig Brown | Jul 2004–Jan 05 | 37,860 | CPAW |
| Alexander Chancellor | Apr 2003–Nov 04 | 40,844 | CPAWR |
| Ross Clark | Feb 2004–Jan 05 | 31,197 | EPWCS |
| Neil Collins | May 2003–Nov 04 | 40,318 | PEC |
| Janet Daley | Jan 2004–Dec 04 | 39,380 | PWCE |
| Theodore Dalrymple | Apr 2001–Jan 05 | 38,504 | HCPW |
| Matthew d'Ancona | Mar 2004–Jan 05 | 53,891 | PW |
| W.F. Deeds | Jan 2004–Dec 04 | 26,300 | PWCS |
| Nigel Farndale | Jan 2004–Jan 05 | 33,024 | PCWAS |
| Zoe Heller | May 2003–Jul 04 | 41,893 | CPW |
| Susannah Herbert | Oct 2002–Jan 05 | 36,900 | PWC |
| Christopher Howse | Jun 2004–Jan 05 | 30,218 | RCAPW |
| Armando Iannucci | Dec 2002–Jul 04 | 31,445 | PWC |
| Boris Johnson | Mar 2004–Jan 05 | 41,221 | PCWE |
| Daniel Johnson | Oct 2001–Nov 04 | 41,078 | CPWARE |
| Frank Johnson | Nov 2003–Jan 05 | 24,750 | PCW |
| John Keegan | May 2002–Jan 05 | 44,028 | WPC |
| Sam Leith | May 2004–Dec 04 | 26,605 | CPASW |
| Jemima Lewis | Mar 2004–Jan 05 | 36,311 | CWPA |
| Andrew Marr | Dec 2003–Dec 04 | 26,798 | PWEC |
| Jenny McCartney | Mar 2004–Jan 05 | 37,472 | CPAW |
| Charles Moore | Sep 2003–Jan 05 | 48,684 | PWC |
| Harry Mount | May 2002–Jan 05 | 31,472 | CAPW |
| Kevin Myers | Mar 2004–Jan 05 | 38,463 | CAPWS |
| Adam Nicolson | Dec 2003–Jan 05 | 38,510 | CWP |
| Alasdair Palmer | Jun 2002–Jan 05 | 37,737 | WPC |
| Stephen Pollard | May 2001–Jan 05 | 35,538 | WCP |
| Oliver Pritchett | Jul 2004–Dec 04 | 31,034 | CPW |
| Anne Robinson | Apr 2003–May 04 | 40,982 | CAPW |
| Stephen Robinson | Dec 2003–Dec 04 | 36,014 | CWPS |
| Sarah Sands | Mar 2004–Jan 05 | 36,285 | CPSWA |
| Peter Simple | Oct 2003–Jan 05 | 33,741 | CPS |
| Mark Steyn | Apr 2004–Dec 04 | 45,499 | CPWE |
| Rachel Sylvester | Sep 2003–Jan 05 | 38,929 | PWE |
| Alice Thompson | Dec 2003–Jan 05 | 41,598 | PWCE |
| George Trefgarne | Sep 2003–Jan 05 | 39,328 | EPW |
| Tom Utley | Mar 2004–Jan 05 | 43,453 | PCWAE |
| Jim White | Mar 2004–Dec 04 | 39,375 | CAPS |
| Vicki Woods | Feb 2004–Dec 04 | 27,916 | WPC |

### How accuracy was measured

**Classifier (p. 254–255, §2.3):** Chi-squared nearest-profile. Each author's profile is the **arithmetic mean of the measurement values across that author's writing samples**: "This is accomplished by averaging the values of each textual measurement across each of that author's writing samples." Then chi-squared, formula (11): `χ² = Σ((Oᵢ − Eᵢ)² / Eᵢ), i = 1, 2, 3, …, n`. Lowest chi-square wins.

Critically (p. 255): **"The critical chi-square table is not consulted: the algorithm outputs a ranking of possible authors, which is interpreted as an ordered list of most likely authors."** So this is a nearest-centroid classifier using chi-square as distance, not a significance test. There is no rejection option — every text is assigned to some author.

**Validation protocol — leave-one-out (p. 257, §3.2), verbatim:**
> "First, one author is selected from the set of possible authors. Second, one test text (i.e. acting as the anonymous text) is selected from that author's corpus. Third, the attribution algorithm attributes the test text by comparing the test text, as described earlier, to the remaining texts in each possible author's corpus (i.e. acting as the writing samples). The test text is then returned to its author-based corpus and the procedure is repeated with a new test text. Once all the texts in that author based corpus have been attributed, the procedure is repeated with the next author-based corpus. Once all the texts in all the author-based corpora in the corpus of possible authors have been attributed, the attribution algorithm's success rate is calculated by **dividing the number of successful attributions by the total number of attributions attempted**."

So: **accuracy = correct attributions / attempted attributions**, leave-one-text-out, every text tested.

**Permutation protocol (p. 257):**
> "all the tests conducted in this study that involve fewer than forty possible authors were repeated **200 times**, using 200 different sets of possible authors drawn randomly from the complete set of forty possible authors. This particular number of permutations was chosen by subjecting various algorithms to tests differing only in the value of this one parameter: it was found that **200 permutation tests yielded results within 0.5% of the results of 1,000 and 2,000 permutation tests.**"
> "its overall success rate is calculated by averaging its success rates over each permutation. In order to ensure that the results of these tests are commensurable, the **same 200 randomly generated sets** of possible authors are used every time an algorithm is subjected to these tests."

**[INFERENCE]** The 40-author test therefore rests on 1,600 attributions; each k-author test averages over 200 × 40k attributions. Chance baseline is 1/k: **2.5% at 40 authors, 5% at 20, 10% at 10, 20% at 5, 25% at 4, 33.3% at 3, 50% at 2**. So the best individual algorithm's 63% at 40 authors is ~25× chance; its 95% at 2 authors is 1.9× chance. Reported precision is 1 percentage point; the paper's own stated permutation noise floor is ±0.5%, so **1-point differences between algorithms are at or below the paper's noise floor** — relevant when reading the word+punctuation vs 2-gram "win" (1 point at 10/5/2 authors).

---

## TARGET 4. ACCURACY vs TEXT LENGTH, and vs NUMBER OF AUTHORS

### Number of authors: YES, systematically. This is the paper's primary independent variable.

**Stated (p. 257):** "each attribution algorithm is subjected to **seven tests**. These tests all conform to the basic testing procedure described earlier, but vary in terms of the number (**forty, twenty, ten, five, four, three, and two**) of possible authors included in the corpus of possible authors."

The whole of Tables 2–10 is the accuracy-by-author-count function. Illustrative degradation for the winner (word + punctuation, 5-limit): **95% (2 authors) → 92 (3) → 89 (4) → 87 (5) → 80 (10) → 72 (20) → 63 (40).**

Milestone claims:
- No **individual** algorithm cleared 75% at 20 or 40 authors.
- Weighted combination is "the **first algorithm that has successfully distinguished between twenty possible authors**, and that has distinguished between five possible authors with over 90% accuracy" (p. 267).
- Corpus design rationale (p. 257): "most attribution algorithms have never been asked to distinguish between forty possible at once."

### Text length: NO controlled experiment. This is a documented absence.

**The paper does NOT vary text length as an experimental factor.** There is no accuracy-vs-length curve, no minimum-length recommendation, and no sub-sampling of texts to shorter lengths. Text length is held roughly constant by design ("of a comparable length", "usually 500–2,000 words") and the paper explicitly treats stable length as a *property of the register*, not a variable.

What the paper DOES say that bears on length — four items, all indirect:

1. **Text length as a predictor of authorship (post hoc test, p. 259), verbatim:**
   > "when text-length was tested post hoc as an indicator of authorship, the algorithm achieved **77%, 65%, 56%, 50%, 33%, 20%, and 11%**, when asked to distinguish between **two, three, four, five, ten, twenty, and forty** possible authors. These results are better than any of the individual vocabulary richness algorithms, and likely due to the fact that newspaper columnists tend to write articles of a relatively stable length"

   Reordered into this document's column convention:

   | Measure | 40 | 20 | 10 | 5 | 4 | 3 | 2 |
   |---|---|---|---|---|---|---|---|
   | Text-length (post hoc) | 11 | 20 | 33 | 50 | 56 | 65 | 77 |

   **[INFERENCE] This is a warning for us:** raw document length alone attributed authorship better than *every one of the 11 vocabulary-richness measures* on this corpus. On a corpus where texts have author-correlated lengths, any length-sensitive measure is partly a length detector. Our MATTR and readability measures need the same suspicion; our per-channel word budgets should be length-matched across brands where possible.

2. **The truncation penalty (p. 259)** — the closest thing to a minimum-length finding:
   > "The unrestricted Type–Token ratio has clearly outperformed the restricted Type–Token ratio (which is based on the first **119 words** of each text), yet the unrestricted Type–Token ratio achieves acceptable results only when asked to distinguish between two possible authors."

   Numerically: unrestricted TTR = 8/16/27/44/51/61/75; **restricted-to-119-words TTR = 3/7/14/27/33/42/59**. Truncating to 119 words costs 5 / 9 / 13 / 17 / 18 / 19 / 16 percentage points respectively. **[INFERENCE]** At 119 words a type–token measure is near-useless (3% at 40 authors, barely above the 2.5% chance baseline). This is empirical corroboration, from an independent source, of our own "nothing distributional is reliable below ~336 words" floor — Grieve's 119-word measure is essentially noise.

3. **The observation-count principle,** stated twice and used as the paper's main explanation for the ranking:
   - p. 259: "a text is composed of far more words than sentences, and hence any measurement of word-length will be based on **far more observations** than any measurement of sentence-length."
   - p. 261: "the most important property of graphemes is that they are the **most frequent** potential indicator of authorship in any English text, and as such any patterns in their usage will have a **better chance to emerge**."
   - p. 263: positional and collocational measures fail "probably because these measurements are based on the frequency of **fairly infrequent** strings of characters."

   **[INFERENCE]** This is a per-text-length argument in disguise: the reliability ordering of feature families tracks how many observations per text each family yields. Characters > words > function words > punctuation marks > sentences > sentence-position words > 3-word collocations. It predicts (but does not measure) that at shorter text lengths the low-count families degrade first — sentence-level, positional, collocational, and vocabulary-richness features before character/word/punctuation-rate features.

4. **The "more measurements is better" pattern (p. 259, p. 261):** "Overall, the larger multivariate algorithms were more successful than those based on fewer measurements"; "it would seem that the more measurements considered, the better the results." With **one documented exception**: word profiles, where enlarging the profile adds content words and *hurts* (p. 261).

### Absent: no minimum-length recommendation

There is **no** statement in the paper of a minimum text length, minimum sample size per author, or a length below which a technique should not be used. The nearest quantities are the register description (500–2,000 words), the 119-word shortest sample, and the 40-texts / ~24.7k–53.9k-words per author corpus sizes.

---

## TARGET 5. COMBINING TECHNIQUES vs USING ONE

**Answer: the paper's headline recommendation is to COMBINE, and combination wins on every test — but the combination experiment is explicitly flagged by the author as post hoc and non-generalizable.**

### Table 10 — Combination algorithm results (p. 267). Complete.

| Textual measurement (Variant) | 40 | 20 | 10 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|
| **Weighted combination** | **69** | **78** | **85** | **91** | **93** | **95** | **97** |
| Simple combination | 58 | 72 | 82 | 90 | 92 | 94 | 96 |
| Word and punctuation mark profile (5-limit) | 63 | 72 | 80 | 87 | 89 | 92 | 95 |
| 2-gram profile (10-limit) | 65 | 72 | 79 | 86 | 88 | 91 | 94 |

**Gain of weighted combination over the best individual algorithm [INFERENCE, arithmetic]:** +4 at 40 (69 vs 65), +6 at 20 (78 vs 72), +5 at 10 (85 vs 80), +4 at 5 (91 vs 87), +4 at 4, +3 at 3, +2 at 2. Modest but consistent, and larger where the problem is harder.

**Simple (unweighted) voting FAILS at 40 authors:** 58 vs 63/65 for the best individuals. Paper's diagnosis (p. 266):
> "It did not perform as well in the forty author test because **most of the sixteen algorithms performed very poorly at this level, and so their votes overwhelmed the votes of the few more successful attribution algorithms.** However, this problem can be overcome, to some extent, by weighing the votes of each of the algorithms: the weighted combination algorithm has performed significantly better than every other algorithm tested in this study on all seven of the tests."

### How the combination works (p. 266) — and why not one big vector

> "In order to combine the results of these sixteen attribution algorithms, the sets of measurements upon which each is based **cannot be combined to make one gigantic textual profile. This is because many of these sets of textual measurements are in different scales, and it would therefore be inappropriate and ineffective to use the chi-squared statistic to compare all their values simultaneously.** The simplistic solution adopted here is to attribute a text by applying each algorithm individually, and by then outputting the author that most of the attribution algorithms have selected."

**[INFERENCE]** This is a scale-mismatch problem specific to chi-square on raw frequencies. It is an argument for **late fusion / per-family scoring** over one concatenated feature vector — directly applicable to how we should aggregate our heterogeneous families (function-word rates, punctuation rates, dependency-parse rates, readability, MATTR, CDI) rather than z-scoring everything into one distance.

### The 16 constituent algorithms and their vote weights (p. 266, verbatim)

Selection: "The first seven algorithms were chosen because they have achieved at least 75% accuracy when distinguishing between five possible authors (**word and punctuation profile, word profile, grapheme and punctuation profile, 2-, 3- and 4-gram profiles, and multi-position grapheme profile**). The remaining nine algorithms were chosen so as to include the results of a wide range of textual measurements (**word-length distribution in characters, sentence-length distribution in characters, Tuldava's LN, Type–Token ratio, word-internal grapheme profile, punctuation profile, 5-gram profile, two-word collocation profile, and multiposition word profile**)."

Weights: "word and punctuation **four**, grapheme and punctuation **three**, 2-gram **three**, 3-gram **three**, word **two**, 4-gram **two**, multiposition grapheme **two**, punctuation **two**, 5-gram **two**, word-length **one**, sentence-length **one**, Tuldava's LN **one**, Type–Token ratio **one**, word-internal grapheme **one**, 2-word collocation **one**, and multi-position word **one**."

Total votes **[INFERENCE]** = 4+3+3+3+2+2+2+2+2+1+1+1+1+1+1+1 = **30**.

### The author's own caveat — quote this, it is honest and it constrains how we cite the result (p. 267)

> "However, it should be made clear that **the evaluation of the two combination algorithms was an unplanned experiment**: the individual algorithms were tested first, and then the most successful algorithms were combined and retested **on the same dataset**. For this reason it was **already very likely that the combination algorithms would outperform the individual algorithms.** Nonetheless, this does not weaken the strength of the conclusion, because it has only been concluded that when attempting to resolve a case of disputed authorship an investigator should apply a variety of attribution algorithms: **no claim has been made that this specific combination of algorithms is the most generally applicable combination.**"

Recommendation, verbatim (p. 267):
> "it would therefore appear that the **best approach to quantitative authorship attribution is one that is based on the results of as many proven attribution algorithms as possible, where the significance of each individual attribution is weighted according to the individual performance of its algorithm.**"

And the proposed 5-step procedure (p. 267): (1) identify a valid set of possible authors from external evidence; (2) compile a corpus of possible authors, stylistically matched to the anonymous text; (3) test a wide range of attribution algorithms on that corpus to see which discriminate that particular author set; (4) test various weighted combinations of the best algorithms on the same corpus; (5) apply the chosen combination to the anonymous text. **[INFERENCE]** i.e. calibrate on your own author set — the ranking is not claimed to transfer.

---

## TARGET 6. TOPIC vs STYLE — is the winning feature set topic-independent?

**Answer: YES, the paper addresses this directly and repeatedly, and topic-independence is the paper's stated reason for preferring the word+punctuation profile over the character 2-gram profile that ties it numerically.** This is the most quotable part of the paper for our design.

### 1. Topic control is built into the experimental design (p. 256–257)

> "Similarly, the corpus of possible authors must be **controlled for subject**: if the corpus of possible authors is to provide a valid test, then each possible author must write about a similar range of topics. **Otherwise, an algorithm capable of topic-based text classification would appear to be capable of authorship-based text classification.**"

> "The likelihood that the topics of the texts cluster by authorship has been minimized because newspaper opinion columnists, especially when writing at the same time and in the same city, will tend to write about a similar range of subjects."

Table 1's Subject column documents the per-author topic mix, showing overlap (nearly every author covers P, W, C).

### 2. The winning feature set is argued to be topic-immune (p. 265) — the key passage

> "All three of these measurements are similar in that they are **sensitive to patterns in an author's use of common words and punctuation marks**. The reason that the word and punctuation mark algorithm has outperformed the n-gram algorithms is probably because it is a **more direct measurement of these two indicators of authorship**: the frequency of an n-gram is **more likely to be affected by the frequency of content words and hence by the meaning of a text**. For example, the frequency of the 3-gram *and* is mainly determined by the frequency of the function word *and*, but its frequency is also affected by an author's use of such content words as *england* and *landmine* and *andy*—words which are not usually good indicators of authorship. On the other hand, **the word and punctuation mark profile is not affected by such thematic patterns.**"

**This is a direct, citable claim that function-word + punctuation rates are topic-independent in a way character n-grams are not.** It is the paper's own argument for exactly the feature set we ship.

### 3. Topic-sensitivity is the paper's diagnosis for the failures too

- **Vocabulary richness (p. 260):** "none of these algorithms are very successful, probably because all are based on the values of a single measurement, and because all are **too sensitive to a text's subject matter for their value to remain stable across texts that range across many different topics.**" **[INFERENCE]** This is a caution about our MATTR and readability features — Grieve found lexical-richness measures both weak (best: Tuldava's LN at rank 24/34) and topic-contaminated.
- **Content words (p. 261):** raising the frequency cutoff *improves* accuracy precisely because content words are removed. Function words > content words.

### 4. The a-priori argument against long n-grams (p. 263–264) — a general principle we can cite

> "long n-grams are known to be good indicators of topic and are often used in topic-based text classification. **There is no possible way that any textual measurement can be both a good general indicator of authorship and a good general indicator of subject, because the measurement would be unable to distinguish between text written by different authors on the same subject.** Of course, in an attribution study, if each possible author wrote about a unique subject—as was certainly the case in Keselj et al. (2003) and Peng et al. (2003)—then a topic-based text classification algorithm would appear to be a good author-based text classification algorithm."

The paper explicitly **contradicts prior published work** on this: "These results contradict past research: Keselj et al. (2003), Peng et al. (2003), and Clement and Sharp (2003) all achieved their best results using **longer** n-grams." Grieve finds shorter is better (2- and 3-grams win; 9-grams are near-useless) and attributes the discrepancy to uncontrolled topic in the earlier studies.

---

## WHAT IS GENUINELY ABSENT FROM THIS PAPER

1. **PART-OF-SPEECH / SYNTACTIC MEASURES ARE NOT TESTED AT ALL.** I grepped the full text for `part-of-speech`, `part of speech`, `POS`, `tag`, `tagger`, `tagged`, `syntactic`, `syntax`, `parse`, `parser`, `grammatical`, `word class`, `lexical categ`, `morpholog`, `noun`, `verb`, `adjective`, `preposition`. **Zero hits in the body of the paper.** The single occurrence of "syntactic" anywhere in the file is inside a reference title: Baayen, H., van Halteren, H., and Tweedie, F. (1996), "Outside the cave of shadows: using **syntactic annotation** to enhance authorship attribution", *LLC* 11: 110–20 — cited only in the vocabulary-richness reference list (§2.2.3), not discussed. The 39 measurement types contain no grammatical, syntactic, dependency, or POS-based measure. **Our POS-aware stance categories and dependency-parse features get NO support and NO contradiction from this paper.** It is silent.
2. **No accuracy-vs-text-length experiment.** See Target 4.
3. **No minimum text length recommendation.**
4. **No exclamation mark** in the punctuation profile (8 marks: `. , : ; - ? ( '`).
5. **No confidence intervals, standard errors, or significance tests** on any accuracy figure. The word "significantly" (p. 266, of the weighted combination) is used non-technically. The only precision statement is the ±0.5% permutation-count check.
6. **No rejection / open-set option.** Chi-square critical values are deliberately not consulted; the classifier always names an author. There is no "none of these authors" outcome and no calibrated confidence.
7. **No machine learning.** No SVM, no discriminant analysis, no regression, no feature selection beyond frequency cutoffs. Single nearest-centroid chi-square only.
8. **No cross-register or cross-channel test.** Register, dialect, era, and audience are deliberately held constant. The paper argues *for* narrow matching (p. 255: "it is best to compile author-based corpora that represent the narrowest variety of language possible") but never measures what happens when they differ. **[INFERENCE]** Our per-channel segmentation of brand corpora is consistent with Grieve's design advice, but this paper provides no evidence about cross-channel comparability.
9. **No sentiment, stance, formality, or interpretive dimension of any kind.** This is a pure discrimination study — nothing here validates or invalidates any *interpretation* of a feature (formality, certainty, hedging). Grieve never claims a feature *means* anything; only that it separates authors. **This paper cannot be cited for construct validity of a stance/formality reading of any feature.**
10. **No 5-limit / 10-limit profile sizes.** Only the 2-limit (265 words) and 40-limit (5 words) sizes are stated, plus "102 collocations" and "264 graphemes-position pairs".
11. **Nothing on brands, organizations, or multi-author voice.** The unit is a single human author (an "idiolect", per Bloch 1948). **[INFERENCE]** Grieve's own framing — "the totality of the possible utterances of one speaker at one time in using a language to interact with one other speaker" (Bloch 1948:7, quoted p. 256) — is a *single*-author construct. A brand voice is multi-author by construction, so the transfer of these accuracy figures to brand-level discrimination is not licensed by this paper.

---

## DIRECT IMPLICATIONS FOR OUR TOOL

1. **Cite this for the feature set.** Function-word rates + punctuation rates is not merely "generally argued" — in the only large-scale head-to-head comparison of 39 measurement types, that exact combination is **rank 1 of 34**, and the author calls it "the most accurate individual algorithm tested in this entire study" (p. 262). Function words alone rank 7/34; punctuation alone ranks 11/34; combined they rank 1/34. Cite: Grieve (2007), *LLC* 22(3): 251–270, Tables 6 and 9.
2. **Cite this for topic-independence.** p. 265: "the word and punctuation mark profile is **not affected by such thematic patterns**" — and p. 263–264 for the general principle that no measure can be both a good authorship indicator and a good topic indicator. This is the citation that lets us claim our core features are stylistic rather than topical, and it is also the reason we are right to refuse topic categories.
3. **Normalize punctuation by words or characters, never by total punctuation.** Empirically: per-character 34/46/58/72/76/80/89, per-word 34/45/57/71/75/80/88, per-punctuation-mark 30/40/53/67/71/77/86 (Table 6). Per-punctuation-mark composition loses 4 points at 40 authors. If we currently normalize any punctuation feature by punctuation total, change it.
4. **Combine families by late fusion with performance weights, not one concatenated vector.** Grieve's explicit reason (p. 266): heterogeneous measurement scales make a single distance metric "inappropriate and ineffective". And unweighted voting *loses* to the best single algorithm on the hardest test (58 vs 65 at 40 authors) because weak members outvote strong ones. If we aggregate our families into any composite, weight by demonstrated discriminative power or don't aggregate.
5. **Be suspicious of MATTR, readability, and any length-sensitive measure.** Raw text length alone attributed authorship at 11/20/33/50/56/65/77 — better than every one of the 11 vocabulary-richness measures. And richness measures are, per Grieve, "too sensitive to a text's subject matter". Vocabulary richness ranks 24/34 at best (Tuldava's LN), TTR 28/34. These belong in our tool as descriptive, not discriminative, and should be length-matched.
6. **Our ~336-word floor gets independent corroboration.** Truncating TTR to the first 119 words dropped it to 3% at 40 authors (chance = 2.5%) from 8% untruncated. A distributional measure at ~119 words is noise. Grieve's own texts are 500–2,000 words (mean ~937), which is where his 63–95% figures were obtained — i.e. **the accuracies we would cite were measured on texts in our own viable-length band, above our 336-word floor and around our 654-word CDI floor.** That is a useful alignment to state explicitly.
7. **Do not over-claim on the winning margin.** Word+punctuation beats 2-grams by exactly 1 point at 10, 5, and 4/3/2 authors, and *loses* by 2 at 40 authors, against a stated permutation-noise floor of ±0.5% and 1-point reporting precision. The honest claim is "tied for best with character 2-grams, and preferred on topic-independence grounds", not "beat everything".
8. **Nothing here justifies our POS/dependency features.** Grieve tested no grammatical measure. If we want independent ranking evidence for POS-rate and dependency features we need another source (Baayen, van Halteren & Tweedie 1996, cited in Grieve's bibliography, is the obvious lead — it is specifically about syntactic annotation for authorship attribution).
9. **Nothing here supports interpreting features.** This is a discrimination study, not a validity study. It says our features *separate writers*; it says nothing about whether function-word rates *mean* formality. Our LIWC-manual-derived ~.15–.20 validity ceiling for interpretive claims is untouched by this paper — Grieve is evidence for **signal**, not for **meaning**.

---

## SOURCE-ACCURACY NOTES ON THIS EXTRACTION

- Every table was extracted twice: once with `pdftotext -layout` and once per-page with plain `pdftotext -f N -l N`, and the numeric sequences were compared. All values agree.
- Tables 2–8 were cross-checked against their corresponding rows in Table 9. **34 of 34 Table 9 rows** matched their source table except the two documented discrepancies (3-gram 10-limit at 20 authors: 70 vs 72; sentence-length-in-words row label vs numbers). Both are the paper's, not extraction artifacts.
- Non-monotone cells that appear in the paper as printed and are NOT transcription errors: Table 5 last row (40-limit word profile) 2-author cell = 57 < 3-author cell = 64; Table 8 7-gram 2-limit 10-author cell = 45 (out of trend); Table 6 word+punctuation 20-limit 5-author cell = 80 (out of trend vs its 10-author 75 and 4-author 83). Verified in both extractions.
- Table 1's subject key defines "B: British Politics" but the table body uses "P" for that category — the paper's inconsistency.
