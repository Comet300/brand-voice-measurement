# Reconciliation with the External Design Dossier

Source: `<HOME>/Downloads/brand-voice-analysis-tool-design-dossier.md` (dated August 2026),
produced in a separate conversation with another model.

**Overall: it is a strong document and it converges with this project's conclusions on every
load-bearing point.** Independent agreement from a different starting position is the most
valuable thing here. Below: where it agrees, where it is wrong, where it is right and we were
wrong, and what it contributes that we did not have.

---

## 1. Independent agreement on the load-bearing conclusions

| Conclusion | Dossier | This project |
|---|---|---|
| Don't license LIWC for production | Part XIII | [00 §9](00-orchestrator-verified.md), [verify-licensing](verify-licensing.md) |
| Implement the CDI; refuse Clout/Authentic/Tone | Part XIII | [00e](00e-analytic-reconstruction.md), [METRICS §3](../BRAND_VOICE_METRICS.md) |
| Never claim "LIWC scores" | Part XIII | ARCHITECTURE §7 |
| Fixed word lists over POS tags for function words | Part IV | [11 §4](11-dictionary-gap-measured.md) |
| Brand-relative, not population-normed | Part VI | METRICS §5.1 |
| Short text is structurally unreliable | Part V | [00c](00c-minimum-corpus-arithmetic.md), [verify-min-text](verify-min-text.md) |
| Don't use LIWC base rates as brand norms | Part X.3 | [00 §2](00-orchestrator-verified.md) |
| No LLM in the scoring path | Part VII.11 | implied throughout |
| Cut funny/irreverent — no ground truth | Part XIII | METRICS §3.4 |
| Empath's r≈0.90 is not bankable | Part XIV.2 | [00f](00f-empath-fails-on-brand-copy.md) — we *measured* the failure |

Two documents, different routes, same architecture. That is real corroboration.

---

## 2. Where the dossier is WRONG — verified against primary sources

### 2.1 "The reference means and standard deviations are not published" (Part III.2) — FALSE

This is its most consequential error, and it propagates: it drives the conclusion that percentile
norming is impossible and that a reference corpus must be built from scratch.

**LIWC publishes the complete norm table openly.** The LIWC-22 manual, page 15 footnote 3, links:

    https://www.liwc.app/static/documents/LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx

Downloaded, HTTP 200, no authentication, no click-through. **117 variables × 16 corpora, each with
a mean AND a standard deviation.** Held locally at `norms/liwc22_norms.csv`.

The dossier's Part III.2 conclusion — "you need your own reference statistics anyway" — remains
*correct* for a different reason it also states (no marketing register in the corpus). But the
premise is wrong, and it matters: the published table gives interpretable **register anchors**
("more formal than New York Times articles") for free, and it is the substrate for every
quantitative result in this project — the minimum-corpus arithmetic, the effective-dimensionality
PCA, the CDI validation, and the overdispersion calibration. A team acting on the dossier alone
would rebuild all of that from nothing.

### 2.2 "The +30 constant... is not a z-score and does not centre anything when fed raw
percentages" (Part I.2, item 2) — MISREADS THE PAPER

Its item 2 implies feeding raw percentages is an error. The paper says the opposite, verbatim:

> "Note that the value **30 was added to the word percentages** so that the resultant score was
> typically positive."

And on the two forms:

> "The factor analytically derived component score from the single factor was highly correlated
> with the simpler additive model, **r (25,973) = .98**, allowing us to simply add the percentage
> of articles and prepositions..."

So raw percentages are the *intended* input to the unit-weighted form, the `+30` is exactly the
"scaling offset" the dossier grants, and the paper reports r = .98 between the two forms — meaning
the standardized version buys ~nothing. The dossier's own Part VIII.1 then correctly specifies the
raw-percentage form, so this is an internal inconsistency rather than a design error.

### 2.3 "LIWC 2015 classifies language into 94 categories; LIWC-22 expands to 102" (Part II.1)

The published norm table contains **117 variables** for LIWC-22, and the manual's Table 2 lists the
dimension hierarchy. Category-count figures vary by what one counts (summary variables, punctuation,
parents vs. leaves), so this is more imprecision than error — but 117 is the number that matters
operationally, because that is the output width.

---

## 3. Where the dossier is RIGHT and this project was incomplete

### 3.1 Drift as a bias term, not variance (Part VII.3) — the best idea in the document

> "A tagger update that changes how `to` resolves in infinitives shifts **every document in the
> corpus in the same direction**. It is a bias term, not a variance term. ... **Averaging over more
> documents makes this worse.**"

This is correct, important, and **absent from our design**. Our architecture pins versions and
records them in every profile ([ARCHITECTURE §3](../BRAND_VOICE_ARCHITECTURE.md)), which detects
that a change occurred — but we never reasoned about the *direction* of its effect, and we
implicitly assumed pooling improves things. For drift tracking it does the reverse. **Adopt.**

### 3.2 The four-number drift budget (Part VII.4) — adopt wholesale

