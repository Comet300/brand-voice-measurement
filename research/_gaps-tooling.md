# Unresolved Research Questions — Tooling, spaCy/NLP, Construct Validity, Methodology

Mined from:
- `research/05-spacy-capabilities.md`
- `research/03-methodology-pitfalls.md`
- `research/02-construct-validity.md`

Cross-checked for closure against `00b`, `09-completeness-critique.md`, `12-dossier-reconciliation.md`,
`13-verified-citations.md`, `14-web-verified-additions.md`, and the four `BRAND_VOICE_*.md` deliverables.

**Rule applied when writing this:** where our own notes are vague about *what exactly* was unresolved,
this file says so rather than sharpening it. No citation, DOI, price or licence clause appears here that
is not literally recorded in one of the source files above.

---

## A. spaCy and NLP tooling — facts that may be stale, or that we never confirmed

### A1. Is there a spaCy 4.x, and what is Explosion's stated maintenance commitment for 3.8.x?

**What is unknown.** `05` §1.2 established on **2026-07-30** that no 4.x release exists: the only 4.x
artefacts on PyPI are `4.0.0.dev1/2/3`, the last of them **2024-04-22** (~27 months stale), while 3.8.x
shipped three releases in March 2026. `v4` and `v5` git branches exist and have produced no release.
Repo health at that date: 33,785 stars, 229 open issues, pushed 2026-05-19, not archived, MIT.

What we never established is the *forward-looking* half: whether Explosion has published a 4.0 roadmap
or date, and whether 3.8.x is in active development or maintenance-only. Note the contrast recorded in
`05` §6.3: `spacy-transformers` 1.4.0 declares `spacy<4.1.0`, i.e. a first-party package is
pre-emptively 4.x-ready — which hints at a planned 4.0 that our snapshot could not see.

**Why it matters.** `BRAND_VOICE_ARCHITECTURE.md` §6 pins `spacy>=3.8,<3.9` and the entire processing
layer is spaCy. If 4.0 is imminent, the pin is a known-dated liability and the tokenizer/parser
behaviour we froze as the *instrument* (`METRICS` §7) will have a migration cost. If spaCy is in
maintenance mode, that is a supply-chain risk for a product whose measurement contract is
"tokenizer + model version frozen and recorded in every profile."

**Already tried.** PyPI JSON API, `gh api repos/explosion/spaCy/releases`, `.../branches`. No web
search available; we never read Explosion's blog, discussion board, or issue tracker for a roadmap.

**A good answer looks like.** Either a dated 4.0 release/roadmap statement from Explosion, or an
explicit statement of 3.8.x support horizon. "No public roadmap exists" is also a usable answer.

---

### A2. Is the `click`/`typer` install breakage a known upstream defect, and is it fixed?

**What is unknown.** `05` §1.4 and `00b` §0 both record a **reproduced-on-this-machine** failure: a
clean `pip install spacy` (3.8.14) into Python 3.12.11 produces a package that crashes on
`import spacy` with `ModuleNotFoundError: No module named 'click'`, because
`spacy/cli/_util.py:18` does `from click import NoSuchOption` while spaCy declares only
`typer<1.0.0,>=0.3.0` — and **typer 0.27.0 dropped its `click` dependency** (verified against
`https://pypi.org/pypi/typer/<v>/json` for 0.15.4 / 0.19.2 / 0.20.0 / 0.27.0).

`05` §1.4 states verbatim: *"[UNKNOWN] Whether Explosion has an open issue/fix for this. I did not
search their issue tracker for it specifically, so I cannot say whether 3.8.15 will fix it."*

**Why it matters.** Small but concrete: `ARCHITECTURE.md` §6 pins `click>=8.0` explicitly as a
permanent dependency-manifest entry. If upstream has fixed it (or intends to), the pin becomes a
comment-worthy workaround with a removal date rather than a permanent line. It also tells us whether
our reproducibility story ("fresh install works") is stable or hostage to a transitive resolution.

**Already tried.** Local reproduction and fix (`pip install click` → import succeeds). We did **not**
search `explosion/spaCy` issues or PRs for it.

**A good answer looks like.** An issue/PR number in `explosion/spaCy` (or an explicit "none exists"),
plus whether any release after 3.8.14 declares `click` directly.

---

### A3. What are the published POS, MORPH and LEMMA accuracies for `en_core_web_sm` 3.8.0?

**What is unknown.** `05` §2.2 and §3.5: the release bodies publish `TOKEN_*`, `TAG_ACC`, `SENTS_*`,
`DEP_*` and `ENTS_*` — and **no** `POS_ACC`, `MORPH_ACC` or `LEMMA_ACC` row. Our notes say those rows
"are simply absent. I looked." So **POS, morph and lemma accuracy for the English models is UNKNOWN.**

`05` §2.2 does establish the mechanism (verified locally): the English pipeline has **no
morphologizer**, so `token.pos_` and `token.morph` are produced by the rule-based `attribute_ruler`
from the fine-grained `token.tag_`. Our note infers `TAG_ACC` (97.29 for sm) is therefore
*effectively* the ceiling on POS accuracy — but that is our inference, not a published figure.

**Why it matters.** `ARCHITECTURE.md` §4 (`rates.py`) extracts **all eight CDI inputs from POS/TAG/DEP
attributes**, not word lists: `prep` = `tag_=="IN"` or `dep_=="prep"`; `ppron`/`ipron` gated on
`pos_`; `auxverb` = `pos_=="AUX"`; `conj` = `pos_ ∈ {CCONJ,SCONJ}`; `adverb` = `pos_=="ADV"`. The
formality axis — the product's primary metric — inherits POS-tagger error directly. We currently
cannot state that error rate. We also cannot state whether the tag→POS mapping adds error on top of
`TAG_ACC` or is lossless.

**Already tried.** All four English model release bodies read in full via
`gh api repos/explosion/spacy-models/releases/tags/<tag>`; `https://spacy.io/models/en` renders
"Unable to load model details from GitHub" and has no accuracy table at all.

**A good answer looks like.** Either published POS/MORPH/LEMMA accuracy for spaCy's English 3.8
pipelines (project config, training report, or a third-party benchmark on OntoNotes/UD), or a citable
benchmark of English POS tagging error in the 97–98% regime that we can use as a bound. Per-tag error
for the tags we actually depend on (`IN`, `MD`, `RB`, `CC`, `DT`, `PRP`, `AUX`-mapped forms) would be
better than the aggregate.

---

### A4. What does modifying spaCy's infix rule (keeping hyphenated compounds whole) cost in POS and parse accuracy?

