# Brand Voice Analysis Tool — Architecture and Implementation Plan

**Status:** research deliverable. **Awaiting Valentin's "Go ahead" before any implementation.**
**Date:** 2026-07-30.
**Companion:** `BRAND_VOICE_METRICS.md` defines what is measured. This document defines how it is
built.

---

## 1. Decision summary

**Build a license-free instrument on spaCy, grounded in openly published formulas and norms.
Treat LIWC as an optional external validation reference, never a dependency.**

Three architectures were designed independently and adversarially critiqued: buy a LIWC licence
and orchestrate around it; build fully open; make the dictionary pluggable. **All three converged
on the same core** — refuse `Clout` and `Authentic` outright, ship the categorical-dynamic index
under our own name, freeze tokenization, gate on minimum text, and build our own
register-matched norms. That convergence, from three different starting stances, is the strongest
signal in the research.

The licensed variant lost on a hard constraint rather than on preference (§2). The pluggable
variant lost because the bring-your-own-dictionary path is *also* prohibited — the EULA reaches
"any of its components", so an engine that merely *reads* LIWC word lists is not a way around it.

What the licensed design contributed, and what is grafted in: the discipline of treating the
measurement instrument as a frozen, versioned artifact; per-feature standard errors as a
first-class type rather than a reporting afterthought; and gates that live in the type system so
a rendering layer cannot bypass them.

---

## 2. Licensing position — read this before anything else

This gates every other decision, so it comes first and it is blunt.

**The LIWC-22 academic licence is unavailable for this work, and buying it would not help.** The
EULA (19 April 2024, retrieved and quoted in `research/verify-licensing.md`) closes every route:

| Clause | Effect |
|---|---|
| "The downloadable LIWC program includes the actual LIWC software **and the LIWC-22, LIWC2015, LIWC2007, and LIWC2001 dictionaries**" | Every restriction below reaches the dictionary itself. There is no separate, more permissive dictionary licence. |
| "You may not share or redistribute the LIWC application **or any of its components** with anyone **or use LIWC for the benefit of any outside party**" | Two prohibitions. The second bites even if we never ship a file — scoring a client's copy benefits an outside party. |
| "LIWC is to be used for academic research **that does not earn revenue**, and your research also cannot be in collaboration with any commercial entities" | Adobe is a for-profit entity. Not available. |
| "You should not assume your use is non-commercial simply because you are not selling access to the LIWC program **or a product or service built around the LIWC program**" | Anticipates and closes the workaround. This is a literal description of the tool being designed. |

**The only compliant path to genuine LIWC scores is the paid Receptiviti API**, and it carries
its own problems:

- A **"Derivative Scoring System"** prohibition and a general clause forbidding use that "reduces
  or eliminates your functional reliance on the API", forbidding retention of benchmarks, and
  requiring destruction of score-derived artifacts on termination. **On a plain reading these are
  adverse to a tool whose core asset is a persisted set of norms and thresholds** — including, note,
  the fidelity study in `BRAND_VOICE_METRICS.md` §6, which would require retaining scores. The
  verification also found that Receptiviti *sells* custom norming as a service, so this is
  plausibly a matter to negotiate rather than an absolute bar. Do not treat it as settled either
  way without asking them directly and in writing.
- Additional terms the verification surfaced and which any purchase decision must weigh: a
  Restricted Areas warranty covering EU/EEA and California personal information, a full
  indemnity, and a low aggregate liability cap. Specific figures are **unverified** — see
  `BRAND_VOICE_METRICS.md` §8b.
- **It may not even serve LIWC-22.** Public documentation never states a version — every mention
  on `docs.receptiviti.com/frameworks/` is bare "LIWC" (I verified this myself; I could not reach
  the OpenAPI spec, so the reader's specific `liwc15` field-name claim remains unconfirmed by me,
  but the underlying ambiguity is real and independently visible). Since 24 variables have
  LIWC-22-vs-2015 correlations below 0.80, the two are not interchangeable.
- Sales-gated subscription with a monthly floor and a multi-month minimum commitment.

**What we may freely use, verified:**

| Asset | Basis |
|---|---|
| The **published norm table** — 117 variables × 16 register corpora, means and SDs | Downloaded openly from `liwc.app`, no auth, no click-through, no paywall; the manual itself links it. **Use is settled; redistribution is not.** Consume it as an input and cite the URL; do not vendor the file into a public repository or ship it inside a product without checking. Nothing in the design depends on redistributing it. |
| The **CDI formula** | Pennebaker et al. 2014, PLOS ONE, **open access CC-BY**, formula quoted verbatim |
| **spaCy** and `en_core_web_sm` | MIT |
| Standard closed-class word lists (articles, pronouns, auxiliaries, negations) | Established linguistic categories, not proprietary content dictionaries |

