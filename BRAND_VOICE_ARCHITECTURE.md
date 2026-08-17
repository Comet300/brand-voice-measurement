# Brand Voice Analysis — Architecture

**The approach in one sentence:** take the *formulas* from the LIWC scientific literature (which
are published and open), take the *grammar* from spaCy (which does things no dictionary can), take
the *norms* from LIWC's openly published register table, and build the instrument ourselves —
because the LIWC dictionary and software are licensed in a way that forbids the product, while the
science behind them is not.

Companion documents: `BRAND_VOICE_METRICS.md` (what is measured and why), `BRAND_VOICE_DESIGN.md`
(build plan, phases, risks). This document is the system architecture and the step-by-step
mechanics.

---

## 1. The core insight

LIWC is three separable things, and they have three different licences:

| Component | Status | Can we use it? |
|---|---|---|
| The **software** and **dictionary** (12,000 curated entries) | Proprietary, EULA forbids products built around it | **No** |
| The **four summary variables** | Vendor-declared "non-transparent" | **No** — except one, see below |
| The **published research** the variables are built on | Peer-reviewed journals, one open access CC-BY | **Yes** |
| The **norm table** (117 variables × 16 registers) | Published openly on liwc.app, no paywall | **Yes** — as input |

So the strategy is to reconstruct from the science rather than reuse the artifact. Concretely:

1. **`Analytic` becomes ours.** Its formula — the Categorical-Dynamic Index — is published
   verbatim in an open-access CC-BY paper. Verified: it reproduces LIWC's own published
   `Analytic` at r = 0.9979 across all fifteen registers.
2. **The dictionary is replaced by grammar.** LIWC's dictionary is needed for *content*
   categories. But the CDI needs only **closed-class categories** — articles, prepositions,
   pronouns, auxiliaries, conjunctions, adverbs, negations. spaCy's part-of-speech tagger
   produces those directly, and they are established linguistic classes, not anyone's IP.
3. **spaCy adds what LIWC structurally cannot.** Passive voice, imperatives, modality, clause
   structure. These require a dependency parse. And they happen to be what brand voice guidelines
   actually talk about — "use active voice", "be direct", "don't hedge".
4. **The norm table gives interpretable anchors** without a licence: "your product pages read more
   formally than New York Times articles."

The trade is explicit: we lose LIWC's content categories and numeric comparability with the LIWC
literature. We gain a license-clean instrument, syntactic features LIWC cannot compute, and full
auditability.

### Independent validation of the feature set

**Our exact feature combination is the top performer in a head-to-head evaluation of 39 stylometric
techniques.** Grieve (2007), *Literary and Linguistic Computing* 22(3), doi:10.1093/llc/fqm020,
Table 9: the **word and punctuation mark profile** — function-word frequencies plus punctuation-mark
frequencies — ranks **first at 63% accuracy discriminating 40 authors**, ahead of every n-gram and
every character-level method.

| Feature set | Accuracy, 40 authors |
|---|---|
| **Word + punctuation profile** (ours) | **63%** |
| Word profile alone | 48% |
| Punctuation profile alone | 34% |
| Type–token ratio | 8% |
| Average word length | 7% |
| Average sentence length (words) | 6% |

**And Grieve gives us a direct topic-independence citation.** He prefers the word-and-punctuation
profile over the numerically-tied character 2-gram profile for exactly our reason, verbatim (p.265):
"the word and punctuation mark profile is **not affected by such thematic patterns**." That is a
published, quotable basis for our style-versus-topic partition, from an authorship-attribution
evaluation rather than our own argument.

Three things follow. The combination is **strongly super-additive** (48 + 34 → 63), which argues for a
multi-feature profile over any single composite. Grieve's reason for restricting to frequent words is
also ours — broader lists do worse "because of a higher percentage of content words." And **averages
are the worst features in his table**, while their binned distributions do two to three times better,
which is why our length metrics report distributions rather than only means.

Full transcription and caveats in
[`research/19-grieve-feature-ranking.md`](research/19-grieve-feature-ranking.md).

### How much does the dictionary actually cost us? Measured

The dictionary turns out to be the *less* valuable half. Full analysis in
[`research/11-dictionary-gap-measured.md`](research/11-dictionary-gap-measured.md), reproducible via
`research/dictionary_gap.py`.

| Group | Count | Median register η² |
|---|---|---|
| **Computable with no dictionary** (POS classes, punctuation, structural, tense) | **34** | **0.411** |
| Requires curated word lists | 83 | 0.220 |

