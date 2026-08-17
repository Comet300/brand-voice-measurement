# Brand Voice Metric Specification

**Status:** research deliverable, pending Valentin's approval before implementation.
**Date:** 2026-07-30.
**Evidence base:** `research/` — 8 sourced reader notes, 5 adversarial verifications, 7
orchestrator-verified analyses with reproducible scripts, 1 working prototype.

This document defines every measurement the tool computes, what tier of claim each supports,
and what the tool refuses to measure. It is deliberately more restrictive than the LIWC variable
list, and every restriction is traceable to a verified finding.

---

## 1. Scope and epistemic contract

The tool measures **linguistic style in text**. It does not measure a brand's personality,
honesty, trustworthiness, confidence, or status, and it does not infer the psychology of anyone
who wrote the copy. Every output is tagged with one of three tiers, and the tier governs the
language the tool is permitted to use about it.

| Tier | What it is | Example claim | Permitted? |
|---|---|---|---|
| **OBSERVED** | A count or rate, with its interval. Arithmetic on the text. | "Second-person pronouns are 8.3% of words (95% CI 6.1–10.5)." | Always, when the length gate passes |
| **DESCRIBED** | A stylometric characterisation against a named reference. | "This copy is less formal than every register in the LIWC-22 norm table." | When a register-matched baseline exists and is named |
| **INFERRED** | A psychological or brand attribution. | "This brand sounds warm." | **Only** with local human-validation evidence, and always labelled |

The contract's teeth: an INFERRED claim with no validation study behind it does not ship. Not
caveated, not asterisked — absent. This is the single rule that separates this tool from a
dashboard that dresses up noise.

### Why the contract is this strict

Every verifier returned `PARTIALLY_TRUE` on the premise it was asked to attack, and each
returned the same shape of answer: the measurement is defensible as description and indefensible
as psychology. From `research/verify-construct-mapping.md`:

> A restricted subset of LIWC-style measurements — function-word, punctuation and structural
> categories, reported as rates with confidence intervals against a named, register-matched and
> category-matched reference corpus — supports defensible descriptive claims about a brand's
> text.

The instrument LIWC validated was aimed at individuals writing spontaneously about themselves
(`research/02-construct-validity.md`). Brand copy is ghostwritten, committee-edited, and
optimised. The psychological interpretations do not survive that move; the stylometric
descriptions do.

---

## 2. What the tool ships

### 2.1 Formality — the primary axis

The **categorical-dynamic index**, from Pennebaker, Chung, Frazee, Lavergne & Beaver (2014),
*When Small Words Foretell Academic Success*, PLOS ONE 9(12):e115844, **open access under
CC-BY**. Formula quoted verbatim from the article:

    CDI = 30 + article + preposition − personal pronoun − impersonal pronoun
              − auxiliary verb − conjunction − adverb − negation

All weights are unit weights; the constant 30 exists only to keep scores positive. Inputs are
percentages of total words.

**Tier: DESCRIBED.** Reported on its own raw scale, against register anchors, **never** named
`Analytic`.

Four independent lines of evidence converge on this axis, which is why it is first:

1. **The formula is published and open.** Verified verbatim from the live article
   (`research/00e-analytic-reconstruction.md`).
2. **It is the dominant axis of real linguistic variation.** PC1 of the published LIWC norm
   matrix explains 28.5% of variance and orders the fifteen registers exactly as formality
   predicts — Applications/Speeches/NYT at one pole, Conversations/stream-of-consciousness/movie
   dialogue at the other (`research/00d-effective-dimensionality.md`).
3. **It reproduces LIWC's own published `Analytic` almost perfectly at register level**:
   r = 0.9979, Spearman 0.9964, and a linear calibration on LIWC's fifteen published anchors
   predicts `Analytic` to within ±3 points. Document-level agreement is **untested**.
4. **It matches a dimension practitioners already name** — formal-versus-casual is one of the
   four Nielsen Norman Group tone-of-voice dimensions (`research/07-brand-voice-theory.md`).

And it is cheap: all eight inputs are high-base-rate function words, the most reliably estimable
things in the instrument (§4).

### 2.2 Stance and address — the syntactic axis

These come from spaCy's dependency parse and are things **no dictionary can compute**. They are
also what brand voice guidelines actually talk about: "use active voice", "be direct", "don't
hedge". Recipes empirically validated in `research/00b-empirical-tokenization-probe.md`.

