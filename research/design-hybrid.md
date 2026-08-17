# Timbre — a style-measurement engine with a pluggable dictionary asset

**Design document, hybrid stance.**
Author: principal engineer, for Valentin.
Date: 2026-07-30.
Status: design only. No code until "Go ahead".
Sibling designs for comparison: `design-open.md` (Cadence, licence-free), `design-wrap.md` (Assay, rented instrument).

---

## 0. The stance, stated as a constraint

**The dictionary is a pluggable asset. The engine is ours.**

Every other design in this programme treats the dictionary question as a binary: either build a
licence-free instrument and accept that it is not LIWC, or rent LIWC and accept a permanent
runtime dependency plus a contract that forbids retaining what you learn. Both are coherent.
Both bury the same architectural fact: **the scoring engine and the word lists are separable
concerns, and almost all of the engineering value is in the engine.**

The engine is: frozen tokenization, block-aware segmentation, a grammar layer over spaCy
dependencies and morphology, a high-throughput multi-category matcher, per-feature standard
errors with a design-effect correction, register-matched normalisation, sample-size gates that
live in the type system, a comparability fingerprint, and a report that refuses to render a
number it cannot defend. None of that is dictionary-specific. Swapping the word lists changes
which *content* categories exist; it changes nothing about the measurement discipline.

So Timbre ships a **documented `Dictionary` interface**, a small set of **open lexicons with
individually verified licences**, a **first-class dictionary-authoring workflow** so a brand can
build and psychometrically evaluate its own categories, and a **calibration harness** that
quantifies agreement between Timbre's metrics and official LIWC output *when the customer
already owns a LIWC licence and runs both*.

And then, because the brief demands I confront the stance rather than sell it, three sections
that argue against it:

- **§2.4 — "Bring your own LIWC dictionary" is not permitted, and Timbre must refuse it in
  code.** This is the single largest correction to the stance as briefed. The pluggable
  interface survives; the LIWC adapter does not. I explain exactly why, and what the interface
  is actually for once LIWC is removed from it.
- **§12.5 — the calibration story is roughly 60% real and 40% hand-waving**, and I mark the
  boundary line by line: what calibration genuinely establishes, what it structurally cannot,
  and which of its outputs are contractually radioactive for a Receptiviti subscriber.
- **§4.4 — the abstraction costs about 1,500 lines, one extra failure mode class, and a
  comparability tax on every stored score.** I quantify it and give the condition under which I
  would delete it.

### 0.1 The one-sentence claim

> Timbre measures the *style* of a brand's copy — grammar, function-word distribution,
> punctuation, sentence architecture — reports every measurement against a register-matched
> reference with an explicit confidence interval, refuses to report anything its sample cannot
> support, and can be pointed at a customer's own dictionary of content categories without
> changing any of that.

Not: "Timbre measures your brand's personality." Not: "Timbre gives you a LIWC-compatible
score." Both would be false. §15 enumerates the refusals.

### 0.2 Where this sits between the siblings

| | Cadence (open) | **Timbre (hybrid)** | Assay (wrap) |
|---|---|---|---|
| Content categories | none shipped, ever | interface + open lexicons + brand-authored | LIWC's 52 topical, suppressed from voice |
| Legal exposure | ~zero | ~zero, plus a refusal gate | $50 liability cap, Restricted-Areas warranty |
| LIWC fidelity | not claimed, not measured | **measured, per-customer, never claimed globally** | actual LIWC output |
| Runtime deps | local only | local only | permanent live API |
| Extra machinery | none | dictionary layer + calibration harness (~1,900 LOC) | provider abstraction + quota manager |
| Biggest risk | "why is this not LIWC" | **abstraction is scaffolding for a use case that may not exist** | vendor + contract |

Timbre's bet: the brand-authored dictionary is a real, recurring customer request — LIWC's own
Dictionary Workbench is named in the research as one of the two highest-value extension points —
and once you have built the interface for that, the LIWC-calibration path is nearly free.
If the brand-authored dictionary turns out not to be wanted, Timbre collapses into Cadence and
I should say so early (§4.4, §19).

---

## 1. Package and module structure

```
timbre/
├── pyproject.toml
├── timbre/
│   ├── __init__.py                  # public API surface, re-exports only
│   ├── version.py                   # ENGINE_VERSION, INSTRUMENT_SPEC_VERSION
│   │
│   ├── engine/                      # ── OURS. No dictionary knowledge whatsoever.
│   │   ├── nlp.py                   # spaCy pipeline factory, frozen config
│   │   ├── tokenize.py              # frozen token/word-count decision (§5.2)
│   │   ├── segment.py               # block-aware sentence segmentation (§5.3)
│   │   ├── normalise.py             # cleaning, replicates the norm-pack recipe
│   │   ├── grammar.py               # POS/morph/dep → grammatical counts (§6.1)
│   │   ├── syntax.py                # passive, imperative, question, fragment, subordination
│   │   ├── negation.py              # dependency negation scope (§6.3)
│   │   ├── match.py                 # multi-category matcher: trie + PhraseMatcher (§4.3)
│   │   ├── component.py             # @Language.factory, Doc._.timbre extensions
│   │   └── features/
│   │       ├── spec.py              # FeatureSpec, FeatureKind, provenance binding
│   │       ├── registry.py          # the 38-feature budget, enforced (§3.4)
│   │       ├── grammatical.py       # article/prep/pronoun/aux/conj/adverb/negate rates
│   │       ├── orthographic.py      # punctuation, caps, contraction, repeated punct
│   │       ├── structural.py        # WPS, fragment, passive, imperative, subordination
│   │       ├── temporal.py          # tense shares from token.morph
│   │       └── lexical.py           # ONLY features that require a Dictionary
│   │
│   ├── lexicon/                     # ── THE PLUGGABLE ASSET LAYER
│   │   ├── protocol.py              # Dictionary Protocol, DictionaryMeta, MatchSemantics
│   │   ├── licence.py               # LicenceTier, the refusal gate (§4.5)
│   │   ├── registry.py              # resolve by id@version, content hashing
│   │   ├── formats/
│   │   │   ├── dic.py               # legacy .dic reader/writer (format is public)
│   │   │   ├── tsv.py               # term<TAB>cat1,cat2 — our canonical form
│   │   │   ├── weighted_tsv.py      # term<TAB>score — for continuous norms
│   │   │   └── authored_yaml.py     # brand dictionaries, with per-entry provenance
│   │   ├── bundled/                 # ships in the wheel; licences in LICENCES.md
│   │   │   ├── closed_class.yaml    # negation, hedge, booster, intensifier, contraction,
│   │   │   │                        #   netspeak, vocative — ~1,400 entries, ours, CC0
│   │   │   └── fsa_inventory.yaml   # clean-room function-word inventory for §11.4
│   │   ├── fetched/                 # NOT in the wheel; `timbre lexicon fetch <id>`
│   │   │   └── manifest.yaml        # url, sha256, licence, citation, allowed_uses
│   │   └── authoring/
│   │       ├── build.py             # seed terms → candidate expansion → review queue
│   │       ├── evaluate.py          # KR-20, alpha, coverage, ambiguity, register η²
│   │       └── report.py            # dictionary quality card (§4.6)
│   │
│   ├── norms/
│   │   ├── pack.py                  # NormPack model, load/verify/pin
│   │   ├── register.py              # Register enum, channel→register mapping, matching
│   │   ├── build/                   # reproducible norm-pack construction
│   │   │   ├── sample.py            # stratified sampling plan
│   │   │   ├── compute.py           # per-register mean/SD/quantiles/ICC
│   │   │   └── card.py              # norm-pack datasheet
│   │   └── packs/
│   │       └── bvn1/                # Brand Voice Norms v1 — OUR corpus (§9)
│   │
│   ├── corpus/
│   │   ├── model.py                 # Document, Channel, Corpus, DocSet
│   │   ├── ingest/
│   │   │   ├── html.py              # trafilatura
│   │   │   ├── docs.py              # md/txt/docx/pdf
│   │   │   ├── social.py            # jsonl adapters
│   │   │   └── sitemap.py           # crawl plan (politeness, robots.txt)
│   │   ├── dedup.py                 # MinHash near-dup; boilerplate detection
│   │   └── audit.py                 # the FIRST thing every run prints (§13.1)
│   │
│   ├── stats/
│   │   ├── estimate.py              # Estimate | Insufficient — the safety type (§10)
│   │   ├── se.py                    # two SEs, design effect, report the larger
│   │   ├── gate.py                  # per-feature N_req, document-count gate
│   │   ├── aggregate.py             # doc-mean vs pooled; the Simpson guard (§11.7)
│   │   ├── multiplicity.py          # hierarchical BH over the feature tree
│   │   ├── distance.py              # per-feature deviation; gated Mahalanobis
│   │   ├── composition.py           # CLR on sibling sets only
│   │   ├── fsa.py                   # function-set alignment (LSM method, our inventory)
│   │   └── unmask.py                # Koppel unmasking validity gate (§11.6)
│   │
│   ├── profile/
│   │   ├── fingerprint.py           # InstrumentFingerprint — comparability as a type (§8.3)
│   │   ├── build.py                 # corpus → Profile
│   │   ├── compare.py               # profile vs profile (competitor / history)
│   │   ├── judge.py                 # candidate copy vs profile, with per-feature WHY
│   │   └── model.py                 # Profile, Comparison, Judgement
│   │
│   ├── calibrate/                   # ── THE HARNESS (§12)
│   │   ├── ingest.py                # read a LIWC/Receptiviti score table the USER produced
│   │   ├── pair.py                  # join on doc_id, verify same normalisation
│   │   ├── agree.py                 # Spearman, Pearson, ICC(2,1), Bland-Altman, decile table
│   │   ├── map.py                   # OPTIONAL monotone transform, customer-local only
│   │   └── certificate.py           # signed local artifact; never leaves the machine
│   │
│   ├── report/
│   │   ├── profile_md.py
│   │   ├── judgement_md.py
│   │   ├── json_out.py              # the machine surface
│   │   └── phrasing.py              # the ONLY place claim wording is allowed to live (§15.4)
│   │
│   ├── cli.py                       # typer
│   └── api.py                       # optional FastAPI, off by default
│
├── data/
│   ├── provenance.yaml              # metric → verified finding. CI-gated (§3.5)
│   ├── refusals.yaml                # the machine-readable refusal list (§15)
│   └── tokenization_spec.md         # frozen, versioned, hashed
└── tests/
    ├── golden/                      # frozen fixture → expected features
    ├── property/                    # hypothesis
    ├── licence/                     # the refusal gate must actually refuse
    ├── provenance/                  # every metric traceable, else build fails
    └── validation/                  # human ground truth harness (§17.4)
```

### 1.1 Dependencies, pinned to versions verified on PyPI on 2026-07-30

```toml
[project]
requires-python = ">=3.11,<3.14"
dependencies = [
  "spacy>=3.8.14,<3.9",      # MIT. 3.8.14 released 2026-03-29. There is NO 4.x release.
  "click>=8.4.2,<9",         # MANDATORY EXPLICIT PIN — see note below.
  "typer>=0.27.0,<0.28",     # 0.27.0 (2026-07-15) dropped its click dependency.
  "pydantic>=2.13.4,<3",     # 2.13.4 (2026-05-06). Data model + validation.
  "numpy>=2.5.1,<3",         # 2.5.1 (2026-07-04).
  "scipy>=1.18.0,<2",        # 1.18.0 (2026-06-19). Spearman, bootstrap, ICC pieces.
  "polars>=1.43.1,<2",       # 1.43.1 (2026-07-27). Doc-level feature frames.
  "pyarrow>=25.0.0,<26",     # 25.0.0 (2026-07-10). Parquet.
  "marisa-trie>=1.4.1,<2",   # 1.4.1 (2026-04-08). MIT. Prefix/stem matching.
  "orjson>=3.11.9,<4",       # 3.11.9 (2026-05-06).
  "rich>=15.0.0,<16",        # 15.0.0 (2026-04-12). MIT. Interactive surface.
  "trafilatura>=2.1.0,<3",   # 2.1.0 (2026-06-07). HTML → main text.
]

[project.optional-dependencies]
api  = ["fastapi", "uvicorn"]
stats= ["statsmodels>=0.14.6,<0.15"]   # ICC via mixed models, only if pinned path needed
dev  = [
  "pytest>=9.1.1,<10",       # 9.1.1 (2026-06-19)
  "hypothesis>=6.164.0,<7",  # 6.164.0 (2026-07-30)
  "syrupy>=5.5.3,<6",        # 5.5.3 (2026-07-11). Snapshot tests for reports.
  "pytest-cov", "ruff", "mypy",
]
```

Model artifact: `en_core_web_sm` 3.8.0 (MIT, 12 MB), installed via URL pin, not `spacy download`,
so the model version is reproducible and appears in the fingerprint.

Four hard notes, all verified on this machine or against PyPI:

1. **The `click` pin is not optional.** `pip install spacy` alone currently produces an install
   that dies on `import spacy` with `ModuleNotFoundError: No module named 'click'`, because
   `spacy/cli/_util.py` line 18 does `from click import NoSuchOption` while relying on typer to
   supply click transitively — and typer 0.27.0 dropped that dependency. Timbre pins click
   directly and has a smoke test that does nothing but `import spacy` in a clean venv.
2. **No spaCy 4.x.** The only 4.x artifacts on PyPI are `4.0.0.dev1/2/3`, last uploaded
   2024-04-22, over two years stale, while 3.8.x shipped three releases in March 2026. Design
   against 3.8, pin `<3.9`.
3. **`textdescriptives` is excluded.** Version 2.8.4's `/quality` and `/all` components hard-fail
   on current confection with `ConfigValidationError: [2, 4] is not typing.Tuple[int, int]`,
   the downgrade path is blocked (spaCy requires `confection>=1.3.2`), and the offending
   annotations are still on the repo's main branch with no release since 2024-12-16. Six of its
   components do work, but the two we would want most are exactly the broken ones, and I will
   not take a dependency whose maintenance signal is "commits through 2026-05-05, zero open
   issues, no release in 19 months". The ~6 readability/quality metrics we actually want are
   ~120 lines of our own code with our own tokenization, which we need frozen anyway.
4. **`en_core_web_lg`/`trf` are not upgrades.** sm→lg moves TAG_ACC 97.29→97.38 and DEP_LAS
   89.92→90.21 for 370 extra MB, and SENTS_F actually *drops* 90.68→90.62. `trf` has the worst
   sentence segmentation of the four (SENTS_F 88.56) while having much better parsing (DEP_LAS
   93.84) — so it would degrade words-per-sentence while improving passive detection. Timbre
   ships sm as default, allows `trf` behind a flag, and puts the model id in the fingerprint so
   scores from different models are never silently compared.

---

## 2. Licensing posture

### 2.1 What Timbre ships, and its licence status

| Asset | Ships in wheel? | Licence | Verified how |
|---|---|---|---|
| The engine (all of `timbre/engine/`) | yes | ours (Apache-2.0) | n/a |
| spaCy + `en_core_web_sm` | dependency | MIT | PyPI metadata + model release |
| `closed_class.yaml` (~1,400 entries: negation, hedge, booster, intensifier, contraction, netspeak, vocative) | yes | CC0, ours, hand-authored | authored from grammatical description, not copied from any dictionary; per-entry provenance |
| `fsa_inventory.yaml` (clean-room function-word inventory) | yes | CC0, ours | derived from spaCy POS classes + closed-class enumeration; NOT copied from LIWC or lingmatch |
| `BVN-1` norm pack | yes | CC-BY-4.0, ours | built by us (§9) |
| Concreteness / AoA / valence norms | **no — fetched on request** | unstated ("bronze OA") — legal decision required | Brysbaert 2014, Kuperman 2012, Warriner 2013 are free-to-read at publisher with no declared licence |
| Any LIWC dictionary, any version | **never, under any tier** | prohibited | LIWC-22 EULA + LIWC2015 Operator's Manual (§2.3) |
| NRC lexicons (EmoLex, VAD, …) | **never** | explicitly non-commercial, no redistribution | identical 10-clause TOU across saifmohammad.com pages |
| Empath's 194-category lexicon | **no — available as an opt-in `subject_matter` plugin only** | MIT (verified in LICENSE.txt) | shippable, but adopting 194 topical categories is the failure mode (§3.3) |
| LIWC's Test Kitchen norms workbook | **no — read-only reference, never redistributed** | none stated anywhere in the file | I checked: the XLSX carries no licence, copyright or citation text |

Two entries in that table are the interesting ones.

**The Test Kitchen norms.** They are freely downloadable with no auth or click-through
(verified: HTTP 200, 60,349 bytes, sheet dated 2022-12-14), and they contain 117 variables × 15
registers × (mean, SD) plus a Total column. That is enormously useful *as a sanity anchor* — it
is how I know that register alone explains 62.6% of `Analytic`'s variance and that baseline
choice moves the typical variable by a median of 2.82 z. But the file ships with **no licence,
copyright or citation text whatsoever**, and under the rule that absence of permission is a
blocker, it is safe to read and not established as safe to ship. So: Timbre never redistributes
it, never bundles derived tables from it, and never requires it at runtime. `timbre norms anchor
--liwc-workbook <path>` will read a copy the *user* downloaded and print a comparison, and that
comparison is a local artifact. Every shipped norm number comes from BVN-1.