The variables available for free carry **roughly twice the register signal** of the ones we would
have to buy or build, and **13 of the 20 highest-signal variables in the whole instrument need no
dictionary**. That is the same fact stylometry has relied on for decades and that PC1 of the norm
matrix recovered independently: function words and orthography are where style lives; content words
are where topic lives.

Decomposing the 83, most of the apparent gap is not one:

| Sub-group | Count | Median η² | A real loss? |
|---|---|---|---|
| Topic categories (`health`, `food`, `money`, `work`, …) | 32 | 0.164 | **No** — already refused; they measure what a brand sells |
| Spoken-language markers (`assent`, `nonflu`, `filler`, …) | 6 | 0.428 | **No** — brand copy is written; these sit near zero |
| Summary variables | 5 | — | **Mostly no** — `Analytic` reconstructible, `Clout`/`Authentic` refused on validity |
| **Affect and cognition** | **40** | **0.174** | **Yes — the genuine gap** |

So the question is not "can we distill 12,000 entries". It is "can we build ~40 low-signal
affect/cognition categories", and the answer is that we should build far fewer, deliberately.

---

## 2. System architecture

Rendered: [`diagrams/architecture.png`](diagrams/architecture.png) ·
[`diagrams/architecture.svg`](diagrams/architecture.svg)

```mermaid
flowchart TB
    subgraph SRC["① Sources — a brand × channel corpus, never a single asset"]
        direction LR
        WEB["Brand website<br/>HTML"]
        DOC["Docs, PDFs<br/>Markdown"]
        SOC["Social posts<br/>JSON / CSV"]
        WEB ~~~ DOC ~~~ SOC
    end

    subgraph ING["② Ingestion — structure is signal, not noise"]
        direction LR
        BLOCKS["blocks_from_html<br/>preserve li / h1 / p / br<br/>split on terminal punctuation"]
        CLEAN["normalise<br/>strip URLs + boilerplate<br/>KEEP punctuation + emoticons"]
        CENSUS["census<br/>words + documents per channel<br/>report what is answerable"]
        BLOCKS --> CLEAN --> CENSUS
    end

    subgraph INST["③ Instrument — frozen, pinned, versioned"]
        direction LR
        TOK["tokens.py<br/>frozen tokenizer<br/>word / punct / emoticon classes"]
        SEG["block_boundaries<br/>custom spaCy component<br/>runs BEFORE the parser"]
        NLP["spaCy 3.8.14<br/>tagger → parser<br/>→ attribute_ruler"]
        TOK --> SEG --> NLP
    end

    subgraph FEAT["④ Feature extraction — dictionary-free"]
        direction LR
        RATES["rates.py<br/>8 CDI inputs from POS<br/>+ person / address"]
        GRAM["grammar.py<br/>passive, imperative<br/>modality, verbless fragments"]
        ORTH["orthography.py<br/>7 punctuation variables<br/>long words, contractions"]
        READ["textdescriptives 2.8.4<br/>readability, POS props<br/>Apache-2.0"]
        RATES ~~~ GRAM ~~~ ORTH ~~~ READ
    end

    subgraph SCORE["⑤ Scoring — uncertainty is not optional"]
        direction LR
        CDI["formality.py<br/>CDI = 30 + article + prep<br/>− ppron − ipron − auxverb<br/>− conj − adverb − negate"]
        ERR["estimate.py<br/>multinomial SE × K = 1.26<br/>BCa bootstrap intervals"]
        GATE{"gate.py<br/>words ≥ N_req<br/>for this variable?"}
        CDI --> ERR --> GATE
    end

    subgraph OUT["⑦ Output — tiered claims"]
        direction LR
        FP["Fingerprint<br/>Estimate | Insufficient<br/>+ instrument version"]
        CMP["compare.py<br/>per-feature differences<br/>FDR-corrected, channel fixed"]
        RPT["report.py<br/>OBSERVED / DESCRIBED<br/>/ INFERRED"]
        FP --> CMP --> RPT
    end

    NORMS[("⑥ Baselines<br/>liwc22_norms.csv — 117 vars × 16 registers, published openly<br/>+ GOV.UK OGL v3.0 reference pack + brand history")]
    REFUSE["Insufficient<br/>states the shortfall<br/>NOT a caveated number"]

    SRC ==> ING ==> INST ==> FEAT ==> SCORE
    NORMS -.-> SCORE
    GATE ==>|pass| OUT
    GATE ==>|fail| REFUSE
    REFUSE -.-> RPT

    classDef core fill:#0f5132,stroke:#4ade80,stroke-width:2px,color:#ffffff
    classDef guard fill:#664d03,stroke:#fbbf24,stroke-width:2px,color:#ffffff
    classDef stop fill:#6a1a1a,stroke:#f87171,stroke-width:2px,color:#ffffff
    classDef store fill:#0a3d62,stroke:#60a5fa,stroke-width:2px,color:#ffffff
    class RATES,GRAM,ORTH,CDI core
    class SEG,ERR,GATE,BLOCKS guard
    class REFUSE stop
    class NORMS store
```