**Standing rules:** no LIWC dictionary of any version is bundled, read, or derived from. No output
field is named `analytic`, `clout`, `authentic`, or `tone`. No claim of LIWC comparability at any
fidelity. If Valentin later wants a licence, it becomes a *validation* path, not a dependency.

**Not legal advice.** These are quotations from published terms. A licence purchase decision
should go past counsel.

---

## 3. System architecture

Naming follows `<PROJECTS>/.claude/CLAUDE.md`: names say what code does, never how
it is implemented or its history. No `wrapper`, `manager`, `unified`, `legacy`, or library names
in identifiers.

```
brand_voice/
  instrument/        the frozen measurement apparatus — the heart of the tool
    text.py          HTML/Markdown -> blocks, preserving block-level sentence boundaries
    tokens.py        frozen tokenization; word/punctuation/emoticon classification
    grammar.py       spaCy-derived features: passive, imperative, modality, questions, fragments
    rates.py         closed-class rates: articles, pronouns, auxiliaries, conjunctions, negations
    formality.py     the categorical-dynamic index
    estimate.py      Estimate | Insufficient — the gate lives in the type system
  corpus/
    model.py         Document, Corpus; word and document census
    ingest.py        acquisition and normalisation
  norms/
    anchors.py       the published LIWC register anchors, for interpretable placement
    reference.py     our own register-matched reference distributions
  profile/
    fingerprint.py   a brand's profile: per-feature Estimates + instrument version
    compare.py       brand vs brand, brand vs history, document vs profile
    report.py        rendering, tier-aware and reliability-aware
  cli.py
```

### The two types that carry the design

**`Estimate`** — a value never travels without its uncertainty:

```python
@dataclass(frozen=True)
class Estimate:
    value: float
    low: float          # BCa bootstrap
    high: float
    words: int
    documents: int
```

**`Insufficient`** — below the length gate, the return type *is not a number*:

```python
@dataclass(frozen=True)
class Insufficient:
    required_words: int
    actual_words: int
    feature: str
```

Every metric returns `Estimate | Insufficient`. A rendering layer cannot accidentally display a
number that does not exist, because there is no number. This is the mechanism that makes
`BRAND_VOICE_METRICS.md` §4 enforceable rather than aspirational — and it is the graft the
licensed design contributed.

**`Fingerprint`** records the instrument version alongside every value: spaCy version, model
version, tokenization rules hash, norm pack version. Two fingerprints with different instrument
versions are not comparable, and the comparison code refuses rather than silently proceeding.

---

## 4. Dependencies

| Package | Version | Licence | Note |
|---|---|---|---|
| `spacy` | 3.8.14 | MIT | Current; **no 4.x exists**. Verified installed and working. |
| `en_core_web_sm` | 3.8.0 | MIT | Verified. Upgrade to `_md` only with a re-validation pass. |
| `click` | ≥8.0 | BSD | **Must be pinned explicitly.** `pip install spacy` alone yields a package that *fails to import* — spaCy's CLI imports `click` directly but typer 0.27.0 no longer depends on it. Hit this on first install. |
| `numpy` | 2.5.1 | BSD | |
| `openpyxl` | current | MIT | Norm table parsing |
| `pytest`, `hypothesis` | current | MIT | Property tests for the tokenizer |

**Rejected: `empath`.** MIT in-repo but PyPI metadata says `UNKNOWN`; last release **2016**, last
commit **2017**; and it fails measurably on the target domain — "cloud infrastructure" scores as
`weather`, "great design" as `deception`, and "ship" as `beach`/`sailing`/`ocean`
(`research/00f-empath-fails-on-brand-copy.md`). Not a degraded LIWC; actively misleading.

**Rejected: `liwc` (PyPI).** MIT code but ships no dictionary, targets the LIWC**2007** `.dic`
format, and its own example tokenizer is `re.finditer(r'\w+')` which cannot match multi-word
entries. Not a path.

---

## 5. Baselines — the part that is usually hand-waved and then blocks the project

Baseline choice dominates the signal: **median 2.82 z of movement from register choice alone,
with the text held constant.** Getting this wrong makes every absolute number meaningless.

**Tier 1 — register anchors (available today).** The published LIWC norm table, already
downloaded and converted to `norms/liwc22_norms.csv`. Used for interpretable placement: "your
product pages read more formally than New York Times articles." These are anchors, not a
reference distribution, and the tool labels them as such.