**The psycholinguistic norms (concreteness, AoA, valence).** These are the highest-validity
measurements available anywhere in this design — Packard & Berger 2020 validated automated
concreteness against three hypothesis-blind judges at ICC(2,3) = 0.86 and automated-vs-human
r = 0.71, versus LIWC's own stated ceiling of ~.15–.20 against self-reports. But all three are
"bronze OA": free to read at the publisher with no declared licence, and the crr.ugent.be
download links are 404. That is a grey zone requiring a lawyer's decision, not an engineer's.
So concreteness is an **opt-in fetched lexicon**, off by default, and the profile explicitly
reports `concreteness: unavailable (lexicon not fetched)` rather than silently omitting it.

### 2.2 The default product has no licence-bearing dependency at all

Run `pip install timbre && timbre profile ./corpus`, and every number you get is computed from
spaCy grammar, our closed-class lists, punctuation, and our norm pack. No lexicon fetch, no API
key, no EULA. That is the point of "the engine is ours": the licence question is entirely
confined to optional assets, and the product is fully functional without any of them.

### 2.3 LIWC: never a dependency, never an input, never a name

The verified findings on this are unambiguous and I will not soften them.

- LIWC-22 EULA (19 Apr 2024), sentence 1: the downloadable program "includes the actual LIWC
  software **and the LIWC-22, LIWC2015, LIWC2007, and LIWC2001 dictionaries**" — the dictionary
  is a *component*. Then: "You may not share or redistribute the LIWC application **or any of
  its components** with anyone or use LIWC for the benefit of any outside party."
- Same EULA: "You are not allowed to modify, reverse engineer, decompile, disassemble **or use
  for any derivative works** the LIWC program **or any of the LIWC components** for any purpose."
  "Any of the LIWC components" reaches the dictionaries. "For any purpose" removes the academic
  carve-out.
- Same EULA, naming our exact product shape: "You should not assume your use is non-commercial
  simply because you are not selling access to the LIWC program **or a product or service built
  around the LIWC program**."
- Same EULA, burden-shifting: "you should assume your use is commercial, and the onus is on you
  to ask for permission from Receptiviti."
- LIWC2015 Operator's Manual, p.~21, in the *Export Internal Dictionaries* section — i.e. the
  exact feature a BYOD architecture would depend on: "LIWC dictionaries are for research
  purposes only and cannot be shared with other labs. **Any commercial use of the LIWC
  dictionaries is forbidden.**"

Consequences, all enforced in code:

1. Timbre ships no LIWC content of any version. Obvious.
2. Timbre does not read a LIWC dictionary even when the *user* supplies it. This is §2.4 and it
   is the biggest change to the briefed stance.
3. Timbre never names an output field `analytic`, `clout`, `authentic` or `tone`. Those four are
   vendor-declared proprietary and non-reproducible; a same-named field computed our way is a
   misrepresentation *independent of licensing*. Our formality metric is `cdi`
   ("categorical-dynamic index"), on our own published scale, with the Pennebaker et al. 2014
   citation attached. Our positivity metric is `emotional_positivity`, with Cohn et al. 2004
   attached.
4. Timbre never claims LIWC compatibility, comparability, or equivalence. §12 measures agreement
   for a specific customer on a specific corpus and prints the number with its confidence
   interval; it does not license a marketing claim.
5. The string "LIWC-22" appears in Timbre's docs only in the context of "Timbre is not LIWC" and
   in citations. Additional reason beyond licensing: every public signal indicates the
   Receptiviti API serves **LIWC2015**, not LIWC-22 — the v2 OpenAPI spec's only LIWC keys are
   `liwc15` and `liwc_extension`, the framework doc says "approximately 6,400 words" against
   LIWC-22's 12,000+, and `cried` is in 5 categories there versus LIWC-22's 10. Nobody may
   assert "uses LIWC-22" without written vendor confirmation.