**Reading the diagram.** Amber nodes are where the measurement is easiest to get wrong and where
the design puts its safeguards: block segmentation, error propagation, and the length gate. The
red node is the one that makes the tool honest — below a variable's threshold it returns a refusal,
not a number.

---

## 3. Every step in detail

### ① Sources

Input is a **brand × channel corpus**, never a single asset. Channel matters as much as brand:
register accounts for up to η² = 0.636 of variance in some variables, larger than any sampling
effect. A brand's tweets, product pages, legal terms and support articles are different registers,
and pooling them profiles the channel mix rather than the voice.

| Requirement | Value | Why |
|---|---|---|
| Minimum for any output | 336 words | `AllPunc`, the cheapest variable |
| Full single-brand profile | ≥5,000 words **and** ≥25 documents | 57 of 111 variables clear their threshold |
| Between-brand comparison | **≥25,000 words per brand per channel** | Two intervals compound; ~4× the single-brand need |

The document count is a separate requirement, not a formality: between-document heterogeneity does
not shrink with pooling, so `SE(brand mean) = s_doc/√documents`. Twenty-five short pages beat one
long one of the same total length.

### ② Ingestion — where most implementations quietly break

**`blocks_from_html`.** This is not preprocessing; it is part of the measurement instrument.
Marketing copy has no reliable terminal punctuation — hero sections, CTA stacks and bullet lists
are sentence-equivalent units delimited by HTML block structure. Extract `<li>`, `<h1>`–`<h6>`,
`<p>`, `<br>`, `<td>` as separate blocks and carry their character offsets forward.

Then split each block on terminal punctuation, so a block containing two real sentences becomes two
units. Block structure and punctuation must **compose**; treating either alone is wrong.

**`normalise`.** Strip URLs, email addresses and repeated-character runs — LIWC's own corpus
preparation did exactly this, so matching it keeps the anchors comparable. **Retain punctuation.**
Seven punctuation variables are real outputs, exclamation rate is a genuinely useful brand signal,
and they are the only variables measurable on short copy.

**`census`.** Count words and documents per channel *before* computing anything, and report what
questions the corpus can answer. This is the tool's first and most useful output: telling someone
their 800-word corpus supports three variables is more valuable than handing them 117 numbers.

### ③ Instrument — frozen and versioned

**Tokenization is a measurement choice that dominates the signal.** Measured on real brand copy:
`BigWords` differs by **13.97 percentage points** between spaCy's default tokenization and
whitespace tokenization, because marketing copy is dense with hyphenated compounds
(`purpose-built`, `state-of-the-art`, `one-size-fits-all`). The between-register SD of `BigWords`
is 2.5–6.7, so this single undocumented choice moves the variable by **two to five standard
deviations** — far more than any real difference between two brands.

Therefore: tokenizer rules, model version and HTML handling are pinned, hashed, and recorded in
every profile. Two profiles under different instrument versions are **not comparable**, and the
comparison code refuses rather than silently proceeding.

The classification layer also has to do something spaCy does not: `:)` must count as a **word**
(LIWC codes it as positive tone) while `.` counts as punctuation. spaCy marks both `is_punct=True`.
Emoji are the mirror problem — `is_punct=False`, so they inflate the word denominator unless
handled.

**`block_boundaries`** — a custom spaCy component inserted *before* the parser. Working
implementation at `prototype/block_segmentation.py`, verified on four cases:

| Case | Parser only | Block-aware | Intended |
|---|---|---|---|
| 4-block CTA stack | 2 sentences, WPS 4.00 | **4 sentences, WPS 2.00** | 4, 2.00 |
| 5-block hero | 1 sentence, WPS 27.00 | **5 sentences, WPS 5.40** | 5, ~5 |
| bullet list | 1 sentence, WPS 8.00 | **3 sentences, WPS 2.67** | 3 |
| mixed prose + blocks | 3 sentences, WPS 5.67 | 3 sentences, WPS 5.67 | 3 |

The parser was off by 2× on the CTA stack and **27×** on the hero section. Since words-per-sentence
feeds the formality index, that error propagates into the headline metric.

One correction worth recording: I initially assumed `textdescriptives` would corrupt segmentation
by injecting a `senter` component. Tested — with a parser present, segmentation is byte-identical.
The assumption was wrong.