**Tier 2 — our own reference corpus (must be built).** No LIWC corpus is marketing copy, so the
primary baseline has to be ours. Acquisition plan, in order of preference:

1. **Openly licensed government/institutional copy** — GOV.UK content under the Open Government
   Licence v3.0 is explicitly reusable and is professionally edited persuasive-informational prose.
   The closest openly licensed register to brand copy that exists.
2. **The brand's own history** — no licensing question at all, and it answers the most valuable
   question anyway ("has our voice drifted?").
3. **A competitor set** — most useful, most legally sensitive. Fair-use analysis of publicly
   available copy for measurement is ordinary practice, but **publishing** a derived norm pack
   over copyrighted copy needs sign-off. Mitigation: publish only aggregate statistics (means,
   SDs, quantiles, covariance) and never redistribute source text.

**This is the top project risk, and it is legal rather than technical.** If the reference pack
cannot be built or published, the tool degrades to a within-brand drift monitor — still useful,
much less valuable. Decide this before Phase 3.

---

## 6. Build phases

Each phase is a vertical slice producing something usable, with a test that can fail.

### Phase 0 — already done
A working prototype exists: `prototype/formality_probe.py` computes the CDI plus syntactic
features on four **synthetic exemplars the orchestrator wrote to be different**, places them
against the published register anchors, and reports correct multinomial confidence intervals.
Run it: `cd prototype && ../.venv/bin/python formality_probe.py`.

What it establishes: the pipeline runs end to end on a license-free stack, and the axis responds
to voice differences — the formal/informal contrast is significant (35–52 CDI points against
intervals of ±19–21).

What it explicitly does **not** establish, and this correction matters: at ~110 words per sample,
**the two formal voices are statistically indistinguishable from each other** (difference 0.38,
95% CI ±18.46), as are the two informal voices (16.60, ±21.20). Only the coarse formal/informal
contrast survives. An earlier version of this probe reported a much smaller error bar because it
displayed the standard error of the *article rate* in a column labelled as the CDI's; corrected,
the CDI's own multinomial standard error at these lengths is ~6.8–7.6, not ~2.2–3.8.

That is the honest Phase 0 result, and it is more useful than the optimistic one: it demonstrates
in miniature exactly why the syntactic stance features are a required second axis, and why
between-brand comparison needs ~25,000 words rather than a page.

### Phase 1 — the honest single-brand profile
Ingest real HTML with block-preserved sentence boundaries; frozen tokenizer; formality + stance +
emphasis; `Estimate`/`Insufficient` gates; a report that states what it cannot say.
**Exit criterion:** point it at one real brand's website and produce a profile whose every number
passes its gate, plus an explicit list of what was refused for insufficient text.
**Opening failing test:** a 40-word tagline returns `Insufficient` for every feature, not a
number.

### Phase 1b — Decide the concreteness source (cheap, unblocks a high-value metric)

**One measurement, no permission needed.** Compute the **out-of-vocabulary rate of the MRC
concreteness norms (4,292 lemmas) against a real brand corpus.** Brysbaert's own paper reports
**r = .92** between his 40k norms and MRC and states the two "provide very much the same information"
(`research/18-brysbaert-licence-settled.md`), so validity is not the open question — coverage is.

**Exit criterion:** a measured OOV rate per channel plus a decision. If coverage is adequate, ship
concreteness on MRC and stop waiting on the Brysbaert licence. If OOV is high, report coverage
alongside every score, or drop the metric until the licence clears.

**Expect a bias and test for it:** the words MRC is most likely to miss — product names, technical
terms, neologisms — are exactly the ones most likely to be *concrete*. High OOV would therefore
depress concreteness in a brand-dependent way. Measure per brand, not just in aggregate.

**Report a threshold proportion or the distribution, not the mean.** The ratings are bimodal by the
authors' own analysis, which is the case where a mean is least informative.

### Phase 2 — comparison with honest intervals
Brand vs brand and brand vs own history, per-feature, within a fixed channel, with intervals on
differences and a declared FDR correction that respects the category hierarchy.

**Hard precondition:** comparison requires **≥25,000 words per brand per channel**
(`BRAND_VOICE_METRICS.md` §4). Below that the tool refuses the comparison rather than producing
one. If a real corpus of that size cannot be assembled, Phase 2 becomes brand-vs-own-history only
— which needs no competitor corpus and is the cheaper, legally cleaner half anyway.

**Exit criterion:** two real corpora compared at or above the floor; features where they are
statistically indistinguishable are *reported as such*.
**Opening failing test:** the null test — two random halves of one corpus must report zero
significant differences under the declared correction. If the tool finds differences between a
corpus and itself, it is a noise generator. This is the most valuable test in the suite and it
must be written before the comparison code.