6. Timbre does not buy an academic LIWC licence for this work. The academic tier is the only one
   with the pipeline-ready CLI ("The Command Line Interface for LIWC-22 is only available to
   academic users") and it is the tier that forbids "a product or service built around the LIWC
   program". Also: 3 lifetime deactivations per serial makes containerised deployment
   impossible regardless of the terms.

### 2.4 "Bring your own dictionary" — the stance's load-bearing claim, and why it fails

This is the part of the brief I was asked to confront, so here is the argument in full.

**The BYOD pitch.** Timbre ships zero LIWC content. A customer who owns a LIWC-22 licence
exports their dictionary using the vendor's own *Export Internal Dictionaries* feature and
points Timbre at the resulting `.dic`. Timbre never possesses it, never redistributes it, and
never derives from it. The customer's licence, the customer's file, the customer's machine.
Superficially this looks like the reader-of-a-file argument that works for, say, a CSV importer.

**Why it fails. Six independent problems, any one of which is fatal.**

1. **"Derivative works … for any purpose."** The EULA prohibits using any LIWC component "for
   any derivative works … for any purpose". A third-party scoring engine consuming the
   dictionary to produce category scores is using the component to produce a work derived from
   it. There is no academic carve-out because the clause says "for any purpose". This is the
   clause that kills BYOD, and note it is *broader* than the redistribution clause — I could
   satisfy every redistribution constraint and still breach this one.
2. **The export feature's own terms.** The single most on-point sentence in the entire corpus
   sits in the *Export Internal Dictionaries* section: "LIWC dictionaries are for research
   purposes only … Any commercial use of the LIWC dictionaries is forbidden." Our commercial
   customer using their exported dictionary in a commercial brand-voice tool is precisely the
   forbidden act. The vendor anticipated the exact workflow BYOD depends on and prohibited it in
   the documentation for that workflow.
3. **The customer's use is commercial by the EULA's own definition.** "If you want to perform
   any research or process data for an outside party that is not part of an academic or
   educational setting, that is a commercial use." An agency scoring a client's copy is
   processing data for an outside party. A brand scoring its own copy for commercial purposes is
   not academic. So even the *academic* licensee who tries this is, per the EULA's definitions,
   engaged in commercial use.
4. **Burden-shifting.** "If you have any questions as to whether your use is non-commercial or
   commercial, you should assume your use is commercial, and the onus is on you to ask for
   permission." A design whose legal defence is "this is arguably permitted" is a design whose
   own governing document instructs it to resolve the argument against itself.
5. **We would be the inducer.** Even if the customer alone bears the breach, shipping a
   documented `--liwc-dic` flag is Timbre actively instructing customers to breach a licence.
   That is a reputational and contributory-liability exposure that no revenue from the feature
   justifies. It also poisons the whole product: one blog post titled "brand-voice tool tells
   users to violate the LIWC EULA" costs more than the feature earns.
6. **It does not even work technically.** The legacy `.dic` format is publicly specified and
   independently reimplemented under MIT, so a `.dic` reader is legally clean *as a format
   reader*. But LIWC-22's actual format is `.dicx`, which is **documented nowhere** — I could not
   find a spec on liwc.app, in the manual, or in any of the three help pages. So supporting
   LIWC-22's real artifact would require reverse-engineering the format, which the EULA
   prohibits by name ("reverse engineer"). And the export path emits the *legacy* dictionaries at
   best. And separately, per the vendor: "calculation of the 'Analytic Thinking' summary measure
   relies on LIWC-22's internal dictionaries and **cannot be calculated when using a custom
   dictionary file**" — so even inside LIWC, the custom-dictionary path forfeits the summary
   variables. A BYOD architecture buys you 52 topical categories that §3.3 argues you should
   suppress anyway, and loses the one thing you wanted.

**Verdict: the stance as briefed is wrong on this specific point, and I am overriding it.**
Timbre implements the `Dictionary` interface, and implements a legacy-`.dic` *format* parser
because the format is unencumbered and useful, and then **refuses to load any file that looks
like a LIWC dictionary**, with a specific error message and a link to the reasoning. §4.5
specifies that gate.

**What survives, and it is most of the value.** The interface's real customers are:

- **Brand-authored dictionaries.** A brand has 40 preferred terms, 60 banned terms, three
  house-specific concept categories ("sustainability language", "developer-audience register",
  "claims requiring legal review"). Today they check these with grep. Timbre gives them a
  dictionary with match semantics, per-entry provenance, internal-consistency statistics, and
  the same confidence intervals and sample-size gates as every other feature. This is the
  Dictionary Workbench idea, which the research names as one of the two highest-value extension
  points — and it is entirely ours to build.
- **Verified open lexicons**, fetched not bundled, each with its own licence record: concreteness,
  age-of-acquisition, valence/arousal/dominance, MPQA subjectivity (GPL — usable, virally, and
  therefore fetch-only and never linked into the wheel), Empath as an explicitly-labelled
  non-voice topical plugin.
- **Customer-licensed third-party lexicons** the customer is entitled to use — a paid industry
  taxonomy, an internal terminology database, a translated glossary. This is where the
  interface earns its keep in enterprise deals, and none of it touches LIWC.
- **The calibration harness (§12)**, which needs the *interface* to exist so that a customer can
  align our category set to their LIWC category set for comparison purposes — but which reads
  LIWC *scores*, never the LIWC dictionary.

**The one path that is genuinely permitted, and why we still do not take it.** A paid Receptiviti
API subscription expressly licenses building "Your Applications", and brand/marketing is a
vendor-marketed use case. But: $1,000/month for the LIWC Core framework on top of a $500/month
base, three-month non-refundable minimum, sales-gated; §3(h) forbids "extracting and/or reusing
heuristics, thresholds or other operational learnings from outputs" — which is *exactly* what a
brand baseline is; the General prohibition bars any use that "reduces or eliminates your
functional reliance on the API"; §3(i) bars even *retaining* benchmark analyses; §12(d) requires
destroying all Score-derived artifacts on termination; and the Restricted Areas clause is a
**representation and warranty** that you will not use the API in relation to personal
information of EU/EEA or California persons, against a **$50 aggregate liability cap** plus full
indemnity. Timbre is designed for a Romania-based engineer with European customers. That
warranty is not survivable for any user-generated-text feature, and brand copy in a CMS is one
schema change away from containing a customer testimonial. Assay (`design-wrap.md`) takes this
path and documents its consequences honestly; Timbre declines it.

### 2.5 One posture note that constrains this document

Receptiviti Terms §3(i) bars performing, publishing **or retaining** "any benchmark or
performance tests or analysis" of the API or its Scores. That clause constrains this very
research programme's artifacts. Timbre's answer: the calibration harness produces a
**customer-local** artifact only (§12.4), Timbre's own repo contains no LIWC-vs-Timbre benchmark
results, and if we ever hold a Receptiviti subscription, the calibration feature must be
disabled for that account. Both these facts are printed by `timbre calibrate --explain`.

---

## 3. What Timbre measures, and the discipline that keeps the list short

### 3.1 Two layers, no third

**Layer 1 — features.** Named after the *measurement*, never the construct.
`definite_article_rate`, `second_person_pronoun_rate`, `passive_share_finite`,
`verbless_fragment_share`, `hedge_marker_rate`. This is enforced by a test that rejects any
feature id matching a construct blocklist: `warm*`, `authentic*`, `confiden*`, `trust*`,
`sincer*`, `personality`, `clout`, `analytic`, `tone`, `emotion*`, `sentiment`, `honest*`,
`persuasi*`. Rationale from the verified findings: **no published crosswalk from LIWC-style
categories to named brand-voice dimensions exists**, so a field named `warmth` ships an untested
hypothesis as a fact.

**Layer 2 — axes.** Declared weighted composites of Layer-1 features, each with a provenance
record. Declared, not discovered: a between-brand factor analysis and a within-brand one are
different solutions to different questions, and choosing one silently is a defect.

**There is no Layer 3.** No single "Brand Voice Score". The six framings of "on brand"
(centroid distance, brand classifier, rule compliance, style alignment, drift, competitor
differentiation) are six different questions that can disagree about the same asset
simultaneously; averaging them produces a weighted opinion with hidden weights. Note also that
the one vendor in this market who publishes a formula — Acrolinx, "the average of all the goal
scores rounded to the nearest whole number" — has a score that changes when *configuration*
changes rather than when the writing changes. That is the failure mode.

### 3.2 The metric inventory, every row traceable

Legend: **G** = computed from spaCy grammar (no lexicon). **O** = orthographic. **S** = syntax.
**D** = requires a Dictionary. **X** = requires a fetched lexicon.

#### Axis A1 — `formality` (the anchor)

| Feature | Kind | Provenance |
|---|---|---|
| `cdi` | G | **CDI = 30 + article + preposition − personal pronoun − impersonal pronoun − auxiliary verb − conjunction − adverb − negation**, published verbatim with unit weights in Pennebaker, Chung, Frazee, Lavergne & Beaver (2014), PLOS ONE 9(12):e0115844, CC BY, p.5. Factor-vs-additive r(25,973) = .98, α = .71. Computed on **our** scale, named `cdi`, never `analytic`. |
| `definite_article_rate`, `indefinite_article_rate` | G | CDI term, split because spaCy can distinguish them and LIWC cannot. |
| `preposition_rate` | G | CDI term. Independently: Xu et al. 2016 (ICWSM, n=219 brands, 10,950 survey responses) found prepositions ↑ → Competence perception (corporate β = 0.16, secure 0.12, successful 0.08). |
| `personal_pronoun_rate`, `impersonal_pronoun_rate` | G | CDI terms. Xu et al.: first/second-person pronouns ↓ → Sophistication (upper-class β = −0.20). |
| `auxiliary_verb_rate`, `coordinating_conj_rate`, `subordinating_conj_rate`, `adverb_rate` | G | CDI terms (conj split, again because the parser can). |
| `negation_marker_rate` | G+D | CDI term. Computed from `dep_ == "neg"` **plus** the closed-class list, because `dep_=="neg"` misses determiner negation ("No refunds" → `No` is `det`) and morphological negation ("unhelpful") entirely. |
| `long_word_share` (≥7 chars) | O | LIWC's `BigWords`; the crudest concreteness proxy and the only one available without a fetched lexicon. |
| `contraction_rate` | G | Shopify Polaris publishes exactly two hard computable rules and "use contractions" is one. Computed via `token.norm_` ≠ `token.lower_` on the closed contraction set. |

Four independent lines converge on this axis: the published CDI; PC1 of LIWC's own 116×15 norm
matrix (28.5% of variance, ordering admissions-essays/Congress/NYT against
conversation/stream-of-consciousness/movie-dialogue); Xu et al.'s prepositions-up /
pronouns-down → Competence and Sophistication, whose conclusion is verbatim "a formal language
style could enhance the perception of Competence and Sophistication"; and the Nielsen Norman
Group's "Formal vs. casual", one of the four tone dimensions brand teams already use. It is also
the **only** dimension in this entire research programme with independent convergent support.
It is the anchor axis and the first vertical slice.

#### Axis A2 — `reader_address`

| Feature | Kind | Provenance |
|---|---|---|
| `second_person_pronoun_rate` | G | Cruz, Leonhardt & Pezzuti (2017), *J. Interactive Marketing*: "The presence (vs. absence) of second person pronouns in online brand messaging enhances involvement and brand attitude for consumers that are lower, but not higher, in collectivism." The one brand-specific experimental link from a countable feature to a receiver outcome. Also cheap: `you` at p=1.67% is among the least sample-hungry variables. |
| `first_person_plural_rate` | G | Reported as a **rate**, never as warmth or communality. LIWC's own authors: first-person plural has *not* been found to relate to relationship quality; and the Royal We problem means brand copy contains institutional "we", not the inclusive "we" that was validated. TP2010's own appendix hedges the label with "(sometimes)". |
| `first_person_singular_rate`, `third_person_rate` | G | CDI inputs; reported as rates. |
| `imperative_clause_share` | S | Measured on this machine: purpose-built samples separated 80.0% vs 0.0%. |
| `question_share`, `question_mark_rate` | S/O | Measured: 0 mismatches on a 22-case labelled probe — the most reliable syntactic detector we have. |
| `vocative_rate` | D | Closed-class list. |

#### Axis A3 — `emphasis`

| Feature | Kind | Provenance |
|---|---|---|
| `exclamation_rate` | O | PC3 of the norm matrix (13.4%) is expressive punctuation and affect against cognitive-connective density. `Exclam` has one of the lowest N_req in the whole instrument (1,641 words at the ⅓-between-register-SD criterion with K=1.26). Maps to NN/g "Matter-of-fact vs. enthusiastic". |
| `all_punctuation_rate` | O | N_req **1,290 words** — the single cheapest variable of 111. The only one measurable on ~1.3 pages of copy. |
| `allcaps_span_rate` | O | Also a required *guard*: ALL-CAPS destroys tagging ("BUY NOW" tags NNP NNP), so this feature and the mitigation in §5.4 share one implementation. |
| `repeated_punctuation_rate`, `intensifier_rate` | O/D | Closed-class list for intensifiers. |

#### Axis A4 — `sentence_architecture`

| Feature | Kind | Provenance |
|---|---|---|
| `words_per_sentence_median`, `words_per_sentence_iqr` | S | Median not mean: WPS is one of the most within-register-volatile variables (median within-register CV places it near the top) and the norms disagree with each other about it — the workbook says Conversations WPS 21.51 while manual Table 3 says 5.77, a 4× discrepancy I could not resolve. IQR ships alongside because the spread is the interesting part. |
| `verbless_fragment_share` | S | Measured on this machine: "Made in Italy." and "Built for teams." produce a VBN root with **no** `nsubjpass` and no `auxpass`, so verb-based recipes miss them entirely — and verbless elliptical headlines are extremely common in marketing copy. This is why passive rate must be computed over sentences *containing a finite verb*, with the verbless fraction reported as its own signal. |
| `passive_share_finite` | S | `dep_ in {nsubjpass, auxpass, csubjpass}`. **Irreducible precision ceiling, stated in the report:** adjectival passives ("The door is closed.") have an *identical* parse to true passives, and reduced participials ("The data collected last year shows growth.") are missed by design. Measured 2 mismatches on a 22-case probe. |
| `subordination_rate`, `coordination_rate` | S | Altakrori et al. 2021 (Findings of EMNLP): "stylometric features with part-of-speech tags are the least susceptible to topic variations" — POS n-grams 16.6% cross-group error versus word n-grams 29.6% and fine-tuned BERT 47.0%. An LLM is not an escape from topic confounding; POS structure is the best-behaved family available. |

Timbre's genuine advantage over any dictionary lives in this axis. These features **cannot be
computed by a word list at all**, which means they are precisely the part of the instrument
where a LIWC licence buys nothing.

#### Axis A5 — `commitment`

| Feature | Kind | Provenance |
|---|---|---|
| `present_tense_share`, `past_tense_share`, `future_tense_share` | G | Packard, Berger & Boghrati 2023: NLP of >500,000 reviews shows present (vs past) tense increases perceived helpfulness and persuasion by signalling certainty. Computed from `token.morph.get("Tense")` — note this returns a **list** (`['Past']`), so `== "Past"` silently never fires. LIWC's own focus* categories carry KR-20 .98/.96/.92, i.e. this is a well-behaved family in either implementation. |
| `modal_verb_rate`, `hedge_marker_rate`, `booster_marker_rate` | G/D | **Mandatory caveat shipped inside the report body, not in docs:** in brand copy, high hedge and modal rates are overwhelmingly *legal hedging on claims* ("may", "could", "up to"), not epistemic uncertainty. TP2010 assigns Discrepancy no psychological correlate at all — the appendix cell is blank. The axis is named for the measurement; the report text says "hedging density", never "confidence". |

#### Axis A6 — `concreteness` (opt-in, requires fetched lexicon)

| Feature | Kind | Provenance |
|---|---|---|
| `concreteness_mean`, `concreteness_low_share` | X | Packard & Berger (2020), JCR 47(5):787–806: concreteness scored from the Paetzold & Specia (2016) lexicon (85,000+ words, 100–700 scale), validated against **three hypothesis-blind judges at ICC(2,3) = 0.86, automated-vs-human r = 0.71, p < .001**; a 1-SD rise improves customer satisfaction ~9% and spending ≥13%. Robustness-checked against Brysbaert et al. 2014. |
| `age_of_acquisition_mean` | X | Kuperman et al., 30,121 content words rated in years. LIWC has no equivalent. |

This is the **highest validity coefficient in the entire design** — r = 0.71 against blind human
judges, versus LIWC's own stated ceiling of ~.15–.20 against self-reports and .15–.30 against
judges. It is also not a LIWC category at all. That asymmetry is the strongest single argument
that the dictionary is the replaceable part.

#### Cross-axis: `style_alignment` (the "is this on brand" metric)

Function-set alignment, computed by the published Language Style Matching method over **our own
clean-room function-word inventory**, in One-to-Many mode (candidate vs the weighted average of
the approved corpus). Full spec in §11.4. LSM is a *method*, not a dictionary, so it touches no
IP; and it is the one construct in the LIWC family that is defined between two texts and never
posits an author psyche, which is why it survives the transfer to institutional copy.

#### Not voice, shipped separately

- **`conventions`** — brand-declared countable rules: contraction use, reading-level target,
  sentence-length cap, exclamation cap, passive cap, banned/preferred terms, inclusive-language
  checks. Rationale: clarity, directness and concision are wanted by essentially *every* brand
  guide (NN/g, Mailchimp, Atlassian, Polaris) and therefore do not differentiate brands. Label
  them quality, not voice. Note also that Polaris explicitly declines to publish a tone
  framework at all ("don't worry too much about voice and tone, just focus on sounding human"),
  which breaks any design premised on every brand having 3–5 declared attributes.
- **`subject_matter`** — off by default, requires a user-supplied or fetched topical dictionary,
  cannot enter any voice claim, and cross-industry comparison on it is blocked at the API level.

### 3.3 Why Timbre ships no topical dictionary by default — even though the interface exists

This is the sharpest tension in the hybrid stance. I built a dictionary interface and then set
its most obvious payload to off. The reasoning:

Of LIWC's 112 published percentage/structural variables, **52 (46%) sit in purely referential
topic branches**, and in LIWC's own norms those behave as industry classifiers: `food` runs
6.07× its grand mean in restaurant reviews, `politic` 6.38× in Congressional speeches, `health`
6.33× in admissions essays. The decisive matched-register test is NYT versus Congressional
speeches — both formal, prepared, professionally edited, institutionally authored, differing
mainly in subject matter — where style variables move 0–10% (`article` 1.1× fold, `prep` 1.0×,
`conj` 1.0×, `BigWords` 1.0×) while topical variables move 2–6× (`leisure` 5.7×, `food` 4.3×,
`tech` 2.5×). Median coefficient of variation across the 15 registers: 0.26 for 19 style
variables versus 0.63 for 24 topical ones; median fold range 2.8× versus 11.1×.

And Xu et al. 2016 shows the mechanism with published coefficients: sport words drove *masculine*
(β = 0.38), *rugged* (0.20), *tough* (0.18) — while their own Table 1 lists the top "masculine"
brands as ESPN, Dick's, Advance Auto Parts, Home Depot, Lowe's. That is an industry classifier
wearing a personality label. Their Personal Concerns branch was the single largest contributor
to their models at 23.1%, versus Linguistic Processes at 13.2%.

**Suppression, not statistical control.** Control attenuates a confound; suppression removes it.
So the default engine authors no `moral`, `reward`, `power`, `affiliation`, `achieve`,
`prosocial`, `insight`, `cause`, `certitude`, `tentat`, `discrep` or `allure` category — and
declines Empath's shippable MIT 194-category lexicon by default for the same reason. Adopting
194 topical categories *is* the failure mode; a clean licence does not make a confound into a
measurement.

**Said out loud: this deletes everything that sounds interesting to a strategist.** No
moralisation score, no "power language" index, no affiliation trend. It will be commercially
unpopular. Every competitor will return a number. My answer is that the interface exists
precisely so that a customer who wants topical categories can enable them **as
`subject_matter`, explicitly labelled non-voice, with cross-industry comparison blocked** — which
is more honest than either suppressing them silently or shipping them as personality.

One correction to a tempting shortcut, since the interface makes it easy: `allure` is *not* an
advertising-persuasion measure despite being "derived from the world of advertising". Its
exemplars are `have, like, out, know`, its η² across registers is 0.550 (12th-most
register-determined of 117), and it peaks in Conversations (11.59) and bottoms in NYT (2.91). It
is an informality marker. Casual speech is not more persuasive than the New York Times.

### 3.4 A hard feature budget of 38, justified by measured dimensionality

PCA of LIWC's published 116 × 15 norm matrix gives a **participation ratio of 6.75** — about
seven independent things, not 116. Four components explain 67.5% of variance; six explain 81%.
A dashboard of 118 numbers overstates its own information content by more than an order of
magnitude, and that gap is where spurious insights are manufactured. Timbre ships ~38 features
across six axes plus two non-voice surfaces, and `registry.py` refuses to load a 39th without an
explicit budget-increase decision recorded in `provenance.yaml`.

Corollary for the dictionary layer: **a loaded dictionary does not raise the budget.** Adding
`subject_matter` with 40 categories does not add 40 features to the profile; it adds one opt-in
surface with its own gates, its own multiplicity correction, and its own non-voice label.

### 3.5 Provenance as a build gate

`data/provenance.yaml` maps each feature and axis to a specific finding with a locator:

```yaml
cdi:
  kind: grammatical
  formula: "30 + article + prep - ppron - ipron - auxverb - conj - adverb - negate"
  source:
    citation: "Pennebaker, Chung, Frazee, Lavergne & Beaver (2014). PLOS ONE 9(12):e0115844"
    locator: "p.5, unit-weighted CDI"
    licence_of_source: "CC BY"
    verified: true
    verified_by: "research/verify-formulas.md"
  scale: "own; publish BVN-1 percentiles; NEVER named analytic"
  refuses: ["liwc_comparability", "absolute_interpretation"]
  reliability_tier: A
```

A test walks the registry and **fails the build** if any shipped metric lacks a provenance
record, or cites a source marked `unverified`, or names a construct on the blocklist. That is
the mechanism which makes "every metric traceable to a verified finding" a property of CI rather
than an aspiration.

---

## 4. The dictionary interface — the pluggable asset, specified

### 4.1 The protocol

```python
# lexicon/protocol.py
from typing import Protocol, Literal, Iterable

MatchSemantics = Literal[
    "exact",        # token.norm_ == entry
    "prefix",       # LIWC's `hungr*` semantics; via marisa-trie
    "phrase",       # multi-token, via PhraseMatcher on NORM
    "regex",        # explicitly discouraged; per-entry, budget-capped
]

class DictionaryMeta(BaseModel):
    id: str                       # "closed_class", "brysbaert_concreteness", "acme_house_terms"
    version: str
    content_sha256: str           # hashed AFTER canonicalisation; enters the fingerprint
    licence: LicenceRecord        # spdx | "unstated" | "proprietary-customer"
    allowed_uses: set[Use]        # {profile, judge, compare, subject_matter, calibrate_map}
    is_voice_bearing: bool        # False → structurally cannot enter a voice claim
    citation: str | None
    entry_count: int
    category_count: int
    psychometrics: DictPsychometrics | None   # KR-20, alpha, coverage — see §4.6

class Dictionary(Protocol):
    meta: DictionaryMeta
    def categories(self) -> Iterable[str]: ...
    def semantics(self, category: str) -> MatchSemantics: ...
    def entries(self, category: str) -> Iterable[str]: ...
    def weights(self, category: str) -> dict[str, float] | None: ...   # continuous norms
```

Two design decisions worth naming.

**`is_voice_bearing` is a field on the dictionary, not a flag at the call site.** A topical
dictionary carries `is_voice_bearing=False` in its own metadata, and `profile.build()` raises if
a non-voice-bearing dictionary is passed to a voice axis. The confound cannot be enabled by a
caller mistake; it requires editing the dictionary's own manifest, which is a reviewable act.

**`allowed_uses` is checked at load, not at use.** A customer-proprietary lexicon may be usable
for judging their own copy but not for competitor comparison. That is a licence property of the
asset, so it lives with the asset.

### 4.2 Formats

- **`tsv`** — canonical. `term<TAB>cat1,cat2,cat3`. Overlapping categories are the point: one
  word must be able to increment several counters, because a single term legitimately belongs to
  multiple categories (LIWC's `cried` is in 10). Percentages therefore do not sum to 100 and
  parent categories do not equal the sum of their children — a fact the report states explicitly
  rather than hiding.
- **`weighted_tsv`** — `term<TAB>value`. For continuous norms (concreteness, AoA, valence).
  Aggregated as a coverage-weighted mean with the coverage fraction reported alongside, because
  a mean concreteness over 31% of tokens is a different measurement from one over 78%.
- **`authored_yaml`** — brand dictionaries. Per-entry provenance and review state:
  ```yaml
  id: acme_house_terms
  version: "3"
  is_voice_bearing: false
  categories:
    sustainability_claim:
      semantics: phrase
      entries:
        - term: "carbon neutral"
          added_by: legal
          added: 2026-06-02
          rationale: "requires substantiation per EU Green Claims"
          reviewed_by: [rmoore, alegal]
  ```
- **`dic`** — the legacy LIWC-format *parser*, shipped because the format is fully and publicly
  specified in the LIWC2001 manual (percent-delimited category header, `number<TAB>name`, body of
  `word<TAB>categories`, up to 99 categories) and has been independently reimplemented under MIT.
  The format is unencumbered even though LIWC's word lists are not. It exists so that customers
  with *their own* legacy-format dictionaries — and there are many non-LIWC ones — can use them
  without conversion. It is guarded by §4.5.

`.dicx` is **not supported**: the format is documented nowhere, and reverse-engineering it is
prohibited by name in the EULA.

### 4.3 Matching mechanics

Measured on this machine, on 45,802 tokens of real prose:

| Mechanism | Throughput | Use |
|---|---|---|
| `PhraseMatcher` (`attr="NORM"`), 20,166 patterns | 7,010,779 tok/s, 0.47 s build | exact + phrase entries |
| `marisa-trie` prefix lookup over `token.norm_` | 2,568,949 tok/s | `stem*` entries |
| `Matcher` with per-stem `{"LOWER": {"REGEX": "^stem"}}` | **3,332 tok/s** | **never.** ~2,100× slower with 15× fewer patterns |

Four rules, each from a verified failure:

1. **Match on `attr="NORM"`, not `LOWER`.** On "We don't quit", `LOWER` matched only `not` and
   missed `n't`; `NORM` matched both. A negation category built on `LOWER` undercounts negation
   in all contraction-bearing copy — i.e. in all conversational brand voice.
2. **Never call `spacy.util.filter_spans` on dictionary matches, and never write them to
   `doc.ents`.** Verified locally: with `love` registered under both AFFECT and POSEMO, raw
   `PhraseMatcher` returned both, and `filter_spans` kept only POSEMO. `doc.ents` forbids
   overlaps outright. Multi-category membership is a requirement, not an artifact.
3. **`PhraseMatcher` cannot do prefix matching at all** — a pattern `frustr` matches only the
   literal token `frustr`, never `frustrated`. Prefix entries go to the trie. Verified.
4. **`attr="LEMMA"` requires patterns built with `nlp()` rather than `nlp.make_doc()`** (else
   error E155), which costs a full pipeline run over every pattern. We therefore use NORM and
   handle inflection with prefix entries, at a documented accuracy cost.

### 4.4 The complexity cost, quantified, and the condition for deleting it

I was asked to confront this, so here is the bill.

| Cost | Size |
|---|---|
| `lexicon/` package (protocol, 4 formats, registry, licence gate, authoring, evaluate) | ~1,500 LOC + ~900 LOC tests |
| Comparability tax: every stored score must carry the dictionary set's ids **and content hashes**, or scores from two runs are not comparable | ~120 LOC in `fingerprint.py`, plus a migration path every time a bundled list changes |
| New failure-mode class: a dictionary that loads but is bad (low internal consistency, poor coverage, ambiguous entries) | the whole of §4.6 exists only because of this |
| Cognitive cost: "which dictionary produced this number" becomes a question a user can ask and must be able to answer | every report gains a provenance block |
| Multiplicity cost: each enabled dictionary category is another test in the family | `multiplicity.py` must treat dictionary categories as a separate hierarchy branch |

Against that: the engine's 30 grammatical/orthographic/structural features need **no dictionary
at all**, and they carry all four convergent lines of evidence in the design. If I deleted the
dictionary layer entirely, I would lose: hedges/boosters/intensifiers/vocatives (recoverable as
hardcoded closed-class constants, ~200 LOC, no interface), concreteness (recoverable as a single
purpose-built loader), the brand-authored dictionary (not recoverable), and the calibration
category mapping (not recoverable). Timbre would become Cadence.

**The condition under which I delete it:** if, after five design-partner engagements (§17.4's
recruitment gives us access to exactly these people), fewer than three have asked to define
their own countable categories, the abstraction is scaffolding for a use case that does not
exist and should be replaced by two hardcoded loaders. I would rather write that sentence in the
design than discover it in year two. This is the single largest risk to the hybrid stance and it
is a *product* risk, not a technical one.

### 4.5 The licence gate — a refusal implemented in code

```python
# lexicon/licence.py
class DictionaryRefused(Exception): ...

LIWC_FINGERPRINTS = (
    # Structural signatures of a LIWC-exported dictionary. Checked on load.
    "category-name set overlaps LIWC-22's published 117-variable set by >= 60%",
    "header contains 'LIWC' / 'Pennebaker' / 'Receptiviti' / 'Test Kitchen'",
    "known content hash of any published LIWC dictionary export",
    "entry count in 5,500-6,800 (LIWC2015) or 11,000-14,000 (LIWC-22) AND >= 40 categories"
        " AND >= 25% of entries end in '*'",
)

def guard(d: DictionaryMeta, entries) -> None:
    if looks_like_liwc(d, entries):
        raise DictionaryRefused(
            "This file appears to be a LIWC dictionary. Timbre will not load it.\n"
            "The LIWC-22 EULA prohibits using any LIWC component 'for any derivative works "
            "... for any purpose', and the LIWC2015 Operator's Manual states in the "
            "Export Internal Dictionaries section that 'Any commercial use of the LIWC "
            "dictionaries is forbidden.'\n"
            "See: timbre docs refusals#liwc-dictionary\n"
            "If you need LIWC scores, run LIWC yourself under your own licence and use "
            "`timbre calibrate` to measure agreement with Timbre's metrics."
        )
```

Three honest caveats about this gate, because a gate that oversells itself is worse than none:

- **It is a speed bump, not a lock.** A determined user renames categories and defeats it. Its
  purpose is (a) to stop the *accidental* breach, which is the common case, and (b) to make
  Timbre's position unambiguous in the artifact itself, not just in a doc nobody reads.
- **It will produce false positives.** A brand that independently authors categories named
  `article`, `prep`, `we`, `you` will trip the 60% overlap heuristic. The error message therefore
  names which check fired and offers `--i-am-not-loading-liwc` with a mandatory free-text
  attestation that is written into the profile's provenance block and appears in the report.
  That converts an unstoppable action into a recorded one.
- **It is not legal advice and does not transfer liability.** The gate is a good-faith
  engineering control. A lawyer signs off on the posture; §2.3's clauses are the reason, not the
  gate.

Tests in `tests/licence/` construct a synthetic LIWC-shaped dictionary and assert the refusal
fires; construct a legitimate brand dictionary with 8 overlapping category names and assert it
does not.

### 4.6 Dictionary quality — the thing that stops us shipping a worse LIWC

Any loaded dictionary gets a **quality card** before it may produce a reportable number:

- **KR-20 per category**, computed on binary present/absent over the norm corpus — *not*
  Cronbach's alpha. LIWC's own manual is explicit that alpha "tends to sorely underestimate
  reliability in language categories due to the highly variable base rates" and recommends KR-20
  instead. The worked example is decisive: `determiners` has α = −0.19 and KR-20 = 0.95.
- **Cronbach's alpha reported alongside, labelled as a pessimistic bound**, so the two bracket
  the truth. (Also: KR-20 near 1.00 on huge categories is a document-length artifact of binary
  scoring — `Linguistic` has KR-20 1.00 with α 0.36 — so the card prints both plus the base rate
  and refuses to interpret either alone.)
- **An explicit closed-class carve-out.** `article` has KR-20 0.61 with only three keywords, and
  a naive reliability gate would suppress the variable that drives the anchor axis. Closed-class
  categories are exempt from the KR-20 floor and are flagged `closed_class: true`, with the
  reason printed. Same for `they` (KR-20 0.69, seven keywords).
- **Coverage** — what fraction of the corpus's tokens the dictionary matches at all. LIWC's
  general-text baseline is 80–90% `Dic`, and LIWC's own corpus-eligibility gate was `Dic >= 65`.
  Out-of-domain coverage collapse is the documented failure: older LIWC versions captured "around
  66% of the words in software engineering text, discarding words such as API, XML, URI, HTTP".
  Brand copy is out-of-domain for LIWC in exactly the same way.
- **Ambiguity audit** — entries whose category assignment is context-dependent. The canonical
  case is `cookie` in a `food` category meaning a browser token. A *missing* word only depresses
  coverage; a *mis-categorised* word inflates a real category with no detectable signal. The
  audit surfaces the top-N entries by (frequency in corpus × number of distinct spaCy POS tags
  observed) for human review.
- **Register η²** — one-way ANOVA of each category across BVN-1's channels. A category with
  η² > 0.5 is a channel detector, not a voice measure, and the card says so. (LIWC's own
  `Conversation` is 0.607 and `assent` 0.628; those are register classifiers.)
- **Base-rate → N_req** — the per-category minimum word count (§10.3), computed, not assumed.

A dictionary that fails its floors loads in `tier: D` and its categories are computed and stored
but never rendered as a number in a report — they appear as `insufficient_reliability`. This is
the mechanism by which the pluggable-dictionary architecture does **not** become a licence to
ship arbitrary word lists as measurements.

---

## 5. The instrument: tokenization, segmentation, cleaning

This section is short on prose and long on frozen decisions, because a measured probe on this
machine moved `BigWords` by **13.97 percentage points** purely by changing the tokenization
rule — two to five between-register standard deviations, far more than any plausible difference
between two brands. Word count is the denominator of every rate in the product; if it is not
frozen, nothing downstream means anything.

### 5.1 The pipeline

```python
# engine/nlp.py
SPACY_MODEL      = "en_core_web_sm"   # 3.8.0, MIT model artifact, URL-pinned
SPACY_EXCLUDE    = ["ner"]            # ~1.7x throughput; NER is unused
KEEP             = ["tok2vec", "tagger", "parser", "attribute_ruler", "lemmatizer"]
```

`attribute_ruler` and `lemmatizer` are kept even though we match on NORM, because `pos_` and
`morph` are produced *by* `attribute_ruler` — English spaCy models contain **no morphologizer**,
so `token.pos_` and `token.morph` are a deterministic rule-based function of `token.tag_`. That
has two consequences we must state: POS and TAG are one signal rather than two, and English
`morph` is sparsely populated, so **absence of a morphological feature is not evidence of its
opposite**. `nlp.analyze_pipes()` must not be trusted for ordering — it reports `attribute_ruler`
as `assigns=[]` despite setting `pos_` and `morph`, and reports every component as `requires=[]`.

### 5.2 Frozen tokenization

The probe found `len(doc)` = 14, non-punct/non-space = 10, `is_alpha` = 6, `text.split()` = 9 for
a single sentence: a **2.3× range**, which propagates to a 1.5× ambiguity in every standard
error. The decision, versioned as `TOKENIZATION_SPEC = "timbre-1"` and hashed into the
fingerprint:

```
WORD  := a spaCy token where not token.is_space and not token.is_punct
         and not token.like_url and not token.like_email
         and token.text not in {"#", "@"}
         and not (token.text.startswith("@") or token.text.startswith("#"))
```

Explicitly:

- **`n't` counts as a word.** It is `is_alpha=False`, so an `is_alpha` filter silently deletes
  negation — the single most damaging tokenization mistake available, because negation is a CDI
  term.
- **Emoji count as words** and are reported as their own feature. They are `is_punct=False`,
  `is_alpha=False`, `pos_="NOUN"`. Note LIWC's manual never uses the word "emoji" once and
  documents only ASCII emoticons, so whether LIWC matches Unicode emoji at all is unknown —
  another reason our numbers are ours.
- **Numerals count as words.** LIWC's behaviour here is undocumented; ours is documented.
- **Punctuation is excluded from the word denominator but counted for punctuation rates**, with
  the rate denominator being *words*, and that fact printed next to the number.
- **Do not strip periods from abbreviations.** Verified failure mode: stripping turns `U.S.` into
  `US`, which a first-person-plural category counts as a pronoun, and `a.m.` into `am`, an
  auxiliary verb. Leaving them in creates false sentence boundaries, so §5.3 handles this at the
  segmenter instead.
- **Never remove stopwords, lemmatise, or stem before measurement.** Style words are ~0.5% of
  vocabulary but ~55% of all words used, and NLTK's stopword list is essentially the function-word
  inventory underpinning every CDI term. There is a live cautionary example: the one study that
  stopword-filtered before running LIWC reported LIWC's worst error of four tools (openness MAE
  2.643 on a 1–5 scale).

### 5.3 Block-aware segmentation

Marketing copy is not prose. It is headings, bullets, table cells, CTAs. Sentence-boundary
detection across a heading and the paragraph below it fuses them and corrupts every per-sentence
metric.

1. Ingest preserves **block structure** (heading, paragraph, list-item, cell, caption, CTA) as
   `Document.blocks`.
2. Each block is parsed **independently**; a block boundary is a hard sentence boundary.
3. A block with no terminal punctuation is one sentence.
4. `words_per_sentence` is computed within block and aggregated as a **median with IQR**, never a
   mean — WPS is among the most within-register-volatile variables in the published norms, and the
   two authoritative norm sources disagree with each other by 4× on it.
5. Abbreviation handling: a curated exception list (`Inc.`, `Ltd.`, `U.S.`, `e.g.`, `i.e.`, `a.m.`,
   `Dr.`, `vs.`, …) is added to the tokenizer, so periods are *kept* in the token and do not
   trigger a boundary.

### 5.4 Normalisation, and the ALL-CAPS guard

The cleaning recipe replicates BVN-1's construction exactly — a norm is a norm *for text cleaned
this way*, and LIWC's own norms are conditioned on filters (English only, ≥100 words, `Dic`≥65,
bot-filtered, ≤10,000 words, URLs/emails/hashtags/@mentions stripped) which anyone comparing
against them must replicate or the comparison is meaningless.

