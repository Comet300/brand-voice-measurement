# 09 — Completeness Critique of the Two Deliverables

**Role:** completeness critic. Brief was to find what is missing or wrong *before* it becomes an
implementation. Written 2026-07-30, after reading `BRAND_VOICE_METRICS.md` and
`BRAND_VOICE_DESIGN.md` in full, all seven orchestrator-verified analyses (`00`, `00b`–`00g`), all
six `verify-*.md` adversarial verifications, and the numbered readers `01`–`08`.

**Overall verdict: GAPS_SERIOUS.** The evidence base is unusually strong. The deliverables are
weaker than the evidence base in three specific ways: (a) two load-bearing numbers in
`BRAND_VOICE_METRICS.md` §4 and one in the working prototype are **arithmetically wrong or
mislabelled**, and both errors point in the optimistic direction; (b) the deliverables discard
about half of the verified constraints their own research produced, including every legal
constraint on the *permitted* path and the entire statistical treatment; (c) the one finding that
threatens the product premise is documented as a footnote rather than as a gate.

Everything below is either quoted from the file named, or computed by me on this machine against
`norms/liwc22_norms.csv` and the extracted manual. Where I re-derived a number, the derivation is
shown so it can be checked.

---

## 1. UNSOURCED CLAIMS

Handling the brief's specific list first, then the ones the brief did not ask about.

### 1.1 The "Xu et al. 2016" claim — **SOURCED, and better sourced than the deliverables admit**

The brief asks whether this was ever verified from a primary source or is an unverified relay from
a design agent. **It was verified from the primary source, in full.**
`research/verify-construct-mapping.md` §0 records the adversarial verifier downloading the paper
(`https://ojs.aaai.org/index.php/ICWSM/article/download/14733/14582`, 757,494 bytes), extracting
it with `pdftotext -layout`, and reading Figures 1/3/4 visually from PDF pages 5–8. It quotes
verbatim:

> "Post-hoc tests between paired factors showed that R2 values predicted from Official
> Announcement factor were significantly lower than from User Imagery and Employee Imagery
> factors (p < 0.01)."

So the sourcing is fine. **The deliverables' hedging is what is wrong, and it is wrong in the
direction of weakening a finding that should be strengthened.**

- `BRAND_VOICE_METRICS.md` §6: *"**One design flagged** Xu et al. 2016 as finding that a brand's
  own copy was the *weakest* of three signals"* — attributes it to a design agent, not to the
  adversarial verification that read the paper.
- `BRAND_VOICE_DESIGN.md` §8: *"Xu et al. 2016 **reportedly** found a brand's own copy the weakest
  of three signals"* — "reportedly" is false. It was read.

Both sentences invite a reader to discount the single most consequential empirical finding in the
whole research corpus. **Fix: cite `verify-construct-mapping.md` §0 and drop "reportedly" /
"one design flagged".** Also missing, and it matters more than the R² number:

- The **R² ≈ 0.10 vs ≈ 0.25 figures are visually read off a bar chart**, and the verifier says so
  explicitly (`verify-construct-mapping.md` §8: *"Read visually from bar charts; the paper gives no
  numeric table for them. Only the ~0.10 / ~0.25 / ~0.25 magnitudes and the significance tests are
  safe to cite"*). Neither deliverable carries this caveat. Quoting "R² ≈ 0.10" without it presents
  a chart-read as a published number.
- Figure 3's weights (**Users 40.9%, Employees 38.0%, Announcements 21.1%**) *are* printed as text
  in the paper and are therefore the citable numbers. Neither deliverable uses them.
- The footnote that closes the sample-size escape route (undersampled User data still beat
  Announcement, p < 0.01) is the reason this finding cannot be waved away. Absent from both.
- The **corroborating half** is also absent: Xu et al.'s *style* result — prepositions up,
  personal pronouns down → Competence/Sophistication, with the authors naming the mechanism as
  formality — is direct independent support for shipping the CDI first. It is the strongest
  external evidence the project has for its own core decision and it appears in neither
  deliverable.

### 1.2 The "median 2.82 z" figure — **SOURCED and REPRODUCED, but with a stated-basis error**

`08-stats-and-scoring.md` §4.2 computes it. I reproduced it independently:

```
median z-swing over 117 variables = 2.824       (matches)
median z-swing over 116 variables (excl WC) = 2.816
```

`BRAND_VOICE_METRICS.md` §5.1 says *"baseline register choice moves the typical variable by a
median of 2.82 z"*. `BRAND_VOICE_DESIGN.md` §5 says the same. The number is right.

**What is unsourced is the interpretation.** The swing distribution is grotesquely long-tailed and
driven by near-zero-variance denominators — my reproduction gives `WC` 1540.12, `filler` 348.55,
`Apostro` 53.72, `Exclam` 44.09. `verify-reimplementation-fidelity.md` §3.6 explicitly warns that
"the SD-scaling metric degenerates on near-zero-variance variables" (NYT `Apostro` mean 0.00,
SD 0.04). A median over a distribution containing a 1540 and a 348 is not "the typical variable
moves 2.82 z" in any robust sense — it is a median over a set where the metric is undefined for
several members. `08` itself labels the interpretation `[INFERENCE]`. Both deliverables present it
as a measured fact with no tier tag.

The **defensible** version of this claim is already in the research and is stronger because it does
not depend on the degenerate cases: `Analytic` swings **8.14 z** (I reproduced this exactly), and
register η² for `Analytic` is **0.626** (`verify-topic-confound.md` §4.1). Cite those.

### 1.3 Receptiviti pricing and terms — **SOURCED, but the deliverable strips the sourcing**

`04-liwc-licensing-and-integration.md` lines 522, 537 and `verify-licensing.md` §6.2(f) both quote
`receptiviti.com/pricing` verbatim: *"Web API starts at $500/month (expansion frameworks); Core
frameworks $1,000 each"*, tiers 250k/1M/10M words/month, *"Every Receptiviti engagement starts
with a 3-month minimum commitment."*

`BRAND_VOICE_DESIGN.md` §2 renders all of that as: *"Sales-gated subscription with a monthly floor
and a multi-month minimum commitment."* **The verified numbers are deleted and replaced with a
vague paraphrase.** This is backwards: a design document that recommends against a purchase should
carry the price, because $1,500/month with a three-month non-refundable minimum is a decision
input Valentin can act on and "a monthly floor" is not.

The "Derivative Scoring System" characterisation *is* sourced (`verify-licensing.md` §6.2(a),
quoting §3(h) and §3(c) of the terms) and the design's summary of it is accurate.

**But the design omits the finding that partly refutes its own conclusion.** `verify-licensing.md`
§6.3 is titled *"One finding that cuts FOR the product, which I went looking to disprove"* and
establishes that **Receptiviti sells custom norming as a documented product feature**, with real
endpoints (`POST /norming/custom`, `/norming/custom/{ctx}/one`, `/two`) — and that server-side
custom norming is *compatible* with §3(h) because the norm stays inside the API. That directly
contradicts `BRAND_VOICE_DESIGN.md` §2's flat assertion that *"A brand voice tool whose core asset
is a persisted set of norms and thresholds is **structurally incompatible** with those terms."*
The verifier's own conclusion is that the incompatibility applies to *exported* thresholds, not to
the norming concept. The design has hardened a partial finding into a categorical one, in the
direction that supports the decision it had already made.

### 1.4 "24 variables have LIWC-22-vs-2015 correlations below 0.80" — **WRONG. The count is 21.**

I parsed the trailing correlation column of Table 4 directly from
`extracted/LIWC-22Manual-DevelopmentandPsychometrics.txt` (lines 1005–1131; 88 correlations
present). Variables with r < 0.80:

```
reward 0.29 · certitude 0.33 · emo_sad 0.48 · emo_anger 0.51 · Perception 0.53 · quantity 0.56
risk 0.63 · allnone 0.65 · auditory 0.65 · friend 0.67 · emo_neg 0.68 · emo_anx 0.69
illness 0.69 · power 0.71 · adj 0.74 · emo_pos 0.74 · emotion 0.75 · sexual 0.76
space 0.78 · Drives 0.79 · motion 0.79
```

**Count = 21, not 24** (and 21 also at r ≤ 0.80, since nothing sits at exactly 0.80 in the
correlation column — `emo_anx` 0.80 and `emo_sad` 0.80 in `01`'s §6.5 "immediately above the line"
list are KR-20 values from Table 2, not Table 4 correlations; that is likely the source of the
inflation).

Traced provenance: the "24" originates in `01-liwc22-internals.md` §12 risk #8 (*"24 categories
have r < 0.80 with LIWC2015"*), where it is tagged `[INFERENCE]` as the reader's own count. It was
relayed into `design-wrap.md` line 1369 and then into `BRAND_VOICE_DESIGN.md` §2 as an unqualified
fact used to support a load-bearing conclusion (*"Since 24 variables have LIWC-22-vs-2015
correlations below 0.80, the two are not interchangeable"*).

The conclusion survives — 21 is plenty, and `Tone` at 0.84 is the one that actually matters for
this product — but **an unverified sub-agent count was promoted to a fact in the final
deliverable, and it is wrong.** This is precisely the failure mode
`00-orchestrator-verified.md` §8's process note warns about, reproduced in the deliverable that
note was supposed to protect.

### 1.5 Clout norms (Movies 77.73, TAT 77.38, Congress 55.10) — **VERIFIED. Reproduced exactly.**

```
Clout: Movies 77.73  TAT 77.38  Speeches 55.10  NYT 53.90  Conversations 38.41
```

Sourced in `verify-construct-mapping.md` §2 and reproduced by me from
`norms/liwc22_norms.csv`. The vendor definition ("relative social status, confidence, or
leadership") is quoted from a fetched `liwc.app/help/liwc`. No issue with this claim.

**One omission worth fixing:** `verify-construct-mapping.md` §6 flags that the workbook and the
manual's Table 3 **disagree** on Conversations `Clout` (38.41 vs 61.01), calls it "CONFIRMED
unresolved", and says *"This is load-bearing for my §2 argument, and I flag it: my Clout ranking
uses the workbook."* `BRAND_VOICE_METRICS.md` §3.1 presents the workbook figures with no mention
that the vendor's two published sources contradict each other. The argument does survive (Movies
and TAT are absent from Table 3 entirely) but a reader who checks Table 3 will find a different
number and will not know why.

### 1.6 The "Newman-Authentic r = 0.22" figure — **SOURCED, computed by the verifier**

`verify-formulas.md` §3.1: applying Newman et al. 2003's five published standardized betas to
z-scored LIWC-22 nearest-equivalent categories reproduces official `Authentic` at Pearson **+0.225**
(Spearman +0.311) over the 15 registers. The verifier calls this "the single most important row."
`BRAND_VOICE_METRICS.md` §3.2 renders it as *"Its published coefficients reproduce official
`Authentic` at only r ≈ 0.22"* — accurate.

**Two material caveats dropped:**

1. `verify-formulas.md` §3.5 is explicit: this is a **register-mean-level test with N=15**, and
   "within-register, document-to-document agreement is untested and could be far worse." The
   deliverable presents 0.22 as if it were a document-level fidelity estimate.
2. The **inverse finding is omitted, and it is the more interesting one**: an *unweighted*
   component set from a secondary paper (`i + insight + differ − discrep − shehe`) reproduces
   `Authentic` at **r = 0.936**, and with `Relative` expanded reaches RMSE 1.52. So the honest
   summary is not "Authentic is unreconstructible" — it is "the version with published *numbers* is
   worthless (r=0.22) while the version with published *components but no numbers* is very good
   (r=0.94), which means nobody can say which is LIWC's variable." The refusal decision is
   unaffected, but the deliverable's stated *reason* for the refusal is not the reason the
   verification found.

Also unmentioned in `BRAND_VOICE_METRICS.md` §3.1: `verify-formulas.md` §1.4 **found a published
component-level Clout formula** in two peer-reviewed papers (PMC10951834, PMC11875371), traced to
Jordan, Sterling, Pennebaker & Boyd 2019 PNAS — i.e. LIWC's own authors — which reproduces official
`Clout` at **r = 0.965, RMSE 4.00**. The verifier's headline is *"the research phase was wrong in
BOTH directions"*, and the pessimistic direction is exactly what `BRAND_VOICE_METRICS.md` §3.1
still asserts (*"No published formula"*). The refusal is still right (provenance of the 7-term
expression is untraced; PNAS prose names only 5 of the 7 terms), but the stated basis is now known
to be false, and a reader who finds those two papers will conclude the deliverable did not do its
homework.

### 1.7 The "KR-20 = 0.57" example — **SOURCED**

`01-liwc22-internals.md` §7.3 row 1 and `08-stats-and-scoring.md` §6.1: `wellness` KR-20 = 0.57,
α = 0.31, 118 entries — the lowest KR-20 in LIWC-22, from manual Table 2.
`BRAND_VOICE_METRICS.md` §5.2's use of it as an illustrative contrast against 0.98 is fine.

**But the deliverable inherits a rule it cannot execute, and drops the carve-out that makes the
rule safe.** `08` §6.1/§6.3 establish that **`article` has KR-20 = 0.61** — one of the nine lowest
in the instrument — and that this is an *item-count artifact* (only 3 keywords: a/an/the), not
unreliability. `08` therefore specifies a mandatory **closed-class carve-out (tier L)**, quoting
the manual p.7: *"Several linguistic categories, such as pronouns and prepositions, constitute
established linguistic constructs and were therefore not a part of the omission process."*

`BRAND_VOICE_METRICS.md` §5.2 says only: *"Gate presentation on reliability: a category with
KR-20 = 0.57 must not be rendered with the same visual confidence as one at 0.98."* Applied
literally, **that rule down-weights `article`, which is a CDI input and therefore an input to the
tool's own primary axis.** The carve-out is not mentioned in either deliverable. This is a
specification defect that will surface on the first day of implementation.

Compounding it: `wellness` is a content category the tool has *already refused* under §3.5, and
`Clout`/`Authentic`/`Tone` have **no published KR-20 at all** (`08` §6.3 tier X). So the only
variables the reliability gate can actually act on in this design are the closed-class ones the
carve-out exempts. **As written, the rule is inoperative.**

### 1.8 Krippendorff α ≥ 0.67 and Spearman ρ ≥ 0.50 — **SOURCED, but the α threshold is misquoted**

- **Spearman ρ ≥ 0.50** is sourced and reasoned: `design-hybrid.md` §17.4 sets it with an explicit
  justification (NN/g's own perceptual gaps were 0.5–1 point on a 5-point scale at n=50; LIWC's
  judge-agreement ceiling is .15–.30; *"0.50 within channel would be better than anything
  published, and setting 0.7 would guarantee failure"*). **Neither deliverable carries that
  justification**, so 0.50 reads as arbitrary — and it is the number that gates the whole project
  via `BRAND_VOICE_DESIGN.md` §8 kill criterion 1. A reviewer will ask "why 0.50 and not 0.7?" and
  the deliverable has no answer in it.

- **Krippendorff α ≥ 0.67 is a misquotation of the source.** `08-stats-and-scoring.md` §0 item 9:
  *"human annotation with Krippendorff α ≥ .800 (≥ .667 only for tentative claims)"*, and §9's
  table gives α ≥ .80 as the gate with .667 as the *fallback for exploratory work only*.
  `design-hybrid.md` §17.4: *"gate at α ≥ .800 customary, .667 as the lowest conceivable limit for
  tentative conclusions."*

  `BRAND_VOICE_METRICS.md` §6 promotes the floor to the gate: *"Krippendorff's α ≥ 0.67 before
  ratings are usable as ground truth."* `BRAND_VOICE_DESIGN.md` §4 repeats it. **The customary
  threshold has been silently replaced by the lowest-conceivable one.** Since α gates the ground
  truth that gates the ρ ≥ 0.50 validation that gates the kill criterion, this is a loosened bolt
  at the base of the whole validation stack.

  Additional loss: `08` §9 requires the **bootstrap q-statistic** framing on α (Hayes &
  Krippendorff) — i.e. `q(α < .80) < .05`, not a point estimate clearing a bar. A point α of 0.67
  from 3 raters on 200 items has a confidence interval wide enough to include 0.45. The
  deliverables specify a point threshold with no interval, in a document whose central thesis is
  that no number ships without its interval. That is self-inconsistent (see §3.4).

### 1.9 Claims the brief did not ask about, which are also unsourced

| Claim | Where | Problem |
|---|---|---|
| *"a linear calibration on LIWC's fifteen published anchors predicts `Analytic` to within ±3 points"* | METRICS §2.1 pt 3 | Sourced (`00e`: max abs error 2.96). But `00e` §2 caveat 2 says the true transform is a **normal-curve percentile, not linear**, and "will diverge in the tails." Not carried. |
| *"separates four brand voices by 51.7 CDI points"* | DESIGN §6 Phase 0 | Sourced to `00g`. But `00g`'s own "Honest limits" — **synthetic exemplars the orchestrator wrote to be different**, no human validation, word lists are not LIWC's — are entirely absent from DESIGN. Phase 0 is presented as de-risking evidence with its disclaimer removed. |
| *"`prep` … over-counts subordinating uses of 'as'/'than'"* | `00g` only | Real known defect in the shipped prototype. Appears in neither deliverable. |
| *"PC3 of the norm matrix (13.4% of variance) is expressive punctuation … which maps onto the NN/g enthusiastic-versus-matter-of-fact dimension"* | METRICS §2.3 | PC3 % reproduced by me (13.4% exactly). The **mapping to NN/g is `00d`'s own unlabelled inference**, and `00d` design-consequence 4 explicitly says *"Recompute the factor solution on brand copy before trusting it."* METRICS presents the mapping as established and omits the instruction. |
| *"it is one of the four Nielsen Norman Group tone-of-voice dimensions"* used as evidence line 4 of 4 for the CDI | METRICS §2.1 | `07-brand-voice-theory.md` §1.1 establishes NN/g is *"a taxonomy produced by lexical clustering of English tone adjectives"* validated only by an **n=50 survey on fictional sites**, with *"no published scoring procedure and no published mapping from text features to positions on the four axes."* Presented in METRICS as one of "four independent lines of evidence" without any of that. It is a vocabulary match, not evidence. |
| *"contraction rate"* as a shipped OBSERVED metric | METRICS §2.3 | No extraction recipe anywhere, and `verify-reimplementation-fidelity.md` §3.1 shows contraction handling is exactly where tokenization policies diverge (`n't` has `is_alpha=False`, so an `is_alpha` denominator "silently deletes negation"). Specified as shipping with an undefined and known-fragile definition. |

---

## 2. CONTRADICTIONS

### 2.1 The two deliverables contradict each other on the minimum-text gate — **materially**

| | `BRAND_VOICE_METRICS.md` §4 | `BRAND_VOICE_DESIGN.md` |
|---|---|---|
| Absolute floor | **< 200 words → Nothing** | §6 Phase 1 opening test: *"a **40-word** tagline returns `Insufficient` for every feature"* |
| Punctuation tier | 200–1,000 words | not mentioned |
| Formality tier | 1,000–5,000 words | not mentioned |
| Full profile | ≥ 5,000 words **and ≥ 25 documents** | not mentioned |

The design's flagship failing test uses **40 words**, which passes trivially at *any* threshold
between 41 and infinity. **The design's only test of the metrics document's central safeguard
cannot detect a wrongly-set gate.** A test at 199/201 words would be falsifiable; 40 is not.

Worse: DESIGN §6 Phase 1's exit criterion is *"point it at one real brand's website and produce a
profile whose every number passes its gate"* — but a single brand website will not clear METRICS
§4's **≥ 25 documents** requirement unless documents are counted per-page, which is undefined
anywhere. And DESIGN §6 Phase 2's exit criterion is *"two real competitors compared"* with no word
floor, while `verify-min-text.md` §6 establishes that **between-brand comparison needs ~25,000
words per brand** and §11's hard refusal list item 4 forbids *"any between-brand comparison below
25,000 words per brand."* **Phase 2 as specified is an action the research forbids.** Neither
deliverable states the 25,000 figure at all; METRICS §4's table stops at "≥ 5,000 words".

This is the single most consequential contradiction in the pair, because the comparison
threshold is 5× the profiling threshold and comparison is the product.

### 2.2 The two deliverables contradict each other on whether `Tone` ships — **only in appearance**

METRICS §3.3 is titled *"`Tone` — refused as a named variable"* and concludes *"it is **not in
v1**"*. DESIGN §2's standing rules say *"No output field is named `analytic`, `clout`,
`authentic`, or `tone`"*, and §9 lists out-of-scope items without naming Tone.

These are reconcilable, but METRICS §3.3 is internally muddled: it refuses `Tone` on *reliability*
grounds (r = 0.84 vs LIWC2015) and then says *"A two-term `tone_pos − tone_neg` index is
publishable under our own name if wanted, but it requires affect dictionaries we do not have."*
Those are two different refusals — one epistemic, one logistical — and the second is the operative
one. Meanwhile `verify-min-text.md` §5b gives the *third* and strongest reason, which appears in
neither deliverable: **below ~1,000 words the standard error of a `tone_pos − tone_neg` index
exceeds the variable's entire dynamic range across all human registers** (between-register SD of
the difference is only 1.17 points; SE at N=300 is 1.29). If affect dictionaries ever arrive, the
deliverable as written contains no barrier to shipping Tone, because it recorded the removable
objection and not the permanent one.

### 2.3 METRICS contradicts `verify-min-text.md` on the reported variable counts — **the numbers are wrong**

This is the most serious factual error I found. `BRAND_VOICE_METRICS.md` §4 states:

> A category rate estimated from N words has binomial standard error `SE = 100·sqrt(p(1−p)/N)`,
> multiplied by a calibration factor **K = 1.26**. … Defining the signal scale as the SD of the
> fifteen published register means, and requiring noise ≤ signal/3, the cumulative count of usable
> variables is: 300 → **2**, 1,500 → **35**, 10,000 → **82**, 50,000 → **108**.

I reproduced all three variants from `norms/liwc22_norms.csv`:

```
criterion                                   300w    1500w   5000w   10000w  50000w
(A) 00c original: SE <= sig/3, NO K            2       35      66      82     108
(B) METRICS as written: K*SE <= sig/3          0       24      57      71     106
(C) verify-min-text: K*1.96*SE <= sig/3        0        1      20      36      79
```

**The table in METRICS §4 is row (A) — the pre-calibration numbers from `00c` — presented under
the K = 1.26 methodology stated in the same paragraph.** The two do not go together. `00c`'s own
superseding note says so in terms: *"Multiply the `N_req` figures above by roughly 1.6 (= 1.26²)
rather than by 7."* METRICS quotes the K and keeps the un-multiplied table.

The consequence at the product-relevant sizes is large:

- At **1,500 words METRICS claims 35 usable variables. Under its own stated criterion it is 24.
  Under `verify-min-text.md` §8's criterion (95% CI half-width ≤ ⅓ regSD, which is the one that
  produced the per-variable thresholds the design will actually implement) it is 1.**
- At **10,000 words METRICS claims 82. Its own criterion gives 71; `verify-min-text`'s gives 36.**

And the claim *"**Only `AllPunc` and `Exclam` survive on a single page**"* is false under both
calibrated criteria — at 300 words **nothing survives**. My per-variable check:

```
            p%    regSD    N(00c)    N(K,SE)   N(K,95% halfwidth)
AllPunc  20.61    8.343       212        336         1290
Exclam    1.16    1.958       269        427         1641
you       1.67    1.490       666       1057         4060
article   6.83    1.683      2022       3210        12332
```

Note `verify-min-text.md` §8(b) publishes `AllPunc` **1,290** and §8(a)/(b) publishes `Exclam`
**1,641** — I reproduce both exactly under criterion (C), confirming that (C) is the convention the
verification used and that METRICS is quoting a different, more optimistic one while citing the
verification as its source (*"empirically calibrated in `research/verify-min-text.md`"*).

**Both errors point the same way: the tool looks more capable at small corpus sizes than the
evidence supports.** Given that the entire epistemic contract of METRICS is "we are more
restrictive than the LIWC variable list, and every restriction is traceable to a verified
finding", an optimistic arithmetic error in the gate table is the worst possible defect for this
document to have.

Related: `verify-min-text.md` §11's tier table says at 200–999 words *"**Nothing** as a score"*,
whereas METRICS §4 grants "punctuation and emphasis only" from 200 words. Under criterion (C) the
cheapest variable in the instrument needs 1,290 words. **The 200-word tier in METRICS reports
nothing that clears its own gate.**

### 2.4 The deliverables contradict the verified licensing posture by *omitting the permitted path's* constraints

`BRAND_VOICE_DESIGN.md` §10 open question 2 recommends *"Revisit only if a client demands the LIWC
name, and if so ask Receptiviti two questions in writing first: which dictionary version is
served, and whether persisting derived norms is permitted."* `verify-licensing.md` §10 lists
**seven** required postures and the design carries two of them. The omissions are not cosmetic:

- **§6.2(d), the Restricted Areas warranty.** The verifier calls it *"the constraint I consider
  most under-weighted in the research phase, and it is fatal for an Adobe-scale deployment"*: the
  Receptiviti terms state the API *"is not intended to be used by or in relation to the personal
  information of persons in the State of California or in the European Union or European Economic
  Area"*, and the click-through converts that into an all-caps **representation and warranty**,
  coupled with **full indemnification** of Receptiviti (§10) and liability **capped at $50** (§11).
  Adobe is a California company. **Neither deliverable mentions California, the EU, indemnity, or
  the $50 cap.** `BRAND_VOICE_DESIGN.md` §2 closes with *"A licence purchase decision should go
  past counsel"* without telling counsel what to look at.
- **§6.2(b), the no-benchmarking-and-no-**retention** clause.** *"perform, publish, or **retain** …
  any benchmark or performance tests or analysis relating to the API, the Scores, or any other
  output"*. The verifier notes this *"constrains even an internal 'LIWC vs our open-stack
  alternative' evaluation artifact — **the kind of document this very research project is
  producing**."* That is a direct constraint on `BRAND_VOICE_METRICS.md` §6's own "Instrument
  fidelity" validation study, which is specified as *"If a licence is ever obtained: document-level
  CDI vs LIWC `Analytic` … Report the correlation, whatever it is."* **The metrics document
  specifies a study that the licensing verification says the licence forbids retaining.** Neither
  deliverable notices.
- **§7's finding on the norms workbook.** *"I searched its shared-strings table (136 strings) for
  `copyright|licen|rights|permission|cite` — zero hits. So the workbook ships with no licence
  grant. Under my brief's rule, absence of a permissive clause is a blocker: freely downloadable ≠
  licensed for commercial redistribution. **It is safe to read; it is not established as safe to
  ship.**"* `design-hybrid.md` picked this up correctly (*"Timbre never redistributes it, never
  bundles derived tables from it"*). **Both deliverables lose it and go the other way:**
  `BRAND_VOICE_METRICS.md` §8 lists `norms/liwc22_norms.csv` as a shipped artifact; DESIGN §3's
  tree puts it at `norms/anchors.py` — "the published LIWC register anchors" compiled into the
  package; DESIGN §2's "What we may freely use" table asserts the norm table is usable on the
  basis of *"Downloaded openly from `liwc.app`, no auth, no click-through, no paywall"*, which is
  the argument the verifier explicitly rejected. **The design bundles the one asset its own
  licensing verification said was safe to read but not established as safe to ship**, in a document
  whose §2 is titled "Licensing position — read this before anything else."

### 2.5 METRICS contradicts `verify-topic-confound.md` on what "measurable" means

METRICS §2.4 ships pronoun rates as OBSERVED and §2.1 ships the CDI as DESCRIBED, on the grounds
that function words are the topic-robust choice. `verify-topic-confound.md` §4.1 establishes the
opposite half of the same fact and calls it *"the crux of the whole verification"*:

> The variables with the *highest* register loading are the function words and summary variables —
> i.e. the ones stylometry says are the style signal. … `Analytic` at eta2=0.626 means **~63% of
> its variance is just which of 15 registers you sampled.**

with `you` at η² 0.588, `i` 0.563, `pronoun` 0.554, `article` 0.443, and the manual's own line
quoted: *"every corpus in Table 3 has its own unique linguistic fingerprint. This is particularly
apparent when looking at **the four summary variables and function word categories**."* The
verification's §6 control table therefore states that for the style family *"within-register
comparison is not optional for these; it is the precondition for them being valid at all"*, and
its §11-equivalent refusal list item 6 forbids **any cross-channel comparison of anything**.

**Neither deliverable contains a channel-stratification requirement.** METRICS §5.1 says compare
"within a register-matched and category-matched reference", which is close, but §4's gates are
stated per *brand corpus* with no channel dimension, DESIGN §3's `Corpus` model has no channel
field, and DESIGN §6 Phase 1's "point it at one real brand's website" pools hero copy, product
pages, blog posts and legal footers into one corpus. `verify-min-text.md` §11's design consequence
is explicit: *"The unit of analysis must be the **brand-channel corpus**"* — hyphenated, with
channel as a first-class axis. **The deliverables dropped "channel" from the unit of analysis.**
Given η² up to 0.636, this is a larger error than any of the sampling issues.

Also lost: `verify-topic-confound.md` §5's full **(a)/(b)/(c) partition of all 117 variables**
(36 style / 52 content / 29 mixed, with a stated auditable assignment rule) — the most directly
implementable artifact in the entire research corpus, and the thing DESIGN §3's `rates.py` needs
in order to know what to compute. Neither deliverable references it.

### 2.6 Internal contradiction inside METRICS §2.2 / §2.3

§2.2's table gives *"Question rate | sentence ends in `?`"*, and §2.3 ships `QMark` as a
punctuation rate. These are two different denominators (per-sentence vs per-word) for the same
orthographic mark, both shipped, neither reconciled — and `verify-topic-confound.md` §5(a) flags
`QMark` and `Exclam` as *"the weakest members"* of the style family (`QMark` η² 0.030, topicality
5.36×, within-register CV 2.09; `Exclam` topicality 6.49×, CV 1.72), i.e. they *"behave more like
content than like `Comma`"*. METRICS §2.3 instead calls punctuation the tool's strongest asset
because it is cheapest, with no mention that two of the six punctuation variables it ships are the
most document-volatile things in the style family.

---

## 3. OVERCLAIMS

### 3.1 "Every verifier returned `PARTIALLY_TRUE`" — inaccurate, and it flattens a REFUTED

`BRAND_VOICE_METRICS.md` §1 says *"**Every** verifier returned `PARTIALLY_TRUE` on the premise it
was asked to attack."* Checking the six headline verdicts:

| File | Verdict |
|---|---|
| `verify-construct-mapping.md` | PARTIALLY_TRUE |
| `verify-formulas.md` | PARTIALLY_TRUE |
| `verify-licensing.md` | PARTIALLY_TRUE |
| `verify-min-text.md` | PARTIALLY_TRUE |
| `verify-topic-confound.md` | PARTIALLY_TRUE |
| `verify-reimplementation-fidelity.md` | **REFUTED** for numerical comparability; PARTIALLY TRUE *conditionally* for rank-order — *"and the condition fails on exactly the corpus a brand-voice tool would use"* |

Five of six. And the header of METRICS says *"5 adversarial verifications"* while six exist — so
the sixth is both miscounted in the header and misdescribed in §1. `verify-reimplementation-
fidelity.md` is the one that produced the hardest single result in the corpus (*"there is no single
'LIWC number' to be comparable to"* — the vendor documents **nine mutually incompatible counting
rules** between its own API and desktop, including a ~10 SD divergence on `auxverb` from the
token-consumption question alone). Recording it as PARTIALLY_TRUE alongside the others
under-reports the strongest finding the project has.

### 3.2 Epistemic-tier tagging is **not** applied consistently — it is applied to outputs and not to the document's own claims

The three-tier contract (OBSERVED / DESCRIBED / INFERRED) is a genuinely good idea. It is applied
to §2's shipped metrics and nowhere else. Specifically:

- **Every claim in §§4–7 of METRICS is untagged**, including the ones that are inferences. §4's
  variable-count table is presented as arithmetic (it is arithmetic on a criterion the document
  states incorrectly — see §2.3). §5.1's "median 2.82 z" is `08`'s `[INFERENCE]` presented as
  measurement. §2.3's PC3→NN/g mapping is `00d`'s inference presented as a finding.
- **The tier definitions do not cover the tool's own composite.** The CDI is tagged DESCRIBED,
  which per the table requires *"a named, register-matched reference"* — but §5.1 states plainly
  that **no LIWC corpus is marketing copy**, so no register-matched reference exists yet. **By the
  document's own contract, the CDI cannot be reported at DESCRIBED tier until the Tier-2 corpus
  from DESIGN §5 exists**, which DESIGN schedules for Phase 3 — two phases *after* the CDI ships in
  Phase 1. The contract and the build order contradict each other, and the contract is the thing
  the document says has "teeth."
- **`00g`'s prototype output is exactly the violation.** It prints *"more formal than all 15
  registers"* against LIWC's registers — a DESCRIBED claim against a reference the document itself
  says is not register-matched. DESIGN §6 cites this as Phase 0 evidence without flagging it.
- The research corpus has a **richer and better-executed** convention (`[SOURCE]` / `[COMPUTED]` /
  `[INFERENCE]` / `[UNKNOWN]`, used rigorously in `08` and `verify-topic-confound.md`). The
  deliverables adopted a three-tier scheme for *outputs* and abandoned the four-tier scheme for
  *claims*. The result is that the documents are less epistemically disciplined than the notes they
  summarise.

### 3.3 "Four independent lines of evidence converge on this axis" — two of the four are not independent, and one is not evidence

METRICS §2.1 lists: (1) formula is published and open; (2) PC1 of the norm matrix; (3) reproduces
`Analytic` at r = 0.9979; (4) matches an NN/g dimension.

- **(2) and (3) are the same computation on the same 15 numbers.** PC1's negative pole *is*
  `Analytic`/`BigWords`/`prep`/`article` (`00d` Result 2), and the r = 0.9979 is CDI-vs-`Analytic`
  over those same 15 register means. They are not independent lines; they are one dataset viewed
  twice. `00d` says so: *"`Analytic` loads most heavily on the negative pole, which tells us what
  `Analytic` mostly *is* — a formality index."*
- **(3) is inflated by construction and the source says so.** `00e` §"Does not establish" item 1:
  *"With 15 points spanning nearly the entire range of the scale, r = 0.998 is close to guaranteed
  for any monotone relationship. **Document-level agreement is unmeasured and will be lower.**"*
  And `verify-formulas.md` §3.4's null test is decisive against reading r as impressive: **8.4% of
  randomly-generated signed composites of arbitrary LIWC categories clear |r| > 0.90 against
  `Analytic`.** METRICS reports the 0.9979 and not the null. (It does carry "Document-level
  agreement is **untested**", which is good.)
- **(4) is not evidence.** See §1.9 — NN/g is a lexical clustering of tone adjectives with no
  scoring procedure and no text-feature mapping. That the tool's axis shares a *name* with a
  practitioner axis is a communication advantage, not convergent validity.

The honest count is **two independent lines** (the formula is open; the axis is the dominant one in
LIWC's own register data), plus one genuine external corroboration the deliverable omits (Xu et
al.'s prepositions-up/pronouns-down → Competence/Sophistication, §1.1). Two-plus-one is still a
good case. Presenting it as four, with the two weakest members unqualified, is the kind of
overclaim the document's own §1 was written to prevent.

### 3.4 The document violates its own central rule about intervals

METRICS §5.2: *"Report an interval on every score and on every **difference**."* The document then
states, without intervals: 2.82 z; 28.5% / 13.4% variance; K = 1.26 (given as a point value
despite `verify-min-text.md` reporting p10 1.05 / p90 1.62); ρ ≥ 0.50; α ≥ 0.67; the entire §4
variable-count table; 51.7 CDI points; r = 0.9979. And DESIGN §6 Phase 4 gates the project on a
**point** ρ estimate clearing 0.50 with no confidence interval — from a study of "n ≈ 60 brands ×
8 raters" per `design-hybrid.md`, where the 95% CI on ρ ≈ 0.50 at n=60 is roughly [0.28, 0.67].
**A kill criterion stated as a point estimate on n=60 will be decided by noise**, which is the
exact failure mode the document exists to prevent.

### 3.5 "Enforced in code, not documented in prose" is an overclaim about the design's actual state

METRICS §4's title asserts enforcement. See §4.2 below: the type exists, the thresholds do not.

---

## 4. FALSIFIABILITY

### 4.1 Is the validation protocol capable of failing? **Partly. Three of five studies cannot fail as specified.**

| Study (METRICS §6) | Can it fail? | Why not |
|---|---|---|
| Convergent validity (ρ ≥ 0.50) | **Yes** — genuinely | The strongest item in the plan. Point-estimate problem per §3.4, but the study is real. |
| Known-groups | **No, as written** | Pass threshold is *"Separation beyond overlapping intervals"* with **no specification of which brands, which features, or how many must separate**. Any pair separating on any one of ~20 features passes. Contrast `verify-min-text.md` §6, which supplies the missing rigour (MDD as a multiple of regSD, per variable, per corpus size) and `08` §9, which specifies **AUC ≥ 0.80** for discriminating different-vs-similar brand pairs — a real, falsifiable target the deliverables dropped. |
| Test–retest | **No** | *"Profile stable within intervals"* — and the intervals are wide by construction at any realistic corpus size. At 1,000 words the CDI's 95% CI half-width is 5.7 points (my computation); two draws from the same brand will almost always agree "within intervals". **This test passes automatically the noisier the instrument is**, which inverts its purpose. It needs a variance-component target (e.g. ICC), not an overlap check. |
| Inter-rater (α ≥ 0.67) | **Yes**, but the bar is the wrong one | See §1.8: 0.67 is the source's floor-for-tentative-claims, not its gate. And no q-statistic / CI. |
| Instrument fidelity | **No** | *"Report the correlation, whatever it is"* — explicitly no threshold, and gated on a licence the same project concludes should not be bought. It is not a test; it is a note. |

**The null test is the best thing in the design and it is in the wrong document.** DESIGN §7
(*"Two random halves of one corpus must show no significant differences"*) and §6 Phase 2's opening
test (*"If the tool finds differences between a corpus and itself, it is a noise generator. This
single test is the most valuable one in the suite"*) — I agree, and it is genuinely falsifiable.
**It is absent from `BRAND_VOICE_METRICS.md` §6's validation protocol table**, which is the
document that claims to enumerate what must pass. It is also under-specified: with no
multiple-comparison procedure named, "no significant differences" over ~20 features at α = .05
will produce a false positive about 64% of the time, so the test as written **fails on a correct
implementation**. `08` §0 item 5 gives the fix (hierarchical BH over the LIWC category tree) and
METRICS §5.2 gestures at it (*"Correct within the category hierarchy or in the reduced factor
space"*) without choosing.

### 4.2 Is the minimum-text requirement genuinely enforced by the design? **No. It is a type without a table.**

DESIGN §3 defines `Estimate | Insufficient` and claims *"This is the mechanism that makes
`BRAND_VOICE_METRICS.md` §4 enforceable rather than aspirational."* The type discipline is sound —
a sum type genuinely does make the absent value unrepresentable. But:

1. **`Insufficient` carries `required_words: int` and nothing in either document says where that
   integer comes from.** `00c` mandatory consequence 1 is explicit: *"**Enforce a per-variable
   minimum in code** … Each variable carries its own `N_req`."* `verify-min-text.md` §8 publishes
   the per-variable table (`AllPunc` 1,290 · `BigWords` 2,490 · `i` 3,256 · `you` 4,060 · `article`
   12,332 · …). **METRICS §4 replaces that per-variable table with four coarse tiers**, and the
   tiers are computed on the wrong criterion (§2.3). So the design has a slot for the threshold and
   the metrics document supplies a wrong value for it. The gate will be built and will be set too
   low.
2. **The gate is per-feature but the tiers are per-corpus.** A corpus of 1,200 words hits METRICS
   §4's "1,000–5,000: add formality (CDI) and high-base-rate function words" — but under
   `verify-min-text.md` §8(b) *not one* high-base-rate function word clears its threshold at 1,200
   words (cheapest is `AllPunc` at 1,290). The tier grants a class of variables that individually
   fail.
3. **Nothing enforces the ≥ 25 documents requirement.** METRICS §4 calls it *"a separate
   requirement, not a formality"* and gives the correct reason (`SE(brand mean) = s_doc/√docs`).
   `Estimate` has a `documents: int` field — but it is a *record* of the count, and no rule
   anywhere converts a low count into `Insufficient`. `Insufficient` has no `required_documents`
   field at all. **The document-count gate is representable as data and not as a refusal**, which
   is exactly the failure the design says the type system prevents.
4. **`Estimate.low` / `.high` are specified as "BCa bootstrap", which requires documents to
   resample.** At the 200–1,000-word tier a corpus may be one document. BCa on n=1 is undefined,
   and `08` §5 notes bootstrap coverage is already poor at n=10 (0.755). No fallback is specified,
   so the honest tiers are the ones where the interval machinery cannot run.
5. **No refusal for cross-instrument-version comparison is typed.** DESIGN §3 says *"the comparison
   code refuses rather than silently proceeding"* — asserted in prose, with no type expressing it
   (`Fingerprint` records the version; nothing makes a mismatched pair unconstructible).

**Verdict: the *type* is real and valuable; the *enforcement* is not implemented anywhere and the
numbers it would need are wrong in the source document.** "Enforced in code, not documented in
prose" describes an intention.

### 4.3 Are the kill criteria observable? **Two of three. The third is unfalsifiable as written.**

- **KC1 (formality fails ρ ≥ 0.50):** observable, and the best-specified item in either document.
  Weakness: point estimate, n=60, no CI (§3.4).
- **KC2 (null test finds differences between a corpus and itself):** observable and cheap — but as
  noted in §4.1 it will trigger spuriously ~64% of the time without a multiple-comparison
  procedure, so as written it is a **false-kill** risk rather than a kill criterion.
- **KC3 (*"Real same-category competitors are indistinguishable on every feature at achievable
  corpus sizes"*):** **not observable.** "Achievable corpus sizes" is undefined; "every feature" is
  a universal over an unenumerated set; and per `verify-min-text.md` §6 the answer is *already
  known to be yes* below 25,000 words per brand for every variable in the instrument. So KC3 either
  fires immediately on any small-corpus test (killing the project on a fact the research already
  established) or never fires because someone increases the corpus. It needs the form: "at N words
  per brand per channel, fewer than k of the m style features separate at the pre-registered MDD."

**Missing kill criterion, and it is the one the research says matters most.** DESIGN §8's risk
table lists the Xu et al. premise risk and says *"Test this first — it is cheap. It is the premise
of the product."* **It is not in the kill-criteria list.** So the project's own stated top risk has
no stopping rule, while three lesser risks do. If brand-authored long-form copy replicates Xu et
al.'s R² ≈ 0.10, the product's premise fails — and nothing in either document says what happens
then.

---

## 5. MISSING RESEARCH

### 5.1 The vendor was never contacted — and four verified questions are blocked on it

`00-orchestrator-verified.md` §7 is unambiguous: *"**Resolve this by asking the vendor directly
before any purchase decision.** It is a question for Valentin to put to Receptiviti sales, not
something further web research can settle."* `verify-licensing.md` §9 lists **eight** items it
could not verify, of which four are answerable only by the vendor:

1. Which LIWC dictionary generation the API serves (public docs say "approximately 6,400 words"
   and a `liwc15` response key vs the manual's "over 12,000" — strong evidence for LIWC2015).
2. Whether custom norming applies to LIWC (proportional) measures or only to normed frameworks.
3. Whether any commercial licence for the desktop binary + CLI exists at any price.
4. The commercial licence text itself — **never published anywhere**, so *everything* in the
   design's §2 rests on the *API* agreement, which `verify-licensing.md` §9 item 4 warns *"may not
   be the same instrument as a dictionary licence."*

Plus: *"The contractually-binding API Documentation is at `dashboard.receptiviti.com/docs`, which
is auth-gated. The public `docs.receptiviti.com` I read is **NOT** the document the contract
incorporates. Every doc-based finding above therefore rests on non-binding material."*

**Cost of the omission:** `BRAND_VOICE_DESIGN.md` §1's headline decision — the single most
important call in the project — is justified by a licensing analysis built entirely on
non-binding public documentation, with the binding document unread and the vendor unasked. Two
emails would have resolved four of the eight open items. The design does list the vendor questions
in §10 open question 2, but as a conditional future action *if a client demands the LIWC name*,
rather than as research that should have been done before the recommendation.

### 5.2 No empirical test against real LIWC output was ever run — and a licence-free version of that test was designed and not executed

Every fidelity claim in the corpus is register-mean-level with N=15. Three separate files flag this
as the load-bearing gap: `00e` §"Does not establish" item 1; `verify-formulas.md` §3.5 (*"Treat the
RMSE figures as a **ceiling**, not an estimate"*); `verify-reimplementation-fidelity.md` §9.

`verify-reimplementation-fidelity.md` §8 specifies the settling experiment in full — 5 strata ×
100 documents, a 6th stratum of ~50 minimal pairs, Bland–Altman + Lin's CCC + rank-inversion
rate, thresholds pre-registered, and a recorded prediction so the test can falsify the verifier.
It requires a licence and is therefore out of reach. **But its final section, *"The cheap partial
test available today, with no licence"*, does not:**

> Freeze two candidate in-house tokenization policies and run the §6 protocol between **them**.
> That measures instrument *self*-consistency without ground truth and costs nothing. If two
> defensible in-house policies already disagree by >0.5 SD or invert >5% of ranks … then
> LIWC-comparability is refuted a fortiori.

**That test costs an afternoon, needs no licence, and was not run.** It is the highest
value-per-hour item left in the project, and it directly tests DESIGN §7's central claim that
frozen tokenization plus characterization tests is a sufficient answer to the instrument problem.
Neither deliverable mentions it.

### 5.3 No real brand corpus was ever examined — all testing used synthetic copy

This is the largest gap and it is acknowledged nowhere in the deliverables:

| Artifact | Corpus used |
|---|---|
| `00b` tokenization probe | 39-word sample the orchestrator wrote |
| `00f` Empath test | 5 sentences the orchestrator wrote |
| `00g` prototype | 4 exemplars (~100–125 words) the orchestrator wrote **to be maximally different** |
| `verify-reimplementation-fidelity.md` §6.2 | 40 synthetic "brands", hyphen/contraction density **anti-correlated by design** |

Every author flags it. `00g`: *"These are synthetic exemplars I wrote to be different. … Real
competitors will be far closer together than 51 CDI points. … **The next step is not more design.
It is pointing this at two real competing brands' copy.**"*
`verify-reimplementation-fidelity.md` §6.2: *"this corpus is synthetic and the sweep is
adversarial by design. It establishes that rank inversion is *possible at high rates*, not that
20% is the expected rate on a real brand corpus."*

**`BRAND_VOICE_DESIGN.md` §6 Phase 0 presents the prototype as "already done" and cites the 51.7
CDI-point separation as de-risking evidence, with the synthetic-corpus disclaimer removed.** That
is the clearest single overclaim in either document, because the number is 141% of the entire
human-register range and is therefore *prima facie* evidence that the exemplars are unrealistically
separated — the research note says so and the deliverable does not.

Consequences that go unmeasured for want of a real corpus, all flagged in the research:

- The `p` values behind every threshold in METRICS §4 come from LIWC's `Total` column, which
  contains **zero marketing copy**. `verify-min-text.md` §12: *"Every threshold here should be
  recomputed once a real marketing corpus exists. **The direction of error is unknown per
  variable.**"* Neither deliverable states that the gate table is provisional on this.
- `00d` design-consequence 4: *"**Recompute the factor solution on brand copy before trusting
  it.** … The axes of variation *within* commercial copy may differ, and that is an empirical
  question this analysis cannot settle."* METRICS §2.3 ships the PC3 interpretation anyway.
- The **negation problem**, which is domain-specific to marketing and appears in three research
  files (`01` risk #6, `verify-construct-mapping.md` §7 "MAY NOT" item 10, `verify-topic-confound.md`
  §5(c)): marketing copy is dense in negation-framed benefit claims ("no hidden fees", "never
  worry again") and LIWC has no negation-scope rule, so `tone_pos` is biased upward *on this genre
  specifically*. **Neither deliverable mentions it.** It is a first-order defect for any future
  affect feature and it also affects the CDI's `negate` term.
- **ALL-CAPS headlines.** `01` risk #17: case sensitivity is undocumented in LIWC-22
  (`verify-reimplementation-fidelity.md` confirms: `case sensitiv|lower.?case|capitaliz` → **0
  hits** in the manual) and marketing copy is full of caps. No case-folding policy in DESIGN's
  frozen-instrument spec.
- **`Dic` / out-of-dictionary rate.** `01` risk #12: brand copy is dense in proper nouns and
  product names, which **mechanically deflates every percentage**. Recommendation: report both
  %-of-total and %-of-dictionary-words, surface `Dic` prominently. Neither deliverable mentions
  it, and for a CDI computed on closed-class rates over a denominator inflated by product names,
  this is a systematic downward bias that varies by brand.

### 5.4 No competing commercial tool's actual output was inspected

`07-brand-voice-theory.md` surveys practitioner *frameworks* (NN/g, Mailchimp, Atlassian, Polaris)
and mentions commercial monitoring products, but no file records anyone signing up for a
competitor, feeding it copy, and looking at what it returns. That leaves three questions open that
no amount of literature review can close:

1. **What does the market consider an acceptable answer?** DESIGN's central bet is that refusing to
   score a tagline is a differentiator. `verify-min-text.md` §5 says plainly: *"Refusing is the
   correct behaviour and it will be commercially unpopular. **Every competitor will return a
   number.**"* That is an assertion about competitors that nobody checked.
2. **Is there prior art on the specific outputs being designed?** If a competitor already ships a
   formality index with register anchors, the design's novelty claim changes.
3. **Do competitors report intervals or refusals at all?** This is the empirical basis for the
   product positioning in DESIGN §10, and it is absent.

### 5.5 Non-English was dismissed on a reason that is right, in a document that does not carry the evidence

`BRAND_VOICE_DESIGN.md` §9 excludes non-English because *"machine translation normalises exactly
the function-word style being measured, so it is specifically wrong here."* The reasoning is
correct and it is `01-liwc22-internals.md`'s `[INFERENCE]`. What the deliverable does not carry:

- The vendor **actively recommends** the thing being rejected: *"we strongly recommend translating
  your text samples into English and then running the English LIWC on them"* — with the
  justification that *"LIWC is heavily based on the analysis of common function, emotion, and other
  everyday words which all translate with great reliability."* The design contradicts the vendor's
  published guidance and does not say so, which is a weaker position than saying so and explaining
  why the vendor is wrong for this use case (the vendor's own justification names the exact
  category MT normalises).
- The vendor's warning that a real translation *"often requires a team of full-time researchers
  working exclusively for a year or more."*
- **No LIWC-22 translation existed as of 2022-02-16** (`01` §on translations); the 14 existing
  translations target LIWC2001/2007/2015 category sets.
- **The CDI itself is language-specific in a way the design does not acknowledge.** Articles,
  prepositions and auxiliaries have radically different base rates across languages (many
  languages have no articles at all), so the axis does not merely degrade in translation — it is
  undefined for article-less languages. For an Adobe product this is a scoping question, not a
  footnote.

### 5.6 Other modalities not run

- **Nobody attempted the Jordan et al. 2019 PNAS SI Appendix.** `verify-formulas.md` §4 item 2
  names it *"the single most likely public home of the authoritative Clout component list, since it
  is by LIWC's own authors, and it is the top-priority follow-up."* Three routes returned 403/404.
  Not retried; no interlibrary/author-contact route attempted.
- **Kacewicz et al. 2014** (the `Clout` primary) — six access routes failed, no author contact
  attempted.
- **Mikros & Argiri 2007** — `verify-topic-confound.md` §7 item 1: the *only* source that directly
  claims function words correlate with topic, available only as Stamatatos's characterisation.
  *"The magnitude of the function-word/topic correlation is therefore **UNKNOWN**, which matters:
  it is the difference between 'function words are a good control' and 'function words are a leaky
  control.'"* That distinction is load-bearing for the whole product and it was left unresolved.
- **WebSearch was unavailable for the entire project.** Three separate verifiers flag it
  (`verify-construct-mapping.md` §8, `verify-formulas.md` §4 item 8,
  `verify-reimplementation-fidelity.md` §7) and each says its "I found no such study" statements
  are *"a statement about my search, not a proof of absence"* — with `verify-construct-mapping.md`
  adding the demonstration: *"as the Xu et al. find demonstrates, since a prior agent's identical
  conclusion was wrong."* **Neither deliverable discloses that the literature search ran without a
  general web search tool.** Every "no published X exists" claim in both documents — including
  METRICS §3.4's *"There is no published, validated instrument that measures brand voice from
  text"*, which justifies a whole refusal — inherits that limitation silently.
- **No `context_summary.md` and no `notes.md` exist** in the project root, contrary to
  `CLAUDE.md`'s 4-file pattern and its completion checklist. The research notes serve as `notes.md`
  in practice, but the cross-task learnings (the K=1.26 calibration, the workbook-vs-Table-3
  conflicts, the norm-workbook licensing posture, the WebSearch limitation) are not captured
  anywhere that survives this task.

---

## 6. NEXT ROUND OF WORK, IN PRIORITY ORDER

**P0 — Correct the arithmetic in `BRAND_VOICE_METRICS.md` §4 before anything else.** Half a day.
Regenerate the variable-count table from `norms/liwc22_norms.csv` under the criterion actually
stated (K = 1.26) and publish the **per-variable `N_req` table** from `verify-min-text.md` §8
rather than four coarse tiers. Decide and state which criterion governs (SE ≤ regSD/3, or 95%
half-width ≤ regSD/3) — they differ by 3.9× in N. Delete the "only `AllPunc` and `Exclam` survive
on a single page" sentence; nothing survives at 300 words. Add the between-brand comparison
threshold (~25,000 words/brand) which is currently absent from both documents and which Phase 2
violates. **Everything downstream is calibrated off this table; shipping it wrong ships a tool
that reports numbers it cannot support, which is the exact failure the document was written to
prevent.**

**P1 — Run the two licence-free empirical tests that are already fully specified.** One to two
days, no licence, no vendor, no budget.
(a) The **tokenizer self-consistency test** from `verify-reimplementation-fidelity.md` §8's final
section: freeze two defensible in-house policies, run the §6 protocol between them, and see
whether the design's frozen-instrument answer holds (>0.5 SD divergence or >5% rank inversion =
it does not).
(b) **Point the prototype at two real competing brands.** `00g` names this as the next step
explicitly. It answers the question the synthetic exemplars cannot — whether real same-category
competitors separate at all — and it is the precondition for KC3 being observable.

**P2 — Test the Xu et al. premise, and make it a kill criterion.** This is DESIGN §8's own
"test this first — it is the premise of the product", and it currently has no stopping rule. The
cheap version: assemble brand-authored long-form web copy for ~30 brands with existing public
perception data, regress on function-word features only, and compare the R² against Xu et al.'s
~0.10 for short-form brand tweets. Pre-register the threshold. **If long-form does not beat 0.10,
the product is a register detector and the project should stop** — and that sentence belongs in
DESIGN §8's kill list, not its risk table.

**P3 — Send the vendor two emails.** One hour of work, blocking four verified open questions
(`verify-licensing.md` §9 items 1–4). Ask Receptiviti in writing: (i) which LIWC dictionary
generation does the API serve; (ii) does custom norming apply to LIWC proportional measures; (iii)
may we retain an internal comparison of API output against our own instrument (§3(i) says no —
confirm, because it forbids `BRAND_VOICE_METRICS.md` §6's own fidelity study); (iv) send the
commercial licence text, which is published nowhere. Do this even though the recommendation is not
to buy — the recommendation currently rests on non-binding documentation.

**P4 — Restore the constraints the deliverables dropped.** Half a day of editing, no new research.
In priority order: **channel** as a first-class axis of the unit of analysis (`verify-min-text.md`
§11's "brand-channel corpus"; η² up to 0.636 makes this larger than any sampling issue); the
**(a)/(b)/(c) 117-variable partition** from `verify-topic-confound.md` §5, which is what `rates.py`
needs to be built; the **closed-class carve-out** on the reliability gate, without which the rule
suppresses `article` and is otherwise inoperative; the **Restricted Areas / indemnity / $50-cap**
findings and the **no-retention** clause into DESIGN §2; the **norm-workbook licensing posture**
(safe to read, not established as safe to ship — currently the design bundles it); the **negation
bias**, **`Dic` deflation** and **case-folding** gaps into the frozen-instrument spec; and the
**WebSearch-unavailable** disclosure wherever either document asserts that no published X exists.

**P5 — Fix falsifiability.** Re-specify known-groups with the AUC ≥ 0.80 target from `08` §9;
replace test–retest's interval-overlap check with a variance-component target (ICC), because as
written it passes more easily the noisier the instrument is; restore Krippendorff α to ≥ .80 with
the bootstrap q-statistic; put CIs on ρ and α before they gate anything; add the null test to
METRICS §6 and name its multiple-comparison procedure, or it will fail on a correct
implementation ~64% of the time; and re-specify KC3 in observable form ("at N words per brand per
channel, fewer than k of m features separate at the pre-registered MDD").

**P6 — Retrieve the three unobtained primary sources**, now that their value is known: Jordan et
al. 2019 PNAS SI Appendix (author contact or institutional access); Kacewicz et al. 2014; Mikros &
Argiri 2007. Only the third changes a design decision — it is the difference between "function
words are a good control" and "function words are a leaky control", which is the foundation the
whole style-only product stands on.

**P7 — Scope non-English properly** rather than excluding it in one clause. The exclusion reason is
right but incomplete: the CDI is **undefined** for article-less languages, not merely degraded, and
the vendor's published guidance recommends the opposite of what the design does. For an Adobe
product this needs a stated position, not a footnote.

**P8 — Inspect one competing commercial tool's actual output.** Cheapest way to test the design's
core positioning bet (that refusing to score short copy is a differentiator rather than a
disqualification), which is currently an untested assertion about a market nobody looked at.

---

## 7. What is genuinely good, recorded so the criticism is calibrated

The refusals (`Clout`, `Authentic`, content categories) are correct, are traceable to primary
sources, and are argued from the vendor's own data rather than from caution. The `Estimate |
Insufficient` type is the right mechanism, even though the numbers behind it are wrong. The
tokenization-as-instrument framing in METRICS §7 is a real insight that most projects in this space
never reach, and freezing the tokenizer with characterization tests is the right response. The
Empath disqualification (`00f`) is a model of cheap decisive evidence — five inputs, ten minutes,
one dependency eliminated. The null test is the best test in the plan. The decision to anchor on
formality is well-supported (by two independent lines, not four). And the research corpus
underneath is better than the deliverables that summarise it — which is the core problem: **the
synthesis lost fidelity relative to its own evidence, and every place it lost fidelity, it lost it
in the optimistic direction.**