### ④ Feature extraction

**`rates.py` — the eight CDI inputs, from POS tags rather than word lists.**

| Feature | Extraction |
|---|---|
| `article` | closed-class set {a, an, the} |
| `prep` | `tag_ == "IN"` or `dep_ == "prep"` |
| `ppron` | `pos_ == "PRON"` ∩ personal-pronoun set |
| `ipron` | impersonal set ∩ `pos_ ∈ {PRON, DET}` |
| `auxverb` | `pos_ == "AUX"` |
| `conj` | `pos_ ∈ {CCONJ, SCONJ}` |
| `adverb` | `pos_ == "ADV"` |
| `negate` | negation set or `dep_ == "neg"` |

**`grammar.py` — what no dictionary can produce.** Measured separation on purpose-built samples:

| Sample | Passive | Imperative | Modal |
|---|---|---|---|
| Active/imperative marketing | 0.0% | **80.0%** | 0.0% |
| Passive corporate | **100.0%** | 0.0% | 4.5% |
| Modal/hedged | 0.0% | 0.0% | **20.0%** |

- **Passive** — any token with `dep_ ∈ {nsubjpass, auxpass, agent}`. Robust: correctly caught
  canonical (`was designed by`), *get*-passive (`gets shipped`), adjectival (`is optimized`) and
  reduced-relative (`Products sold here are guaranteed`).
- **Modality** — `tag_ == "MD"`. Robust and trivially cheap.
- **Imperative** — ROOT is `tag_ == "VB"`, no nominal subject, **not** ending in `?`, **no**
  wh-word. The last two conditions are a bug fix: the naive rule classifies `"Why wait?"` as
  imperative.
- **Verbless fragments** — no `VERB`/`AUX` in the sentence. Critical as a *denominator* rule:
  `Faster checkout.` and `Zero fees.` can be neither active nor passive, so passive rate must be
  computed over sentences containing a finite verb, with the verbless fraction reported separately
  as its own stylistic feature.

**`textdescriptives` 2.8.4** (Apache-2.0, last release Dec 2024) — verified working with spaCy
3.8.14. Supplies readability (Flesch, Flesch-Kincaid, SMOG, Gunning Fog, Coleman-Liau, LIX, RIX),
descriptive stats, POS proportions and information-theoretic measures. Healthy dependency; saves
writing several hundred lines.

### ⑤ Scoring

**The formality index**, from Pennebaker, Chung, Frazee, Lavergne & Beaver (2014), PLOS ONE
9(12):e115844, open access CC-BY, quoted verbatim:

    CDI = 30 + article + preposition − personal pronoun − impersonal pronoun
              − auxiliary verb − conjunction − adverb − negation

All unit weights; the constant 30 exists only to keep scores positive. Reported on its own scale
against register anchors, **never named `Analytic`**.

**Error propagation — the part that is usually wrong.** The CDI aggregates eight proportions over a
shared denominator, so its uncertainty is **multinomial, not binomial**:

    Var = (1/N) · [ Σ wᵢ²pᵢ(1−pᵢ) − 2·Σᵢ<ⱼ wᵢwⱼpᵢpⱼ ]
    SE  = 100 · K · √Var,   K = 1.26

`K = 1.26` is not assumed. It is measured from a natural experiment inside LIWC's published data:
the Yelp corpus is 1,000 reviews restricted to exactly 100 words, which holds document length
constant and so yields the directly observed standard deviation across independent
marketing-length texts. Median observed/binomial ratio over 110 variables: 1.26.

This correction matters. An earlier version of the prototype displayed the *article rate's*
standard error in a column labelled as the CDI's — ±2.2–3.8 instead of the correct ±6.8–7.6. The
corrected figures change a conclusion, which is the point of computing them properly.

**The gate.** Each variable carries its own threshold from `research/nreq_table.md`. Below it, the
return type *is not a number*:

```python
Measurement = Estimate | Insufficient
```

A rendering layer cannot display a value that does not exist. A caveat a renderer can drop is not
a safeguard; a type it cannot construct is.

### ⑥ Baselines — the highest-leverage choice in the system

Baseline register choice moves the typical variable by a median of **2.82 z with the text held
constant**. It dominates any real brand difference, so it is a design decision, not a default.

**Tier 1 — register anchors.** LIWC's published table, already downloaded
(`norms/liwc22_norms.csv`). Used for interpretable *placement*, and labelled as anchors rather
than a reference distribution. Use is settled; **redistribution is not** — consume it as an input
and cite the URL rather than vendoring it into a public repository.

