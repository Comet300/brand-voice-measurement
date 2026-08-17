# Unresolved Research Gaps — Statistics and Scoring Methodology

**Compiled:** 2026-08-03
**Source files mined in full:**
- `research/08-stats-and-scoring.md` (1,986 lines)
- `research/verify-min-text.md` (605 lines)
- `research/verify-topic-confound.md` (757 lines)

**Cross-checked against** (to determine which gaps are already closed or superseded):
`09-completeness-critique.md`, `12-dossier-reconciliation.md`, `13-verified-citations.md`,
`14-web-verified-additions.md`, `nreq_table.md`, `nreq.py`, and the four root deliverables
(`BRAND_VOICE_METRICS.md`, `BRAND_VOICE_ARCHITECTURE.md`, `BRAND_VOICE_DESIGN.md`,
`BRAND_VOICE_CAPABILITIES.md`).

**Purpose:** hand to an external researcher who HAS web search. This document catalogues
questions; it does not answer them.

**Scope note.** The architecture is LIWC-free and the licence question is settled (no purchase).
Gaps that only mattered under a "match LIWC numerically" or "license LIWC" design are listed in
§B (Discarded) with the reason, so nobody re-opens them.

---

## A. LIVE GAPS

Ordered roughly by decision impact. Every "already tried" statement is transcribed from the
research notes, not reconstructed.

---

### A1. Is there a published overdispersion factor (design effect) for word-category rates in text?

**What is unknown.** `K = 1.26` is the single most load-bearing statistical constant in the
shipped design: it multiplies every standard error in `BRAND_VOICE_ARCHITECTURE.md` §5 and
generates every threshold in `nreq_table.md`. It was measured, not sourced. No published
LIWC-specific or general design effect for lexical-category rates was found.

