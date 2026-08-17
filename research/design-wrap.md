# Assay — a measurement laboratory wrapped around a rented instrument

**Design stance:** LIWC-22 is the instrument. We buy the licence, we treat official output as
ground truth, and we never reimplement the dictionary. spaCy supplies only what LIWC cannot
produce: syntax, passivity, modality, sentence structure, negation scope. Everything is
optimised for scientific defensibility and comparability with the published literature.

**Product name:** Assay. Python distribution `brand-voice-assay`, import name `assay`.
An assay is a quantitative measurement of a sample against a reference standard performed with
a calibrated instrument. That is exactly what this is, and the name forbids the thing that
kills these products — inventing constructs.

---

## 0. Thesis, in one paragraph

Every brand-voice tool on the market fails in the same place: it computes numbers whose
provenance nobody can defend. This design makes the opposite bet. The dictionary half of the
measurement is *rented from the rights-holder and never touched* — no word lists in the repo,
no reimplementation, no shadow formulas, not even a private cross-check, because the licence
forbids the cross-check and the stance makes it unnecessary. The tool's entire value is in the
four things around the instrument that the instrument does not do: ingest with a frozen and
recorded tokenisation, a register-matched baseline, honest interval arithmetic, and a
syntactic layer that measures what brand guidelines actually say ("use active voice", "be
direct", "don't hedge"). The bet is that *defensibility is the product*, and that a tool which
refuses to answer half the questions asked of it, loudly and with the shortfall stated, is
worth more than one that answers all of them with noise.

The cost of this bet, stated up front so it cannot be discovered later: a permanent paid
runtime dependency at a published floor of **$1,500/month with a non-refundable three-month
minimum**, a per-analysis cost that is either **~$3 or ~$1,200 depending on a contract
amendment we do not yet have**, no offline dictionary scoring ever, and a schema in which the
brand-voice numbers are legally required to be destroyed if the subscription ends.

---

## 1. What Assay refuses to claim — read this first

This list is normative. It is enforced by the type system and by CI, not by documentation.

**Refused constructs (never computed, never named, never displayed):**

1. **`clout` and `authentic`.** Dropped from the schema entirely — not renamed, not caveated,
   not hidden behind a flag. We pay for them under the licence and we throw them away.
   Justification: in the vendor's own published norms, `Clout` ranks Movies (77.73) and TAT
   invented stories (77.38) *above* U.S. Congressional speeches (55.10) on a variable the
   vendor defines as "relative social status, confidence, or leadership". `Authentic` is a
   tautology on this genre — the vendor now defines low Authentic as exactly "prepared/
   pre-written speeches and socially cautious text", which is the definition of brand copy;
   NYT already floors at 28.90. A caveat next to a number labelled "Authenticity: 22/100"
   gets screenshotted without the caveat.
2. **Any reimplementation of any LIWC summary variable, including CDI/Analytic.** Even though
   CDI has a complete unit-weighted formula in an open-access primary source (Pennebaker et al.
   2014, PLOS ONE 9:e0115844) and reproduces the published register ordering at r = 0.998, we
   do not ship it. Two reasons, and the second is decisive. (a) The stance: reimplementation is
   what we are refusing. (b) The licence: measuring our reimplementation's fidelity against
   licensed output is simultaneously "using Scores to evaluate a Derivative Scoring System"
   (Terms §3(c)), "extracting operational learnings from outputs" (§3(h)), and a "benchmark
   analysis" barred from *retention* (§3(i)). **There is no lawful path to validating a
   reimplementation, therefore an unvalidated reimplementation is all anyone can ship, therefore
   we ship none.** The licence forces the stance; the stance is not merely a preference.
3. **Brand personality on any named dimension** — no Sincerity, Excitement, Competence,
   Sophistication, Ruggedness, warmth, trustworthiness, authority, playfulness. Aaker (1997) is
   a perceiver-side survey instrument (42 traits, 15 facets, 5-point Likert, n = 9,910); no
   crosswalk from lexical features to those dimensions has ever been validated. A field named
   `warmth` ships an untested hypothesis as a fact.
4. **A single composite "Brand Voice Score."** The six formal framings of "on brand" (centroid
   distance, brand classifier, rule compliance, style matching, drift, competitor
   differentiation) answer six different questions and can disagree on the same asset at the
   same time. Averaging them produces a weighted opinion with hidden weights. Acrolinx is the
   only vendor that publishes a formula and it is an unweighted mean over user-configured goals
   — a number that moves when configuration changes rather than when the writing changes.
5. **Any per-asset voice verdict below the gate.** "Analyse this tagline's brand voice" returns
   a structured refusal. At N = 25 words the value lattice for a percentage variable is 4.00
   points wide and the modal reading of nine of ten brand-relevant categories is exactly zero
   (`conflict` P(zero) = 94.4%, `moral` 93.7%, `we` 80.4%). At N = 5 it is 20 points wide. This
   is a representability failure, not imprecision, and no confidence interval rescues it.
6. **Arousal, virality, persuasiveness, conversion lift.** Berger & Milkman's virality finding
   is about physiological arousal, not valence; the licensed instrument has no arousal
   dimension. Citing that literature next to a positive-tone number is a misattribution.
7. **`allure` as a persuasion measure.** The vendor sources it to advertising research, but its
   exemplars are `have, like, out, know`, it peaks in Conversations (11.59) and floors in NYT
   (2.91), and its register eta² is 0.550. It behaves as an informality marker. Casual speech
   is not more persuasive than the New York Times. Stored, never interpreted.
8. **`lack`, `memory`, `fulfill`** — suppressed unconditionally at every corpus size. Required
   N is 403,310 / 476,672 / 512,884 words; their internal consistency is α = 0.03 and 0.04.
9. **Cross-channel voice comparison.** Blocked at the API level, not warned about in a
   footnote. Register alone explains 62.6% of `Analytic`'s variance, 55.4% of `pronoun`, 44.3%
   of `article`; holding the text constant and changing only the baseline register moves the
   median variable by 2.82 z. A TikTok caption and a whitepaper are not comparable.
10. **Cross-industry comparison on content categories.** Disabled by default. `food` runs 6.07x
    its grand mean in restaurant reviews and `politic` 6.38x in Congressional speeches while
    function words stay within 0.85–1.19x on the same corpora. Comparing a cosmetics brand to
    enterprise software on "emotionality" partly measures the product category.
11. **Numerical comparability with any published LIWC finding for our syntactic layer.** The
    spaCy features are ours; they have no LIWC counterpart and no literature norms.
12. **Comparability across our own releases when the instrument identity, tokeniser, or spaCy
    model changes.** Profiles carry a fingerprint and the comparison API refuses across
    fingerprints rather than silently rebasing.

**Refused claims about the instrument itself:**

- We do not write the string "LIWC-22" anywhere customer-facing until Receptiviti confirms in
  writing that the API serves the LIWC-22 dictionary. Every public signal says LIWC2015: the
  v2 OpenAPI spec contains only `liwc15` and `liwc_extension` and no `liwc22` key anywhere in
  884 lines; the framework docs say "approximately 6,400 words" against LIWC-22's 12,000+;
  the docs say `cried` is in five categories against LIWC-22's ten; the official Python
  client's own quick-start output uses `liwc.analytical_thinking` while its worked example uses
  `liwc15.*` field names. Until confirmed, the product string is
  **"LIWC (Receptiviti API v2, framework key `liwc15`)"** and the profile records the identity
  the API actually returned.
- We do not claim the four summary variables are measurements. They are percentiles against a
  corpus the vendor states "cannot be made publicly available", their algorithms are
  undisclosed ("the summary variables are the only non-transparent dimensions in the LIWC-22
  output"), and the vendor publishes their scale range four incompatible ways (0–100, 1–99,
  1–100, 0–1). We never hardcode a range; we read it from the response and record it.
- We do not claim validity above the instrument's own published ceiling: LIWC affect categories
  correlate with self-reported affect at "typically .05 to .40, averaging around ~.15 to ~.20",
  and with judges' ratings at ".15 to .30".

---

## 2. Licensing posture

### 2.1 The only commercial path

The LIWC-22 EULA (19 Apr 2024) forecloses every other option, and it names our product shape
explicitly: "You should not assume your use is non-commercial simply because you are not
selling access to the LIWC program **or a product or service built around the LIWC program**."
It forbids sharing "the LIWC application or any of its components" (sentence 1 defines the
dictionaries as components), forbids "use for any derivative works … for any purpose", defines
processing data for outside parties as commercial, and shifts the burden of ambiguity onto the
licensee. The LIWC2015 Operator's Manual adds "Any commercial use of the LIWC dictionaries is
forbidden."

Therefore:

- **No academic licence is purchased for this work at any price.** The academic tier is the only
  one that ships the pipeline-ready CLI, and it is precisely the tier that forbids a product
  built around LIWC. Independently, the FAQ caps a serial at three lifetime
  deactivations/reactivations, which makes containerised deployment impossible regardless of
  the terms.
- **The commercial path is a Receptiviti API subscription**, sales-gated, LIWC as a Core
  framework at $1,000/month on top of a $500/month base, three-month non-refundable minimum.
  Under §2 of the Terms this expressly licenses building "Your Applications", §3(b) exempts
  product use from the no-distribution rule to the extent the application relies on the API,
  and "Permitted Conditioning Use" allows Scores "as external input features, conditioning
  variables, or control signals in downstream systems". Brand/marketing is a vendor-marketed
  use case with a published customer testimonial.
- **The subscription is a permanent runtime dependency by contract.** The General prohibition
  bars any use "where such use reduces or eliminates your functional reliance on the API".
  There is no architecture in which Assay computes a dictionary metric without a live call.

### 2.2 The three providers, and why the abstraction is not hedging

```
assay.instrument.Provider              (protocol)
├── ReceptivitiProvider                the only production path; live HTTP, metered
├── LiwcCliProvider                    academic-licence-holder validation only; refuses
│                                      to run unless config asserts a non-commercial,
│                                      academically-licensed context AND the run is tagged
│                                      research_only=True, which poisons every downstream
│                                      artifact with a non-shippable flag
└── NoInstrumentProvider               CI/offline; raises on any dictionary request, so the
                                       offline build structurally cannot emit a dictionary
                                       metric — there is no fallback to guess with
```

The abstraction exists for exactly three reasons, none of them "keeping options open":
(1) the CI/offline build must be able to exercise the whole pipeline without a paid call and
without a silent fallback; (2) a licence-holding researcher validating the desktop-vs-API
tokenisation gap (nine documented divergences: URLs, hashtags, punctuated numbers, parentheses,
bigrams, titles, OtherP, ellipses, hyphens/apostrophes; plus API scores are 0–1 while desktop
is percentages) needs a path that cannot be confused with the product path; (3) provider
identity is a first-class part of the measurement fingerprint, so it must be a named object.

There is no `OpenLexiconProvider`. Adding one would be the hedge.

### 2.3 What the licence takes away from the design

| Terms clause | What it kills | Design response |
|---|---|---|
| §3(h) no "extracting and/or reusing heuristics, thresholds or other operational learnings from outputs" | Persisted baselines, persisted thresholds, persisted norms | §9: live baseline re-derivation, cache off by default |
| §3(c) no using Scores to "train, fine-tune, supervise, reward, evaluate … any Derivative Scoring System" | Any learned model, any fitted weights, any calibration against Scores | §10: all math is non-learned, closed-form, published; `scikit-learn` is deliberately absent from the dependency set so nobody is tempted |
| §3(i) no performing, publishing **or retaining** benchmarks | Internal LIWC-vs-alternatives comparisons, fidelity studies, this research programme's own benchmark artifacts | No benchmark module ships; §18 validation measures the *product's* discrimination against human labels, never the instrument against a competitor |
| §12(d) destroy all artifacts generated using Scores on termination | Long-lived profiles | §16: schema partitioned into survivable and perishable halves; `assay purge --reason=termination` |
| Restricted Areas rep & warranty (EU/EEA/California personal information), $50 aggregate liability cap, full indemnity | Any user-generated-text feature | §17: ingest classifies authorship; provider refuses third-party text absent a named legal signoff |
| No support entitlement (§5); Updates "may adversely affect how Your Applications communicate with the API" at your cost | Assuming a stable contract | §13: response schema is validated, not assumed; unknown fields are recorded, missing expected fields fail loudly with the instrument fingerprint in the error |

---

## 3. The finding that reshapes the whole design

I verified this session, from the vendor's own worked example, that **custom norming does not
re-norm LIWC proportional scores.**

The `receptiviti` Python client's documented "Special Cases" example scores one text under the
`written` and `spoken` contexts, then selects the first ten columns *that differ*. Every one of
the ten is `big_5.*` — `extraversion, active, assertive, cheerful, energetic, friendly,
sociable, openness`. No `liwc*` column appears. The custom-norming documentation confirms the
mechanism: the first-pass endpoint "establishes the norms **from our base measures, LIWC and
SALLEE**", and the second pass "takes the normed base measures from step 1 to enable us to
establish the formulas that make up our normed scores, i.e., Big 5, Drives, etc." LIWC is the
*input* to norming, not an output of it. It is filed under "Proportional Frameworks"; the
norming documentation names only Big 5, Needs and Values, DISC and Fast-and-Slow as normed.

Consequence: **the vendor cannot supply a register-matched baseline for the metrics we care
about.** The single most load-bearing control available to this design — worth more than every
downstream modelling decision combined, since baseline register choice alone moves the median
variable 2.82 z with the text held constant — has no vendor-supported implementation. And
LIWC's own 15 published registers contain zero marketing, advertising, product or brand copy,
so the published norms cannot supply it either.

So the baseline must be derived by us from Scores, which §3(h) appears to forbid persisting.
That tension is the design's central problem and §9 resolves it at a stated price.

---

## 4. Metric inventory, with traceability

Every shipped metric traces to a verified finding. Field names describe the measurement, never
the construct. Namespaces: `instrument.*` (vendor Scores, vendor's own field names verbatim),
`syntax.*` (spaCy), `style_match.*` (LSM), `conformance.*` (deterministic rules),
`corpus.*` (ingest facts).

### 4.1 Voice family — the only family permitted to carry a voice claim

Permitted because these are the style-bearing variables (Tausczik & Pennebaker: style words are
~500 of ~100,000 vocabulary items yet ~55% of all words used, and "reflect *how* people are
communicating"); constrained to within-channel comparison because they are simultaneously the
most register-loaded region of the instrument (the vendor's own manual: the register
fingerprint "is particularly apparent when looking at the four summary variables and function
word categories").

| Field | Source | Traceable to |
|---|---|---|
| `instrument.function_words`, `pronoun`, `personal_pronouns`, `impersonal_pronouns`, `i`, `we`, `you`, `shehe`, `they`, `articles`, `prepositions`, `auxiliary_verbs`, `conjunctions`, `adverbs`, `negations`, `quantifiers`, `determiners` | licensed run | 36-variable style family; function words 16–86% relative accuracy loss under topic shift vs 96–349% for content bag-of-words (Sapkota et al., COLING 2014) |
| `instrument.all_punctuation`, `period`, `comma`, `question_mark`, `exclamation`, `apostrophe`, `other_punctuation` | licensed run | The only variables measurable on short copy: `AllPunc` N_req 1,290, `Exclam` 1,641. Also PC3 of the norm matrix (expressive punctuation, 13.4% variance) |
| `instrument.big_words`, `dictionary_coverage`, `word_count`, `words_per_sentence` | licensed run | Structural; `BigWords` register eta² 0.632, so channel-stratified only |
| `instrument.focus_past`, `focus_present`, `focus_future` | licensed run | Present-vs-past tense increases perceived helpfulness/persuasion via certainty (Packard, Berger & Boghrati 2023, >500k reviews); KR-20 .98/.96/.92 |
| `instrument.analytical_thinking` | licensed run, **vendor field name verbatim** | The only summary variable with a primary-source formula and independent convergent support: prepositions up / personal pronouns down predicts Competence (b = .16 corporate, .12 secure) and Sophistication (b = −.20 upper-class) in Xu et al. 2016, n = 219 brands, 10,950 survey responses; and it is PC1 of LIWC's own norm matrix (28.5% variance, registers ordered Applications/Speeches/NYT → SOC/Conversations). Aligns with the NN/g formal-vs-casual axis brand teams already use. Reported as a vendor percentile, never as a measurement |
| `instrument.emotional_tone` | licensed run, **vendor field name verbatim** | Published two-term basis (posemo − negemo, Cohn et al. 2004). Ships with a permanently attached defect note at the data-model level: the instrument enumerates 247 negated phrases against ~8 negation words and has no parser-level negation scope, so "no hidden fees" and "never worry again" bias this upward *on this genre specifically*. Also r = 0.84 with its 2015 predecessor, i.e. borderline non-transferable across versions |
| `style_match.composite`, `style_match.components[9]` | computed from licensed Scores | Language Style Matching, `1 − |π₁ₖ − π₂ₖ| / (π₁ₖ + π₂ₖ + 0.0001)` averaged over K categories (Brinberg & Ram 2021 Eq. 1; constant confirmed on the vendor's LSM help page). Our K is **frozen at the vendor's own documented 9**: personal_pronouns, impersonal_pronouns, articles, auxiliary_verbs, adverbs, prepositions, conjunctions, negations, quantifiers — taken verbatim from the official client's worked example, which is the closest thing to a canonical list, since 8-, 9- and 11-category variants are all in print and the vendor concedes "there are many ways that LSM can be calculated". This is Permitted Conditioning Use: a published method over Scores as input features, demonstrated by the vendor itself |

### 4.2 Syntax family — what the instrument structurally cannot produce

This is spaCy's entire remit. It exists because brand guidelines talk about syntax ("use active
voice", "be direct", "don't hedge") and no dictionary can reach it. Measured separation on
purpose-built samples was near-total: passive 0% vs 100%, imperative 80% vs 0%, modal 0% vs
20%, question 0% vs 100%.

| Field | Recipe | Known limits, shipped as metadata |
|---|---|---|
| `syntax.passive_rate` | any token with `dep_ ∈ {nsubjpass, auxpass, csubjpass, agent}`, **denominated over finite-verb sentences only** | Irreducible precision ceiling: adjectival passives ("The door is closed.") parse identically to true passives. Misses verbless fragments ("Made in Italy.") and reduced participials by design. 2 mismatches on a 22-case probe |
| `syntax.imperative_rate` | ROOT `tag_ == VB`, no nominal subject, no MD/TO aux child, **and** sentence does not end in `?`, **and** no WRB/WP in the pre-root span | The last two conjuncts are a fix for a confirmed false positive: "Why wait?" → ROOT `wait`(VB), no nsubj → classified imperative |
| `syntax.modal_rate` | `tag_ == "MD"` | Robust and cheap. Caught may/might/could/should/would exactly. Semi-modals ("have to", "need to") are **not shipped** — the naive aux+TO recipe returned empty and the corrected version is untested |
| `syntax.question_rate` | last non-space token is `?` | 0 mismatches on the probe |
| `syntax.verbless_fragment_rate` | sentence has no finite verb | Not a defect metric — a genuine and highly brand-relevant stylistic feature ("Faster checkout. Zero fees."), *and* the denominator correction that makes passive/imperative rates honest |
| `syntax.negation_scope_rate` | `dep_ == "neg"` + `head.subtree` span | The one thing a dictionary fundamentally cannot compute. Documented misses: determiner negation ("No refunds" → `No` is `det`) and morphological negation ("unhelpful", "impossible" carry no signal at all) |
| `syntax.sentence_length_median`, `_iqr`, `_p90` | over injected block boundaries | Reported as a distribution, never a mean: the median is not additive, and `WPS` has the lowest register eta² (0.016) of any variable, so it is nearly channel-free and therefore unusually informative |
| `syntax.subordination_rate`, `syntax.dependency_distance_mean` | `dep_ ∈ {mark, advcl, ccomp, xcomp}`; mean |i − head.i| | No literature norms. Reported as descriptive only |

Model: `en_core_web_sm` 3.8.0, deliberately. Upgrading to `lg` buys TAG_ACC 97.29 → 97.38 and
DEP_LAS 89.92 → 90.21 for 370 extra MB, and SENTS_F actually *drops* 90.68 → 90.62. `trf` has
the **worst** sentence segmentation of the four (SENTS_F 88.56) while having the best parse
(DEP_LAS 93.84) — it would degrade sentence-length metrics to improve syntactic ones, which is
not a straightforward upgrade and is offered as an opt-in only for `syntax.*` with an explicit
fingerprint change.

### 4.3 Subject-matter family — stored, relocated, never called voice

The 52 referential-topic categories (`food`, `politic`, `money`, `work`, `health`, `tech`,
`leisure`, `religion`, …) are **suppressed from the voice surface and relocated to a
`subject_matter` report**, because suppression removes the confound where statistical control
only attenuates it. Cross-industry comparison is disabled by default; same-category-of-business
contrasts are permitted, where a gap is a real editorial choice rather than a restatement of
what the brand sells.

Accept the cost out loud: this deletes everything that sounds interesting to a strategist —
`moral`, `prosocial`, `reward`, `affiliation`, `power`. In the decisive matched-register test
(NYT vs Congressional Speeches — both formal, prepared, professionally edited, institutionally
authored, differing mainly in subject matter) style variables move 0–10% while topical
variables move 2–6x (`leisure` 5.7x, `food` 4.3x, `tech` 2.5x). Median coefficient of variation
across registers is 0.26 for 19 style variables vs 0.63 for 24 topical ones.

### 4.4 Mixed family — stored, no voice claim, not displayed in the profile

Cognition, Affect and Conversational categories plus `tentat`/`discrep`/`certitude`. Excluded
because their content/style split is confounded and because in brand copy the hedging
categories are legal review artifacts ("may", "could", "up to"), not epistemic uncertainty —
and Tausczik & Pennebaker assign `discrepancy` no psychological correlate at all (the appendix
cell is blank).

The Conversational block gets one job and it is a good one: **it ships as an automatic register
classifier** that enforces the channel stratification in §4.1. `Conversation` eta² 0.607,
`assent` 0.628, `filler` topicality 10.26x — it is a channel detector, so we use it as one.

### 4.5 Reliability gating

Every instrument field carries a reliability tier from the manual's published KR-20 (available
for 102 categories, range 0.57–1.00; 60 at ≥.90, 22 in .80–.90, 11 in .70–.80, 9 below .70).
Cronbach's α is never used as a gate — the vendor states it "tends to sorely underestimate
reliability in language categories", and `determiners` has α = −0.19 with KR-20 = 0.95.

**Mandatory carve-out:** closed-class function-word categories are exempt from the KR-20 gate.
`article` has KR-20 = 0.61 purely because it has three keywords that barely intercorrelate
(α = .14), yet it correlates r = 1.00 with its 2015 counterpart and is the single most
theoretically central variable in the design. A naive reliability gate suppresses the
instrument's best variables. `they` (0.69, seven keywords) is exempt for the same reason.

`polite` is held out of every threshold and every displayed comparison until the workbook's
0.386-vs-0.47 discrepancy against its own Total column is resolved. It is a tempting warmth
proxy and it is currently unquantified.

---

## 5. Package and module structure

```
brand-voice-assay/
  pyproject.toml
  src/assay/
    __init__.py
    fingerprint.py          InstrumentFingerprint, TokenizerFingerprint, ProfileFingerprint
    errors.py               InsufficientData, GateFailure, IncomparableFingerprint,
                            RestrictedContentRefused, QuotaExhausted, InstrumentContractDrift

    ingest/
      source.py             Source protocol; SourceKind enum; authorship classification
      web.py                HTML → BlockDocument (block-structure preserving)
      docs.py               PDF (pypdf), DOCX (python-docx), plaintext, CSV/JSONL
      social.py             export-file readers; no scraping, no platform APIs
      normalize.py          the frozen instrument-preparation pipeline (§7.2)
      blocks.py             BlockDocument, Block, BlockKind, sentence-boundary injection
      manifest.py           IngestManifest: per-document provenance, hashes, counts

    corpus/
      model.py              Document, Corpus, Channel, CorpusStats
      store.py              content-addressed Parquet store + DuckDB catalogue
      sampling.py           bag-of-words excerpting, stratified draws, doc-count gating

    instrument/
      protocol.py           Provider protocol; ScoreRequest, ScoreResponse, RawScores
      receptiviti.py        ReceptivitiProvider: httpx transport, quota ledger, retries
      liwc_cli.py           LiwcCliProvider: subprocess, research_only=True poison flag
      none.py               NoInstrumentProvider
      quota.py              WordLedger: pre-flight reservation, hard stop, audit log
      schema.py             response validation; unknown-field capture; drift detection
      cassette.py           recorded raw responses; perishable-artifact registry

    features/
      registry.py           FeatureSpec: name, family, source, n_req, kr20, tier, claim_scope
      families.py           VOICE / SUBJECT_MATTER / MIXED / SUPPRESSED partition
      syntax.py             spaCy component + Doc extensions
      pipeline.py           the spaCy pipeline factory (frozen config)
      thresholds.py         N_req table REGENERATED from norms/, never hardcoded

    stats/
      estimate.py           Estimate (the type that cannot render as a bare number)
      interval.py           calibrated binomial, Wilson, cluster SE, BCa bootstrap
      multiplicity.py       hierarchical Benjamini–Yekutieli over the category DAG
      compositional.py      CLR restricted to closed sibling sets
      distance.py           per-feature deviation, robust scale, LSM, unmasking gate
      agreement.py          Krippendorff alpha, ICC(2,k) — implemented, not imported (GPL)
      dimensionality.py     participation ratio, PCA on the reference matrix

    baseline/
      protocol.py           Baseline protocol
      live.py               LiveBaseline: re-derived per analysis (default)
      cached.py             CachedBaseline: requires config.amendment_reference
      published.py          PublishedRegisterBaseline: LIWC's 15 registers, read-only,
                            fallback-of-last-resort, always flagged register_mismatch

    profile/
      model.py              VoiceProfile, FeatureEstimate, Suppression, Provenance
      build.py              corpus → profile
      compare.py            profile vs profile (brand/competitor/history)
      score.py              asset vs profile; returns Verdict | Refusal
      drift.py              within-channel time series

    report/
      render.py             Jinja2 → markdown/HTML; interval-aware, refusal-aware
      explain.py            per-feature WHY: contribution, direction, interval, reliability
      claims.py             the claim allowlist; every rendered sentence maps to a claim id

    cli.py                  typer app
    service.py              optional FastAPI surface
    config.py               pydantic-settings; legal gates are required fields, not defaults

  norms/
    liwc22_norms.csv        vendor-published register means/SDs (read-only reference)
    LIWC-22...xlsx          source workbook
    reference/              our built marketing-register reference corpora manifests
  tests/
    characterization/       the tokenisation probes, promoted
    property/               hypothesis: coverage, refusal invariants, closure invariants
    contract/               provider schema contracts against recorded cassettes
    validation/             human-label discrimination harness
```

Deliberate absences: no `lexicons/`, no `dictionaries/`, no `models/` for learned weights, no
`scikit-learn`. A CI test fails the build if any file under `src/` matches
`*.dic|*.dicx|*categories*.tsv|*lexicon*` or if `import sklearn|torch|transformers` appears.
The absence is a load-bearing architectural statement: **there is nothing in this repository
that could be mistaken for a reimplementation, and nothing that could be fitted to Scores.**

### 5.1 Dependencies, pinned to versions verified 2026-07-30

```toml
requires-python = ">=3.12,<3.14"

dependencies = [
  "spacy>=3.8.14,<3.9",              # 3.8.14 is current; NO 4.x release exists
  "click>=8.1,<9",                   # 8.4.2 — MANDATORY EXPLICIT PIN, see below
  "en_core_web_sm==3.8.0",           # via url; not on PyPI
  "pydantic>=2.13,<3",               # 2.13.4
  "pydantic-settings>=2,<3",
  "polars>=1.43,<2",                 # 1.43.1, MIT — our compute layer
  "pyarrow>=25,<26",                 # 25.0.0, Apache-2.0 — the interchange boundary
  "duckdb>=1.5.5,<2",                # 1.5.5, MIT — query layer over Parquet
  "numpy>=2.5,<3",                   # 2.5.1
  "scipy>=1.18,<2",                  # 1.18.0
  "statsmodels>=0.14.6,<0.15",       # BSD; multipletests(method="fdr_by")
  "httpx>=0.28.1,<0.29",             # our own transport
  "tenacity>=9.1,<10",               # 9.1.4, Apache-2.0
  "typer>=0.27,<0.28",               # 0.27.0
  "rich>=15,<16",
  "orjson>=3.11,<4",
  "blake3>=1.0.9,<2",                # CC0/Apache — content addressing
  "beautifulsoup4>=4.15,<5",         # block-structure walker
  "trafilatura>=2.1,<3",             # 2.1.0, Apache-2.0 — boilerplate/main-content only
  "pypdf>=6.14,<7",
  "python-docx>=1.2,<2",
  "textstat>=0.7.13,<0.8",           # MIT; reading level for conformance rules only
  "jinja2>=3.1.6,<4",
  "platformdirs>=4.11,<5",
  "filelock>=3.32,<4",
  "tomli-w>=1.2,<2",
]
[project.optional-dependencies]
service = ["fastapi>=0.141,<0.142", "uvicorn>=0.52,<0.53"]
dev = ["pytest>=9.1,<10", "hypothesis>=6.164,<7", "pandas>=3.0,<4"]
```

**The `click` pin is not cosmetic.** A clean Python 3.12 venv with `pip install spacy` produces
an install that crashes on `import spacy` with `ModuleNotFoundError: No module named 'click'`,
because `spacy/cli/_util.py:18` does `from click import NoSuchOption` while relying on typer to
supply click transitively, and typer 0.27.0 dropped its click dependency (0.20.0 still declared
`click>=8.0.0`). Reproduced on this machine. Without the pin, a fresh install of Assay is
broken.

**Rejected dependencies and why:**

- `receptiviti` 0.2.2 (MIT, the vendor's own client). Rejected as a runtime dependency, used
  only as a reference implementation and for `norming()` one-off administration. Reasons: it
  uses `timeout=9999` on every call; its retry path parses a millisecond value out of a *prose
  error message* (`"Rate limit exceeded. Retry in 542.587995ms."`) and recurses up to 50 times;
  it hashes request bodies with MD5; it shells out to multiprocessing for parallelism; and it
  offers no pre-flight word-quota reservation. On a metered path where a bug costs real money
  against a 250k-words/month cap, we own the transport.
- `textdescriptives` 2.8.4. Rejected: its `/quality` and `/all` components hard-fail on current
  confection with `ConfigValidationError: [2, 4] is not typing.Tuple[int, int]`, the downgrade
  is blocked because spaCy requires `confection>=1.3.2`, no release since 2024-12-16, and the
  defect is still on main. We implement the handful of metrics we need.
- `krippendorff` 0.8.2 and `pingouin` 0.6.1. Both GPL. We implement Krippendorff's α and
  ICC(2,k) ourselves rather than take copyleft into a commercial product. `syllables` (GPLv3)
  likewise rejected in favour of `textstat` (MIT).
- `spacy-readability`. Definitively abandoned — archived repo, last release 2019, declares
  `spacy>=2.0,<3.0`, and is *still listed in spaCy's universe.json*, which is why the universe
  directory must not be trusted for liveness.
- `empath`, any NRC lexicon, General Inquirer, MPQA. Not rejected on licence grounds alone
  (Empath is genuinely MIT and its lexicon ships in-repo; NRC is non-commercial and MPQA is
  GPL) but on **stance** grounds: they would duplicate the content half of the instrument,
  which §4.3 already refuses to interpret. Adding them would be the hedge this design exists
  to avoid.
- `scikit-learn`. Rejected so that §3(c) cannot be violated by accident.

---

## 6. Data model

Pydantic v2 throughout. Three invariants are enforced by types, not documentation.

### 6.1 The `Estimate` type — the core safety mechanism

```python
class GateStatus(StrEnum):
    OK = "ok"
    BELOW_WORD_GATE = "below_word_gate"
    BELOW_DOCUMENT_GATE = "below_document_gate"
    SUPPRESSED_UNCONDITIONAL = "suppressed_unconditional"
    SUPPRESSED_UNRESOLVED = "suppressed_unresolved"       # e.g. polite
    NOT_A_VOICE_CLAIM = "not_a_voice_claim"

class Estimate(BaseModel, frozen=True):
    feature: str
    gate: GateStatus
    value: float | None                # None unless gate is OK
    ci_low: float | None
    ci_high: float | None
    n_words: int
    n_documents: int
    n_effective: float                 # after the K=1.26 calibration and clustering
    n_required: int                     # this feature's own threshold
    reliability_tier: Literal["high", "moderate", "low", "exempt_closed_class"]
    scale: str                          # verbatim from the response; never assumed
    caveats: tuple[CaveatId, ...] = ()  # e.g. NEGATION_UNSCOPED on emotional_tone

    def __float__(self): raise TypeError(
        "An Estimate is not a number. Use .value after checking .gate, or render it "
        "through report.render which handles gates and intervals."
    )
    def __format__(self, spec): return self.render()      # renders "insufficient data (needs
                                                          # 29,144 words, have 4,100)" when gated
```

`__float__` raising is the whole point. The most likely failure mode of a tool like this is a
gated value leaking into a template as a bare float. Making that a `TypeError` at the boundary
means the failure happens in CI, not in a client deck.

### 6.2 Corpus

```python
class BlockKind(StrEnum):
    HEADING = "heading"; PARAGRAPH = "paragraph"; LIST_ITEM = "list_item"
    CTA = "cta"; NAV_LABEL = "nav_label"; CAPTION = "caption"; QUOTE = "quote"
    TABLE_CELL = "table_cell"; FRAGMENT = "fragment"

class Block(BaseModel, frozen=True):
    kind: BlockKind
    text: str
    char_offset: int
    forces_sentence_boundary: bool = True

class Authorship(StrEnum):
    BRAND_AUTHORED = "brand_authored"
    AGENCY_AUTHORED = "agency_authored"
    THIRD_PARTY = "third_party"           # gated by §17; provider refuses by default
    UNKNOWN = "unknown"                   # treated as THIRD_PARTY

class Document(BaseModel, frozen=True):
    doc_id: str                           # blake3 of normalized_text, 32 hex
    corpus_id: str
    channel: str                          # free string, but comparison requires equality
    authorship: Authorship
    source_uri: str | None
    retrieved_at: datetime
    published_at: date | None             # for drift; None excludes from time series
    blocks: tuple[Block, ...]
    normalized_text: str                  # exactly what was or would be sent
    raw_sha: str                          # pre-normalisation, for audit
    word_count_instrument: int | None     # what the instrument reported; authoritative
    word_count_local: int                 # our count, under the frozen rule
    tokenizer: TokenizerFingerprint
    language: str                         # "en" only; others refused at ingest

class Corpus(BaseModel, frozen=True):
    corpus_id: str
    label: str                            # brand or competitor name
    documents: tuple[Document, ...]
    manifest: IngestManifest
```

`word_count_instrument` vs `word_count_local` both persist because word count is the denominator
of every percentage and is ambiguous across a **2.3x range for a single sentence**
(`len(doc)` = 14, non-punct/non-space = 10, `is_alpha` = 6, `text.split()` = 9). A 2.3x
ambiguity in N is a 1.5x ambiguity in every standard error. When the two disagree beyond 2%,
ingest emits a warning and the profile records the ratio.

### 6.3 Fingerprints — comparability is a typed property

```python
class InstrumentFingerprint(BaseModel, frozen=True):
    provider: Literal["receptiviti", "liwc_cli", "none"]
    api_version: str                      # "v2"
    framework_key: str                    # "liwc15" — recorded, not assumed
    framework_version: str | None         # whatever the response carries
    dictionary_claim: str                 # our conservative product string
    norming_context: str                  # "written" | "spoken" | "custom/<name>"
    scale: str                            # observed range, e.g. "0-100" or "0-1"
    observed_field_set_sha: str           # sha of sorted response keys → drift detection
    research_only: bool = False           # True poisons all downstream artifacts

class TokenizerFingerprint(BaseModel, frozen=True):
    spacy_version: str; model: str; model_version: str
    html_extraction_rules_version: str
    normalisation_rules_version: str
    word_count_rule: str

class ProfileFingerprint(BaseModel, frozen=True):
    instrument: InstrumentFingerprint
    tokenizer: TokenizerFingerprint
    feature_registry_version: str
    baseline: BaselineRef
```

`compare()` and `drift()` raise `IncomparableFingerprint` on any mismatch. This is the
mechanism that stops the single most insidious failure: a dependency upgrade silently changing
tokenisation and turning a 14-percentage-point measurement artifact into a "voice shift"
narrative. The measured `BigWords` divergence from tokenisation alone was **13.97 points**
(spaCy default 20.51% vs whitespace 34.48% on the same 39 words of realistic marketing copy),
against a between-register SD of roughly 2.5–6.7 — two to five standard deviations from an
undocumented implementation choice.

### 6.4 Profile

```python
class VoiceProfile(BaseModel, frozen=True):
    profile_id: str
    corpus_id: str
    label: str
    channel: str                          # profiles are ALWAYS per-channel
    fingerprint: ProfileFingerprint
    built_at: datetime

    corpus_stats: CorpusStats             # n_docs, n_words, length distribution, date span
    answerable: AnswerableReport          # which tier of questions this corpus supports

    voice: dict[str, Estimate]            # §4.1 only
    syntax: dict[str, Estimate]           # §4.2
    style_match: StyleMatchProfile        # within-corpus LSM distribution, for calibration
    subject_matter: dict[str, Estimate]   # §4.3, separate surface
    suppressed: dict[str, Suppression]    # every refused feature, with its reason

    perishable: bool = True               # everything above except syntax/corpus_stats
    provenance: Provenance                # request ids, quota consumed, baseline derivation
```

There is no `score: float` field anywhere in the profile. There is no `dimensions` dict with
names like `formality` — the closest thing is `voice["instrument.analytical_thinking"]`, which
is named after the vendor's field because that is what it is.

---

## 7. The metric computation pipeline

```
sources ──▶ extract ──▶ classify authorship ──▶ block structure ──▶ normalise
                                                                        │
                             ┌──────────────────────────────────────────┤
                             ▼                                          ▼
                   spaCy pipeline (local, free)              instrument call (paid, metered)
                   syntax.* features                         RawScores per document
                             │                                          │
                             └────────────────┬─────────────────────────┘
                                              ▼
                                   gate + interval + reliability
                                              ▼
                          baseline (live re-derivation, §9)  ──▶  normalised deviations
                                              ▼
                                   profile / compare / score / drift
                                              ▼
                                    report with per-claim provenance
```

### 7.1 Ingest, and why HTML extraction is part of the instrument

`WPS` is a first-class variable and an input to the vendor's `analytical_thinking`. Web copy is
full of headline stacks and bullet lists with no terminal punctuation. Measured: a four-line
stack (`Ships free / Order today / No minimum / Cancel anytime`) should be four sentences at
WPS = 2.00; spaCy's parser returns **two sentences, WPS = 4.00** — a 2x error, because there is
no sentence-final punctuation to anchor on. Every hero section, nav label, bullet list and CTA
on the web hits this.

Therefore the HTML→text step is not preprocessing, it is part of the measurement instrument.
`ingest/blocks.py` walks the DOM, emits typed `Block`s, and injects explicit sentence
boundaries at block edges before either the parser or the instrument sees the text. Its rule
version is part of the tokeniser fingerprint. `trafilatura` is used only to pick the main
content region; the block walk is ours because we need the structure trafilatura discards.

### 7.2 Normalisation — frozen, versioned, and matched to the norms

Applied in this exact order. Reproduces the vendor's own Test Kitchen preparation, because
otherwise our scores are not comparable to any published norm:

1. Unicode NFC; strip zero-width and control characters.
2. Remove email addresses, URLs, hashtags, @mentions. Non-negotiable: LIWC's own norms were
   computed on text with these removed, and Twitter norms explicitly had "hashtags, URLs, and
   usernames removed prior to aggregation".
3. Collapse runs of >5 identical letters or punctuation marks; strip HTML/code remnants.
4. **Lowercase all-caps spans of ≥2 tokens.** Mandatory: "BUY NOW" tags as `NNP NNP`, turning
   an imperative verb into a proper noun and breaking imperative, passive and modality
   detection simultaneously. Brand copy is full of all-caps CTAs. Title Case is left alone
   (measured benign).
5. Preserve punctuation entirely — seven punctuation variables are outputs, and `Exclam` is one
   of only two variables measurable on a single page of copy.
6. Preserve ASCII emoticons as words (the instrument codes `:)` as positive tone) while treating
   `.` as punctuation. spaCy's `is_punct` makes the opposite call on `:)` (True) and on `🔥`
   (False, `pos_=NOUN`), so a custom classification layer sits over the token attributes.
   Unicode emoji handling by the instrument is **untested and unknown** — the manual never uses
   the word "emoji" — so emoji are counted, recorded, and flagged in the manifest, and any
   corpus above 1% emoji density raises a comparability warning.
7. **Never** stopword-remove, lemmatise or stem. This would destroy 55% of all words used and
   every variable in §4.1 simultaneously. Enforced by a property test.
8. Record the character-level diff of every step for audit.

### 7.3 spaCy pipeline configuration

`en_core_web_sm` 3.8.0, `exclude=["ner"]` (measured 1.7x speedup, and no metric needs entities),
`lemmatizer` retained only because `attribute_ruler` ordering requires it. Notes that shaped
the implementation:

- English models contain **no morphologizer**: `pos_` and `morph` are rule-derived from `tag_`
  by `attribute_ruler`. POS and TAG are one signal, not two. `token.morph.get("Tense")` returns
  a **list**, so `== "Past"` silently never fires — use `"Past" in ...`.
- The parser uses **ClearNLP/OntoNotes** labels (`nsubjpass`, `auxpass`, `dobj`, `neg`), not
  Universal Dependencies. Any recipe copied from a UD tutorial or from stanza silently matches
  nothing.
- `nlp.analyze_pipes()` is not a source of truth: it reports `attribute_ruler` as `assigns=[]`
  though it sets `pos_` and `morph`, and every component as `requires=[]`.
- `n_process` made throughput **worse** in every configuration tested on macOS spawn
  (7,676–8,705 vs an 8,442–8,837 baseline) and crashes at module level without an
  `if __name__ == "__main__"` guard. Parallelism comes from process-level corpus sharding, not
  from `nlp.pipe(n_process=)`.
- `DocBin` defaults to `store_user_data=False`, which **silently drops** all `Doc._.` custom
  values on round-trip. Any doc cache must set it True.
- No `PhraseMatcher` and no `Matcher` anywhere in the codebase. This is a stance consequence:
  we have no dictionary to match. It also removes the whole class of bugs around
  `filter_spans` (which silently discards co-occurring categories) and `attr="LOWER"` missing
  `n't`.

### 7.4 The instrument call

Our own transport, `httpx` + `tenacity`:

- **Pre-flight quota reservation.** `WordLedger` reserves the request's word count against the
  monthly cap *before* the call and refuses if the reservation would exceed a configured budget
  fraction. The `/usage` endpoint (`word_limit`, `words_used`, `words_remaining`,
  `percent_used`, `start_date`, `end_date`) reconciles the ledger on every run. At $1,500/month
  for 250k words, an unbounded loop is a four-figure mistake.
- **Bundling.** ≤1,000 samples per request and ≤7.5 MB payload (server rejects >10 MB with
  `request_body_too_large`). Bundle composition is deterministic given the corpus, so
  `request_id` = document `doc_id`, which makes every call idempotent and every cassette
  replayable.
- **Retries.** Only on `429 account_rate_limit_exceeded`, honouring the millisecond hint in the
  message, with jitter, capped at 8 attempts and a total wall budget — not the vendor client's
  50 recursive retries. Retries on `5xx` with exponential backoff. Never retry `400`/`413`.
- **Schema validation.** The response's sorted key set is hashed into
  `observed_field_set_sha`. A change raises `InstrumentContractDrift` and fails the run rather
  than silently producing a differently-shaped profile — because the Terms warn that Updates
  "may adversely affect how Your Applications communicate with the API" with remediation at our
  cost, and because the contractually binding documentation is auth-gated and not the public
  docs we read.
- **Refusal interception.** Any document with `authorship != BRAND_AUTHORED|AGENCY_AUTHORED` is
  refused before transmission unless `config.restricted_areas_signoff` names a signed memo
  (§17).

---

## 8. Dictionary and lexicon handling

The whole answer: **Assay contains no dictionary and no lexicon, and this is enforced.**

- No word lists, no `.dic`/`.dicx`, no category TSVs, no seed lists, no stop lists. A CI test
  fails the build on any such file under `src/`.
- No dictionary is read at runtime from any path, including user-supplied paths. There is no
  bring-your-own-dictionary mode — that architecture is dead, because the LIWC EULA reaches the
  dictionaries as "components" and bars derivative works "for any purpose", and because a
  user-supplied LIWC dictionary would make us the mechanism of their breach.
- The instrument's dictionary is a remote service. We record its identity and never inspect it.
- If a future release needs a lexicon that the instrument does not provide — the strongest
  candidate is concreteness, which is the best-validated feature in this entire literature
  (Packard & Berger 2020: automated-vs-blind-judge r = 0.71, ICC(2,3) = 0.86, 1 SD → ~9%
  satisfaction and ≥13% spending) and is **not** a LIWC category — it enters through
  `lexicons/` with a per-file `LICENCE.md`, a named legal signoff, and a registry entry. It
  does not enter as a transitive dependency. Note honestly: the Brysbaert/Warriner/Kuperman
  norms are all bronze open access with **no declared licence**, conventionally reused freely
  but formally unstated, and the `crr.ugent.be` download links are 404. That is a legal
  decision, not an engineering one, and it is not in scope for v1.

---

## 9. Baseline and norms strategy — the hardest part of the design

### 9.1 Why this dominates everything

Holding the observed value at the grand mean and varying only the reference register produces a
median z-swing of **2.82** across 116 variables, with `analytical_thinking` swinging 8.14 z.
The same copy at `i` = 3.0% reads as the 97th percentile against NYT or the 1.5th percentile
against Conversations. Baseline choice is the dominant error source, larger than every
modelling decision combined.

And the baseline we need does not exist. LIWC's 15 registers contain zero marketing copy, the
published workbook has means and SDs only (no distributions, so empirical percentiles are
impossible), the corpus itself "cannot be made publicly available", and — per §3 — the vendor's
custom norming does not touch LIWC proportional scores.

Worse, three of the 15 registers (Blogs, Emails, Tweets) are *person-level concatenations*, so
scoring a single tweet against the Tweets column compares a ~15-word unit against a norm built
from 4,442-word aggregates. The variance mismatch alone makes almost every asset look extreme.

### 9.2 The reference corpus is the primary asset

Assay's most valuable artifact is not code. It is a **channel-stratified, brand-authored
reference corpus** with ≥200 documents and ≥100,000 words per channel, across: product pages,
landing pages, long-form blog/editorial, email campaigns, social posts, in-product UI copy,
press releases, and support/help content. The corpus is ours — it is *text*, not Scores — so it
is fully persistable, survives termination, and is the thing that makes every number
interpretable. Building it is the first milestone and the one with the highest return.

`norms/reference/` holds the manifests (URIs, hashes, channel labels, licence/permission notes
per source). The text is stored in the corpus store.

### 9.3 Live baseline re-derivation is the default

Because §3(h) bars "extracting and/or reusing heuristics, **thresholds** or other operational
learnings from outputs (including Scores)", we do not persist baseline means, SDs, percentiles
or z-thresholds. Instead:

**`LiveBaseline`**: on every profiling or scoring event, the channel-matched reference corpus is
submitted *in the same batch* as the target, the baseline distribution is computed in memory,
the deviations are computed, the report is written, and the derived distribution parameters are
discarded. What persists is the report and the ingest manifest — outputs of our application, not
retained thresholds.

This is defensible, it is scientifically superior to z-scoring against NYT, and it is
expensive. §14 prices it exactly.

**`CachedBaseline`** exists, is **off by default**, and cannot be enabled without setting
`config.baseline_cache.amendment_reference` to a non-empty string naming a countersigned vendor
amendment. There is no environment variable that turns it on. This is the single most important
commercial ask in the whole design: the amendment is worth roughly **400x on per-analysis
cost**.

**`PublishedRegisterBaseline`** is the fallback of last resort: z-scores against LIWC's 15
published register means. Every estimate derived from it carries a permanent
`REGISTER_MISMATCH` caveat naming the register used, and the comparison surface refuses to rank
brands on it. It exists so a user with no reference corpus gets *something* honest, and so the
2.82 z penalty is visible rather than hidden.

### 9.4 What the baseline is used for, and what it is not

Used for: converting a rate into a within-channel deviation with an interval; calibrating the
LSM composite, whose published values compress into .84–.91 so that a raw percentage display
makes every brand look 85–90% on-voice.

Not used for: percentiles (impossible — no distributions published), ranking, or any
cross-channel statement.

---

## 10. Scoring and distance math

Non-negotiable constraint from §3(c): **nothing is learned.** No fitted weights, no classifier,
no calibration trained on Scores. Every number is closed-form and traceable to a published
method. This is a genuine restriction and it improves the design: it forces interpretable
arithmetic and forecloses the "we trained a model on 200 brands" claim that nobody can audit.

### 10.1 Per-feature deviation, not a distance

Raw Euclidean distance over percentages is dominated by scale: a 1-SD move in `Linguistic`
contributes 69.2 to squared distance against 0.0169 for `mental` — a ratio of 4,100x. So the
"brand fingerprint" would be a chart of function-word density. Rejected.

Instead, for each feature *f* that passes its gate:

```
d_f = (x_f − m_f) / s_f          m_f, s_f = channel baseline median and MAD-based scale
verdict_f ∈ {on_brand, off_brand_high, off_brand_low, indistinguishable}
```

`indistinguishable` when the interval on the difference covers zero — which, honestly, is the
most common answer for real corpora, and the tool says so. Robust location/scale because 55 of
111 percentage variables have SD > mean and 85 of 111 have mean − 2SD < 0; the Gaussian model
is refuted by the instrument's own norms.

The asset-level answer is a **table of per-feature verdicts plus counts**, not a scalar. The
"WHY" requirement is satisfied structurally: every verdict *is* a feature, a direction, a
magnitude in baseline-scale units, an interval, a reliability tier, and a caveat list.

### 10.2 Mahalanobis, gated

Offered only under `--diagnostic` with a hard `n_reference_documents >= 20 * p` gate.
Simulation at p = 60: mean D² was 26,700 at n = 61, 183.4 at n = 90, 74.5 at n = 300, 60.1 at
n = 6,000, against a target of 60. Near n ≈ p it is not noisy, it is catastrophically
miscalibrated. In practice the gate is rarely met, which is the correct outcome.

### 10.3 Compositional handling

CLR is applied **only** to closed sibling sets. The full vector is not a composition: the 111
percentage-type Total means sum to **547%**, because one word can increment up to ten counters.
Verified-closed sibling sets: `pronoun` children (ratio 1.00), `AllPunc` children (1.00),
`Drives` children (1.02), `Culture` (0.99). Whole-vector CLR/ALR is a bug and a property test
asserts it can never be requested.

Related UI constraint: a parent category's median does not equal the sum of its children's
medians, so stacked bars over per-document medians are arithmetically wrong. The renderer
refuses to stack.

### 10.4 Language Style Matching

One-to-Many mode: the candidate asset against the weighted average of the approved brand
corpus. This is the vendor-documented operation that literally is "does this sound like our
brand", requires zero psychological inference, and is hard to game (Ireland & Pennebaker showed
participants "were not able to intentionally increase style or content matching") — unlike
`analytical_thinking` and `emotional_tone`, which are trivially gamed by adding prepositions or
positive words. Gaming matters here in a way it does not in the existing literature: the
software-engineering review waives it because its text is "organic and not written with the
expectation of being psycholinguistically analyzed", and brand copy is the exact opposite.

Three requirements, all from verified findings:

1. **Ship per-category components, not just the composite.** LSM is symmetric (`|a − b|`), so
   the composite says how far the copy is from brand voice but not which way. The nine component
   distances say which way.
2. **Never label it perceived similarity.** Judges' ratings of similarity "were related to
   content matching but not function word matching, as indexed by LSM". The field is
   `style_match.composite` and the report sentence is "function-word style distance from the
   approved corpus", full stop.
3. **Freeze K = 9 and publish the list.** LSM values are not comparable across studies because
   8-, 9- and 11-category variants are all in print. Ours is the vendor's own documented nine.

### 10.5 The unmasking validity gate

Ported from Koppel, Schler & Bonchek-Dokow (2007). After finding that two brands separate,
iteratively remove the most discriminative features and re-measure. If separation collapses
after a handful of removals, the finding is flagged **topic artifact** rather than voice
difference; if separation degrades slowly, it is a genuine style difference. Koppel's own
result — three rabbinic authors across three legal topics, where "the set of markers of
authorial style, regardless of topic, is much larger than the quickly eliminated set of topic
markers" — is exactly the diagnostic we need, and it is cheap.

### 10.6 Drift

Within-channel only, always. A brand that moved from blogs to TikTok shows enormous "voice
drift" that is entirely channel mix. Requires `published_at` on every document; documents
without it are excluded from the time series rather than bucketed by retrieval date.

### 10.7 Aggregation — the Simpson trap

The unit of analysis is the **document**, and the brand statistic is the mean over documents
with a cluster standard error. Concatenating a brand's copy is arithmetically identical to a
length-weighted mean, and a genuine reversal is constructible from realistic numbers: Brand A
beats Brand B on social (6.00 vs 5.50), on long-form (1.50 vs 1.00), and on the unweighted
channel mean (3.75 vs 3.25), yet **loses on the concatenated blob** (1.71 vs 5.29). On a
realistic asset mix the unweighted per-document mean was 6.77x the concatenated value, because
one 1,800-word blog is 72.4% of the blob but 20% of the unweighted mean. Since long assets are
usually the least voice-bearing, length weighting weights against the construct. Concatenation
is never offered, not even as an option.

Sampling improvement, free: randomly excerpted "bags of words" outperform contiguous passages
for stylometric identification (Eder 2015), so `corpus/sampling.py` draws stratified random
excerpts rather than leading passages when a length cap is needed.

---

## 11. Uncertainty and reliability reporting

### 11.1 Two standard errors, report the larger

1. **Calibrated binomial**: `SE = K · 100 · sqrt(p(1−p)/N)` with **K = 1.26**. K is sourced,
   not assumed: LIWC's Yelp corpus is 1,000 reviews restricted to *exactly* 100 words (mean 99,
   SD 1.33), which holds length constant and therefore directly observes the standard deviation
   of every variable across independent 100-word texts. Median observed/binomial ratio across
   110 percentage variables = 1.26 (p10 1.05, p90 1.62). The binomial model is accurate to ~26%
   at marketing lengths.
2. **Cluster SE over documents**: `SE = s_doc / sqrt(n_documents)`. This is usually the binding
   one and it is why document count is gated separately from word count. Five blog posts
   (4,500 words) give a worse interval than fifty product descriptions of the same total length.

### 11.2 Gates, in the type system

Every feature carries its own `n_required`, regenerated from `norms/liwc22_norms.csv` by
`features/thresholds.py` — **shipped as code that reads the norms, never as hardcoded
constants**, because the thresholds must be recomputable the moment a real marketing-register
base rate exists (and every base rate here comes from LIWC's pooled Total, which contains no
marketing copy, so every threshold is provisional).

Corpus tiers, from the arithmetic:

| Corpus | What is answerable |
|---|---|
| < 200 words | Nothing. `Refusal`. |
| ~1,000 words, ≥10 docs | Punctuation and structural variables; `analytical_thinking` at ±10 points on a 1–100 scale |
| ~3,000 words, ≥20 docs | Adds the cheap function-word categories |
| **≥5,000 words AND ≥25 docs** | **Minimum for a profile.** Both conditions, because summary variables converge as 1/√documents |
| ~10,000 words | ~30 high-base-rate function-word and structural variables at an error bar of one third their full between-register range |
| ~25,000 words per brand | Minimum for between-brand comparison, high-base-rate variables only, family-wise corrected (a further 3.15x for Bonferroni over 117) |
| ~29,000 words (median) | The mid-base-rate categories a strategist asks for (`affiliation` 37,681, `insight` 38,778, `certitude` 50,945) — out of reach for a typical brand corpus |
| ~99,000 words (median) | Low-base-rate categories. Suppressed. |

The first thing `assay ingest` does is print the `AnswerableReport`: how many words, how many
documents, per channel, and therefore which tier of question this corpus can answer — **before
computing anything.** That is the honest opening move and it reframes the whole interaction.

### 11.3 Multiplicity

At 117 variables and α = .05, expected false positives = 5.85 and P(≥1) = 0.9975. Any two-brand
full-output comparison yields about six spurious "differences" between identical brands — ample
raw material for a fluent, false narrative.

We apply **hierarchical Benjamini–Yekutieli** over the category tree (`statsmodels`
`fdr_by`), and we state the limitation honestly: the instrument's categories form a **DAG, not
a tree** (one word increments up to ten categories), so Yekutieli's disjoint-subfamily
assumption is violated and **exact FDR control cannot be claimed**. Bonferroni over 117 is
simultaneously too conservative — the participation ratio of the norm matrix is **6.75**, so
there are roughly seven effective dimensions, not 117. Both facts are reported: the corrected
q-values, and the effective dimensionality, so nobody reads 117 independent signals.

### 11.4 Bootstrap, honestly

BCa bootstrap over documents for LSM and for any composite. Its virtue is respecting the zero
floor (it returned 0.000 where the normal interval returned −0.078), **not** fixing coverage:
measured coverage at n = 10 was 0.755 for the bootstrap against 0.759 for normal theory. t-tests
and bootstraps are both anticonservative at exactly the corpus sizes brands have (normal-theory
95% coverage on a 70%-zero variable: 0.759 at n = 10, 0.840 at n = 20, 0.915 at n = 100). The
report says so.

Robustness: Spearman alongside Pearson everywhere, because one outlier document collapsed
Pearson r from 0.118 to 0.041 (−65%) on an 87%-zero variable while Spearman moved 0.001.

### 11.5 The reliability ceiling, printed in every report

A standing footer: the instrument's own published convergent validity against self-reports is
r ≈ .15–.20 for affect (range .05–.40) and .15–.30 against judges; the vendor adds that one
should "not necessarily expect" strong correlation "or, in some cases, even at all". Human
judges do not agree with each other on most dimensions even after training. **The ceiling on
anything this tool can claim is low, and printing it is a feature.**

---

## 12. Storage format

Local-first, file-based, no server. `platformdirs` for default locations, `filelock` for
concurrent safety.

```
<store>/
  corpus/          Parquet, hive-partitioned by corpus_id/channel
                   one row per document; normalized_text inline (zstd)
  manifests/       one JSON per ingest run (orjson), append-only
  scores/          Parquet, partitioned by instrument_fingerprint_sha/request_date
                   ⚠ PERISHABLE — this is the Scores cache / cassette store
  profiles/        one JSON per profile + Parquet sidecar for the estimate table
                   ⚠ PERISHABLE except corpus_stats and syntax.*
  reports/         rendered markdown/HTML + a claims.jsonl trace per report
  ledger/          quota ledger, append-only JSONL, reconciled against /usage
  PERISHABLE.json  registry of every artifact requiring destruction under §12(d)
  catalogue.duckdb DuckDB 1.5.5 views over the Parquet; no data of its own
```

Parquet + DuckDB rather than SQLite: the natural shape is 117+ columns × N documents, columnar
scans are what every query does, `pyarrow` gives zero-copy from the HTTP boundary, and DuckDB
reads Parquet directly so the catalogue is disposable and rebuildable. Nothing is stored only
in the database.

Content addressing on `blake3(normalized_text)` gives free deduplication, which directly saves
money: a re-ingested page that normalises identically is never re-scored.

`PERISHABLE.json` is the operational core of the exit story. Every write of a Score-derived
artifact appends its path. `assay purge --reason=termination` walks it, deletes, verifies, and
emits the inputs for the vendor's Schedule A compliance certificate.

---

## 13. Interface surface

**Library first.** Every CLI verb is a thin wrapper over a typed function. The library is the
product for automation; the CLI is for humans.

```python
from assay import Store, ReceptivitiProvider, ingest, build_profile, compare, score

store = Store.open("~/assay/acme")
corpus = ingest.web(urls, channel="product_page", authorship="brand_authored", store=store)
print(corpus.answerable())                     # ALWAYS first

with ReceptivitiProvider.from_env() as inst:   # context manager = quota ledger scope
    profile = build_profile(corpus, instrument=inst, baseline=LiveBaseline(reference))
    verdict = score(asset, profile, instrument=inst)   # Verdict | Refusal
```

**CLI** (`typer`):

```
assay ingest web --channel product_page --authorship brand_authored --urls-from urls.txt
assay ingest docs ./pdfs --channel whitepaper
assay inspect                       # the AnswerableReport — no instrument call, no cost
assay profile --channel product_page --baseline live --reference ref/product_page
assay compare --a acme --b competitor --channel product_page
assay score ./asset.md --profile acme@product_page
assay drift --profile acme@product_page --from 2024-01 --to 2026-06
assay provenance <report_id>        # every claim → feature → request id → quota
assay quota                         # ledger vs /usage reconciliation
assay purge --reason termination --confirm
```

`assay inspect` never touches the instrument. That matters: the most common user question
("what can this tell me?") is free.

**Service** (optional, `assay[service]`): FastAPI with exactly the same typed boundary. Two
design constraints: (1) the quota ledger becomes a shared resource requiring a lock, so the
service is single-writer per store by design; (2) endpoints return `Refusal` objects with HTTP
200 and an explicit `kind` field, never a 4xx — a refusal is a correct answer, not an error, and
making it a 4xx guarantees callers will treat it as retryable.

**Exit codes**: 0 success, 2 refusal (gate not met), 3 incomparable fingerprint, 4 quota
exhausted, 5 instrument contract drift, 6 restricted content refused. Automation can branch on
"this is a legitimate refusal" versus "something broke".

---

## 14. Performance envelope and cost — the part that decides whether this ships

### 14.1 The local layer is free and fast

Measured on this machine (macOS arm64, 16 CPUs), `en_core_web_sm` full pipeline: **8,646
tokens/sec** (stable at 8,442–8,837 across three corpora); `exclude=["ner"]` → ~14,700;
senter-only → ~21,500; blank + sentencizer → 383,000. A 25,000-word brand corpus is **~3
seconds** of spaCy. Ingest, syntax, statistics and reporting are effectively instantaneous at
brand-corpus scale. **Compute is not the constraint.**

### 14.2 The instrument layer is quota-bound, not rate-bound

- Payload: ≤1,000 samples and ≤7.5 MB per request (server hard limit 10 MB).
- Rate limiting is a soft `429` with a sub-second retry hint; the vendor's "under 65 ms" latency
  claim is unverified.
- The binding constraint is the **monthly word allotment**: 250k, 1M, or 10M words/month.

So the performance envelope is measured **in words per month, not requests per second.** At the
entry tier the annual ceiling is 3M words: roughly **120 brand profiles per year** at 25,000
words each, with zero re-scoring and zero baseline overhead.

### 14.3 Per-analysis cost, computed

Published floor: **$500/month base + $1,000/month LIWC Core = $1,500/month**, three-month
non-refundable minimum (**$4,500 committed on day one**), sales-gated, no self-checkout.
Higher word tiers are priced "contact us", so only the entry point is knowable.

At $1,500/month for 250k words → **$0.006/word, $6 per 1,000 words.**

| Operation | Words billed | Cost | Quota |
|---|---|---|---|
| Profile a brand from a 25,000-word corpus | 25,000 | **$150** | 10% of month |
| Score a 500-word asset, **cached baseline** | 500 | **$3** | 0.2% |
| Score a 500-word asset, **live baseline** (200,000-word reference) | 200,500 | **~$1,200** | 80% of month |
| Competitor comparison, 3 brands × 25,000 words | 75,000 | **$450** | 30% |
| Monthly drift check, 12 channels × 5,000 words | 60,000 | **$360** | 24% |

**This is the finding that decides the product shape.** Live baseline re-derivation — the
licence-clean default — costs **~400x per analysis** and makes the entry tier support roughly
one scoring event per month. It is unaffordable as a routine operation and only viable for
periodic profiling.

Three honest consequences:

1. **The cached-baseline amendment is the single most valuable commercial negotiation in this
   project**, worth ~400x on unit cost. Do not sign the subscription without asking for it.
2. **Absent the amendment, the shippable product is periodic profiling, not per-asset
   scoring.** Profile quarterly, compare against competitors quarterly, and refuse the
   "check this draft" workflow rather than pricing it at $1,200 a click. Say this to
   stakeholders before building, not after.
3. **Deduplication and the corpus store are cost controls, not conveniences.** Content-addressed
   scores mean a re-run of an unchanged corpus is free. That is worth real money at $6/1,000
   words.

### 14.4 Offline and CI

- **CI never calls the instrument.** `NoInstrumentProvider` plus recorded cassettes. The full
  pipeline, all statistics, all gating, all rendering and all refusal paths are exercised
  offline; only the dictionary numbers are absent, and they are absent as `GateStatus`, never as
  substituted values.
- `/sandbox/{context}` exists in the v2 spec and mirrors `/analyze`. Whether it bills is
  **unconfirmed** — the `/analyze` description warns that "any use of Test Request while
  authenticated will count against your word count allotment" and the sandbox carries no such
  note, but that is an inference. Until confirmed in writing, CI treats sandbox calls as billed
  and does not make them; a single nightly contract test against sandbox is enabled only after
  written confirmation.
- Cassettes are Scores. They are permitted while subscribed and are registered in
  `PERISHABLE.json` for destruction on termination. This means **the test suite's fixtures are
  contractually perishable**, which is genuinely uncomfortable and must be said: on termination
  the dictionary half of the test suite is deleted and the remaining suite covers only ingest,
  syntax, statistics and refusal logic.
- Air-gapped operation is impossible for dictionary metrics, by contract. There is no
  degraded-but-numeric mode. This is the price of the stance and it is not negotiable.

---

## 15. Vendor lock-in, stated without softening

- **Permanent runtime dependency by contract.** The General prohibition bars use that "reduces
  or eliminates your functional reliance on the API". There is no exit that keeps the numbers.
- **Three-month non-refundable minimum**, sales-gated, no published price above the entry tier,
  container pricing "contact us".
- **$50 aggregate liability cap** plus full indemnification, and **no support entitlement.**
- **Updates may break the integration at our cost**, and the contractually binding API
  documentation is auth-gated at `dashboard.receptiviti.com/docs` — not the public docs this
  design was written against. Every doc-based statement here rests on non-binding material.
- **On termination, destroy every Score-derived artifact** and deliver a signed compliance
  certificate; anything functioning as a Derivative Scoring System "shall be deemed to have
  been generated or trained using the API".
- **We may not retain internal benchmarks** of the API or its Scores — which constrains even
  our own evaluation artifacts.

**What survives termination** (the `survivable` half): the corpus store and every document in
it; the entire ingest and normalisation layer; every `syntax.*` feature and its history; the
reference corpus, which is the primary asset; all human ground-truth labels; the statistical
machinery. **What does not**: every dictionary metric, every LSM value, every baseline, every
profile's voice section, every cassette.

The design makes that partition explicit at the schema level rather than discovering it during
a termination. That is the whole mitigation, and it is a real one: after termination, Assay
degrades to a syntax-and-conformance tool with an intact corpus, which is a considerably better
position than a deleted database.

---

## 16. Restricted Areas and the legal gates

The Terms state the API "is not intended to be used by or in relation to the personal
information of persons in the State of California or in the European Union or European Economic
Area", and the acceptance block converts this into an all-caps **representation and warranty**
— against a $50 liability cap and full indemnity. This is not a disclaimer; it is a promise we
make.

Brand copy is usually not personal information. User-generated text is. So:

- `ingest` assigns `Authorship` to every document. `THIRD_PARTY` and `UNKNOWN` are treated
  identically, and the provider **refuses to transmit them** unless
  `config.restricted_areas_signoff` names a signed legal memo. There is no env-var override.
- Employee posts, customer reviews, social replies, community forum content, and testimonials
  are all `THIRD_PARTY` by default.

The painful part, and it must be surfaced rather than buried: **the channel we are legally
barred from is the one with the most signal.** Xu et al. (2016), n = 219 brands, 10,950 survey
responses, per-trait predicted R² 0.18–0.67: the brand's own Official Announcement channel was
significantly the *weakest* of three predictors (~0.10) against User Imagery and Employee
Imagery (~0.25 each), p < 0.01, and not as a sample-size artifact (undersampling to match tweet
counts gave p = 0.32 for the difference, and Announcements stayed lower at p < 0.01). Assay
reads only the weakest channel. That is simultaneously the strongest evidence against this
product category and a constraint we cannot lawfully relax.

Two mitigations, both honest rather than clever: (1) Xu et al.'s brand channel was 680,056
tweets averaging **14.0 words** — right at the noise floor — so a tool reading long-form web and
editorial copy may do materially better, and **nobody has tested it**; that is a real open
question, not a defence. (2) The tool's claims are descriptive ("this is how the brand's copy is
written") rather than inferential ("this is how the brand is perceived"), and the descriptive
claim does not depend on the perception result at all.

Other required gates in `config.py`, all of them mandatory fields with no defaults:
`instrument_licence_reference`, `restricted_areas_signoff`, `pii_scan_enabled`,
`baseline_cache.amendment_reference`. Configuration that omits them fails validation at startup
rather than at the first paid call.

---

## 17. Test and validation strategy

### 17.1 Characterization tests (highest value per line)

The tokenisation probes run in this research phase are promoted verbatim into
`tests/characterization/`. They assert the *current measured* behaviour of the instrument
boundary: `state-of-the-art` → 4 words + 3 punctuation; `don't` → `do`/`n't`; `:)` is
`is_punct=True`; `🔥` is `is_punct=False, pos_=NOUN`; the four-line CTA stack yields 2 parser
sentences and must yield 4 after block injection; `BUY NOW` tags `NNP NNP` before
normalisation and correctly after. These tests exist to **fail loudly on any dependency
upgrade that changes tokenisation**, because such a change silently invalidates every prior
profile and a 13.97-point `BigWords` shift is indistinguishable from a real finding.

### 17.2 Property tests (`hypothesis` 6.164)

- No `Estimate` with `gate != OK` can produce a number: `float(est)` raises, and the renderer
  emits a refusal string. Generate arbitrary profiles and assert no numeral appears in the
  rendered cell for a gated feature.
- Normalisation never removes a function word, never lowercases a non-all-caps span, and is
  idempotent.
- CLR is only ever invoked on a registered closed sibling set.
- Interval coverage: simulate documents from known per-feature rates with a burstiness design
  effect in [1.0, 4.0]; assert nominal 95% coverage is achieved within Monte Carlo error at
  n_docs ≥ 25 and that **under-coverage at n_docs < 25 is reported in the output** rather than
  silently tolerated.
- Concatenation is unreachable: no code path produces a brand statistic from joined text.
- Fingerprint mismatch always raises; never rebases.

### 17.3 Contract tests

Recorded cassettes plus a schema contract: field set, scale range, presence of the four summary
fields, `norming` echo, `plan_usage` shape. A field-set hash change fails CI with a diff. One
nightly live contract test against `/sandbox` **only after written confirmation that it does
not bill.**

### 17.4 Getting human ground truth

The literature caps this hard: judges do not agree with each other on most dimensions even
after training; LIWC-vs-judge agreement (.15–.30) is comparable to judge-vs-self-report
agreement; and Aaker-style Likert ratings measure perception, not text. So a "rate this copy's
formality 1–5" panel would produce an unreliable target and an uninterpretable validation.

Two protocols instead, in priority order.

**Protocol A — forced-choice discrimination (the primary validation).** Sample matched pairs of
300–500-word passages, one from Brand A and one from Brand B, same channel, topic-balanced.
Human panel (n ≥ 15, crowd-sourced with attention checks) answers "which passage is from Brand
A?" given a one-paragraph brand description. Compute panel accuracy and **Krippendorff's α**
(≥.800 customary, ≥.667 the floor for tentative conclusions). Then run the tool on the identical
pairs and report its accuracy on the same items.

Why this is the right protocol: it needs no construct labels, it has an unambiguous correct
answer, it measures exactly the capability the product claims, and it establishes the human
ceiling on the same items so the tool's number is interpretable. **The rule is: we do not claim
the tool discriminates on a pair set where the human panel does not.** If humans cannot tell
two brands apart from their copy, a tool that "can" is fitting noise.

**Protocol B — existing editorial labels (the cheapest and most operationally meaningful).**
Brand content teams already accept and reject copy in review. Two hundred assets labelled
approved/revised/rejected, with the reviewer's stated reason, is real ground truth with real
business meaning, costs nothing to collect, and is the label the customer actually cares about.
Report the tool's agreement with reviewer decisions as a confusion matrix with per-feature
attribution.

**Hard constraint on both, from §3(c):** these labels are used **only to report discrimination
accuracy**, never to fit weights, select features, or tune thresholds. Using them to tune would
make the product a Derivative Scoring System trained on Scores. So the validation is
*confirmatory only*, and the design must be right before the data arrives — which is exactly
why every metric traces to a published finding rather than to a fitting procedure. The licence
and the methodology point the same way.

**A third protocol we deliberately do not run:** document-level agreement between our numbers
and licensed LIWC output, or between the licensed API and the licensed desktop application.
Both are barred (§3(c), §3(i)). This leaves a genuine, permanent hole: the nine documented
API-vs-desktop tokenisation divergences and the 0–1 vs percentage scale difference mean the two
licensed paths are **not numerically interchangeable**, and we cannot lawfully measure by how
much. We record which path produced each number and refuse to compare across them.

### 17.5 Degeneracy checks

A tool can emit a confident-looking number carrying zero information — one published personality
tool produced a *constant* for neuroticism, making correlations mathematically uncomputable
while MAE/RMSE looked fine. Every feature gets a variance check: zero variance across documents
raises `DegenerateFeature` and suppresses the feature rather than reporting it.

---

## 18. Build effort

**Walking skeleton — 3 to 4 weeks, one engineer.** Ingest (web + plaintext) with block
structure and frozen normalisation; the `Estimate`/gate/fingerprint types; `NoInstrumentProvider`
+ cassettes; the spaCy syntax layer; `assay inspect`; `assay profile` producing a syntax-only
profile with intervals and refusals; Parquet store; markdown report; the characterization tests.
This is genuinely useful on its own and needs **no licence and no money** — because §4.2 is
licence-free. Building it first also de-risks the negotiation: if the subscription falls
through, this survives.

**Full product — 4 to 6 months, one to two engineers, plus dependencies outside engineering.**
Adds: `ReceptivitiProvider` with quota ledger and contract validation (3 weeks); the reference
corpus build, which is the long pole and is mostly *not* engineering — sourcing, permissions,
channel stratification, 200+ docs and 100k+ words per channel across eight channels (**6–10
weeks of effort, partly parallelisable**); baseline machinery (2 weeks); LSM with component
output and calibration (1 week); comparison, drift, unmasking gate (3 weeks); multiplicity and
the full statistics module (2 weeks); reporting with per-claim provenance (2 weeks); FastAPI
surface (1 week); validation harness and Protocol A/B execution (4 weeks including panel
turnaround).

**Not on the engineering critical path but blocking ship:** legal signoff on the Restricted
Areas warranty; the sales cycle for a sales-gated subscription; written vendor confirmation on
the `liwc15`/`liwc22` question; and the cached-baseline amendment negotiation. Any of these can
add a month and none can be engineered around.

---

## 19. Kill risks

1. **The cached-baseline amendment is refused.** Then per-asset scoring costs ~$1,200 or the
   product's live-baseline default is abandoned in favour of persisting norms in apparent breach
   of §3(h). Neither is shippable as a per-asset product. Mitigation: negotiate before signing;
   fall back to periodic profiling as the whole product.
2. **The API does not serve LIWC-22.** Every public signal says LIWC2015. If confirmed, the
   design's headline claim of comparability with the LIWC-22 literature weakens to LIWC2015 —
   and 24 variables have 22-vs-2015 correlations below 0.80 (`reward` 0.29, `certitude` 0.33,
   `emo_sad` 0.48, and `Tone` at a borderline 0.84), so the two are not interchangeable for
   roughly a quarter of the instrument. Ask the vendor in writing before anything is built.
3. **Custom norming does not re-norm LIWC.** Already established (§3). This is not a future risk
   but a present fact, and it is what forces the expensive live-baseline architecture.
4. **The reference corpus cannot be assembled with clean permissions.** Without a
   register-matched marketing baseline every absolute number is uninterpretable and the fallback
   costs 2.82 z. This is the highest-value and least glamorous work in the project.
5. **Legal declines the Restricted Areas warranty.** Then no user-generated text ever, which is
   already assumed, but if counsel reads brand copy itself as potentially containing personal
   information (named spokespeople, quoted customers, employee bylines) the surface narrows
   further and PII scrubbing becomes mandatory pre-transmission.
6. **A stakeholder demands a single 0–100 score.** This is the most likely way the design dies —
   not from a technical failure but from the refusal in §1.4 being overridden. Every competitor
   returns a number. The counter-argument has to be made before build, in writing, with the
   Simpson reversal and the six-spurious-differences arithmetic on the table.
7. **Human panels cannot discriminate brands from copy.** If Protocol A shows humans at chance
   on same-channel, topic-matched passages, then there is no voice signal to measure at
   passage length and the product reduces to conformance rules and drift monitoring. This is a
   real possibility and Protocol A should be run **early, on a small pilot**, before the full
   build — it is the cheapest available way to falsify the entire premise.
8. **The three-month minimum is spent discovering (2) and (3).** Budget $4,500 as
   discovery cost, not as production spend, and sequence the vendor questions into the sales
   conversation before the contract rather than after.
