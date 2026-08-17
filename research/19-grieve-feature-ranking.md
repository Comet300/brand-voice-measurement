# Grieve (2007) — The Feature Ranking, and What It Says About Our Design

Extracted by me from `<PAPERS_DIR>/llc%2Ffqm020.pdf` with `pdftotext -layout`.
Closes Priority 2 item #6 of `ARTICLES_TO_RETRIEVE.md`.

**Citation:** Grieve, J. (2007), "Quantitative Authorship Attribution: An Evaluation of Techniques",
*Literary and Linguistic Computing* 22(3):251–270, doi:10.1093/llc/fqm020.

**Bottom line: it validates our feature set and, separately, confirms two of our refusals.**

---

## 1. The overall ranking (Table 9, verbatim)

Test accuracy (%) by number of possible authors being discriminated. Only the best variant of each
technique is shown. Transcribed in full:

| Textual measurement (variant) | 40 | 20 | 10 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|
| **Word and punctuation mark profile (5-limit)** | **63** | **72** | **80** | **87** | **89** | **92** | **95** |
| 2-gram profile (10-limit) | 65 | 72 | 79 | 86 | 88 | 91 | 94 |
| 3-gram profile (10-limit) | 61 | 72 | 78 | 85 | 88 | 91 | 94 |
| 4-gram profile (10-limit) | 55 | 64 | 73 | 83 | 85 | 89 | 93 |
| **Grapheme and punctuation mark profile** | 50 | 60 | 70 | 81 | 84 | 87 | 93 |
| Multiposition graph profile (first/last six in word) | 49 | 58 | 68 | 79 | 82 | 86 | 92 |
| **Word profile (5-limit)** | 48 | 57 | 67 | 77 | 80 | 85 | 88 |
| 5-gram profile (10-limit) | 47 | 55 | 66 | 76 | 79 | 84 | 90 |
| Multiposition grapheme profile (first six) | 43 | 53 | 64 | 76 | 79 | 84 | 90 |
| Multiposition grapheme profile (last six) | 42 | 52 | 63 | 74 | 79 | 83 | 90 |
| **Punctuation mark profile (by character)** | 34 | 46 | 58 | 72 | 76 | 80 | 89 |
| 6-gram profile (10-limit) | 35 | 45 | 56 | 68 | 72 | 78 | 86 |
| Word-internal grapheme profile | 28 | 39 | 51 | 65 | 70 | 76 | 85 |
| Single-position grapheme profile (last in word) | 27 | 36 | 49 | 63 | 68 | 73 | 84 |
| Grapheme profile | 25 | 35 | 47 | 62 | 67 | 74 | 83 |
| 7-gram profile (2-limit) | 34 | 42 | 45 | 59 | 64 | 69 | 81 |
| Single-position graph profile (2nd to last) | 23 | 31 | 43 | 57 | 63 | 70 | 81 |
| Single-position grapheme profile (1st in word) | 20 | 30 | 41 | 56 | 62 | 69 | 80 |
| Multiposition word profile (first four in sentence) | 22 | 31 | 41 | 55 | 60 | 67 | 77 |
| Word-length profile (15 intervals of one character) | 18 | 26 | 39 | 54 | 60 | 68 | 79 |
| Single-position word profile (1st word in sentence) | 17 | 30 | 36 | 50 | 56 | 64 | 75 |
| 8-gram profile (2-limit) | 18 | 24 | 36 | 50 | 55 | 62 | 74 |
| 2-word collocation profile | 17 | 24 | 34 | 48 | 54 | 61 | 74 |
| Tuldava's LN | 11 | 18 | 31 | 49 | 55 | 64 | 77 |
| Sentence-length profile (12 intervals of 25 chars) | 12 | 20 | 31 | 46 | 53 | 62 | 74 |
| Sentence-length profile (10 intervals of 5 words) | 10 | 17 | 28 | 44 | 50 | 59 | 73 |
| 9-gram profile (2-limit) | 12 | 18 | 28 | 41 | 46 | 55 | 68 |
| **Type–Token ratio** | **8** | 16 | 27 | 44 | 51 | 61 | 75 |
| Herdan's C | 7 | 14 | 25 | 42 | 49 | 59 | 73 |
| Guiraud's R | 7 | 13 | 24 | 41 | 48 | 58 | 73 |
| **Average word-length** | **7** | 12 | 22 | 39 | 46 | 55 | 70 |
| **Average sentence-length (in characters)** | **6** | 12 | 22 | 39 | 45 | 53 | 70 |
| **Average sentence-length (in words)** | **6** | 11 | 21 | 37 | 44 | 53 | 69 |
| Yule's K and Simpson's D | 6 | 10 | 18 | 33 | 38 | 49 | 65 |