```
strip:      URLs, emails, @mentions, #hashtag markers (keep the word), HTML/code blocks,
            runs of >5 identical letters or punctuation marks, timestamps, nav/footer boilerplate
preserve:   contractions, punctuation, casing (recorded before folding), emoji, block structure
record:     allcaps_span_rate BEFORE folding — it is both a feature and a guard
fold:       spans of >=2 consecutive all-caps tokens are lowercased for PARSING ONLY
```

The ALL-CAPS fold is mandatory and is measured: `"BUY NOW"` tags as `NNP NNP`, turning an
imperative verb into a proper noun and breaking imperative, passive and modality detection
simultaneously. Title Case is largely benign and is left alone. Brand copy is full of all-caps
CTAs, so without this guard the syntax axis is wrong exactly on the assets people care about
most. The pre-fold rate is retained as `allcaps_span_rate` so nothing is lost.

---

## 6. The grammar layer — Timbre's actual differentiator

### 6.1 Grammatical categories from POS/morph, not word lists

Rule with teeth: **any feature computable from POS, morphology or dependencies must be computed
that way**, and a `FeatureSpec` that uses a word list for something the parser can do fails a
build check.

Verified on this machine: from `en_core_web_sm` POS/morph over 20k tokens of real prose —
article 8.27, prep 10.99, ppron 2.98, ipron 1.62, aux 5.20, conj 5.89, adverb 4.14, negation
0.40 → **CDI = 29.04**, the right range for formal academic prose. Separately, a licence-free
implementation of the same formula scored formal NYT-style text 80.00 and conversational text
−45.86, bracketing the manual's reference values (NYT `Analytic` 87.62, Conversations 11.03) in
the correct order.

Why this is *better* than a dictionary rather than merely cheaper: LIWC's `article` category is
three keywords with α = 0.12 and KR-20 = 0.61. A parser that disambiguates `that` as determiner
versus complementiser, or `to` as preposition versus infinitival marker, is doing work a string
match cannot. The dictionary's weakest categories are exactly the ones the parser replaces.

Label scheme note: spaCy English uses **ClearNLP/OntoNotes** labels (`nsubjpass`, `auxpass`,
`dobj`, `neg`, `agent`), **not** Universal Dependencies. Any recipe copied from a UD tutorial or
from stanza silently matches nothing. This is in the module docstring.

### 6.2 Syntactic features and their honest ceilings

| Feature | Rule | Measured reliability |
|---|---|---|
| `question_share` | last non-space token is `?` | **0 mismatches / 22-case probe** |
| `imperative_clause_share` | ROOT `tag_ == "VB"`, no subject child, no MD/TO aux child | 1 mismatch / 22 |
| `passive_share_finite` | any of `nsubjpass`, `auxpass`, `csubjpass`, over sentences with a finite verb | 2 mismatches / 22 |
| `verbless_fragment_share` | no finite verb in block | designed *because* of the failure below |

Passive detection has three failure modes and the report names them:

- verbless headline fragments ("Made in Italy.", "Built for teams.") produce a VBN root with no
  `nsubjpass` and no `auxpass` → **missed entirely**;
- reduced participial passives ("The data collected last year shows growth.") → **missed by
  design**;
- adjectival passives ("The door is closed.") have an **identical parse** to a true passive →
  **irreducible false positive**, a precision ceiling rather than a fixable bug.

So `passive_share_finite` ships with `verbless_fragment_share` beside it, and the report prints
"measured over sentences containing a finite verb (N=…); X% of blocks are verbless and are
excluded from this rate."

### 6.3 Negation scope — a capability no dictionary has

LIWC handles negation by **brute enumeration**: about 8 primary negation words appearing in 247
different multiword entries ("wasn't happy"). There is no parser-level scope rule anywhere in the
instrument. The consequence, stated in the SLR: "according to LIWC, the sentence 'This is not
good' contains positive emotion." Marketing copy is *dense* in negation-framed benefit claims —
"no hidden fees", "never worry again", "zero compromises" — so any positive-sentiment metric on
this genre is biased systematically upward.

Timbre computes scope from the dependency graph: `token.dep_ == "neg"` plus `t.head.subtree`,
verified locally to return the full governed span. Any dictionary-derived count within a negated
span is recorded separately as `<category>_negated_rate`, so the negated and unnegated counts are
never silently summed.

Two honest limits: `dep_ == "neg"` **misses determiner negation** ("No refunds" → `No` is `det`
with empty morph), which is handled by a supplementary determiner rule; and it **cannot see
morphological negation** at all ("unhelpful", "impossible" carry no negation signal), which is
unhandled and stated as unhandled.

`asent` (MIT, active) applies negation and intensifier scope and scored `happy` as −2.21 in "I am
not very happy". It is a good reference implementation and worth reading, but Timbre does not
take the dependency: we need our own scope spans wired into our own dictionary counts, not a
sentiment score.

---

## 7. Metric computation pipeline

```
1. INGEST         → Document{blocks, channel, url, published_at, raw_sha256}
2. AUDIT          → CorpusAudit: words, docs, channels, dedup, tier eligibility  ← PRINTED FIRST
3. NORMALISE      → per-block cleaned text + allcaps record  (spec: timbre-1)
4. PARSE          → nlp.pipe(exclude=["ner"]), block-by-block, Doc._.timbre populated
5. MATCH          → for each enabled Dictionary: PhraseMatcher(NORM) + trie prefix
                     → per-category raw counts + negated counts. No filter_spans. Ever.
6. FEATURES       → per-DOCUMENT feature vector (38 features), each a rate/share/index
7. GATE           → per-feature N_req vs available N; produce Estimate | Insufficient
8. AGGREGATE      → doc-mean (primary) AND pooled (secondary); Simpson guard compares them
9. NORMALISE-2    → z / percentile against the register-matched NormPack slice
10. COMPOSE       → axes from declared feature weights, with propagated uncertainty
11. FINGERPRINT   → InstrumentFingerprint over every version + hash that affects the number
12. PROFILE       → Profile, or Comparison, or Judgement
13. REPORT        → md / json, with refusals and reliability ceiling embedded
```

Step 2 is deliberately before step 3. **The first thing a run prints is what it can and cannot
answer**, before any computation. That inverts the normal product instinct and it is the single
most important interaction decision in the design (§13.1).

Step 8 exists because concatenating a brand's copy is arithmetically identical to a
**length-weighted mean**, and I have a genuine Simpson reversal from realistic numbers: Brand A
beats Brand B on social (6.00 vs 5.50), on longform (1.50 vs 1.00), and on the unweighted channel
mean (3.75 vs 3.25) — yet **loses** on the concatenated blob (1.71 vs 5.29). On a realistic asset
mix the unweighted per-document mean was **6.77×** the concatenated value, because one 1,800-word
blog is 72.4% of the blob but 20% of the unweighted mean. Long assets are usually the least
voice-bearing, so length weighting weights *against* the construct. Timbre's primary aggregation
is the unweighted per-document mean; the pooled value is computed too, and if the two disagree by
more than the CI width the report says so explicitly.

---

## 8. Data model

### 8.1 `Estimate` — the type that makes the refusals structural

```python
# stats/estimate.py
class Insufficient(BaseModel):
    feature: str
    reason: Literal["words", "documents", "channels", "reliability",
                    "dictionary_tier", "register_unmatched", "lexicon_missing"]
    have: float
    need: float
    message: str
    def __float__(self): raise TypeError(
        f"{self.feature} is insufficient ({self.reason}: have {self.have}, need {self.need}). "
        "It has no numeric value and cannot be rendered as a score."
    )

class Estimate(BaseModel):
    feature: str
    value: float
    se: float                       # the LARGER of binomial-with-design-effect and empirical
    ci95: tuple[float, float]
    n_words: int
    n_docs: int
    design_effect: float
    reliability_tier: Literal["A", "B", "C", "D"]
    baseline: BaselineRef | None    # register, pack id+version. None => no normalised value
    z: float | None
    percentile: float | None
    method: str                     # "grammar" | "dict:<id>@<ver>" | "lexicon:<id>@<ver>"

Reading = Estimate | Insufficient
```

`Insufficient.__float__` raising is the whole trick. An `Insufficient` **structurally cannot
render as a number** — a report template that tries gets a TypeError in CI, not a plausible zero
in production. This is the mechanism that turns "the tool must refuse" from a documentation
promise into a type error. It exists because at N=25 words the value lattice is 4.00 percentage
points wide and the modal reading of nine of ten brand-relevant categories is exactly **zero**:
`conflict` P(zero)=94.4% with relative SE 417%, `moral` 93.7%/392%, `curiosity` 91.4%/333%,
`polite` 88.9%/291%, `certitude` 85.6%/253%, `we` 80.4%/213%, `you` 65.6%/153%. That is a
*representability* failure, not imprecision, and a caveat next to a number does not fix it
because the number gets screenshotted without the caveat.

### 8.2 Corpus

```python
class Channel(str, Enum):
    web_landing = "web_landing"; web_product = "web_product"; blog = "blog"
    docs = "docs"; email = "email"; social_short = "social_short"
    social_long = "social_long"; ad = "ad"; press = "press"; ui_copy = "ui_copy"

class Block(BaseModel):
    kind: Literal["heading","paragraph","list_item","cell","caption","cta","quote"]
    text: str
    order: int

class Document(BaseModel):
    doc_id: str                  # sha256 of raw bytes; stable across re-ingests
    channel: Channel
    blocks: list[Block]
    source_uri: str | None
    published_at: date | None
    lang: str                    # ingest refuses non-"en" with a named reason
    raw_sha256: str
    word_count: int              # per TOKENIZATION_SPEC
    near_dup_of: str | None

class Corpus(BaseModel):
    corpus_id: str
    brand: str
    docs: list[Document]
    def channels(self) -> dict[Channel, DocSet]: ...
    def audit(self) -> CorpusAudit: ...
```