**What is unknown.** `05` §8.7 "Fix 1" is verified working: removing one infix pattern makes
`state-of-the-art`, `well-being`, `co-founder`, `e-mail` single tokens while still splitting the
numeric range `2020-2021`. But the note attaches: *"⚠ Untested consequence [INFERENCE]: the tagger and
parser were trained on hyphen-split text (the label scheme even contains a `HYPH` tag). Changing the
infix rule puts out-of-distribution tokens in front of the statistical models and may degrade POS and
parse accuracy. I did not measure that degradation — [UNKNOWN]. This is the sharpest tension in the
whole design: LIWC fidelity and parse accuracy pull in opposite directions."*

**Why it matters.** This is a live, unmade build decision, and it is the largest single measured
instrument effect in the project. `00b` and `METRICS` §7 measured **13.97 percentage points** of
`BigWords` divergence between spaCy-default and compound-as-one-word tokenization on 39 words of
realistic brand copy — two to five times the between-register SD of that variable. `design-open.md`
§(table) recommends retokenizing hyphenated alpha compounds into one word. `05` §8.7 warns that doing
so may silently degrade the POS tags that `rates.py` depends on (A3). So the two headline decisions
pull against each other and we have a number for only one side.

**Already tried.** The retokenization itself is verified locally. The accuracy cost was **not**
measured, and `09-completeness-critique.md` §5.2 separately notes that even the licence-free
"two candidate tokenization policies against each other" self-consistency test was designed and never
run.

**A good answer looks like.** Published evidence on the accuracy cost of feeding non-default
tokenization to a statistical tagger/parser trained on the default — ideally spaCy-specific
(retokenizer / `merge_entities` / custom infix experiments), otherwise any English POS/parse robustness
study on tokenization mismatch. A number of the form "N points of TAG_ACC / LAS lost" is what we need
to weigh against 13.97pp of `BigWords`.

---

### A5. What is the accuracy cost of ALL-CAPS text, and does truecasing recover it?

**What is unknown.** `05` §4.8 is a verified-local finding and it is severe: `"BUY NOW"` tags as
`NNP NNP` — the imperative verb becomes a proper noun — so *every* syntactic feature (imperative,
passive, modality) fails on all-caps text. Title Case is mostly benign by contrast. Our design
implication is *"detect all-caps spans and either lowercase them before parsing or exclude them from
syntactic metrics, and report what fraction of the corpus was so treated."*

What we never established: how much accuracy lowercasing actually recovers, whether lowercasing (also
out-of-distribution relative to the training data) introduces its own error, and whether a published
truecasing approach is the better move.

**Why it matters.** `METRICS` §2.2 ships imperative rate and passive rate as the syntactic stance axis,
and `ARCHITECTURE` §5 relies on them as the *required second axis* because formality alone cannot
resolve fine contrasts. Brand copy is dense in ALL-CAPS headlines, buttons and CTAs — precisely the
spans where these two metrics are most informative and where they currently fail outright. The choice
between (a) lowercase-then-parse, (b) truecase-then-parse, (c) exclude, is unmade and unquantified.

**Already tried.** Local case-sensitivity probe over 7 sentence pairs (`05` §4.8 table). No literature
consulted.

**A good answer looks like.** Published measurement of English POS/parse degradation on uppercased or
caseless input, and of recovery via lowercasing or a truecaser — with numbers. Any evidence specific to
web/marketing text (headlines, CTAs) would be worth much more than newswire results.

---

### A6. Is `textdescriptives` 2.8.4's `/quality` + `/all` config failure reported, fixed, or forked — and what replaces it if not?

**What is unknown.** `05` §7 is a fully verified local failure with a diagnosed root cause:
`nlp.add_pipe("textdescriptives/all")` raises
`confection._errors.ConfigValidationError: ... [2, 4] is not typing.Tuple[int, int]` via
`textdescriptives/quality`. Six of seven components work; `/quality` fails and takes `/all` with it.
Three workarounds were tried and all failed, including downgrading `confection` (refused —
**spaCy 3.8.14 itself pins `confection<2.0.0,>=1.3.2`**, so the older confection that would accept
lists is excluded by spaCy). The annotations are **still** `Tuple[int, int]` on `main`
(`src/textdescriptives/components/quality.py` lines 370 and 372, read via `gh api ... ?ref=main`).
An issue search returned 4 issues, all closed, none matching. Our note concludes:
*"[INFERENCE] This defect appears unreported; the repo shows 0 open issues."*

Also unknown: whether a release will ever ship. PyPI latest is **2.8.4, 2024-12-16**; the repo is being
touched (commits through 2026-05-05) but the recent commits are **documentation-only**, so fixes are
not reaching PyPI.

**Why it matters.** `ARCHITECTURE.md` §6 **adopts** `textdescriptives` 2.8.4 for the readability block
(Flesch, Flesch-Kincaid, SMOG, Gunning Fog, Coleman-Liau, LIX, RIX) plus descriptive stats and POS
proportions, and `CAPABILITIES.md` §(deps) calls it "verified working." Meanwhile
`research/design-hybrid.md` §(deps) and `research/design-wrap.md` say the opposite — *"textdescriptives
is excluded"* / *"Rejected"* — on exactly these grounds. **The project currently holds both positions.**
Whether the upstream defect is reported/fixed decides whether we (a) adopt with a pinned six-component
workaround plus a smoke test, (b) fork, or (c) drop it and hand-write the readability formulas. A
19-month release gap against 8 spaCy releases is the maintenance signal we would be betting on.

**Already tried.** Local install and per-component isolation; three workarounds; `gh api` on releases,
commits, file contents at `main`, and `search/issues`. We did not search forks, PRs, or the maintainer's
public statements, and we did not check for a 2.8.5+ or a compatible alternative package.

**A good answer looks like.** An issue/PR number (or confirmation none exists); the current PyPI latest
version and whether it fixes the `Tuple[int,int]`/confection incompatibility; whether a maintained fork
exists; and if not, which maintained, permissively-licensed Python package computes the same readability
formulas against a spaCy `Doc`.

---

### A7. Is `asent` maintained, and is it a better negation-aware sentiment component than raw VADER?

**What is unknown.** `05` §6.3 verifies `asent` working on spaCy 3.8.14 and demonstrates the one thing
we care about: on `"I am not very happy with this terrible service."` it scored `happy` at **−2.21**
because it applied the negation and the intensifier — i.e. the negation-scope-aware scoring a bag-of-
words dictionary cannot do, already implemented. But the note ends: *"[UNKNOWN] I did not capture
asent's PyPI version/last-release date (my package sweep did not include it); GitHub push date
2025-10-20 is the freshness evidence I have."* Licence recorded as MIT, 115 stars, 0 open issues.