**Tier 2 — our own reference corpus.** Required, because **no LIWC corpus is marketing copy**. All
fifteen are individual self-expression, fiction, journalism or political speech. Acquisition, in
order of preference: GOV.UK content under Open Government Licence v3.0 (professionally edited
persuasive-informational prose, explicitly reusable — the closest openly licensed register that
exists); the brand's own history (zero legal risk, and it answers the most valuable question
anyway); a competitor set (most useful, most legally sensitive — publish aggregate statistics only,
never source text).

**This is the top project risk and it is legal rather than technical.** If the reference pack
cannot be built, the tool degrades to a within-brand drift monitor.

### ⑦ Output

Three claim tiers, and the tier governs the permitted language:

| Tier | Example | Ships when |
|---|---|---|
| **OBSERVED** | "Second-person pronouns are 8.3% of words (95% CI 6.1–10.5)" | Length gate passes |
| **DESCRIBED** | "Less formal than every register in the LIWC-22 norm table" | A named register-matched baseline exists |
| **INFERRED** | "This brand sounds warm" | **Only** with local human-validation evidence |

An INFERRED claim with no validation study behind it does not ship — not caveated, absent.

**Comparison** is per-feature, within a fixed channel, with intervals on *differences* and a
declared FDR correction. The correction cannot assume independence: the 116 variables have an
effective dimensionality of **6.75** (participation ratio), so Bonferroni over 116 is far too
conservative and no correction far too permissive.

---

## 3b. The complete metric reference

Every metric the tool computes, its exact extraction rule, its minimum corpus size, its claim
tier, and where it comes from. This is the implementation contract.

| # | Metric | Extraction rule | N_req | Tier | Source |
|---|---|---|---|---|---|
| **Formality** | | | | | |
| 1 | `cdi` | `30 + article + prep − ppron − ipron − auxverb − conj − adverb − negate` | **654** | DESCRIBED | Pennebaker et al. 2014, CC-BY |
| 2 | `article_rate` | token.lower ∈ {a, an, the} | 3,210 | OBSERVED | closed class |
| 3 | `preposition_rate` | `tag_ == "IN"` or `dep_ == "prep"` | 4,732 | OBSERVED | closed class |
| 4 | `auxiliary_rate` | `pos_ == "AUX"` | 2,558 | OBSERVED | closed class |
| 5 | `conjunction_rate` | `pos_ ∈ {CCONJ, SCONJ}` | 6,791 | OBSERVED | closed class |
| 6 | `adverb_rate` | `pos_ == "ADV"` | 2,611 | OBSERVED | closed class |
| 7 | `negation_rate` | negation set or `dep_ == "neg"` | 4,702 | OBSERVED | closed class |
| **Person and address** | | | | | |
| 8 | `first_singular_rate` | `pos_ == "PRON"` ∩ {I, me, my, mine, myself} | 847 | OBSERVED | closed class |
| 9 | `first_plural_rate` | ∩ {we, us, our, ours, ourselves} | 4,474 | OBSERVED | closed class |
| 10 | `second_person_rate` | ∩ {you, your, yours, yourself, yourselves} | 1,057 | OBSERVED | closed class |
| 11 | `third_person_rate` | ∩ {he, she, it, they, …} | 786 | OBSERVED | closed class |
| **Stance (spaCy dependency parse — LIWC cannot compute these)** | | | | | |
| 12 | `passive_rate` | sentence has `dep_ ∈ {nsubjpass, auxpass, agent}`, **over finite-verb sentences only** | n/a | OBSERVED | verified robust |
| 13 | `imperative_rate` | ROOT `tag_ == "VB"`, no `nsubj`/`nsubjpass`/`expl`, not `?`-final, no wh-word | n/a | OBSERVED | verified, defect fixed |
| 14 | `modal_rate` | `tag_ == "MD"` | n/a | OBSERVED | verified robust |
| 15 | `question_rate` | sentence ends in `?` | 550 | OBSERVED | trivial |
| 16 | `verbless_rate` | no `VERB`/`AUX` in sentence | n/a | OBSERVED | denominator rule |
| **Emphasis and orthography** | | | | | |
| 17 | `exclamation_rate` | `text == "!"` | **427** | OBSERVED | 2nd cheapest |
| 18 | `all_punctuation_rate` | `is_punct`, excluding emoticons | **336** | OBSERVED | **cheapest variable** |
| 19 | `comma_rate` | `text == ","` | 1,123 | OBSERVED | |
| 20 | `long_word_rate` **+ binned word-length profile** | ≥7 characters, **plus the distribution** — tokenization-sensitive, ±14pp | 648 | OBSERVED | LIWC `BigWords` definition. **Report the distribution, not only the mean:** Grieve (2007) Table 9 ranks average word-length among the *worst* of 39 discriminators (7% at 40 authors) while the binned word-length profile reaches 18% |
| 21 | `words_per_sentence` **+ binned sentence-length profile** | words ÷ sentences **plus the distribution**; requires block-aware segmentation | n/a | OBSERVED | 2–27× error if naive. **Same finding:** average sentence length scores 6% in Grieve's Table 9, the binned profile 12% — the distribution carries roughly twice the signal of the mean |
| 22 | `contraction_rate` | `n't`/`'s`/`'re`/`'ll`/`'ve` tokens | n/a | OBSERVED | derived |
| **Readability (textdescriptives, Apache-2.0)** | | | | | |
| 23 | `flesch_reading_ease`, `flesch_kincaid_grade`, `smog`, `gunning_fog`, `coleman_liau`, `lix`, `rix` | library | n/a | DESCRIBED | verified working |