Corpus mean shift, per-document 95th-percentile spread, Spearman ρ ≥ 0.99, and **decision flip
rate**. The fourth is the insight: "Nobody cares that a score moved 0.8 points. They care that 3% of
previously-approved copy now fails." We had no drift budget at all.

### 3.3 The rolling reference corpus is a self-inflicted drift source (Part VII.7)

> "likely **larger than every technical drift source combined**"

Plausible and entirely missed by us. Our design says "build a reference pack" without saying
*freeze it*. Adopt: freeze norms as part of the metric contract, version deliberate recomputations.

### 3.4 The two-layer split — rules gate, distributional informs (Part VI.4)

The sharpest strategic idea in the dossier, and the one that best answers our own hardest finding.
Our measured result was that nothing is reliably measurable below ~336 words, which leaves a real
product gap: taglines and CTAs are unanalysable. The dossier's answer is that a **deterministic
rules layer** (banned terms, sentence caps, contraction policy, CTA verb patterns) works at any
length, needs no statistical validation because a banned-word rule is correct by construction, and
is what makes a publication gate defensible.

Its supporting observation is the strongest evidence in the document: **Acrolinx and Writer.com use
no distributional psycholinguistic metrics at all.** They gate on rule violations. "They did not
choose this because they lacked the statistical capability. They chose it because it is the only
thing that works on a button label."

### 3.5 Pavlick & Tetreault as a substitute for a human panel (Part IX.2)

Sentence-level formality ratings (mean of 5 judges, −3..+3) across four genres, CC BY 4.0, mirrored
on HuggingFace. Lets us correlate a formality metric against human ratings **and measure how the
correlation decays with sentence length** — exactly the microcopy question our
[00c](00c-minimum-corpus-arithmetic.md) analysis could only bound arithmetically. Its published σ
values (0.86–1.4) are a human noise floor. **This is a better validation asset than the panel
study our METRICS §6 specifies, and it is available today.**

### 3.6 Metrics we did not have

- **Concreteness** (Brysbaert 2014) with the Packard & Berger (2021, *JCR*) evidence that concrete
  language raises satisfaction and actual purchase. The dossier calls it "the single most
  business-relevant metric" and it is plausibly right — it is one of very few features with a
  *marketing-outcome* validation rather than a psychology one. Licensing unclear; needs permission.
- **MATTR / MTLD** over raw TTR, with the length-confound reasoning. Our metric table omitted
  lexical diversity entirely.
- **LabMT** (CC BY 3.0) and **VADER** (MIT) as unambiguously licence-clean sentiment.
- The **lexicon licensing table** (Part VIII.2) is more thorough than ours, notably flagging NRC as
  non-commercial and Brysbaert/Warriner/Kuperman/General Inquirer as having no explicit grant.

### 3.7 Determinism reframed

> "Determinism was treated as the hard problem. It is the easy half. A hash function is perfectly
> deterministic and perfectly useless."

Correct, and its point that same-process repeatability is free while cross-environment stability is
the real threat is one we gestured at (pinning) without arguing.

---

## 4. Where I disagree with the dossier

### 4.1 The F-score does not earn a slot — measured

Part VIII.1 recommends Heylighen & Dewaele's F-score alongside the CDI as separate metrics. I tested
whether it adds information, on the 15 published registers:

| | correlation with CDI |
|---|---|
| Pearson r | **0.984** |
| Spearman ρ | **0.950** |

They measure the same formality axis. Shipping both as distinct "dimensions" would double-count one
construct — **which is precisely the error the dossier itself identifies as its own item #6** (that
the original design's Analytic and Authentic were "mechanically near-mirror-images — two numbers
carrying roughly one number's information").

Two further objections. The F-score requires a **NOUN** count and an **INTERJECTION** count, so it
needs a POS tagger — reintroducing exactly the tagger-version dependency Part IV warns against for
the CDI, and for a metric that is 98% redundant. And its authors' own caveat is that it is
unreliable below a few hundred words, same as the CDI.

**Recommendation: ship the CDI, not both.** Keep the F-score only as an external convergent-validity
check against Pavlick, where its independent human validation is genuinely useful.

### 4.2 "Buy one short eval licence" — I disagree, and this is the one place the dossier's legal
reasoning is weaker than ours

Part XIII recommends buying a short commercial evaluation licence to correlate the open
implementation against licensed LIWC. Two problems:

1. **Receptiviti's terms appear to forbid exactly that use.** §3(h) prohibits "extracting and/or
   reusing heuristics, thresholds or other operational learnings from outputs (including Scores)",
   §3(c) bars a "Derivative Scoring System", and the general clause reaches indirect use during
   evaluation. Correlating our implementation against their scores to calibrate ours is the
   paradigm case. See [10 §1.1](10-lexicon-distillation.md).
2. **Acquisition converts a weak copyright question into an accepted contract prohibition.** As
   non-licensees, exposure is a thin-compilation question about an artifact we never touched. Signing
   makes us a party to terms that then bind the rest of the product. See [10 §6.1](10-lexicon-distillation.md).

The dossier's Part II.4 actually supports this: it notes the academic and API products "are not
bit-identical to each other", so "match LIWC exactly" is not even well-defined. If the target is
undefined, a licence to measure against it buys little.

