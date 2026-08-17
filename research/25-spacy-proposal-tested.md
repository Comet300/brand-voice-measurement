# The spaCy-Replaces-LIWC Proposal — Tested Against Real LIWC Output

Valentin supplied two LIWC result files and the source texts exist locally, so the proposal's
claims could be tested rather than argued. This is the first time in the project we have had
**per-document LIWC ground truth on real brand copy**, not just the published register means.

**Data.** 12 English NUVI skincare captions (187–216 words, mean 199) scored by LIWC-22, and the
**same 12 documents in Romanian** scored by LIWC2015 with the Romanian dictionary. Sources at
`<CORPUS_DIR>{,_ro}/`. Reproduce with
`research/spacy_vs_liwc.py`.

**First, a filing correction.** `LIWC2015 Dictionary - Romanian.dicx.csv` is **not a dictionary**
despite the name — its columns are `Filename, Segment, WC, WPS, …`, i.e. LIWC *output* for 12
documents. Both files are output. **No dictionary content is present in either file**, so nothing
here touches the project's rule against leaked LIWC dictionaries.

---

## 1. Tier 3, `Analytic`: the proposal is right, and better than we had established

Two sub-claims, both confirmed.

**(a) Its formula variant is algebraically equivalent to the published one.** The proposal writes
`− Pronoun`; the published Categorical-Dynamic Index writes `− ppron − ipron`. In LIWC,
`pronoun = ppron + ipron` — verified in this data to within 0.01 pp (rounding). The two
formulations correlate **r = 0.999999**, max difference 0.01.

**(b) Fed LIWC's own counts, the formula reconstructs `Analytic` essentially exactly.**

| Test | Result |
|---|---|
| Pearson r, CDI vs LIWC `Analytic`, n = 12 documents | **0.9993** |
| Spearman ρ (document ranking) | **1.000 — perfect** |
| Affine fit | `Analytic ≈ 12.51 + 2.805 × CDI` |
| RMSE of that fit | **0.63** points, on a 57.3-point observed span |
| Max residual | 1.48 points |
| r(WC, Analytic) | −0.054 — not a length artifact |

This is **stronger evidence than the r = 0.9979 we previously had**, which was computed across 16
register *means*. This is per-document, on 199-word real brand copy. The vendor calls the summary
variables non-transparent; for `Analytic` that now only conceals a monotone rescaling.

## 2. Tier 3, `Tone` and `Clout`: the proposal is wrong, in an instructive way

`Tone = posemo − negemo` recovers the **ranking** (r = 0.997 with `tone_pos − tone_neg`) but not the
value: the difference spans **−1.1 to 4.4** while LIWC `Tone` spans **10.0 to 85.3**. Reporting the
subtraction as `Tone` would be off by an order of magnitude.

More importantly, **`Analytic` and `Tone` have opposite feasibility for a reason the proposal misses.**
All eight `Analytic` inputs are **closed-class** (articles, prepositions, pronouns, auxiliaries,
conjunctions, adverbs, negations) — finite lists a parser can enumerate. Both `Tone` inputs are
**open-class dictionary categories**. So `Analytic` is derivable without the dictionary and `Tone`
is not. Closed-class vs open-class is the real dividing line, not the proposal's Tier 1/2/3 split.

`Clout`: the proposal attributes it to we-high/i-low plus "power pose words". Measured here,
`r(power, Clout) = 0.042` — no support. `ppron` (0.819) and `socrefs` (0.763) dominate. `i` is
identically 0.00 in all 12 documents, so the headline mechanism is untestable on brand copy —
which is itself a finding: **marketing copy has no first-person singular**, so a `Clout`-like
measure loses its most important term on our register.

## 3. Tier 1, "100% native, directly replicable": overstated. 8 of 26 mappings fail

Implemented the proposal's mappings verbatim and scored the same 12 texts. `bias` and `MAE` are in
percentage points; `r` is across the 12 documents.