**Provenance and its two weaknesses.**
- `verify-min-text.md` §4b derives `K = 1.26` from the LIWC-22 Yelp corpus, which is 1,000
  reviews restricted to *exactly 100 words* (manual p.38, lines 1668–1670: "we limited the 1,000
  entries to reviews that were **exactly 100 words**"). Length is held constant, so the observed
  SD is the real per-document SE. Median observed/binomial ratio over 110 variables = 1.26,
  p10 = 1.05, p90 = 1.62.
- Weakness 1 (stated in `verify-min-text.md` §12): "The Yelp calibration is **consumer review
  copy, not brand-authored copy.** It is the closest fixed-length register available but it is
  not marketing."
- Weakness 2 (`09-completeness-critique.md` §3.4): the deliverables ship `K = 1.26` as a **point
  value** despite the p10–p90 spread of 1.05–1.62, in a document whose own rule is "report an
  interval on every score."
- `08-stats-and-scoring.md` §2.3 records the failed search explicitly: "I could not find a
  published LIWC-specific design effect — `[UNKNOWN]`, and the tool should estimate it
  empirically per category from the client's own corpus."

**Already tried.** Church & Gale, "Poisson mixtures", *Natural Language Engineering*
(`https://www.cambridge.org/core/journals/natural-language-engineering/article/abs/poisson-mixtures/52E7F9429D0EC03EEC6674E071727B64`)
was reached at abstract level only; it establishes the negative-binomial-as-gamma-mixture
framework but publishes no design-effect magnitude for word-category rates. Duke STA521 lecture
notes were used as a secondary for the same framework. No search returned an empirical deff.

**What a good answer looks like.** Either (a) a published empirical design effect / variance
inflation factor for lexical or function-word category rates, with the register it was measured
on and the document lengths involved; or (b) a documented absence, which lets us state `K` as a
locally-calibrated parameter with an explicit register caveat rather than a borrowed constant.
Best case: a figure measured on commercial/persuasive prose, which would let us replace 1.26.

**Decision it changes.** Every number in `nreq_table.md` scales as `K²`. At `K = 1.05` the gate
table loosens ~44%; at `K = 1.62` it tightens ~65%. `AllPunc`'s 336-word floor — the number the
whole product's "below this we refuse" behaviour is built on — moves with it.

---

### A2. Is there any published convention for the signal-to-noise criterion behind a minimum-text-length threshold?

**What is unknown.** Our gate table uses `K · SE ≤ signal/3`, where `signal` is the SD of the 15
published register means. That criterion is *ours*. `08-stats-and-scoring.md` §2.5 says so:
"These specific numbers are mine; no source publishes them. They are defensible-by-construction,
not authoritative."

**Why it is a live decision, not a settled one.**
- `verify-min-text.md` §12: "The ⅓-regSD criterion is a **judgment call**. I used it for
  comparability with `00c`. A ½-regSD bar halves the tier medians (tier b → ~4,000; tier c →
  ~13,000); a stricter ¼ bar roughly doubles them. The *ordering* of variables is invariant to
  the choice; the absolute numbers are not."
- `09-completeness-critique.md` P0 adds a second, unresolved ambiguity: the project has not
  decided whether the criterion is `SE ≤ regSD/3` or `95% half-width ≤ regSD/3`. **"They differ
  by 3.9× in N."**
- Two other internally-inconsistent criteria are documented and reconciled but not sourced:
  `08` §2.5b sets out `GATE_DESCRIBE` (relative SE ≤ ~0.375 × deff, plus lattice
  representability) versus `GATE_COMPARE` (00c's `SE ≤ σ_between-register / 3`), and notes they
  disagree in both directions.

**Already tried.** The only external anchors found are: Receptiviti's published bare minimums
(`https://docs.receptiviti.com/overview/word-count-guidelines` — 350 for the composite
frameworks, 200 for LIWC Psychological Processes, 50–200 for linguistic dimensions), which
`08` §2.4 and `verify-min-text.md` §10 both judge to be answering a *different* question
("proportional scores remain accurate" but "offer limited interpretability"); and a
syntactic-complexity reliability study recommending "a minimum of 100 words as a conservative
threshold" (`https://www.sciencedirect.com/science/article/pii/S2772766123000459`), cited only
as evidence the question is live. A ResearchGate thread reporting reviewers advising ">= 50
words" is recorded as folk knowledge, not authority. LIWC itself publishes no numeric minimum
anywhere (confirmed on `liwc.app/help/liwc`, `/help/mem`, `/help/psychometrics-manuals`).

**What a good answer looks like.** A methods paper or standard that states, for rate-based text
measures, what precision bar justifies reporting a value — ideally in the form "relative SE ≤ x"
or "CI half-width ≤ some fraction of the construct's range" — with a rationale. Also useful: any
paper that reports minimum-length thresholds for *function-word rates specifically*, since those
are what we ship.

**Decision it changes.** Whether the product refuses at 336 words or ~1,300 words. `09` calls
correcting this table "P0 — before anything else" because "everything downstream is calibrated
off this table."

---

### A3. What is the right sampling model and minimum length for sentence-level rate features?

**What is unknown.** Six of the 23 metrics in `BRAND_VOICE_ARCHITECTURE.md` §3b carry `N_req =
n/a`: `passive_rate`, `imperative_rate`, `modal_rate`, `verbless_rate`, `words_per_sentence`,
`contraction_rate`. The architecture admits this: "Metrics marked `n/a` are sentence-level or
derived rates whose sampling behaviour is not simple binomial and which need their own
characterisation — **an explicit gap, not an oversight.**"

**Why it matters more than it looks.** These are the features that only exist *because* we went
LIWC-free (spaCy dependency parse). They are the differentiator, and they are the ones with no
gate. Their denominator is sentences, not words, and sentences cluster within documents. The only
worked example in the notes is `08` §5d / `verify-min-text.md` §5d for words-per-sentence:
`SE ≈ WPS·CV/√(#sentences)` with CV ≈ 0.6 assumed — the CV is assumed, not measured or sourced.
`verify-min-text.md` §5d also flags LIWC's own Table 3 giving Twitter WPS = 30.79 with SD 100.62,
"a nonsense figure that flags WPS as tokenization-fragile independent of sample size."

**Already tried.** Nothing external. The notes derive the binomial/multinomial machinery for
word-rate features and stop at the sentence-level boundary.

**What a good answer looks like.** Published guidance, or a worked derivation we can cite, for
the sampling distribution of a per-sentence proportion (e.g. passive-voice rate) with
within-document clustering — ideally including a reported intraclass correlation for
passive/imperative rates across sentences within a document. Failing that: any corpus study that
reports the between-document SD of passive-voice rate at a stated document length, which would
let us calibrate the same way `K` was calibrated from Yelp.

**Decision it changes.** Whether these six features can ship with a gate (and therefore an
`Estimate | Insufficient` type) or must ship ungated, which contradicts the design's central
enforcement claim.

---

### A4. Published minimum-length and window guidance for MATTR / MTLD and for readability indices

**What is unknown.** `BRAND_VOICE_METRICS.md` §2 ships MATTR with the length gate marked
"permissive" and no `N_req`; the seven readability indices are marked `n/a`. No window length for
MATTR is specified anywhere in the deliverables.

**Already tried.** The two primary sources are named but were never opened — both are closed
access per `13-verified-citations.md`:
- Covington, M. A. & McFall, J. D. (2010), "Cutting the Gordian Knot: The Moving-Average
  Type–Token Ratio (MATTR)", *Journal of Quantitative Linguistics* 17(2), 94–100,
  doi **10.1080/09296171003643098** — **closed**.
- McCarthy, P. M. & Jarvis, S. (2010), "MTLD, vocd-D, and HD-D: A validation study of
  sophisticated approaches to lexical diversity assessment", *Behavior Research Methods* 42(2),
  381–392, doi **10.3758/BRM.42.2.381** — **closed**.

The claim we currently make — "MATTR uses a moving window and works at all lengths; MTLD is
long-form only" — is not sourced to either paper's text.

**What a good answer looks like.** From Covington & McFall: the recommended window length and any
stated minimum text length. From McCarthy & Jarvis: the minimum-length finding for MTLD (the
number usually quoted in the wild is ~100 tokens, but our notes do not attest it and we must not
assert it). Also useful: any published statement of the minimum text length at which
Flesch/Flesch-Kincaid/SMOG/Gunning-Fog are stable, since we ship seven of them ungated.

**Decision it changes.** Whether MATTR genuinely fills the sub-336-word hole (the product's
biggest gap — taglines and CTAs are unanalysable) or whether it too needs a gate, in which case
the "works below the length gate" claim in `BRAND_VOICE_CAPABILITIES.md` is wrong.

---

### A5. What interval method is defensible when a brand-channel corpus has 1–5 documents?

**What is unknown.** The design specifies BCa bootstrap intervals resampling *documents*
(`ARCHITECTURE` §5, `08` §3.4). `09-completeness-critique.md` §4.2 item 4 identifies the failure:
"At the 200–1,000-word tier a corpus may be **one document**. BCa on n=1 is undefined, and `08`
§5 notes bootstrap coverage is already poor at n=10 (0.755). **No fallback is specified**, so the
honest tiers are the ones where the interval machinery cannot run."

**Supporting computed figures from `08` §3.4 and §3.3.** Normal-theory 95% CI coverage on a
70%-zero variable: 0.759 at n=10, 0.840 at n=20, 0.895 at n=40, 0.915 at n=100 (nominal .95).
Bootstrap coverage at n=10 is 0.755 — "the bootstrap does not rescue you from having 10
documents; it just stops lying about the lower bound."

**Already tried.** Hayes & Krippendorff's bootstrap guidance was obtained and read (the PDF at
`asc.upenn.edu`), which gives the resample-count advice ("little additional precision is gained
by setting the number of bootstrap samples larger than 10,000 or so") but nothing about small-n
failure. No search for small-sample alternatives is recorded.

**What a good answer looks like.** A citable recommendation for interval construction on a
proportion when the number of exchangeable units is 1–10 — e.g. whether to fall back to an exact
/ Wilson / Clopper-Pearson interval on the pooled count (treating words as the sampling unit and
inflating by `K`), and what that costs in coverage given documented between-document
heterogeneity. Also acceptable: published evidence that no defensible interval exists at n < 5,
which would justify refusing rather than widening.

**Decision it changes.** Blocks build. Every value in the 336–1,000-word tier needs an interval
by design rule ("Never render a point estimate without its CI at any N"), and right now the
method for that tier does not exist.

---

### A6. Is there a published intraclass correlation / between-document variance component for word-category rates within an author or brand?

**What is unknown.** The whole pooling arithmetic — and the ≥25-document gate — rests on
`SE(brand mean) = s_doc/√(documents)`, i.e. treating the entire published document-level SD as
clustering variance. `verify-min-text.md` §12 states the limitation flatly: "The published SDs
**cannot be decomposed into sampling vs. true between-document variance** for any variable,
because LIWC states the Test Kitchen corpus is unavailable. All of §7's pooling arithmetic
therefore treats the whole document-level SD as the clustering unit, which is conservative
(correct for the mean's SE) but **prevents estimating a true intraclass correlation.**"

**Why this is load-bearing.** `verify-min-text.md` §7 concludes "**Document count, not word
count, is the binding constraint**" and produces the design consequence in §11: "a minimum of
~5,000 words **and ~25 documents**". `BRAND_VOICE_METRICS.md` §4 adopts the ≥25 figure. But 25 is
not derived from any ICC — `09` §4.2 item 3 notes the gate "is representable as data and not as a
refusal", i.e. it is both unsourced and unenforced.

**Already tried.** LIWC's manual p.8 lines 358–359 confirms the corpus is closed: "Due to the
nature of several of the data sources, the Test Kitchen corpus is not readily available for
research." No external ICC was searched for.

**What a good answer looks like.** Any published variance-components analysis of LIWC-style or
function-word rates with author (or brand, or channel) as a random effect, reporting an ICC or a
between-vs-within variance split. That single number would let us derive the document-count gate
instead of asserting 25.

**Decision it changes.** The ≥25-document requirement, and by extension whether a brand with 5
long blog posts can be profiled at all. `verify-min-text.md` §7's worked case: "A brand with 5
long blog posts (4,500 words, K=5) has a *worse* summary-variable CI than a brand with 50 product
descriptions of the same total length."

---

### A7. Does compositional-data machinery apply to a vector of *overlapping* (non-partition) rates?

**What is unknown.** `BRAND_VOICE_METRICS.md` §5.2 asserts flatly: "Percentages are bounded,
right-skewed, zero-inflated and **compositional**. Raw means, Pearson correlation and t-tests are
inappropriate." But `08-stats-and-scoring.md` §3.5 establishes the opposite for the actual vector:
"**the LIWC vector is NOT a single closed composition, and this matters.** The sum of all 111
percentage-type `Total` means is **547.0%**, not 100%" — because one word increments many
categories (manual p.6: the word *cried* increments ten categories). Its conclusion: "**Do not
apply CLR/ALR to the whole 118-vector as if it were one composition.** The geometric mean of a set
that double-counts `cried` ten times has no interpretation."

**Why it is still live after going LIWC-free.** Our own feature vector has the same structure.
`all_punctuation_rate` contains `comma_rate` + `exclamation_rate` + `question_rate`;
`cdi` is a signed function of eight rates we also report individually; `second_person_rate` and
`first_singular_rate` are disjoint children of a pronoun total we do not report. So the vector is
partly a partition and partly a multiset of overlapping indicators. Nobody has decided what the
correct treatment is for our specific feature set. `08` §3.5's proposed fix — apply compositional
logic only to *sibling sets that are approximately closed*, and report within-parent shares
("62% of your personal pronouns are 'we'") — is tagged `[INFERENCE]`, not sourced.

**Already tried.** Framework-level sources only, none addressing overlapping rate vectors: CRAN
Compositional Data task view (`https://cran.r-project.org/view=CompositionalData`); a CLR
definition page (`search.r-project.org/CRAN/refmans/nexus/html/transform_clr.html`); a
"removes the closure effect" statement from a geoscience doc; Aitchison (1986) via lecture notes
(`https://compositionaldata.com/material/others/Lecture_notes_11.pdf`). For CLR ⇒ Aitchison
distance, `08` §7.6 cites `https://arxiv.org/abs/2607.15238` and flags it as being about
character/bigram distributions for language ID, "cited for the geometric claim only."

**What a good answer looks like.** Either published treatment of log-ratio methods for
non-closed / overlapping proportion vectors, or a statement from the CoDA literature that closure
is a precondition and log-ratios are simply invalid without it — in which case we drop the word
"compositional" from `METRICS` §5.2 and say precisely what we do instead. Also valuable: whether
the within-parent-share reformulation has any published precedent for linguistic rates.

**Decision it changes.** `changes-claims` and possibly the transform used before any multivariate
step. Right now the deliverable makes a technical claim about its own data ("compositional") that
its own research file contradicts.

---

### A8. What FDR procedure is valid when the hypotheses are *deterministically nested*?

**What is unknown.** The design's multiple-comparison rule is "Benjamini-Hochberg within each
category family, or in the reduced factor space" (`METRICS` §6, §5.2). `08` §5.2 recommends
hierarchical BH and cites Yekutieli's method — but §5.3 then identifies why the assumption fails,
and leaves the consequence unresolved:

> "Yekutieli's 'tree of **disjoint** subfamilies' is only approximately satisfied by LIWC, and
> the tool should say so rather than claim exact FDR control. **Direction of the error is
> `[UNKNOWN]` to me without simulation.**"

Three distinct dependence mechanisms are documented in `08` §5.3: subset containment
(deterministic — the parent's count *includes* the child's), multi-category membership across
branches (a DAG, not a tree), and compositional closure within sibling sets.

**Why it survives the LIWC-free redesign.** Our feature set is nested the same way, just smaller:
`all_punctuation_rate` ⊇ `{comma, exclamation, question, period, apostrophe, other}`; `cdi` is a
deterministic function of eight of the reported rates. Testing `cdi` and `article_rate` in one
family is testing the same tokens twice.

**Why the stakes are concrete.** `09` §4.1: the null test (split one brand's corpus in half and
require zero differences) is the project's flagship falsification test, and as written "with no
multiple-comparison procedure named, 'no significant differences' over ~20 features at α = .05
will produce a false positive about **64%** of the time, so the test as written **fails on a
correct implementation**." That is a kill criterion that mis-fires until this is settled.

**Already tried.** Yekutieli (2008), "Hierarchical False Discovery Rate-Controlling Methodology",
*JASA*, doi **10.1198/016214507000001373**, was read at abstract level (plus the author PDF URL
`http://www.math.tau.ac.il/~yekutiel/papers/JASA%20FDR%20trees.pdf`). Implementation located: R
package `structSSI` (`hFDR.adjust`). No source was found that addresses non-disjoint / DAG-shaped
families. Benjamini-Yekutieli was considered and rejected as too conservative (`Σ1/i ≈ 5.4` at
m=116).

**What a good answer looks like.** A paper on FDR or FWER control under logical/deterministic
nesting of hypotheses (some literature calls this "logically related hypotheses" or "hypotheses
with known implications"), or a simulation study reporting whether hierarchical BH is
conservative or anti-conservative when subfamilies overlap. Direction matters: conservative we
can live with; anti-conservative invalidates the null test.

**Decision it changes.** Blocks build — the null test is the first thing the design says to run
and it currently has no valid correction procedure.

---

### A9. Is the "median 2.82 z" baseline-sensitivity figure defensible, and is there a published study of reference-corpus sensitivity?

**What is unknown.** Two separate things.

*(a) Our own number is fragile.* `08` §4.2 computes "Median swing across all 116 variables =
2.82 z" and calls it "**the strongest quantitative statement in this whole document**". Both
deliverables promote it (`METRICS` §5.1, `ARCHITECTURE` §6). `09-completeness-critique.md` §1.2
reproduced it exactly (2.824 over 117, 2.816 over 116) **and then attacked the interpretation**:

> "The swing distribution is grotesquely long-tailed and driven by near-zero-variance
> denominators — my reproduction gives `WC` 1540.12, `filler` 348.55, `Apostro` 53.72, `Exclam`
> 44.09. ... A median over a distribution containing a 1540 and a 348 is not 'the typical variable
> moves 2.82 z' in any robust sense — it is a median over a set **where the metric is undefined
> for several members.** `08` itself labels the interpretation `[INFERENCE]`. Both deliverables
> present it as a measured fact with no tier tag."

`verify-reimplementation-fidelity.md` §3.6 is cited there for the underlying defect: "the
SD-scaling metric degenerates on near-zero-variance variables" (NYT `Apostro` mean 0.00, SD 0.04).

*(b) No external evidence either way.* No published study of how much reference-corpus choice
moves standardized text-analysis scores was found or searched for.

**Already tried.** Only internal reproduction and internal criticism. `09` proposes the
defensible substitutes we already own: `Analytic`-equivalent swing of **8.14 z** (reproduced
exactly) and register η² = **0.626** for the same construct (`verify-topic-confound.md` §4.1).

**What a good answer looks like.** Either (a) a published robust statistic or convention for
summarising baseline/norming sensitivity across many variables that does not degenerate when the
reference SD approaches zero; or (b) any published empirical study of norm-corpus sensitivity for
psycholinguistic or readability measures, giving a magnitude we can cite instead of our own
median. A documented absence is also useful — it tells us to lead with the 8.14 z / η² 0.626 pair
and demote 2.82.

**Decision it changes.** `changes-claims`. 2.82 z is quoted on the methodology page, in the
refusal list ("refuse to silently substitute the `Total` column — that is a median 2.82-z error"),
and in three design documents. If it is not robust, the headline number for the most important
design decision in the product is wrong in public.

---

### A10. Does any register/genre corpus publish per-document distributions or percentiles, rather than only means and SDs?

**What is unknown.** Whether distribution-free placement against any published reference is
possible at all. `08` §4.3 Option B: "the published xlsx gives only means and SDs, **not
distributions or percentiles** ... So empirical percentiles against the Test Kitchen corpus are
**not computable from public data**" — and the corpus itself is closed. `08` §11 item 6 repeats it
as an open item.

This forced two consequences we currently live with: the design uses `(x − mean)/SD`-style
placement against register anchors (`ARCHITECTURE` §6 Tier 1) while `08` §3.3 simultaneously
forbids converting z to a percentile via Φ(z) for skewed variables — so the anchors can say
"further from the mean than NYT" but cannot say "90th percentile", and the tool's most legible
output form is unavailable.

**Already tried.** The LIWC-22 Descriptive Statistics workbook was downloaded and parsed (60,349
bytes, 119 rows × 33 cols); it contains exactly `Mean` and `Std. Deviation` per register. LIWC's
psychometrics/manuals index page was fetched and confirms no other statistical artifact.

**What a good answer looks like.** Any openly published corpus of per-document
function-word/punctuation rates (deciles, quantiles, or the raw per-document table) for a named
register — the register does not have to be marketing copy to be useful, since even one register
with real quantiles lets us test how badly the normal approximation fails. Candidates worth
checking: replication packages / OSF deposits attached to published text-analysis papers; the
Pavlick & Tetreault formality corpus (already CC-BY, see A18); GOV.UK content under OGL v3.0
(already named in `ARCHITECTURE` §6 Tier 2 as our preferred reference corpus source).

**Decision it changes.** Whether the tool can express placement as a percentile at all, which is
the difference between a legible output and an uninterpretable z.

---

### A11. What is the LIWC-22 "Applications" register actually composed of?

**What is unknown.** `08` §4.3 Option A: "The closest [registers] are Tweets/Facebook (for
social) and **Applications (which is `[UNKNOWN]` in content** — the manual's Appendix A would
specify; **I did not read it closely enough to state what 'Applications' contains, and I will not
guess.**)" Repeated as open item 5 in `08` §11: "It is the register that most often appears as the
extreme end in my §4.2 swing table, so its content matters."

`verify-topic-confound.md` §3.3 does record the manual's Table 1 one-line description —
Applications = "Technical college admissions essays" — and confirms none of the 15 registers is
marketing copy. So the *label* is known; what is unknown is whether Appendix A's fuller
description makes it usable as an anchor for professional/persuasive prose, which is the register
class our tool actually scores.

**Why it matters.** We ship the norm table as Tier-1 register anchors and the product's output
language is literally "more formal than New York Times articles." `Applications` is the pole at
the extreme end of the largest swings (`swear` +18.18 z, `QMark` +15.37, `Conversation` +14.44,
`you` +8.50, `Analytic` −3.26 in `08` §4.2) and it has the highest `health` (4.62) and `work`
(6.37) rates in the instrument. If it is closer to our register than the other 14, it is our best
available anchor; if it is a narrow single-institution essay set, it is a misleading one.

**Already tried.** The manual was read at pp.3–17 plus Appendix A *fragments* (lines 1544, 1559,
1668–1670). Appendix A was not read through.

**What a good answer looks like.** The Appendix A passage describing the Applications corpus:
source institution, sampling frame, dates, document length distribution, and whether the essays
are persuasive/self-promotional (which would make them the nearest register to marketing copy in
the whole table). This is a read-the-PDF task, not a search task — the manual is at
`extracted/LIWC-22Manual-DevelopmentandPsychometrics.txt`.

**Decision it changes.** Which register anchor the tool defaults to for professional web copy,
and whether any anchor is defensible before the Tier-2 corpus exists.

---

### A12. How is the norm workbook's `Total` column actually computed? Two variables do not reconcile.

**What is unknown.** `verify-topic-confound.md` §10 records two discrepancies it could not
resolve, against itself:

1. "**`polite`: mean-of-corpus-means = 0.386, but the `Total` column says 0.47** — a 22%
   discrepancy that rounding cannot explain. Either the `Total` column is computed on a different
   (e.g. word-weighted rather than text-weighted) basis, or one of the two is an error.
   **Unresolved.**"
2. "**`WC`: mean-of-corpus-means = 2068.6, `Total` column = 2128.35.** But the manual's own Table
   1 gives 'Overall mean 2070 (2466)'. **My computed 2068.6 matches the manual's 2070; the
   workbook's `Total` column of 2128.35 matches neither.** The workbook's `Total` column is
   therefore **not a simple average across the 15 corpora and its construction is undocumented.**"

It also notes this "compounds the already-recorded Table 3-vs-workbook conflict on the
Conversations corpus (`01-liwc22-internals.md`: WPS 21.51 vs 5.77)", and
`09-completeness-critique.md` §1.5 records a third: the workbook and manual Table 3 disagree on
Conversations `Clout` (38.41 vs 61.01), flagged "CONFIRMED unresolved."

**Why it survives the LIWC-free redesign.** We do not ship `polite` (content category, refused) or
`Clout` (refused). But every register anchor, every `signal` SD in `nreq_table.md`, and every
z-placement is computed from this workbook, and `nreq.py` reads `Total_mean` for the base rate `p`
of all 111 variables. If `Total` is word-weighted while the corpus columns are text-weighted, then
`p` and `signal` are on inconsistent bases throughout the gate table.

**Already tried.** Internal arithmetic only: recomputing topicality against mean-of-corpus-means
instead of `Total` moved `food` 6.07→6.06 and `politic` 6.38→6.35 (so headline results survive),
but `polite` would move 2.50→~3.0. The workbook's own documentation is a single cell (A1 = "LIWC-22
Descriptive Stats (2022-12-14)").

**What a good answer looks like.** Any published statement — manual, help page, errata, or a paper
by Boyd/Ashokkumar/Seraj/Pennebaker — of how the `Total` column is constructed (pooled over all
15,000 texts? word-weighted? a 16th corpus?). Second best: a third-party paper that reproduces the
`Total` column from the per-corpus columns and states the basis.

**Decision it changes.** Whether `nreq_table.md`'s `p` values are on the same basis as its
`signal` values. If not, every threshold shifts and the fix is mechanical but must be made before
the gate ships.

---

### A13. Mikros & Argiri (2007): how large is the function-word/topic correlation?

**What is unknown.** The magnitude of the leak in the single control our whole architecture rests
on. `verify-topic-confound.md` §7 item 1, verbatim:

> "**Mikros & Argiri (2007), 'Investigating Topic Influence in Authorship Attribution'** — the one
> source that directly claims function words correlate with topic. OpenAlex has the record (2007)
> but `oa_url: None`; the only listed location is a dead CiteSeerX `viewdoc/summary` URL; the CEUR
> path I tried returned 404/non-PDF. **I have this claim only as Stamatatos's (2017)
> characterisation of it**, quoted verbatim in §2.2. The magnitude of the function-word/topic
> correlation is therefore **UNKNOWN**, which matters: **it is the difference between 'function
> words are a good control' and 'function words are a leaky control.'**"

`09-completeness-critique.md` §5.6 escalates it: "That distinction is **load-bearing for the whole
product** and it was left unresolved."

**What we have instead.** Stamatatos (2017), "Authorship Attribution Using Text Distortion",
EACL pp.1138–1149, `https://aclanthology.org/E17-1107.pdf` — read in full, quoted verbatim:
"Function words (i.e., prepositions, articles, etc.) and lexical richness features are **not
immune to topic shifts** (Mikros and Argiri, 2007)" and "**Mikros and Argiri (2007) demonstrated
that function word features actually correlate with topic.**" That is a characterisation, not a
number.

**What we do have quantitatively (and it points the other way).** Sapkota et al. (2014), COLING
pp.1228–1237, `https://aclanthology.org/C14-1116.pdf`, CC BY 4.0, read in full: under topic shift,
stop-word features lose the least of four feature families (+16.14% to +86.06% relative
same-topic advantage, vs up to +348.99% for content bag-of-words); Guardian corpus-level, lexical
63.98 IT → 21.46 SCT (66% collapse) vs stop-words 45.01 → 31.66 (30% collapse). And Altakrori et
al. (2021), Findings of EMNLP pp.4242–4256, `https://aclanthology.org/2021.findings-emnlp.359.pdf`:
word n-grams have 29.6% cross-group error vs 10.0% for masked+POS+stylometric. So the *ordering*
is well sourced; only the absolute leakiness of function words is not.

**What a good answer looks like.** The Mikros & Argiri (2007) paper itself (any venue, any
repository, author copy, or a later paper that reports its correlation magnitudes). Specifically:
the reported correlation between function-word frequencies and topic, and the feature set and
corpus it was measured on. Failing that: any other study reporting a *magnitude* for
function-word/topic association.

**Decision it changes.** `changes-claims`, and possibly the whole style/content partition. Our
architecture ships only function-word, punctuation and grammatical features precisely on the
premise that they are the topic-robust family. If the leak is large, the cross-genre holdout test
in `METRICS` §6 stops being a nice-to-have and becomes the gate; if it is small, we can state the
topic-robustness claim confidently instead of hedging.

---

### A14. Is there any published *within-register* variance decomposition of function-word rates into brand/author versus residual?

**What is unknown.** Whether a brand effect is detectable at all once register is held fixed.
`verify-topic-confound.md` §7 item 4:

> "**Any published variance decomposition of LIWC into topic vs style components.** I searched and
> found none. My eta2/topicality/CV figures are **my own computation from LIWC's published norms,
> not a replication of anyone's result.** They rest on group means and SDs only — I do **not** have
> the underlying texts ... so I cannot compute a true two-way (register × topic) decomposition.
> **The 15 corpora are a register design, not a topic design.**"

And §8, against its own conclusion: "**eta2 is inflated by the corpus selection.** LIWC picked 15
maximally distinct registers. Two brands' Instagram captions are far more similar than
NYT-vs-Conversations, so **0.264 is an upper bound on register's share in a realistic
within-channel brand comparison**, not the number to quote for that case."

**Why it matters.** `BRAND_VOICE_METRICS.md` §4 quotes η² up to 0.636 as justification for
channel being a first-class axis, and `verify-min-text.md` §6 derives the ~25,000-words-per-brand
comparison floor by expressing minimum detectable difference as a multiple of the
**between-register** SD. If the real within-register between-brand spread is much smaller than the
between-register spread (which it almost certainly is), the comparison floor is *understated* —
possibly badly.

**Already tried.** Search reported as finding nothing; the notes explicitly label this "a
statement about my search, not a proof of absence", and `09` §5.6 records that the entire project
ran **without a general web-search tool**.

**What a good answer looks like.** A study that reports between-author (or between-organisation,
or between-publication) variance in function-word rates *within a single register* — e.g.
multiple newspapers' style compared within news, or multiple authors within one genre — with a
variance component or an SD. Even one such SD lets us replace the between-register `signal` in
`nreq.py` with a realistic one and recompute the entire gate table on the right scale.

**Decision it changes.** `changes-metric-set` and possibly `blocks-build`: `nreq.py` line
`sig = st.stdev(means)` uses the between-register SD as the signal scale. Substituting a realistic
within-register SD would raise every `N_req`, and could push the product's minimum corpus from
~336 words to a figure no client can supply — which is exactly the kill-criterion territory
`09` §4.3 says KC3 fails to specify.

---

### A15. Does the Burrows-Delta / Koppel-Argamon literature contain a topic-versus-style result we can cite?

**What is unknown.** `verify-topic-confound.md` §2.5 and §7 items 2–3:

> "**UNVERIFIED:** I did **not** obtain Burrows (2002) itself, and I did **not** find any statement
> in the Delta literature I opened that addresses topic vs style. **Do not cite Delta as evidence
> of topic-robustness.**"
> "**Koppel, Schler & Argamon (2009)** 'Computational methods in authorship attribution' and
> Argamon's stylistic-feature work — not opened. Attribution of any claim to 'Koppel & Argamon'
> beyond §2.1 would be unsourced."

**Already tried.** Evert, Proisl, Jannidis, Reger, Pielström, Schöch & Vitt (2017),
"Understanding and explaining Delta measures for authorship attribution", *Digital Scholarship in
the Humanities* 32(suppl_2):ii4–ii16, doi **10.1093/llc/fqx023** — title/venue/DOI confirmed via
the Crossref API; **Crossref stores no abstract**; publisher page fetched but full text is
access-controlled. Only the public abstract was usable, from which we took: Delta decomposes into
"feature selection, feature scaling, and distance measures", the feature set is "the most frequent
words", and the signal is "the profile of deviation across the most frequent words rather than in
the extent of the deviation." Stamatatos (2009) *JASIST* survey abstract retrieved via OpenAlex
(doi 10.1002/asi.21001) — "the abstract contains no topic-confound statement; I did not open the
full text."

Note our notes do not record Burrows (2002)'s exact title or DOI, so the researcher will need to
identify it; do not assume ours.

**What a good answer looks like.** Either a passage in Evert et al. (2017) full text, Burrows
(2002), or Koppel/Schler/Argamon (2009) that addresses topic sensitivity of most-frequent-word
methods — or a clear statement that this literature does not address it, which lets us stop
listing these as pending.

**Decision it changes.** `changes-claims` — whether we may cite the authorship-attribution
mainstream as evidence for topic-robustness, or must rely solely on Sapkota/Altakrori/Koppel-2007.
Lower priority than A13 because the quantitative work is already sourced.

---

### A16. Is Krippendorff α ≥ .800 the right gate, and is α even the right coefficient for our design?

**What is unknown.** Two things: whether our threshold is faithfully sourced, and whether the
coefficient is appropriate.

*Sourcing.* `08` §9.2: "`[SOURCE]` Krippendorff's thresholds, **as reported in multiple secondary
sources** citing Krippendorff (2004) *Content Analysis*, **p.241** ... `[UNKNOWN]` **I did not
read Krippendorff (2004) itself; these are secondary restatements**, consistently worded across
three independent pages." The three pages are `statisticshowto.com/krippendorffs-alpha/` and
`handwiki.org/wiki/Krippendorff's_alpha` (a third is implied but not separately named). Recorded
under "Sources attempted and NOT obtained": "**Krippendorff (2004), *Content Analysis*, p.241** —
book, not fetched."

*Appropriateness.* Our raters produce continuous/ordinal Likert ratings of brand-voice attributes,
not nominal codes. `08` §9.2 pairs α with ICC and cites Koo & Li (2016), PMC4913118 (read, open),
for the ICC bands and the model choice ("2-way random-effects model", "mean of k raters", grade
the CI not the estimate). But the two thresholds it then states — "ICC(2,k) lower bound of 95% CI
≥ .75" and "ICC(2,1) expect .3–.6" — are `[INFERENCE]`, and `BRAND_VOICE_METRICS.md` §6 ships only
the α ≥ 0.80 gate with **no** ICC requirement and **no** CI/q-statistic, despite `08` §9.2
recommending exactly that ("do not report a point α; report the bootstrap CI and q at α_min = .80
and .667, and require q(.667) < .05 to proceed at all"). Hayes & Krippendorff's q-statistic
framing *was* obtained and read from the ASC Penn PDF.

**What a good answer looks like.** (a) The verbatim Krippendorff (2004) p.241 passage, so the
.800/.667 cutoffs are primary rather than triple-secondary; (b) whether the .800 cutoff was stated
for nominal content-analysis coding or is intended to generalise to interval/ordinal α; (c) any
modern reporting standard for inter-rater reliability in text-annotation validation studies that
would tell us whether α, ICC, or generalizability-theory coefficients is the right primary — and
whether a point estimate is ever acceptable as a gate.

**Decision it changes.** `changes-claims` and gates the validation study. `09` §4.1 already flags
that the project's α floor was at one point set at 0.67 — "Krippendorff's floor for *tentative*
conclusions, not for a validation gate ... treating it as the gate would loosen a bolt at the base
of the whole validation stack." We need the primary before we defend either number to a client.

---

### A17. What are the published design norms for validating a text-derived measure against human ratings?

**What is unknown.** Every number in the validation plan is our own judgment. `08` §9.1 opens:
"`[INFERENCE]` **throughout except where cited.**" The unsourced targets include: ≥300 assets
spanning ≥15 brands × ≥3 channels crossed not nested; ≥5 raters per asset for the Likert task;
separate expert and naive panels; blinding verified by testing brand identifiability at ≤ chance
+ 10pp; convergent ρ ≥ .25 minimum / ≥ .40 good / ≥ .75 "suspicious — investigate for leakage";
known-groups AUC ≥ 0.80 with a 0.70 floor and a ≤10% false-separation rate; split-half ρ ≥ .80 for
tier-A metrics; human test-retest ICC ≥ .70 after ≥2 weeks. `08` §8.3 adds "≥ 1,000 documents
spanning ≥ 30 brands and ≥ 3 channels ... ≥ 300 documents for a CFA" and labels them "engineering
targets I am proposing, not sourced values."

**And the shipped version has a live statistical defect.** `09` §3.4: `BRAND_VOICE_DESIGN.md`
Phase 4 "gates the project on a **point** ρ estimate clearing 0.50 with no confidence interval —
from a study of 'n ≈ 60 brands × 8 raters' ..., where the 95% CI on ρ ≈ 0.50 at n=60 is roughly
[0.28, 0.67]. **A kill criterion stated as a point estimate on n=60 will be decided by noise**,
which is the exact failure mode the document exists to prevent." `BRAND_VOICE_METRICS.md` §6 has
since added "95% CI excluding 0.30" for the own-panel study but not for the Pavlick study or the
known-groups `d > 0.8`.

**Already tried.** Nothing external for study design. The one genuinely-sourced calibration anchor
we have is LIWC's own manual p.14: correlations with self-reports "typically range from .05 to
.40, averaging around ~.15 to ~.20", judge ratings ".15 to .30" — independently corroborated by
Ponizovskiy et al. (2020), doi **10.1002/per.2294** (`14-web-verified-additions.md` §1.4), which
reports "small to moderate (rs = .1–.4) but consistent correlations" for a purpose-built
dictionary built on 525,901,609 words.

**What a good answer looks like.** A reporting standard or methods paper for validating an
automated text measure against human judgment — sample size and rater-count guidance, whether to
gate on a point estimate or a CI bound, and how to power a Spearman correlation gate. Candidate
vocabularies to search: measurement-validation reporting standards in psychometrics
(COSMIN-adjacent), NLP evaluation-methodology papers on human-correlation reporting, and any
published power analysis for a rank-correlation threshold.

**Decision it changes.** `blocks-build` for the validation phase, and it is the difference between
a kill criterion that works and one decided by sampling noise on n≈60.

---

### A18. Pavlick & Tetreault (2016): per-genre inter-rater σ and the length-decay curve

**What is unknown.** Two numbers that bound our flagship validation study, quoted in the project
from an external dossier and never checked.
`12-dossier-reconciliation.md` §6 lists "**Pavlick's per-genre σ values**" under "**Not verified
from the dossier** (its own figures, plausible, unchecked here)", while §3.5 relies on them: "Its
published σ values (0.86–1.4) are a human noise floor. **This is a better validation asset than
the panel study our METRICS §6 specifies, and it is available today.**"

**Why it is decision-critical.** `BRAND_VOICE_METRICS.md` §6 makes this the primary convergent
validity study — "Correlate the CDI against Pavlick & Tetreault (2016) sentence-level human
formality ratings (mean of 5 judges, −3..+3, four genres, CC BY 4.0; mirrored as
`osyvokon/pavlick-formality-scores`)", pass threshold Spearman ρ ≥ 0.50 — and a second study
("Length-decay curve") on the same corpus. If the human noise floor is σ ≈ 1.4 on a 7-point range
with 5 judges, the attenuation ceiling may put ρ = 0.50 out of reach, in which case our own gate
fails a correct implementation.

Note the corpus is **sentence-level**, while our own arithmetic says nothing is measurable below
~336 words. `09` §4.1-adjacent reasoning applies: the length-decay study is designed to find where
the metric breaks, but if every sentence is below the gate the correlation is being computed on
values the tool itself refuses to report. That tension is unresolved in the deliverables.

**Already tried.** The citation is fully verified — Pavlick, E. & Tetreault, J. (2016), "An
Empirical Analysis of Formality in Online Communication", *TACL* 4, 61–74, doi
**10.1162/tacl_a_00083**, **open access, diamond, CC-BY** (`13-verified-citations.md` item 21).
Nobody opened the paper to extract the σ values or the rater agreement.

**What a good answer looks like.** From the paper: per-genre inter-annotator agreement (σ, or
correlation between judges, or whatever they report), the number of judges per sentence, sentence
length distribution per genre, and any reported reliability of the mean-of-5 score. Then the
derived quantity we actually need: the attenuation ceiling on Spearman ρ implied by that human
reliability. This is an open-access read, not a search — the paper is CC-BY.

**Decision it changes.** Whether ρ ≥ 0.50 is an achievable gate or an impossible one, and whether
sentence-level validation is admissible given our own length gate.

---

### A19. What is the right reliability criterion for rate-based features and for hand-authored POS-aware categories?

**What is unknown.** We have no reliability number for anything we ship, and no criterion for
producing one.

The sources agree that classical internal consistency is the wrong tool here. `08` §3.1 quotes
Tausczik & Pennebaker (2010) p.28–29: "Word categories are unlike questionnaire items. Words are
rarely normally distributed, they generally have low base rates, and **standard measures of
reliability are not always appropriate**"; and the LIWC-22 manual p.11: "the traditional
Cronbach's α method ... tends to **sorely underestimate** reliability in language categories."
The clean demonstration is `article`: three functionally identical words, intercorrelations
.09–.13, Cronbach α = **.14**, KR-20 = **.61** — and it is a CDI input. `08` §6.1 concludes: "the
reliability rule **must have a carve-out for closed-class function-word categories**, or it will
suppress the tool's best variables", and `BRAND_VOICE_METRICS.md` §5.2 adopts exactly that carve-out
("Closed-class rate variables are exempt: their reliability is definitional, not psychometric").

**But the carve-out leaves two holes.**
1. The tier boundaries (.90/.80/.70) in `08` §6.3 are explicitly "`[INFERENCE]` mine, chosen to
   align with the conventional psychometric bands and with the ICC bands in Koo & Li 2016", and
   are deliberately *stricter* than the manual would require. Unsourced.
2. **We ship hand-authored POS-aware stance categories.** These are neither closed-class (so the
   carve-out does not cover them) nor LIWC categories (so no published KR-20 exists). There is no
   criterion anywhere in the project for what reliability figure they must clear, or how to compute
   one. `METRICS` §5.2 says "Apply the gate only to hand-built content categories — which v1 does
   not ship anyway", which defers the question rather than answering it.

**Already tried.** Koo & Li (2016), PMC4913118, was fetched and read (open access) for the ICC
bands (<0.5 poor / 0.5–0.75 moderate / 0.75–0.9 good / >0.90 excellent) and the grade-the-CI rule.
LIWC's KR-20 table was transcribed from the manual. No search for a reliability framework
appropriate to rate-based measures is recorded.

**What a good answer looks like.** A published framework for the reliability of frequency/rate-based
text measures that does not assume item exchangeability — generalizability theory applied to text
features, split-half-over-documents conventions, or a dictionary-validation methodology paper that
states what reliability evidence a new hand-built category must carry. Concretely checkable: what
reliability statistic and what threshold do recently published purpose-built dictionaries report?
Ponizovskiy et al. (2020), doi 10.1002/per.2294 (open access, already located) is a worked example
we own and have not mined for this.

**Decision it changes.** `changes-metric-set`. Our stance categories are a differentiator, and
right now they would ship with no reliability evidence and no stated criterion — the exact failure
`08` §9 predicts ("26 of 43 papers did not conduct a formal evaluation, relying instead on its
established reputation").

---

### A20. Language Style Matching: the primary formula, the canonical category list, and a calibration distribution

**What is unknown.** Three things about a metric that `08` §7.5 calls "**the highest ratio of
defensibility to effort available**" for v1 and that our deliverables neither adopt nor refuse.

1. **Primary source not obtained.** `08` §7.4 / §11 item 3: "`[UNKNOWN]` I could not retrieve
   **Ireland & Pennebaker (2010)** itself — ResearchGate returned **403**, no open-access copy
   found, and targeted searches for the verbatim original equation returned **zero results**." Our
   formula comes from a secondary that prints it algebraically: Brinberg & Ram (2021), *Journal of
   Communication*, **PMC8315721**, their Equation 1 —
   `LSM = (1/K)·Σ[1 − (|π₁ₖ − π₂ₖ| / (π₁ₖ + π₂ₖ + 0.0001))]`. The 0.0001 constant *is*
   independently corroborated by LIWC's own help page (`liwc.app/help/lsm`, which publishes the
   equation only as an image), so the algebra is probably right — but the primary is unread.
2. **The category list is not standardised**, and LIWC's own page concedes "there are many ways
   that LSM can be calculated." Documented disagreement: Brinberg & Ram list **nine** (articles,
   auxiliary verbs, conjunctions, high-frequency adverbs, impersonal pronouns, negations, personal
   pronouns, prepositions, quantifiers); Borelli et al. (2019), PMC6764769, list a different nine
   (substituting indefinite pronouns and "prepositions and relative pronouns"); Markowitz (2025),
   *Scientific Reports*, PMC11730353, lists **eight** (quantifiers dropped).
3. **No calibration distribution.** Borelli et al. observed LSM in the range **.84–.91**;
   Markowitz's worked example gives **0.555**. `08` §7.5: "Presenting LSM as a raw 0–1 percentage
   will make every brand look 85–90% on-voice, which is useless for discrimination. It must be
   **percentile-calibrated against a reference distribution of LSM values** ... Without calibration
   a 'voice match score of 88%' is meaningless."

**Already tried.** PMC search for "language style matching" (183 results) was used to locate the
three secondaries above; all three were fetched. Gonzales, Hancock & Pennebaker (2010) — credited
by Borelli et al. as the algorithm's source — was **not fetched**. Ireland & Pennebaker (2010):
403 and zero search hits.

**What a good answer looks like.** The Ireland & Pennebaker (2010) equation and category list as
printed in the original; Gonzales, Hancock & Pennebaker (2010) likewise; and any published
distribution of LSM values (mean and SD, or a histogram) for a stated population, which is what
calibration needs. Also useful: whether anyone has published LSM computed on organisational or
brand text rather than dyads.

**Decision it changes.** `changes-metric-set`. LSM is computable entirely from closed-class rates
we already extract, so it is LIWC-free-legal and nearly free to build — but it is a single
composite similarity score, which brushes against the design's "never a single number" rule, and
without a calibration distribution it is not presentable. A decision needs all three answers.

---

### A21. Sample size for factor analysis / dimension reduction: the two numeric recommendations we declined to invent

**What is unknown.** `08` §8.3, verbatim: "MacCallum, Widaman, Zhang & Hong (1999), 'Sample size
in factor analysis', *Psychological Methods* 4(1), 84–99 ... The key finding, per the search
snippets I could read: it is 'a fundamental misconception' that the minimum sample size, or minimum
ratio to number of variables, 'is invariant across studies'; adequacy depends on **communality
level** ... **`[UNKNOWN]` — I could not retrieve the paper's specific numeric recommendations.**
The full-text PDF at `expsylab.psych.uoa.gr` **refused the connection (ECONNREFUSED)**. **I will
not invent the numbers, which are commonly mis-cited.**"

Second unresolved item, `08` §8.1: Pennebaker & King (1999), *JPSP* 77(6), 1296–1312, the
four-factor precedent (Immediacy, Making Distinctions, The Social Past, Rationalization) —
"`[UNKNOWN]` **the N of that factor analysis**; the snippets I could reach report only the
reliability-study samples (15 inpatients, 35 students, 40 abstracts) and reference a separate
confirmatory sample of unstated size. I did not obtain the full text." Confirmed via two
secondaries (`bohrium.com`, `academia.edu/812399`) only.

Also `[UNKNOWN]`: "LIWC communalities in a marketing corpus."

**Why it is still live at all.** `BRAND_VOICE_METRICS.md` §5.2 offers "in the reduced factor space"
as one of two permitted multiple-comparison corrections, and `ARCHITECTURE` §7 repeats it. So a
factor solution is a live option in the shipped design even though no EFA is scheduled. `08` §8.1
condition 4 argues for skipping EFA entirely in v1 in favour of a priori composites — that is the
cheaper path and it does not need MacCallum. `00d`'s participation ratio of 6.75 is also flagged
as between-register, not within-register, so it cannot substitute.

**What a good answer looks like.** MacCallum et al. (1999)'s actual numeric guidance (the
communality × overdetermination × N table), and the N of Pennebaker & King's confirmatory sample.
Both are single-paper reads.

**Decision it changes.** `nice-to-have` for v1 (the a priori-composite path avoids it), but it
becomes `blocks-build` the moment anyone tries to correct in "the reduced factor space", because
we would be fitting a factor solution with no sample-size justification.

---

### A22. Hunter & Grant (2025): which categories fail, and does the finding reach closed-class features?

**What is unknown.** Whether the strongest independent critique of dictionary methods applies to
what we ship. `12-dossier-reconciliation.md` §6.1 quotes the abstract verbatim: "**precision falls
to as low as 49.6% and recall as low as 41.7%** for some categories" — but "for some categories"
is doing all the work and we do not know which. `13-verified-citations.md` §8.2 is explicit:
"I have **not** checked whether its reported precision/recall figures match the numbers quoted in
our notes. **Someone must open the PDF and verify the numbers before this substitution is
accepted.**"

Context on why this citation needed rescuing: our notes had inherited it from an external dossier
as "Struthers et al. 2025, *Forensic Science International: Digital Investigation*", which does not
exist — six Crossref/OpenAlex searches returned nothing, including a journal-scoped ISSN query
(2666-2817) with `total-results: 0`. The real paper is Hunter, M. & Grant, T. (2025), "Is LIWC
reliable, efficient, and effective for the analysis of large online datasets in forensic and
security contexts?", *Applied Corpus Linguistics* 5(1):100118, doi
**10.1016/j.acorp.2025.100118**, open access hybrid CC-BY-NC. `08`'s source list separately records
attempting `sciencedirect.com/science/article/pii/S2666799125000012` and receiving **HTTP 403**.

**What a good answer looks like.** From the full text: which LIWC categories were audited, their
individual precision and recall, the corpus and register, and — the load-bearing question —
whether any **closed-class / function-word** category was in the audit and how it performed. If
the failures are confined to open-class psychological categories, the finding supports our
architecture. If closed-class categories also fail, it undercuts the CDI's inputs.

**Decision it changes.** `changes-claims`. `12` currently uses this paper as evidence that
"agreement with LIWC is not a target worth optimising for" — which suits us — but if it also shows
closed-class extraction is unreliable, that is a finding *against* our own feature set and we need
to know.

---

### A23. Is there a published error rate for negation-scope failure in dictionary methods on marketing/persuasive copy?

**What is unknown.** A domain-specific defect rate that appears in three of our research files and
in none of the deliverables. `09-completeness-critique.md` §5.3 flags the omission: "**the negation
problem**, which is domain-specific to marketing and appears in three research files (`01` risk #6,
`verify-construct-mapping.md` §7 item 10, `verify-topic-confound.md` §5(c)): marketing copy is
dense in negation-framed benefit claims ('no hidden fees', 'never worry again') and LIWC has no
negation-scope rule ... **Neither deliverable mentions it.** It is a first-order defect for any
future affect feature and **it also affects the CDI's `negate` term.**"

`verify-topic-confound.md` §5(c) records the mechanism from the manual's own Table 2 footnote:
"there are only about 8 primary negation words (e.g., wasn't, isn't) which are parts of 247
different entries (e.g., 'wasn't happy')" — brute phrase enumeration, no scope rule. `08` §9.6
sources the failure mode itself (the SLR's "'This is not good' contains positive emotion" example;
Tausczik & Pennebaker on "mad about him") and then states the gap: "the validation plan should
include a manual error audit on a sample of high-`emo_pos` and high-`emo_neg` assets to quantify
miscoding rate in *this* register. **That number is `[UNKNOWN]` and nobody has published it for
marketing copy.**"

The nearest published quantification is out of domain: the SLR (arXiv **2503.05992v2**, lines
1446–1448) reports "some older versions of LIWC can only capture around 66% of the words in
software engineering text."

**Already tried.** Searched implicitly; recorded as not found, with the standing caveat that all
"not found" statements in this project were made **without a general web-search tool** (`09` §5.6).

**What a good answer looks like.** Any published measurement of negation-scope error rate for
lexicon-based text analysis on advertising, marketing, product or persuasive copy — or on any
register — with the rate and the method. Also useful: whether any published lexicon method
implements a negation-scope rule and reports the improvement, since we have a dependency parse
available and could implement one cheaply.

**Decision it changes.** `changes-metric-set`. Two concrete effects: (a) whether our hand-authored
stance categories need a negation-scope rule before they ship, and (b) whether the CDI's `negate`
term is being counted correctly on marketing copy, which touches the one metric we ship in Phase 1.

---

## B. DISCARDED CANDIDATES (15)

Every one of these appears as an `[UNKNOWN]`, "could not verify", 403, or "Unresolved" in the three
assigned files. All are dead under the current design. Listed so nobody re-opens them.

**Closed by the "no LIWC licence" decision (5):**
1. Receptiviti's "ideal" (as opposed to bare-minimum) word counts — `08` §2.4 confirmed on a second
   fetch that no ideal column exists. We do not use their thresholds as ours (A2 keeps the general
   version of the question).
2. Which LIWC dictionary generation the Receptiviti API serves (`liwc15` response key vs the
   manual's "over 12,000" words).
3. Whether Receptiviti custom norming applies to LIWC proportional measures or only to normed
   frameworks.
4. The commercial licence text, published nowhere; and the auth-gated
   `dashboard.receptiviti.com/docs` being the contractually binding document rather than the public
   docs we read.
5. Receptiviti pricing verification ($1,000/month per framework, ~$18k/yr floor — listed as
   unverified in `12` §6). Legal/licensing scope, and moot.

**Closed by "never match LIWC numerically" (4):**
6. The instrument-fidelity study (document-level CDI vs LIWC `Analytic` on ≥200 texts) — requires a
   licence the project decided not to buy, and `12` §4.2 additionally argues the terms forbid
   exactly that use.
7. The 21-vs-24 count of LIWC-22-vs-LIWC-2015 correlations below 0.80 (`09` §1.4 corrected it to 21)
   — cross-version comparability only matters if we are tracking LIWC.
8. `08` §6.3's KR-20 tier system applied to LIWC's 102 published categories, and the attenuation
   ceilings `√(.80·KR-20)` derived from them. We ship none of those categories. The *general*
   reliability question survives as A19.
9. `verify-reimplementation-fidelity.md`'s nine mutually incompatible LIWC counting rules — an
   argument for going LIWC-free, now settled, not an open question.

**Closed by the four-summary-variables refusal (4):**
10. LIWC's undisclosed minimum word count for the four summary variables (help page says "very
    short texts", publishes no number).
11. The formulas / weights for Analytic, Clout, Authentic, Tone (manual p.8: "the only
    non-transparent dimensions").
12. That no confidence interval can be constructed for `Clout` or `Authentic` at any N
    (`verify-min-text.md` §5c) — a permanent refusal we already made, not a gap.
13. Jordan, Sterling, Pennebaker & Boyd (2019) *PNAS* SI Appendix as the likely home of the
    authoritative `Clout` component list (three routes returned 403/404), and Kacewicz et al. (2014)
    as the `Clout` primary (six access routes failed). Both exist only to reconstruct refused
    variables.

**Closed because the design changed (2):**
14. `08` §7.3's "`[UNKNOWN]` I could not find any published guidance specific to *LIWC* feature
    spaces" for Mahalanobis distance, and the `n ≥ 10p` rule derived from simulation. The design
    ships **per-feature comparison only** — `METRICS` §5.2: "Never rank brands on a single
    composite. Comparisons are per-feature." No distance metric, no covariance estimation, so the
    sample-size trap does not arise. (Retained in A21 only insofar as covariance estimability
    bounds any future factor solution.)
15. The `polite` norm discrepancy *as a `polite` question* — `verify-topic-confound.md` §10 says
    "Do not ship a `polite` norm without resolving this", but `polite` is a content category and is
    refused. The underlying `Total`-column-construction problem it exposed is **not** dropped; it is
    A12, because it affects every anchor and every base rate in `nreq_table.md`.

---

## C. Standing caveat the external researcher should know

Every "I searched and found none" in this project's notes was produced **without a general
web-search tool**. Three separate verifiers say so explicitly, and `08`'s own source list closes
with it: "**WebSearch tool** — not available in this environment ... All web research was done via
WebFetch, including through the DuckDuckGo HTML endpoint, which returned zero results for several
quoted-string queries and is a materially weaker search path than a real search tool. **Some
`[UNKNOWN]`s above are likely artifacts of this limitation rather than genuine gaps in the
literature.**"

The project has one recorded instance of this producing a false negative: an agent concluded the
Xu et al. (2016) brand-personality paper "could not be found" after three descriptive OpenAlex
searches, when it had already been downloaded and read in full elsewhere in the project
(`14-web-verified-additions.md` §2). Treat A13, A14, A17, A19 and A23 — all of which rest on "I
found no such study" — as unsearched rather than as documented absences.