### Lexicon- and distribution-based metrics (added after the paper retrievals)

`BRAND_VOICE_METRICS.md` §2.3b/§2.3c are authoritative for these; listed here so the contract is
complete.

| # | Metric | Rule | Tier | Licence |
|---|---|---|---|---|
| 24 | `language_style_matching` | `1 − |cat1−cat2|/(cat1+cat2+.0001)`, mean over Ireland & Pennebaker's **9 non-overlapping function-word categories** — all of which we already compute | OBSERVED | Formula published, free |
| 25 | `concreteness` | Lexicon lookup, **MRC (4,292 lemmas)**; report a **threshold proportion or the distribution, never the mean** — the ratings are bimodal | DESCRIBED | MRC licence unverified. **Brysbaert 40k is blocked**; r = .92 with MRC per Brysbaert's own paper |
| 26 | `valence` | LabMT (CC BY 3.0) for long-form; **VADER (MIT)** for short copy — rule-based and fully deterministic | DESCRIBED | Clean |
| 27 | `mattr` | Moving-average type-token ratio, **window 50** (Bestgen 2023); MTLD gated at ≥100 tokens; **never raw TTR** | OBSERVED | Permissive |
| 28 | Word-length and sentence-length **distributions** | Binned profiles alongside the means, because Grieve's averages rank 31–33 of 34 while binned profiles rank 20–25 | OBSERVED | Free |

`N_req` values come from `research/nreq_table.md`, regenerable with `research/nreq.py` (which applies
the K = 1.26 calibration — a version omitting it printed uncalibrated figures and was fixed). Metrics
marked `n/a` are sentence-level or derived rates whose sampling behaviour is not simple binomial and
which need their own characterisation — an explicit gap, not an oversight.

**A result worth dwelling on: the composite is cheaper than its parts.** The CDI needs **654
words**, while its individual inputs need 2,558 (`auxverb`) to 6,791 (`conj`). That looks
paradoxical and is not. The multinomial variance includes the cross terms
`−2·wᵢwⱼ·pᵢpⱼ`, and because the CDI's weights have opposite signs, those terms *subtract*.
Articles and prepositions rise exactly where pronouns and auxiliaries fall — that is what makes it
a bipolar index rather than a sum. The errors partly cancel:

| N | CDI standard error | 95% CI half-width | signal SD = 10.84 |
|---|---|---|---|
| 300 | 5.33 | 10.46 | comparable to the whole signal — unusable |
| 500 | 4.13 | 8.10 | marginal |
| 1,000 | 2.92 | 5.73 | usable |
| 2,000 | 2.07 | 4.05 | good |
| 5,000 | 1.31 | 2.56 | precise |

So gating the CDI on its inputs' individual thresholds would be wrong in the *conservative*
direction — it would refuse a measurement that is actually sound. **Composites need their own
propagated threshold, computed from the covariance structure, not inherited from their inputs.**
This applies to any future composite the tool adds, and it is the reason `estimate.py` propagates
error rather than looking thresholds up per feature.

Nothing in this table required the LIWC dictionary.

---

## 4. Data flow for one analysis

Rendered: [`diagrams/dataflow.png`](diagrams/dataflow.png) ·
[`diagrams/dataflow.svg`](diagrams/dataflow.svg)