**Why it matters.** `METRICS` §2.3b adopts **VADER (MIT)** for short-text valence, explicitly because
it is rule-based and fully deterministic. `asent` is a VADER-derived spaCy component that additionally
handles negation, which `02` §3.2 and `03` T-3 both identify as the single hardest failure of
dictionary sentiment on marketing copy (*"never worry again"*, *"no hidden fees"* read positive). If
asent is maintained and its ruleset is auditable, it may be the better choice for the same slot at the
same licence. If it is not maintained, we vendor VADER and implement negation scoping ourselves from
the `dep_=="neg"` subtree recipe in `05` §4.6.

**Already tried.** Local install and a single probe sentence. No PyPI metadata pull, no release history.

**A good answer looks like.** asent's PyPI latest version + release date + licence, and whether its
negation/intensifier ruleset is documented well enough to be frozen and audited. A published
comparison of asent vs VADER agreement would be a bonus, not a requirement.

---

### A8. Is there any published accuracy figure for rule-based passive / imperative / hedge detection in English?

**What is unknown.** `05` §4.1 measured our own recipes against a **22-case hand-built probe**:
questions 0/22 mismatches, imperatives 1/22, passive 2/22. The note is explicit about what that is
worth: *"This is a small hand-built probe, not a benchmark. It establishes failure modes, not
population accuracy. [INFERENCE: real accuracy on our corpus is [UNKNOWN] until we label a sample of
actual brand copy.]"* For hedging specifically, §4.7: *"I could not verify any published hedging
accuracy for this approach. [UNKNOWN]"*

The identified failure modes are all still unquantified:
- **Verbless headline passives** (`"Made in Italy."`, `"Built for teams."`) are missed. A proposed
  `sent.root.tag_=="VBN"` + no-subject fragment rule is **untested for false positives**.
- **Reduced/participial passives** (`"The data collected last year shows growth."`) are missed by
  design; a proposed `tag_=="VBN" and dep_ in ("acl","amod")` rule is **unvalidated for precision**.
- **Adjectival passives are false positives** (`"The door is closed."` parses identically to a true
  passive). `05` §4.2 calls this *"an irreducible ceiling on passive-voice precision, not a bug we can
  engineer around"* and notes brand copy is full of "is designed / is built / is trusted".
- **`"Get started today."`** — one of the most common CTAs in existence — is missed, because the tagger
  makes `started/VBD` the ROOT.
- `00b` §2 separately found a confirmed **false positive**: `"Why wait?"` classified imperative
  (fixed by excluding `?`-final and wh-word sentences).

**Why it matters.** `METRICS` §2.2 ships passive rate and imperative rate as the syntactic stance axis
and `ARCHITECTURE` §5 makes them the *required* second axis. `METRICS` also commits to shipping passive
voice *"with a documented precision caveat."* We cannot currently put a number in that caveat. If a
published benchmark exists, the caveat becomes quantitative; if genuinely none exists, that is itself a
reportable finding and it hardens the case for the internal labelling exercise (`C-16`: n≥400 labelled
brand-copy subset).

**Already tried.** 22-case local probe; spaCy docs; nothing from the literature. `05` §4.7 states
there is no spaCy annotation for hedging at all — hedging must be a lexicon filtered by POS/dep, and no
accuracy figure for that construction was found.

**A good answer looks like.** Any published precision/recall for dependency-rule passive-voice
detection in English (especially handling participial and verbless passives), for imperative/directive
detection, or for hedge/uncertainty detection (the CoNLL-2010 hedge-detection line and its successors
are the obvious place). Domain matters: figures on web/marketing/advertising copy are worth far more
than newswire.

---

### A9. Is there any evidence that adding parser/syntactic features improves measurement of style or voice?

**What is unknown.** `03` §6 is a sustained negative finding and §9 item 10 states it flatly:
*"Whether adding parser/syntactic features improves psycholinguistic measurement — no evidence either
way in anything I read (§6.4). Parsers appear only in dictionary construction."*

Specifically: no study among the SLR's 43 combined LIWC with a parser, POS tagger or dependency
features (grep for `parser`, `syntac`, `part-of-speech`, `CoreNLP`, `dependency` returned no
methodological hits). Parsers appear only *inside* LIWC's own construction — CoreNLP was used to find
"high base rate exemplars" as dictionary candidates (`[LIWC22:L273–276]`) — never at scoring time.
`03` §6.4 concludes: *"Any claim that 'add a dependency parser and the scores get better' is
unsupported by anything I read."*

**Why it matters.** This is the product's central technical bet. The whole argument for spaCy over a
plain dictionary counter (`05` §3, `00b` §2, `ARCHITECTURE` §4) is that the dependency parse buys
passive/imperative/modality/negation-scope/verbless-fragment features that no dictionary can produce.
We have measured that those features **separate purpose-built samples cleanly** (`00b` §2: 80%
imperative vs 0%; 100% passive vs 0%) — but separating samples we wrote to be different is not
evidence that they measure anything a reader perceives, or that they add information beyond the
function-word rates. If someone has published on this, it either grounds the differentiator or forces
us to demote the syntactic axis to DESCRIBED.

**Already tried.** Exhaustive grep of the 43-paper SLR; the LIWC manuals; TP2010. `03` §6.4 explicitly
records that TP2010 gestures only at n-grams as the future direction (`[TP2010:L673–678]`).

**A good answer looks like.** Any study that adds syntactic/dependency features on top of lexical
counts and reports incremental validity (ΔR², Δaccuracy, incremental correlation) against a *measured
outcome* — register/formality classification, authorship attribution, perceived-style ratings,
persuasion or engagement. Stylometry and register-variation literature (Biber's multidimensional
analysis, formality classification, readability-beyond-surface-features) are the likely homes. A
documented absence is also a usable answer.

---

### A10. Have the readability formulas we ship ever been validated on marketing/web copy, or on short texts?

**What is unknown.** `03` §1.10 and §9 item 9: *"no readability tool (Flesch, Coh-Metrix as a tool,
SMOG, Dale-Chall) is inventoried or assessed"* in the SLR — it mentions readability only as a *future
opportunity*; Coh-Metrix appears only as a bibliography entry in TP2010. §9 item 9: *"Readability
tooling — no source in this corpus assesses any readability metric. Must be sourced elsewhere."*

