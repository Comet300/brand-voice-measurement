# Cadence — an open, register-relative style measurement tool for brand copy

**Design document, open-stack variant.**
Author: principal-engineer design pass, 2026-07-30.
Audience: Valentin (Python/AI engineering), plus whoever has to defend the numbers to a client.

---

## 0. The stance, stated as a constraint

**No proprietary dependency, ever.** No LIWC dictionary of any version is embedded, read,
derived from, exported, or optionally supported. No Receptiviti subscription. No LIWC academic
licence purchased for this work. No output field named `analytic`, `clout`, `authentic` or
`tone`. No claim of LIWC comparability, ever, at any fidelity.

This is not risk-aversion theatre. It follows from four verified facts:

1. The LIWC-22 EULA (19 Apr 2024) prohibits sharing "the LIWC application or any of its
   components", prohibits use "for any derivative works … for any purpose", names "a product
   or service built around the LIWC program" as commercial, and shifts the burden of ambiguity
   onto the licensee. A bring-your-own-`.dic` architecture that *reads* LIWC word lists is
   therefore dead too — not merely bundling them.
2. The only permitted commercial path (Receptiviti) forbids "extracting and/or reusing
   heuristics, thresholds or other operational learnings from outputs", forbids any use that
   "reduces or eliminates your functional reliance on the API", forbids retaining benchmark
   analyses, requires destruction of all Score-derived artifacts on termination, and carries a
   representation and warranty against processing EU/EEA or California personal information
   against a **$50** aggregate liability cap. A brand-voice tool whose core asset is *a
   persisted set of norms and thresholds* is structurally incompatible with those terms.
3. The four summary variables are vendor-declared non-transparent, their percentile transform
   depends on a corpus that "cannot be made publicly available", and the vendor publishes the
   scale range four incompatible ways (0–100, 1–99, 1–100, 0–1). There is nothing to be
   faithful *to*.
4. Even the paid path may not serve LIWC-22: the public OpenAPI spec has only a `liwc15` key,
   documents "approximately 6,400 words", and `cried` in five categories rather than ten.

So the design question is not "how do we get close to LIWC". It is: **what can be measured
honestly with a fully open instrument, and what must be refused.** Everything below is
organised around that.

### 0.1 What is lost, up front, with no hedging

| Lost | Consequence |
|---|---|
| **Numeric comparability with every published LIWC result** | No LIWC study, no LIWC norm table, no LIWC benchmark is a valid reference point for any Cadence number. Not approximately. Not with a caveat. The measured 13.97-percentage-point `BigWords` divergence from tokenization *alone* (§4.2) is two-to-five between-register standard deviations, before any dictionary question is reached. |
| **The Clout construct, entirely** | No published formula (Kacewicz et al. 2014 is closed access and nobody on this project has read it); the seven-term version circulating in two peer-reviewed papers contains two terms absent from the source those papers cite; and the construct is fatally misnamed anyway — LIWC's own norms rank movie dialogue (77.73) and TAT stories (77.38) above U.S. Congressional speeches (55.10) on "status, confidence, leadership". Cadence ships no status/power/confidence measure. |
| **The Authentic construct, entirely** | Tautological on prepared copy: the vendor now defines low Authentic as "prepared/pre-written speeches and socially cautious text", which *is* the inclusion criterion for brand copy. The only numerically-weighted published formula (Newman 2003) reproduces official Authentic at r = 0.22 and its largest term ("exclusive words", β = .419) refers to a category LIWC retired in 2015. Not renamed. Not caveated. Absent. |
| **A 12,000-entry curated dictionary with multi-decade validation and per-category KR-20** | Cadence's authored word lists are ~1,400 entries across closed-class marker categories only. Coverage of hand-built psychological constructs (`insight`, `cause`, `tentat`, `certitude`, `discrep`, `allure`, `fulfill`, `acquire`, `lack`, `memory`, `curiosity`, `moral`, `power`) is **zero, deliberately** — see §3.3. |
| **Validated non-English coverage** | English only in v1. Machine-translating text into English is specifically wrong here, because MT normalises exactly the function-word style being measured. |
| **The four summary variables as headline numbers** | One of the four (Analytic) is reconstructible as a *construct* — its formula is published verbatim under CC BY and I verified it computes on an open stack (§5.1). It ships under our own name, on our own scale, against our own norms. The other three do not ship in any form. |

### 0.2 What is gained, because it is not merely a downgrade

- **Full reproducibility.** Pinned instrument, content-addressed inputs, byte-identical reruns,
  one command that prints the entire provenance chain. LIWC structurally cannot offer this: its
  norm corpus is unshareable, four of its variables are non-transparent, its licence is
  fixed-duration, and its serial numbers allow three lifetime reactivations — which alone makes
  containerised CI impossible.
- **Published norms with full empirical quantiles**, not means and SDs. This matters
  arithmetically: 85 of 111 LIWC percentage variables have `mean − 2SD < 0`, so a mean/SD
  summary is the wrong summary and a normal-CDF percentile is an invalid transform.
- **Published psychometrics computed on a corpus anyone can rebuild** — the same statistics
  LIWC publishes (internal consistency, split-half, register η²), but auditable.
- **Grammatical precision instead of string matching.** LIWC's own `article` category has
  Cronbach's α = 0.12 and KR-20 = 0.61 from three keywords and 103 patterns. A dependency
  parser disambiguates `to` (ADP vs particle) and `that` (DET vs PRON vs SCONJ) in context.
- **Negation scope**, which a dictionary fundamentally cannot compute. LIWC handles negation by
  brute enumeration — eight primary negation words across 247 hand-written entries — so
  "This is not good" scores as positive emotion. Marketing copy is dense in negation-framed
  benefit claims ("no hidden fees", "never worry again"). spaCy's `neg` dependency plus a
  scope rule fixes this class of error, though not the determiner-negation and
  morphological-negation cases (§4.5).
- **Syntactic features no dictionary can produce**, which are exactly what brand guidelines
  actually say: "use active voice", "be direct", "don't hedge". Measured on this machine, these
  separate near-totally (passive 0% vs 100%, imperative 80% vs 0% on purpose-built samples).
- **Concreteness**, validated against three hypothesis-blind human judges at r = 0.71 with
  ICC(2,3) = 0.86 — a higher validity coefficient than anything in LIWC's own manual, which
  caps its affect-vs-self-report correlations at "~.15 to ~.20". LIWC has no concreteness
  dimension; its only proxy is "percent words 7 letters or longer".
- **No revocable dependency.** Nothing can be terminated, re-priced, sales-gated, or made to
  require destruction of derived artifacts.

---

## 1. Name, positioning, and the one-sentence claim

**Package / CLI: `cadence`.** (PyPI `cadence` is unregistered as of 2026-07-30; `timbre`,
`stylo` and `glyph` are taken.) The name claims rhythm and style, not psychology. It does not
claim to measure a mind.

**The claim the tool makes, in full:**

> Cadence measures the *lexical and syntactic realisation* of style in a brand's text, expressed
> relative to a named, register-matched reference corpus that it publishes, with an uncertainty
> interval on every number and an explicit refusal wherever the corpus is too small to support
> an answer.

**The claim it does not make:** that it measures brand personality, perceived voice,
authenticity, warmth, confidence, status, trustworthiness, or emotional resonance. Those are
perceiver-side constructs. Aaker's Brand Personality Scale — 42 traits, 15 facets, 5 dimensions,
five-point Likert, test-retest r = .80 — obtains every one of its numbers by asking humans to
rate brands. There is no validated instrument that recovers it from the brand's own text, and
the one study that tried (Xu et al. 2016, ICWSM, n = 219 brands, 10,950 survey responses) found
the brand's own copy was the *significantly weakest* of three signals (R² ≈ 0.10 vs ≈ 0.25 for
user and employee imagery, p < 0.01, and not a sample-size artifact — undersampling to match
tweet counts gave p = 0.32 for the difference between user and employee, while announcements
stayed lower at p < 0.01).

That finding is the single largest threat to this product's premise and it sits at the top of
§14 (kill risks), not in a footnote.

---

## 2. Package and module structure

```
cadence/
├── __init__.py                  # public API surface only; no side effects
├── _version.py
├── py.typed
│
├── instrument/                  # THE FROZEN MEASUREMENT INSTRUMENT
│   ├── fingerprint.py           # InstrumentFingerprint; hash of everything that moves a number
│   ├── pipeline.py              # spaCy factory: pinned model, exclude=["ner"]
│   ├── tokenize.py              # frozen token classification + retokenization rules
│   ├── segment.py               # block-aware sentence boundaries
│   └── casing.py                # ALL-CAPS span normalisation (records the spans as a feature)
│
├── ingest/
│   ├── source.py                # Source protocol; SourceRef (uri, retrieved_at, sha256)
│   ├── html.py                  # trafilatura extraction + block-boundary injection
│   ├── markdown.py, plaintext.py
│   ├── docx.py, pdf.py          # extras: [docs]
│   ├── crawl.py                 # sitemap / feed / URL-list walkers, robots-respecting
│   ├── clean.py                 # frozen cleaning: URLs, emails, code, char runs, boilerplate
│   └── build.py                 # CorpusBuilder → Corpus
│
├── corpus/
│   ├── model.py                 # Document, Channel, Corpus, CorpusCensus
│   ├── store.py                 # content-addressed Parquet store
│   ├── sample.py                # random-bag sampling, stratification, split-half
│   └── census.py                # the FIRST thing that runs: what can this corpus answer?
│
├── features/
│   ├── registry.py              # FeatureSpec + provenance + min_n + tier; THE BUDGET GATE
│   ├── grammar.py               # POS/morph rates (articles, prep, pronoun person, aux, …)
│   ├── syntax.py                # passive, imperative, question, fragment, subordination
│   ├── orthography.py           # punctuation, caps, contractions, repeated punctuation
│   ├── text_stats.py            # word count, WPS distribution, long-word share, TTR
│   ├── markers.py               # authored closed-class lists (hedges, boosters, intensifiers)
│   ├── lexicon.py               # LexiconFeature; opt-in fetched norms (concreteness, AoA)
│   ├── negation.py              # dependency-scope negation, applied to polarity markers
│   └── compute.py               # DocumentFeatures; one pass, cached by content hash
│
├── axes/
│   ├── spec.py                  # AxisSpec: named composite, published or fitted weights
│   ├── cdi.py                   # categorical-dynamic index (Pennebaker et al. 2014)
│   └── solution.py              # frozen factor solution loader (never per-client)
│
├── norms/
│   ├── pack.py                  # NormPack: ECDF quantiles + median/MAD + tiers + η²
│   ├── register.py              # register/channel matcher; REFUSES on no match
│   ├── psychometrics.py         # internal consistency, split-half, ICC, η² by stratum
│   └── build/
│       ├── strata.py            # one module per stratum: source, licence, verification
│       └── pipeline.py          # regenerable end-to-end norm build
│
├── stats/
│   ├── estimate.py              # Estimate type; per-cell estimators; NEVER concatenates
│   ├── bootstrap.py             # BCa over documents, ≥5,000 resamples
│   ├── gates.py                 # MinNGate, ReliabilityGate, FingerprintGate, RegisterGate
│   ├── multiplicity.py          # hierarchical BH over the Cadence taxonomy tree
│   ├── transform.py             # CLR within sibling sets; arcsine-root; robust z
│   ├── distance.py              # shrinkage Mahalanobis / component-space Euclidean + refusals
│   └── alignment.py             # FSA (function-set alignment) + percentile calibration
│
├── profile/
│   ├── model.py                 # BrandVoiceProfile, schema-versioned
│   ├── build.py
│   ├── io.py                    # JSON (canonical) + Parquet (features)
│   └── compare.py               # profile↔profile: competitor, history, self (negative control)
│
├── score/
│   ├── document.py              # candidate asset vs profile
│   ├── explain.py               # per-feature signed contributions — the WHY
│   └── verdict.py               # gated verdict; refusal is a first-class outcome
│
├── report/
│   ├── model.py                 # Report, Finding, Refusal, Uncertainty
│   ├── claims.py                # ClaimGuard: enforces the permitted/forbidden claim lists
│   └── render.py                # JSON / Markdown / HTML / terminal
│
├── cli/app.py                   # cyclopts 4.22.2 (Apache-2.0); no click dependency of its own
├── api/app.py                   # extras: [api] — FastAPI 0.141.1, optional
├── ci/check.py                  # exit-code gate for content pipelines
│
└── data/                        # SHIPPED DATA — GREEN LICENCES ONLY
    ├── taxonomy.yaml            # the Cadence category tree (our own, versioned)
    ├── axes/*.yaml              # axis specs with provenance
    ├── markers/*.txt            # authored closed-class lists, per-entry provenance
    ├── provenance.yaml          # metric → citation, machine-readable, build-gated
    └── norms/bvn-1/             # norm pack: quantiles, MAD, tiers, η² (our own data, CC BY 4.0)
```

