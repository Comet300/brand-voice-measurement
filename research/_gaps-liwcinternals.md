# Unresolved Gaps — LIWC-22 Internals

Catalogue for handing to an external researcher who has web search. **This file asks questions; it
does not answer them.**

**Scope assigned:** LIWC internals we could not confirm — dictionary mechanics, category counts,
version differences, the percentile/standardisation transform, and second-hand entry counts.

**Sources mined (read in full):**
- `research/01-liwc22-internals.md` (1,219 lines)
- `research/verify-formulas.md` (261 lines)
- `research/00-orchestrator-verified.md` (338 lines)

**Cross-checked for closure against:** `00b-empirical-tokenization-probe.md`,
`11-dictionary-gap-measured.md`, `12-dossier-reconciliation.md`, `14-web-verified-additions.md`.

**Standing constraint on every question below.** The architecture is LIWC-free by necessity. No
question here is asked in order to reproduce LIWC output, to match LIWC numerically, or to justify
buying a licence. Every question below is asked because it changes a decision about *our own*
instrument — chiefly whether the openly-published LIWC norm table
(`LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx`, 117 vars x 16 corpora, means + SDs) can be used
as a register anchor for metrics we compute with our own tokenizer.

**Answers we do not want.** Anything requiring a LIWC-22 or Receptiviti licence to observe. Anything
about the four summary variables (Analytic / Clout / Authentic / Tone) — refused as names and as
values. Anything about licence pricing or terms.

---

## TIER 1 — changes whether the register-anchor feature can ship at all

### G1. What exactly does LIWC-22 count as one "word" in its denominator?