### Phase 3 — reference norms
Build the Tier-2 reference pack, versioned and documented.
**Exit criterion:** a brand's scores expressed as percentiles against a register-matched
reference, with the reference named in the output.

### Phase 4 — validation
Run the studies in `BRAND_VOICE_METRICS.md` §6.
**Exit criterion — per genre, not global.** `BRAND_VOICE_METRICS.md` §6 is authoritative. Formality
must reach **≥0.60 of the Pavlick Table 6 classifier figure for the matching genre** (their supervised
classifier with parse features, word2vec, POS, punctuation and readability reaches 0.70 Answers,
0.66 Blogs, 0.75 Email, **0.48 News**) — so roughly ρ ≥ 0.42 on Answers-like copy and ρ ≥ 0.29 on
News-like formal copy. Inter-rater **Krippendorff's α ≥ 0.80** for any ratings used as ground truth.

Stance categories additionally clear the Humphreys & Wang gate: **α ≥ 0.70 per category and averaged,
or hit rate ≥ 80% with false-hit rate < 10%.**

**If this fails, say so and stop** — that is the point of running it.

### Phase 5 — score a new document against a profile
Restricted to features the document's own length supports; explanation per feature; interval, not
a point.

---

## 7. Test strategy

- **Characterization tests first.** The probe scripts in `research/` encode the tokenization
  divergences the design is built around (13.97-point `BigWords` swing, 2× WPS error on headline
  stacks). Promote them into the suite so a dependency upgrade that shifts tokenization fails
  loudly rather than silently rewriting history.
- **The null test is the flagship.** Two random halves of one corpus must show no significant
  differences.
- **Property tests on the tokenizer** via `hypothesis`: word counts invariant under irrelevant
  whitespace; punctuation retained; `:)` classified as a word; `.` as punctuation.
- **Golden fingerprints** pinned to instrument version, so behaviour changes are visible in diffs.
- Per `CLAUDE.md`: TDD throughout, and a test is never modified to make it pass.

---

## 8. Risks and kill criteria

| Risk | Mitigation |
|---|---|
| **Brand copy is a weak signal for perceived voice — measured.** Xu et al. (ICWSM, doi:10.1609/icwsm.v10i1.14733), 219 brands surveyed / 10,950 responses; **118 brands analyzable** (Pamuksuz et al. 2021): the brand's own copy reached R² ≈ 0.10, significantly the weakest of three signals (user and employee imagery ≈ 0.25 each, p < 0.01). Measured on 14-word tweets. | **Test whether long-form does better — it is cheap.** R² ≈ 0.10 is not zero, so this is a ceiling warning, not a refutation. |
| Reference norm pack blocked legally | Degrade to within-brand drift monitoring; decide before Phase 3 |
| Topic swamps style between brands | Restrict voice metrics to style/function-word features; compare within business category |
| Real brands too similar to separate | Report indistinguishability honestly; the null test will surface it |
| Instrument drift on dependency upgrade | Frozen tokenization + golden fingerprints + pinned versions |

**Kill criteria — the observations that should stop this project:**

1. **The premise fails.** Human ratings of a brand's perceived voice correlate with its own copy's
   measured features at ρ < 0.30, i.e. long-form copy does no better than the R² ≈ 0.10 Xu et al.
   found on 14-word tweets. Test this first; it is the cheapest and most decisive check.
2. Formality fails to reach **0.60 of the genre-matched Pavlick classifier figure** (Phase 4) — not a
   flat 0.50, which would have killed the project on a passing result, since the state-of-the-art
   supervised classifier itself reaches only 0.48 on News-like copy. The single best-supported axis
   failing at *that* bar means the approach does not work.
3. The null test finds "significant" differences between a corpus and itself under a declared
   correction.
4. Real same-category competitors are indistinguishable on every feature even at ≥25,000 words
   each. Then there is no product, only a register detector.

---

## 8b. Two layers: rules gate, distributional informs

Adopted from an external design dossier (reconciled in
[`research/12-dossier-reconciliation.md`](research/12-dossier-reconciliation.md) §3.4). This
directly answers our hardest measured finding — that nothing is reliably measurable below ~336
words, which would otherwise leave taglines and CTAs unanalysable.