**Two structural rules the layout enforces.**

1. `instrument/` is the only place where a change can silently move a number. Everything in it
   contributes to `InstrumentFingerprint`. Any profile carries its fingerprint, and comparing
   two profiles with different fingerprints raises `IncomparableInstruments` — it does not warn.
2. `data/` contains only GREEN-licence content. Amber-licence lexicons are never in the wheel;
   they are fetched at first use, checksum-verified, cached in `platformdirs.user_cache_dir`,
   and recorded in the fingerprint (§6.3).

---

## 3. The taxonomy: our own categories, and how we avoid becoming a worse LIWC

### 3.1 Two layers, and only two

**Layer 1 — features.** Named after the measurement, never after a construct:
`definite_article_rate`, `second_person_pronoun_rate`, `passive_share_finite`,
`verbless_fragment_share`. This is a hard naming rule and it is enforced by a test that
rejects any feature id matching a construct vocabulary blocklist (`warm*`, `authentic*`,
`confiden*`, `trust*`, `sincer*`, `personality`, `tone`, `clout`, `analytic`, `emotion*`,
`sentiment`). Rationale from the verified findings: no LIWC-to-brand-voice crosswalk exists, so
a field named `warmth` ships an untested hypothesis as a fact.

**Layer 2 — axes.** Six named composites. Each axis is a *declared* weighted combination of
Layer-1 features with a provenance record, not a discovered factor. They are named for the
linguistic behaviour they aggregate.

There is no Layer 3. There is no single composite score. Ever. (§9.5.)

### 3.2 The six axes

| Axis | Features | Provenance (all traceable to a verified finding) |
|---|---|---|
| **A1 `formality`** | `definite_article_rate`, `indefinite_article_rate`, `preposition_rate`, `personal_pronoun_rate`, `impersonal_pronoun_rate`, `auxiliary_verb_rate`, `conjunction_rate`, `adverb_rate`, `negation_marker_rate`, `long_word_share`, `contraction_rate` | The CDI, published verbatim with unit weights: *"CDI = 30 + article + preposition − personal pronoun − impersonal pronoun – auxiliary verb – conjunction – adverb – negation"* (Pennebaker, Chung, Frazee, Lavergne & Beaver 2014, PLOS ONE 9(12):e0115844, CC BY, p.5; factor-vs-additive r(25,973) = .98, α = .71). Independently: PC1 of LIWC's own 116×15 norm matrix = 28.5% of variance and is exactly this axis, ordering registers admissions-essays/Congress/NYT at one pole and conversation/stream-of-consciousness/movie-dialogue at the other. Independently again: Xu et al. 2016 found prepositions ↑ → Competence (corporate β = 0.16, secure 0.12, successful 0.08) and first/second-person pronouns ↓ → Sophistication (upper-class β = −0.20), concluding "a formal language style could enhance the perception of Competence and Sophistication". And it is one of the four Nielsen Norman Group tone dimensions ("Formal vs. casual"). **Four independent lines converge. This is the anchor axis and the first vertical slice of the product.** |
| **A2 `reader_address`** | `second_person_pronoun_rate`, `first_person_plural_rate`, `imperative_clause_share`, `question_share`, `vocative_rate` | Cruz, Leonhardt & Pezzuti 2017, *J. Interactive Marketing*: "The presence (vs. absence) of second person pronouns in online brand messaging enhances involvement and brand attitude for consumers that are lower, but not higher, in collectivism" — the one brand-specific experimental link from a countable feature to a receiver outcome. Cheapness: `you` needs only ~666 words to clear the signal/noise bar, one of the fifteen cheapest variables in LIWC's whole instrument. NN/g "Respectful vs. irreverent" and "Matter-of-fact vs. enthusiastic" both load here. **Not named warmth**: LIWC's own authors report first-person plural does *not* predict relationship quality, and the Royal We problem means the validated construct is not present in brand copy at all. |
| **A3 `emphasis`** | `exclamation_rate`, `question_mark_rate`, `allcaps_span_rate`, `repeated_punctuation_rate`, `intensifier_rate` | PC3 of the norm matrix (13.4%) is expressive punctuation and affect (`Exclam`, `AllPunc`, `QMark`, `netspeak`) against cognitive-connective density. Crucially, `AllPunc` (N_req 212) and `Exclam` (N_req 269) are the **only two of 111 variables measurable on a single page of copy** — the cheapest signals carry a genuine interpretable axis. Maps to NN/g "Matter-of-fact vs. enthusiastic". |
| **A4 `sentence_architecture`** | `words_per_sentence_median`, `words_per_sentence_iqr`, `verbless_fragment_share`, `passive_share_finite`, `subordination_rate`, `coordination_rate` | Measured on this machine (probe `00b`): purpose-built samples separated at passive 0.0% vs 100.0%, imperative 80.0% vs 0.0%, modal 0.0% vs 20.0%, question 0% vs 100% — near-total separation, on features **no dictionary can produce**. Eder 2015 independently shows POS-3-gram features have the same stability learning curve as lexical ones under 100-fold CV. `verbless_fragment_share` exists because the probe found verbless elliptical headlines ("Faster checkout." "Zero fees.") are extremely common in marketing copy and fall outside every verb-based recipe — so passive rate must be reported over sentences *containing a finite verb*, with the verbless fraction reported separately as its own signal. |
| **A5 `commitment`** | `modal_verb_rate`, `hedge_marker_rate`, `booster_marker_rate`, `present_tense_share`, `future_tense_share`, `past_tense_share` | Packard, Berger & Boghrati 2023: NLP of >500,000 reviews shows present (vs past) tense increases perceived helpfulness and persuasion because it signals certainty. Verb tense is computable from spaCy `token.morph.get("Tense")` and is *more* accurate than word lists; LIWC's own focuspast/present/future carry KR-20 .98/.96/.92. **Mandatory caveat shipped inside the report, not in docs:** in brand copy, high hedge and modal rates are overwhelmingly legal hedging on claims ("may", "could", "up to"), not epistemic uncertainty. The axis is named for the measurement (`commitment` = hedging/boosting balance), and the report text says "hedging density", never "confidence". |
| **A6 `concreteness`** *(opt-in; requires fetched lexicon)* | `concreteness_mean`, `concreteness_low_share`, `age_of_acquisition_mean`, `sensory_reference_rate` | Packard & Berger 2020, JCR 47(5):787–806: concreteness scored from the Paetzold & Specia lexicon, validated against **three hypothesis-blind judges at ICC(2,3) = 0.86 with automated-vs-human r = 0.71, p < .001**; a 1-SD rise improves customer satisfaction ~9% and spending ≥13%. This is the highest validity coefficient available anywhere in this design — higher than LIWC's own stated ceiling of ~.15–.20 against self-reports and .15–.30 against judges. LIWC has no concreteness dimension. |

Plus two surfaces that are explicitly **not voice**:

**`conventions`** — brand-declared, countable rules. Contraction use, target reading level,
sentence-length cap, exclamation cap, passive cap, banned/preferred terms, inclusive-language
checks. Rationale, from the verified findings: clarity, directness and concision are wanted by
essentially *every* brand guide (NN/g, Mailchimp, Atlassian, Shopify Polaris) and therefore do
not differentiate brands — they measure adherence to generic good writing. Labelling them
"voice" is a category error. Shopify Polaris supplies two hard computable rules directly ("use
contractions", "7th-grade reading level") while explicitly declining to publish a tone
framework at all ("don't worry too much about voice and tone, just focus on sounding human") —
which is itself a finding: the design must not assume every brand has 3–5 declared attributes.

**`subject_matter`** — off by default, requires a user-supplied domain lexicon, cannot enter any
voice claim, and cross-industry comparison on it is blocked at the API level. Rationale below.

### 3.3 How we avoid reinventing a worse LIWC — six binding commitments

This is the central design risk. An open reimplementation with worse word lists, no
psychometrics and a bigger dashboard would be strictly worse than the thing it replaces. Six
commitments, all enforced in code or CI, not in documentation:

**C1 — Ship no topical/content dictionary at all.** This is the big one. Of LIWC's 112
published percentage/structural variables, **52 (46%) sit in purely referential-topic
branches**, and those variables behave as industry classifiers: in LIWC's own norms `food` runs
6.07× its grand mean in restaurant reviews, `politic` 6.38× in Congressional speeches, `health`
6.33× in admissions essays. Xu et al. 2016 makes the mechanism explicit with coefficients —
sport words drove masculine (β = 0.38), rugged (0.20), tough (0.18), while their own Table 1
lists the top "masculine" brands as ESPN, Dick's, Advance Auto Parts, Home Depot, Lowe's. That
is an industry classifier wearing a personality label. The decisive matched-register test:
NYT vs Congressional speeches — both formal, prepared, professionally edited, institutionally
authored, differing mainly in subject matter — move style variables 0–10% (`article` 1.1× fold,
`prep` 1.0×, `conj` 1.0×) while topical variables move 2–6× (`leisure` 5.7×, `food` 4.3×,
`tech` 2.5×). Median coefficient of variation across registers: 0.26 for 19 style variables vs
0.63 for 24 topical ones; median fold range 2.8× vs 11.1×.
So: **Cadence authors no `moral`, `reward`, `power`, `affiliation`, `achieve`, `prosocial`,
`insight`, `cause`, `certitude`, `tentat`, `discrep`, `allure` category.** Suppression, not
statistical control — control only attenuates a confound, suppression removes it. We also
decline Empath despite its clean MIT licence and its shippable 194-category lexicon, because
adopting 194 topical categories *is* the failure mode; it is available only as an opt-in
`subject_matter` plugin, clearly labelled non-voice.
**The cost, said out loud:** this deletes everything that sounds interesting to a strategist.
It will be commercially unpopular. Every competitor will return a moralisation score.

**C2 — Prefer grammar to word lists, as a rule with teeth.** Any feature computable from POS,
morphology or dependencies *must* be computed that way; a `FeatureSpec` that uses a word list
for something the parser can do fails a build check. LIWC's `article` category is three
keywords with α = 0.12 and KR-20 = 0.61; a parser that disambiguates in context is simply
better. This also eliminates the licensing problem for exactly the eight categories the
published CDI formula needs — verified on this machine: from `en_core_web_sm` POS/morph on
20k tokens of real prose, article 8.27, prep 10.99, ppron 2.98, ipron 1.62, aux 5.20,
conj 5.89, adverb 4.14, negation 0.40 → **CDI = 29.04**, in the right range for formal
academic prose.

**C3 — A hard feature budget of 40, justified by measured effective dimensionality.** PCA of
LIWC's published 116 × 15 norm matrix gives a participation ratio of **6.75** — about seven
independent things, not 116. Four components explain 67.5% of variance, six explain 81%. A
dashboard of 118 numbers overstates the information content by more than an order of magnitude
and is how spurious insights get manufactured. Cadence ships ≈35 features across 6 axes and the
registry refuses to load a 41st without an explicit budget-increase decision recorded in
`provenance.yaml`.

**C4 — Only closed-class authored lists, with per-entry provenance.** Our only hand-authored
word lists are enumerable closed classes where inter-annotator agreement is achievable and the
list is short: negation markers, hedges, boosters, intensifiers, contractions, netspeak,
vocatives. Total ≈1,400 entries. Each carries a provenance tag and each list ships with its own
internal-consistency figure computed on our norm corpus. We do **not** author open-ended
semantic categories, because a hand-built 300-word `insight` list with no validation is exactly
the worse-LIWC outcome.

**C5 — Every metric carries a machine-readable citation, gated at build time.** `data/provenance.yaml`
maps each feature and axis to a specific finding with a locator. A test walks the registry and
fails if any shipped metric lacks a provenance record, or if a provenance record cites a source
marked `unverified` in the research corpus. This is the mechanism that makes "every metric
traceable to a verified finding" a property of the build rather than an aspiration.

**C6 — Publish the psychometrics we can, and publish the failures.** LIWC publishes per-category
internal consistency on a corpus it cannot share. We publish internal consistency, split-half
reliability, test-retest across document pairs, register η², and the full human-validation
result including any axis that fails its target — on a corpus anyone can rebuild from
`norms/build/`. If `commitment` fails convergent validity, that appears in the shipped
`NormPack` metadata and the axis is marked `tier: D`, not quietly dropped.

---

## 4. The instrument: tokenization, segmentation, cleaning

The instrument is the measurement, not preprocessing. This section is short on prose and long
on frozen decisions, because an undocumented tokenization choice moved `BigWords` by 13.97
percentage points in a measured probe on this machine — two to five between-register standard
deviations, far more than any real difference between two brands.

### 4.1 The pipeline

```python
# instrument/pipeline.py
SPACY_MODEL = "en_core_web_sm"        # 3.8.0, MIT-licensed model artifact
SPACY_EXCLUDE = ("ner",)              # +1.7x throughput; NER is unused
```

`en_core_web_sm` over `md`/`lg`/`trf`, deliberately:

- All four English models share one rule-based tokenizer (`TOKEN_ACC` = 99.86 identical), so a
  bigger model cannot fix tokenization divergence.
- `sm` → `lg` moves `TAG_ACC` 97.29 → 97.38 and `DEP_LAS` 89.92 → 90.21 for 370 extra MB, while
  `SENTS_F` actually *drops* 90.68 → 90.62. Word vectors are irrelevant to a dictionary/parser
  tool.
- `trf` has the **worst** sentence segmentation of the four (`SENTS_R` 83.63, `SENTS_F` 88.56 vs
  `sm`'s 89.39/90.68) while having much better parsing (`DEP_LAS` 93.84). Since words-per-sentence
  is a shipped feature, `trf` would degrade a headline metric to improve a secondary one. It is
  available as `[accuracy]` extra for the syntax-only features, behind a fingerprint change.
- No English spaCy model has a morphologizer: `pos_` and `morph` are rule-derived from `tag_`
  by `attribute_ruler`. POS and TAG are one signal, not two, and English `morph` is sparse —
  absence of a feature is not evidence of its opposite. `token.morph.get("Tense")` returns a
  **list**, so `== "Past"` silently never fires; use `"Past" in …`.
- The parser uses **ClearNLP/OntoNotes** labels (`nsubjpass`, `auxpass`, `dobj`, `neg`, `agent`),
  not Universal Dependencies. Any recipe copied from a UD tutorial or from stanza matches
  nothing.

Dependency pin, with the reason recorded: `spacy>=3.8.14,<3.9` **and an explicit
`click>=8.4,<9`**. `pip install spacy` alone currently produces an install that crashes on
`import spacy` with `ModuleNotFoundError: No module named 'click'`, because spaCy's
`cli/_util.py:18` does `from click import NoSuchOption` while relying on typer to supply click
transitively, and typer 0.27.0 dropped its click dependency. Reproduced on this machine. There
is no spaCy 4.x — 4.0.0.dev3 was published 2024-04-22 and 3.8.x shipped three releases in
March 2026 — so the design targets 3.8 and must not be written against a 4.x API.

### 4.2 Frozen tokenization

The `WORD` denominator is one decision, tested, and reported with every number. Measured on
this machine, a single sentence yields word counts spanning a 2.3× range depending on the rule
(`len(doc)` = 14, non-punct/non-space = 10, `is_alpha` = 6, `text.split()` = 9), and since it is
the denominator of every rate, a 2.3× ambiguity in N is a 1.5× ambiguity in every standard
error.

```
WORD := token where
    not is_space
    and (not is_punct  OR  classified as EMOTICON)
    and not classified as URL / EMAIL / CODE_SPAN
```

Frozen rules, each with the measured reason:

| Rule | Reason |
|---|---|
| **Retokenize hyphenated alpha compounds into one word** (`state-of-the-art` → 1 word, not 4 words + 3 punctuation) | Measured: default splitting gave `BigWords` 20.51% vs 34.48% whitespace-joined on 39 words of realistic brand copy — a 13.97-point divergence, and it inflates `article` and `prep` because splitting injects extra `the`/`of` tokens. Marketing copy is dense in `purpose-built`, `world-class`, `one-size-fits-all`. |
| **Emoticons count as words** (`:)` is `is_punct=True` in spaCy) | `:)` is a real affect signal; filtering `is_punct` silently deletes it. |
| **Unicode emoji count as words but are tagged `EMOJI`, excluded from lexicon lookups** | Measured: `🔥` has `is_punct=False`, `is_alpha=False`, `pos_=NOUN` — it survives a punct filter and inflates the denominator as an ordinary noun. Inconsistent with the `:)` treatment unless made explicit. |
| **`n't` counts as a word and as a negation marker** | `n't` is `is_alpha=False`, so an `is_alpha` filter silently deletes negation. Dictionary matching must use `NORM`, not `LOWER`: measured, pattern `not` on `attr="LOWER"` matched only `not` and missed `n't`; `attr="NORM"` matched both. |
| **URLs, emails, @mentions, hashtags, code spans stripped before counting; counts retained as separate features** | They are not prose and they wreck rates. The stripped counts are themselves signals. |
| **Runs of >5 identical letters or punctuation collapsed, count retained** | `"amaaaaazing"` and `"!!!!!"` otherwise dominate. |
| **ALL-CAPS spans of ≥2 words are lowercased before parsing; the span count becomes `allcaps_span_rate`** | Measured: `"BUY NOW"` tags as `NNP NNP`, turning the imperative verb into a proper noun and breaking every syntactic feature. Brand copy is full of all-caps CTAs. Title Case is largely benign and is left alone. |
| **No stopword removal, no lemmatisation, no stemming, ever** | Style words are ~0.5% of vocabulary but ~55% of all words used, and are the entire signal. Removing them destroys the measurement and changes every denominator. The one study in the SE literature that stopword-filtered before LIWC reported the worst error of four tools. |

`tokenize.py` ships the probe scripts from `00b` as **characterization tests**: they assert the
measured divergences, and they fail loudly if a dependency upgrade changes tokenizer behaviour.

### 4.3 Block-aware sentence segmentation

Measured failure: a four-line headline stack (`Ships free / Order today / No minimum / Cancel
anytime`) with no terminal punctuation was parsed as **2 sentences, WPS = 4.00** instead of
4 sentences, WPS = 2.00 — a 2× error on a feature that is also a CDI-adjacent headline metric.
Every hero section, nav label, bullet list and CTA in an HTML corpus hits this.

Therefore the HTML-to-text step is *part of the instrument*: `ingest/html.py` preserves
block-level boundaries (`<li>`, `<h1>`–`<h6>`, `<p>`, `<br>`, `<td>`, list items in Markdown)
and injects them as hard sentence boundaries via a custom component placed before the parser.
`trafilatura 2.1.0` (Apache-2.0) does main-content extraction; we run it with
`include_formatting=True` and post-process, rather than taking its plain-text output.

### 4.4 Dictionary matching mechanics (for the small authored lists)

- `PhraseMatcher(attr="NORM")` for multi-token markers. Measured: 20,166 patterns built in
  0.47 s and matched at 7,010,779 tok/s. The alternative — `Matcher` with per-stem
  `{"LOWER": {"REGEX": "^stem"}}` — ran at 3,332 tok/s, roughly **2,100× slower with 15× fewer
  patterns**. Never use per-stem REGEX patterns.
- `PhraseMatcher` cannot prefix-match: a pattern `frustr` matches only the literal token. Stems
  are handled by a separate prefix trie over `token.norm_` (measured 2,568,949 tok/s) or by
  offline expansion. Our lists are closed-class so this barely matters, but the loader supports it.
- **Never call `spacy.util.filter_spans` on marker matches, and never write them to `doc.ents`.**
  Measured: with `love` registered under two categories, raw matching returned both while
  `filter_spans` silently kept one. `doc.ents` forbids overlaps outright. Overlapping and
  duplicate matches are the correct behaviour for a multi-category model.
- Counts hang on `Doc._.` extensions via a `@Language.factory` component. **`DocBin` defaults to
  `store_user_data=False`, which silently drops all custom counts on round-trip** — the cache
  layer must set `store_user_data=True`.

### 4.5 Negation scope — a genuine capability, with honest limits

`token.dep_ == "neg"` plus `head.subtree` gives the governed span, verified working. This is
applied to polarity markers so that "no hidden fees" and "never worry again" are not counted as
positive. Limits, stated because they are irreducible:

- Misses **determiner negation**: "No refunds" gives `No` as `det` with empty morph.
- Misses **morphological negation** entirely: `unhelpful`, `impossible` carry no negation signal.
- **Passive detection has a precision ceiling, not a bug.** Three failure modes verified:
  verbless headline fragments ("Made in Italy.", "Built for teams.") are missed by design;
  reduced participial passives ("The data collected last year shows growth.") are missed;
  adjectival passives ("The door is closed.") are false positives whose parse is *identical* to
  a true passive. Reported precision is capped and the caveat ships in the report.
- **Imperative detection has a verified false positive**: "Why wait?" → ROOT `wait` (VB), no
  nsubj → classified imperative. The rule additionally excludes sentences ending in `?` and
  sentences containing a `WRB`/`WP` wh-word before the root. A 22-case labelled probe scored
  0 question mismatches, 1 imperative mismatch, 2 passive mismatches; those counts are the
  shipped accuracy figures, not estimates.

---

## 5. Metric computation pipeline

### 5.1 The categorical-dynamic index, on our own scale

`cdi = 30 + article + preposition − personal_pronoun − impersonal_pronoun − auxiliary_verb −
conjunction − adverb − negation`, all inputs as percentages of `WORD`, all derived from spaCy
POS/morph per C2.

Shipped as `cdi` (raw index) and as the `formality` axis percentile against a named norm
stratum. **Not** mapped onto LIWC's 1–100 scale, even though a linear map recovers LIWC's
published `Analytic` at r = 0.9979 / ρ = 0.9964 across the 15 registers with max absolute error
2.96 points. That correlation is between *corpus means* over a range spanning almost the whole
scale, where r ≈ 0.998 is close to guaranteed for any monotone relationship; document-level
agreement is unmeasured and will be lower. Presenting the calibration as if it were LIWC's
number would claim a fidelity that test does not support. The honest claim, verbatim from the
research note and adopted as the shipped wording:

> "a published, open-access index that LIWC's own documentation names as the basis of its
> Analytic variable, reproducing LIWC's published corpus-level ordering essentially perfectly;
> document-level agreement with licensed LIWC output is untested."

Also frozen: unit weights, not the factor-score variant (the paper reports r = .98 between
them and only the unit weights are published in closed form), and `30` is retained as published
so the citation is exact.

### 5.2 The pipeline, stage by stage

```
 (0) CENSUS            corpus.census — runs FIRST, before any feature
                       → words, documents, documents-per-channel, length distribution,
                         register classification, and THE TIER THIS CORPUS CAN ANSWER.
                       Emits refusals here, not after computing 40 numbers.

 (1) INGEST            per source: fetch → extract → block boundaries → clean → Document
                       Document.sha256 = hash(normalised text + instrument fingerprint)

 (2) PARSE             nlp.pipe(exclude=["ner"]), batch_size=64, n_process=1
                       cached: content hash → DocBin(store_user_data=True) in Parquet blob

 (3) FEATURES          one pass per Document → DocumentFeatures (counts + denominators,
                       NOT percentages — percentages are derived, counts are stored, so
                       any denominator change is recomputable without re-parsing)

 (4) CELL ESTIMATE     per (brand, channel, period) cell:
                         estimate = unweighted mean over documents      ← never concatenate
                         interval = BCa bootstrap over documents, 5,000 resamples
                         also: median + IQR (the primary summary for skewed features)

 (5) GATE              MinNGate       per-feature N_req at this cell's (words, documents)
                       ReliabilityGate  tier from NormPack psychometrics
                       RegisterGate     is there a matched norm stratum? if not → refuse
                       → each feature becomes Reportable | Insufficient(n_req, n_obs)

 (6) NORMALISE         robust z = (x − median_stratum) / MAD_stratum
                       AND empirical percentile from the stratum ECDF
                       (never normal-CDF percentile — 85/111 analogous variables have
                        mean − 2SD < 0, so the Gaussian model is refuted)

 (7) AXES              declared weights over normalised features; axis interval propagated
                       from feature intervals by bootstrap, not by adding variances

 (8) MULTIPLICITY      hierarchical BH over the Cadence taxonomy tree, for any comparison

 (9) REPORT            Findings + Refusals + Uncertainty + InstrumentFingerprint + NormPack id
```

**Stage 4 is where most tools go wrong, so it is worth the arithmetic.** Concatenating a
brand's copy is algebraically identical to a length-weighted mean:

```
concat_pct = 100·Σhᵈ / Σwᵈ = Σ (wᵈ/Σwᵈ)·pctᵈ      ← length-weighted
unweighted = (1/D)·Σ pctᵈ                          ← equal weight per document
```

On a realistic asset mix (hero 12w, blurb 45w, subject line 8w, blog 1,800w, press release
620w) the unweighted mean was **6.77× the concatenated value**, because the 1,800-word blog is
72.4% of the blob but 20% of the unweighted mean — and long assets are systematically the least
voice-bearing, so length-weighting weights *against* the construct. Worse, it can reverse a
client-facing conclusion: a constructed but entirely realistic Simpson case has Brand A beating
Brand B on social (6.00 vs 5.50), on longform (1.50 vs 1.00) and on the unweighted channel mean
(3.75 vs 3.25), yet losing on the concatenated blob (1.71 vs 5.29). Concatenation is therefore
available only as an explicitly-labelled `corpus_pooled_rate`, answering a different question,
never as the default.

Note also that this is why document *count* is gated separately from word count: composite
indices converge as 1/√documents, not 1/√words. Five blog posts (4,500 words) gives a worse
`cdi` interval than fifty product descriptions of the same total length. And LIWC's own norm
corpus concatenates within author for Blogs/Emails/Tweets — its `Tweets` column has mean
WC = 4,442 — which is one more reason its columns cannot be our baseline even in principle.

---

## 6. Dictionary and lexicon handling

### 6.1 The licence tiers, and what is bundled

| Tier | Contents | Bundled in the wheel? |
|---|---|---|
| **GREEN — ship** | spaCy 3.8.14 (MIT) + `en_core_web_sm` 3.8.0 (**model artifact MIT**; trained on OntoNotes 5 which Explosion licensed commercially, ClearNLP conversion guidelines, WordNet 3.0 — verified from the installed `meta.json`); our authored closed-class marker lists (we hold the copyright; released Apache-2.0); `vaderSentiment` 3.3.2 (MIT) lexicon only; our own norm pack BVN-1 (our data; CC BY 4.0) | **Yes** |
| **AMBER — fetch on demand, never bundled** | Brysbaert/Warriner/Kuperman concreteness (37,058 words + 2,896 MWEs), age-of-acquisition (30,121), valence/arousal/dominance (13,915) — all "bronze" open access, free to read at the publisher with **no declared licence**; MPQA subjectivity (GPL, upstream host dead) | **No.** `cadence lexicon fetch concreteness` downloads from the publisher, verifies sha256 against a shipped manifest, caches in `user_cache_dir`, and adds the lexicon id + hash to `InstrumentFingerprint`. Absence degrades gracefully: axis A6 is reported as `unavailable(lexicon_not_fetched)`, and nothing else changes. |
| **RED — never, under any circumstance** | Every LIWC dictionary (2001/2007/2015/22); all NRC lexicons (EmoLex, VAD, Emotion Intensity, Hashtag, Words of Warmth — explicitly non-commercial, "Do not redistribute the data"); General Inquirer (academic-only + no-redistribution request, host dead); Loughran-McDonald (academic-only); all Moral Foundations Dictionary variants (MFD 1.0 is "All rights reserved" with no grant); SUBTLEX-US ("free for research purposes"); the LIWC Test Kitchen norms workbook itself (**ships with no licence, copyright or citation text whatsoever** — safe to read, not established as safe to redistribute) | **No, and no code path can load them.** A loader-level denylist on known file signatures and category-name sets, with a test. |

The AMBER decision deserves a note because it costs us the best-validated feature by default.
The alternative — bundle it and cite it, as most academic code does — is a small risk, but the
stance is *zero* licensing risk, and "absence of an explicit permission is a blocker" is the
rule this project adopted. Fetch-on-demand keeps the capability, moves the (already small) risk
to the user who chose to fetch, and — usefully — makes the lexicon a first-class part of the
fingerprint so profiles built with and without it are never silently compared.

### 6.2 The authored lists

Seven closed-class lists, ~1,400 entries total, in `data/markers/`:

| List | ~size | Why a list and not the parser |
|---|---|---|
| `negation_markers` | 30 | Needed alongside the `neg` dependency to catch determiner negation the parser labels `det` |
| `hedges` | 120 | `may`, `could`, `up to`, `generally`, `typically`, `in most cases` — closed-class discourse markers; multi-token, so the parser alone will not do |
| `boosters` | 90 | `definitely`, `always`, `guaranteed`, `never miss` |
| `intensifiers` | 80 | `very`, `extremely`, `incredibly`, `super` |
| `contractions` | 180 | For `contraction_rate` and for the Polaris convention rule |
| `netspeak` | 250 | For register classification, not as a voice claim |
| `vocatives` | 40 | `hey`, `folks`, `friends` — for `reader_address` |

Each entry carries `{term, category, provenance, added_in}`. Each list ships with an
internal-consistency figure computed on the BVN-1 corpus and a two-annotator agreement figure
for the initial authoring pass. Lists are the *only* place a human judgement enters the
instrument, so they are the only place that gets an annotation protocol.

### 6.3 The reference format

Our own, documented, plain text — deliberately not `.dic`. LIWC's legacy `.dic` format is fully
and publicly specified in the LIWC2001 manual and has been independently reimplemented under
MIT, so the *format* is unencumbered while the word lists are not. But adopting it invites
exactly the mistake this design forbids: someone pointing the tool at a LIWC dictionary. The
loader rejects `.dic`/`.dicx` files with a typed error naming the licensing reason.

---

## 7. Baselines and norms — the highest-leverage component in the design

### 7.1 Why this is the load-bearing part

Holding the observed value constant and changing only the reference register moves the typical
variable by a **median of 2.82 z**, and by 8.14 z for the formality composite. The same copy at
first-person-singular 3.0% reads as 97th percentile against NYT or 1.5th percentile against
transcribed conversation. Register alone explains 62.6% of the variance in LIWC's own formality
composite, 55.4% of `pronoun`, 44.3% of `article`; median η² = 0.264 across 117 variables. And
the function-word family that stylometry recommends is simultaneously **the most
register-loaded** part of the instrument — the vendor's own manual says so: "every corpus in
Table 3 has its own unique linguistic fingerprint. This is particularly apparent when looking
at the four summary variables and function word categories."

Therefore: **baseline choice dominates every downstream modelling decision combined.** No
amount of statistical sophistication compensates for a mismatched reference.

And there is no off-the-shelf answer. None of LIWC's 15 registers is marketing copy — verified
by enumeration and by grep: `press release` returns zero hits, `advertis` returns only the
`allure` description, `brand` returns only a surname. Its workbook publishes means and SDs only,
never distributions, and its corpus "cannot be made publicly available". Even if we could use
those numbers, our instrument computes different numbers (§4.2). **The register-matched
marketing baseline must be built. It does not exist publicly, and building it is worth more
than every modelling refinement in this document.**

### 7.2 BVN-1: the Cadence norm pack

Six strata, each from a named source with a verified licence, each computed by our own pinned
instrument, each published with full empirical quantiles.

| Stratum | Source | Licence | Register it anchors | Target size |
|---|---|---|---|---|
| `product_marketing_web` | Landing pages, README hero copy, feature pages and docs sites of **permissively-licensed** open-source projects (MIT/Apache-2.0/BSD), harvested from a curated project list | Per-project MIT/Apache/BSD; text is part of the licensed repo or the project's own site under the same terms | **The closest licence-clean analogue to product marketing copy that exists.** Developer-tool marketing is real marketing. | ≥3,000 docs / ≥2M words |
| `corporate_self_description` | SEC EDGAR full-text API, "Item 1. Business" and "Item 7. MD&A" sections of 10-K filings | **U.S. government work, public domain** | Formal institutional self-description — the brand talking about itself at maximum formality | ≥2,000 docs / ≥5M words |
| `public_sector_service_copy` | GOV.UK content via its public content API | **Open Government Licence v3.0** (permits commercial use with attribution) | Plain-language institutional web copy — the plain-English pole, and a real professional voice guideline in force | ≥3,000 docs / ≥2M words |
| `institutional_press` | European Commission press releases and news (EU reuse Decision 2011/833/EU, CC BY 4.0) plus U.S. federal agency releases (public domain) | **CC BY 4.0 / public domain** | The press-release register that LIWC has zero coverage of | ≥2,000 docs / ≥2M words |
| `encyclopedic_reference` | Wikipedia / Wikinews article text | **CC BY-SA 4.0** | The neutral-reference pole, and a well-understood external anchor | ≥3,000 docs / ≥3M words |
| `conversational_web` | Stack Exchange data dump (**CC BY-SA 4.0**) post bodies, and open-licensed forum archives | **CC BY-SA 4.0** | The informal pole, needed so the formality axis has a real low end | ≥3,000 docs / ≥3M words |

**Common Crawl is refused for the shipped pack.** Its terms of use grant only "a limited,
non-assignable, non-transferable, non-sublicensable, non-exclusive, limited license", reserve
"all other rights", note that crawled content "may be subject to separate terms of use … from
the owners", permit termination "at any time and for any reason", and shift broad indemnity onto
the user for derivative and AI uses. That is not zero licensing risk. It remains available as an
opt-in **local-only** stratum for users who want to build private norms (`cadence norms build
--stratum custom`), which never ships and never enters BVN.

Because BVN-1 mixes CC BY-SA sources, the **norm pack is published under CC BY-SA 4.0** and the
software under Apache-2.0, with the pack as a separately-versioned data artifact. This avoids
the question of whether aggregate statistics over a ShareAlike corpus are a derivative work, by
simply complying rather than arguing.

### 7.3 What a NormPack contains

```
norms/bvn-1/
  manifest.json          # pack id, version, licence, instrument fingerprint it was built with
  strata/<name>/
    census.json          # documents, words, length distribution, retrieval dates, source hashes
    quantiles.parquet    # per feature: 99 empirical quantiles + median + MAD + IQR
    psychometrics.json   # internal consistency, split-half r, test-retest r, N_req per feature
    covariance.npz       # Ledoit-Wolf shrinkage covariance on the retained feature set
    components.npz       # frozen PCA/EFA solution (k = 8–15), ONE solution, never per-client
  eta_squared.json       # per-feature variance share attributable to stratum
  refusals.json          # features BVN-1 declares unreportable at any N, with the reason
```

Three properties that matter:

1. **Empirical quantiles, not mean/SD.** Required, not stylistic: 55 of 111 analogous LIWC
   variables have SD > mean and 85 of 111 have `mean − 2SD < 0`. Any normal-theory percentile is
   invalid, and the tool refuses to compute one.
2. **`N_req` per feature is regenerated from the pack, not hardcoded.** The threshold is
   `SE(N) ≤ signal/3` where signal is the between-stratum SD, with the empirically-calibrated
   burstiness factor **K = 1.26** — measured, not assumed: LIWC's Yelp corpus is 1,000 reviews
   restricted to exactly 100 words (mean 99, SD 1.33), which holds length constant and gives the
   directly observed SD across independent 100-word texts; the ratio of observed to binomial SE
   has median 1.26 (p10 1.05, p90 1.62) across 110 percentage variables. So `N_req` scales by
   ~1.6, not by the ~7 that pooled design effects would suggest. This is a case where the
   verification phase made the constraint *softer* and the design records the corrected number.
3. **`eta_squared.json` is a refusal mechanism.** A feature whose between-stratum η² exceeds a
   threshold is blocked from cross-channel comparison at the API level, not warned about.

### 7.4 Register matching, and refusing

`norms/register.py` classifies each document's channel from structural evidence (source type,
document length distribution, netspeak rate, punctuation profile, block structure) and maps it
to a stratum. If a brand's channel matches no stratum with sufficient confidence, the normalised
surface is **refused** — `RegisterUnmatched(channel, nearest_strata, confidence)` — and only
raw rates with intervals plus within-brand comparisons are returned. Silently substituting a
pooled all-strata baseline is exactly the median-2.82-z error, so it is not a fallback; it is a
typed error.

---

## 8. Data model

Written as `pydantic` v2 (2.13.4) models for validation at the ingest and API boundary, with
frozen `dataclasses` for the hot inner loop. Every model is schema-versioned.

```python
# instrument/fingerprint.py
@dataclass(frozen=True, slots=True)
class InstrumentFingerprint:
    cadence_version: str            # "0.4.2"
    schema_version: int             # 3
    spacy_version: str              # "3.8.14"
    model_name: str                 # "en_core_web_sm"
    model_version: str              # "3.8.0"
    model_sha256: str
    excluded_components: tuple[str, ...]      # ("ner",)
    tokenizer_config_hash: str      # hash of every frozen rule in §4.2
    segmenter_config_hash: str
    cleaning_config_hash: str
    marker_lists: Mapping[str, str]           # list name -> content sha256
    fetched_lexicons: Mapping[str, str]       # lexicon id -> content sha256
    feature_registry_hash: str
    axis_specs_hash: str

    @property
    def id(self) -> str: ...        # 16-hex digest of the whole thing

    def assert_comparable(self, other: "InstrumentFingerprint") -> None:
        """Raise IncomparableInstruments with a field-level diff. Never warns."""
```

```python
# corpus/model.py
class Channel(StrEnum):
    WEB_LANDING = "web_landing"; WEB_PRODUCT = "web_product"; DOCS = "docs"
    BLOG = "blog"; EMAIL = "email"; SOCIAL_SHORT = "social_short"
    PRESS = "press"; IN_PRODUCT_UI = "in_product_ui"; AD = "ad"

class Document(BaseModel):
    id: str                          # sha256(normalised_text + fingerprint.id)
    brand: str
    channel: Channel
    published_at: date | None        # required for history comparison; None blocks it
    source: SourceRef                # uri, retrieved_at, http_status, raw_sha256
    text: str                        # post-clean, pre-parse; the exact measured string
    raw_text: str | None             # retained for audit if store_raw=True
    block_boundaries: tuple[int, ...]         # char offsets injected as sentence breaks
    cleaning_events: tuple[CleaningEvent, ...]   # what was stripped, and how much
    language: str = "en"

class Corpus(BaseModel):
    id: str
    brand: str
    role: Literal["brand", "competitor", "reference", "candidate"]
    documents: tuple[Document, ...]
    fingerprint: InstrumentFingerprint
    census: CorpusCensus

class CorpusCensus(BaseModel):
    """Computed FIRST, before any feature. Determines what may be asked."""
    n_documents: int
    n_words: int
    words_by_channel: Mapping[Channel, int]
    documents_by_channel: Mapping[Channel, int]
    length_quantiles: Mapping[int, float]
    period_span: tuple[date, date] | None
    register_match: Mapping[Channel, RegisterMatch]
    answerable: AnswerabilityReport   # per-feature and per-question: yes / no + why
```

```python
# stats/estimate.py
class Reportability(StrEnum):
    REPORTABLE = "reportable"
    INSUFFICIENT_WORDS = "insufficient_words"
    INSUFFICIENT_DOCUMENTS = "insufficient_documents"
    UNRELIABLE = "unreliable"                # tier D
    NO_MATCHED_BASELINE = "no_matched_baseline"
    LEXICON_UNAVAILABLE = "lexicon_unavailable"
    SUPPRESSED = "suppressed"                # pack-level refusal

@dataclass(frozen=True, slots=True)
class Estimate:
    feature_id: str
    value: float | None                 # None whenever reportability != REPORTABLE
    ci_low: float | None
    ci_high: float | None
    ci_method: Literal["bca_bootstrap", "none"]
    n_documents: int
    n_words: int
    n_words_required: int
    n_documents_required: int
    reportability: Reportability
    reliability_tier: Literal["A", "B", "C", "D"]
    split_half_r: float | None
    # normalised view — present only when a stratum matched
    robust_z: float | None
    percentile: float | None            # EMPIRICAL, from the stratum ECDF
    norm_stratum: str | None
```

`value` is `None` unless `reportability == REPORTABLE`. That is the type-system enforcement of
the minimum-N rule: an insufficient-data result is **structurally incapable of rendering as a
score**. A documented caveat a rendering layer can ignore is not a safeguard.

```python
# profile/model.py
class BrandVoiceProfile(BaseModel):
    schema_version: Literal[3]
    profile_id: str
    brand: str
    built_at: datetime
    fingerprint: InstrumentFingerprint
    norm_pack: NormPackRef                       # id + version + licence
    census: CorpusCensus

    # per (channel, period) — the ONLY unit a profile is defined on
    cells: Mapping[CellKey, CellProfile]

    # within-brand reference distributions, needed to score new copy honestly
    self_distance_ecdf: Mapping[Channel, tuple[float, ...]]   # doc-to-profile distances
    self_alignment_ecdf: Mapping[Channel, tuple[float, ...]]  # FSA of own docs vs own corpus

    refusals: tuple[Refusal, ...]
    psychometrics: ProfilePsychometrics          # split-half, negative-control result

class CellProfile(BaseModel):
    key: CellKey                                 # (channel, period)
    features: Mapping[str, Estimate]
    axes: Mapping[str, AxisEstimate]
    component_scores: Mapping[str, Estimate]     # frozen k=8-15 solution
    covariance_ref: str                          # which pack covariance was used
```

`CellKey = (channel, period)` is deliberate: there is no brand-level profile, because a
brand-level number requires cross-channel pooling, which is the single most likely way this tool
produces a confidently wrong client-facing claim. A brand-level *summary* exists only as a
labelled aggregation with the channel mix printed alongside it.

---

## 9. Scoring and distance math

### 9.1 The three questions, kept apart

The product answers three questions that are routinely conflated. They are separate operations
with separate math, separate thresholds, and separate refusals.

| Question | Operation | Minimum viable input |
|---|---|---|
| **What is our voice?** | Profile: per-cell feature estimates + axes + component scores, normalised against a matched stratum | ~5,000 words **and** ~25 documents per cell |
| **How do we differ from a competitor / from our own past?** | Cell-to-cell comparison, same channel, high-base-rate features only, hierarchical BH | ~25,000 words per side per cell |
| **Is this new asset on brand, and why?** | Document-to-profile: gated per-feature deviations + FSA + within-brand percentile | The document's own length gates which features participate; below ~200 words only `emphasis` features survive |

### 9.2 Distance

Raw Euclidean on percentages is refused. Four independent reasons, one of them quantitative: in
LIWC's norms a 1-SD move in `Linguistic` contributes 69.2 to squared distance while a 1-SD move
in `mental` contributes 0.0169 — a ratio of **4,100×**. Every "brand fingerprint" radar chart
built on raw Euclidean is a chart of function-word density with decorative extra dimensions.
Plus: redundancy inflation (nested categories count one fact five times), wrong geometry for
proportions (0.1%→0.2% and 50.0%→50.1% contribute identically), and zero mass making the metric
lumpy and outlier-driven.

The pipeline:

```
1. SELECT      retained features = tier A/B, one level of the taxonomy per branch,
               η² below the cross-channel threshold, N_req met. Target 25-35, never 118.
2. TRANSFORM   CLR within sibling sets (which ARE near-closed: pronoun children sum
               to their parent at ratio 1.00, punctuation children 1.00) — NEVER over the
               whole vector, because the full vector is not a closed composition
               (the 111 analogous LIWC percentages sum to 547%, since one word can
               increment ten categories). Secondary: arcsine-root, variance-stabilising.
3. STANDARDISE robust z using the NORM PACK's median and MAD, not the comparison set's,
               so a distance does not depend on which brands happen to be present.
4. DECORRELATE Euclidean in the frozen k=8-15 component space (preferred: components are
               namable and the solution is one frozen artifact), OR Mahalanobis with the
               pack's Ledoit-Wolf shrinkage covariance.
5. DISTANCE    Euclidean in that space + per-feature signed contributions.
6. CALIBRATE   percentile against the pack's or the brand's own distance distribution.
```

Mahalanobis is **refused when reference n < 10p**. Measured by simulation at p = 60, where the
correct mean D² is 60: n = 61 gave 26,700; n = 90 gave 183.4; n = 300 gave 74.5; n = 6,000 gave
60.1. Matching theory `E[D²] = p(n−1)/(n−p−2)`. With p = 30 retained features that is ≥300
reference documents, comfortably ≥600 — which is why the covariance is estimated on the norm
pack (thousands of documents), never on the brand being scored.

### 9.3 FSA — function-set alignment

Language Style Matching is a *published method*, not a dictionary, and its One-to-Many mode
("one text versus the weighted average of the rest of a group") is a literal match for "does
this candidate copy sound like our approved corpus". It touches no LIWC IP. Cadence ships it,
renamed and reimplemented over a clean-room inventory.

Formula, sourced from a peer-reviewed open-access paper that prints it algebraically (Brinberg
& Ram 2021, *J. Communication*, PMC8315721, Eq. 1), with the denominator constant independently
confirmed verbatim by LIWC's own help page ("The 0.0001 in the denominator is there to prevent
dividing by zero"):

```
FSA = (1/K) · Σₖ [ 1 − |π₁ₖ − π₂ₖ| / (π₁ₖ + π₂ₖ + 0.0001) ]
```

Four frozen decisions, each answering a documented trap:

1. **K = 9, and the inventory is ours, derived from spaCy grammar, not from any LIWC list.** The
   nine: definite+indefinite articles; prepositions (ADP); auxiliaries (AUX); coordinating +
   subordinating conjunctions; personal pronouns (PRON+Prs); impersonal pronouns (PRON−Prs);
   adverbs (ADV); negation markers; quantifiers. The published LSM category set is **not
   standardised** — 8-, 9- and 11-category variants all exist in print, and LIWC's own page
   concedes "there are many ways that LSM can be calculated" — so the pack freezes and publishes
   ours, and the docs state that Cadence FSA is **not numerically comparable to any published
   LSM figure**.
2. **Percentile-calibrated before display.** Published LSM values are compressed near the top
   (Borelli et al. observed .84–.91) so a raw 0–1 rendered as a percentage makes every brand
   look 85–90% on-voice. Cadence reports the percentile of the raw FSA against the brand's own
   within-corpus FSA distribution ("further from your voice than 82% of your own past copy").
3. **Per-category component distances always ship, never just the composite.** FSA is symmetric
   in `|a−b|` so the composite says how far, not which way. The signed per-category deltas are
   the actionable output.
4. **It is never the only similarity number, and it is never labelled "how similar this reads".**
   Ireland & Pennebaker found judges' similarity ratings tracked *content* matching and
   explicitly **not** function-word matching. So FSA measures grammar, not perceived similarity,
   and the report says so in the field description. Its compensating virtue is that it is hard to
   game — the same study found participants could not intentionally raise style matching —
   whereas `cdi` and any valence measure are trivially gameable by adding prepositions or
   positive words. That asymmetry matters more here than in any prior LIWC application, because
   marketing copy is written to be measured; the SE literature's blanket dismissal of gaming
   ("organic and not written with the expectation of being psycholinguistically analyzed")
   inverts completely for this register.

### 9.4 The on-brand / off-brand answer, with per-feature WHY

```python
class AssetVerdict(BaseModel):
    document_id: str
    channel: Channel
    profile_id: str
    fingerprint_ok: bool

    participating_features: tuple[str, ...]     # cleared N_req at THIS document's length
    withheld_features: tuple[Withheld, ...]     # feature + reason + n_required

    deviations: tuple[FeatureDeviation, ...]    # the WHY, one row per participating feature
    axis_deviations: tuple[AxisDeviation, ...]
    fsa: FsaResult | None
    self_distance_percentile: float | None      # vs the brand's OWN document distribution

    verdict: Literal["within_range", "outside_range", "indeterminate", "refused"]
    verdict_basis: tuple[str, ...]              # exactly which features drove it
    refusals: tuple[Refusal, ...]

class FeatureDeviation(BaseModel):
    feature_id: str
    observed: float
    brand_median: float
    brand_iqr: tuple[float, float]
    robust_z: float
    ci: tuple[float, float]
    direction: Literal["above", "below", "within"]
    flagged: bool                # |robust_z| > 2 AND CI excludes the brand IQR
    contribution_to_distance: float
    explanation: str             # "3.1% of words are second-person, vs 0.9% (IQR 0.6-1.4)
                                 #  across 412 web_landing documents; 3.4 robust-z above."
```

Design rules for the verdict:

- **`within_range` / `outside_range` is expressed against the brand's own document distribution**,
  not an absolute threshold: "this asset is further from your `web_landing` voice than 91% of
  your own `web_landing` copy". Within-brand within-channel comparison needs the metric only to
  be *reliable*, not *valid*, which makes it the most defensible claim class in the product.
- **`indeterminate` is a normal, frequent outcome** and is rendered with equal visual weight.
  If the participating-feature set is empty or the distance CI straddles the brand's own median,
  the answer is "cannot tell", not a number.
- **`refused` for a tagline.** A 5-word asset has a 20-percentage-point value lattice — most
  categories are not even *representable*, let alone imprecise — so "analyse this tagline's brand
  voice" returns an explicit refusal with the shortfall stated. At 25 words the modal reading of
  nine of ten brand-relevant categories is exactly zero (`conflict` P(zero) = 94.4%,
  `moral` 93.7%, `curiosity` 91.4%, `polite` 88.9%, `certitude` 85.6%, `we` 80.4%, `you` 65.6%).
  At 300 words — a generous landing page — five common categories still read zero more often than
  not. This is a representability failure, not a precision problem, and no confidence interval
  fixes it.
- **No scalar rollup.** The verdict is a set of flags plus one within-brand percentile per
  independent framing. There is no weighted average. The six framings of "on brand" (centroid
  distance, brand classifier, rule compliance, style matching, drift, competitor
  differentiation) answer six different questions and can disagree about the same asset
  simultaneously; averaging them yields a weighted opinion with hidden weights. Note also that
  the one competitor that publishes a formula (Acrolinx: "the average of all the goal scores
  rounded to the nearest whole number") has a score that changes when *configuration* changes
  rather than when the *writing* changes.

### 9.5 Comparison: competitor and history

Both are the same operation with different refusals.

```
REQUIRE  same channel on both sides                    (η² up to 0.64 makes cross-channel invalid)
REQUIRE  ≥25,000 words per side for the cell           (MDD arithmetic below)
REQUIRE  identical InstrumentFingerprint and NormPack
RESTRICT to high-base-rate features (p > 5%)           (everything else is noise at this N)
APPLY    hierarchical BH over the taxonomy tree
REPORT   an interval on the DIFFERENCE, and render overlapping intervals as
         "indistinguishable" — never as a ranking
```

The 25,000-word floor is arithmetic, not taste. Minimum detectable difference
`MDD = 2.80·√2·SE` with per-feature design effect, expressed as a multiple of the feature's
whole between-register SD: at 1,000 words per side **every** variable is > 3.2× (uninformative);
at 25,000 words only the high-base-rate tier drops below 1.0 (`Linguistic` 0.70, `BigWords`
0.66, `you` 0.66, `pronoun` 0.73, `article` 0.82, `function` 0.84), while `tone_pos` is 1.15,
`affiliation` 2.00, `moral` 2.72. Multiplicity: at m = 117 variables and α = .05 the expected
false-positive count is 5.85 with P(≥1) = 0.9975; family-wise correction raises z from 1.96 to
3.52, requiring **3.15× more words**. Cadence's smaller feature set reduces but does not remove
this; the correction is applied over the taxonomy tree, and because the effective dimensionality
is ~7 rather than ~35, treating features as independent is wrong in both directions —
Bonferroni over 35 is too conservative, no correction is far too permissive.

**History comparison additionally requires within-channel windows**, because a brand that moved
from blogs to short social shows enormous "voice drift" that is entirely register. Documents
without `published_at` cannot enter a history comparison at all — the field is required, not
inferred.

**Cross-industry comparison on any `subject_matter` feature is blocked at the API level.** Same
category of business only, where a gap is an editorial choice rather than a restatement of what
the brand sells.

One diagnostic worth shipping because it is cheap and decisive: an **unmasking** check. If two
brands separate on only a handful of features and that separation collapses when those features
are iteratively removed, flag the finding as a probable topic artifact rather than a voice
difference. Koppel et al.'s rabbinic-authors experiment is the precedent: "among common words,
the set of markers of authorial style, regardless of topic, is much larger than the quickly
eliminated set of topic markers."

---

## 10. Uncertainty and reliability reporting

### 10.1 Every number, always

No number leaves the library without: point estimate, BCa bootstrap CI over documents (≥5,000
resamples), `n_documents`, `n_words`, `n_required` for both, reportability enum, reliability
tier, split-half r, norm stratum, and the instrument fingerprint id. The renderers cannot omit
these; the JSON schema requires them and the Markdown/HTML templates fail a snapshot test if
they drop them.

BCa specifically, not percentile bootstrap and not normal theory. Measured coverage of
normal-theory 95% CIs on a 70%-zero variable: 0.759 at n = 10, 0.840 at n = 20, 0.915 at
n = 100. The bootstrap does not rescue small n either (0.755 at n = 10) — its virtue is
respecting the zero floor, returning 0.000 where the normal CI returned −0.078. So the honest
position is: **below 25 documents no interval is trustworthy and the tool says so**, and the
bootstrap is used above that because it stops producing impossible bounds.

Also: Pearson r is refused on any feature with > 20% zeros. Measured, one outlier collapsed
Pearson from 0.118 to 0.041 (a 65% reduction) on an 87%-zero variable while Spearman moved
0.001. Spearman with a bootstrap CI is the default correlation everywhere.

### 10.2 Reliability tiers

Computed on BVN-1, published in the pack, not transcribed from any vendor table:

| Tier | Criterion | UI treatment |
|---|---|---|
| **A** | split-half r ≥ .85 **and** internal consistency ≥ .80 | Full prominence; may be the sole basis of a recommendation |
| **B** | split-half r ≥ .70 | Shown, secondary weight |
| **C** | split-half r ≥ .55 | Shown only on request; cannot be the sole basis of any recommendation |
| **D** | below that, or η² above the cross-channel threshold, or `N_req` unattainable | Suppressed from the report; visible only in `cadence diagnose` |

One carve-out, learned from LIWC's own tables: **closed-class function-word categories are
exempt from the internal-consistency criterion.** LIWC's `article` has Cronbach's α = 0.12 and
KR-20 = 0.61 with three keywords, and `they` 0.69 with seven — both artifacts of tiny closed
sets, not unreliability; both correlate r = 1.00 across LIWC versions with large base rates. A
naive reliability gate would suppress the instrument's best variables. The carve-out is
explicit in the registry (`closed_class: true`) and those features are tiered on split-half
alone.

Note that internal consistency is not the same thing as the reliability of the score we report;
LIWC publishes only the former and reports no test-retest or split-half for any category. We
publish both, and split-half is the gating statistic.

### 10.3 What the report says about itself

Every report carries a `Refusals` block, rendered as prominently as the findings, listing each
question that was not answered and why. And a plain-language `Limitations` section generated
from the actual run, not boilerplate — e.g. "3 of 6 axes were computed; `concreteness` requires
a fetched lexicon which is not present; `commitment` is reported at tier C because split-half
r = 0.61 on this channel; no `ad` stratum matched so all `ad` numbers are raw rates only."

The single most important sentence in that block, shipped verbatim, is the vendor's own honest
statement about what validation can and cannot establish: "One should not necessarily expect
self-report questionnaires and LIWC scores of the same constructs to correlate strongly or, in
some cases, even at all." Cadence measures *lexical and syntactic realisation* of voice; human
raters measure *perceived* voice; these are related but distinct constructs and a moderate
correlation is the expected outcome, not a failure. What is unacceptable is skipping the
measurement and asserting the relationship — which is empirically what the field does: of 43
papers applying LIWC in software engineering, 26 conducted no formal evaluation of its output
and 29 acknowledged no limitations at all.

---

## 11. Storage format

### 11.1 On disk

```
.cadence/
├── config.toml                       # project config; hashed into the fingerprint
├── instrument.lock                   # resolved fingerprint; `cadence verify` checks it
├── cache/
│   ├── docs/<sha256[:2]>/<sha256>.parquet     # parsed DocBin blobs (store_user_data=True)
│   └── features/<fingerprint>/<sha256>.parquet
├── corpora/<corpus_id>/
│   ├── manifest.json                 # sources, retrieval dates, http status, raw hashes
│   ├── documents.parquet             # id, brand, channel, published_at, text, offsets
│   └── census.json
├── profiles/<profile_id>/
│   ├── profile.json                  # CANONICAL: the whole profile, human-readable
│   ├── features.parquet              # per-document feature counts (the audit trail)
│   └── provenance.json               # metric -> citation, for this exact profile
└── reports/<report_id>.{json,md,html}
```

**Two formats, on purpose.**

- **JSON is canonical for profiles and reports.** They are the contract, they are diffable, they
  are reviewable in a pull request, and a client-facing number should be readable without a data
  stack. Canonicalised (sorted keys, fixed float repr) so that two identical runs produce
  byte-identical files — which is what makes the CI mode meaningful. Serialised with `orjson`
  3.11.9, validated against a shipped JSON Schema.
- **Parquet is for the per-document feature matrix** (`pyarrow` 25.0.0, Apache-2.0), because it
  is columnar, typed, compressed, and reads into `polars` 1.43.1 (MIT) or `pandas` 3.0.5 for any
  analysis the user wants to do themselves. Crucially, it stores **counts and denominators, not
  percentages**, so a denominator rule change is recomputable without re-parsing a corpus.

**No database in v1.** `duckdb` 1.5.5 (MIT) is an optional `[analysis]` extra that reads the
Parquet in place; it is not a storage layer. A SQL schema is a v2 decision, and inventing one
now would fix a data model that validation is likely to change.

### 11.2 Reproducibility guarantees

1. Every artifact records the `InstrumentFingerprint` and `NormPackRef` it was built with.
2. `profile.json` from the same corpus + fingerprint + pack is byte-identical. Bootstrap uses a
   seeded `numpy.random.Generator` (PCG64) with the seed derived from `hash(corpus_id +
   feature_id)` — so results are deterministic without being fragile to document ordering.
3. `cadence verify <profile>` re-derives the fingerprint from the live environment and reports a
   field-level diff. In CI this is a gate.
4. Comparing artifacts with different fingerprints raises `IncomparableInstruments`. There is no
   `--force`. A tokenizer change is a measurement change; the honest response is to rebuild both
   profiles, and the tool makes that the only path.

---

## 12. Interface surface

### 12.1 Library (the primary surface)

```python
import cadence as cd

corpus = cd.ingest.from_sitemap(
    "https://brand.example/sitemap.xml",
    brand="acme", channel=cd.Channel.WEB_LANDING,
)

census = corpus.census()
print(census.answerable.summary())   # what CAN be asked, before anything is computed
# → formality: yes (18,400 words / 212 docs across 1 channel)
# → concreteness: unavailable (lexicon not fetched)
# → competitor comparison: NO (needs 25,000 words in web_landing; have 18,400)

profile = cd.profile.build(corpus, norms="bvn-1")
verdict = cd.score.document("New homepage hero copy…", profile=profile,
                            channel=cd.Channel.WEB_LANDING)
report  = cd.report.build(profile=profile, verdict=verdict)
```

Design rules: no global state, no implicit network I/O (fetching is always an explicit call), no
mutable singletons, everything picklable, `Estimate`/`Refusal` are frozen slots dataclasses so the
inner loop is cheap. `py.typed` ships and `mypy --strict` passes in CI.

### 12.2 CLI

`cyclopts` 4.22.2 (Apache-2.0) rather than typer, so that Cadence does not inherit the
typer/click resolution problem it already has to pin around for spaCy, and so the CLI dependency
tree stays independent of spaCy's.

```
cadence census      <corpus…>                         # ALWAYS runs first; prints answerability
cadence ingest      --brand acme --channel web_landing --sitemap URL
cadence profile     build   <corpus>  --norms bvn-1
cadence profile     show    <profile> [--tier A,B] [--json]
cadence score       <file|-> --profile P --channel web_landing [--explain]
cadence compare     <profile-a> <profile-b> --channel web_landing
cadence history     <profile> --channel blog --window 2025Q1:2026Q2
cadence norms       list | show | build | fetch
cadence lexicon     fetch concreteness | aoa | vad
cadence verify      <artifact>                         # fingerprint / pack / schema check
cadence diagnose    <profile>                          # tier C/D, refusals, negative control
cadence provenance  [metric]                           # citation for every shipped metric
cadence ci          --profile P --changed-files …       # exit-code gate
```

Two CLI-specific commitments. `census` refuses to be skipped: `profile build` runs it and aborts
on a hard shortfall rather than producing a mostly-refused profile. And **exit codes are
semantic**: `0` pass, `1` off-brand finding, `2` refused (insufficient data), `3` incomparable
instrument, `4` config/licence error. A CI pipeline must be able to distinguish "your copy is
off-brand" from "we could not tell", because treating those the same is how a gate gets disabled.

### 12.3 CI mode — the shippability argument

```yaml
# .github/workflows/voice.yml
- run: pip install 'cadence[ci]==0.4.2'
- run: python -m spacy download en_core_web_sm
- run: |
    cadence ci --profile .cadence/profiles/acme-web.json \
               --changed-files "$(git diff --name-only origin/main… -- 'content/**/*.md')" \
               --fail-on outside_range --annotate github
```

Behaviour on a changed content file:

- Below the length floor for every participating feature → **exit 2**, an annotation saying which
  features were withheld and what length they need. Never a fabricated score.
- Above it → per-feature deviations as inline GitHub annotations at the relevant line where the
  feature is localisable (exclamation marks, passive clauses, hedges, long sentences are all
  localisable; rate-based features are file-level).
- Fingerprint mismatch → **exit 3** with the diff. The profile must be rebuilt; the check does
  not silently pass.

This is the whole reason for the open stack. A LIWC-based tool cannot do this at all: the CLI is
academic-only, requires the GUI or a licence-server sidecar phoning home, and allows **three
lifetime reactivations per serial** — so ephemeral containerised CI is impossible regardless of
what the licence says. The Receptiviti path can run in CI but makes every commit a billable live
API call with a permanent runtime dependency by contract, and forbids persisting the very
thresholds a gate needs.

### 12.4 HTTP API (optional extra)

`FastAPI` 0.141.1 + `uvicorn` 0.52.0 under `[api]`. Endpoints mirror the CLI. Three properties:
`POST /score` is stateless and never persists submitted text; every response carries
`fingerprint`, `norm_pack`, and the `refusals` array; and the OpenAPI schema is generated from
the same pydantic models as the library, so the three surfaces cannot drift.

**Not shipped in v1:** any dashboard. A radar chart of 35 numbers is exactly the artifact that
manufactures spurious insight from a ~7-dimensional signal, and once it exists someone will
screenshot a tier-C number without its interval. The HTML report is the visual surface, and it
renders refusals with the same weight as findings by construction.

---

## 13. Performance envelope

Measured on this machine (macOS arm64, 16 CPUs, Python 3.12.11, spaCy 3.8.14,
`en_core_web_sm` 3.8.0):

| Configuration | Throughput |
|---|---|
| Full pipeline, real prose | **7,365–8,646 tok/s** (stable 8,442–8,837 across three corpora) |
| `exclude=["ner"]` | 14,706–14,794 tok/s |
| `exclude=["ner","lemmatizer","attribute_ruler"]` | 17,369–17,491 tok/s — **not usable**, we need `pos_`/`morph` from `attribute_ruler` |
| senter only | 21,501 tok/s |
| blank + sentencizer | 383,293 tok/s |
| `PhraseMatcher`, 20,166 patterns | 0.47 s build, **7,010,779 tok/s** match |
| Prefix trie over `token.norm_` | 2,568,949 tok/s |
| `Matcher` with per-stem REGEX | **3,332 tok/s — never do this** |

Design point: **`exclude=["ner"]` is the only safe speed lever**, worth ~1.7×. `n_process` made
throughput *worse* in every configuration tested (7,676–8,705 against an 8,442–8,837 baseline)
because macOS uses spawn, and `nlp.pipe(n_process=4)` at module level crashes demanding an
`if __name__ == "__main__"` guard. `batch_size` barely mattered (8,157–8,508 across 8→256). So:
single-process by default, `batch_size=64`, and parallelism at the **corpus** level (a process
pool over document shards with a proper entry guard), never inside `nlp.pipe`.

Derived budget at ~14,500 tok/s with NER excluded:

| Workload | Words | Cold | Warm (cache hit) |
|---|---|---|---|
| Single asset scored against a profile (CI hot path) | 300 | **< 120 ms** incl. process start amortised | < 10 ms |
| One brand channel cell, minimum viable | 5,000 | ~0.5 s | ~50 ms |
| Full brand profile, 25 k words / 200 docs | 25,000 | ~3 s | ~0.3 s |
| Brand + 3 competitors at comparison threshold | 100,000 | ~12 s | ~1 s |
| One norm stratum build | 3,000,000 | ~6 min single process; ~1 min on 8 shards | n/a |
| Full BVN-1 build (6 strata, ~17M words) | 17,000,000 | ~35 min on 8 shards | n/a |

**Hard budgets, enforced by `pytest-benchmark` 5.2.3 in CI:** the 300-word CI hot path must stay
under 250 ms warm-start including bootstrap, and a full 25 k-word profile build under 10 s.
Bootstrap is the second cost centre — 5,000 BCa resamples × 35 features is vectorised in numpy
over a `(documents × features)` matrix, so it is a single matmul-scale operation, measured in
tens of milliseconds, not a Python loop.

Memory: `en_core_web_sm` is 12 MB on disk, ~200 MB resident with the pipeline loaded. Documents
are streamed through `nlp.pipe`; only counts are retained. A 17M-word norm build peaks under
2 GB per shard.

---

## 14. Test and validation strategy

### 14.1 Test layers

| Layer | What | Tooling |
|---|---|---|
| **Characterization** | The measured divergences from `00b` become assertions: `BigWords` 20.51% vs 34.48% under the two tokenizations, the 4-line headline stack segmenting to 4 sentences (WPS 2.00) under our block rule, `:)` counted as a word, `n't` counted as a negation marker, `BUY NOW` tagging correctly after case normalisation, `"Why wait?"` **not** classified imperative. These fail loudly if a dependency upgrade moves the instrument. | `pytest` 9.1.1 |
| **Golden fixtures** | ~60 hand-labelled snippets covering passive/imperative/question/fragment/hedge/negation-scope, with expected counts. Includes every known failure mode as an explicitly-expected failure: adjectival passive as a false positive, "Made in Italy." as a miss, "No refunds" determiner negation as a miss, `unhelpful` as a miss. **Tests encode the ceiling, so nobody later "fixes" a documented limit and silently changes the instrument.** | `pytest` + `syrupy` 5.5.3 |
| **Property** | Rates ∈ [0,100]; sibling shares sum to parent within float tolerance; CI contains the point estimate; `value is None` ⟺ `reportability != REPORTABLE`; `Estimate` round-trips through JSON; concatenation order does not change an unweighted cell estimate; robust-z sign flips when observation and reference swap | `hypothesis` 6.164.0 |
| **Statistical (self-testing)** | Simulate a corpus from a known generative model; assert BCa coverage ≥ 0.93 at n ≥ 25 documents; assert the empirical false-positive rate under hierarchical BH is ≤ α; assert Mahalanobis is refused at n < 10p | `pytest` + `numpy` |
| **Negative control (a CI gate, not a study)** | Split one brand's own corpus randomly into halves labelled `X-a` and `X-b`, run the full comparison. **The tool must report zero significant differences after hierarchical BH.** If it finds differences between a brand and itself, the multiplicity control has failed and the finding rate *is* the false-positive rate. This is the single most valuable test in the suite. | `pytest`, seeded, on a fixture corpus |
| **Refusal** | One test per entry in §15: assert the typed error, assert `value is None`, assert the renderer cannot produce a number. Refusals are features and regress like features. | `pytest` |
| **Provenance** | Walk the registry; fail if any shipped metric lacks a provenance record, cites a source marked `unverified`, or has a name matching the construct blocklist | `pytest` |
| **Licence** | Fail if any file under `data/` lacks a licence record; fail if any AMBER/RED lexicon signature appears in the wheel; `pip-licenses` gate on the dependency tree | `pytest` + CI |
| **Performance** | The §13 budgets | `pytest-benchmark` 5.2.3 |

### 14.2 Human ground truth — how we actually get it

This is the part that cannot be skipped, because the stance is "validate against human judgment
instead of against LIWC". Without it, Cadence is a plausible-looking number generator, and the
verified findings supply a precise cautionary parallel: in the SE literature, 26 of 43 papers ran
no evaluation at all and 29 acknowledged no limitations, "relying instead on its established
reputation".

**Stage 1 — Codebook (2 weeks, no annotation yet).** Write explicit definitions for 8 attributes
before any rating: formality, directness, reader-orientation, enthusiasm, hedging, concreteness,
sentence-rhythm variability, plus **two discriminant controls** with no hypothesised linguistic
signature (e.g. "trustworthy", "innovative") that the tool should *fail* to predict. Each
attribute gets a one-sentence definition, two anchored examples per scale point, and an explicit
"not this" contrast. Note that "playfulness/humour" is **deliberately excluded**: NN/g measured
only the *attempt* at humour, Mailchimp's own "dry, straight-faced, subtle" humour is by
construction lexically invisible, and metaphor/irony detection is not a capability this stack has.

**Stage 2 — Asset sample (300–500 assets).** ≥15 brands × ≥3 channels, **crossed not nested**, so
channel effects are separable from brand effects. Every asset must meet the §7 length thresholds
for the features being validated — validating on assets the tool refuses to score is incoherent.
Sourcing: public brand copy for the human study (fair-use excerpts for internal research, never
redistributed), plus the open-licensed strata for anything shipped.

**Stage 3 — Blinding, verified not assumed.** Strip logos, brand names, product names, URLs.
Then **test whether raters can identify the brand above chance**; if they can, the blinding
failed and the ratings measure brand reputation, not voice. Target: ≤ chance + 10 pp.

**Stage 4 — Two panels, two tasks.** ≥5 raters per asset on a 7-point Likert per attribute,
**plus** a forced-choice pairwise task on the same assets yielding a Bradley-Terry latent scale
(pairwise is more reliable than absolute rating, and Likert-vs-BT agreement is itself a validity
check, target Spearman ≥ .70). Two **separate** panels — professional copywriters and
target-audience-representative naive raters. If they disagree, that is a finding about which
voice the tool should model, not noise to average away (target inter-panel r ≥ .60; below .40,
report them as two constructs). Attention checks and per-rater order randomisation throughout.
Recruitment: Prolific for the naive panel; a recruited copywriter panel for the expert one.

**Stage 5 — IRR gates, applied before any correlation is computed.**

| Quantity | Target | Hard floor (drop the attribute) |
|---|---|---|
| Krippendorff α (ordinal), per attribute | ≥ .80 with bootstrap q(α<.80) < .05 | ≥ .667 with q(α<.667) < .05 |
| ICC(2,k) lower bound of 95% CI | ≥ .75 ("good") | ≥ .50 |
| Human test-retest ICC (10% re-rated after ≥2 weeks) | ≥ .70 | — |

Following Hayes & Krippendorff's own framing: **report the bootstrap CI and q at α_min, never a
point α.** And a hard rule — an attribute failing its floor is **dropped from validation, not
"validated with caution"**. If humans cannot agree what an attribute means, no correlation with
any feature is interpretable in either direction. Implementation note: the `krippendorff` PyPI
package is GPL-3.0, so it goes in the dev/validation environment only, never in the shipped
wheel — α is computed in the validation harness, and the resulting numbers (not the code) ship in
the norm pack.

**Stage 6 — Convergent validity, computed within channel.**

| Level | Target |
|---|---|
| Minimum shippable | Spearman ρ ≥ **.30** for ≥ 4 of 8 attributes, BCa CI excluding 0, **within channel** |
| Good | ρ ≥ **.45** for the majority |
| Investigate for leakage | ρ ≥ .75 |
| **Discriminant controls must NOT be predicted** | ρ ≤ .20, else the pipeline is picking up something we do not understand |

Two non-negotiables here. First, **within channel** — the LIWC2001 tables show `Insight`
dropping from r = .73 between-condition to .23 within-condition once between-group variance is
removed; setting targets on between-group correlations means setting targets we will later have
to quietly relax. Second, **report incremental validity over word count and words-per-sentence
alone.** A metric that only recovers "long copy is formal" adds nothing, and length is the single
most likely confound. Partial out both and re-report.

The targets are set slightly above LIWC's stated judge-vs-score band of .15–.30 on the reasoning
that brand copy is *deliberately engineered* to project a voice — the signal is intentional and
amplified rather than incidental. That reasoning is a hypothesis, and if the study lands inside
.15–.30 the correct response is to say so and narrow the product's claims, not to move the goalposts.

**Stage 7 — Known-groups validity.** A panel of ≥20 marketers, independent of the annotation
panel, nominates brand pairs they agree (≥80% consensus) are voice-*different* plus controls
they agree are voice-*similar*.

| Target | Value |
|---|---|
| AUC, distance discriminating different vs similar pairs | ≥ **0.80** |
| AUC floor (below = not shippable) | 0.70 |
| Rank correlation, tool distance vs human-judged dissimilarity | ρ ≥ .55 |
| **False-separation rate** (pairs humans call similar that the tool flags as different, post-BH) | ≤ **10%** |

That last row carries the most weight: **a tool that separates everything separates nothing.**

**Stage 8 — Stability.** Split-half within brand-channel (target ρ ≥ .80 for tier A); temporal
holdout, months 1–6 vs 7–12, **same channel** (tier A within ±1 robust-z, no significant
differences post-BH for a brand with no known repositioning); **known-change detection** on
brands with a documented rebrand — sensitivity reported, because without it a tool that always
says "no change" scores perfectly on the other two tests; and the decisive one,
**cross-channel-self vs within-channel-other**: the same brand in two channels must be more
similar to itself than to other brands in the same channel. Report the ratio; target < 1.0.
That single number is the cleanest available answer to "is this brand voice or is this register?"
and it should be printed on the front page of the validation report.

**Stage 9 — Error audit in-register.** Manually audit a sample of high-hedge and
high-negation-marker assets and quantify the miscoding rate in *marketing copy specifically*.
That number has never been published for this register, and marketing copy is unusually dense in
irony, wordplay and idiom — dictionary methods' worst case. Publish it.

### 14.3 What validation cannot establish, stated in the shipped docs

It cannot establish that Cadence measures brand personality, that a high score predicts
commercial outcomes, that a brand's copy determines how it is perceived (Xu et al. found the
brand's own channel was the significantly weakest of three predictors), or that any attribute
correlation is causal. It also cannot fix the irreducible limits: no adjectival-passive
disambiguation, no morphological negation, no irony, no metaphor, and — a documented
consequence of institutional authorship — **no literature at all on what committee editing does
to a stylometric signal.** An OpenAlex search for exactly that returned zero results. This tool
occupies precisely that gap, and the honest statement is that the gap is unmeasured.

---

## 15. What Cadence REFUSES to claim, and refuses to compute

Enforced as typed errors and `None` values, tested one-per-entry, not documented as guidance.

### 15.1 Claims refused

1. **Any trait predicated of the brand as an agent** — warm, confident, sincere, authentic,
   trustworthy, innovative, bold. No psyche exists; the validated instrument (Aaker) is
   perceiver-side by construction.
2. **Anything named or derived from Analytic, Clout, Authentic or Tone.** Those four are
   vendor-proprietary and non-reproducible, so a same-named field computed our way is a
   misrepresentation *independent of licensing*.
3. **Any status, power, confidence or leadership measure.** No honest open answer exists, and
   the construct as instrumented ranks screenwriters' invented movie dialogue 22.6 points above
   speeches actually delivered on the floor of Congress.
4. **Any authenticity, honesty, transparency or deception measure.** Tautological on prepared
   copy; the underlying classifier is 61%/67% two-class; the vendor has itself walked back the
   deception reading; and `honest` was the second-worst-predicted trait (R² = 0.18) in the one
   study that tried predicting brand traits from text.
5. **LIWC comparability, at any fidelity, in any wording.** Measured 13.97-point `BigWords` and
   2× `WPS` divergence from tokenization alone, before dictionaries. The string "LIWC-22" appears
   in Cadence's materials only in the negative — in this refusal list.
6. **Emotional resonance, virality, or engagement prediction.** Berger & Milkman's driver is
   physiological *arousal*; we ship no arousal dimension; and no dictionary handles negation
   scope well enough to make a valence claim on copy dense in "no hidden fees".
7. **Cross-channel comparison of anything normalised.** Register η² reaches 0.64. Blocked at the
   API level, not warned about.
8. **Cross-industry comparison on any subject-matter feature.** Same category of business only.
9. **A single composite brand-voice score.** Six non-equivalent framings; averaging them yields
   hidden weights, and every scalar in this design is conditional on a unit of analysis, a
   baseline stratum, a transform, a reliability tier and a minimum-N gate. A single number strips
   all five conditions and is therefore not a measurement.
10. **Any claim that a feature *is* a brand-voice dimension.** No published crosswalk exists. The
    axes are declared aggregations with citations, not discovered constructs.
11. **Perceived stylistic similarity from FSA.** Judges' similarity ratings tracked content
    matching and explicitly not function-word matching.
12. **Causality anywhere.** Every finding is descriptive and correlational, and the renderer's
    language templates contain no causal verbs.

### 15.2 Computations refused

13. Scoring an asset below the length floor for every participating feature. Explicit refusal
    with the shortfall, never a caveated number — at 5 words the value lattice is 20 percentage
    points wide, which is a representability failure, not imprecision.
14. Reporting any feature below its per-feature `N_req` at the observed (words, documents).
    `value is None`, enforced by type.
15. Building a profile from < ~5,000 words **or** < ~25 documents per cell. Both gates, because
    composites converge as 1/√documents.
16. Concatenating across channels and calling the result the brand's voice. Available only as an
    explicitly-labelled `corpus_pooled_rate` answering a different question.
17. Normalising without a named, matched stratum. Silently substituting a pooled baseline is a
    median-2.82-z error, so it is a typed error, not a fallback.
18. Converting a z to a percentile via the normal CDF for any rate feature. Empirical quantiles
    or nothing.
19. Summarising a skewed rate by mean ± SD. Median + IQR + BCa.
20. Mahalanobis with reference n < 10p. (Measured: 26,700 where 60 is correct, at n = 61, p = 60.)
21. Raw Euclidean on untransformed percentages. (4,100× scale imbalance.)
22. Pearson r on any feature with > 20% zeros.
23. Uncorrected multiple comparisons, or generating narrative prose from an uncorrected finding,
    or running all features and reporting the winners.
24. Fitting a per-client factor solution and comparing its scores across clients. One frozen
    solution, or no components.
25. Comparing artifacts with differing instrument fingerprints or norm packs. No `--force`.
26. Loading any `.dic`/`.dicx` file, or any file matching a known RED-lexicon signature.
27. Emitting client output while the negative control fails.
28. Reporting any tier-D feature, or letting a tier-C feature be the sole basis of a recommendation.

### 15.3 Things deliberately NOT measured, and why

| Not measured | Why not |
|---|---|
| `moral`, `reward`, `power`, `affiliation`, `achieve`, `prosocial`, `allure` | 46% of the analogous instrument is referential-topic; these behave as industry classifiers (`food` 6.07× in restaurant reviews). Suppression, not control. Costs us everything that sounds interesting to a strategist. |
| `insight`, `cause`, `certitude`, `tentat`, `discrep` | Would require authoring open-ended semantic lists with no validation — the exact worse-LIWC failure. Also the categories whose LIWC-vs-judge correlations collapse hardest under the stringent within-condition test (Insight .73 → .23, Discrep .53 → .20, Tentat .49 → .21). |
| `lack`, `memory`, `fulfill` | Unmeasurable at any realistic corpus size (403k–513k words required); analogous categories have Cronbach's α of 0.03 and 0.04. |
| Humour / playfulness | The measurable thing is the *attempt*, not the humour; good brand humour is dry and lexically invisible; irony/metaphor detection is out of scope. |
| Arousal | No open, commercially-usable arousal norm exists (NRC-VAD is non-commercial). Refusing it is what stops the virality overclaim. |
| Sentiment as a headline number | Negation scope is only partially solvable; marketing copy is negation-framed; the whole class is trivially gameable. Polarity markers exist as `commitment` inputs only, never as a "sentiment score". |
| Anything about a *writer* rather than a *text* | High formality and high style-matching are both confounded with male gender and higher socioeconomic status in their own validating studies. Scoring people is a fairness exposure with no offsetting benefit. |
| Non-English | Machine-translating into English normalises exactly the function-word style being measured. |

---

## 16. Build effort

**Walking skeleton — 3 weeks, one engineer.** Ingest (HTML + Markdown) → frozen instrument →
axis A1 `formality` + axis A3 `emphasis` only → a single norm stratum (`public_sector_service_copy`,
because GOV.UK's content API is clean, licence-unambiguous under OGL v3.0, and register-relevant)
→ census + min-N gates + BCa intervals → profile JSON → `cadence score` with per-feature
explanation → CLI + CI exit codes. Every refusal in §15 that applies to those two axes is
implemented. This is genuinely useful on its own: formality is the best-supported dimension by
four independent lines of evidence, and `emphasis` is the only axis measurable on short copy.

**Full v1 — 4 to 5 months, one to two engineers**, plus a separately-budgeted validation study.

| Stream | Effort | Notes |
|---|---|---|
| Instrument + features (6 axes, 35 features) | 4 weeks | The syntax features are cheap; the frozen tokenization tests are where the time goes |
| Ingest breadth (sitemap, feeds, docs, PDF/DOCX, social exports) | 3 weeks | Mostly boring; the block-boundary work is the interesting part |
| BVN-1 norm build (6 strata, ~17M words) | 5 weeks | Licence verification per stratum is a third of this |
| Stats layer (BCa, gates, hierarchical BH, transforms, distance, FSA) | 4 weeks | |
| Profile / compare / score / report | 4 weeks | |
| CLI + CI + API | 2 weeks | |
| Test + provenance + licence gates | 3 weeks | Concurrent |
| **Human validation study** | **8–10 weeks elapsed**, ~$12–20k panel cost | Runs in parallel from month 2; **v1 does not ship without it** |

Critical path is the norm build and the validation study, not the code. That is the correct shape
for a measurement instrument, and it is the strongest signal that this design is honest: the
expensive parts are the parts that make the numbers mean something.

---

## 17. Credibility without the LIWC name

The obvious objection: LIWC's name *is* the credibility, and without it a client asks why they
should believe any of this. Five answers, in descending order of strength.

1. **We publish the norms; they cannot.** LIWC's reference corpus "cannot be made publicly
   available", four of its variables are non-transparent, and its raw-to-percentile transform is
   undisclosed. Cadence's norm pack is rebuildable from `norms/build/` by anyone, every quantile
   is inspectable, and every score decomposes to matched tokens. **Auditability is a stronger
   credibility story than provenance**, and it is the one story LIWC structurally cannot tell.
2. **Our refusals are the credential.** Any competitor will return a moralisation score for a
   tagline. Cadence returns a refusal with the arithmetic. In a market where exactly one vendor
   publishes any formula at all — Acrolinx, "the average of all the goal scores rounded to the
   nearest whole number", a score that moves when configuration changes rather than when writing
   changes — a documented refusal list is genuinely differentiating rather than merely defensive.
3. **We cite primary literature, not a brand.** Every metric traces to a named paper with a
   locator: the CDI to Pennebaker et al. 2014 (CC BY, formula verbatim); concreteness to
   Packard & Berger 2020 (r = 0.71 against three hypothesis-blind judges, ICC(2,3) = 0.86);
   present-tense certainty to Packard, Berger & Boghrati 2023 (>500,000 reviews); second-person
   address to Cruz et al. 2017; the formality axis to Xu et al. 2016's published β coefficients;
   sample-size floors to Eder 2015. `cadence provenance` prints the whole chain. Note that
   Packard & Berger's validity coefficient is *higher than anything in LIWC's own manual*, which
   states its affect-vs-self-report correlations "typically range from .05 to .40, averaging
   around ~.15 to ~.20".
4. **We validate against humans and publish the failures.** LIWC's credibility rests on decades
   of correlations with self-reports at r ≈ .15–.20. Cadence's will rest on a preregistered study
   against blinded human raters with Krippendorff-gated attributes, discriminant controls that
   must *fail*, and a published cross-channel-self ratio. If an axis misses its target, that ships
   in the norm pack metadata as tier C or D. A vendor that publishes its own failed axis is more
   credible than one that publishes nothing.
5. **We run in CI on every content change.** The competing instrument cannot: academic-gated CLI,
   licence-server sidecar, three lifetime reactivations per serial. Being usable is itself a
   credibility argument — a measurement nobody can run on every commit does not get run.

The honest weakness in this story: none of it is a substitute for a name a CMO already knows, and
the first six months of selling this will be harder than selling "powered by LIWC". That is a
real cost of the stance and it is the right cost to pay, because the alternative is either a
licence violation or a $1,000/month permanent runtime dependency that contractually forbids
persisting the norms this product *is*.

---

## 18. Open questions this design cannot settle

1. **Does Xu et al.'s "the brand's own copy is the weakest signal" generalise beyond Twitter?**
   Their brand-authored channel was 680,056 tweets averaging 14.0 words — near the noise floor.
   Long-form website copy might do materially better and nobody has tested it. This is
   simultaneously the strongest evidence against the product's premise and the finding most
   vulnerable to a length confound. **The validation study must answer it, and it is the single
   biggest determinant of whether v1 ships.**
2. **Do the six axes survive factor analysis on real brand copy?** The PCA that recovered
   formality as PC1 was on LIWC's registers, which contain no marketing text. The axes of
   variation *within* commercial copy may differ. The design keeps axes as declared aggregations
   precisely so that this is a recalibration rather than a rewrite.
3. **How much does committee editing attenuate a stylometric signal?** No literature exists —
   verified null result. Estimable from our own data (variance within a brand across authors vs
   across brands), and worth publishing.
4. **What are the real base rates in marketing copy?** Every `N_req` in the design uses base
   rates from a corpus containing zero marketing text. Recomputing them on BVN-1 is the
   highest-value single follow-up, and it is a mechanical consequence of the norm build.
5. **Is `public_sector_service_copy` too plain to anchor commercial marketing?** GOV.UK is
   deliberately plain-English. It may sit at one extreme of the formality axis rather than in the
   middle of the marketing distribution. Mitigated by the developer-marketing stratum, unresolved
   until measured.
6. **The GPL question for the validation harness.** `krippendorff` (GPL-3.0) and `pingouin`
   (GPL-3.0) are dev-only, which is fine, but if α computation ever needs to run inside the
   shipped product it must be reimplemented. Flagged so it is a decision rather than a surprise.