**Unknown.** `01-liwc22-internals.md` §9.4 records verbatim: "`UNKNOWN`: tokenization rules —
hyphenated compounds, contractions (are 'don't' one token or two?), URLs, hashtags, @mentions." The
manual states only that the engine "works by counting all of the words in a target text, then
calculating the percentage of total words" (§9.7, manual p.3) and that the engine was "completely
rebuilt" for LIWC-22, so the documented LIWC2001 behaviour cannot be assumed to carry over. Also
unknown, same section: whether bare numerals (`12`, `2026`) count toward the word total or into the
`number` category — LIWC2001 had an explicit user setting for this ("Ignore them" / "List them
separately" / "Add to LIWC category"); LIWC-22's behaviour is undocumented.

**Why it matters — this is the highest-value gap in this file.** We measured the size of the effect
ourselves (`00b-empirical-tokenization-probe.md`): on 39 words of realistic brand copy, treating
`state-of-the-art` as one word vs four moves `BigWords` by **13.97 percentage points**, against a
between-register SD of 2.5–6.7 in LIWC's own norms. That is 2–5 SD from a tokenization choice alone.
The same split injects spurious `article` and `prep` tokens, which are CDI inputs. So: if LIWC's
denominator convention differs from ours, our register anchors ("more formal than New York Times
articles") are an artifact of tokenization rather than a finding, and the anchor feature should be
dropped or heavily re-caveated.

**Already tried and failed.** Manual read in full (2,095 extracted lines) — states the percentage
rule but no tokenization spec. `liwc.app/help/howitworks` fetched — describes matching but,
per our note, "Confirms wildcards/case/negation/multi-word mechanics are NOT documented publicly."
`liwc.app/help/liwc-features` attempted — HTTP 404. LIWC2001 manual consulted (documents an older
engine, explicitly superseded).

**A good answer looks like.** Either (a) a vendor page, changelog, or CLI/help output stating the
tokenization rule for hyphenated compounds, contractions and numerals; or (b) a peer-reviewed
paper that ran the same texts through LIWC-22 and a named tokenizer and reports the divergence in
word count or in a percentage variable; or (c) a documented negative confirmation that no such spec
is published anywhere, which converts our caveat from "unverified" to "vendor does not disclose."

---

### G2. The manual's Table 3 and the published norms workbook contradict each other on the Conversations column. Which is right, and is there an erratum?

**Unknown.** `01-liwc22-internals.md` §4.5 records, verbatim: "Conversations WPS: workbook 21.51 vs
Table 3's 5.77. That is a factor-of-4 discrepancy on the same corpus and cannot both be right." Also
`WC` = 586.4 (workbook) vs 613.7 (Table 3) vs 614 (Table 1). Our note's conclusion: "**I could not
determine which is correct**" and "if WPS or Conv-column norms are load-bearing in the product, this
must be resolved before shipping." The only tiebreaker we have is that the workbook is dated
2022-12-14 and the manual 2022-02-16, so the workbook *may* be a silent correction — our note
explicitly labels that "speculation."

**Why it matters.** The workbook is the single LIWC-derived asset we ship against, and it underpins
every quantitative result in the project (minimum-corpus arithmetic, effective-dimensionality PCA,
CDI validation, overdispersion calibration — per `12-dossier-reconciliation.md` §2.1). If one of the
two sources contains a data error, we need to know whether the error is confined to WPS/Conversations
or is systematic. A systematic error in the workbook would invalidate downstream numbers.

**Already tried and failed.** Both sources read at full precision (workbook parsed with openpyxl,
manual tables re-extracted with PyMuPDF span coordinates and visually verified against rendered
pages). No erratum, changelog, or version note found in either artifact.

**A good answer looks like.** A published erratum or revised manual; or a later vendor document
restating the Conversations norms; or a third-party paper quoting Conversations WPS from LIWC-22;
or a dated confirmation that the workbook has been revised since 2022-12-14. Failing all that, a
documented "no erratum exists" so we can state the inconsistency in our own docs and drop the
Conversations column.

---

### G3. What are the seven punctuation variables actually counting, and over what denominator?

**Unknown.** `01-liwc22-internals.md` §9.4: the 7 punctuation variables (`AllPunc`, `Period`,
`Comma`, `QMark`, `Exclam`, `Apostro`, `OtherP`) are "Present in output/Tables 3 & 4 but **absent
from Table 2**" — so the manual gives them no description, no entry count, and no reliability
statistics. Low-base-rate punctuation (colons, semicolons, dashes, quotation marks, parentheses) was
explicitly *dropped* in LIWC-22; our note says "presumably folded into `OtherP`, though the manual
doesn't say. `UNKNOWN`." The denominator is also undocumented: Table 3 gives Conversations
`AllPunc` = 35.81 with `Period` = 18.57, which is not a percentage of anything obvious.

**Why it matters.** Punctuation rates are in our shipped metric set, and `AllPunc` is the **first
and cheapest metric to clear our reliability gate** (336 words, per `nreq_table.md` — nothing clears
at 300). It is therefore the metric most likely to be surfaced on short assets, and the one most
worth anchoring to a published register norm. We cannot anchor it without knowing which characters
LIWC counts and against what denominator. There is also a visible corpus artifact we cannot explain:
NYT `Apostro` mean = 0.00, SD = 0.04 (§4.4), suggesting apostrophes were stripped or typographic
apostrophes went uncounted in that corpus.

**Already tried and failed.** Manual read in full; Table 2 confirmed to omit these rows entirely;
`liwc.app/help/howitworks` and `liwc.app/help/liwc` fetched; `liwc.app/help/liwc-features` 404.

**A good answer looks like.** A vendor or third-party statement of the character classes per
punctuation variable and the denominator (per-word? per-100-words? per-character?), ideally with a
worked example. Or a paper that reports LIWC punctuation variables alongside raw counts, from which
the denominator can be inferred.

---

### G4. Is the distributional *shape* of Test Kitchen category rates published anywhere — or only means and SDs?

**Unknown.** `verify-formulas.md` §1.7, verbatim: "The published companion workbook … contains
**means and SDs only — no distributions, no percentiles**." The LIWC-22 manual's own corpus "cannot
be made publicly available." Separately, `liwc.app/help/liwc` states LIWC's own standardisation is
"based on the area under a normal curve" — i.e. the vendor assumes normality — but the reference
distribution parameters are not published, and `01-liwc22-internals.md` §2.2 lists as `UNKNOWN`
"whether standardization is z-then-normal-CDF or empirical-percentile."

**Why it matters.** We hold means and SDs. If we want to present a register-relative *percentile*
("this copy sits at the 78th percentile of NYT articles for preposition rate") we must assume
normality, and LIWC's own Table 3 repeatedly shows SD > mean (Twitter `WPS` SD 100.62 vs mean 30.79;
"Others" `QMark` SD 11.32 vs mean 1.20; Twitter `polite` SD 3.74 vs mean 1.17), which is
incompatible with normality for those variables. So the decision is concrete: **do we ship
percentile anchors, or only z-scores plus a rank against named registers?** Note this question is
about the distributions of the *transparent* category rates, not about the four refused summary
variables.

**Already tried and failed.** Workbook downloaded and parsed in full (117 x 16 mean/SD pairs, no
higher moments, no quantiles). Manual read in full — no distributions. Corpus stated unavailable.

**A good answer looks like.** Any published quantile table, histogram, skewness/kurtosis figure, or
raw per-document LIWC output for a named Test Kitchen corpus (or a comparable public corpus) that
would let us test normality per variable. A negative confirmation is also useful: it settles the
design as z-scores-only.

---

## TIER 2 — changes the metric set or the strength of our published claims

### G5. Is there any published test-retest / between-document reliability for word-category or function-word rates by the same author?

**Unknown, and our note calls it the most important missing psychometric.**
`01-liwc22-internals.md` §7.2, verbatim: "the quantity that matters for a brand-voice tool is
**test-retest / split-half reliability of a category score across two comparable documents from the
same brand.** The manual reports **no such figure for any category.** `UNKNOWN` — and this is the
most important missing psychometric." LIWC publishes only internal consistency of the word set
(Cronbach's alpha and KR-20), which is a different quantity entirely.

**Why it matters.** Our N_req thresholds (336 words minimum, 654 for the CDI, ~25,000 words per
brand per channel for between-brand comparison) are derived from multinomial error propagation with
a measured overdispersion factor K = 1.26 — i.e. from arithmetic, not from observed
document-to-document variation. A published between-document reliability estimate for function-word
rates (from stylometry, authorship attribution, or the Language Style Matching literature) would
either corroborate those thresholds or force us to raise them. It is also the number we need before
setting any pass/fail threshold in the product.

**Already tried and failed.** LIWC-22 manual read in full — reports alpha and KR-20 only, computed
on the unavailable Test Kitchen corpus. LIWC2001 manual consulted — reports judge-agreement and
LIWC-vs-judge correlations, not test-retest.

**A good answer looks like.** A paper reporting the correlation (or ICC) of LIWC-style category
rates across two texts by the same author, with document lengths stated. Stylometry and authorship
work is the likeliest home. Anything that gives a reliability figure *as a function of document
length* would be ideal, since that is exactly the curve our thresholds assert.

---

### G6. Hunter & Grant (2025) report LIWC precision as low as 49.6% and recall as low as 41.7% — for *which* categories?

**Partially known: we have the abstract, not the table.** Recorded in
`12-dossier-reconciliation.md` §6.1, quoted verbatim from the abstract: "precision falls to as low
as 49.6% and recall as low as 41.7% for some categories." The same note establishes that the
dossier we were reconciling against **misattributed** these numbers to a non-existent paper
("Struthers et al., Forensic Science International: Digital Investigation") and that the real source
is Hunter & Grant. We have not seen the per-category breakdown.

**Why it matters.** This is an independent 2025 evaluation concluding that LIWC's item-level coding
is unreliable *before* any text-length effect. The per-category table would tell us which *kinds* of
category are hopeless (topic? affect? function words?). Our refusals (topic categories, affect
scores, honesty/trust) and our retentions (closed-class function words, punctuation, dependency-parse
features) are currently justified from LIWC's own reliability figures and from first principles. A
per-category precision/recall table either corroborates that split or tells us we have kept
something we should have cut. It also strengthens the standing project position that agreement with
LIWC is not a target worth optimising for.

**Already tried and failed.** Abstract retrieved and quoted; author/journal corrected via Crossref.
Full text not retrieved — recorded as "Open access (hybrid); full text at Aston Publications
Explorer."

**A good answer looks like.** The per-category precision and recall table, plus the corpus and the
gold-standard annotation procedure (what counted as a correct code), plus which LIWC version was
evaluated.

---

### G7. Does LIWC-22 match Unicode emoji at all — and do emoji count toward the word denominator?

**Unknown.** `01-liwc22-internals.md` §9.4, verbatim: "**the manual never uses the word 'emoji'
once.** Only 'emoticons.' **`UNKNOWN` whether Unicode emoji are matched at all.**" What *is*
established is that ASCII emoticons are dictionary entries (`:)` is coded as a positive-tone word,
`:(` is a listed `emo_sad` exemplar). Separately, the corpus-prep description says URLs, hashtags
and @mentions were stripped before the norms were computed, but says nothing about emoji.

**Why it matters.** Two live decisions. First, our own pipeline: our probe
(`00b-empirical-tokenization-probe.md`) found spaCy gives `🔥` `is_punct=False, pos=NOUN` while `:)`
gets `is_punct=True` — so a naive punctuation filter deletes the emoticon affect signal and keeps
the emoji as an ordinary word, inconsistently. We must specify which. Second, norm comparability:
brand social copy is emoji-dense, and if LIWC's norms were computed on text where emoji were absent
or uncounted, the norms are not a valid anchor for social copy regardless of what we choose.

**Already tried and failed.** Manual grepped for "emoji" — zero hits across 2,095 lines.
`liwc.app/help/howitworks` fetched (mentions "word stems, emoticons, and other specific verbal
constructions"; no emoji statement). Our note flags this as needing empirical test, which we cannot
run without the software.

**A good answer looks like.** A vendor statement or a paper that ran emoji-bearing text through
LIWC-22 and reports whether emoji were counted as words, matched to categories, or dropped. Even a
single worked example with word counts would settle it.

---

### G8. Does LIWC-22's `.dicx` format support conditional / context-dependent entries — and does anything in it condition on part of speech?

**Unknown.** `01-liwc22-internals.md` §9.3 and §11.2: LIWC2001's dictionary format had an explicit
conditional grammar — `(01 23)12/69` meaning "if the preceding word is category 01 or 23, assign
category 12, else 69", and `<of>20/12` meaning "if followed by 'of', assign 20, else 12". Our note:
"Whether LIWC-22's `.dicx` format retains conditional entries is `UNKNOWN` — the LIWC-22 manual
never mentions conditionals, only 'regular expressions.'" Also `UNKNOWN` per §10.1: "the `.dicx`
file format spec. Not in the manual."

**Why it matters — this one bears on a claim we are making.** Our differentiator over dictionary
methods is hand-authored **POS-aware** stance categories (`11-dictionary-gap-measured.md`: 82
entries, "each carrying an optional" POS constraint). If LIWC-22 already supports POS or contextual
conditioning in its dictionary format, then POS-awareness is not an advance over the field's leading
instrument and we should stop framing it as one. If LIWC-22 *dropped* the 2001 conditional mechanism
in favour of flat phrases and regexes, that is positive prior art for our design and a citable
observation that the field regressed on word-sense disambiguation. Either way the framing in our
deliverables changes.

**Already tried and failed.** LIWC-22 manual read in full — mentions only "numbers, punctuation,
short phrases, and even regular expressions"; never "conditional." LIWC2001 manual read for the old
grammar. `.dicx` spec not in any document we opened. We do not have the software.

**A good answer looks like.** A `.dicx` format specification (vendor doc, a published custom
dictionary in `.dicx` form, or a third-party parser's documented grammar), or a paper describing a
`.dicx` dictionary that uses conditional or POS-constrained entries. A clear "no conditionals in
`.dicx`" is equally useful.

---

### G9. `allure` is LIWC's only advertising-derived category. Is its source citation real, and has anyone validated it?

**Effectively unverified.** `01-liwc22-internals.md` §5.4 records the manual's own claim verbatim:
"Allure is a dimension derived from the world of advertising (Kannan & Tyagi, 2013) made up of words
commonly used in successful ads and persuasive communications." Our assessment: `allure` is brand
new in LIWC-22 (no LIWC2015 counterpart, so no old/new correlation and no transferable literature),
its four published exemplars are `have, like, out, know` — high-frequency function-ish words — its
base rate runs 3.58 (NYT) to 11.59 (Conversations), and "**Its one supporting citation is a 10-page
article in a minor ESP journal.**" We did not open that article; §"Cited by the manual but NOT
opened by me" lists Kannan & Tyagi (2013) explicitly.

**Why it matters.** `allure` is the only construct in the field's leading instrument that was
derived from advertising language — i.e. the only existing prior art for a persuasiveness or
promotional-register metric in a brand-voice tool. It is also, per our own risk register, "the most
tempting variable for this use case." Whether we add an analogous hand-authored category depends on
whether there is anything real behind it. If the source is a 10-page ESP-journal piece with no
wordlist and no validation, that is strong evidence the field has nothing here and we should not
attempt it. If it has been independently validated post-2022, it is a template.

**Already tried and failed.** The citation is transcribed from the manual's reference list but the
article was never opened. Our note does not record any retrieval attempt.

**A good answer looks like.** Confirmation that Kannan, R. & Tyagi, S. (2013), "Use of language in
advertisements," *English for Specific Purposes World* 37(13), 1–10 exists and what it actually
contains (a wordlist? a corpus study? an essay?). Plus any post-2022 study that uses or validates
LIWC-22's `allure` against an outcome. A "no independent validation exists" answer is a usable
finding.

---

### G10. How does LIWC-22 delimit sentences?

**Unknown.** `01-liwc22-internals.md` §3, verbatim: "`UNKNOWN`: the sentence-boundary algorithm. The
manual never states how sentences are delimited in LIWC-22." LIWC2001 *did* document it (abbreviations
like "N.Y." absorb the final period rather than ending a sentence) but LIWC-22 "completely rebuilt
the text processing engine," so that cannot be assumed to carry over.

**Why it matters.** We ship readability and sentence-structure features, all of which need a sentence
count. Our own probe measured a **2x error** on a realistic four-line headline stack (`Ships free /
Order today / No minimum / Cancel anytime`): intended 4 sentences, spaCy parser gives 2. LIWC's own
published norms show the same instability from the other side — Twitter `WPS` mean 30.79 with SD
100.62. So the question is whether LIWC's published sentence-based norms can anchor our sentence-based
metrics at all, or whether we should state that no published sentence-length norm is usable for
fragment-heavy marketing copy. Related: G2, since the Conversations WPS discrepancy is a factor of 4.

**Already tried and failed.** Manual read in full. LIWC2001 manual read (superseded engine).
`liwc.app` help pages fetched.

**A good answer looks like.** A stated sentence-segmentation rule for LIWC-22 (terminal punctuation
set? newline handling? abbreviation list?), or a paper that reports LIWC WPS alongside a named
segmenter's sentence count on the same text.

---

### G11. Category and variable counts: is 117 authoritative, where does "94 / 102" come from, and is the "over 12,000 entries" figure ever broken down or contradicted?

**Partly resolved, partly still second-hand.** What we established ourselves: 117 output variables in
the default LIWC-22 output, triple-verified (110 abbreviation-bearing rows in Table 2 + 7 punctuation
variables; the published workbook has exactly 117 rows; Tables 3 and 4 each list 117). But our note
is explicit: "**The manual never states a total anywhere. The number 117 is my count, not a quoted
figure.**" Competing figures in circulation that we have *not* traced: the external design dossier
states "LIWC 2015 classifies language into 94 categories; LIWC-22 expands to 102"
(`12-dossier-reconciliation.md` §2.3 calls this "more imprecision than error" but does not source
it); the same dossier cites a "6,549-entry equivalence-study figure" which our reconciliation
explicitly lists under "**Not verified** … its own figures, plausible, unchecked here." Dictionary
size is a bare vendor claim — "over 12,000 words, word stems, phrases, and select emoticons" — and
our only independent citation for it (Sajadi et al. 2025, arXiv:2503.05992v2) is quoting the manual,
i.e. second-hand.

**Why it matters.** Our deliverables compare our metric set against LIWC's breadth, and
`11-dictionary-gap-measured.md` builds a quantitative argument on Table 2's entry counts (10,049
entries across 34 affect/cognition categories; 136 published exemplars = 1.4%; a 72x induction
expansion). If the underlying counts are wrong or if a different authoritative count exists, that
argument and the comparison table both need correcting. Publishing a wrong count about a vendor's
product is a cheap, avoidable credibility hit.

**Already tried and failed.** Manual read in full and grepped for a stated total — none. Workbook
parsed (117 rows). Table 2 entry counts extracted programmatically from PDF spans and hand-verified
against rendered pages. Sajadi et al. read for corroboration — it restates the manual.

**A good answer looks like.** A vendor statement of the category count and dictionary size for
LIWC-22; the origin of the 94/102 figures (likely a specific paper or a marketing page); and the
source of the 6,549-entry equivalence figure, with what it was counting. Any independently derived
entry count that contradicts "over 12,000" is high value.

---

### G12. Matcher semantics: wildcard resolution and multi-word overlap

**Unknown, several ways.** From `01-liwc22-internals.md` §9.1–9.2, all verbatim `UNKNOWN` flags:
- "whether LIWC applies longest-match, and how a target word matching both a stem and a full-word
  entry is resolved"; "minimum stem length; whether asterisks may appear mid-word"
- Leading wildcards exist (`*less` is a published `lack` exemplar) but "The manual never documents
  leading-wildcard semantics"
- "maximum phrase length; whether phrase matching is greedy; whether a matched phrase consumes its
  tokens so they can't also match single-word entries (**this is the single most consequential
  undocumented behaviour for reimplementation** — it determines whether percentages can exceed
  100%)"
- "regex syntax and whether the default dictionary actually uses regexes"

**Why it matters, reframed for a LIWC-free build.** We are not reimplementing LIWC, so the
"reimplementation" framing in the note is stale. What survives is that **we are building a matcher**
for ~82 hand-authored POS-aware entries including multi-word entries, and we must decide the same
questions for ourselves: does an overlapping match double-count (making our stance rates able to
exceed 100%), and do we do longest-match or all-matches? LIWC is the obvious prior art for that
design decision, and if any convention is documented we would rather adopt-and-cite than invent.
Lower priority than G1–G4 because we can simply decide, but a documented precedent is worth having.

**Already tried and failed.** Manual read in full. `liwc.app/help/howitworks` fetched — our note
records that it "Confirms wildcards/case/negation/multi-word mechanics are NOT documented publicly."
`liwc.app/help/liwc-features` 404.

**A good answer looks like.** A documented matching algorithm (vendor doc, `.dicx` parser spec, or a
paper that reverse-engineered it), or a worked example showing whether the tokens of a matched phrase
are consumed. A confirmation that official LIWC output can or cannot exceed 100% for a parent
category would settle the consumption question empirically.

---

### G13. Has Table 4's LIWC-22 vs LIWC2015 correlation set been independently replicated?

**Unknown — we have only the vendor's own numbers, on a corpus nobody can see.**
`01-liwc22-internals.md` §6 transcribes Table 4 in full and §6.5 builds a gate from it: r < 0.80
means shared variance < 64%, therefore a published effect on the LIWC2015 variable "does not license
a claim about the LIWC-22 variable." That gate currently rests entirely on figures the vendor
computed on the Test Kitchen corpus, which "cannot be made publicly available."

**Why it matters.** That gate is how we decide which pre-2022 LIWC literature we are allowed to cite
as construct grounding for our own metrics. If independent replication on a public corpus produces
materially different correlations, the list of citations we are entitled to use changes. The
categories most at risk are the ones we are closest to touching: `adj` (r = 0.74), `quantity`
(0.56), `power` (0.71), `certitude` (0.33), `reward` (0.29).

**Already tried and failed.** Manual read in full including all four Table 4 footnotes. No
independent replication surfaced in the sources we opened. Note the standing caveat recorded in
`verify-formulas.md` §4.8: WebSearch was unavailable in this environment, so "'I found no X' is a
statement about my search, not proof of absence" — this gap in particular deserves a fresh search
with real web access.

**A good answer looks like.** Any paper that ran both dictionary generations over the same public
corpus and reports per-variable correlations. Even a partial table for a handful of categories is
useful, as is a documented absence.

---

### G14. Is there a LIWC version newer than LIWC-22, with a newer published norm table?

**Not raised in our notes — flagged here as an inference from vintage, not as a quoted gap.** Our
entire LIWC-derived asset base is dated 2022: the manual is "Last Updated: 2022-02-16" and the norms
workbook carries the internal date "2022-12-14". Today is 2026. Nothing in the three files I read
asks whether a later version, dictionary, or norm table has since been published; the question simply
was not put.

**Why it matters.** If the vendor has shipped a newer dictionary with a newer descriptive-statistics
workbook, then (a) our register anchors are one generation stale, (b) the version-difference analysis
in §6 has a third column we have not considered, and (c) any external reviewer will notice before we
do. If LIWC-22 is still current in 2026, that is worth recording as a positive finding: our norm
asset is the latest published one.

**Already tried and failed.** Nothing — this question was never asked. `liwc.app/help/psychometrics-manuals`
was fetched during earlier work and returned a document inventory for LIWC-22 / 2015 / 2007 / 2001 /
1999, i.e. nothing newer than 2022 as of that fetch, but it was fetched for a different purpose and
not read as a version check.

**A good answer looks like.** Either a named later version with its publication date and the URL of
its descriptive-statistics workbook, or a dated confirmation that LIWC-22 remains the current
dictionary generation and that the 2022-12-14 workbook is the latest published norm table.

---

## TIER 3 — would let us cite rather than assert

### G15. Is there published analysis of KR-20 vs Cronbach's alpha for dictionary categories, and of KR-20's length dependence?

**Currently our own unsourced inference.** `01-liwc22-internals.md` §7.2 makes two criticisms the
manual does not raise, both flagged `[INFERENCE]`: that "KR-20 on presence/absence is inflated by
text length" (the binary items co-vary via document length, not via the construct — offered to
explain why `Linguistic`, a 4,933-entry category, has KR-20 = 1.00 with alpha = 0.36), and that "the
manual asserts KR-20 is 'more true' without demonstrating it." The note's conclusion — "**KR-20 and
alpha bracket the truth; neither is it**" — is ours alone.

**Why it matters.** We use LIWC's KR-20 figures to justify which category *types* are reportable, and
we repeat this critique in our own documentation. Right now it is an assertion by us about a
vendor's psychometrics. A citation would let us state it as a known property; a contrary published
analysis would force us to withdraw it. It also bears on how we report reliability for our own
hand-authored categories — `11-dictionary-gap-measured.md` notes the Dictionary Workbench computes
only Cronbach's alpha, the metric LIWC's own authors call an underestimate, so we need a defensible
position on which statistic to publish.

**Already tried and failed.** Manual read in full (the full reliability argument, pp.10, is
transcribed verbatim in §7.1). Kuder & Richardson (1937) is cited by the manual but was not opened.
No methodological critique surfaced in the sources we opened.

**A good answer looks like.** A psychometrics or corpus-linguistics paper analysing internal-consistency
statistics for word-count dictionaries, ideally showing KR-20's dependence on document length or on
category size. Failing that, any paper that reports both statistics for the same dictionary at
multiple document lengths.

---

### G16. Did LIWC-22 ever publish inter-rater agreement or per-category validity for its dictionary construction?

**Unknown, and our note frames it as a transparency regression.** `01-liwc22-internals.md` §11.2:
LIWC2001 published judge-agreement percentages per category ("a low of 86% agreement for Optimism to
100% agreement for Relatives") and per-category LIWC-vs-judge correlations. LIWC-22 reports internal
consistency plus aggregate validity *ranges* only, and cross-category assignment was done by the four
authors "in randomly-assigned teams of two" (§9.5) with no agreement figure. Our note: "this is
arguably a *regression* in transparency — LIWC2001's Table 1 had per-category validity coefficients,
LIWC-22 has none." Flagged `[INFERENCE]`.

**Why it matters — this is a build decision, not just a talking point.** We hand-author our own
stance categories (~82 entries). Whether we run a formal multi-rater protocol and publish an
agreement statistic is an open design choice with real cost. LIWC-22's protocol is the obvious prior
art: if the field's leading instrument published no agreement figure for LIWC-22, then publishing
one is a genuine differentiator worth the cost; if a companion paper does publish one, we should
match its method so our figure is comparable.

**Already tried and failed.** LIWC-22 manual read in full — Steps 1–7 of dictionary development are
transcribed in §11.2; no agreement statistic appears. LIWC2001 manual read for the older protocol.

**A good answer looks like.** A LIWC-22 companion or follow-up paper reporting inter-rater agreement
for category assignment, or per-category criterion validity coefficients. Or a documented confirmation
that neither was ever published for LIWC-22 — which is itself the answer we would cite.

---

## Discarded candidates and why

21 candidate gaps were dropped. Recorded here so nobody re-opens them.

**Requires a licence to answer, or bears only on a purchase decision we have already declined (4):**
1. LIWC-22 / Receptiviti pricing, licence terms, seat counts (`01` §2.6, §10.4 — all `UNKNOWN`).
2. Whether Receptiviti's commercial API serves LIWC-22 or LIWC2015 (`00` §7 — "not established by
   public documentation"; the note itself says to resolve it with vendor sales before a purchase).
3. LIWC-22 CLI flag syntax, JSON output schema, throughput, whether a server/API mode exists
   (`01` §10.3).
4. The `.dicx` file format spec *as a file format* (`01` §10.1 — "Would need the software or vendor
   docs"). The decision-relevant sub-question survives as **G8** (conditional / POS-conditioned
   entries).

**About the four summary variables, which are refused as names and as values (10):**
5. Kacewicz et al. (2014) full text and whether it prints a Clout formula (`verify-formulas` §4.1;
   confirmed closed via OpenAlex + Semantic Scholar, 6 access routes failed).
6. Jordan et al. 2019 PNAS SI Appendix §1 / Table S2 (`verify-formulas` §4.2; three routes 403/404) —
   labelled there as the top-priority follow-up, now moot.
7. Provenance of the widely-copied 7-term Clout expression (`verify-formulas` §4.3, "unresolved").
8. Any numeric weights for Clout or Tone in any source (`verify-formulas` §4.4).
9. Any published reimplementation-vs-official summary-variable correlation (`verify-formulas` §4.5;
   ~30 Europe PMC queries + 5 GitHub code searches). Also blocked by the standing decision never to
   match LIWC numerically.
10. Document-level fidelity of any summary-variable reconstruction (`verify-formulas` §4.6).
11. The scale-range contradiction across vendor sources — 0–100 / 1–99 / 1–100 / 0–1
    (`verify-formulas` §1.6).
12. Whether Clout / Authentic / Tone are unavailable under custom dictionaries as Analytic is
    (`01` §10.1).
13. The reference mean/SD LIWC uses for the summary-variable percentile transform
    (`verify-formulas` §4.7). Distinguish from **G4**, which asks about the distributions of the
    *transparent category rates* and is kept.
14. How "Relative"/Relativity should be operationalised as an Authentic input (`verify-formulas` §3.3).

**No longer changes any decision under the current design (7):**
15. Case sensitivity of LIWC matching (`01` §9.4, `UNKNOWN`). We author our own matcher and will
    make it case-insensitive; no published answer changes that, and the norm corpora are not
    caps-heavy enough for it to threaten the anchors.
16. Table 2 vs Table 3 disagreement over whether `substances` is a child of `Physical` or of `health`
    (`01` §1.1). We ship no topic categories.
17. The manual's `cried` / `tone_pos` worked-example typo (`01` §9.5). Cosmetic.
18. Expected `Dic` (dictionary coverage) on brand copy (`01` §9.6, `[INFERENCE]`). We do not compute
    `Dic`.
19. Whether a LIWC-22-generation translation now exists (`01` §10.2 — none as of 2022-02-16).
    Multilingual is out of scope, and `14-web-verified-additions.md` §1.6 already records the
    multi-year cost finding.
20. A complete LIWC2007/2015 → LIWC-22 variable removal changelog (`01` §6.4 — the manual gives only
    four bullets). Partially closed already: `verify-formulas` §1.3 confirmed from the LIWC2015
    Development Manual that Inhibition / Inclusives / Exclusives were removed in 2015. Our §6.5
    transfer gate keys on correlations, not removals — that survives as **G13**.
21. Quantifying how the corpus-eligibility filters (Dic >= 65, >= 100 words, URL/hashtag/@ stripping)
    bias the published norms (`01` §4.4 item 7). Not answerable from public data, and we do not
    standardise against the pooled `Total` column anyway.

*Catalogued 2026-08-03.*