```mermaid
sequenceDiagram
    autonumber
    participant U as User
    participant C as corpus
    participant I as instrument
    participant F as features
    participant S as scoring
    participant N as norms
    participant R as report

    U->>C: analyse(brand, channel)
    C->>C: fetch + cache raw bytes
    C->>C: blocks_from_html<br/>(preserve structure)
    C->>C: split blocks on terminal punctuation
    C->>C: census: words, documents

    alt corpus below 336 words
        C-->>R: Insufficient(required=336, actual=N)
        R-->>U: refusal, states the shortfall
    else corpus sufficient
        C->>I: blocks + offsets
        I->>I: frozen tokenizer
        I->>I: block_boundaries (before parser)
        I->>I: spaCy tagger → parser
        I->>F: annotated Doc

        par extract concurrently
            F->>F: closed-class rates (8 CDI inputs)
        and
            F->>F: grammar: passive, imperative, modality
        and
            F->>F: orthography: 7 punctuation vars
        and
            F->>F: textdescriptives: readability
        end

        F->>S: raw rates
        S->>S: CDI = 30 + article + prep − ...
        S->>S: multinomial SE × K=1.26
        S->>S: BCa bootstrap intervals

        loop per variable
            S->>S: words ≥ N_req?
            Note over S: pass → Estimate<br/>fail → Insufficient
        end

        S->>N: request baseline
        N-->>S: register anchors + reference pack
        S->>R: Fingerprint + instrument version
        R->>R: tier each claim<br/>OBSERVED / DESCRIBED / INFERRED
        R-->>U: profile + what was refused
    end
```

---

## 5. What the prototype already proves

`prototype/formality_probe.py`, run on four synthetic exemplars written to be different:

| Brand voice | Words | CDI | 95% CI | Nearest register |
|---|---|---|---|---|
| institutional-formal (bank) | 123 | 42.20 | [28.7, 55.7] | NYT (31.1) |
| technical-precise (dev platform) | 110 | 41.82 | [29.2, 54.4] | NYT (31.1) |
| direct-imperative (DTC retail) | 96 | 7.08 | [−8.6, 22.7] | Reddit (7.9) |
| warm-conversational (lifestyle) | 124 | −9.52 | [−23.8, 4.8] | Conversations (−5.7) |

Spread of 51.71 CDI points — **141% of the full human-register range** (Conversations to NYT is
36.74).

But with correct intervals, only four of six pairs separate. **The two formal voices are
statistically indistinguishable from each other** (difference 0.38, ±18.46), as are the two
informal voices (16.60, ±21.20). Formality alone resolves the coarse contrast, not the fine one.

That is the honest result and it is more useful than the optimistic one: it demonstrates in
miniature why the syntactic stance features are a **required** second axis (those same pairs differ
sharply — 40% vs 30% passive, 75% vs 8% imperative), and why between-brand comparison needs
~25,000 words rather than a page.

---

## 6. Open-source component inventory

Every third-party dependency, with its verified status as of 2026-07-30:

| Package | Version | Licence | Last release | Verdict |
|---|---|---|---|---|
| `spacy` | 3.8.14 | MIT | current, no 4.x exists | **Core.** Verified working |
| `en_core_web_sm` | 3.8.0 | MIT | 3.8.0 | **Core** |
| `click` | ≥8.0 | BSD | current | **Must pin explicitly** — see below |
| `textdescriptives` | 2.8.4 | Apache-2.0 | 2024-12-16 | **Adopt.** Verified with spaCy 3.8.14 |
| `numpy` | 2.5.1 | BSD | current | Core |
| `openpyxl` | current | MIT | current | Norm table parsing |
| `pyphen` | 0.17.2 | GPL-compatible | 2025-01-20 | Optional, via textdescriptives |
| `wordfreq` | 3.1.1 | Apache-2.0 | 2023-11-21 | Optional, for frequency norms |
| `empath` | 0.89 | MIT in repo, **`UNKNOWN`** on PyPI | **2016**, commit 2017 | **REJECT** |
| `liwc` | 0.5.0 | MIT | — | **REJECT** — no dictionary, LIWC2007 format |
| `spacy-readability` | 1.4.1 | MIT | **2019** | **REJECT** — superseded, stale |
| `textacy` | 0.13.0 | Apache-2.0 | 2023-04-02 | Not needed |

**The `click` gotcha, hit on first install.** `pip install spacy` alone yields a package that
*fails to import*: spaCy's CLI imports `click` directly, but typer 0.27.0 no longer depends on it.

```
ModuleNotFoundError: No module named 'click'
  spacy/cli/_util.py:18  from click import NoSuchOption
```

**Why `empath` is rejected** — this is the substantive finding of the open-source survey. It is the
obvious LIWC substitute (194 categories, MIT, built explicitly as a LIWC alternative), and it fails
measurably on the target domain:

| Brand copy | Empath output |
|---|---|
| "teams **ship** world-class experiences" | `beach`, `sailing`, `ocean`, `vehicle` |
| "**Scale** your business with secure **cloud** infrastructure" | `business`, **`weather`** |
| "We believe great **design** should be accessible" | `art`, `divine`, **`deception`** |

No part-of-speech or word-sense disambiguation, and marketing English is unusually dense in
business verbs with vivid concrete alternate senses (ship, launch, drive, scale, deliver, convert,
funnel, channel). Nine years unmaintained.

The lesson generalises into a design rule: **if content-word measurement is ever added, it must be
POS-aware** — require a part-of-speech match so `ship/VERB` cannot fire a nautical category. That
is precisely a capability spaCy provides and a flat dictionary cannot, and it is the strongest
argument for the hybrid architecture.

---

## 6b. LIWC is not self-consistent — which retires "match LIWC" as a goal

External research retrieved both vendors' own documentation (verified in
`research/15-web-researcher-verification.md` §2.2):

- **Receptiviti API:** "the Receptiviti API separates words on hyphens and apostrophes, so for
  example, *he's our go-to guy* is six 'words' counted as *he s our go to guy*… such as *it's*
  becoming *it* and *s*."
- **Desktop LIWC:** "When words start or end with hyphens, they are read by LIWC as part of the word.
  LIWC, for example, lists 'self-esteem' as a meaningful word." Contractions are single dictionary
  entries.

**The two official products tokenize oppositely on both hyphens and contractions.** Since every LIWC
variable is a percentage of total words, the denominator itself differs between them — so "match LIWC
exactly" was never a well-defined target, by the vendor's own docs. Our register anchors come from the
desktop-derived norm table, so the desktop convention (hyphens whole, contractions single) is the
reference point to document.

**LIWC's sentence segmentation is also naive**, per its manual: words-per-sentence "is based on the
number of times that end-of-sentence markers are detected. These include all periods (.), question
marks, and exclamation points" — with "Dr." and "U.S.A." miscounted as sentence ends. Our block-aware
component (`prototype/block_segmentation.py`) is therefore **more correct**, not merely different,
which is worth stating plainly rather than apologising for.

LIWC also counts emoticons as words and counts numerals like "$300" as a word. URL, @mention and
Unicode-emoji handling remain undocumented in the LIWC-22 manual.

---

## 7. Provenance of the load-bearing numbers

| Claim | Standing |
|---|---|
| CDI formula, verbatim | **Verified** — fetched from the live PLOS ONE article |
| CDI ↔ `Analytic` r = 0.9979 | **Verified** — computed from the published norm table |
| Norm table open, 117 × 16 | **Verified** — downloaded, HTTP 200, no auth |
| No marketing corpus in the 15 registers | **Verified** — manual Table A1 |
| Summary variables "non-transparent" | **Verified** — quoted from the manual |
| `BigWords` 13.97-point divergence | **Verified** — measured on this machine |
| WPS 2× / 27× errors, and the fix | **Verified** — `prototype/block_segmentation.py` |
| `"Why wait?"` imperative defect | **Verified** — measured |
| Empath failures, staleness | **Verified** — installed and run |
| Effective dimensionality 6.75 | **Verified** — PCA on the norm matrix |
| Per-variable `N_req` table | **Verified** — `research/nreq.py` |
| `K = 1.26` overdispersion | Verified by an adversarial verifier from the fixed-length Yelp corpus |
| EULA clauses | Verified by a verifier quoting the live page; I re-checked liwc.app/buy directly |
| Median 2.82 z baseline sensitivity | **Not independently reproduced** |
| Xu et al. weak-signal finding | **VERIFIED** — Xu, Liu, Gou, Akkiraju, Mahmud, Sinha, Hu & Qiao, ICWSM, doi:10.1609/icwsm.v10i1.14733, open access; PDF read at `research/verify-construct-mapping.md` §0. n=219 brands, brand-own-copy R²≈0.10 vs ≈0.25, p<0.01, on 14-word tweets |
| Receptiviti pricing, `liwc15` field | **Not verified** — I confirmed the version ambiguity, not the figures |

Web search was unavailable throughout, so research proceeded via direct page fetches. Every
"no published X exists" claim is a statement about what a targeted fetch found, not an exhaustive
literature search.

---

## 8. Reproduce everything

```bash
cd .
.venv/bin/python prototype/formality_probe.py      # formality axis + pairwise significance
.venv/bin/python prototype/block_segmentation.py   # block-aware sentence boundaries
.venv/bin/python research/nreq.py                  # per-variable minimum corpus sizes
.venv/bin/python research/pca.py                   # effective dimensionality
.venv/bin/python research/tok_probe.py             # tokenization divergences
```