| Verdict | Variables |
|---|---|
| **Agrees (r > 0.9, \|bias\| < 1 pp)** | `WPS` `BigWords` `ppron` `we` `you` `they` `article` `adj` `AllPunc` `Period` `Comma` `QMark` |
| **Exact but zero-variance** (both 0.00; r undefined, not failed) | `i` `shehe` `Exclam` |
| **Rank-only** (r > 0.9 but biased) | `WC` (+4.83) `pronoun` (−1.68) `auxverb` (−1.11) |
| **Genuinely broken** | `prep` **r = 0.113** · `verb` **r = 0.200** · `adverb` **r = 0.413** · `function` (r 0.702, **bias −7.01 pp**) · `ipron` (0.717) · `det` (**bias −7.58 pp**) · `conj` (0.806) · `negate` (0.899) |

**Punctuation and word-length transfer perfectly.** Pronoun sub-categories transfer well — because
the proposal supplies explicit word lists for them rather than trusting POS. That is the tell:
**every mapping that works is either structural or hand-listed; every mapping that fails is one
where a POS tag was assumed to equal a LIWC category.**

Diagnosed causes, two of which are one-line fixes:

- **`prep`**: spaCy tags infinitival `to` as `PART`, LIWC counts it as a preposition. Re-mapping
  `prep` to `ADP + PART` moves it from **r = 0.113 → 0.911**. The residual +1.94 bias is `not`,
  also `PART`, which then double-counts against `negate`.
- **`verb`**: LIWC 16.58% vs spaCy `VERB` 16.67% on one document — nearly identical means, yet
  r = 0.200. `VERB + AUX` gives 21.35%, overshooting. The category boundary genuinely differs.
- **`function` (−7.01 pp) and `det` (−7.58 pp)**: spaCy tags possessives (`our`, `your`) as `PRON`,
  LIWC counts them under `det`. The proposal's `FUNCTION_POS` set is a guess at a closed list that
  LIWC defines by enumeration.

## 4. End to end: r = 0.946, and the shortfall is the counting, not the formula

| Quantity | Value |
|---|---|
| r(CDI from spaCy counts, CDI from LIWC counts) | **0.946** |
| Spearman ρ on document ranking | **0.937** |
| Bias | **−2.10** CDI points |
| MAE | 2.51 |
| Residual SD | 2.25 — **so the offset is not constant** |
| MAE after removing the mean offset | 1.65 (calibration recovers only ~a third) |

Feed the formula LIWC's counts and it reproduces `Analytic` at r = 0.9993. Feed it spaCy's counts
and it drops to **0.946**. The whole loss is in category membership. **The formula was never the
hard part; the dictionary is** — which is the same conclusion as
[`11-dictionary-gap-measured.md`](11-dictionary-gap-measured.md), arrived at from the opposite
direction.

For **within-corpus** comparison (brand A vs brand B, or drift over time) a constant bias cancels
and ρ = 0.937 is serviceable. For **absolute** claims against LIWC's published register anchors it
does not cancel, and the residual SD of 2.25 means no single offset fixes it.

## 5. Romanian: the multilingual claim fails, and this is the strongest result here

The proposal says "you can apply the exact same pipeline structure to Romanian". We have the same 12
documents in both languages, which makes this a controlled test — a style measure should return
approximately the same value for a faithful translation.

| Variable | EN mean | RO mean | RO/EN | r(EN, RO) |
|---|---|---|---|---|
| `WPS` | 15.41 | 14.68 | 0.95 | **0.979** |
| `article` | 6.75 | 3.06 | **0.45** | 0.745 |
| `adverb` | 3.41 | 7.53 | **2.21** | 0.524 |
| `negate` | 4.06 | 6.30 | 1.55 | 0.805 |
| `ppron` | 9.63 | 6.73 | 0.70 | 0.734 |
| `auxverb` | 7.03 | 4.34 | 0.62 | **−0.296** |
| `prep` | 12.79 | 13.41 | 1.05 | **−0.024** |
| `function` | 57.68 | 43.80 | 0.76 | 0.199 |
| `ipron` | 6.99 | 4.26 | 0.61 | 0.177 |
| **CDI** | **12.65** | **12.33** | 0.97 | **0.726** |

**`WPS` transfers at r = 0.979.** The translations are faithful and sentence-aligned — so the
disagreement everywhere else is the *instrument's*, not the translator's. Against that control,
`prep` at −0.024 and `auxverb` at **−0.296** are the story: on the same content, in a language where
sentence structure survived nearly intact, two of the CDI's eight inputs carry **no** signal across
the pair and one is **negatively** related.