Its Part XIII rationale ("retire the largest unknown") is also weaker than it looks given its own
Part X.2: there is no evidence LIWC's summary variables predict brand perception. Correlating
against an instrument with unestablished validity in this domain is not a credibility asset.

### 4.3 Quantitative claims where our measured figures should supersede

The dossier reasons qualitatively where we have numbers from LIWC's published data:

| Dossier | This project, measured |
|---|---|
| "structurally unreliable below ~50 words" (Part V) | Per-variable thresholds: **nothing** clears at 300 words; `AllPunc` first at 336; 24 of 111 by 1,500 ([nreq_table](nreq_table.md)) |
| "~25 words token floor" (Part V.4) | 336 words minimum for any output; 654 for the CDI ([cdi_nreq.py](cdi_nreq.py)) |
| "12-word CTA has a quantization floor of 8.3pp per token" | Correct, and consistent with ours |
| No dimensionality analysis | Effective dimensionality **6.75**, not ~100 ([00d](00d-effective-dimensionality.md)) |
| No error model | Multinomial propagation with measured K = 1.26 overdispersion ([verify-min-text §4](verify-min-text.md)) |

Notably, the CDI's own threshold (654 words) is *lower* than its inputs' (2,558–6,791) because the
multinomial cross terms subtract — a result the dossier could not reach without an error model.

---

## 5. Net changes to our design

**Adopt:**
1. The two-layer split — rules gate, distributional informs. Directly answers our short-text finding.
2. Drift as a bias term; the four-number drift budget including decision flip rate.
3. Freeze the reference corpus as part of the metric contract.
4. Pavlick & Tetreault for formality validation, including the length-decay curve.
5. Concreteness (pending licence), MATTR/MTLD, LabMT, VADER.
6. Its lexicon licensing table, merged with ours.
7. Same-industry pairs + cross-genre holdout for known-groups testing — better than our
   "known-groups" line, and its cross-genre control is the stronger test.

**Reject:**
1. The F-score as a second dimension (r = 0.98 with the CDI — measured).
2. Buying an evaluation licence.

**Correct in the dossier:**
1. The norm table *is* published — this changes its Part III.2 and unlocks register anchors.
2. The `+30` on raw percentages is what the paper specifies.

**Keep ours:** all quantitative thresholds, the error model, the dimensionality result, the
`Estimate | Insufficient` type gate, and the epistemic tiering.

---

## 6. Verification record

| Claim | How checked |
|---|---|
| Norm table published with means + SDs | Downloaded; 117 × 16 confirmed in `norms/liwc22_norms.csv` |
| CDI is 8 terms, raw percentages, `+30` | Fetched live PLOS ONE article; quoted verbatim |
| Factor vs unit-weighted r = .98 | Same source, verbatim |
| F-score vs CDI r = 0.984 / ρ = 0.950 | Computed on the 15 published registers |
| Receptiviti §3(c)/§3(h) | [verify-licensing.md](verify-licensing.md), [10](10-lexicon-distillation.md) |
| Feist "copyright... is thin" | Verified against the full opinion at Cornell |

**Not verified from the dossier** (its own figures, plausible, unchecked here): Receptiviti pricing
($1,000/month per framework, ~$18k/yr floor); the 6,549-entry equivalence-study figure; Pavlick's
per-genre σ values; the Packard & Berger effect sizes; and its lexicon licence determinations. Its
own Part XIV flags several of these as needing verification, which is the right instinct.

### 6.1 One citation in the dossier is misattributed — the numbers are real, the source is not

The dossier's Part V.2 and Part XV attribute LIWC precision/recall figures to *"Struthers et al.
(Aston University, 2025, Forensic Science International: Digital Investigation)."*

**No such paper exists.** A Crossref author+topic query returns `total-results: 0`, and a
journal-scoped search on that ISSN finds no author named Struthers.

**The figures themselves are correct, and I found the real source.** Hunter, M. & Grant, T. (2025),
"Is LIWC reliable, efficient, and effective for the analysis of large online datasets in forensic
and security contexts?", *Applied Corpus Linguistics* 5(1):100118,
doi:10.1016/j.acorp.2025.100118. Open access (hybrid); full text at Aston Publications Explorer.
Its abstract, verbatim:

> "Our results show that the LIWC coding cannot be relied upon – **precision falls to as low as
> 49.6% and recall as low as 41.7%** for some categories. It would be possible to engage in
> considerable manual correction of these results, but this undermines its purported efficiency for
> large datasets."

So: right numbers, right institution (Aston), right year, **wrong authors and wrong journal.** Cite
Hunter & Grant.

This is worth flagging beyond the bookkeeping, because the finding is strong and it *strengthens*
our position: an independent 2025 evaluation of LIWC-22 concludes its own category coding is
unreliable at the item level, before any text-length effect. Combined with LIWC's own reported
criterion validity of ~.15–.20, it is further evidence that **agreement with LIWC is not a target
worth optimising for** — which is exactly why this project validates against human judgment of
brand voice instead.