So we have **zero** sourcing for the readability block, in either direction: no validation, no
criticism, no minimum-length guidance, no evidence about behaviour on fragments and headline stacks.

**Why it matters.** `ARCHITECTURE.md` §4 and §6 ship seven readability metrics via `textdescriptives`
(Flesch, Flesch-Kincaid, SMOG, Gunning Fog, Coleman-Liau, LIX, RIX). Two of our own measured findings
make them suspect on this register: (a) every one is a function of **words per sentence**, and `00b` /
`METRICS` §7 measured WPS off by **2× on CTA stacks and 27× on a hero section** because the parser
merges newline-separated fragments; (b) most are also a function of **syllables or long-word share**,
and the hyphenation choice moves long-word share by 13.97pp (A4). A metric family with no validation
source, built on our two most fragile inputs, is a candidate for removal from the shipped metric set.

**Already tried.** The SLR (exhaustive grep), all three LIWC manuals, TP2010. Nothing consulted from
the readability literature itself.

**A good answer looks like.** Whether any of these formulas has published validity evidence on
advertising/marketing/web copy; any published minimum-length or fragment-handling guidance; and any
published critique of applying grade-level formulas to non-prose (headlines, bullets, CTAs). If the
honest answer is "these were validated on school textbooks and military manuals and nothing else,"
that is the finding and it changes the metric set.

---

## B. Construct-validity claims we relayed without opening the primary source

`02` §Sources contains an explicit, honest list titled *"Sources I attempted and could NOT open
(recorded so nobody assumes they were consulted)."* The items below are drawn from it, prioritised by
whether the shipped deliverables lean on them.

### B1. Oc, Plangger, Sands, Campbell & Pitt (2023), "Luxury is what you say" — never opened

**What is unknown.** `02` §8.4 records the project's most consequential absence: *"I found no such
validation study for brand/marketing copy. The closest item in anything I opened is a bare reference in
the SLR's bibliography — Oc, Plangger, Sands, Campbell, & Pitt, 'Luxury is what you say: Analyzing
electronic word-of-mouth marketing of luxury products using artificial intelligence and machine
learning,' Psychology & Marketing (2023) ... and note that eWOM is consumer-generated text, i.e. it has
individual authors and therefore does not address the ghostwritten-corporate-text problem at all.
I did not open that paper."* No DOI is recorded in our notes.

**Why it matters.** `CAPABILITIES.md` §178 frames the open question precisely — *does a brand's own
long-form copy predict perceived voice?* — and `14-web-verified-additions.md` §4 item 1 makes it the
project's #1 external question, because Xu et al. (ICWSM, doi:10.1609/icwsm.v10i1.14733) found brand-
authored copy is the **weakest** of three signals (R² ≈ 0.10 vs ≈0.25) and measured it on 14-word
tweets. Oc et al. is the one named, unopened candidate that might bear on it. Its expected verdict is
"does not close the gap, because eWOM is consumer-authored" — confirming that is worth doing, because a
mistaken belief that it *does* close the gap would license the product's premise on a false basis.

**Already tried.** Known only as a bibliography line at `2503.05992v2.txt:L2226–2228`. Never fetched.
No DOI resolved.

**A good answer looks like.** The DOI, the unit of analysis (brand-authored vs consumer-authored text),
the outcome measured, and effect sizes. Plus, more broadly: any peer-reviewed study where *brand-
authored* copy predicts an independently measured perception outcome, with effect sizes.

---

### B2. Gunsch, Brownlow, Haynes & Mabe (2000) political-advertising pronoun/tense finding — never opened

**What is unknown.** `02` §1.4 calls this *"the single most transferable finding in the paper for
brand-voice work"* and it is relayed **entirely second-hand from TP2010** (`TP2010:L331–336, L348–354`):
more self-references (I, we) in positive political ads; more other-references (he, she, they) in
negative ads; present/future tense in positive ads, past tense in negative ads. `02` §Sources lists
Gunsch et al. (2000) among the studies **"not opened. Everything reported about them here is TP2010's
second-hand characterisation, and effect sizes for all of them are UNKNOWN."** Our notes record no
venue and no DOI for it.

**Why it matters.** This is the project's **only** tier-2 (labelled-inference) citation. `02` §8.2(2)
and §8.3 both use it as the licensing citation for the one interpretive statement the tool is allowed
to make: *"Higher first-person plural relative to second person is consistent with a more brand-centric
than customer-centric stance (cf. Gunsch et al. 2000 on political advertising; not validated on product
copy)."* The same citation carries the third-person-plus-past-tense "attack posture" reading in
§8.2(4). If the primary does not say what TP2010 says it says, or if the effect is tiny, the tool's
single permitted inference loses its footing and must either be dropped or re-sourced.

**Already tried.** TP2010 read in full. The primary was never located — we do not even have its venue.

**A good answer looks like.** Full citation and DOI; confirmation that the pronoun and tense patterns
are as TP2010 describes; sample size and effect sizes; and whether the ads were coded automatically or
by hand. Also worth knowing: has anyone replicated it on commercial (non-political) advertising?

---

### B3. Newman, Groom, Handelman & Pennebaker (2008) sex-differences meta-analysis — never opened

**What is unknown.** Relayed from `TP2010:L601–611` as a meta-analysis of **14,000 text samples**:
males higher on large words, articles and prepositions; females higher on social words and pronouns
including first-person singular and third-person; "large effect sizes" for swear words, feeling words
and present-tense verbs. Listed in `02` §Sources among the not-opened studies with **effect sizes
UNKNOWN**. TP2010 itself flags the open question: *"An open research question remains what it means if
a participant uses sex atypical language."*

**Why it matters.** `02` §5.1 draws a load-bearing inference from it: *"the same function-word bundle
(articles + prepositions + big words, i.e. high CDI/Analytic) is simultaneously labelled 'male,'
'educated/higher social class,' and 'analytical.' A brand-voice tool that scores copy high on Analytic
is inseparably scoring it on a male-coded, high-SES-coded register. That is a live fairness risk, not a
hypothetical one."* And §8.2(5) escalates it to a discrimination-exposure warning if the tool ever
scores people rather than texts.

Our shipped primary metric **is** the CDI (`METRICS` §2.1). So this is not an abstract concern: any
fairness caveat we publish about the formality axis rests on a paper nobody here read, plus
Pennebaker et al. (2014)'s own correlates (higher college board scores, more parental education, being
male) which we *did* verify from the open-access PLOS ONE article. Before that caveat appears in a
client-facing document it needs a real source and real magnitudes — under-stating it is a fairness
failure, over-stating it is an unsupported claim.