| | **Layer 1 — rules** | **Layer 2 — distributional** |
|---|---|---|
| Serves | gating, coaching | benchmarking, drift tracking |
| Unit | **any length, including 3 words** | aggregates above the length gate |
| Content | banned/required terms, sentence-length caps, contraction policy, CTA verb patterns, punctuation and capitalisation conventions | CDI, pronoun profile, stance, punctuation rates, concreteness |
| Ground truth | the customer's own style guide | the brand's own corpus centroid |
| Needs statistical validation? | **No** — a banned-word rule is correct by construction | Yes, per `BRAND_VOICE_METRICS.md` §6 |
| **Gates publication?** | **Yes** | **No — informs only** |

The supporting evidence is the strongest single observation in that dossier: **Acrolinx and
Writer.com use no distributional psycholinguistic metrics at all.** They gate on rule violations.
They did not choose that because they lacked statistical capability — they chose it because it is
the only thing that works on a button label.

Layer 1 is unglamorous and probably carries most of the delivered value. It never fails on short
text, is inherently auditable, and is what makes a publication gate defensible to the person whose
copy got blocked.

**Build Layer 1 first.** It is Phase 1 material and it ships value with no statistics.

## 8c. Drift is a bias term, not variance

Also adopted, and it corrects a wrong assumption of ours. We pinned versions and recorded them in
every profile, which detects *that* something changed — but we implicitly assumed pooling more
documents would average the effect away. It does the opposite.

A tagger update that changes how `to` resolves in infinitives shifts **every document in the same
direction**. Averaging over more documents removes the noise and leaves the bias clean and visible,
so per-document drift can look negligible while the corpus mean moves enough to fake a brand voice
change. **Drift tracking is therefore the binding constraint**, because it looks for exactly the
signal that environment drift produces.

Any environment change must clear a four-number budget against a frozen golden corpus:

| # | Metric | Threshold |
|---|---|---|
| 1 | corpus mean shift (the bias term — tightest) | \|Δmean\| ≤ Y |
| 2 | per-document spread | 95th percentile of \|Δ\| ≤ X |
| 3 | rank preservation | Spearman ρ ≥ 0.99 vs previous version |
| 4 | **decision flip rate** | % of documents crossing a gate ≤ Z% |

Number 4 is the stakeholder metric: nobody cares that a score moved 0.8 points, they care that 3%
of previously-approved copy now fails. Anchor the thresholds on **within-brand temporal variance**
over a window where the voice is assumed stable — that is the empirical noise floor, it is
brand-specific, and it needs no humans.

**And freeze the reference corpus.** If norms are computed against a rolling corpus, a brand's
percentile moves while its raw score is unchanged. That is plausibly a larger drift source than
every technical cause combined, and it is entirely self-inflicted. Freeze norms as part of the
metric contract; version deliberate recomputations. Same protocol for our own word lists — adding
twenty prepositions is a bigger jump than any spaCy upgrade.

## 9. Out of scope for v1

Content/topic categories (see the Empath finding); any brand-personality, warmth, trust or
persuasiveness score; non-English (machine translation normalises exactly the function-word style
being measured, so it is specifically wrong here); real-time authoring feedback; LIWC numeric
comparability.

---

## 10. Open questions — only Valentin can decide these

1. **Is this a product for external clients, or internal Adobe tooling?** This changes the
   licensing calculus materially. *Recommendation:* assume external, since it is the stricter
   constraint and the design is license-free either way.
2. **Should we spend anything on LIWC?** *Recommendation:* **no — and stronger than "not now".**
   The distillation research ([`research/10-lexicon-distillation.md`](research/10-lexicon-distillation.md)
   §6.1) surfaced a counter-intuitive point that reverses my earlier "revisit later" framing:
   **acquiring a licence makes the legal position worse, not better.** As non-licensees, exposure is
   a weak copyright/database question about an artifact we never touched. As licensees it becomes a
   strong *contract* prohibition we affirmatively accepted — and Receptiviti's terms would forbid
   even using LIWC as an evaluation comparator, killing the fidelity study in
   `BRAND_VOICE_METRICS.md` §6. Note also that clean-room reasoning does not help: it answers
   copyright claims, not breach of contract. What protects the project is never being a party.
   If a client ever demands the LIWC name, that is a commercial conversation, not an engineering
   one — and it should go past counsel first.
3. **Which reference corpus for Tier 2?** *Recommendation:* start with the brand's own history
   (zero legal risk, immediately useful), add GOV.UK under OGL v3.0 as the register anchor, and
   treat a competitor pack as a later decision needing sign-off.
4. **First real target brand?** Phase 1 needs one real corpus. *Recommendation:* an Adobe
   property, so there is no third-party question during development.
5. **Is "has our voice drifted?" more valuable than "how do we compare?"** *Recommendation:*
   drift is cheaper, legally clean, and needs no external norms. It may be the better v1 even
   though comparison is the more obvious pitch.