| Metric | Extraction rule | Reliability | Tier |
|---|---|---|---|
| Passive rate | sentence contains `dep_ ∈ {nsubjpass, auxpass, agent}` | **Robust** — caught canonical, *get*-passive, adjectival and reduced-relative variants | OBSERVED |
| Imperative rate | ROOT is `tag_ == VB`, no nominal subject, **not** ending in `?`, **no** wh-word | Good, after the fix below | OBSERVED |
| Modal/hedging rate | `tag_ == MD` | **Robust** — trivially cheap | OBSERVED |
| Question rate | sentence ends in `?` | Trivial | OBSERVED |
| Verbless-fragment rate | sentence contains no `VERB`/`AUX` | Robust | OBSERVED |

**A defect found and fixed:** the naive imperative rule ("ROOT is base-form verb with no
subject") misclassifies `"Why wait?"` as imperative. The rule must exclude interrogatives and
wh-words. This is in the prototype.

**A denominator rule that matters:** marketing copy is full of verbless headlines (`Faster
checkout.` `Zero fees.`) which can be neither active nor passive. Passive rate must be computed
over **sentences containing a finite verb**, with the verbless fraction reported separately as
its own stylistic feature — it is genuinely informative about headline-driven copy.

### 2.3 Emphasis and orthography

Punctuation rates: `AllPunc`, `Period`, `Comma`, `QMark`, `Exclam`, `Apostro`, plus
long-word share and contraction rate. **Tier: OBSERVED.**

These matter disproportionately because they are **the only variables measurable on a single
page of copy** (§4). They also carry a real axis: PC3 of the norm matrix (13.4% of variance)
is expressive punctuation and affect against cognitive-connective density — which maps onto the
NN/g enthusiastic-versus-matter-of-fact dimension.

Note that punctuation must be **retained** through the pipeline, and `:)` must be treated as a
word while `.` is treated as punctuation — a distinction spaCy's `is_punct` does not make.

### 2.3b Lexicon-based metrics — added from the external dossier

Three metrics we had omitted, all with licence status verified as far as public pages allow.
See `research/12-dossier-reconciliation.md` §3.6.

| Metric | Source | Licence | Tier | Note |
|---|---|---|---|---|
| **Concreteness** | **MRC Psycholinguistic Database** (4,292 lemmas) as the shipping source; Brysbaert et al. (2013) ~40k lemmas is **blocked** | MRC: public/academic, unverified. Brysbaert: **no grant; Springer supplementary "available to authorized users", all rights held exclusively by the Psychonomic Society** | DESCRIBED | Plausibly the most business-relevant metric available: Packard & Berger (2021, *JCR* 47(5)) found concrete employee language raised satisfaction, purchase intention and *actual purchase*. **Brysbaert's own paper reports r = .92 with MRC** and says the two "provide very much the same information", so MRC is a near-equivalent substitute at 1/10th the coverage — measure the out-of-vocabulary rate on real brand copy to decide. **Report a threshold proportion or the distribution, not the mean: the ratings are bimodal by the authors' own analysis.** Note the construct is experience-based and effectively visual/haptic-weighted — it does *not* capture auditory concreteness (`deafening` scores 1.41). |
| **Valence** | LabMT (Dodds et al. 2011), 10,222 words | **CC BY 3.0** — clean | DESCRIBED | Attribution required |
| **Valence, short text** | VADER (Hutto & Gilbert 2014) | **MIT** — clean | DESCRIBED | Rule-based and **fully deterministic** — tuned for short text including emoji, punctuation and capitalisation, so it is the right choice for microcopy. Note this corrects a false dichotomy: "no probabilistic sentiment models" does not exclude VADER. |
| **Lexical diversity** | MATTR (Covington & McFall 2010); MTLD (McCarthy & Jarvis 2010) | permissive | OBSERVED | **MATTR at window 50** (Bestgen 2023 recommends 50 for comparability with prior work); **MTLD gated at ≥100 tokens** (Koizumi 2012); **never raw TTR**. Sourced: Zenker & Kyle (2021), *Assessing Writing* — MATTR "maintains a high degree of stability across all text lengths" while "simple TTR, Root TTR, and Log TTR were not stable for any text length." |

**Licence status, verified — `BRAND_VOICE_CAPABILITIES.md` §4.7 is authoritative:**

| Resource | Status | Use? |
|---|---|---|
| **LabMT** | CC BY 3.0 | **Yes**, attribution |
| **VADER** | MIT | **Yes** |
| **Warriner VAD** | **CC BY-NC-ND 3.0 — confirmed** on the archived Ghent page | **No.** NonCommercial *and* NoDerivatives |
| **Brysbaert concreteness** | **No grant; "available to authorized users", all rights held exclusively by the Psychonomic Society** | **Blocked.** Use MRC instead (r = .92 per Brysbaert's own paper) |
| **AFINN** | **ODbL v1.0** — not Apache-2.0, which covers only the Python wrapper code | Yes, but copyleft |
| **SentiWordNet** | **CC BY-SA 4.0**, commercial explicitly allowed | Yes — but **ShareAlike propagates to any per-word table we ship.** Decide deliberately |
| **Bing Liu** | Permission-based with attribution, **no upstream CC grant** | Grey |
| **NRC EmoLex/VAD** | Research-free; **commercial licence available for a "nominal one-time fee"** via the NRC virtual store | **Viable** — cheap and actually available |
| eMFD, Moral Foundations Dictionary, Kuperman AoA, General Inquirer, MPQA, WordNet | No retrievable grant | Avoid or seek permission |

**The unambiguously safe core:** **LabMT + VADER + our own function-word lists.** AFINN and
SentiWordNet are usable but drag copyleft/ShareAlike onto derived artifacts, so they are a deliberate
choice rather than a default. "Free for research" is not "free for a paid product."

### 2.3c Language Style Matching — formula obtained, now implementable

From Ireland & Pennebaker (2010), "Language style matching in writing", *JPSP* 99(3):549–571,
doi:10.1037/a0020386, quoted verbatim:

    LSM_category = 1 − (|cat1 − cat2|) / (cat1 + cat2 + .0001)

where `cat1` and `cat2` are the category's percentage in each of the two texts, and ".0001 is added in
order to prevent empty sets." **The composite LSM is the mean of the per-category scores**, over
**nine non-overlapping function-word categories**: personal pronouns, impersonal pronouns, articles,
prepositions, auxiliary verbs, high-frequency adverbs, conjunctions, negations, quantifiers.
Reported psychometrics: Cronbach's α = .75, validated on 1,744 college students.

**Why this matters:** LSM is the most natural formalisation of the product's core question — "does
this copy sound like our brand?" — and **all nine inputs are categories we already compute.** It is
directly implementable with no new lexicon and no licensing exposure.

**Tier: OBSERVED, not a verdict.** No published distribution of real-text LSM scores was found, so we
can compute the number but cannot yet say what difference is meaningful or whether scores compress
near the ceiling. Until calibrated against our own reference corpus, report it as a similarity
measurement, never as an on-brand/off-brand judgment. Obtaining that calibration distribution is an
open research item.

### 2.4 Person and address

First-person singular, first-person plural, second-person, third-person pronoun rates, and
article rates split definite/indefinite (a split spaCy can make and LIWC cannot).

**Tier: OBSERVED as rates.** Reported as rates only — never relabelled as warmth, status,
communality, or confidence. `research/02-construct-validity.md` establishes that those
interpretations were validated on individuals describing themselves and do not transfer.

---

## 3. What the tool refuses, and why

Each refusal is a verified finding, not caution.

### 3.1 `Clout` — refused entirely, not renamed

- **No published formula.** Kacewicz et al. 2014 is paywalled; the verifier states plainly:
  *"I COULD NOT VERIFY WHETHER THIS PAPER PUBLISHES A CLOUT FORMULA. Anyone claiming to know the
  Clout formula from this citation without institutional access is guessing."*
- **The construct fails face validity on the vendor's own data.** In LIWC's published norms,
  `Clout` ranks **movie dialogue (77.73) and invented TAT stories (77.38) above U.S.
  Congressional speeches (55.10)** on "social status, confidence, leadership". A measure that
  says fiction outranks Congress on leadership cannot be sold as a leadership measure.
- **A circulating GitHub reimplementation uses invented coefficients** (0.25, 0.5, plus logistic
  squashing) that appear in no published source. It will look authoritative. Do not use it.

### 3.2 `Authentic` — refused entirely

- **It is tautological on brand copy.** The vendor now defines low `Authentic` as
  "prepared/pre-written speeches and socially cautious text" — which *is* the definition of
  marketing copy. No normalisation rescues a measure whose floor is the inclusion criterion.
- **Its lineage is a deception classifier.** Newman et al. 2003, "Lying Words". Its published
  coefficients reproduce official `Authentic` at only **r ≈ 0.22**, and its largest term
  ("exclusive words", β = .419) refers to a category LIWC **retired in 2015**.
- Presenting any brand-facing honesty or trust score would misrepresent the instrument.

### 3.3 `Tone` — refused as a named variable

`Tone` has the **lowest** old/new correlation of the four summary variables (r = 0.84, LIWC-22
manual Table 4) because the underlying dictionaries were reconceptualised from emotion to
sentiment. A two-term `tone_pos − tone_neg` index is publishable under our own name if wanted,
but it requires affect dictionaries we do not have (§3.5), so it is **not in v1**.

### 3.3b The Heylighen & Dewaele F-score — refused as a second dimension

An external dossier recommends the F-score `50 × ((n_f − n_c)/N + 1)` alongside the CDI. I measured
whether it adds information, on the 15 published register corpora:

**Pearson r = 0.984, Spearman ρ = 0.950 with the CDI.**

They measure the same formality axis. Shipping both as distinct "dimensions" would double-count one
construct — and that is exactly the error the dossier itself identifies in the design it critiques
(two indices that are "mechanically near-mirror-images — two numbers carrying roughly one number's
information"). It would also reintroduce a POS-tagger dependency, since the F-score needs NOUN and
INTERJECTION counts, for a metric that is 98% redundant.

**And it barely works against real human ratings — a second, independent reason to refuse it.**
Pavlick & Tetreault's Table 6 benchmarks it directly: Spearman ρ with human formality judgments of
**0.16 (Answers), 0.35 (Blogs), 0.21 (Email), 0.27 (News)** — the weakest baseline in their table apart
from language-model perplexity, and **beaten by plain sentence length in every genre** (0.23–0.53) and
by Flesch-Kincaid by a wide margin. See `research/16-pavlick-extracted.md` §3.

**Dropped entirely**, not even retained as a convergent-validity check. A metric that correlates
0.984 with the CDI while performing three times worse against humans adds nothing.

**Also note the inter-annotator ceiling** (their Table 3): ICC is 0.79 Answers, 0.83 Email, 0.58 Blogs,
and only **0.39 on News** — the register closest to formal brand copy is the one humans agree on least.
Our validation target must respect that ceiling rather than treating a modest correlation as failure.

### 3.4 Brand personality scores — refused

No published crosswalk exists from linguistic features to Aaker's brand personality dimensions
that would survive the transfer. `research/07-brand-voice-theory.md`: *"There is no published,
validated instrument that measures brand voice from text."* Anything of this shape is INFERRED
with no validation, so it does not ship.

### 3.5 Content and topic categories — refused in v1

The topic/style verification produced an explicit partition. Content categories track **what a
brand sells**, not how it speaks: in LIWC's own norms `food` runs 6.07× its grand mean in
restaurant reviews and `politic` 6.38× in Congressional speeches. A skincare brand and a bank
differ on body/health words because of their business, not their voice.

**And the leading open substitute fails measurably.** I installed Empath and ran it on brand
copy (`research/00f-empath-fails-on-brand-copy.md`):

| Copy | Empath output |
|---|---|
| "...teams **ship** world-class experiences" | `beach`, `sailing`, `ocean`, `vehicle` |
| "**Scale** your business with our secure **cloud** infrastructure" | `business`, **`weather`** |
| "We believe great **design** should be accessible" | `art`, `divine`, **`deception`** |

Empath has no part-of-speech or word-sense disambiguation, and marketing English is unusually
dense in business verbs with concrete alternate senses (ship, launch, drive, scale, deliver,
convert, funnel, channel). It is also **nine years unmaintained** (last release 2016, last
commit 2017) and its PyPI metadata declares license `UNKNOWN`.

If content measurement is wanted later, it must be **POS-aware** — require a part-of-speech
match so `ship/VERB` cannot fire a nautical category. That is a real capability spaCy provides
and a dictionary cannot.

---

## 4. Minimum text requirements — enforced in code, not documented in prose

Computed from LIWC's published base rates; full derivation in
`research/00c-minimum-corpus-arithmetic.md`, empirically calibrated in
`research/verify-min-text.md`.

A category rate estimated from N words has binomial standard error
`SE = 100·sqrt(p(1−p)/N)`, multiplied by a calibration factor **K = 1.26**. That factor is not
assumed — it is measured from a natural experiment inside LIWC's own data: the Yelp corpus is
1,000 reviews restricted to exactly 100 words, which holds length constant and gives the directly
observed standard deviation across independent marketing-length texts. Median observed/binomial
ratio over 110 variables: **1.26** (p10 1.05, p90 1.62).

Defining the signal scale as the SD of the fifteen published register means, and requiring
`K · SE ≤ signal/3`, the cumulative count of usable variables is:

| Brand corpus | Variables usable (of 111) |
|---|---|
| 300 words (one landing page) | **0** |
| 500 words | 3 |
| 1,000 words | 12 |
| 1,500 words | 24 |
| 2,500 words | 35 |
| 5,000 words | 57 |
| 10,000 words | 71 |
| 25,000 words | 93 |
| 50,000 words | 106 |

**Nothing at all clears the bar on a single landing page.** The cheapest variable is `AllPunc`
at 336 words, then `Exclam` at 427 and `OtherP` at 479. The three lowest-signal variables
(`lack`, `memory`, `fulfill`) need >50,000 words and are unmeasurable for brand work at any
realistic scale.

**The authoritative per-variable table is `research/nreq_table.md`**, regenerable via
`research/nreq.py`. The tool reads its gates from that table, one threshold per variable — not
from the coarse tiers below, which exist only for orientation. Earlier notes
(`research/00c-minimum-corpus-arithmetic.md`) printed *uncalibrated* figures (2 at 300 words, 35
at 1,500); those are superseded by this table.

### The gates

| Corpus size | What the tool reports |
|---|---|
| < 336 words | **Nothing.** Explicit refusal with the shortfall stated. At a 5-word tagline the value lattice is 20 percentage points wide — a representability failure, not merely imprecision. |
| 336–1,000 words | Punctuation and emphasis only (3 variables by 500 words, 12 by 1,000) |
| 1,000–5,000 words | Add formality (CDI) and high-base-rate function words |
| ≥ 5,000 words **and ≥ 25 documents** | Full single-brand profile (57 variables) |
| **≥ 25,000 words per brand** | **Required floor for between-brand comparison** (93 variables) |

**Between-brand comparison is a stricter operation than profiling and has its own floor.**
Describing one brand needs the variable's own `N_req`; *comparing* two needs enough text that
the interval on the *difference* is smaller than the difference — roughly 4× the single-brand
requirement, since two intervals compound. `research/verify-min-text.md` §11 sets this at
~25,000 words per brand and explicitly forbids comparison below it. The prototype demonstrates
the failure mode concretely: at ~110 words per voice, two clearly different formal voices are
**statistically indistinguishable** on formality (difference 0.38, 95% CI ±18.46).

### Channel is part of the unit of analysis

Corpus pooling must be **within channel**. Register accounts for up to η² = 0.636 of variance in
some variables (`research/verify-topic-confound.md` §4) — larger than any sampling effect
considered here. A brand's tweets, product pages, legal terms, and support articles are different
registers, and pooling them produces a profile of the *channel mix* rather than the voice. The
unit of analysis is **brand × channel**, and comparisons must hold channel fixed.

The document count is a separate requirement, not a formality. Between-document heterogeneity
does **not** shrink when a corpus is pooled: `SE(brand mean) = s_doc/√(documents)`, not
`sqrt(p(1−p)/N_total)`. Pooling one long page buys far less than twenty-five short ones of the
same total length. **Corpus breadth is a first-class input.**

Below the gate the return type must be an explicit insufficient-data value, not a number with a
footnote. A caveat a rendering layer can drop is not a safeguard.

---

## 5. Scoring

### 5.1 Baselines are the load-bearing choice

An absolute rate is close to meaningless. From `research/08-stats-and-scoring.md`: **baseline
register choice moves the typical variable by a median of 2.82 z with the text held constant.**
The baseline choice dominates any real brand difference.

Two baselines, used for different purposes:

1. **Register anchors from LIWC's published norm table** — 117 variables × 15 registers, means
   and SDs, downloaded openly with no licence gate (`research/00-orchestrator-verified.md` §1,
   `norms/liwc22_norms.csv`). Use these for **interpretable placement**: "more formal than New
   York Times articles". They are *anchors*, not a reference distribution.
2. **A corpus we build ourselves** — competitor set, category set, or the brand's own history.
   This is the **primary** baseline, because **no LIWC corpus is marketing copy**. All fifteen
   are individual self-expression, fiction, journalism, or political speech
   (`research/00-orchestrator-verified.md` §2). Standardising brand copy against them and calling
   it "compared to normal language" would be systematically misleading.

### 5.2 Statistics

- Percentages are bounded, right-skewed, zero-inflated and **compositional**. Raw means, Pearson
  correlation and t-tests are inappropriate. Use medians, bootstrap (BCa) intervals, and rank
  statistics.
- Report an interval on every score and on every **difference**. If intervals overlap, the tool
  must say the brands are indistinguishable on that variable — for small corpora that is the
  honest and most common answer.
- **Multiple comparisons cannot assume independence.** The 116 variables have an effective
  dimensionality of **6.75** (participation ratio; `research/00d-effective-dimensionality.md`).
  Bonferroni over 116 is far too conservative, no correction far too permissive. **Correct within the
  category hierarchy using Meijer & Goeman's DAG method** (doi:10.1002/bimj.201300253) — our hypothesis
  structure is a directed acyclic graph, not the tree that Yekutieli's hierarchical FDR assumes.
  **Do not correct "in the reduced factor space":** fitting a factor solution on our feature set would
  need >500 documents of ≥2,558 words per register (~1.28M words, a 51× shortfall against our budget),
  because a set curated for non-redundancy has low communalities — MacCallum et al.'s worst quadrant.
  See `research/22-what-to-add-measured.md` §5.3.
- **Never rank brands on a single composite.** Comparisons are per-feature, within a
  register-matched and category-matched reference.
- Gate presentation on reliability: a category with a low KR-20 (`wellness` is 0.57 in the
  LIWC-22 manual's Table 2) must not be rendered with the same visual confidence as one at 0.98.
  **With a mandatory carve-out for closed-class categories:** the manual states plainly that
  Cronbach's α "tends to sorely underestimate reliability in language categories due to the
  highly variable base rates of word usage", and function-word categories score low by
  construction — `article` has α = 0.12 and KR-20 = 0.61, `det` has α = −0.19. A naive
  reliability gate would suppress `article`, which is a **CDI input**. Closed-class rate
  variables are exempt: their reliability is definitional, not psychometric. Apply the gate only
  to hand-built content categories — which v1 does not ship anyway (§3.5).

---

## 6. Validation protocol

The tool is unvalidated until these pass. All are designed to be **capable of failing**.

| Study | Method | Pass threshold | Can it fail? |
|---|---|---|---|
| **Null test** | Split one brand-channel corpus into two random halves; compare them | **Zero** features flagged as differing, under a declared FDR correction | Yes — and it is the most likely to fail |
| **Convergent validity — public corpus** | Correlate the CDI against **Pavlick & Tetreault (2016)** sentence-level human formality ratings (mean of 5 judges, −3..+3, four genres; paper is **CC BY 4.0**, printed on page 1 — the dataset-redistribution licence is separately unresolved, so use internally and do not redistribute) | **Per-genre, benchmarked against their Table 6.** Their supervised classifier — with parse features, word2vec, POS, punctuation and readability — reaches ρ = 0.70 (Answers), 0.66 (Blogs), 0.75 (Email), **0.48 (News)**. Target: our unsupervised eight-term index should reach **≥0.60 of the classifier's genre figure**, i.e. ~0.42 on Answers and ~0.29 on News | Yes |
| **Length-decay curve** | Same corpus, correlation as a function of sentence length | Locates empirically where the metric stops working | Yes |
| **Convergent validity — own panel** | ≥100 documents rated by ≥3 humans on formality; correlate with CDI. Inter-rater **α ≥ 0.80** before the ratings count as ground truth | **Genre-matched, same rule as the public-corpus row**: ≥0.60 of the Pavlick Table 6 figure for the closest genre. Do **not** use a flat 0.50 — their supervised classifier reaches only 0.48 on News-like formal copy | Yes |
| **Known-groups, topic-controlled** | **Same-industry pairs** (Monzo vs HSBC, Slack vs Teams, Oatly vs Alpro) plus a **cross-genre holdout**: fit on product pages, test on support docs and release notes. ≥25,000 words each | Cohen's d > 0.8, **surviving the genre switch** | Yes |
| **Test-retest** | Held-out copy, same brand and channel, ≥25,000 words | CDI difference within the interval on the difference | Yes |
| **Inter-rater** | ≥3 raters per item | Krippendorff's α ≥ **0.80** for ratings used as ground truth (0.67 permits tentative conclusions only) | Yes |
| **Instrument fidelity** | If a licence is ever obtained: document-level CDI vs LIWC `Analytic` on ≥200 texts | Report the correlation, whatever it is | Descriptive |

### The validation protocol now follows Humphreys & Wang (2018), not our own invention

`research/_extract-humphreys.md` transcribes their Stage 6 protocol from *JCR* doi:10.1093/jcr/ucx104.
Adopt their validity types and required evidence; we were reinventing this.

| Validity | Their required evidence (verbatim, abridged) | Our instrument |
|---|---|---|
| **Construct** | Two quantitative gates, verbatim: "**Krippendorff's alpha for each category should be no lower than 70%**, and the researcher should calculate Krippendorff's alpha for each category **and as an average**"; alternatively "a hit rate of **at least 80%** and a false hit rate of **less than 10%**". Plus Weber's saturation rule: "one codes **10 entries at a time** until a new set of 10 entries yields no new information", and "sampling **10–20% of the entire corpus** for qualitative dictionary development is sufficient" | **This is now our acceptance gate for every stance category.** No category ships until it clears α ≥ .70 per category *and* on average, or the 80%/10% hit-rate pair |
| **Convergent** | "measuring the construct using **different linguistic aspects**, and by comparing linguistic analysis with **measurements external to text**"; assessable "through factor analysis" | CDI vs Pavlick human ratings; CDI vs the syntactic stance features |
| **Discriminant** | factor analysis; "observe consistent patterns of difference" | The cross-genre holdout, plus our PCA |
| **Predictive** | "perhaps one of the most important types"; hold-out sampling — "Jurafsky et al. (2014) hold out **20%**… The accuracy rate should be greater than the **no-information rate**, and it should also be relatively **consistent across all iterations**" | 20% hold-out, report against a no-information baseline |
| **Concurrent** | "improved when researchers use **standard, previously used, and thoroughly tested dictionaries**". And, directly against our design: "**if a standard dictionary exists, researchers should use it if at all possible**… If they wish to create a new dictionary for an existing construct, researchers should **run and compare the new dictionary to any existing dictionary** for the construct, just as one would with a newly developed scale (Churchill 1979)" | **A cost we accept, and the one place a retrieved paper contradicts us.** We cannot run their prescribed comparison — the LIWC EULA forbids it and Receptiviti's terms bar evaluation-time use. **Substitute:** compare our stance categories against *openly licensed* established instruments (LabMT CC BY 3.0, VADER MIT, the Big Two OSF dictionaries) which satisfies Churchill's procedure without a prohibited resource. Also publish and version our lists. Full reasoning in `research/20-humphreys-tension.md` |
| **Replicability** | a non-issue for dictionary methods — "the use of a specific word list ensures that repeated analyses will have exactly the same results" | Already our frozen-instrument position |

They do **not** name face, content, or criterion validity (grep-verified in the extraction).

**Two of their statistical instructions bind us directly:**

1. **tf-idf is the wrong tool for our feature class.** Verbatim: "there are other methods one may want
   to use to compare differences in **frequently occurring words like function words**… eliminating all
   function words may lead to misleading results." Their recommended alternative is the
   **prior-informed log-odds ratio** (Monroe et al.) — which is the "Fightin' Words" method already on
   our reading list. It is now the *specified* comparator for brand-vs-brand, not an option.
2. **Corpus size:** "having at least **30 units** is usually needed to make statistical inferences,
   especially since text data is non-normally distributed", and "**a power analysis would be
   required**." Their per-unit length principle licenses our approach without giving our numbers: "the
   number of words required per unit is **largely dependent on the base frequency** of dictionary or
   concept-related keywords." Our 336/654-word floors are ours; their principle is why floors exist.
3. **Store at the finest grain:** "Data should be segregated into the smallest units of comparison
   because the output can always be aggregated upward."

**The cross-genre holdout is the test that separates style from topic**, and it is stronger than
plain known-groups. A classifier will happily separate Oatly from Deloitte on topic vocabulary
("oat" vs "audit") and you would congratulate yourself on measuring voice. But **style transfers
across topics and topic vocabulary does not** — so if separation survives fitting on a brand's
product pages and testing on its release notes, the features are measuring style. It costs only data
plumbing. (Adopted from the external dossier; see `research/12-dossier-reconciliation.md` §3.7.)

**The null test is the flagship and must be run first.** With ~111 correlated variables and no
correction, roughly 6 features will appear "significantly different" between a corpus and itself
purely by chance. The correction must be declared before the test runs (Benjamini-Hochberg within
each category family via Meijer & Goeman's DAG method — the variables are not independent, and a
factor solution is not fittable at our sample size, see
§5.2). A tool that finds differences between a corpus and itself is a noise generator, and this
test is the only one that catches that directly.

Note the inter-rater threshold: α ≥ 0.80 for ground truth. The lower 0.67 figure that circulates
is Krippendorff's floor for *tentative* conclusions, not for a validation gate, and treating it
as the gate would loosen a bolt at the base of the whole validation stack.

For calibration: LIWC's own manual reports correlations between LIWC scores and self-reports of
**.05 to .40, averaging ~.15–.20**, and judge ratings at **.15–.30**. That is the realistic
ceiling for this class of instrument, and a result inside that band is a *success*, not a
disappointment. Any claim of higher accuracy should be treated as a bug.

**The biggest measured risk sits here, and it is properly sourced.** Xu, Liu, Gou, Akkiraju,
Mahmud, Sinha, Hu & Qiao, "Predicting Perceived Brand Personality with Social Media", ICWSM,
doi:10.1609/icwsm.v10i1.14733 (open access; PDF read in full during this project, see
`research/verify-construct-mapping.md` §0).

n = 219 brands surveyed / 10,950 responses, but only **118 brands had sufficient Twitter data** to model (per Pamuksuz et al. 2021). **The brand's own copy reached R² ≈ 0.10 and was
significantly the weakest of three signals** (User Imagery and Employee Imagery ≈ 0.25 each,
p < 0.01). It also publishes coefficients supporting our formality axis (**prepositions → Competence
β = 0.16**).

Crucially, their brand channel was 680,056 tweets averaging **14.0 words** — below every threshold in
§4. **Whether long-form web copy does better is untested, and that is the question to answer before
Phase 1.** R² ≈ 0.10 is not zero, so this is a ceiling warning rather than a refutation.

---

## 8b. Provenance: what is verified and what is not

Not every number in this document has the same standing. Being explicit, because a
confidently-stated unverified figure is the most expensive kind of error here.

**Verified by the orchestrator against primary sources, with reproducible scripts:**
the norm table contents and its open availability; the absence of marketing copy from all 15
corpora; the vendor's "non-transparent" statement; the CDI formula (quoted from the live PLOS ONE
article); the CDI-to-`Analytic` correlation of 0.9979; effective dimensionality of 6.75 and the
PC1 formality ordering; the 13.97-point `BigWords` divergence; the 2× WPS error; the syntactic
recipe behaviours including the `"Why wait?"` defect; Empath's failures and its 2016/2017
staleness; the `liwc` PyPI package's status; the liwc.app licensing text; the per-variable `N_req`
table; the CDI's multinomial standard error.

**Verified by an adversarial verifier that quoted primary sources** (I spot-checked several and
they held): the LIWC-22 EULA clauses; the K = 1.26 overdispersion calibration via the fixed-length
Yelp corpus; the register η² decomposition; the topic/style variable partition; the Newman et al.
1993 coefficient table.

**NOT independently verified — treat as unconfirmed pending a primary-source check:**

- ~~The Xu et al. finding on brand copy being the weakest personality signal (§6).~~
  **RESOLVED 2026-08-03: VERIFIED, and it was already sourced in this project.** Xu et al., ICWSM,
  doi:10.1609/icwsm.v10i1.14733, open access; PDF downloaded and read at
  `research/verify-construct-mapping.md` §0. I briefly and wrongly concluded it did not exist after
  descriptive keyword searches missed it — a reminder that null results from descriptive search are
  not evidence of absence, and that this project's own research base is the first place to check.
- The "median 2.82 z" baseline-sensitivity figure (§5.1). Plausible and directionally certain, but
  the specific number comes from a reader's computation I did not reproduce.
- Receptiviti pricing, contract minimums, and the `liwc15` field name. I confirmed the *ambiguity*
  (public docs never state a version) but not the specific figures or field name.
- "24 variables with LIWC-22-vs-2015 correlation below 0.80" — a sub-agent traced this to an
  inference, and a recount gives **21**. Use 21, or recount from the manual's Table 4.
- The `Clout` norm values (Movies 77.73, TAT 77.38, Speeches 55.10) and the Newman-`Authentic`
  r ≈ 0.22. These support *refusals*, so an error here is conservative — but they should be
  checked before appearing in anything client-facing.

**A limitation affecting the whole project:** web search was unavailable throughout, so research
proceeded via direct page fetches. Every claim of the form "no published X exists" is therefore a
claim about what a targeted fetch found, not an exhaustive literature search. The strongest such
claim — "there is no published, validated instrument that measures brand voice from text" —
should be re-checked against a proper literature database before it appears in any external
document.

---

## 7. The instrument is part of the measurement

Tokenization is not an implementation detail. Measured on realistic brand copy
(`research/00b-empirical-tokenization-probe.md`):

- **`BigWords` differs by 13.97 percentage points** between spaCy's default tokenization and
  whitespace tokenization, because marketing copy is dense with hyphenated compounds
  (`purpose-built`, `state-of-the-art`, `one-size-fits-all`). The between-register SD of
  `BigWords` is 2.5–6.7, so this single undocumented choice moves the variable by **two to five
  standard deviations** — far more than any real brand difference.
- **Words-per-sentence is off by 2× on headline stacks.** spaCy's parser merges
  newline-separated fragments with no terminal punctuation, which is every hero section, bullet
  list and CTA on the web. Block-level HTML structure carries the real boundaries and must be
  preserved through ingestion and injected as explicit sentence breaks. **The HTML-to-text step
  is part of the instrument.**

Therefore: tokenizer, model version, and HTML-handling rules are **frozen, pinned, and recorded
in every profile**. A change to any of them invalidates prior profiles, and two profiles computed
under different versions are not comparable. The probe scripts in `research/` become
characterization tests that fail loudly if a dependency upgrade shifts behaviour.

**Consequence for claims:** our numbers are **not** LIWC numbers. No LIWC study, norm table, or
published benchmark is a valid comparison point for our output, and no output field may carry a
LIWC variable name.

---

## 8. Reproducibility

Everything in this specification is regenerable, not transcribed:

| Artifact | Script |
|---|---|
| Norm table (117 vars × 16 corpora) | `norms/liwc22_norms.csv`, from the published XLSX |
| Precision by corpus size | `research/minlen.py` |
| Signal-to-noise thresholds | `research/snr.py` |
| Effective dimensionality / PCA | `research/pca.py` |
| Tokenization divergences | `research/tok_probe.py`, `probe2.py`, `probe3.py` |
| Working formality prototype | `prototype/formality_probe.py` |