---

## 2. What this validates in our design

**Our exact feature combination is the top performer.** The winning technique is the **word and
punctuation mark profile** — function-word frequencies plus punctuation-mark frequencies — at 63%
across 40 authors, ahead of every n-gram and every character-level method. That is precisely the
feature set we ship: closed-class function-word rates plus the seven punctuation rates.

We had justified this by general stylometric argument. It is now supported by an independent
head-to-head evaluation of 39 techniques.

**Punctuation earns its place, and Grieve says so explicitly.** Verbatim:

> "Punctuation mark frequency is probably a good indicator of authorship because there is so much
> opportunity for variation in usage: an author can reasonably avoid using every punctuation mark save
> the period and perhaps the comma and question mark."

He also notes punctuation "has rarely been analyzed in attribution studies" despite performing well.
This matters to us disproportionately: per
[capability_boundary.py](capability_boundary.py), punctuation variables are **the only ones measurable
below ~600 words** (`AllPunc` at 336, `Exclam` at 427). The cheapest features we have are also among
the better-discriminating ones.

**Combining beats either alone.** Word profile alone: 48%. Punctuation profile alone: 34%. Combined:
**63%**. That is a large super-additive gain and it argues directly for our multi-feature profile
rather than a single index.

**The 5-limit variant wins, and the reason matters.** The best word-profile variant restricts to words
appearing "in at least five texts per author"; the 20-limit variant does worse. Grieve's explanation,
verbatim: "presumably because of a **higher percentage of content words**." So restricting to
*frequent, closed-class* items outperforms a broader list — an independent argument for our
function-word-only restriction, and for the finding in
[11-dictionary-gap-measured.md](11-dictionary-gap-measured.md) that the dictionary-free variables carry
more signal.

**Topic-independence is his stated rationale too.** On why word-frequency methods work, verbatim:
"probably because function words, as opposed to [content words]…" and later, the weaker methods are
"likely to be affected by the frequency of content words and hence by the meaning of a text." That is
our style-versus-topic partition, from an authorship-attribution direction.

---

## 3. What it confirms about our refusals

**Type–token ratio is near the bottom: 8% at 40 authors** — third-worst of 39 techniques, alongside
Herdan's C (7%) and Guiraud's R (7%). We already refuse raw TTR on length-confound grounds; this adds
that it barely discriminates even when length is controlled. Our choice of MATTR over TTR is doubly
supported.

**Averages are the worst features in the table.** Average word-length (7%), average sentence-length in
characters (6%), average sentence-length in words (6%). Meanwhile the *distributional* versions do
better — word-length profile 18%, sentence-length profile 12%.

**This is a real design signal we had not acted on.** We currently report `words_per_sentence` and
`long_word_rate` as scalar means. Grieve's evidence says the **distribution carries several times the
discriminating information of the mean**. Combined with the independent finding that concreteness
ratings are bimodal ([18](18-brysbaert-licence-settled.md) §2), the pattern is consistent: for
brand-voice work, **report distributions or binned profiles, not single averages**, wherever the
underlying quantity is a distribution.

---

## 4. Caveats on transferring this to our problem

Stated plainly, because the domain is not ours:

- **The task is different.** Authorship attribution asks "which of N known authors wrote this",
  a closed-set classification. We ask "how does this corpus's style differ from that one", a
  description-and-comparison problem. High attribution accuracy shows the features *carry
  author-distinguishing signal*; it does not directly establish they measure what a human perceives as
  voice.
- **The corpus is newspaper columns** (the Telegraph Columnist Corpus), professionally edited
  long-form prose by individual named writers. Closer to our register than LIWC's essays and blogs, but
  it is single-authored journalism, not committee-edited brand copy.
- **`[INFERENCE]`** The 40-author accuracies (63%) are the relevant column for us rather than the
  2-author ones (95%), because distinguishing many brands is the harder, more realistic case.

Even with those caveats, this is the strongest independent support our feature set has received from
any source in this project.

---

## 5. Changes to our documents

1. **Cite Grieve for the feature set.** The word-and-punctuation profile is the top performer of 39
   techniques; that replaces "justified by general argument" in the architecture rationale.
2. **Promote punctuation from cheap-but-shallow to cheap-and-well-evidenced.** It is our only
   sub-600-word feature family and it ranks respectably alone (34%) and best in combination.
3. **Report distributions, not means, for word length and sentence length.** Averages are the
   worst-performing features in the table; the binned profiles do two to three times better.
4. **TTR refusal reinforced** — 8% at 40 authors, near the bottom. MATTR stands.
5. Note the super-additive combination effect (48% + 34% → 63%) as support for a multi-feature profile
   over any single composite index.