`Channel` is required and has **no default**. There is no `Channel.unknown`. A document whose
channel cannot be determined is rejected at ingest with a message telling the user to set it,
because cross-channel comparison is the design's most dangerous silent error: register alone
explains 62.6% of `Analytic`'s variance, 55.4% of `pronoun`, 44.3% of `article`, with a median
η² of 0.264 across all 117 variables. Making `Channel` optional would be making the primary
confound optional.

Dedup matters more than it looks: shared nav, footers and boilerplate CTAs across 200 crawled
pages will dominate a corpus that is nominally 200 documents. `dedup.py` runs MinHash near-dup
detection plus cross-document boilerplate detection (any block appearing verbatim in >30% of
documents in a channel is flagged and excluded by default, with the exclusion listed in the
audit).

### 8.3 `InstrumentFingerprint` — comparability as a type, not a convention

```python
class InstrumentFingerprint(BaseModel):
    engine_version: str
    tokenization_spec: str         # "timbre-1"
    spacy_version: str             # "3.8.14"
    spacy_model: str               # "en_core_web_sm-3.8.0"
    feature_registry_sha256: str
    dictionaries: dict[str, str]   # id -> "version:content_sha256"
    lexicons: dict[str, str]
    norm_pack: str                 # "bvn1:1.2.0"
    normalisation_recipe: str

    def comparable_to(self, other) -> Comparability: ...
```

Every stored number carries one. `compare()` and `judge()` **refuse** on any mismatch that could
move a number, with a specific diff. This is where the dictionary abstraction's tax is actually
paid: because the dictionary set is pluggable, its identity and content hash must be part of the
comparability contract, or a customer who edits one entry in their house dictionary silently
breaks eighteen months of drift history. Timbre makes that a typed refusal instead of a silent
break, and provides `timbre profile rebuild --from-cache` to recompute historical profiles under
a new fingerprint.

### 8.4 Profile

```python
class Profile(BaseModel):
    profile_id: str
    brand: str
    built_at: datetime
    fingerprint: InstrumentFingerprint
    audit: CorpusAudit

    # per channel, because a cross-channel profile is not a thing
    by_channel: dict[Channel, ChannelProfile]

    # explicit, machine-readable, in the artifact
    refusals: list[Refusal]

class ChannelProfile(BaseModel):
    channel: Channel
    register: Register             # what BVN-1 slice this was normalised against
    n_docs: int
    n_words: int
    features: dict[str, Reading]           # Estimate | Insufficient
    axes: dict[str, Reading]
    fsa_centroid: FunctionSetCentroid      # for §11.4
    covariance: CovarianceRef | None       # None unless n_docs >= 10 * p (§11.2)
    dictionary_cards: dict[str, DictQualityCard]
```

There is **no** `Profile.overall`. A profile is a set of per-channel profiles, full stop. A brand
that moved from blogs to TikTok would show enormous "voice drift" that is entirely register, so
drift is computed within channel and the model makes the cross-channel object unrepresentable.

---

## 9. Baselines and norms — the highest-leverage component in the whole design

### 9.1 Why this dominates every modelling decision

Computed from LIWC's own published norms: holding the observed value at the grand mean and
varying **only the reference register** produces a median z-swing of **2.82** across 116
variables — 8.14 z for `Analytic`, 6.74 z for `Clout`. The same copy at `i` = 3.0% reads as the
**97th percentile against NYT** or the **1.5th percentile against Conversations**.

That is larger than every downstream choice in this document combined. It means:

1. A register-matched marketing reference corpus is the product's primary asset. Not the engine —
   the engine is a few thousand lines and any competent team can write it. The norms are the moat.
2. **None of LIWC's 15 registers is marketing copy.** Verified exhaustively: the corpora are
   Applications, Blogs, Conversations, Enron Emails, Facebook, Movies, Novels, NYT, Reddit, Short
   Stories, SOC, Speeches, TAT, Tweets, Yelp. Grepping the manual for "advertis" returns only the
   `allure` description, one reference and one personal-ads paper; "press release" returns zero;
   "brand" returns a surname. So the single most load-bearing control available — genre
   matching — **cannot be executed against published norms at all**.
3. Falling back to the `Total` column is the tempting failure and it costs a median 2.82 z.
4. The published workbook has means and SDs only, so **empirical percentiles against LIWC norms
   are impossible** with public data, and the corpus itself "cannot be made publicly available".
5. Three of the LIWC registers (Blogs, Emails, Tweets) are **person-level concatenations**, not
   individual posts, with mean lengths up to 4,442 words. Scoring a single ~15-word tweet against
   the Tweets column compares a 15-word unit to a norm built from 4,442-word aggregates; the
   variance mismatch alone makes almost every asset look extreme.

### 9.2 BVN-1: the Brand Voice Norms pack

Built by us, published CC-BY-4.0, reproducible from `norms/build/`.

**Registers** (channel-stratified, because channel is the confound):

| Register | Target docs | Target words | Sources |
|---|---|---|---|
| `web_landing` | 3,000 | 1.2M | homepage/category/campaign pages across ≥300 brands, ≥12 industries |
| `web_product` | 4,000 | 1.0M | PDP copy |
| `blog` | 2,500 | 2.5M | brand-owned editorial |
| `docs` | 1,500 | 1.5M | product documentation, help centres |
| `email` | 2,000 | 0.5M | marketing email bodies (public archives) |
| `social_short` | 20,000 | 0.4M | brand-account posts |
| `press` | 1,500 | 0.9M | press releases |
| `ui_copy` | 3,000 | 0.15M | in-product strings, where obtainable |

**Stratification axes**, all recorded per document: channel, industry (so a cosmetics-vs-enterprise
comparison can be industry-matched), brand size band, publication year, region/variety
(en-US/en-GB). Industry stratification is not optional: product category is a confound, not a
brand signal — figurative-language use and its effect differ by hedonic versus utilitarian
context, so comparing a cosmetics brand to enterprise software on "emotionality" partly measures
the category.

**Sourcing.** Public web pages under robots.txt-respecting crawl, and Common Crawl WET segments
for scale. This is the expensive part and the honest risk: brand copy is copyrighted. Timbre's
position is that **BVN-1 publishes only aggregate statistics** — per-register mean, SD, and the
5/10/25/50/75/90/95 quantiles per feature, plus per-register covariance matrices and ICCs. No
document text is redistributed. Aggregate statistics over copyrighted inputs is the same posture
the Test Kitchen norms take, and the build scripts are published so the corpus is reconstructible
by anyone. This still needs legal review before publication, and it is listed as a kill risk
(§19).

**What BVN-1 fixes that no existing asset does:** it is the only register-matched
brand-authored reference in existence, and every threshold in §10 must be **recomputed** against
it. All published N_req figures in this design derive from LIWC's `Total` base rates on a corpus
with zero marketing copy. Marketing rates for `Exclam`, `you`, and second-person address are
plausibly much *higher* than Total (which lowers their thresholds), while `i` and `focuspast` are
plausibly much *lower* (which raises theirs). The direction of error is unknown per feature. That
recomputation, not any modelling refinement, is the highest-value single step in the programme.

### 9.3 NormPack contents

```
packs/bvn1/
  card.md                 # datasheet: what's in it, how sampled, known biases, licence
  manifest.json           # version, sha256 per file, build commit, tokenization spec
  stats.parquet           # register x feature x {mean, sd, q05..q95, n_docs, n_words, icc}
  covariance/<register>.npy
  eta2.parquet            # per-feature register eta-squared: the "is this a channel detector" table
  nreq.parquet            # per-feature N_req recomputed on THIS corpus
  reliability.parquet     # split-half, test-retest across document pairs, per feature
```

Three things in there are not in LIWC's published norms and matter: **quantiles** (so we can
report empirical percentiles instead of assuming normality, which fails for half the instrument),
**ICC** (so aggregation math has a real intraclass correlation rather than a conservative
assumption), and **test-retest reliability across comparable documents** — which LIWC reports
**nowhere**, for any category, at all. LIWC reports only internal consistency of a word list, and
internal consistency of a word list is *not* the reliability of the score you report. That is the
most important missing psychometric for threshold-setting anywhere in the corpus, and BVN-1 will
publish it.

### 9.4 Register matching, and refusing

```python
def baseline_for(channel: Channel, pack: NormPack) -> BaselineRef | RegisterUnmatched
```

If no register matches, features are computed and reported as **raw rates with confidence
intervals and no z or percentile**, and the profile carries
`Refusal(kind="normalised_score", reason="register_unmatched")`. Falling back to a pooled baseline
is forbidden in code, not discouraged in docs — it is the 2.82-z error.

`compare()` refuses across registers outright. A cross-channel voice comparison is blocked at the
API level, not warned about in a footnote, because that warning will be ignored and the resulting
chart will be wrong by more than the effect it purports to show.

---

## 10. Uncertainty, gating, and reliability

### 10.1 Two standard errors, report the larger

```python
se_binomial = sqrt(p*(1-p)/N) * sqrt(design_effect)
se_empirical = sd(per_doc_values) / sqrt(n_docs)     # requires n_docs >= 8
se_reported  = max(se_binomial, se_empirical)
```

The design effect is **sourced, not assumed**. LIWC's Yelp column is a natural experiment: the
manual states "we limited the 1,000 entries to reviews that were exactly 100 words… with
cleaning, the mean number of words dropped to 99." So that column is the measured standard error
of a single ~100-word marketing-length text. Across all 110 percentage variables at that fixed
length, **median observed-SD / binomial-SD = 1.26** (p10 1.05, p90 1.62). Examples: `function`
0.95, `prep` 1.01, `article` 1.02, `moral` 1.04, `insight` 1.08, `pronoun` 1.25, `tone_pos` 1.42,
`i` 1.57.

So K = 1.26 as the default design effect, which **refutes** an earlier assumption in this
programme that real SEs are ~2.6× binomial. But note the countervailing evidence: across the full
norm table, observed between-text SDs exceed binomial SDs by 1.0× to 10.4× depending on
register and category (variance inflation 4× to 100×). Reconciliation: the 1.26 figure is at
*fixed* length, isolating pure sampling; the larger figures include genuine between-document
variance, which is exactly what `se_empirical` captures. Reporting the max of the two is the
correct handling of both, and BVN-1 will replace K with per-feature measured values.

The published SDs **cannot** be decomposed into sampling versus true between-document variance for
any variable, because the Test Kitchen corpus is unavailable. So the pooling arithmetic treats the
whole document-level SD as the clustering unit: conservative and correct for the mean's SE, but it
prevents estimating a true ICC from public data. BVN-1 fixes this.

### 10.2 Bootstrap, honestly

Percentile bootstrap over documents is available and is **not** a fix for small n: measured
coverage was 0.755 at n=10 versus 0.759 for normal theory. Its real virtue is respecting the zero
floor — it returned 0.000 where the normal CI returned −0.078. Normal-theory 95% CI coverage on a
70%-zero variable was 0.759 at n=10, 0.840 at n=20, 0.915 at n=100, so t-tests are
**anticonservative exactly at the corpus sizes brands have**. Timbre uses bootstrap CIs for all
features with >20% zero documents and says which method produced each interval.

Related: one outlier document collapsed Pearson r from 0.118 to 0.041 (a 65% reduction) on an
87%-zero variable while Spearman moved 0.001. All reported correlations are **Spearman**, with
Pearson available and labelled.

### 10.3 The gates, in the type system

Four tiers, from the computed thresholds (criterion: 95% CI half-width ≤ ⅓ of the feature's
between-register SD, K = 1.26):

| Tier | Requirement | What unlocks |
|---|---|---|
| **T0** | < 200 words, or < 5 docs | **nothing.** Audit only. |
| **T1** | ≥ 1,000 words **and** ≥ 25 docs | `cdi`, `emotional_positivity`, punctuation/structural features |
| **T2** | ≥ 3,000 words | the cheap function-word features |
| **T3** | ≥ 10,000 words | ~30 high-base-rate features at ⅓-of-range error bars |
| **T4** | ≥ 25,000 words **per brand, same channel** | between-brand comparison, high-base-rate features only, with family-wise correction |

Concrete N_req values from the computation: `AllPunc` 1,290; `Exclam` 1,641; `tone_pos` 13,044;
`affiliation` 37,681; `insight` 38,778; `certitude` 50,945; `need` 126,183; `lack` 403,310;
`memory` 476,672; `fulfill` 512,884. Median for high-base-rate (p>5%) features 8,962; mid-base-rate
(0.5–5%) **29,144**; low-base-rate (<0.5%) **98,999**.

Read that middle row again: the mid-base-rate categories a brand strategist actually asks for —
affiliation, achievement, power, insight, certitude — have a median requirement of **~29,000
words** and are therefore out of reach for a typical brand corpus. That is the quantitative reason
§3.3 suppresses them rather than shipping them with a caveat.

Three hard rules:

1. **Document count gates separately from word count.** Composite indices converge as
   1/√documents, not 1/√words: 5 blog posts (4,500 words) gives a *worse* `cdi` interval than 50
   product descriptions of the same total length. So T1 is ≥1,000 words **AND** ≥25 documents.
2. **The unit of analysis is the brand-channel corpus, never the asset.** "Analyse this tagline's
   brand voice" returns an explicit refusal with the shortfall stated. At N=5 the value lattice is
   20 percentage points wide. Measured 95% CI widths at 100 words, straight from the Yelp column:
   `Analytic` 96.50 points, `Tone` 131.23, `WPS` 33.32 on a mean of 14.29 (233%) — every one of
   the 110 percentage variables has a CI wider than 3× its entire between-register dynamic range
   at 100 words (`function` 3.63×, `article` 6.48×, `we` 17.65×, `lack` 56.80×).
3. **Segmentation is not a remedy.** LIWC offers it and it looks like a fix for short text, but it
   makes units shorter and noisier. It is never offered as a way past a minimum-N failure.

The thresholds ship as **regenerable code reading the norm parquet**, not hardcoded constants,
precisely so that BVN-1 replaces them.

### 10.4 Judging a single asset — the honest resolution

The gates say no single asset can be scored. Customers will nonetheless paste a landing page.
Timbre's answer is to change *what* is answered rather than to relax the gate:

| Question about one asset | Answer |
|---|---|
| "Absolute profile of this asset" | **refused.** Per §10.3. |
| "Is this asset's function-word distribution aligned with the brand corpus?" | **answered.** FSA is a text-to-text comparison, not an absolute measurement; it needs enough words for the function-word categories only, which are the highest-base-rate variables in the instrument. ~300 words is defensible for the 9-category composite; below that, refused. |
| "Does it violate declared conventions?" | **answered, exactly, at any length.** Reading level, contraction use, sentence-length cap, banned terms, passive cap. These are deterministic rules, not statistical estimates. A 12-word tagline can be checked for a banned term with certainty. |
| "Which features deviate most from brand, with a WHY?" | **answered as ranked directional flags with explicit wide intervals**, never as a percentage score. |

That table is the product's most important honesty/utility tradeoff and it is the reason Timbre is
shippable at all: the deterministic-convention layer gives real per-asset value with zero
statistical overclaim, while the statistical layer stays gated.

### 10.5 Reliability tiers, with the closed-class carve-out

| Tier | Criterion | Display |
|---|---|---|
| A | KR-20 ≥ .90 **or** closed-class-exempt with a parser implementation | value + CI + z/percentile |
| B | KR-20 .75–.90 | value + CI + z, wider band drawn |
| C | KR-20 .70–.75 | value + CI, **no** z/percentile |
| D | KR-20 < .70, or dictionary tier D | computed and stored, **never rendered as a number** |

The carve-out is mandatory, not cosmetic: `article` has KR-20 0.61 with three keywords, `they`
0.69 with seven, and both correlate r = 1.00 with LIWC2015 and have large base rates. A naive
reliability gate would suppress the variable that drives the anchor axis. Our grammatical
implementation of these is a parser decision, not a three-word list, so it is exempt with the
exemption printed.

Unconditionally suppressed if any dictionary supplies them: `lack`, `memory`, `fulfill` (N_req
403k–513k), and the whole States block, whose four-of-six KR-20 are ≤ 0.76 with α from 0.03 to
0.27 — `lack` at α = 0.03 and `fulfill` at α = 0.04 have effectively zero internal consistency.

### 10.6 Multiplicity

At 117 variables and α = .05, expected false positives = **5.85** and P(≥1) = **0.9975**. Any
two-brand full-output comparison yields about six spurious "differences" even when the brands are
identical — ample raw material for a fluent but false narrative. Bonferroni raises z from 1.96 to
3.52, requiring **3.15× more words**.

Timbre's handling: hierarchical Benjamini-Hochberg over the feature tree, declaring a target
family per report. The honest caveat, stated in the method docs: the standard hierarchical-BH
result assumes a tree of disjoint subfamilies, but our categories form a **DAG** — one word can
increment several categories, so a feature can have multiple parents. Exact FDR control therefore
cannot be claimed; we report adjusted p-values as a screening device and say so. The 38-feature
budget is itself the primary multiplicity control: 38 tests, not 117.

Reconciling a tension in the research: "Bonferroni over 116 is too conservative" and "expected
false positives are m×α regardless of correlation" are both true. Correlation affects family-wise
error rate and variance; it does not affect the *expected count*.