Mechanisms are structural, not fixable by a better tagger:

- Romanian marks the definite article as an **enclitic suffix** (`casa` = "the house"), so it is not
  a token at all. The article rate more than halves. `article` is a **positive** CDI term.
- Romanian is **null-subject** — subject pronouns are dropped and carried by verb inflection.
  `ppron` falls to 0.70×. `ppron` is a **negative** CDI term.
- Adverb rate **doubles** (2.21×), and `adverb` is a negative term.

The CDI's arithmetic assumes those eight rates mean in language B what they mean in language A. They
do not. Aggregate CDI agreement of r = 0.726 on *identical content* is a failure, not a pass.

**Confound, stated honestly:** the English file is LIWC-22 and the Romanian is LIWC2015, so
instrument version is not held constant. That weakens the exact coefficients. It does not touch the
enclitic-article or null-subject arguments, which are properties of Romanian grammar, and a version
change does not plausibly invert `auxverb` to −0.296.

## 6. The length problem this data walks straight into

These documents are **187–216 words**. Every gate in `nreq_table.md` is above that; the CDI needs 654.

| Corpus size | CDI 95% CI (multinomial, K = 1.26, at this corpus's composition) |
|---|---|
| **199 words (what we have)** | **± 12.79** |
| 654 words (the gate) | ± 7.06 |
| 2,000 words | ± 4.04 |

The 12 documents span **21.05** CDI points end to end, and 6 of the 11 adjacent gaps are under 1.6
points. At ±12.79, **only the extremes of this set are separable**; most pairwise comparisons are
not. The instrument would correctly refuse all 12 of these documents individually. Pooled, the 12
give ~2,384 words — above the gate, and enough to characterise the *brand*.

**This is the honest use of a corpus like this: one voiceprint for NUVI, not twelve caption scores.**

---

## 7. Verdict

| Claim | Verdict |
|---|---|
| `Analytic` reconstructible from open sources | **CONFIRMED**, r = 0.9993, ρ = 1.000 per document |
| The proposal's `− Pronoun` variant is valid | **CONFIRMED**, algebraically equivalent |
| Tier 1 POS mappings are "100% native" | **OVERSTATED** — 8 of 26 broken, `prep` r = 0.113 |
| spaCy is "more accurate than LIWC" | **UNTESTABLE AS FRAMED** — differing from LIWC is not being wrong; there is no human-rated ground truth here, only agreement with LIWC |
| `Tone = posemo − negemo` | **WRONG** on scale; and needs the dictionary regardless |
| `Clout` from we/i plus power words | **UNSUPPORTED**, r(power, Clout) = 0.042 |
| Same pipeline works for Romanian | **REFUTED** — CDI r = 0.726 on identical content while `WPS` r = 0.979 |
| Multilingual via `ro_core_news_sm` | Parses fine; the **index does not transfer**. Needs per-language revalidation, which needs per-language human ratings we do not have |

**The proposal is directionally right and wrong about why.** It is right that the licensed software
is replaceable. It is wrong that POS tagging replaces the dictionary: the mappings that survive are
the ones where it supplied a hand-written word list, and the closed-class/open-class boundary — not
Tier 1/2/3 — predicts which those are.

Nothing here changes the shipping design. It **adds** the best per-document validation of the
formality axis we have, and it **retires** the multilingual option that was never in the plan.

---

# Part II — With the source texts in hand

Valentin supplied `nuvi_en_all.csv` and `nuvi_ro_all.csv` (12 rows each: `filename`, `text`).
This closes the biggest weakness in Part I: the version confound.

## 8. Integrity check

All **24 of 24** texts in the CSVs are **byte-identical** to the files LIWC scored in
`liwc_input{,_ro}/`. So the spaCy scoring in Part I ran on exactly LIWC's input, and the EN/RO
pairs are index-aligned translations — confirmed by reading the text, not inferred from `WPS`.

## 9. Same instrument, both languages — the confound is gone and the refutation is stronger

`research/cross_lingual.py` runs identical code over both languages (`en_core_web_sm` /
`ro_core_news_sm`) using Universal Dependencies tags, so category definitions are identical by
construction and LIWC is out of the loop entirely.

| Variable | EN mean | RO mean | RO/EN | r(EN,RO) |
|---|---|---|---|---|
| `negate` | 4.39 | 4.93 | 1.12 | **0.951** |
| `WPS` | 15.44 | 15.46 | 1.00 | **0.915** |
| `pron` | 15.27 | 9.89 | 0.65 | 0.745 |
| `conj` | 6.81 | 5.65 | 0.83 | 0.676 |
| `adverb` | 3.97 | 7.72 | **1.95** | 0.647 |
| `auxverb` | 6.05 | 10.67 | **1.76** | 0.520 |
| `prep` | 9.87 | 13.82 | 1.40 | **−0.377** |
| `article` (tokens) | 6.66 | **0.26** | **0.04** | **−0.685** |

**The formality index across languages, instrument held constant:**

| | EN mean | RO mean | r | ρ |
|---|---|---|---|---|
| CDI, article = tokens | 10.03 | 5.22 | **0.255** | 0.252 |
| CDI, article + enclitic marking | 10.03 | 11.32 | **0.386** | 0.448 |

**Removing the confound made the cross-language agreement worse, not better** — r falls from 0.726
(mixed LIWC versions) to **0.255**. The version difference was partly *masking* the language
problem. Refutation stands and strengthens.

Two further independent failures:

- **The dynamic range halves.** EN CDI spans −1.6 to 22.2 (23.8 points); RO spans −1.5 to 8.6
  (10.1 points). Even a perfectly calibrated offset would leave less than half the discriminating
  power in Romanian.
- **`auxverb` flips direction between instruments.** LIWC put Romanian at 0.62× English; spaCy puts
  it at 1.76×. Two instruments disagree on the *sign* of the difference, which means neither is
  measuring a stable cross-language construct — exactly what you would expect when Romanian forms
  the analytic perfect with `a avea`/`a fi` and the tokenizers disagree about what that is.

### The enclitic mechanism, now measured rather than argued

| | article tokens | nouns marked `Definite=Def` |
|---|---|---|
| **EN** | 6.66% | 0.00% |
| **RO** | **0.26%** | **6.10%** |

Romanian's article rate measured as *tokens* is **26× lower** than English. Add the enclitic marking
back and it becomes **6.35% versus English's 6.66% — a ratio of 0.95.** The two languages use
definiteness at essentially the same rate; one marks it as a word and the other as a suffix, and
`article` is a positive CDI term. This is the cleanest demonstration in the project that
**function-word rates are not a language-independent construct.**

## 10. The pooled corpus clears the gate, and the instrument agrees with LIWC on it

Pooling the 12 English documents gives **2,389 words** — above the 654-word formality gate and above
narrativity's 1,877. `prototype/voiceprint.py` on the pooled corpus:

    formality (CDI)   12.25  [ 8.59, 15.91]   nearest register: Facebook (12.4)
    we 4.77   you 4.31   i 0.00
    passive 15.33   imperative 1.90   modal 0.75   verbless 5.06

Against LIWC's own numbers pooled the same way (count-weighted, not mean-of-ratios):

| | spaCy | LIWC-22 | difference |
|---|---|---|---|
| CDI | **12.25** | **12.63** | **−0.38** — well inside the ±3.66 interval |
| `we` | 4.77 | 4.78 | −0.01 |
| `you` | 4.31 | 4.32 | −0.01 |
| `i` | 0.00 | 0.00 | 0.00 |

**At corpus level the free instrument reproduces licensed LIWC to within 0.4 CDI points**, while the
per-document bias in §4 was −2.10. The reason is structural: pooling depends only on the *level* of
each rate, and per-document correlation depends on its *variation*. Our mappings are well calibrated
in level and poorly calibrated in variation — and the tool's length gate already refuses per-document
scoring, so the design happens to protect the case where the mapping is weakest.

Sanity check worth noting: given 15 register anchors, the instrument placed Instagram caption copy
nearest **Facebook**. That is the correct neighbour, and nobody told it the genre. n = 1 corpus, so
it is encouragement, not validation.

## 11. A defect in our own tool, found by this exercise

Testing preposition definitions against LIWC ground truth, n = 12:

| Definition | bias | MAE | r |
|---|---|---|---|
| Proposal: `pos_ == 'ADP'` | −3.13 | 3.13 | 0.113 |
| **`voiceprint.py` today: `tag_ == 'IN' or dep_ == 'prep'`** | **−0.93** | **1.66** | **0.095** |
| `ADP + PART` | +1.94 | 1.94 | 0.911 |
| `ADP + infinitival to` | −0.83 | 0.83 | 0.805 |
| **`ADP + PART` minus negations** | **−0.75** | **0.78** | **0.843** |

Our current definition is good on level and **no better than the proposal on variation** (r = 0.095
vs 0.113). `ADP + PART` minus negations dominates both: **MAE 4× better than the proposal and 2×
better than ours, with r = 0.843.** The negation exclusion matters because spaCy tags `not` as `PART`,
which would otherwise double-count against the `negate` term.

**Recommendation:** change `voiceprint.py:217` to `ADP + PART` excluding negations. It affects the
CDI's level by under 0.2 pp but materially improves between-document sensitivity, which is what any
future brand-vs-brand comparison depends on. **Not yet applied** — it changes every number the tool
has produced, so it needs Valentin's go-ahead and a re-run of the regression tests.

---

# Part III — The English corpus, read properly

`research/nuvi_english.py`. Pooled NUVI English: **2,389 words**, CDI **12.80 [9.14, 16.45]**.

## 12. THE NULL TEST PASSES — first empirical validation of K = 1.26

`SOLO_PATH.md` Study C and `THE_TOOL.md` §6 both say this must run before anything else: random
halves of one corpus must not show differences. Until now there was no real corpus to run it on.

All **462** balanced 6/6 splits of the 12 documents (~1,190 words per half, above the 654 gate):

| | |
|---|---|
| Splits tested | **462** |
| Halves declared different at 95% | **32 (6.9%)** |
| Expected under the null | ~5% |
| \|CDI difference\| between halves | median **2.82**, mean 3.24, max 10.67 |

**6.9% against a 5% nominal rate. The instrument does not manufacture differences within one brand
corpus, and the K = 1.26 overdispersion factor — derived from LIWC's Yelp corpus — holds on an
independent corpus in a different register.** The splits are not independent, so this is not a clean
binomial test, but a noise generator would have shown 30–60%, not 6.9%.

The median between-half difference of **2.82 CDI points is the practical noise floor**: differences
smaller than that within a brand of this size are not interpretable, whatever the interval says.

## 13. Where NUVI actually sits

| register | CDI | vs NUVI |
|---|---|---|
| NYT | 31.07 | more formal |
| Applications | 26.20 | more formal |
| Emails (Enron) | 25.01 | more formal |
| Speeches | 24.75 | more formal |
| Short Stories | 17.43 | more formal |
| TAT | 15.77 | *indistinguishable* |
| Novels | 15.72 | *indistinguishable* |
| **Facebook** | **12.41** | *indistinguishable — nearest anchor* |
| Yelp | 11.24 | *indistinguishable* |
| Tweets | 10.78 | *indistinguishable* |
| Blogs | 8.75 | less formal |
| Reddit | 7.91 | less formal |
| Movies | −0.45 | less formal |
| SOC | −2.65 | less formal |
| Conversations | −5.67 | less formal |

**Separable from 10 of 15 registers; indistinguishable from 5.** The defensible claim is a band, not
a point: NUVI's English copy sits in the **social-media / narrative-prose** range — clearly less
formal than journalism, applications, corporate email and political speech; clearly more formal than
blogs, Reddit, film dialogue and unedited speech.

That the nearest of fifteen anchors is **Facebook** for Instagram caption copy is a sanity check
passed with no genre information supplied. Caveat unchanged: **no anchor is marketing copy**, so this
locates the register, it does not say whether the copy is good.

## 14. The stance and address profile

| | value | reading |
|---|---|---|
| `we` | 4.77 [3.69, 5.85] | brand-side address |
| `you` | 4.31 [3.29, 5.34] | customer-side address |
| `i` | **0.00** | **institutional voice — no individual persona anywhere** |
| `passive` | 15.33 [8.07, 22.60] | moderate |
| `imperative` | 1.90 [0.00, 4.58] | **very low for marketing** |
| `modal` | 0.75 [0.32, 1.19] | **low — few hedges, declarative** |
| `question` | 1.27 [0.00, 3.46] | rare |
| `verbless` | 5.06 [0.76, 9.37] | few headline fragments |
| `expressiveness` | 0.71 [0.29, 1.14] | **near zero** |
| `narrativity` | 4.65 [3.58, 5.71] | past-tense storytelling present |
| `adjective density` | 7.91 [6.55, 9.28] | — |

Four observations that survive their own intervals:

1. **`we` and `you` overlap heavily (4.77 vs 4.31).** The honest statement is *balanced* address —
   not "customer-centric", which the data does not support.
2. **`i` is exactly 0.00 across 2,389 words.** Purely institutional. Also why a `Clout`-style measure
   is structurally crippled on this register (§2).
3. **Almost no imperative (1.90%).** Against the direct-retail exemplar in `voiceprint.py --test`
   (65.71%), this copy barely instructs the reader. It narrates. No published marketing anchor exists
   to say whether that is unusual for the category — that gap is unchanged.
4. **Zero exclamation marks in 2,389 words** (LIWC `Exclam` = 0.00 in all 12 documents, confirmed
   independently). Combined with `modal` 0.75%, the register is declarative and unemphatic — it
   asserts rather than exclaims or hedges. This is the kind of hard, checkable fact **Layer 1** gates
   on, and it needs no statistics at all.

## 15. What still cannot be said about these 12 documents

| doc | CDI | 95% interval |
|---|---|---|
| 12 | 0.70 | [−11.81, 13.20] |
| 07 | 3.82 | [−8.37, 16.01] |
| … | … | … |
| 06 | 19.84 | [7.95, 31.73] |
| 11 | 24.15 | [11.32, 36.97] |

Observed spread **23.45 CDI points** — which looks like a lot until the intervals are applied.
Typical single-document interval is **±12.72**, and **only 3 of 66 document pairs (5%) are
separable.** Even the extremes (doc 12 at 0.70, doc 11 at 24.15) barely clear it.

**So: the 12 captions cannot be ranked, and no individual caption can be scored.** The corpus can.
That is the design working as intended, on real data, for the first time.

## 16. And the English-vs-Romanian question stays closed

The instrument cannot say which language version is better written, or even whether they match in
voice. Part II is exactly that refutation: on identical content the cross-language CDI agreement is
r = 0.255, and Romanian's dynamic range is under half English's. **Two numbers from two languages are
not comparable, and the tool should refuse the comparison rather than print it.**

---

# Part IV — Can we reproduce LIWC's full output? Measured: no, and not close

`research/full_coverage.py` implements every LIWC-22 variable computable without the dictionary
and scores the same 12 texts. `research/coverage_information.py` then asks what the shortfall
costs in information rather than in columns.

Two independent criteria per variable, both required:

- **ACCURACY** — pooled bias ≤ 0.5 pp against LIWC on the same text, and across-document r > 0.8.
- **PRECISION** — the 2,389-word corpus meets the variable's gate in `nreq_table.md`.

## 17. The coverage ledger at 2,389 words

| | count | variables |
|---|---|---|
| **USABLE** (accurate **and** long enough) | **13** | `BigWords` `ppron` `i` `you` `shehe` `number` `AllPunc` `Period` `Comma` `QMark` `Exclam` `Apostro` `OtherP` |
| Accurate, corpus too short | 7 | `we` `they` `article` `prep` `negate` `adj` `Emoji` |
| Long enough, inaccurate | 5 | `function` `pronoun` `verb` `focuspast` `focuspresent` |
| Fails both | 6 | `ipron` `det` `auxverb` `adverb` `conj` `focusfuture` |
| **Not implementable — needs the dictionary** | **81** | all affect, cognition, social, drives, perception, topic and `Dic`/`Linguistic` |
| Not implementable — vendor's undisclosed transform | 4 | `Analytic` `Clout` `Authentic` `Tone` |

**13 of 118 (11%) reproduced usably. Ceiling with unlimited text: about 20 (17%).** Everything else
is blocked by the dictionary (81), the vendor's percentile transform (4), or a category boundary
spaCy's tags do not share (11).

### Two tokenization conventions discovered, both exact

- **LIWC-22 does not count the em-dash as punctuation.** Excluding it moves `OtherP` from 1.67% to
  **1.05%** against LIWC's **1.05%**, and fixes `AllPunc` at the same time. Both then agree to 0.00 pp.
  This is a convention, not a correctness question, and it is now recorded in the code.
- **LIWC classes demonstratives and quantifiers as impersonal pronouns even in determiner position.**
  Adding them cut the `ipron` bias from −0.98 to −0.27 pp (r still only 0.748).

### The irreducible failures, and why

`det` (bias −7.36 pp) and `function` (−5.85 pp) are the largest. LIWC's `det` covers 382 tokens here;
spaCy's `DET` finds 206, and adding all 54 possessive determiners still leaves 122 unaccounted.
Those are quantifiers LIWC enumerates in a list we do not have. **`det` and `function` are
dictionary-defined categories wearing grammatical names.**

`verb` and `focuspresent` are the instructive pair: `verb` reaches bias −0.66 pp but **r = 0.203**,
and `focuspresent` bias +1.41 pp with **r = −0.036**. Good level, no covariation — the categories
overlap on average and disagree case by case. No POS mapping fixes that.

## 18. The information cost — and a correction to a project claim

"13 of 118" counts columns. LIWC's variables are heavily redundant (effective dimensionality of the
117-variable norm matrix measured here as **6.39**, consistent with the 6.75 in `00d`). So the fair
question is whether our subset preserves the structure that distinguishes registers.

