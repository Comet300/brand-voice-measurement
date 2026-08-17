# Syntactic Complexity as an Addition to the Instrument — Research Findings

Research date: 2026-08-05. Researcher: sub-agent `expand-syntax`.
Constraint set: LIWC-free, licence-clean, deterministic, no LLM in scoring path, must add an
INDEPENDENT dimension (effective dimensionality of the LIWC variable set is only ~6.75).

**Method note:** every computability, redundancy, fragility and minimum-length claim below was
measured empirically with spaCy 3.8.14 / `en_core_web_sm` 3.8.0 on this machine, not assumed.
Probe scripts are described inline; corpora used were the project's own `extracted/*.txt`
(4 papers, ~120k words of academic prose) plus hand-written register-contrast samples.
Findings are tagged **[MEASURED]**, **[SOURCE-STATES]**, or **[INFERENCE]**.

---

## 0. Executive summary — what survived

The headline result is negative for the most-cited candidate and positive for an unglamorous one.

| Rank | Candidate | Verdict | One-line reason |
|---|---|---|---|
| 1 | **Prepositional attachment split** (noun- vs verb-attached `prep`) | **ship-after-validation** | Decomposes a variable we ALREADY ship into two components that correlate **r = −0.34** with each other. Not a new number: a correction to an existing one. |
| 2 | **Noun-phrase modifier load** (pre/post per noun) | **ship-after-validation** | Biber's register-functional case; r(MLS) = −0.48/−0.48, i.e. *anti*-correlated with sentence length. |
| 3 | **Dependency-locality profile** (`P(dd<=2)`, not MDD) | **promising-needs-work** | The only dependency-distance statistic that is robust to segmentation failure (−8.2% vs MDD's +110%). |
| 4 | Clause-type inventory (`relcl`/`advcl`/`ccomp`/`xcomp`/`acl`) | **promising-needs-work** | Cheap and label-exact, but Biber shows these run *higher* in conversation; and they need ~1,500+ words. |
| 5 | Nominalisation suffix density | **reject** (as specified) / promising with a vetted list | Naive suffix rule had a **100% false-positive rate** on my trap set. |
| 6 | **MDD (mean dependency distance)** | **reject** | Fragile *and* non-discriminating: +110% drift from stripped periods, 1.3% register separation. |
| 7 | **L2SCA's 14 measures** | **reject** | Licence-blocked (all implementations GPL; Stanford Parser GPL + commercial licence) AND the T-unit denominator collapses on 44% of brand copy. |
| 8 | Tree depth / branching factor | **reject** | r(MLS) = +0.62 for depth; a sentence-length proxy. |

**The single most valuable insight:** the biggest win here is not a new feature at all. It is that
our *existing* `prep` rate (N_req 4,732) is an average over two anti-correlated sub-populations,
and splitting it is nearly free.

---

## 1. DEPENDENCY DISTANCE

### 1.1 The exact formulae — verified against primary sources

**Liu (2008)**, *Journal of Cognitive Science* 9(2):159–191, doi:10.17791/jcs.2008.9.2.159.
Licence per OpenAlex location record: **cc-by-nc** — NonCommercial, therefore we may READ and
CITE it but must not embed its text/tables in a commercial product. The *formula* is not
copyrightable; the paper's prose and tables are. **[SOURCE-STATES]** abstract, verified verbatim
via OpenAlex `abstract_inverted_index`:

> "there is a threshold of less than 3 words in average dependency distance and grammar plays an
> important role in constraining distance"

Also **[SOURCE-STATES]**: hypothesis (1) is that "the human language parser prefers linear orders
that minimize the average dependency distance"; 20 corpora with dependency annotation were used.

The canonical MDD formula, verified verbatim from an independent **CC-BY** source
(Liang, Fang, Lv & Liu 2017, *Frontiers in Psychology* 8:2132, doi:10.3389/fpsyg.2017.02132,
which attributes the method to Liu et al. 2009) — I extracted the PDF text locally:

```
                          1     n-1
MDD(the sentence)  =    -----   SUM  |DD_i|          ... Formula (1)
                         n-1    i=1

                          1     n-s
MDD(the sample)    =    -----   SUM  |DD_i|          ... Formula (2)
                         n-s    i=1
```

Definitions, quoted **[SOURCE-STATES]**:
- "n" = number of words in the sentence; `DD_i` = DD of the i-th syntactic link.
- Signed DD is `a - b` where `W_a` is governor and `W_b` dependent: positive = governor follows
  dependent. "But in measuring DD, the relevant measure is the absolute value of DD."
- Root handling: "there is generally one word in a sentence, the root verb, without a governor.
  The DD of this word is therefore defined as zero."
- For Formula (2): "n is the total number of words in the sample, s is the total number of
  sentences in the sample."
- Worked example given: *The girl ate an apple* → DDs `1 1 0 1 2` → MDD = 5/4 = **1.25**.

Note the two formulae differ in denominator only (`n-1` per sentence vs `n-s` pooled). Formula (2)
is a **token-weighted pooled mean**, NOT the mean of per-sentence means. textdescriptives computes
the mean-of-means instead (see §1.4) — these are different estimators and will not agree.

**Futrell, Mahowald & Gibson (2015)**, *PNAS* 112(33):10336–10341, doi:10.1073/pnas.1502134112.
Verified via Crossref (authors/volume/pages confirmed). **Crossref returns `license: null`** —
no open licence asserted. PMC (PMC4547262) states articles are "provided here courtesy of National
Academy of Sciences" with no CC notice. **So: cite, do not redistribute.** Two corrections exist
(PNAS 112(39):E5443 and 112(46):E6407) — cite the corrected record.

Extracted **[SOURCE-STATES]** from the PMC full text:
- Arc measure: "the length of a single dependency arc as the number of words between a head and a
  dependent, including the dependent".
- Sentence measure: "we calculate the overall dependency length by summing the lengths of all
  dependency arcs" — i.e. **summed, not averaged** (this is `D`, not `MDD`).
- Exclusions, important for us: "We do not count any nodes representing punctuation or root nodes,
  nor arcs between them"; non-singly-rooted sentences are dropped.
- Scaling: their mixed model uses **squared** sentence length; "a model using squared sentence
  length provides a better fit to the data for 33 of 37 languages". No power-law exponent fitted.
- No numeric mean dependency length for English appears in the running text (values are only
  inside figures). **English MDD from Futrell: UNKNOWN.**

### 1.2 The normalization trap — the decisive methodological finding

**Ferrer-i-Cancho & Liu (2014)**, "The risks of mixing dependency lengths from sequences of
different length", *Glottotheory* 5(2):143–155, doi:10.1515/glot-2014-0014. I downloaded and
text-extracted the author copy from UPCommons. **Licence: all rights reserved** (UPCommons states
open access for consultation, reproduction prohibited without authorisation) — cite only.

**[SOURCE-STATES]**, and this is the single most important formula for us. Under the null
hypothesis that dependency vertices are placed at random in a sequence of length `n`:

```
E[<d> | n] = E[d | n] = (n + 1) / 3           (random linear arrangement)
E[d]       = ( E[n] + 1 ) / 3                 (their Eq. 8, pooled over sentence lengths)
E[D]       = ( E[n^2] - 1 ) / 3               (their Eq. 11)
<d>_max    = n / 2
```

**[SOURCE-STATES]** the consequence, verbatim from the extracted text:

> "Eq. 8 indicates that the mean dependency length is a perfect function of the mean sentence
> length under the null hypothesis."

And: "the empirical distribution of dependency lengths of sentences of the same length differs
from that of sentences of varying length"; a between-corpus gap "does not exclude that neither A
nor B is optimizing dependency lengths within sentences." They also state that real sentences
scale **sublinearly** in `n` whereas the random baseline scales linearly.

**[INFERENCE] — the disqualifying implication for us.** Under the null, MDD is a *deterministic
affine function of mean sentence length*. We already ship the **full sentence-length
distribution**. So raw MDD is, to first order, a restatement of a variable we already have, and
any brand-to-brand MDD difference is confounded with sentence-length differences. This is exactly
the Heylighen–Dewaele F-score situation that got that feature rejected (r = 0.984 with our CDI).

**The only defensible use of MDD is therefore a normalized residual**, e.g.
`MDD_excess = MDD_observed / ((E[n]+1)/3)`, or better a per-sentence-length-stratified comparison
as Ferrer-i-Cancho & Liu recommend. That is more machinery than the signal justifies (see §1.3).

### 1.3 [MEASURED] MDD is both fragile and non-discriminating

Probe: 38 × 1,500-word windows of academic prose, plus hand-written register contrasts, plus a
"periods stripped" condition that simulates the documented marketing-copy segmentation failure
(`THE_TOOL.md` §5 mechanic 1: a five-block hero section reads as 1 sentence instead of 5).

**Redundancy with sentence length (38 chunks, 1,500 words each):**

| feature | r(mean sent len) | r(CDI proxy) |
|---|---|---|
| **MDD** | **+0.666** | −0.234 |
| **tree depth** | **+0.620** | −0.218 |
| noun-attached prep | −0.587 | **+0.717** |
| compound (noun-noun) | −0.379 | +0.617 |
| xcomp | +0.274 | −0.341 |
| relcl | +0.217 | −0.343 |
| right-branch ratio | −0.205 | +0.355 |
| acl | +0.188 | −0.006 |
| advcl | +0.176 | −0.381 |
| **ccomp** | +0.152 | **−0.760** |
| prop_adjacent | −0.126 | +0.018 |
| nominalisation | −0.085 | +0.152 |
| amod | +0.061 | −0.193 |

MDD and tree depth are the two most sentence-length-dependent measures in the set — consistent
with Eq. 8 above. `ccomp` at r = −0.76 with the CDI proxy is close to our 0.8 disqualification
line.

**Fragility to segmentation failure** (same 108-word clean brand-style passage, periods removed):

| measure | intact | periods stripped | drift |
|---|---|---|---|
| MDD | 1.865 | 3.921 | **+110.2%** |
| median DD | 1.000 | 2.000 | **+100.0%** |
| p90 DD | 4.000 | 7.000 | +75.0% |
| right-branch ratio | 0.438 | 0.515 | +17.5% |
| prop_adjacent (dd = 1) | 0.562 | 0.495 | −11.9% |
| **P(dd <= 2)** | **0.798** | **0.733** | **−8.2%** |

An 18-sentence passage collapsed to 4 sentences and MDD **doubled**. In the noisy PDF chunk the
un-capped MDD read **16.09**; capping sentences at 40 words brought it to 3.13. So MDD is
effectively a segmentation-quality metric on our input class.

**Register discrimination** (informational vs involved hand-written samples, matched topic):

| measure | informational | involved | rel. diff |
|---|---|---|---|
| **MDD** | 2.179 | 2.207 | **1.3%** |
| prop_adjacent | 0.500 | 0.517 | 3.3% |
| P(dd<=2) | 0.732 | 0.759 | 3.5% |
| right-branch ratio | 0.518 | 0.586 | 11.7% |
| median DD | 1.500 | 1.000 | 33.3% |
| p90 DD | 4.000 | 5.000 | 20.0% |

**Answer to the brief's question "Is MDD stable enough to discriminate registers?" — No, not as
we would use it.** It separated these two deliberately-contrasted registers by 1.3% while moving
110% under a segmentation perturbation we know occurs in our input. Signal-to-artefact is
inverted. **REJECT raw MDD.**

**[MEASURED] Minimum length for MDD** (bootstrap, 400 resamples, relative SE of the estimate):
5 sents 17.4% | 10 sents 11.2% | 20 sents 8.7% | 40 sents 6.2% | 80 sents 3.9% | 160 sents 2.3%.
At 18.9 words/sentence that is ~377 words for 8.7%. MDD is *precise* early — it is just measuring
the wrong thing.

### 1.4 Published cross-register / cross-genre variation

- **Wang & Liu (2017)**, "The effects of genre on dependency distance and dependency direction",
  *Language Sciences* 59:135–147, doi:10.1016/j.langsci.2016.09.006. **Paywalled, no OA copy
  found** (OpenAlex: single closed location; Semantic Scholar: publisher elided the abstract).
  **Its actual numbers are UNKNOWN to me.** Flagging as the one source worth buying/ILL-ing if
  Valentin wants the register question settled properly, since it is the on-point paper.
- **Jiang & Liu (2015)**, "The effects of sentence length on dependency distance, dependency
  direction and the implications", *Language Sciences* 50:93–104,
  doi:10.1016/j.langsci.2015.04.002. Also paywalled, no abstract in OpenAlex. Title alone
  corroborates the sentence-length confound.
- **Liang, Fang, Lv & Liu (2017)** *Frontiers in Psychology* 8:2132, **CC-BY**, gives real numbers
  across three production modes (Chinese→English interpreting). **[SOURCE-STATES]** MDD means:
  translation **3.345** (SD 0.093) > simultaneous interpreting **2.989** (SD 0.156) >
  consecutive interpreting **2.782** (SD 0.078); one-way ANOVA F(2,27) = 73.94, p < 0.001,
  eta_p^2 = 0.846. Highest observed MDD 3.473, which they note is "well below 4, within the
  threshold constrained by the working memory capacity of humans (Cowan, 2001)".
  **Caveat:** these are production *modes* of translated political speech, not written registers,
  and they used the Stanford Parser with manual checking. Between-mode range is ~0.56 MDD units;
  my measured segmentation artefact was ~2.06 units. **[INFERENCE]** the artefact is ~4x the
  real between-condition effect.
- **Liu, Xu & Liang (2017)**, "Dependency distance: A new perspective on syntactic patterns in
  natural languages", *Physics of Life Reviews* 21:171–193, doi:10.1016/j.plrev.2017.03.002 —
  the standard survey. **Closed access, no OA location, 403 on publisher fetch.** Contents
  UNKNOWN to me; do not cite specifics from it.

### 1.5 What textdescriptives already gives us (Apache-2.0, verified)

Licence **verified by fetching the actual LICENSE file** from GitHub `HLasse/TextDescriptives`:
Apache License 2.0. (The GitHub API `license` field returned null — a metadata gap, not a licence
gap; the raw file is unambiguous.) PyPI classifier agrees.

Columns produced by the `dependency_distance` component:
`dependency_distance_mean`, `dependency_distance_std`,
`prop_adjacent_dependency_relation_mean`, `prop_adjacent_dependency_relation_std`.

**[SOURCE-STATES]** from the docs: the implementation "follows Oya, 2011", and the Doc-level value
is computed "by averaging over the sentence-level mean dependency distances" — a **mean of means**.
That is NOT Liu's Formula (2) (token-weighted pooled). The docs explicitly note Liu's variant is
not what ships by default and point to GitHub issue #77.

**[INFERENCE]** If we ever report a dependency-distance number we must state which estimator, or
our numbers will silently disagree with both textdescriptives and the Liu literature. The
`_std` column (dispersion across sentences) is more interesting than the mean and is free.

---

## 2. L2SCA — Lu's 14 measures

### 2.1 The 14 measures, enumerated

Primary sources verified via Crossref:
- **Lu (2010)**, "Automatic analysis of syntactic complexity in second language writing",
  *International Journal of Corpus Linguistics* 15(4):474–496, doi:10.1075/ijcl.15.4.02lu.
- **Lu (2011)**, "A Corpus-Based Evaluation of Syntactic Complexity Measures as Indices of
  College-Level ESL Writers' Language Development", *TESOL Quarterly* 45(1):36–62,
  doi:10.5054/tq.2011.240859.

The list below is **[SOURCE-STATES]** from Lu's own tool page (sites.psu.edu/xxl13/l2sca/).
Note the page gives ratio codes, **not** mathematical formulas — the codes *are* the definitions.
The 14 indices derive from 9 underlying counts: words (W), sentences (S), verb phrases (VP),
clauses (C), T-units (T), dependent clauses (DC), complex T-units (CT), coordinate phrases (CP),
complex nominals (CN).

| # | Measure | Code | Formula | spaCy-computable? |
|---|---|---|---|---|
| 1 | mean length of sentence | MLS | W / S | **Yes — already shipped** (we ship the full distribution) |
| 2 | mean length of T-unit | MLT | W / T | **No** — T-unit undefined 44% of the time (§2.3) |
| 3 | mean length of clause | MLC | W / C | Partial — needs a clause definition (§2.4) |
| 4 | clauses per sentence | C/S | C / S | Partial |
| 5 | verb phrases per T-unit | VP/T | VP / T | **No** — VP is a *constituency* node |
| 6 | clauses per T-unit | C/T | C / T | **No** — T denominator |
| 7 | dependent clauses per clause | DC/C | DC / C | Partial — DC mappable to deps |
| 8 | dependent clauses per T-unit | DC/T | DC / T | **No** — T denominator |
| 9 | T-units per sentence | T/S | T / S | **No** — T numerator |
| 10 | complex T-unit ratio | CT/T | CT / T | **No** — T both sides |
| 11 | coordinate phrases per T-unit | CP/T | CP / T | **No** — T denominator |
| 12 | coordinate phrases per clause | CP/C | CP / C | Partial — `conj`+`cc` on non-verbal heads |
| 13 | complex nominals per T-unit | CN/T | CN / T | **No** — T denominator |
| 14 | complex nominals per clause | CN/C | CN / C | Partial — CN approximable (§2.5) |

**Tally: 1 already shipped, 8 blocked outright, 5 partial.** Every blocked one is blocked by the
same two things: the T-unit, and constituency nodes (VP).

### 2.2 Licence: BLOCKED. Verified, not assumed.

This is a hard finding and it kills the "just wrap L2SCA" option.

| Component | Licence | Verified how |
|---|---|---|
| **L2SCA itself** | **No licence stated anywhere on the distribution page** | Read sites.psu.edu/xxl13/l2sca/ — it names licences only for *bundled* Stanford components |
| **Stanford Parser** (L2SCA calls it) | **GPL v2-or-later**; dual-licensed, commercial licence required for proprietary distribution | Fetched and grepped nlp.stanford.edu/software/lex-parser.html |
| **NeoSCA** (Python reimplementation) | **GPL-3.0** (LICENSE file) / PyPI classifier says GPLv2+ | Fetched raw LICENSE from `tanloong/neosca`; PyPI JSON |
| **TAASSC** (Kyle) | **GPL-3.0** | GitHub API on `kristopherkyle/TAASSC` |
| `cburst/sentenceanalyzer` | **GPL-2.0** | GitHub API |

**[SOURCE-STATES]** Stanford's page, verbatim: "The parser is available for download, licensed
under the GNU General Public License (v2 or later)"; "Open source licensing is under the full GPL
... For distributors of proprietary software, commercial licensing is available"; and it "does not
allow its incorporation into any type of distributed proprietary software".

**[INFERENCE] Conclusions.** (a) No-licence-stated is *more* restrictive than GPL, not less —
default copyright, no grant. (b) Every extant implementation is copyleft. (c) The measures
themselves are *ideas* and not copyrightable, so a clean-room reimplementation from the published
definitions is legally available to us — but §2.3 shows it is not worth doing. (d) Our verified-
clean list (spaCy MIT, textdescriptives Apache-2.0) stays intact only if we do NOT touch L2SCA.

### 2.3 [MEASURED] The T-unit denominator collapses on brand copy

The T-unit (Hunt: one main clause plus attached subordinates) is the denominator of 8 of the 14
measures. I tested a dependency-based T-unit counter on 18 realistic marketing lines:

```
nominal ROOT (T-unit undefined): 9/18 = 50%
fully verbless:                  5/18 = 28%
ZERO T-units counted:            8/18 = 44%   <- denominator collapses
```

Examples returning zero T-units: `Faster checkout.` `Zero fees.` `One plan. All features. No
surprises.` `Enterprise-grade security, startup-grade speed.` `Your data, your rules.`
`The platform that scales with you.` — the last one has a finite verb (`scales`) but as a
relative clause under a nominal ROOT, so it is not a T-unit either.

This is the same phenomenon `BRAND_VOICE_METRICS.md` already handles for passive rate with a
denominator rule. But for passive rate the fix is to report the verbless fraction separately;
for T-unit ratios there is no fix — **the construct does not apply to headline-driven copy.**

**[MEASURED] Additional defect found:** my T-unit counter returned 0 for
`The team that ships weekly wins.` and 1 for `Ship faster. Sleep better.` (should be 2) — the
latter because `en_core_web_sm` tagged `Ship` as NOUN. See §7.

### 2.4 [MEASURED] Clause counting from dependency labels — recipe and limits

A finite/non-finite clause counter is buildable. Recipe that worked:

```python
CLAUSE_DEPS = {"ROOT","ccomp","xcomp","advcl","acl","relcl","csubj","csubjpass","conj","pcomp"}
def is_finite(t):
    if t.pos_ not in ("VERB","AUX"): return False
    if "Fin" in t.morph.get("VerbForm"): return True
    if t.tag_ in ("VBD","VBP","VBZ"): return True
    return any(c.dep_ in ("nsubj","nsubjpass","expl") for c in t.children)
# clause = token with pos in {VERB,AUX} and dep_ in CLAUSE_DEPS
```

Verified behaviour: `We ship weekly, and we listen daily.` → 2 finite, 0 non-finite.
`We want to ship weekly.` → 1 finite + 1 non-finite. `Teams shipping weekly win.` → 0 finite,
1 non-finite (participial `acl`) — note the finite main verb `win` was missed because
`en_core_web_sm` mis-parsed it. `Faster checkout.` → 0, 0 (correct).

**[INFERENCE]** finite-vs-non-finite clause *ratio* is the salvageable part of L2SCA for us,
because it avoids the T-unit and is a genuine style choice ("Teams shipping weekly win" vs
"Teams that ship weekly win"). But see §6 for its cost in minimum length.

### 2.5 Complex nominals

Lu's CN definition requires constituency structure. A dependency approximation:
noun/proper-noun heads carrying `amod`/`poss`/`prep`/`relcl`/`acl`/`appos`/`compound`/`nmod`.
**[MEASURED]** `The implementation of the new payment gateway architecture.` yielded
`implementation`←`of/prep`, `gateway`←`payment/compound`, `architecture`←`new/amod`+`gateway/compound`.
Plausible, but it is *our* operationalisation, not Lu's, so we may not call it CN/C or cite Lu's
validity evidence for it. **[INFERENCE]** better to report it under our own name (see §5).

### 2.6 The construct-validity warning that matters more than the licence

**Biber, Gray & Poonpon (2011)**, "Should We Use Characteristics of Conversation to Measure
Grammatical Complexity in L2 Writing Development?", *TESOL Quarterly* 45(1):5–35,
doi:10.5054/tq.2011.244483. 780 citations. Abstract verified via OpenAlex.

**[SOURCE-STATES]**, verbatim from the abstract:

> "most clausal subordination measures are actually more common in conversation than academic
> writing. In contrast, fundamentally different kinds of grammatical complexity are common in
> academic writing: complex noun phrase constituents (rather than clause constituents) and
> complex phrases (rather than clauses)."

They also state T-units and clausal subordination "have not proven to be effective discriminators
of language proficiency differences."

**[INFERENCE]** This is the field's own senior register scholar saying the L2SCA clausal
measures point the *opposite* way from the formality axis we already measure. So a brand with
high clause subordination is not thereby "more formal" — and if we shipped `DC/C` and labelled it
complexity we would be making the exact error Biber names. Reinforces §8: subordination measures
must be reported as *neutral structural description*, never as formality.

---

## 3. TREE-SHAPE MEASURES

### 3.1 Parse tree depth — REJECT

Computation (verified working):
```python
def depth(tok):
    d = 0
    while tok.dep_ != "ROOT" and tok.head is not tok:
        tok = tok.head; d += 1
    return d
sentence_depth = max(depth(t) for t in sent if not t.is_punct)
```
Doc-level: mean (and SD) of per-sentence max depth.

**[MEASURED]** r(mean sentence length) = **+0.620** over 38 chunks; mean 5.70, CV 17.3%.
Minimum length (bootstrap rel. SE): 5 sents 18.8% | 10 12.9% | 20 9.0% | 40 6.1% | 80 4.2%.

**[INFERENCE] REJECT.** A tree over `n` nodes has depth bounded between `log(n)` and `n`, so depth
is structurally length-coupled; r = 0.62 confirms it empirically. We already ship the sentence-
length distribution. This is a correlate, and rule 4 of the brief disqualifies it.

### 3.2 Right- vs left-branching ratio — WEAK KEEP as a diagnostic

```python
left  = sum(1 for t in doc if not t.is_punct and t.dep_ != "ROOT" and t.i < t.head.i)
right = sum(1 for t in doc if not t.is_punct and t.dep_ != "ROOT" and t.i > t.head.i)
rb_ratio = right / (left + right)
```
**[MEASURED]** r(MLS) = −0.205, r(CDI proxy) = +0.355 — genuinely low-correlation. Mean 0.547,
CV only 12.5%. Register separation 11.7% (better than MDD's 1.3%). Segmentation drift +17.5% —
middling.

**[INFERENCE]** Low CV (12.5%) means little between-text variance to exploit; this is a
near-universal of English word order rather than a brand choice. Worth logging as an
instrument-health diagnostic (a big shift means the parser is unhappy), not as a brand-voice
dimension. Note this is the *dependency-direction* measure from the Liu literature, so if the
Wang & Liu (2017) genre paper is ever obtained it speaks to this too.

### 3.3 Branching factor / subordination depth

Branching factor (mean children per non-leaf) is `(n-1)/n_nonleaf` — an arity restatement, and
**[INFERENCE]** strongly determined by POS mix we already measure (determiners and prepositions
dominate child counts). Subordination depth (max nesting of `advcl`/`ccomp`/`acl`/`relcl`) is
sparse: **[MEASURED]** those labels occur at 6.8–9.5 per 1,000 words, so nesting depth ≥ 2 is
rare enough that the measure is mostly zeros on brand copy. **REJECT both**; not measured further.

### 3.4 Published register-discriminating evidence for tree shape

**Searched, found nothing directly usable.** Crossref and OpenAlex queries for parse-tree-depth ×
register/genre returned only Biber-adjacent volumes (*Syntactic Variation and Genre*,
doi:10.1515/9783110226485) whose relevant chapter contents I could not verify. **I am marking
published tree-depth register evidence as UNKNOWN rather than inferring it exists.** That absence
is itself a reason not to ship depth: no external validity anchor.

---

## 4. NOMINALISATION

### 4.1 [MEASURED] The naive suffix rule fails badly — REJECT as specified

The brief proposed `-tion, -ment, -ity, -ness, -ance` density. I built a trap set of 57 words
that end in those strings but are **not** deverbal/deadjectival nominalisations, and 28 genuine
nominalisations.

```
NAIVE SUFFIX RULE
  trap words tested       : 57; flagged (FALSE POSITIVES): 57 = 100.0%
  genuine nominalisations : 28; flagged (TRUE POSITIVES):  28 = 100.0%
  after requiring POS==NOUN, false positives remaining: 49/57 = 86.0% of traps
```

False positives included: *station, nation, ration, mention, function, condition, option, element,
moment, cement, garment, document, comment, city, quantity, entity, charity, business, witness,
harness, finance, distance, chance, balance, instance, audience, science, experience, page, image,
message, village, picture, future, nature, culture, figure, measure, total, real, local, final,
normal, signal, deal, meal, goal, metal, animal*.

Requiring `pos_ == "NOUN"` removed only 8 of 57. The rule cannot tell *implementation* from
*station*. **[INFERENCE]** For brand copy specifically this is worse than the raw numbers suggest,
because commerce vocabulary is dense in exactly the trap words — *option, condition, document,
balance, finance, package, image, message, experience, measure, value, total*.

Recall was perfect (28/28) — so the rule is a *high-recall, zero-precision* filter. That is the
profile of something that must be paired with a vetted list, not shipped alone.

### 4.2 [MEASURED] spaCy exposes NO derivational morphology

Direct answer to the brief's question. spaCy's `token.morph` carries **inflectional** features
only:

```
implementation   lemma=implementation   morph=Number=Sing
reliability      lemma=reliability      morph=Number=Sing
alignment        lemma=alignment        morph=Number=Sing
governance       lemma=governance       morph=Number=Sing
```

`Number=Sing` and nothing else. The lemma is the noun itself — spaCy does **not** relate
*implementation* → *implement*. There is no `Derivation` feature in the UniMorph-style set spaCy
populates for English. **So: a morphological analyser (or a derivational lexicon) IS required.**

### 4.3 What a defensible version would need

**[INFERENCE]** Options, with licence status:
- **CELEX** derivational morphology — the standard resource. **Licence: restrictive/paid (LDC).
  Presumed blocked; not verified in this pass.** Marking UNKNOWN-but-probably-blocked.
- **WordNet 3.0** derivationally-related-forms pointers — WordNet licence is permissive
  (BSD-like). **NOTE:** `en_core_web_sm`'s own metadata lists `WordNet 3.0` among its sources,
  so the project already has WordNet in its dependency provenance. This is the most promising
  clean path: accept a suffix candidate only if WordNet has a derivational link to a verb or
  adjective. **I did not test coverage — flagging as the highest-value follow-up.**
- Build our own vetted list at build time (LLM permitted at build time per constraint 6), then
  freeze and hash it. Consistent with how the project already handles versioned word lists.

### 4.4 Published rates by register

**Not verified.** Biber (1988) *Variation across Speech and Writing*
(doi:10.1017/cbo9780511621024) is the canonical source for nominalisation counts by register, and
Biber's Dimension 1 loads nominalisations, but **it is a book, I could not access the tables, and
I will not invent numbers.** A promising chapter exists — "Nominalizing the Verb Phrase in
Academic Science Writing", doi:10.4324/9781003087991-13, in *The Register-Functional Approach to
Grammatical Complexity* — **contents unverified.** **Published per-register nominalisation rates:
UNKNOWN to me.**

**[MEASURED]** our own number, for calibration only: on academic prose the POS-gated suffix rule
fires at **29.5 per 1,000 words** (CV 35.5%), with r(MLS) = −0.085 and r(CDI proxy) = +0.152 —
i.e. genuinely low redundancy. So *if* precision can be fixed, this is one of the more
independent candidates. That is why I rate it "promising" rather than dead.

---

## 5. NOUN-PHRASE COMPLEXITY — the strongest area

### 5.1 Biber's claim, verified

**Biber & Gray (2010)**, "Challenging stereotypes about academic writing: Complexity, elaboration,
explicitness", *Journal of English for Academic Purposes* 9(1):2–20,
doi:10.1016/j.jeap.2010.01.001, 657 citations. **Closed access; OpenAlex shows one closed
location and no abstract. I could not verify its internal claims** — cite for the position, not
for specifics.

The verifiable statement of the thesis is the Biber, Gray & Poonpon (2011) abstract quoted in
§2.6: academic writing is marked by "complex noun phrase constituents (rather than clause
constituents) and complex phrases (rather than clauses)."

**Verdict on the brief's question "verify and get the specifics":** the *direction* is verified
from a primary abstract. The *specifics* (per-register frequencies per million words) are in
paywalled sources and are **UNKNOWN to me.** Do not quote numbers.

### 5.2 [MEASURED] The best finding in this whole report: our `prep` rate is two things

Correlation matrix over 47 × 1,200-word chunks:

```
               prep_all  prep_noun  prep_verb    article   compound       amod  pre/noun  post/noun  noun_rate
prep_all           1.00       0.40       0.70       0.63      -0.24       0.53     -0.48      -0.48      -0.18
prep_noun          0.40       1.00     [-0.34]     -0.17       0.56       0.18     -0.59      -0.16       0.67
prep_verb          0.70     [-0.34]       1.00       0.74      -0.69       0.44     -0.04      -0.38      -0.70
article            0.63      -0.17       0.74       1.00      -0.41       0.21     -0.22      -0.43      -0.44
compound          -0.24       0.56      -0.69      -0.41       1.00      -0.34     -0.39      -0.13       0.92
amod               0.53       0.18       0.44       0.21      -0.34       1.00     -0.14      -0.14      -0.28
pre/noun          -0.48      -0.59      -0.04      -0.22      -0.39      -0.14      1.00       0.60      -0.58
post/noun         -0.48      -0.16      -0.38      -0.43      -0.13      -0.14      0.60       1.00      -0.21
noun_rate         -0.18       0.67      -0.70      -0.44       0.92      -0.28     -0.58      -0.21       1.00
```

**Noun-attached and verb-attached prepositions correlate r = −0.34 with each other.** Our shipped
`prep` rate averages two anti-correlated sub-populations. It correlates only 0.40 with its
noun-attached half. Averaging anti-correlated components is *variance cancellation* — precisely
the mechanism the project already documented in reverse for the CDI (§4a of `THE_TOOL.md`:
"the multinomial cross terms subtract when weights have opposite signs").

**[MEASURED] Register test on matched samples** (same topic, contrasting register):

```
informational   n= 106  prep_ALL=235.8  prep_NOUN=188.7  prep_VERB= 47.2  NOUN-attach%= 80.0
involved        n= 124  prep_ALL=177.4  prep_NOUN=  0.0  prep_VERB=145.2  NOUN-attach%=  0.0

POOLED prep rate   differs by 25% relative
NOUN-ATTACH share  differs by 100% relative   <-- 4x the discriminating power
```

The pooled rate differed 25%; the attachment share differed 100%. **[INFERENCE]** This is a
free, licence-clean, 4x improvement on a variable we already ship, and it operationalises Biber's
phrasal-vs-clausal distinction directly (noun-attached `prep` IS the phrasal post-modifier).
This is my top recommendation.

Recipe:
```python
prep_noun = [t for t in doc if t.dep_ == "prep" and t.head.pos_ in ("NOUN","PROPN")]
prep_verb = [t for t in doc if t.dep_ == "prep" and t.head.pos_ in ("VERB","AUX")]
noun_attach_share = len(prep_noun) / (len(prep_noun) + len(prep_verb))
```
Report the share (a ratio of a partition, so it is length-normalised by construction) alongside
the existing pooled rate, never instead of it.

### 5.3 [MEASURED] Pre- and post-modifier load per noun

```python
PRE  = {"amod","compound","poss","nummod"}
POST = {"prep","relcl","acl","appos"}
nouns = [t for t in doc if t.pos_ in ("NOUN","PROPN")]
pre_per_noun  = sum(1 for t in doc if t.dep_ in PRE  and t.head.pos_ in ("NOUN","PROPN")) / len(nouns)
post_per_noun = sum(1 for t in doc if t.dep_ in POST and t.head.pos_ in ("NOUN","PROPN")) / len(nouns)
```
Deliberately excludes `det` (determiners) — we already ship article rate.

**[MEASURED]** r(mean sentence length) = **−0.48** for both. *Negative* — these do not track
sentence length, they trade off against it, which is exactly Biber's phrasal-vs-clausal claim
showing up in our data. r(each other) = +0.60, so report one or both but treat them as ~1.4
dimensions, not 2. Register test: pre/noun 0.44 vs 0.28, post/noun 0.40 vs 0.06 (informational vs
involved) — post-modification separated by 6.7x.

### 5.4 Noun-noun compounding and attributive adjectives — mind the collinearity

**[MEASURED]** `compound` correlates **+0.92 with plain noun rate** and −0.69 with verb-attached
prep. **[INFERENCE]** compounding is very close to "how nouny is this text", which our POS mix
already implies. Report it only as a *share of premodifiers* (`compound / (compound + amod)`),
which is the actual style choice ("payment gateway" vs "gateway for payments"), not as a raw rate.

`amod` (attributive adjective) density: r(MLS) = +0.061, r(CDI) = −0.193 — **the least redundant
single measure in the whole probe**. Mean 74.7/1,000 words, CV 25.3%. Cheapest good candidate
after the prep split.

---

## 6. CLAUSE TYPE INVENTORY — label recipes

All verified working against constructed test sentences.

| Clause type | spaCy recipe | Verified on |
|---|---|---|
| Relative clause (finite) | `t.dep_ == "relcl"` | *The team that built the platform ships weekly.* → `built/relcl` |
| Reduced relative / participial | `t.dep_ == "acl"` | *The features requested by customers arrived.* → `requested/acl` |
| Infinitival modifier of noun | `t.dep_ == "acl"` + child `aux` = *to* | *A plan to reduce costs…* → `reduce/acl` |
| Finite complement clause | `t.dep_ == "ccomp"` | *We believe that design matters.* → `matters/ccomp` |
| Open (non-finite) complement | `t.dep_ == "xcomp"` | *We want to simplify checkout.* → `simplify/xcomp` |
| Adverbial clause | `t.dep_ == "advcl"` | *Because latency dropped, conversion rose.* → `dropped/advcl` |
| Clausal subject | `t.dep_ in {"csubj","csubjpass"}` | *What matters is speed.* → `matters/csubj` |
| Coordinated clause | `t.dep_ == "conj"` and `t.pos_ in {"VERB","AUX"}` | *We ship, and we listen.* |
| Non-finite (aggregate) | clause-dep token failing `is_finite()` (§2.4) | *Teams shipping weekly win.* |

Rates should be **per 1,000 words**, or better per finite clause (matching the existing passive-rate
denominator rule).

**[MEASURED] rates on academic prose, per 1,000 words**, with redundancy:

| label | rate/1k | CV | r(MLS) | r(CDI proxy) |
|---|---|---|---|---|
| advcl | 9.54 | 65.4% | +0.176 | −0.381 |
| acl | 8.89 | 54.2% | +0.188 | −0.006 |
| relcl | 7.44 | 66.1% | +0.217 | −0.343 |
| ccomp | 6.84 | 77.8% | +0.152 | **−0.760** |
| xcomp | 5.58 | 66.8% | +0.274 | −0.341 |

**[INFERENCE]** All have acceptably low sentence-length correlation — this is their strength. But
`ccomp` at −0.76 with the CDI proxy is a near-miss on the 0.8 disqualification line and should be
ranked last (it is dominated by *think/believe/know that* — a stance construction, hence the
formality coupling). And per Biber (§2.6) these must not be labelled "complexity" or "formality".

**The real problem is base rate.** At 6–10 occurrences per 1,000 words, these are among the
rarest things we would measure — comparable to our most expensive shipped variables (`conj` at
N_req 6,791, `focusfuture` at 7,564). See §7.

---

## 7. MINIMUM TEXT LENGTH — measured, in sentences and words

### 7.1 Why sentences, not words — quantified

The brief is right and I can put a number on it. Bootstrap, 400–500 resamples, from a pool of
373 clean sentences (7,033 words, mean 18.9 words/sentence). Cell = **relative standard error of
the estimate (%)**.

| measure | n=5 | n=10 | n=20 | n=40 | n=80 | n=160 |
|---|---|---|---|---|---|---|
| **P(dd <= 2)** | **7.1%** | 5.0% | 3.4% | 2.4% | 1.6% | 1.0% |
| MDD | 17.4% | 11.2% | 8.7% | 6.2% | 3.9% | 2.3% |
| tree depth | 18.8% | 12.9% | 9.0% | 6.1% | 4.2% | 2.5% |
| **pre_per_noun** | 26.1% | 18.3% | **12.0%** | 8.2% | 5.6% | 3.3% |
| **noun_attach_share** | 39.5% | 23.6% | 16.1% | **11.3%** | 8.0% | 4.3% |
| post_per_noun | 40.4% | 29.0% | 19.8% | 13.7% | 8.5% | 5.1% |
| amod | 49.2% | 35.8% | 23.3% | 16.1% | 10.2% | 6.5% |
| compound | 50.4% | 30.3% | 21.8% | 15.8% | 10.1% | 5.9% |
| advcl | 79.7% | 59.1% | 38.2% | 26.4% | 17.2% | 10.4% |
| nominalisation | 88.1% | 60.8% | 40.3% | 26.7% | 18.0% | 11.6% |
| ccomp+xcomp | 95.7% | 61.1% | 45.3% | 33.7% | 20.4% | 12.4% |
| **relcl** | **103.9%** | 88.2% | 53.8% | 37.7% | 24.8% | 15.8% |

Sentence-count → word-count conversion at 18.9 w/s: 5→94, 10→188, 20→377, 40→754, 80→1,508,
160→3,016.

### 7.2 Recommended gates (at <= 10% relative SE, ~ our AllPunc-equivalent precision)

| measure | n sentences | ~words | note |
|---|---|---|---|
| P(dd <= 2) | ~5 | ~100 | but needs clean segmentation, so gate on *verified* sentence count |
| pre_per_noun | ~25 | ~475 | |
| amod | ~80 | ~1,500 | |
| compound share | ~80 | ~1,500 | |
| noun_attach_share | ~50 | ~950 | |
| post_per_noun | ~65 | ~1,230 | |
| advcl | ~160 | ~3,000 | |
| nominalisation | ~180 | ~3,400 | extrapolated **[INFERENCE]** |
| ccomp / xcomp | ~200 | ~3,800 | extrapolated **[INFERENCE]** |
| relcl | **~330** | **~6,200** | extrapolated **[INFERENCE]**; comparable to our `conj` at 6,791 |

**[INFERENCE] The load-bearing point:** a 400-word text with 4 long sentences supports *no*
sentence-level measure, while a 400-word text with 40 short sentences supports several. Word count
is the wrong gate for everything in this report. The gate must be **effective sentence count** —
and, because MDD-family measures collapse under segmentation failure (§1.3), it must be sentence
count *after* the block-segmentation component in `prototype/block_segmentation.py`, with the
verbless fraction excluded from clause-measure denominators.

Two further gate rules **[INFERENCE]**:
1. **Cap sentence length before computing any DD statistic.** Measured: the noisy chunk read
   MDD 16.09 uncapped, 5.47 at cap 100, 3.13 at cap 40. Uncapped DD statistics are unbounded in
   segmentation failures.
2. **Refuse per-noun ratios when noun count is low**, not when word count is low — same logic.

---

## 8. REDUNDANCY RANKING — the ruthless version

Consolidated from §1.3 and §5.2. Sorted by |r| with the things we already ship.

### Disqualified as redundant (correlate with shipped variables)
| candidate | r | with |
|---|---|---|
| **MDD** | **+0.666** | mean sentence length (**and analytically `(E[n]+1)/3` under the null — Ferrer-i-Cancho & Liu Eq. 8**) |
| **tree depth** | **+0.620** | mean sentence length |
| median DD, p90 DD | ~ | sentence length; plus 75–100% segmentation drift |
| branching factor | — | POS mix (**[INFERENCE]**, not measured) |
| **compound (raw rate)** | **+0.92** | noun rate |
| MLS (L2SCA #1) | 1.00 | already shipped |

### Borderline — ship with caution
| candidate | worst r | note |
|---|---|---|
| ccomp | −0.760 (CDI proxy) | just inside the 0.8 line; rank last |
| noun-attached prep (raw rate) | +0.717 (CDI proxy) | **but the SHARE is the deliverable, not the rate** |
| compound (raw) | +0.617 (CDI proxy) | use as share of premodifiers |
| pre/post per noun | +0.60 (each other) | count as ~1.4 dimensions, not 2 |

### Genuinely independent (the keepers)
| candidate | r(MLS) | r(CDI proxy) |
|---|---|---|
| **amod density** | **+0.061** | −0.193 |
| **nominalisation** | −0.085 | +0.152 | (if precision fixed) |
| **prop_adjacent / P(dd<=2)** | −0.126 | +0.018 |
| acl | +0.188 | −0.006 |
| advcl | +0.176 | −0.381 |

**[INFERENCE] Net effect on effective dimensionality.** The project's participation-ratio figure
is ~6.75 for 117 LIWC variables. Adding 13 correlated syntactic numbers would add well under 1
effective dimension while adding 13 multiple-comparison penalties to the null test in §6 of
`THE_TOOL.md`. Adding **3** — the prep-attachment share, NP modifier load, and `amod` — plausibly
adds ~1.5–2 effective dimensions, because they are the ones with near-zero correlation to both
axes we already have. Ship 3, not 13. This is the whole recommendation.

---

## 9. Parser-quality caveat that constrains everything above

**[MEASURED]** `en_core_web_sm` 3.8.0 metadata, read from the installed model:
```
LICENSE : MIT
dep_las : 0.899      dep_uas : 0.918      tag_acc : 0.973
sents_f : 0.907      sents_p : 0.920      sents_r : 0.894
sources : OntoNotes 5, ClearNLP Constituent-to-Dependency Conversion, WordNet 3.0
```

Two consequences:
1. **`sents_f = 0.907` on newswire.** Every measure in this report is downstream of sentence
   segmentation, which is <91% accurate on *well-punctuated* text and much worse on the CTA
   stacks the project already documented. This is the mechanism behind §1.3.
2. **[MEASURED] Observed mis-parses on short marketing-style input:**
   - `The team that built the platform ships weekly.` → `ships` tagged **NOUN/dobj** (should be
     the finite main verb). T-unit count 0.
   - `We believe that design matters.` → `matters` tagged **NOUN/ccomp** (should be VERB).
   - `Ship faster. Sleep better.` → `Ship` tagged NOUN; 1 T-unit instead of 2.

   These are exactly the imperative/verb-initial and light-verb patterns that dominate brand copy.
   **[INFERENCE]** Clause-type measures are the most exposed, because a POS error on the verb
   deletes the clause entirely. Any clause-inventory feature should be validated on
   `en_core_web_trf` or at minimum have its `sm`-vs-`trf` disagreement rate measured and recorded
   — consistent with the project's existing tokenization-is-a-measurement-choice discipline
   (`BigWords` moved 13.97 points on tokenizer change).

---

## 10. Licence ledger for this research

| Resource | Licence | How verified | Usable? |
|---|---|---|---|
| spaCy | MIT | known-clean (project list) | **Yes** |
| `en_core_web_sm` 3.8.0 | **MIT** | read `nlp.meta['license']` locally | **Yes** |
| textdescriptives | **Apache-2.0** | fetched raw LICENSE from GitHub + PyPI classifier | **Yes** |
| Liu (2008) *J Cogn Sci* | **CC-BY-NC** | OpenAlex location record | Cite; do not embed text. Formula itself not copyrightable |
| Liang et al. 2017 *Front Psychol* | **CC-BY** | Frontiers standard, article PDF | **Yes**, with attribution — this is our citable MDD-formula source |
| Futrell et al. 2015 *PNAS* | **no licence asserted** (`license: null` in Crossref; PMC "courtesy of NAS") | Crossref API + PMC page | Cite only |
| Ferrer-i-Cancho & Liu 2014 *Glottotheory* | **all rights reserved** | UPCommons rights statement | Cite only |
| **L2SCA** | **NO LICENCE STATED** | read Lu's distribution page | **BLOCKED** |
| **Stanford Parser** | **GPL v2+**, commercial licence needed for proprietary | fetched lex-parser.html | **BLOCKED** |
| **NeoSCA** | **GPL-3.0** | raw LICENSE from repo | **BLOCKED** |
| **TAASSC** | **GPL-3.0** | GitHub API | **BLOCKED** |
| `cburst/sentenceanalyzer` | GPL-2.0 | GitHub API | **BLOCKED** |
| WordNet 3.0 | permissive (BSD-like) — **not independently verified this pass** | listed in spaCy model sources | Probably yes; **verify before relying** |
| CELEX derivational morphology | **UNKNOWN**, presumed LDC-restricted | not checked | Assume blocked |

---

## 11. UNKNOWNs — explicitly not resolved

1. **Wang & Liu (2017)** *Language Sciences* 59:135–147 genre effects on dependency distance and
   direction — paywalled, no OA copy. The on-point register paper; its numbers are unknown to me.
2. **Jiang & Liu (2015)** *Language Sciences* 50:93–104 sentence-length effects — paywalled.
3. **Liu, Xu & Liang (2017)** *Physics of Life Reviews* survey — closed, publisher 403.
4. **Biber & Gray (2010)** *JEAP* 9(1):2–20 — closed; I verified the *thesis* only via the
   Biber, Gray & Poonpon (2011) abstract, not its per-register frequencies.
5. **Published nominalisation rates by register** — Biber (1988) is a book; tables inaccessible.
   No numbers quoted anywhere above.
6. **Published tree-depth register-discrimination evidence** — searched Crossref and OpenAlex,
   found nothing usable. Possibly does not exist in the form the brief assumed.
7. **English MDD reference value from Futrell et al.** — in figures only, not in text.
8. **WordNet derivational-link coverage** over a nominalisation candidate list — the highest-value
   untested follow-up (§4.3).
9. **`en_core_web_sm` vs `en_core_web_trf` disagreement rate** on clause labels for brand copy —
   not measured; needed before any clause-inventory feature ships (§9).

## 12. Better math, as requested (part b of the goal)

Three concrete improvements that fall out of the above **[INFERENCE]**:

1. **Report partitions, not rates, for anything structural.** `noun_attach_share =
   prep_noun/(prep_noun+prep_verb)` is length-normalised by construction, immune to the
   quantization floor argument in a way rates are not, and it measured 4x the discriminating power
   of the pooled rate. Generalise: prefer *composition* over *density* wherever a natural
   denominator exists.
2. **Normalize any dependency-distance statistic against its own null.** Ferrer-i-Cancho & Liu
   Eq. 8 gives the closed form `E[d] = (E[n]+1)/3`. Reporting `MDD_obs / ((E[n]+1)/3)` converts a
   sentence-length restatement into a genuine locality-optimization measure. If we ever want MDD,
   this is the only defensible form — and it can be computed exactly, with no simulation, which
   preserves determinism.
3. **Gate on effective sentence count, and use the distribution not the mean.** Every measure here
   has a per-sentence value; reporting the *dispersion across sentences* (textdescriptives already
   emits `_std` free) follows the project's own established finding that binned profiles beat means
   (Grieve: word length 7% → 18%, sentence length 6% → 12%). Cheapest available upgrade.