---

## 11. Scoring and distance math

### 11.1 Three questions, kept apart

Timbre answers three questions and never fuses them:

- **Q1 Profile** — what is this brand's style, per channel, against register-matched norms?
- **Q2 Compare** — how do two profiles differ, feature by feature, with intervals on the
  *difference*?
- **Q3 Judge** — is this candidate copy consistent with the approved corpus?

Q3 is not "Q1 on one document". It is a text-to-corpus alignment problem, which is why it can be
answered at lengths where Q1 cannot.

### 11.2 Per-feature deviation, not a single distance

Raw Euclidean distance over rates is dominated by scale: a 1-SD move in a ~55%-base-rate variable
contributes ~69.2 to squared distance versus 0.0169 for a 0.05%-base-rate one — a ratio of
**4,100×**. The "brand fingerprint" chart would be a chart of function-word density.

So the primary output is a **ranked table of per-feature standardised deviations with intervals**,
not a distance. When a single scalar is genuinely needed:

- **Mahalanobis, gated.** My simulation shows catastrophic miscalibration near n = p: at p = 60
  the expected D² is 60 but was **26,700 at n = 61**, 183 at n = 90, 74.5 at n = 300, 60.1 at
  n = 6000. Rule: **n_docs ≥ 10p, preferably 20p**, else `covariance = None` and Mahalanobis is
  `Insufficient`. With 38 features that means ≥380 documents; most brands will not clear it, and
  the honest answer is that most brands do not get a single-number distance.
- **Only ever within channel**, only over the reliability-A/B feature set, and only when the
  fingerprints match.

### 11.3 Compositional handling, correctly scoped

The output vector is **not** a closed composition: the 111 percentage-type Total means in LIWC's
norms sum to **547%**, because one word increments up to ten categories. So whole-vector CLR/ALR
is invalid. But *sibling sets* are near-closed and verified so: pronoun children/parent = 1.00,
AllPunc children = 1.00, Drives 1.02, Culture 0.99. CLR is applied to sibling sets only —
pronoun-person shares, tense shares, punctuation-type shares — and never to the full vector.

Related arithmetic warning, stated in the report generator: **the median is not additive**, so a
parent's median will not equal the sum of its children's medians. Any UI rendering the hierarchy
as stacked bars from per-document medians is arithmetically wrong. Timbre's stacked views use
pooled proportions and label them as such.

### 11.4 Function-set alignment (FSA) — the "is this on brand" metric

The method is Language Style Matching. LSM is a **published method over a function-word
inventory**, not a dictionary, so it carries no IP encumbrance. Formula, sourced algebraically
from Brinberg & Ram 2021 (PMC8315721, Eq. 1) and corroborated on the ε constant by the vendor's
own help page (which publishes the equation only as a PNG):

```
FSA_k = 1 - |p_1k - p_2k| / (p_1k + p_2k + 0.0001)
FSA   = mean over k of FSA_k
```

Five decisions, each with a reason:

1. **We freeze our own 9-category inventory and publish it.** The literature uses 8, 9 and 11
   categories (Brinberg & Ram include quantifiers, Markowitz 2025 omits them, Borelli 2019 uses a
   differently-worded 9) and the vendor concedes "there are many ways that LSM can be
   calculated." LSM values are therefore **not comparable across papers**, and an unfrozen
   inventory means our own values drift between releases. Ours is a clean-room inventory derived
   from spaCy POS classes, not copied from LIWC or lingmatch, and it is hashed into the
   fingerprint. We call it FSA, not LSM, precisely to avoid implying comparability with published
   LSM figures.
2. **Ship the per-category component distances, not just the composite.** FSA is symmetric
   (|a−b|), so the composite tells you *how far* copy is from brand voice but not *which way*.
   Per-component signed deltas are the answer to "why", and this is exactly the vendor's own
   Expanded LSM Output concept.
3. **Percentile-calibrate before display.** Published LSM values are compressed near the top of
   the scale (Borelli observed .84–.91), so a raw FSA rendered as a percentage makes every brand
   look 85–90% on-voice. Timbre displays the **percentile against BVN-1's within-register
   candidate-vs-corpus FSA distribution**, with the raw value beside it.
4. **One-to-Many mode** — candidate against the weighted average of the rest of the approved
   corpus. This is the literal shape of "does this sound like our brand" and it requires zero
   psychological inference about any author.
5. **Never label it "how similar this reads to your brand."** This is the most important caveat in
   the design and it comes from LSM's own originating study: judges' ratings of text similarity
   "were related to content matching but **not** function word matching, as indexed by LSM."
   Humans notice topic; FSA measures grammar. The label is "function-word alignment", and the
   report states that a human reader may perceive similarity differently.

The compensating virtue, from the same study: "participants were not able to intentionally
increase style or content matching." FSA is **hard to game**, unlike `cdi` (add articles and
prepositions) and positivity (add positive words). That asymmetry is why FSA is the metric Timbre
puts in CI gates and `cdi` is not.

### 11.5 The judgement, with per-feature WHY

```python
class Judgement(BaseModel):
    candidate_id: str
    channel: Channel
    against: ProfileRef
    fingerprint: InstrumentFingerprint

    fsa: Reading                          # composite, percentile-calibrated
    fsa_components: dict[str, SignedDelta]  # THE "why", direction included
    deviations: list[FeatureDeviation]      # ranked, each with CI on the difference
    convention_violations: list[Violation]  # deterministic, exact, any length
    verdict: Literal["aligned", "indistinguishable", "divergent", "insufficient"]
    refusals: list[Refusal]
```

Rendered:

```
Candidate: pricing-page-v3.md   Channel: web_landing   1,240 words
Judged against: acme/web_landing (212 docs, 18,400 words, BVN-1 register web_landing)

  Function-word alignment: 0.871  (34th percentile vs BVN-1 web_landing)  -> DIVERGENT

  Why, largest components first:
    articles              candidate 5.9%  brand 9.4%   component 0.79   <- largest single driver
    prepositions          candidate 8.1%  brand 11.3%  component 0.83
    second-person pron.   candidate 4.4%  brand 1.9%   component 0.60
    conjunctions          candidate 6.2%  brand 6.0%   component 0.98
    ...

  Feature deviations (95% CI on the difference; BH-adjusted within family):
    cdi                     -14.2  [-21.0, -7.4]   q=0.004   candidate is markedly less formal
    second_person_rate      +2.5pp [+1.1, +3.9]    q=0.011
    exclamation_rate        +0.9pp [-0.2, +2.0]    q=0.31    INDISTINGUISHABLE
    passive_share_finite    -3.1pp [-9.8, +3.6]    q=0.52    INDISTINGUISHABLE

  Conventions (deterministic, exact):
    FAIL  reading level 11.2 vs target <= 8.0
    FAIL  banned term "revolutionary" (line 14)
    PASS  contractions present
    PASS  no sentence > 30 words

  Refused for this candidate:
    - absolute style profile (1,240 words / 1 document; needs >= 1,000 words AND >= 25 documents)
    - concreteness (lexicon not fetched)
    - subject-matter categories (disabled; not a voice measure)

  Reliability ceiling for this report: see below.
```

`INDISTINGUISHABLE` is a first-class verdict, not a small effect. Overlapping intervals **must**
render as indistinguishable, never as a ranking. That one rule kills most of the false narratives
this product could generate.

### 11.6 The unmasking validity gate

Ported from Koppel, Schler & Bonchek-Dokow (2007). Iteratively remove the most-discriminative
features between two corpora and re-measure separability. If two brands separate on only a
handful of features whose discriminative power then collapses, the finding is flagged as a
**probable topic artifact rather than a voice difference**. Koppel's own topic experiment (three
rabbinic authors × three legal topics) found that "among common words, the set of markers of
authorial style, regardless of topic, is much larger than the quickly eliminated set of topic
markers" — so the shape of the decay curve is itself the diagnostic.

This is cheap (a few hundred lines) and it is the only mechanism in the design that can detect the
topic confound *empirically* on a specific pair of corpora rather than assuming it away by
suppression. Suppression handles the known confound; unmasking catches the unknown one.

### 11.7 Comparison and drift

**Competitor comparison** requires: same channel, matching fingerprints, ≥25,000 words per brand,
high-base-rate features only, family-wise correction, and — by default — same industry. It is
priced and gated as a **separate, 10× more expensive feature** than profiling, because that is
what the arithmetic says: at 1,000 words every feature's minimum detectable difference exceeds
3.2× its between-register SD; at 25,000 words only the high-base-rate tier drops below 1.0×
(`Linguistic` 0.70, `BigWords` 0.66, `you` 0.66, `pronoun` 0.73, `article` 0.82, `function` 0.84),
while `tone_pos` is still 1.15, `affiliation` 2.00, `moral` 2.72, `lack` 4.18.

**Drift** is computed within channel, always, with a channel-mix report alongside so a reader can
see whether the brand's *output composition* changed rather than its voice. Drift is the most
defensible of the six framings, because a within-brand within-channel comparison needs the metric
only to be **reliable**, not valid — and reliability is the thing we can actually establish.

---

## 12. The calibration harness — and exactly how much of it is real

### 12.1 What it is

A customer who already holds a LIWC licence (academic, or a Receptiviti subscription) runs LIWC
themselves over their own corpus, exports the score table, and hands Timbre the CSV. Timbre pairs
it with its own per-document features and reports agreement.

```bash
timbre calibrate \
  --profile acme/web_landing \
  --reference ./liwc_output.csv \
  --reference-kind liwc22-desktop \
  --map ./category_map.yaml \
  --out ./calibration/acme-2026-08.json
```

Timbre never runs LIWC, never reads a LIWC dictionary, and never transmits the reference table
anywhere.

### 12.2 What it reports

| Output | Meaning |
|---|---|
| **Spearman ρ per feature pair**, with bootstrap CI | rank agreement — the primary statistic, because it is robust to the outlier problem (one outlier moved Pearson 0.118→0.041 while Spearman moved 0.001) |
| **ICC(2,1)** with CI | absolute agreement, judged on the **CI**, not the point estimate: <0.5 poor, 0.5–0.75 moderate, 0.75–0.9 good, >0.90 excellent (Koo & Li 2016) |
| **Bland-Altman** | bias and limits of agreement — the plot that shows whether disagreement is offset, scale, or heteroscedastic |
| **Decile concordance table** | how often the two instruments put a document in the same decile; the operationally meaningful question |
| **Coverage/tokenization diff** | our word count vs theirs per document, since a 2.3× denominator ambiguity is a 1.5× SE ambiguity |
| **A refusal list** | pairs we will not compare at all (§12.3) |

### 12.3 What it refuses to compare, and why

- **`Clout` and `Authentic`.** No confidence interval can be constructed for them from public
  information — sorting LIWC's 15 registers by mean document length (99 to 6,633 words) shows
  their published SDs have **no 1/√N trend at all**. Beyond that, `Clout` is fatally misnamed for
  this purpose: on the vendor's own norms, Movies score 77.73 and TAT 77.38 versus U.S.
  Congressional Speeches 55.10 — screenwriters' invented dialogue outranks speeches actually
  delivered on the floor of Congress by 22.6 points on a variable defined as "the relative social
  status, confidence, or leadership that people display". And `Authentic` is a **tautology** on
  prepared copy: the vendor now frames it as self-monitoring, with low scores on "prepared/
  pre-written speeches and socially cautious text", and brand copy is by definition prepared,
  pre-written and legally reviewed. Its floor is exactly the scripted registers (TAT 19.18, NYT
  28.90, Speeches 29.97). Calibrating against a tautology produces a meaningless correlation.
- **The four summary variables as absolute values.** They are 1–99 percentiles against an
  undisclosed corpus with proprietary transforms; the scale range is published four incompatible
  ways (0–100, 1–99, 1–100, 0–1). Only rank agreement is meaningful, and only `Analytic` and
  `Tone` are offered at all.
- **Any topical category** unless the user explicitly enables `subject_matter`, since we do not
  compute them by default.
- **Anything at all, if the account holds a Receptiviti subscription.** §3(i) bars performing,
  publishing *or retaining* benchmark analyses. The harness detects a Receptiviti-shaped reference
  file and refuses with that citation.

### 12.4 What the output is allowed to be used for

The calibration artifact is a **customer-local certificate**. It never leaves the machine, is not
uploaded, is not aggregated across customers, and does not appear in Timbre's marketing. `map.py`
can optionally fit a monotone (isotonic) transform from a Timbre feature to a customer's LIWC
variable **for that customer's own reporting continuity** — so a team migrating off LIWC can keep
its historical dashboards roughly aligned — and that transform is stamped
`customer_local: true, portable: false` and is refused if the reference is Receptiviti-sourced
(fitting a transform to Scores is squarely a Derivative Scoring System, and §3(c) bars using
Scores to "train, fine-tune, supervise, reward, evaluate, or otherwise create or improve" one).

### 12.5 How much of the calibration story is real: about 60%

I was asked to confront this. Line by line.

**Real (defensible, and I would put these in front of a customer):**

- **Rank-order agreement on `cdi` vs `Analytic` is genuinely measurable and likely high.** I have a
  register-level anchor: recomputing CDI from the 15 registers' published function-word means
  reproduces LIWC's published `Analytic` at Spearman ρ = **0.996**, with OLS
  `Analytic = 19.66 + 2.258·CDI`, r = 0.9979, r² = 0.9959. Best-case absolute fidelity under an
  optimistically grid-fitted 2-parameter percentile transform: RMSE 0.90 percentile points, max
  residual 2.96.
- **Tokenization/coverage diffs are exactly measurable** and are the most useful single output for
  a migrating customer, because they explain most of the disagreement.
- **Decile concordance is honest and operationally meaningful.** "Does the tool agree with LIWC
  about which quintile this asset sits in" is the question a customer actually has.
- **The refusal list is real value.** Telling a customer *why* `Authentic` cannot be calibrated is
  more useful than a number.

**Hand-waving (and I am marking it as such rather than shipping it quietly):**

- **The register-level fidelity numbers are a ceiling, not an estimate.** Every fidelity figure
  in this programme is computed at **register-mean level with N=15 and two fitted parameters per
  formula**, and I chose which variant to report. Within-register document-to-document agreement
  is **untested** and could be substantially worse. Testing it requires a LIWC licence and a real
  corpus — i.e. exactly the customer-side run the harness is built to consume. So the harness's
  own justification is circular until the first customer runs it.
- **Correlation alone is weak evidence.** My null test: 8.4% of *random* signed 5–8-term
  composites of arbitrary LIWC categories exceed |r| = 0.90 against `Analytic`. (Absolute-error
  fitting is much stronger evidence — 0 of 400 random composites reached RMSE < 6.5 for any
  target — which is why the harness leads with ICC and Bland-Altman, not r.)
- **Absolute agreement is structurally impossible for the summary variables**, so the ICC column
  will be poor for them by construction, and a customer will read that as "Timbre is inaccurate"
  rather than "the target is a percentile against an unobtainable corpus". The report has to say
  this in the same visual frame as the number, and I am not confident that lands.
- **There is no external precedent to calibrate the calibration against.** Seven exact-phrase
  Europe PMC searches for any published reimplementation-vs-official LIWC correlation returned
  **zero hits**; five GitHub code searches found one 0-star repo created 2026-07-22 whose own
  source concedes its formulas "are NOT validated reproductions of LIWC output". So we have no
  benchmark for what a *good* agreement figure looks like, which means the first few certificates
  are uninterpretable in absolute terms.
- **A cynical reading I accept:** the harness's real function is partly commercial reassurance —
  it lets a buyer who trusts LIWC verify us on their own data rather than take our word. That is
  a legitimate function. It is not a scientific one, and the design should not pretend otherwise.

**The consequence for the roadmap:** calibration is P2, not P0. It ships after the anchor axis,
the gates, and BVN-1, because it is worth nothing without them and it cannot be validated without
a customer. If it never ships, Timbre still works.

---

## 13. Interface surface

### 13.1 The audit-first interaction

Every entry point — library, CLI, API — runs the audit first and returns it before computing
anything.

```python
import timbre
corpus = timbre.ingest.from_dir("./acme", channel_map="channels.yaml")
print(corpus.audit())
```

```
Corpus audit — acme
  web_landing   212 docs   18,400 words   median 71 w/doc   (12 near-dups excluded,
                                                             3 boilerplate blocks excluded)
  social_short  1,840 docs  22,100 words   median 11 w/doc
  blog           14 docs    31,200 words   median 2,180 w/doc

  Answerable now:
    web_landing   -> T3: formality, reader_address, emphasis, sentence_architecture, commitment
    social_short  -> T3: same, minus sentence_architecture (median 11 w/doc; WPS undefined
                          for 71% of docs)
    blog          -> T2 only: 31,200 words but 14 documents (<25). Composite indices
                          converge as 1/sqrt(documents). Add 11 more blog posts.

  NOT answerable:
    competitor comparison   needs 25,000 words/brand in one channel; web_landing has 18,400
    concreteness            lexicon not fetched (`timbre lexicon fetch brysbaert-concreteness`)
    subject_matter          disabled by design (not a voice measure)
    cross-channel profile   structurally unavailable
```

This is deliberately the opposite of the normal product instinct. Every competitor returns a
number immediately. Timbre tells you what it cannot answer, first, before you have formed an
expectation — because the alternative is a caveat next to a number, and the number gets
screenshotted without the caveat.