**Already tried.** TP2010 only. Primary never located; no venue or DOI recorded in our notes.

**A good answer looks like.** Full citation and DOI; the actual effect sizes (Cohen's d) for articles,
prepositions and long words by author gender; and — most useful — any published work on demographic
confounds or bias in *formality/analytic-style* metrics specifically.

---

### B4. Ireland & Pennebaker (2010) full text — which nine function-word categories? — plus Han et al. (2023)'s twelve

**What is unknown.** Two connected provenance gaps:

- `02` §Sources: *"Ireland & Pennebaker 2010 full text — PsycNET page did not render; CiteSeerX link
  had an invalid TLS certificate. Working from the PubMed abstract only, so the 9 category names are
  not individually verified (the abstract says '9 function word categories (e.g., articles, personal
  pronouns)' without enumerating them)."* Citation: JPSP 99(3), 549–571, DOI 10.1037/a0020386,
  PMID 20804263.
- `02` §5.4 documents that the category set is **not standardised**: PMC12314800 prints an
  **8**-category composite; PMC11349046 a **9**-category one; PMC5018199 an **11**-category variant
  splitting personal pronouns into I/we/you. The vendor page concedes *"there are many ways that LSM
  can be calculated."* The per-category formula and the `0.0001` anti-divide-by-zero constant we *did*
  verify verbatim from PMC12314800 and PMC11349046.
- `03` §9 item 4: the SLR's [S24] — **Han, Y. et al. (2023), "Cross-status communication and project
  outcomes in OSS development: A language style matching perspective," EMSE 28(3):78** — uses **12**
  LIWC categories, and *"the LSM formula is UNKNOWN from this source."* `03` calls it *"the most
  directly reusable brand-voice-consistency method and I could not obtain its definition."* Not
  retrieved.

**Why it matters.** `research/design-hybrid.md` §11.4 ships this method under our own name, **FSA
(function-set alignment)**, deliberately *not* called LSM precisely because values are not comparable
across papers. That is the right call — but the inventory we freeze should be a documented,
provenanced choice, and right now we cannot say which nine categories the originating study used.
Han et al. is additionally the closest published precedent for applying the method as a *group-vs-group
style-similarity* measure, which is structurally our One-to-Many product shape.

**Already tried.** PubMed abstract (verbatim), Crossref metadata, three PMC articles that print the
formula, the vendor help page (formula rendered as an image, unquotable). Neither full text obtained.

**A good answer looks like.** The nine category names as enumerated in Ireland & Pennebaker (2010);
Han et al. (2023)'s twelve plus the exact formula they used; and any statement about whether variants
are numerically comparable.

---

### B5. Minimum text length for a stable LSM/FSA score

**What is unknown.** `02` §5.4 and §8.2(10) item 6, verbatim: *"Word-count/length sensitivity:
UNKNOWN. I did not find a stated minimum text length for LSM. For the summary variables liwc.app says
short texts return missing, but I found no equivalent LSM threshold."* And: *"Minimum text length for a
stable LSM: UNKNOWN. Must be established empirically on our own corpus before shipping. Function-word
rates on a 12-word headline are extremely unstable."*

**Why it matters.** This is a build blocker for a shipped metric. Our `N_req` arithmetic
(`nreq_table.md`, `cdi_nreq.py`) derives thresholds for the CDI (654 words) and per-variable rates
(nothing clears at 300; `AllPunc` first at 336) from a multinomial error model with measured
overdispersion K = 1.26. **FSA is a different estimator** — a mean of per-category
`1 − |a−b|/(a+b+ε)` terms, which is a ratio of differences of noisy rates and is not covered by that
model. `METRICS` §4 enforces gates in code; FSA currently has no derived gate. Note our own arithmetic
may well be the better answer here, but if published length-sensitivity work exists it is both a
cross-check and a citation.

**Already tried.** The vendor LSM help page (states no threshold), three PMC articles, the Ireland &
Pennebaker abstract. Neither full text obtained.

**A good answer looks like.** Any published length-sensitivity or reliability-by-length analysis for
LSM (or for function-word rate estimation generally): a stated minimum, a stability curve, or a
split-half reliability by text length. "No published threshold exists" is a usable answer and would
mean our own derivation stands alone and must be documented as such.

---

### B6. Newman et al. (2003) full text — is the 61% / 67% accuracy out-of-sample?

**What is unknown.** `02` §6.2, verbatim: *"UNKNOWN: the exact per-study N's, whether the 61%/67% are
cross-validated or in-sample, the base rates, and Cohen's d per marker. I could not access the full
text (paywalled; two mirror attempts returned HTTP 403). This is a real gap: I could not verify whether
the reported accuracy is out-of-sample. Treat 61%/67% as the published headline figures, provenance of
the validation scheme unverified."* Citation: *Personality and Social Psychology Bulletin* 29(5),
665–675, DOI 10.1177/0146167203029005010, PMID 15272998.

**Why it matters — and what it does *not* change.** The decision to refuse Authentic is **settled and
not in question**. What is in question is whether a *published-facing justification* is defensible.
`METRICS` §3.2 refuses Authentic outright, and `02` §8.2(9) uses the 61%/67% figures as the core
argument (*"11 points above chance"*). `METRICS` §8b separately lists the Newman-`Authentic` r ≈ 0.22
under **"NOT independently verified — should be checked before appearing in anything client-facing."**
If 61%/67% turn out to be in-sample, the true out-of-sample number is *lower* and our refusal gets
stronger; if they are cross-validated, we can state them without a hedge. Either way we stop quoting a
number whose validation scheme we could not establish.

**Already tried.** Publisher abstract page and PubMed abstract (both quoted verbatim); full text
paywalled, two mirrors returned HTTP 403.

**A good answer looks like.** Per-study N, base rates, whether the classification accuracy is
cross-validated or in-sample, and per-marker effect sizes. Any later replication or meta-analysis of
linguistic deception detection accuracy would be equally useful.

---

### B7. Published out-of-vocabulary / lexicon-coverage rates on advertising or marketing corpora

**What is unknown.** `02` §8.1: *"UNKNOWN: LIWC's `Dic` coverage rate on marketing copy. Nobody has
measured it that I found. ... Brand names, product SKUs, and trademarked terms will be out-of-
dictionary. This is measurable locally and should be measured before shipping anything."* Reference
points we do have: LIWC-22 claims 80–90% coverage generally; NYT sits at 80.34%; SE text ran ~66%
(`03` T-1); and `03` §4.5 found Huckleberry Finn's un-normalised `Dic` was **66.97**, i.e. dialect and
non-standard orthography produce the same coverage signature as jargon — which our note reads as
predicting that *"product names, SKUs, camelCase, hashtags, emoji and invented brand words will push
`Dic` into the same danger zone."*

**Why it matters.** We are LIWC-free, so `Dic` as a LIWC variable is gone — but the underlying question
transfers directly to every lexicon we do ship. `METRICS` §2.3b adopts **LabMT** (10,222 words, CC BY
3.0), **VADER** (MIT), and pending-licence **concreteness** norms (~40k lemmas). Each has a coverage
rate on brand copy that we have never measured or sourced, and coverage is the cheapest available
domain-mismatch alarm (`03` R-11). If typical coverage on advertising copy is in the 60s, every
lexicon-based metric needs a coverage gate and a reported coverage figure, exactly as `C-6` demanded
for `Dic`.

**Already tried.** The SLR, all three LIWC manuals. Never measured locally, and no external figure
found for marketing copy.

**A good answer looks like.** Any published dictionary/lexicon coverage or OOV rate on advertising,
marketing, e-commerce or brand-authored corpora — for LIWC, LabMT, VADER, concreteness norms, or any
comparable resource. Related and equally useful: `14-web-verified-additions.md` §4 item 5 already asks
for a per-category correlation between an open lexicon and LIWC on marketing copy; coverage is the
distinct, prior question.

---

### B8. The remaining second-hand relays from TP2010 — worth one sweep, low individual stakes

**What is unknown.** `02` §Sources lists these as **not opened**, with all effect sizes UNKNOWN;
everything reported about them is TP2010's characterisation: Sexton & Helmreich (2000);
Simmons et al. (2005, 2008); Slatcher, Vazire & Pennebaker (2008); Kowalski (2000);
Holmes et al. (2007); Pennebaker, Mayne & Francis (1997); Pasupathi (2007); Bond & Lee (2005);
Hancock, Curry, Goorha & Woodworth (2008); Zhou et al. (2004); **Pennebaker & King (1999)**;
Rude et al. (2004); Stirman & Pennebaker (2001). Also recorded: **Karan, Rosenthal & Robbins (2019)**
(DOI 10.1177/0265407518795336) — abstract reconstructed from the OpenAlex inverted index, *"numeric
effect size not in the abstract; full text not accessed"*; and **Edwards & Holtzman (2017)**
(DOI 10.1016/j.jrp.2017.02.005) — the r = .13 / k = 21 / N = 3,758 figures come from the **OSF
preprint** abstract, because ScienceDirect returned HTTP 403, so they are not from the version of
record.

**Why it matters.** Almost all of these support **refusals** in `METRICS` §3 and `02` §8.2, so a relay
error would be *conservative* — which is why this is one low-priority sweep rather than eight
questions. Two exceptions are worth naming: **Pennebaker & King (1999)** is the source of the premise
that function-word style is a stable individual-difference trait, which is the load-bearing assumption
in `02` §8.1's argument that ghostwritten, committee-edited copy has no single style — i.e. it
underpins the whole demotion from psychological to stylometric framing. And **Edwards & Holtzman
(2017)** is a preprint-vs-version-of-record provenance issue on a number we quote.

**Already tried.** TP2010 read in full; several abstracts pulled via Crossref / OpenAlex / PubMed /
OSF APIs. Full texts not obtained.

**A good answer looks like.** For Pennebaker & King (1999): full citation, DOI, and the actual
test-retest / cross-context stability coefficients for function-word style. For Edwards & Holtzman:
confirmation that the version-of-record figures match the preprint. For the rest: a spot-check that
TP2010's direction-of-effect characterisations are accurate, and effect sizes where cheaply available.

---

## C. Methodology-review items flagged as absent from their source

### C1. Published length-stability evidence for function-word rate estimation

**What is unknown.** `03` §T-12 and §9 item 1: *"an authoritative numeric minimum for LIWC category
stability is UNKNOWN. Defensible anchors are 100 words (LIWC-22's own corpus floor) and 600–1,200
words (a different tool's published advice). Do not invent a threshold and attribute it to a source."*
The vendor help page publishes **no numeric minimum** — only that summary variables return missing on
very short text. The 600–1,200 figure is IBM Personality Insights' (a different, now-discontinued
tool), relayed via Calefato & Lanubile. `03` §T-12 adds our own arithmetic: at 100 words the
measurement grid is 1.0pp against an `emo_anger` population mean of 0.13% (SD 0.23) — ~4 SD per matched
word.

**Why it matters.** We did not stop at the gap: `00c`, `verify-min-text.md` and `nreq_table.md` derive
**our own** per-variable thresholds from the published norm table plus a multinomial error model —
nothing clears at 300 words, `AllPunc` first at 336, CDI at 654, between-brand comparison ~25,000
words per brand per channel. `METRICS` §4 enforces these in code. So this is no longer a blocker; it is
a **claims** question. Those thresholds are stricter than anything in the literature and a client will
ask why. External corroboration (or a published contradiction) changes how we defend them, and a
published stability curve would let us state a reliability figure rather than only a refusal threshold.

**Already tried.** All three LIWC manuals, the vendor help page, the SLR (exhaustive grep for
`length`, `too short`, `minimum`, `number of words`, `word limit` — the SLR is silent), Calefato &
Lanubile. Note `14-web-verified-additions.md` §1.4 already found one independent anchor: the Personal
Values Dictionary (doi:10.1002/per.2294) required *"a minimum of 200 words used across all"* — an
independently chosen floor in the same regime.

**A good answer looks like.** Any published reliability-by-length or minimum-length analysis for
function-word rates or dictionary category rates: split-half reliability curves, a stated floor with a
derivation, or a stability analysis on short text. A documented absence lets us say "no published
standard exists; here is ours, derived as follows."

---

### C2. Does aggregate-then-score equal score-then-average for rate metrics on length-heterogeneous copy?

**What is unknown.** `03` §T-16 and §9 item 6: *"Whether aggregate-then-score ≡ score-then-average for
LIWC on length-heterogeneous brand copy. One 'negligible' datapoint exists for a different tool.
UNKNOWN, must be measured."* The SLR never discusses aggregation level at all, while its own studies
silently mix levels (4 committers; developer groups; 3 countries; thousands of pooled documents). The
one empirical datapoint is Calefato & Lanubile's internal test on **TwitPersonality** — user-wise vs
post-wise *"differences ... when present, are negligible"* — and `03` warns: *"That is one tool, one
corpus, no numbers — do not generalise it."*

Our own arithmetic says they cannot be equal in general: percentages are ratios, so mean-of-ratios ≠
ratio-of-sums unless documents are equal length, and *"with a 12-word tagline and a 3,000-word
whitepaper, per-document averaging gives the tagline 250× the per-word weight."*

**Why it matters.** `C-13` requires the aggregation level to be decided, documented and recorded per
record, and requires the API to reject mixed comparisons — but the **magnitude of the delta is
unquantified**, so we cannot say whether the choice is cosmetic or dominant. Brand corpora are the
worst case for this: taglines and whitepapers in the same corpus. This is measurable locally, but a
published treatment would give us a principled default rather than a coin flip.

**Already tried.** SLR (exhaustive grep for `aggregat`, `per-author`), LIWC manuals (they made the
choice deliberately but never compared), Calefato & Lanubile §4.1.4.

**A good answer looks like.** Any published comparison of document-level averaging vs corpus-pooled
(token-weighted) rates for text-derived rate metrics, with a magnitude; or established guidance from
corpus linguistics on normalising rates across documents of unequal length.

---

### C3. Hergueux & Kessler (2022), CHI — the LIWC-vs-VADER agreement magnitudes

**What is unknown.** `03` §1.3, §5.0 and §9 item 3: the SLR's [S9] *"performed a comparison of LIWC's
sentiment analysis performance with another model, NLTK VADER, and found them to be perform
comparably"* — **no numbers are given**, and the SLR itself attaches the caveat that this *"was not a
formal evaluation of LIWC itself."* Our note: *"The degree of agreement is UNKNOWN from this source."*
Not retrieved. Same study is the one flagged in the SLR's Table 9 for *"Limited sentiment analysis
capabilities on informal communications."*

**Why it matters.** `METRICS` §2.3b **ships VADER** for short-text valence, and `12-dossier-
reconciliation.md` §3.6 records why (MIT, rule-based, fully deterministic, tuned for short text with
emoji/punctuation/capitalisation). Any published figure for how VADER agrees or disagrees with a
dictionary approach — and the finding that it is weak on informal communication — bears directly on how
we characterise that metric's uncertainty and on whether it needs a length or register caveat.

**Already tried.** SLR read in full; the primary was not retrieved.

**A good answer looks like.** Full citation and DOI; the actual agreement statistic between LIWC and
VADER, on what corpus, against what ground truth. Any independent VADER validation on marketing,
advertising or e-commerce copy would be worth more.

---

### C4. Van Mil, Rastogi & Zaidman (2021) — the other side of an unresolved contradiction

**What is unknown.** `03` §1.4, §5.6 and §9 item 2: the SLR reports that *"[S19] finds the two tools to
produce consistent results, [S8] points out a noticeable level of disagreement"* between LIWC and IBM
Personality Insights, and **neither quantifies nor adjudicates**. We resolved it from [S8]'s side only
(Calefato & Lanubile: inter-tool Pearson r ≈ .05–.34, most ≤ .10, several negative; GS–LIWC
extraversion r = **−0.325**). [S19] — *"Promises and Perils of Inferring Personality on GitHub,"*
ESEM, **DOI 10.1145/3475716.3475775** — was **not retrieved**; *"Its agreement statistics are UNKNOWN,
so the [S19]/[S8] contradiction is resolved only from [S8]'s side. This is a real gap: I have one
side's numbers."*

**Why it matters.** Modest and bounded. We refuse personality scoring entirely (`METRICS` §3.4 refuses
Aaker/brand personality), so no metric depends on this. What depends on it is `C-9` (triangulate with
≥2 independent lexicons; report `indeterminate` on disagreement) and the general claim that
psycholinguistic tools disagree out of domain — a claim currently supported by one paper's numbers
against another paper's unread contrary conclusion. It is a single fetch and it either closes or
sharpens a stated contradiction.

**Already tried.** SLR read in full. Primary not retrieved.

**A good answer looks like.** The actual agreement statistics in Van Mil et al. (2021), and enough
detail to say whether the [S19]/[S8] contradiction is a real disagreement or an artefact of different
corpora, tools versions, or agreement measures.

---

### C5. Calefato & Lanubile figures against the TOSEM version of record

**What is unknown.** `03` §5.6 and §9 item 11: *"I have not verified any figure in §5.1–5.3 against the
published TOSEM version of record; all quotations are from the arXiv v2 preprint PDF (extracted locally
with `pdftotext -layout`)."* Version of record: ACM TOSEM 31(3), **DOI 10.1145/3491039**; preprint
**arXiv:2110.05035v2**.

**Why it matters.** Provenance only, but these are load-bearing numbers: they justify `C-9`
(triangulation), `C-19` (no single summary score), and the "out-of-domain performance is far from
acceptable" claim that appears in the deliverables' framing. The specific figures at risk are Table 5
(inter-tool r), Table 6 (MAE/RMSE, including LIWC's openness MAE **2.643** on a 1–5 scale), the Phase-2
replication odds-ratio flips (conscientiousness 0.77 vs 1.05; extraversion 1.31 vs 0.94), and the
LIWC2007-vs-2015 internal test (r **.92–.97**). Preprint-to-VoR drift in tables is common enough that a
client-facing citation should rest on the published version.

**Already tried.** arXiv v2 PDF fetched and extracted locally; the arXiv API used only to resolve the
identifier. The TOSEM version was never accessed.

**A good answer looks like.** Confirmation (or correction) of Tables 5 and 6 and the Phase-2 odds
ratios against the TOSEM version of record, plus the final page/table numbers for citation.

---

### C6. Does stopword removal measurably degrade function-word-based measures?

**What is unknown.** `03` §4.2 and §9 item 7: Calefato & Lanubile's pipeline included **NLTK stopword
removal** before running LIWC, and our note flags this as *"dangerous and, [INFERENCE], probably a
defect in that study"* — NLTK's stopword list *is* essentially the function-word inventory, which is
~55% of all words and the substrate of every pronoun/article/prep/auxverb/conj/negate category as well
as Analytic and Clout; removing it also changes every percentage denominator. LIWC reported the worst
MAE of the four tools on openness (2.643). Our note is careful: *"I cannot prove causation, but
stopword removal ahead of a function-word-dependent tool is a plausible contributor. UNVERIFIED — the
paper does not test the pipeline's effect on LIWC scores."*

**Why it matters.** `C-10` is a hard Tier-A constraint (never stopword-filter, lemmatise or stem
input), currently justified by mechanism plus this one circumstantial data point. Confirmation would
turn a mechanism argument into a citable measurement — useful because `C-10` is exactly the kind of
constraint a well-meaning engineer "optimises away," and a golden-file test is easier to defend with a
published number behind it. Low stakes: the constraint is correct either way and is cheap to
demonstrate locally.

**Already tried.** Calefato & Lanubile §4.3 read; the paper does not test it. Nothing else consulted.

**A good answer looks like.** Any published measurement of what stopword removal (or lemmatisation, or
stemming) does to function-word rates or dictionary category scores — an ablation, a preprocessing
sensitivity study, or a methods paper warning against it.

---

## D. Discarded as closed or no longer decision-relevant (24 items)

Recorded so nobody re-opens them.

**Closed by project decisions the brief names as settled:**
1. LIWC's exact `WC` / tokenization rule (`05` §8.4, §8.8 — UNKNOWN from the manuals). Numerical
   parity with LIWC is refused by design; `METRICS` §7 states our numbers are not LIWC numbers.
2. LIWC-22 licensing terms and pricing (`02` §8.5, `03` §9 item 8 — UNKNOWN). No licence will be
   bought; `12` §4.2 additionally argues acquisition worsens the legal position.
3. Which LIWC dictionary generation the Receptiviti API serves; whether custom norming applies to
   proportional measures; whether a desktop/CLI commercial licence exists at any price; the commercial
   licence text (`09` §5.1 — four vendor-only questions). All conditional on a purchase that will not
   happen.
4. LIWC-22 vs LIWC2015 correlations for the **summary** variables on brand-like text (`03` §9 item 5).
   The four summary variables are refused.
5. LIWC's `Dic` variable specifically, its 65% gate and its KR-20 reliability table as a gating
   mechanism (`03` T-20, C-3, C-6). We ship no LIWC categories. The *coverage* question survives, in a
   general form, as **B7**.
6. `Unique` / type-token ratio being LIWC2001-only (`03` §6.3). Superseded — `METRICS` §2.3b ships
   MATTR/MTLD and explicitly forbids raw TTR.
7. NRC EmoLex's suitability, and the NRC lexicon's terms behind `nrclex` (`03` §1.2, `05` §6.3 —
   both UNKNOWN). NRC is already ruled non-commercial in the lexicon licensing table.
8. IBM Personality Insights' 600–1,200-word recommendation (`03` T-12). The tool is discontinued and
   the figure was only ever an anchor for a threshold we since derived ourselves.

**Superseded by measurements we already made:**
9. Published words-per-second throughput for the 3.8 English models (`05` §1.5 — UNKNOWN from every
   source). We measured ~8,646 tok/s for full `sm` on real prose, stable across three corpora.
10. `n_process` crossover point (`05` §2.6 — UNKNOWN). Locally measurable; `n_process` was slower every
    time and the design does not use it.
11. `stanza` throughput and `en_core_web_trf` throughput (`05` §9 — both UNKNOWN). Locally measurable;
    neither is adopted.

**No longer relevant because the design settled the question:**
12. Whether a maintained spaCy component exists for multi-category lexicon counting (`05` §6.4 — the
    universe.json fetch was truncated, so the "no" is non-exhaustive). Settled: `05` §5.11 shows the
    counting layer is ~40 lines and verified working; we write it.
13. Whether a Matcher pattern on a custom extension attribute (`{"_": {...}}`) can be made to work
    (`05` §5.8 — `TypeError: an integer is required`, cause not isolated). The design does not use it.
14. `en_core_web_hftrf` 3.8.1's accuracy scores (`05` §1.6 — UNKNOWN, no table in the release body).
    Only relevant under a torch-pickle/safetensors security policy we do not have; it is built from an
    *older* underlying model (trf 3.6.1) anyway.
15. `spacy-wordnet` and `spacy-huggingface-pipelines` compatibility with spaCy 3.8.14 (`05` §6.1 —
    both UNKNOWN). Neither is in the dependency inventory.
16. `textdescriptives/quality`'s output metric names (`05` §7.3 — UNKNOWN, could not instantiate).
    `/quality` is not used; the component-level breakage survives as **A6**.
17. `textdescriptives.extract_df`'s signature (`05` §7.4 — UNKNOWN, docs page not opened). Resolvable
    locally in one command.
18. Stanford CoreNLP's GPL-3.0 licence decision (`05` §9). Real, but CoreNLP was not adopted; no
    decision is pending.
19. Gonzales et al. (2010) LSM→cohesion/performance effect magnitudes (`02` §5.4, §8.2(10) item 4 —
    UNKNOWN). The design already commits to promising no predictive power; a magnitude changes nothing.
20. Karan, Rosenthal & Robbins (2019) numeric meta-analytic effect size for we-talk (`02` §1.2 —
    UNKNOWN). We refuse the "we = communal/warm" reading outright; and the "look at reviews/UGC
    instead" implication is already carried by the verified Xu et al. finding.
21. The SLR's internal inconsistency on which study raised non-native-speaker bias ([S27] in Table 9
    vs [S7] in prose) (`03` §9 item 12). Our note itself calls it *"minor"*; it changes nothing.
22. LIWC's published minimum word count as such (`03` §9 item 1, vendor page publishes none). Reframed
    and kept as **C1** — the general, still-live question is external corroboration for *our* gates.
23. `spacy-readability` and `spacy-experimental` status (`05` §6.2). Not gaps — both were positively
    established as unusable (archived / spaCy 2.x-only; and `spacy<3.8.0` respectively) and both are
    listed REJECT in `ARCHITECTURE` §6.
24. `empath`'s PyPI-vs-GitHub licence ambiguity (`05` §6.2 — PyPI says `UNKNOWN`, GitHub says MIT).
    Moot: `00f` **measured** Empath failing on brand copy (`ship`→ocean, `cloud`→weather) and it is
    REJECT on merit, so the licence question never arises.

---

## E. One inconsistency inside the project that a researcher does not need to resolve

Noted here because it surfaced while checking closure, and it is ours to settle, not theirs:
`BRAND_VOICE_ARCHITECTURE.md` §4/§6 and `BRAND_VOICE_CAPABILITIES.md` **adopt** `textdescriptives`
2.8.4 ("verified working with spaCy 3.8.14"), while `research/design-hybrid.md` §(deps) and
`research/design-wrap.md` **exclude/reject** it on the `/quality` + `/all` failure. Both statements
trace to the same verified finding in `05` §7.2. **A6** is the external half of the question; the
internal half is a decision Valentin should make once A6 comes back.