Method: standardise the 15 register means per variable, compute the 105 inter-register distances from
each subset, correlate against the distances from all 117.

| subset | vars | r vs full |
|---|---|---|
| **our usable-now subset** | **14** | **0.629** |
| our subset with a longer corpus | 20 | 0.705 |
| random 14 dictionary-only variables | 14 | **0.719** (median of 4,000 draws) |
| random 14 dictionary-free variables | 14 | 0.773 |
| random 14 of anything | 14 | 0.761 |

**Our reproducible subset beats only 15% of random 14-variable draws from the dictionary categories
we cannot compute.** That is an adverse result and it needs saying plainly.

**This corrects how the project has been framing `11-dictionary-gap-measured.md`.** That note found
dictionary-free variables carry higher median register η² (0.411 vs 0.220), and per-variable that
still holds here — our usable set's median coefficient of variation across registers is **0.589**
versus **0.465** for the 81 dictionary variables. But "dictionary-free" was 34 variables; **our
*usable* set is 14**, because accuracy and length knock out the other 20 — `function`, `det`,
`auxverb`, `conj`, `adverb`, `verb`, `ipron`, the tense trio. The surviving 14 are individually
high-signal and collectively poorly spread.

Dimensionally the subset is not bad — it spans **4.09** of the 6.39 effective dimensions, 2.92 per
ten variables against the full set's 0.55. It is efficient per column and still misses whatever
dominates register distance, which the dictionary carries.

**The selection mechanism is the length gate.** Median gate for the seven punctuation variables is
**550 words**; for everything else it is **5,892** — a **10.7×** difference. The variables we can
afford at brand-corpus sizes are the ones that are frequent, and half our usable set is punctuation.
Availability and independence are in tension, and the gate decides.

## 19. So what is the honest answer to "can we do the same analysis?"

**No.** Not 118 variables, not 34, not the affect and cognition categories that are most of what
people actually want from LIWC. What we can do:

1. **13 variables reproduced to within 0.5 pp of licensed LIWC** on this corpus, several exactly.
2. **The formality axis**, which reconstructs `Analytic` at r = 0.9993 per document (§1) — this
   remains the strongest single result in the project.
3. **Stance and structure from the dependency parse** — passive, imperative, modal, verbless — which
   LIWC **cannot compute at all**. This is the only place we are ahead, and it is not in the 118.
4. **A validated null test** (Part III): 6.9% against 5% nominal.

The framing to retire: that our subset is "the high-signal half of LIWC". It is the **affordable**
half, it is dimensionally narrow, and at register discrimination it underperforms a random draw.
The tool's case rests on auditability, refusals, intervals and parse-based stance — not on coverage.