### 13.2 Library — the primary surface

```python
profile = timbre.profile(corpus, norms="bvn1", dictionaries=["closed_class"])

profile.by_channel[Channel.web_landing].axes["formality"]
# Estimate(value=41.2, ci95=(36.8, 45.6), z=-0.31, percentile=38,
#          reliability_tier='A', n_docs=212, n_words=18400,
#          baseline=BaselineRef(pack='bvn1:1.2.0', register='web_landing'))

profile.by_channel[Channel.blog].axes["formality"]
# Insufficient(feature='formality', reason='documents', have=14, need=25,
#              message='Composite indices converge as 1/sqrt(documents)...')

float(profile.by_channel[Channel.blog].axes["formality"])
# TypeError: formality is insufficient (documents: have 14.0, need 25.0).
#            It has no numeric value and cannot be rendered as a score.

j = timbre.judge("./pricing-v3.md", against=profile, channel=Channel.web_landing)
j.verdict            # "divergent"
j.fsa_components     # the WHY, per function-word category, signed

c = timbre.compare(profile, competitor_profile, channel=Channel.web_landing)
# ComparisonRefused: competitor comparison requires >= 25,000 words per brand in the
# same channel (acme: 18,400). See timbre docs gates#T4.
```

### 13.3 CLI

```bash
timbre ingest ./acme --channels channels.yaml --out acme.corpus
timbre audit acme.corpus                       # exits 3 if nothing is answerable
timbre profile acme.corpus --norms bvn1 --out acme.profile --report acme.md
timbre judge ./pricing-v3.md --against acme.profile --channel web_landing --format json
timbre compare acme.profile rival.profile --channel web_landing
timbre drift acme.profile --history ./profiles/ --channel blog

timbre lexicon list                            # bundled + fetched, with licences
timbre lexicon fetch brysbaert-concreteness    # prints licence status, requires --accept
timbre dict new house-terms                    # scaffold a brand dictionary
timbre dict evaluate house-terms --corpus acme.corpus   # the quality card (§4.6)
timbre calibrate --profile acme/web_landing --reference liwc.csv --map map.yaml
timbre norms card bvn1                         # the datasheet
timbre refusals                                # prints data/refusals.yaml, human-readable
timbre explain cdi                             # formula, citation, gates, what it refuses
```

`timbre explain <feature>` is a first-class command, not documentation. It prints the formula, the
provenance record, the N_req, the reliability tier, and the refusal list, from the same YAML that
gates the build. If the docs and the gate ever disagree, the command shows the gate.

### 13.4 CI mode

```yaml
# .github/workflows/voice.yml
- run: |
    timbre judge $(git diff --name-only origin/main -- 'content/**/*.md') \
      --against .timbre/acme.profile --channel web_landing \
      --fail-on conventions \
      --warn-on fsa-percentile-below=10 \
      --format github
```

Deliberate asymmetry: **`--fail-on` accepts only `conventions`.** Deterministic rules can block a
merge. Statistical alignment can only warn, because a 1,240-word page has a wide interval and
blocking a merge on an overlapping interval is exactly the Goodhart failure this design is trying
to avoid.

Which brings up the design's most uncomfortable exposure. The existing LIWC literature waives
score-gaming as a concern because software-engineering text is "organic and not written with the
expectation of being psycholinguistically analyzed." **That exemption inverts completely for
marketing copy**, which is written to be measured, A/B tested and increasingly LLM-generated. And
the gaming surface is asymmetric: `cdi` and positivity are trivially gameable (add articles and
prepositions; add positive words) while FSA is not — its own originating study showed people
cannot deliberately raise style matching. That is precisely why the CI gate is FSA and conventions
only, and why `cdi` is never a pass/fail threshold anywhere in the product.

### 13.5 HTTP API (optional, off by default)

`pip install timbre[api]`, `timbre serve`. Endpoints mirror the library one-to-one, return the
same JSON, and return **HTTP 422 with a structured refusal body** for every gate failure — never
200 with a null. Stateless; profiles are passed by reference to a local store. There is no hosted
service in this design, which also means no PII processing agreement, no data residency question,
and no Restricted-Areas problem.

---

## 14. Performance envelope

Measured on this machine (macOS arm64, 16 CPUs, Python 3.12.11):

| Configuration | Throughput |
|---|---|
| full `en_core_web_sm` pipeline | 8,646 tok/s (stable 8,442–8,837 across three corpora) |
| `exclude=["ner"]` — our default | 14,706–14,794 tok/s |
| exclude ner + lemmatizer + attribute_ruler | 17,369–17,491 tok/s (not usable: kills `pos_`/`morph`) |
| `senter` only | ~21,500 tok/s |
| blank + sentencizer | 383,293 tok/s |
| `PhraseMatcher`, 20,166 patterns | 7,010,779 tok/s (0.47 s build) |
| trie prefix lookup | 2,568,949 tok/s |

Budget at ~14,700 tok/s:

| Job | Words | Parse time |
|---|---|---|
| Judge one landing page | 1,240 | **0.08 s** |
| Profile a 20k-word channel | 20,000 | **1.4 s** |
| Profile a 100k-word brand | 100,000 | **7 s** |
| Full re-profile, 1M words | 1,000,000 | **~68 s** |
| BVN-1 build, ~8M words | 8,000,000 | **~9 min** parse + I/O |

Matching, feature extraction and statistics are all negligible beside parsing. **Nothing in this
product needs a GPU, a queue, or a distributed anything.** The whole thing runs on a laptop, which
is a real architectural advantage over the rented-instrument design: no per-analysis marginal
cost, no quota, no network dependency, no rate limit.

Two measured facts that shape the implementation:

- **`n_process` makes throughput worse.** Every configuration tested was below baseline
  (7,676–8,705 vs 8,442–8,837) on macOS spawn, and `nlp.pipe(n_process=4)` at module level
  crashes demanding an `if __name__ == "__main__"` guard. `batch_size` barely matters
  (8,157–8,508 across 8→256). Component exclusion is the only real lever. Timbre therefore does
  **not** use `n_process`; it parallelises at the *document-set* level with a process pool only if
  a measured benchmark on the target machine shows a win, and defaults to single-process.
- **Caching parsed docs requires `DocBin(store_user_data=True)`.** The default is `False`, which
  **silently drops every `Doc._.` custom count** on round-trip with no error. Our feature counts
  live in exactly those extensions.

Cold start: ~1.2 s for model load, amortised across a run. `timbre serve` keeps the pipeline warm.

---

## 15. What Timbre REFUSES to claim

`data/refusals.yaml` is a shipped artifact, printed by `timbre refusals`, and embedded in every
report.

### 15.1 Claims refused

1. **That any number measures brand personality, warmth, trustworthiness, authenticity,
   confidence, sincerity or persuasiveness.** No published crosswalk from these categories to
   named brand-voice dimensions exists. Brand personality is measured by *surveying humans*
   (Aaker 1997: 42 traits, 15 facets, 5 dimensions, **five**-point Likert — not seven, as widely
   miscited), and Aaker's construct is entirely perceiver-side, with "advertising style" appearing
   only as one of eight unoperationalised antecedents.
2. **That Timbre reproduces, approximates or is comparable to LIWC output.** Not in marketing, not
   in docs, not in a field name. §12 measures agreement for one customer on one corpus and prints
   the interval.
3. **That any output field is Analytic, Clout, Authentic or Tone.** Those four are vendor-declared
   proprietary and non-reproducible. Our formality index is `cdi`. Our positivity metric is
   `emotional_positivity`.
4. **That a single asset has a brand-voice score.** Refused with the shortfall stated.
5. **That two brands differ, when the intervals overlap.** Rendered as `INDISTINGUISHABLE`.
6. **That a topical category difference is a voice difference.** `subject_matter` cannot enter a
   voice claim; the type system prevents it.
7. **Any causal claim.** No "this voice increases conversion". The strongest available effect —
   Packard & Berger's concreteness → satisfaction ~9% / spending ≥13% — is *theirs*, reported as a
   citation about the feature's validity, and never as a prediction about the user's copy.
8. **That high alignment means a human reader will find the copy on-brand.** Judges' similarity
   ratings track *content* matching, not the function-word matching FSA measures.
9. **Cross-channel comparison of anything.** Blocked in code.
10. **That Timbre's own validity exceeds its measured ceiling.** LIWC's own manual caps
    self-report correlations at .05–.40 averaging ~.15–.20, and judge correlations at .15–.30. Our
    only feature above that is concreteness (r = 0.71 against blind judges) and it is opt-in.
11. **That any number generalises beyond English.** There is effectively no LIWC-22-era
    non-English dictionary, translations target 2001/2007/2015, and the vendor's own recommendation
    — machine-translate into English — is actively dangerous for voice work, because MT normalises
    exactly the function-word style being measured. Timbre refuses non-English input at ingest.
12. **That an LLM's judgement is a substitute.** GPT is non-deterministic even at temperature 0,
    with test-retest κ 0.93–0.99 at one day but "lower reliability if GPT runs are several months
    apart" and cross-version drift of r = 0.67–0.86. That is disqualifying for a tool whose core
    promise is longitudinal comparability.

### 15.2 Computations refused

- No whole-vector CLR. No whole-vector Euclidean distance. No Mahalanobis below n ≥ 10p.
- No fallback to a pooled baseline when the register does not match.
- No `filter_spans` on dictionary matches. No dictionary matches in `doc.ents`.
- No stopword removal, lemmatisation or stemming before measurement.
- No z or percentile for reliability-tier-C features; no rendered number at all for tier D.
- No summary-variable percentile transform, because the reference corpus is unobtainable.
- No parametric CI for features with >20% zero documents.
- No LIWC dictionary load, at any tier, ever (§4.5).

### 15.3 Deliberately not measured, and why

- **Humour / playfulness.** NN/g measured only the *attempt* at humour. Mailchimp's own house
  humour is by construction "dry, straight-faced, subtle", i.e. lexically invisible. Metaphor and
  irony detection are not in reach. Shipping a humour score would be inventing a measurement.
- **Arousal.** Berger & Milkman's virality finding is about physiological arousal, not valence —
  "high-arousal positive (awe) or negative (anger or anxiety)" content spreads, low-arousal
  (sadness) does not. There is no arousal dimension in LIWC or in Timbre, so reporting positivity
  while citing that paper would be a misattribution. Warriner's arousal norms could supply one,
  but their licence is unstated and the construct link to brand outcomes is unestablished.
- **Deception / honesty.** The Newman et al. 2003 classifier is 67% with topic held constant and
  **61% overall** — 11 points above chance in a two-class design. Its largest-weight term
  ("exclusive words", β = .419) refers to a category LIWC *removed* in 2015. And when its
  published betas are applied to LIWC-22's nearest equivalents they reproduce official `Authentic`
  at r = **0.225** — the one variable with real published coefficients performs worst.
- **Aaker's five dimensions, computed from text.** No validated instrument does this. Timbre can
  *report* a survey-measured brand personality alongside a profile if the customer has one, and
  correlate them in the validation harness. It will not infer one.
- **Emoji semantics.** We count emoji; we do not interpret them.

### 15.4 The enforcement mechanism

All customer-facing claim language lives in exactly one module, `report/phrasing.py`, and every
phrase is keyed to a provenance record. A test asserts that no other module emits a
customer-visible string containing a construct word from the blocklist. This is how the refusals
survive contact with a marketing-driven feature request eighteen months from now: adding the
sentence requires editing the file whose tests enforce the ban.

---

## 16. Storage format

```
.timbre/
  corpora/<corpus_id>/
    manifest.json            # docs, hashes, channels, ingest config, dedup decisions
    documents.parquet        # doc_id, channel, blocks (nested), word_count, source_uri, dates
    docbin/<shard>.spacy     # DocBin(store_user_data=True) — parse cache
  features/<corpus_id>/<fingerprint_sha>/
    doc_features.parquet     # doc_id x 38 features, RAW rates. The reusable asset.
  profiles/<profile_id>.json # Profile: Estimates, Insufficients, refusals, fingerprint, audit
  calibrations/*.json        # customer-local certificates
  norms/bvn1/                # pinned pack, hash-verified on load
```

Four decisions:

1. **Parquet for document-level features, JSON for profiles.** Document features are a columnar
   analytical asset (`polars` + `pyarrow`) that must be re-aggregatable under a new norm pack
   without re-parsing. Profiles are small, hand-inspectable, diffable artifacts that belong in a
   customer's git repo next to their content.
2. **Features are stored RAW.** Normalisation (z, percentile) is derived at read time from the
   pinned norm pack. So a norm-pack upgrade re-derives every historical profile with no reparse —
   which matters, because BVN-1 will be revised and every threshold in §10 will change with it.
3. **The fingerprint is a path component.** Two feature tables computed under different
   tokenization specs or dictionary hashes physically cannot collide. Comparability is enforced by
   the filesystem layout, not by a convention.
4. **`Insufficient` is serialised, not omitted.** A profile records *what it could not measure and
   why*. A downstream consumer that filters nulls cannot accidentally treat a refusal as a zero,
   and the refusal is auditable a year later.

Reproducibility guarantee: given the same corpus bytes, the same wheel and the same norm pack,
Timbre emits byte-identical feature parquet. Tested by a golden-fixture test that hashes the
output. Sources of nondeterminism are enumerated and eliminated: no dict-ordering dependence, no
`n_process`, no threading in the feature path, fixed seeds for bootstrap and MinHash.

---

## 17. Test and validation strategy

### 17.1 Layers

| Layer | Tool | What it protects |
|---|---|---|
| Unit | `pytest 9.1.1` | feature arithmetic against hand-computed fixtures |
| Golden | `pytest` + `syrupy 5.5.3` | frozen corpus → exact feature vector. Any drift fails, including from a spaCy patch bump. |
| Property | `hypothesis 6.164.0` | invariants (§17.2) |
| Licence | `pytest` | the refusal gate fires on synthetic LIWC-shaped input and does *not* fire on a legitimate brand dictionary with 8 overlapping names |
| Provenance | `pytest` | every registered metric has a verified provenance record; no construct-blocklist names; feature count ≤ 38 |
| Gate | `pytest` | every `Insufficient` path raises on `float()`; every report template survives an all-`Insufficient` profile |
| Statistical | `pytest` + simulation | CI coverage on synthetic corpora with known parameters; Mahalanobis calibration at n/p ratios |
| Validation | harness | human ground truth (§17.4) |

The golden layer is the highest value per line. A spaCy patch release that changes one tagging
decision moves a rate that moves an axis. Version-pinning plus golden fixtures is the only defence.

### 17.2 Property tests

- Rates are in [0, 100]; shares in [0, 1].
- Concatenating a document with itself changes no rate by more than float epsilon (verifies the
  denominator is right).
- Permuting document order changes no aggregate (verifies no order dependence).
- Shrinking a corpus monotonically widens every CI.
- Every feature on an empty document is `Insufficient`, never 0.0.
- `FSA(a, a) == 1.0` exactly; FSA is symmetric; FSA ∈ [0, 1].
- Every `Insufficient` raises on `float()`.
- ALL-CAPS folding: `f(text.upper())` and `f(text)` produce syntax features within tolerance —
  this is the regression test for the tagging failure in §5.4.
- **Degeneracy check:** no feature may have zero variance across a corpus of ≥25 documents. A tool
  can emit a confident-looking number carrying zero information — there is a documented case where
  a personality tool produced a *constant* for neuroticism, making correlations mathematically
  uncomputable while MAE/RMSE looked fine. `variance > 0` is asserted per feature per profile
  build, and a degenerate feature is downgraded to `Insufficient(reason="degenerate")`.

### 17.3 Dictionary-layer tests

- A dictionary with overlapping categories produces overlapping counts (regression against
  `filter_spans`).
- `NORM` matching catches `n't`; `LOWER` matching does not (asserts we use NORM).
- A prefix entry `frustr*` matches `frustrated`; a `PhraseMatcher` exact entry `frustr` does not.
- Quality-card floors: a deliberately bad 12-word dictionary loads in tier D and its categories
  never render as numbers.
- The closed-class carve-out: a 3-entry `article` category with KR-20 0.61 is *not* suppressed and
  the exemption reason appears in the card.

### 17.4 Human ground truth — how we actually get it

This is the hard part and the ceiling is low. LIWC's own authors report that "even with in-depth
training, judges do not agree with each other in rating most dimensions", and LIWC-vs-judge
agreement is comparable to judge-vs-self-report agreement. So the plan targets the constructs
where agreement is achievable and refuses the rest.

**Study 1 — Feature validity (n ≈ 200 documents, 3 trained annotators).**
Annotators label *observable properties*, not constructs: is this sentence imperative, passive,
a question, a fragment; is this a hedge; is this term concrete. Agreement measured with
**Krippendorff's α**, gate at **α ≥ .800** customary, **.667** as the lowest conceivable limit for
tentative conclusions, with bootstrap CIs on α (Hayes & Krippendorff's q-statistic framing). Any
feature whose annotators cannot agree on the *observable* is dropped, not shipped with a caveat.
This is the cheapest study and the one that most directly protects the product, because it
validates the engine rather than the interpretation.

**Study 2 — Perceptual validity of the formality axis (n ≈ 60 brands × 8 raters).**
Raters see 5 documents per brand, channel-matched, and place the brand on the four NN/g axes on a
5-point scale. Primary hypothesis: `formality` correlates with the rated "Formal vs. casual" axis.
Target: **Spearman ρ ≥ 0.50 within channel.** Justification for that target and not higher: NN/g's
own validation found perceptual gaps of "around 0.5–1 point on a 5-point scale" with n=50, and
LIWC's judge-agreement ceiling is .15–.30 — so 0.50 within channel would be *better* than anything
published, and setting 0.7 would guarantee failure. `formality` is the only axis with a
pre-registered perceptual hypothesis, because it is the only one with convergent prior support.
Rater reliability by **ICC(2,k)**, judged on the CI: <0.5 poor, 0.5–0.75 moderate, 0.75–0.9 good,
>0.90 excellent (Koo & Li 2016).

**Study 3 — Discrimination (no humans required).** Can Timbre's features identify which brand
authored a held-out document, channel-controlled? Leave-one-out over BVN-1's brand-labelled slice.
This is cheap, is the strongest test of whether a *brand-level* signal exists at all, and comes
with a calibration from Eder 2015: minimal stylometric sample length is 2,500 words (Latin prose)
to ~5,000 (English/German/Polish/Hungarian novels), below 3,000 results are "simply disastrous"
(>60% false attributions at 1,000 words), and effectiveness "would not increase in samples
exceeding 15,000 words". Eder also shows this learning curve is **method-independent** (same shape
for Delta, SVM, k-NN, char 3/4-grams, POS-tag 3-grams under 100-fold CV) and that randomly
excerpted "bags of words" beat contiguous passages — which is a free improvement to our sampling
design and is adopted in `norms/build/sample.py`.

**Study 4 — Editorial concurrence (n ≈ 8 brand teams).** The team's own editors label 40 of their
assets on-brand / off-brand / borderline from their existing review process. Timbre's FSA
percentile is compared. Reported as AUC with CI, framed as *editorial concurrence*, not accuracy —
because the editors are not a gold standard, they are the people whose judgement the tool is
meant to scale. This is also the study that recruits design partners for §4.4's
delete-the-abstraction decision.

**Study 5 — The negative control that must be run.** Take two brands in the *same* industry,
*same* channel, matched on document length, and ask whether Timbre reports differences at the
expected false-positive rate. At 38 features and α = .05 the expectation is ~1.9 flags. If it
reports materially more, the multiplicity handling or the design effect is wrong. This is the
single test most likely to embarrass the product, which is why it is in the plan.

**The elephant, stated plainly.** The strongest published result bearing on this product says the
brand's own copy is the **weakest** of three signals for predicting perceived brand personality:
Xu et al. found "R² values predicted from Official Announcement factor were significantly lower
than from User Imagery and Employee Imagery factors (p < 0.01)" — ~0.10 versus ~0.25, with
contribution shares of Users 40.9% / Employees 38.0% / Announcements 21.1%. And it is not a
sample-size artifact: undersampling user data to match tweet counts gave "no statistically
significant differences (p = 0.32)" while Announcements stayed lower (p < 0.01). **A brand voice
tool reads only this weakest channel.** The one available mitigation is that their brand-authored
channel was 680,056 tweets averaging **14.0 words** — near the noise floor established in §10 — so
a tool reading long-form web copy may do materially better. Nobody has tested it. Study 2 is that
test, and if `formality` fails its ρ ≥ 0.50 target, the honest response is to reposition Timbre as
a *consistency and drift* instrument (which needs only reliability) rather than a perception
instrument, and to say so in the shipped norm-pack card.

### 17.5 What validation cannot establish, printed in the shipped docs

- That the axes measure the constructs their names suggest. They are named for measurements.
- That any absolute value is meaningful outside its register.
- That agreement with LIWC would validate anything, since LIWC itself is unvalidated on brand copy
  — no brand/marketing LIWC validation study was found by any search path in this programme.
- That a passing FSA score means the copy is good.

---

## 18. Build effort

Assumes one experienced Python engineer, part-time; costs in engineer-weeks.

### 18.1 Walking skeleton — 3 weeks

Ingest (markdown + directory only) → audit → spaCy pipeline with frozen tokenization → 12
grammatical/orthographic features → `cdi` → `Estimate`/`Insufficient` with the T0/T1 gate → a
minimal norm pack for one register (`web_landing`, ~200 docs hand-collected, deliberately
labelled provisional) → profile JSON → markdown report → `timbre profile` and `timbre audit`.

End state: real numbers for one channel with real confidence intervals and real refusals. This is
enough to answer "does the anchor axis separate brands I know differ?" It includes **no dictionary
layer at all** — the closed-class lists are hardcoded constants at this stage. That is deliberate:
the skeleton must prove the engine before the abstraction is justified.

### 18.2 Full product — 22 weeks (~5.5 months part-time)

| Phase | Weeks | Contents |
|---|---|---|
| Skeleton | 3 | above |
| Engine complete | 4 | syntax axis, negation scope, tense, block segmentation, all 38 features, property + golden tests |
| Statistics | 3 | two SEs + design effect, bootstrap, per-feature gates from parquet, aggregation + Simpson guard, multiplicity, unmasking |
| **BVN-1** | **5** | crawl infrastructure, stratified sampling, 8 registers, quantiles + covariance + η² + ICC + test-retest, norm-pack card, legal review. **The critical path and the moat.** |
| Dictionary layer | 3 | protocol, 4 formats, licence gate, registry, authoring workflow, quality card, evaluate |
| Profile/compare/judge | 2 | FSA, per-feature deviation, gated Mahalanobis, drift, judgement report |
| Interface | 2 | CLI, library polish, CI mode, `explain`/`refusals` commands, optional API |
| Calibration harness | 1.5 | ingest, pair, agree, certificate. Cheap *because* the dictionary layer exists. |
| Validation | 4 (parallel) | Studies 1–5; Study 1 gates the engine phase, Study 3 needs BVN-1 |

Sequencing note: BVN-1 is the critical path and the calibration harness is 1.5 weeks at the end.
That ratio — 5 weeks of norms to 1.5 weeks of calibration — is the design's real priority
statement. The dictionary layer at 3 weeks is the hybrid stance's premium over Cadence, and §4.4
gives the condition for refunding it.

---

## 19. Kill risks

1. **BVN-1 cannot be built or published.** Brand copy is copyrighted, and the aggregate-statistics
   posture — publishing only per-register means, SDs, quantiles, covariance and ICCs, never
   document text — needs a lawyer's sign-off. If it fails, every absolute score is uninterpretable
   (median 2.82-z baseline error) and Timbre degrades to a within-brand drift tool. That is still a
   product, but a much smaller one. **This is the top risk and it is legal, not technical.**
2. **Study 2 fails: `formality` does not correlate with perceived formality at ρ ≥ 0.50.** Then the
   anchor axis — the *only* dimension with convergent prior support — has no perceptual validity,
   and Timbre cannot claim to measure anything a human notices. Fallback: reposition as a
   consistency/drift instrument, which needs reliability rather than validity. Xu et al.'s finding
   that brand-authored copy is the weakest of three signals (R² ~0.10 vs ~0.25) is the specific
   reason this risk is live.
3. **The dictionary abstraction is scaffolding for a use case that does not exist.** If fewer than
   three of five design partners want to author their own categories, 3 weeks and ~1,500 LOC plus
   a permanent comparability tax were spent on nothing, and Timbre should have been Cadence.
   §4.4's condition exists to catch this at month six rather than year two.
4. **The market rejects refusal.** Every competitor returns a number for a tagline. A buyer who
   wants "your brand is 72% authentic" will not buy a tool that refuses on principle and returns
   `INDISTINGUISHABLE`. Mitigation: the deterministic conventions layer gives real per-asset value
   at any length with zero statistical overclaim (§10.4). If that is not enough, the product is
   wrong for the market and no amount of engineering fixes it.
5. **The calibration harness misfires commercially.** Its ICC column will be structurally poor for
   the summary variables, and a buyer reads that as "Timbre is inaccurate" rather than "the target
   is a percentile against an unobtainable corpus". A feature intended to build trust could destroy
   it. Mitigation: it is P2, off by default, and `--explain` runs before any comparison.
6. **A spaCy or model change silently moves every number.** Golden fixtures plus hard pins plus
   fingerprints in the storage path. Residual: the `typer`/`click` breakage proves the ecosystem
   can break an install with no code change on our side.
7. **Someone ships a field named `warmth`.** The blocklist test, the phrasing module and the
   provenance gate are three independent defences, and all three are in CI. The risk is a future
   maintainer deleting them under commercial pressure — which is why the refusals are a *shipped
   data file* the customer can read, not an internal convention.
8. **We are wrong about the licence.** §2.4 is my reading of published terms, not legal advice,
   and the EULA's burden-shifting clause explicitly instructs the reader to resolve ambiguity
   against themselves. The design's answer is to refuse the LIWC dictionary path entirely rather
   than to be right about it narrowly — but a lawyer must confirm even the refusal posture,
   including whether "LIWC" is a registered trademark (the USPTO search API returned 404 and
   liwc.app carries no ™/® marks; I decline to assert either way) and whether the phrase
   "Timbre is not LIWC" is itself a permissible nominative use.

---

## 20. Open questions this design cannot settle

1. **Do marketing base rates differ enough from LIWC's `Total` to reorder the N_req tiers?**
   Every threshold in §10.3 rests on a corpus with zero marketing copy. Direction of error is
   unknown per feature. BVN-1 answers it, and until then the tiers are provisional.
2. **What is the real within-register document-to-document agreement between `cdi` and
   `Analytic`?** All fidelity evidence is register-mean level, N=15, two fitted parameters, and I
   chose which variant to report. Only a customer-side calibration run answers it — which is the
   circularity in §12.5.
3. **Does a brand-level style signal exist at all in long-form web copy?** Xu et al. found the
   brand's own channel weakest at 14.0 words per document. Study 3 answers it at web-copy lengths.
   If the answer is no, this product does not work and nothing in this document saves it.
4. **What does committee editing do to a stylometric signal?** An OpenAlex search for literature
   on copyeditor effects on authorship-attribution signal returned **zero** results, and LIWC's
   manual states "for most corpora, single texts reflected the writings from a single person" with
   no guidance on multi-author text anywhere in its 2,095 lines. Brand copy is committee-authored
   and legally reviewed. This is precisely the gap the tool occupies and there is no literature in
   it.
5. **Is the Warriner/Brysbaert/Kuperman "bronze OA" family commercially usable?** Free to read, no
   declared licence, download links 404. A lawyer's call, and it gates the highest-validity feature
   in the design.
6. **Which of the two conflicting norm sources is right about Conversations?** The workbook says
   WPS 21.51 and Clout 38.41; manual Table 3 says 5.77 and 61.01. I could not determine which. It
   does not affect any shipped number (we use BVN-1) but it affects the `timbre norms anchor`
   comparison, and `polite` is separately unquantified (0.386 computed vs 0.47 in the Total column,
   a 22% discrepancy) so it is held out of any threshold.
7. **Would a customer ever legitimately want a LIWC-format dictionary loaded?** The `.dic` parser
   exists for non-LIWC legacy dictionaries. If nobody has one, that format should be deleted along
   with the refusal gate it necessitates.

---

## Appendix A — Traceability index

Every shipped metric, to a verified finding.

| Metric | Verified finding |
|---|---|
| `cdi` | Pennebaker et al. 2014, PLOS ONE 9(12):e0115844, p.5, CC BY — full formula with unit weights |
| `definite_article_rate`, `indefinite_article_rate`, `preposition_rate`, `personal_pronoun_rate`, `impersonal_pronoun_rate`, `auxiliary_verb_rate`, `coordinating_conj_rate`, `subordinating_conj_rate`, `adverb_rate`, `negation_marker_rate` | CDI terms, same source; plus Xu et al. 2016 ICWSM 10(1):436–445 (prepositions → Competence β 0.16/0.12/0.08; pronouns → Sophistication β −0.20) |
| `long_word_share` | LIWC `BigWords`; PC1 of the published norm matrix (28.5% variance) |
| `contraction_rate` | Shopify Polaris, published hard rule |
| `second_person_pronoun_rate` | Cruz, Leonhardt & Pezzuti 2017, J. Interactive Marketing |
| `first_person_plural_rate`, `first_person_singular_rate`, `third_person_rate` | Kacewicz et al. 2014 status finding (rates only, no construct); Royal We caveat from TP2010 |
| `imperative_clause_share`, `question_share`, `passive_share_finite`, `verbless_fragment_share` | Measured on this machine, 22-case labelled probe: 1, 0, 2 mismatches; verbless-fragment failure mode observed directly |
| `subordination_rate`, `coordination_rate` | Altakrori et al. 2021, Findings of EMNLP: POS n-grams 16.6% cross-group error vs word n-grams 29.6%, FS BERT 47.0% |
| `words_per_sentence_median/_iqr` | Within-register CV from the published norms; the 4× workbook-vs-Table-3 discrepancy forces median+IQR |
| `exclamation_rate`, `all_punctuation_rate`, `question_mark_rate` | PC3 of the norm matrix (13.4%); N_req 1,641 and 1,290 — the two cheapest of 111 variables |
| `allcaps_span_rate` | Measured tagging failure ("BUY NOW" → NNP NNP) |
| `present/past/future_tense_share` | Packard, Berger & Boghrati 2023 (>500,000 reviews); LIWC focus* KR-20 .98/.96/.92 |
| `modal_verb_rate`, `hedge_marker_rate`, `booster_marker_rate` | Reported as hedging density only; TP2010 assigns Discrepancy no psychological correlate (blank appendix cell) |
| `concreteness_mean`, `concreteness_low_share`, `age_of_acquisition_mean` | Packard & Berger 2020, JCR 47(5):787–806 — ICC(2,3) 0.86, automated-vs-human r 0.71 |
| `emotional_positivity` | Cohn, Mehl & Pennebaker 2004, Psych Science 15(10) — "difference between the LIWC scores for positive emotion words and negative emotion words" |
| `fsa`, `fsa_components` | LSM method: Brinberg & Ram 2021 PMC8315721 Eq. 1; ε constant corroborated on the vendor help page; Ireland & Pennebaker 2010 for the caveats and the gaming asymmetry |
| Gates T0–T4, all N_req | Computed: binomial SE with K = 1.26 sourced from LIWC's fixed-100-word Yelp column (median observed/binomial across 110 variables) |
| Register matching, refusal to pool | Computed: median z-swing 2.82 across 116 variables from register choice alone; register η² median 0.264, max 0.636 |
| Reliability tiers | LIWC-22 manual Table 2 KR-20 column; alpha rejected per the manual's own recommendation; closed-class carve-out from the `article` α 0.12 / KR-20 0.61 case |
| Mahalanobis gate | Own simulation: E[D²] = 60, observed 26,700 at n=61, 183 at n=90, 74.5 at n=300 |
| Simpson guard | Own constructed reversal: A beats B per-channel and on the unweighted mean, loses on the concatenated blob (1.71 vs 5.29) |
| Unmasking gate | Koppel, Schler & Bonchek-Dokow 2007, JMLR 8:1261–1276 |
| Multiplicity | Computed: expected FP 5.85, P(≥1) 0.9975 at m=117; Bonferroni z 1.96→3.52 = 3.15× more words |
| Sampling design (random excerpts, ≥5,000 words) | Eder 2015, DSH 30(2):167–182 |
| Annotation gates (α ≥ .800 / .667) | Krippendorff via three consistent secondary restatements; Hayes & Krippendorff bootstrap q |
| Rater reliability bands | Koo & Li 2016, judged on the CI |

## Appendix B — Refusals, machine-readable

`data/refusals.yaml`, abridged:

```yaml
- id: no_brand_personality
  claim: "measures brand personality / warmth / trust / authenticity / confidence"
  refused_because: "no published crosswalk from these categories to brand-voice dimensions
                    exists; Aaker's construct is perceiver-side, measured by surveying humans"
  enforced_by: [construct_blocklist_test, phrasing_module]

- id: no_liwc_comparability
  claim: "reproduces / approximates / is comparable to LIWC"
  refused_because: "summary variables are proprietary percentiles against an unobtainable
                    corpus; no published reimplementation-vs-official correlation exists"
  enforced_by: [phrasing_module, calibrate.certificate.customer_local]

- id: no_liwc_dictionary
  claim: "can load a LIWC dictionary supplied by the user"
  refused_because: "LIWC-22 EULA prohibits derivative works from any component for any purpose;
                    LIWC2015 Operator's Manual: 'Any commercial use of the LIWC dictionaries is
                    forbidden'"
  enforced_by: [lexicon.licence.guard, tests/licence]

- id: no_single_asset_profile
  claim: "this tagline's brand voice profile"
  refused_because: "at N=25 words the value lattice is 4.00pp and the modal reading of nine of
                    ten brand-relevant categories is zero; representability failure"
  enforced_by: [Insufficient.__float__, stats.gate]

- id: no_cross_channel_comparison
  claim: "compare this brand's TikTok voice to that brand's whitepaper voice"
  refused_because: "register alone explains up to 62.6% of a variable's variance; median z-swing
                    2.82 from baseline choice alone"
  enforced_by: [profile.compare, Channel required at ingest]

- id: no_clout_no_authentic
  claim: "status / confidence / authenticity scores"
  refused_because: "Clout ranks Movies 77.73 and TAT 77.38 above U.S. Congressional Speeches
                    55.10; Authentic is a tautology on prepared copy and its floor is exactly
                    the scripted registers"
  enforced_by: [construct_blocklist_test, calibrate.refusals]
```
