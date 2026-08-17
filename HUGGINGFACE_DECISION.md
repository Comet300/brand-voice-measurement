# HuggingFace Models — Decision

Date: 2026-08-06. Decides whether any HuggingFace model enters the brand voice instrument, and on
what terms. Synthesised from five measured research streams
(`research/_hf-architecture.md`, `research/_hf-determinism-licensing.md`,
`research/_hf-embeddings.md`, `research/_hf-formality-style.md`,
`research/24-huggingface-measured.md`) plus a judge ruling over the eleven surviving candidates.

Evidence tags carry over from the research notes: **STATED** (a primary source says it and someone
opened the source), **MEASURED** (computed on real text by us), **UNKNOWN** (not verified — do not
ship a number for it).

Every licence quoted below was read verbatim from the HuggingFace REST API, the raw model card, or
the upstream corpus page, and re-verified against the live source on 2026-08-06 while writing this
document. Every commit SHA is the one the API returned on that date.

---

> **ORCHESTRATOR VERIFICATION, added 2026-08-06.** I tested this document's one adopted model myself
> before accepting it. Both technical claims hold: hedgehog is **chunk-invariant** (23–24 cues across
> strides of 60/80/100/120 words) and it **does** see non-modal hedges `appears/seem/suggest` that
> `tag_ == 'MD'` cannot. Its licence is `mit`, but note **479 downloads and last modified 2022-03-30**.
>
> **The comparison this document does not make, and which decides it:** hedgehog against the
> hand-authored POS-aware lexicon already working in `prototype/stance_lexicon.py`. Our lexicon finds
> **strictly more in every test case** — it adds `generally, typically, tend, indicate` (core
> approximators and evidentials) while the model's only unique hit is `believe`, a stance marker rather
> than a hedge. So the conclusion "off the scoring path" is right, and the reasoning should be stronger
> than stated: **it is not merely unproven on-path, it is outperformed by an instrument we already own
> at zero dependency cost.**
>
> One correction to §3's reasoning: the judge called determinism the deciding factor "uniquely and in
> its favour". That is misattributed — **every** pinned local model tested was reproducible (thread
> counts 1/2/4/8 bit-identical, batch-size perturbation 7.6e-06). Hedgehog's real advantage is being
> **count-valued**, which is a chunk-aggregation property, not a determinism one. Only the first was
> ever scarce. Full measurements in
> [`research/24-huggingface-measured.md`](research/24-huggingface-measured.md) §2 and §8.

## 1. The verdict

**Adopt exactly one model, `jeniakim/hedgehog`, off the scoring path, as a validator for a
hand-built lexicon — and add nothing to the scoring path at all.** Determinism turned out not to be
the obstacle: pinned local CPU transformer inference is bit-exact across repeat runs, across
separate OS processes, and across thread counts 1/2/4/8, which is a stronger guarantee than the
"identical output over 5 runs" we currently claim for the `en_core_web_sm` we already ship. What
actually refuses these models is licence provenance, redundancy with the formality axis we already
measure, and a chunk-boundary artifact that in the metaphor case reaches 12.5 percentage points on
identical text against a between-document standard error of 0.487pp — a 26:1 artifact-to-signal
ratio, worse than the 13.97pp tokenization artifact this project has already fixed. Every model
that measures something our closed-class and dependency-parse features cannot reach fails licence
verification (`HiTZ/deberta-base-metaphor-detection-en` over a corpus whose own header reads "Free
for non-commercial use"; `AnnaWegmann/Style-Embedding` with no licence grant at all;
`TurkuNLP/web-register-classification-multilingual` over a corpus that "will be published soon"),
and the models with genuinely clean licence chains — `SamLowe/roberta-base-go_emotions` and
`Intel/polite-guard` — fail on construct, the latter by calling "Sign up now" impolite at p=0.991.
`jeniakim/hedgehog` survives alone, and for a narrow and specific reason: it is the only candidate
whose reported output is a **count** at **named token positions**, so a human can be handed the
twelve flagged words and audit them, chunk stride was measured not to move the number (12 cues at
every stride from 200 to 500 wordpieces), and a rate per 100 tokens is the same statistical object
we already ship and inherits our multinomial interval and length gates rather than needing a new
theory of pooled probabilities. That is an honest refusal with one narrow exception, and it is
worth more to a compliance officer than any of these scores would have been.

---

## 2. What our existing rule actually says, and whether it survives

### 2.1 The rule as written, and where it lives

The operative statement is in `EXPANSION_PLAN.md` line 13, listing the constraints the plan is
written inside: "**no provider API in the scoring path**". Immediately below it, at lines 17–27,
sits a correction note dated 2026-08-06 recording that the constraint *previously* read "no large
language model in the scoring path" and restating it as: "**no provider API in the scoring path;
local weights permitted if pinned by SHA with fixed batch size and recorded library versions.**"

**So the rule has already been corrected once, in the right direction, and the correction is
sound as far as it goes.** The justification for the original ban was always provider-side drift —
unannounced model updates, silent endpoint changes, mixture-of-experts routing nondeterminism —
and every one of those is a property of a hosted API, not of neural computation. The ban should
not extend by analogy to a local weight file, because a pinned local artifact has none of those
properties. There is no endpoint, no silent model swap, no routing.

### 2.2 The distinction that matters is PROVIDER API versus PINNED LOCAL WEIGHTS, not neural versus symbolic

The neural-versus-symbolic line cannot be defended, and the reason is in our own codebase.
`en_core_web_sm` 3.8.0's pipeline is `['tok2vec','tagger','parser','attribute_ruler','lemmatizer','ner']`.
`tok2vec`, `tagger` and `parser` are neural (thinc 8.3.13). **We already run neural inference in the
scoring path and the CDI depends on it**: every one of the eight closed-class rates in
`30 + article + prep − ppron − ipron − auxverb − conj − adverb − negate` comes off the tagger, and
every stance feature (`passive_rate`, `imperative_rate`, verbless-fragment rate) comes off the
dependency parse. `prototype/voiceprint.py` tiers `passive_rate` and `imperative_rate` as OBSERVED.
If "arithmetic on the text" were the criterion, those two would not be OBSERVED, and the criterion
as stated is inconsistent with the shipped instrument.

On the comparison itself, a SHA-pinned safetensors HuggingFace artifact is **better controlled than
what we already ship**:

| | `en_core_web_sm` (shipped) | pinned HF classifier |
|---|---|---|
| Neural | yes | yes |
| Determinism MEASURED | identical tags/deps/heads, 5 runs | **bit-exact** logits: 5 runs, 4 separate processes, thread counts 1/2/4/8 |
| Pinning granularity | a spaCy version (3.8.0) | a git commit SHA — finer |
| SHA-256 of weights verified at load | **not routinely done by us** | yes, where safetensors ships |
| Output type | **argmax over a discrete label set** | continuous probability, unless reduced |
| Cross-architecture / cross-BLAS stability | **UNVERIFIED by us** | UNVERIFIED by us |

There is no principled determinism line that admits the first column and excludes the second.

### 2.3 But there is one real asymmetry, and the restatement must keep it

spaCy's tagger reports an **argmax over a discrete label set**. A 1e-06 logit perturbation needs a
near-tie between two tags to change anything, so it almost never propagates. A transformer
*probability* is reported continuously, so the perturbation lands directly in the reported digits.
MEASURED over 672 scores (24 brand-copy-like sentences × 28 labels on
`SamLowe/roberta-base-go_emotions`): observed perturbation 2.14e-06, minimum distance to a rounding
boundary 2.51e-05, zero observed two-decimal flips, analytic P(flip) 4.29e-04 per score, roughly
one flip expected per 2,333 reported scores. If batch size and padding are pinned that probability
is **exactly zero**, not small, because the output is bit-exact and rounding cannot differ. If
batching is left unpinned, a profile reporting ~10 model-derived numbers recomputed quarterly hits
a two-decimal disagreement roughly once every ~230 profile recomputations — rare enough to be
invisible in testing, frequent enough to eventually surface in front of a customer, in a product
whose entire pitch is reproducibility.

### 2.4 Do our documents need correcting? Yes — the current correction is right but incomplete

`EXPANSION_PLAN.md`'s restatement stops at "local weights permitted if pinned by SHA with fixed
batch size and recorded library versions." That is necessary and insufficient: it says nothing
about the **output type**, which is where the real asymmetry lives, and as written it would admit
`TurkuNLP`'s 25 sigmoids and `go_emotions`' 28 probabilities. The rule should be restated in three
parts:

> **A neural component is admissible in the scoring path when and only when (i) the artifact is
> version-pinned to a git commit SHA and SHA-256-verified at load, (ii) inference is forward-only
> on CPU under a pinned batch-size, padding, dtype and tokenizer configuration, and (iii) the
> reported quantity is a count, a rate, or a discrete label — not a raw or pooled model
> probability. A continuous model probability requires an explicit, written reproducibility
> argument on top of (i) and (ii). Separately and unconditionally: no provider API in the scoring
> path, at any output type.**

That test admits `en_core_web_sm`, admits `hedgehog` (count-valued, and additionally MEASURED
stride-invariant), and correctly forces a harder look at anything reporting a pooled probability.

Three documents need edits, and none of them is a rewrite:

1. **`EXPANSION_PLAN.md` lines 13–27** — replace the two-part restatement with the three-part rule
   above. The existing note's determinism evidence should be upgraded: it cites bit-identity over 5
   runs and thread counts 1/2/4/8 with batch size perturbing logits by 7.6e-06 "invisible at 4
   decimal places". The stronger and now-verified claim is bit-exactness *cross-process* as well,
   with batch size and padding pinned so the perturbation is not small but absent. Do not settle
   for "invisible at 4 decimal places" when "exactly zero" is available for free.
2. **`THE_TOOL.md` §7 ("What it cannot do")** — three rows are correct in conclusion but rest on
   n=4 evidence that the later streams superseded, and should be re-cited so a reader lands on the
   stronger measurement. The "Neural emotion classification" row cites r = +0.982 with the CDI from
   four exemplars; the durable objection is construct and domain (Reddit-trained affect attribution
   on committee-edited persuasive copy, per-label F1 0.238 for annoyance, 0.372 for caring, 0.404
   for approval) plus 28 correlated probabilities against our ~6.75 effective dimensionality. The
   "Embedding distance from brand centroid" row cites 0.368 topic versus 0.232 style on a 2×2; the
   stronger figure is `all-mpnet-base-v2` picking a same-voice nearest neighbour for **1 of 12**
   documents against a ~45% chance baseline. The "transformer formality score" row is correct as
   written and should additionally record that our CDI matched or beat it against human ratings in
   all four Pavlick genres.
3. **`BRAND_VOICE_METRICS.md` §tier table** — add the tier rule for model-derived measures
   (§6.1 below), because the current three-tier table has no entry for "output of a named neural
   artifact" and the boundary is not obvious.

One correction that must **not** be made: nothing in these documents should be softened into "we
allow neural models now." See §7.1 on precedent creep.

---

## 3. What to adopt

**One model, `jeniakim/hedgehog`, and off the scoring path.**

### 3.1 Identity, pinned

* **Model ID:** `jeniakim/hedgehog`
* **Commit SHA (pin this, not `main`):** `d3a64a1c24dce72e4a52c63570f7faa744678f55`
* **Architecture:** BERT token classification, 5 labels, `max_position_embeddings` 512
* **Parameter count:** UNKNOWN from the API — the `safetensors` field is `null` at this revision
  because the repo ships only `pytorch_model.bin`. Not asserted.
* **Health:** 479 downloads/30d, 4 likes, last modified **2022-03-30**. Four years stale. This is a
  genuine abandonment risk and is weighed in §3.5.
* **Files at this revision:** `.gitattributes`, `README.md`, `config.json`, `model_args.json`,
  `pytorch_model.bin`, `special_tokens_map.json`, `tokenizer_config.json`, `training_args.bin`,
  `vocab.txt`. **No safetensors.**

### 3.2 Licence, verbatim

**Weights.** The HF API returns `cardData.license` = `mit` and the tag `license:mit`. The raw model
card front matter reads, verbatim:

```yaml
---
language: en
license: mit
inference: false
---
```

**Training corpus.** The card states, verbatim: "HEDGEhog is trained and evaluated on the [Szeged
Uncertainty Corpus](https://rgai.inf.u-szeged.hu/node/160) (Szarvas et al. 2012)." The Szeged page
states, verbatim:

> "The resources can be used free of charge under the licence Creative Commons Attribution Share
> Alike."

**No version number is given for that ShareAlike licence, which is itself a defect.** ShareAlike is
**not** non-commercial — commercial use is permitted, and the only open question is whether trained
weights constitute an "adaptation" that triggers copyleft on our side. That question is unsettled
in general (weights-as-derivative versus training-as-transformative has no settled rule) and it is
a legal question this document does not answer. This project has already rejected AFINN for ODbL
copyleft and SentiWordNet for propagating ShareAlike (`research/21-consistency-audit.md` item 5),
so consistency demands the same scrutiny here.

**The escape, and it is the reason this is adoptable today:** off-scoring-path use as a validator
never puts a ShareAlike-derived artifact in the shipped product, so the inheritance question can be
**deferred rather than answered**. If hedgehog is later proposed for the scoring path, that is a
second decision requiring counsel sign-off.

**Attribution obligations either way:** Szarvas, G., Vincze, V., Farkas, R., Móra, G., & Gurevych,
I. (2012). "Cross-genre and cross-domain detection of semantic uncertainty." *Computational
Linguistics*, 38(2), 335–367.

### 3.3 What it measures that we cannot

Our hedging detector is `tag_ == MD` and nothing else — see `BRAND_VOICE_METRICS.md` line 93,
"Modal/hedging rate | `tag_ == MD` | **Robust** — trivially cheap | OBSERVED". Against the 449-item
Hyland-derived stance list, **11 of 155 hedge items are modals**, so `MD` structurally cannot see
93% of the inventory (`research/_expand-metadiscourse.md` §7). This is a construct-level
independence argument, not merely a correlational one: the two detectors are looking at disjoint
parts of the inventory by design.

MEASURED live, none of these caught by `MD`:

| Sentence | hedgehog output |
|---|---|
| "We **believe** this is **probably** the best approach" | `believe`=D, `probably`=E |
| "**If** you need more capacity…" | `If`=N |
| "Results **suggest** a modest improvement" | `suggest`=E |

Our current detector scores all three as zero hedging.

**Correlational independence, MEASURED:** r(CDI, hedge_rate) = **−0.104**, rho = **−0.200** across
6 registers. Overlap with the `modal_rate` we already ship is only r = **+0.319**, so it is not a
reparameterisation of an existing feature. It behaves sensibly on register: `support_plain` scored
highest at 3.61 cues per 100 wordpieces, all `N` conditionals ("If it does not arrive, look in your
spam folder"); legal and narrative scored 0.

**Caveat on that evidence, stated plainly:** n=6 synthetic registers is weak, and this project has
been burned by exactly this before — `research/22-what-to-add-measured.md` records four hand-written
exemplars giving POS entropy r=0.994 and sentence-length CV r=0.947, apparently redundant features
that turned out independent on the real 15-register data. Two columns in the n=6 probe were outright
degenerate (`expressiveness` was 0.0 in 5 of 6 registers; `adjective_density` returned
`Insufficient` in 6 of 6). **The independence figures above are directional only.** Re-measurement
against `norms/liwc22_norms.csv` register data or a real brand corpus is a gate on any scoring-path
entry, and is *not* required for the off-path validator role.

### 3.4 Determinism requirements — what must be pinned

MEASURED: 3 repeats gave bit-identical **counts**, which is the reported number. Stride sensitivity
at 200/300/400/500 wordpieces gave **12 cues at every stride** — chunk boundaries did not move the
number at all, against 12.5pp for metaphor and 20%-of-mean for embeddings. That is the cleanest
answer to the chunking constraint available from any candidate, and the mechanism is clear: a count
of argmax decisions at named token positions is far more robust to a 1e-06 perturbation than a
probability, because the perturbation must break a near-tie to change anything.

Must-pin list, all seven items mandatory:

1. **Git revision SHA**, not a tag or branch — `revision="d3a64a1c24dce72e4a52c63570f7faa744678f55"`
   on every `from_pretrained`, with SHA-256 of the weight file asserted at load.
2. **`batch_size = 1` and `padding = False`.** The single most important item and it is free: it
   removes the only perturbation observed anywhere in the survey. Score one unit at a time.
3. **`torch` and `transformers` exact versions** (`torch==2.13.0`, `transformers==5.14.1` as tested).
   PyTorch disclaims cross-release reproducibility in its own first sentence: "Completely
   reproducible results are not guaranteed across PyTorch releases, individual commits, or different
   platforms."
4. **`torch.inference_mode()` + `model.eval()`** — no dropout, no grad, no autograd nondeterminism
   surface.
5. **`dtype=torch.float32` explicitly.** Do not accept whatever the checkpoint carries.
   **fp16 and quantisation are banned outright, not discouraged**: MEASURED max delta 1.8e-03 and
   1−cos 6.4e-04, roughly 10,000× the fp32 batch effect. INT8 ONNX is disqualified for the same
   reason.
6. **The tokenizer** — it is part of the artifact; a tokenizer change silently moves chunk
   boundaries.
7. **The label order, hard-coded and fixture-asserted.** `config.json` ships useless
   `LABEL_0..LABEL_4` and the card warns the model "cannot be used directly with Transformers
   `pipeline` and classes; doing so would generate incorrect outputs." Hard-code
   `["C","D","E","I","N"]` and assert it against the card's own worked example
   (`perhaps` → `E`, all other tokens → `C`), which MEASURED reproduces exactly under
   `AutoModelForTokenClassification`. Without that fixture a silent relabelling would be
   undetectable.

`torch.set_num_threads(1)` is **not** on the evidence a must-pin item (thread count had zero effect,
bit-identical at 1, 2, 4 and 8 in separate processes) but it costs nothing and makes the claim
unconditional. Recommend it.

**Do not reach for ONNX Runtime for reproducibility.** Its graph optimiser bakes an instruction-set
assumption into the artifact — verbatim: "if model has layout optimized for AVX2, the offline model
would require CPUs that support AVX2" — and its own accuracy language is "almost same" (F1 87.05
versus 87.03 on SQuAD v1.1). Only `ORT_DISABLE_ALL` is safe, which removes the reason to use it.

**What is UNVERIFIED and must be written into the docs rather than argued away:** every determinism
number in this document comes from **one machine, one BLAS, one torch version** — Apple M4 Max,
arm64, torch 2.13.0 built with `BLAS_INFO=accelerate`, `USE_MKL=OFF`, `USE_MKLDNN=OFF`.
Cross-architecture (AVX2 versus AVX-512 versus NEON), cross-BLAS and cross-torch reproducibility
are **UNKNOWN**, and there is no citable published magnitude for AVX2-versus-AVX-512 transformer
divergence — do not invent one. For a count-valued measure that gap is nearly harmless; for a
probability it lands in the reported digits. Close the class by engineering rather than argument:
pin the runtime alongside the artifact (lockfile plus container image digest) and store a
**golden-output fixture** — fixed texts with expected outputs asserted bit-exact in CI — so a
runtime, BLAS or CPU change fails loudly instead of silently shifting a customer's Q3 profile. That
converts "is a Q1 profile comparable to a Q3 profile" from an assumption into a tested invariant.

### 3.5 Its interval story

**This is the reason hedgehog is the only admissible candidate, and it is worth stating precisely.**
Because the model is token classification, the document-level statistic is a **rate — hedge cues per
100 tokens — the same statistical object as every other measure we ship.** It therefore inherits the
existing machinery in `prototype/voiceprint.py` unchanged: `rate_interval` for a single rate,
`composite_interval` for a composite, `OVERDISPERSION = 1.26` as the measured multinomial
overdispersion factor, and a per-measure length gate returning `Insufficient` as a *different type*
so no renderer can display a number.

No new theory of pooled probabilities is needed. No bootstrap-over-chunks pseudo-interval labelled
"95%" next to a calibrated multinomial one. That is the whole difference between this candidate and
the rest of the field.

Two open items on the interval, both tractable: the length gate for a hedge rate has not been
derived (the existing gates in `MIN_WORDS` come from `research/nreq_table.md` per-variable base
rates, and a hedge rate needs its own `n_req` computation from its own base rate — at 3.61 cues per
100 wordpieces in the highest register and 0 in two others, the gate will be **high**, plausibly
above the 654-word CDI gate), and whether `K = 1.26` transfers to this rate is UNKNOWN and should be
re-measured rather than assumed.

### 3.6 The role, stated exactly

**Off the scoring path, as the validator for the CC BY 4.0 Shen & Tao stance lexicon.**

`research/_expand-metadiscourse.md` §7 identifies a cleaner route to the same construct: Shen & Tao
(2021), "Stance markers in English medical research articles and newspaper commentaries," *PLOS ONE*,
DOI **`10.1371/journal.pone.0247981`**, with a figshare deposit at DOI
**`10.6084/m9.figshare.13720711.v2`**, titled "Research on stance expressions in different genres."
The figshare API returns, verified live today,
`{'value': 1, 'name': 'CC BY 4.0', 'url': 'https://creativecommons.org/licenses/by/4.0/'}`. 449
items, Hyland-derived, attribution to Shen & Tao 2021 required and onward citation of Hyland 2005.

That route has a cleaner licence, needs no new dependency, and adds no neural component. Its hard
part is named twice in that note: *about* is "a preposition in 'a book about design' but an
approximator in 'about twenty pounds'", and *doubt* the noun versus the verb needs "a VERB POS
constraint". Those guards are hand-built, per-item, and are exactly where a word-list approach
leaks.

MEASURED on minimal pairs holding the word constant and varying only context — this is the specific
argument for the model:

| Sentence | Target | hedgehog |
|---|---|---|
| "Results **suggest** a modest improvement." | evidential → hedge | `suggest`=E ✓ |
| "Please **suggest** a topic for the next webinar." | imperative request → not a hedge | none ✓ |
| "It **appears** the cache was stale." | evidential → hedge | `appears`=E ✓ |
| "She **appears** on stage at eight." | literal → not a hedge | none ✓ |
| "We **doubt** the delay will affect delivery." | verb → hedge | `doubt`=E ✓ |
| "There is some **doubt** about the timeline." | noun | `some`=E, `doubt`=E (defensible) |
| "We shipped **about** twenty new templates." | approximator → hedge | **missed** ✗ |
| "This is a book **about** design systems." | preposition → not a hedge | none ✓ |

hedgehog resolves `suggest`/`appears`/`doubt` **by context with no hand-written guard**, getting all
four of the hardest minimal pairs right including the two *negative* cases where a naive lexicon
produces a false positive. It misses approximator *about*, so it is **not a superset** of the
lexicon. The two routes are complementary, not substitutes.

**Therefore: build the CC BY 4.0 lexicon first, and use hedgehog to measure the lexicon's
false-positive rate on the minimal pairs where hand-built POS guards leak.** That captures most of
the value, requires no counsel decision, adds no shipped dependency, and defers the ShareAlike
inheritance question until there is evidence it is worth asking.

### 3.7 Gates on any future scoring-path entry

Three, all mandatory, all currently unmet:

1. **Counsel clears ShareAlike** — specifically, whether trained weights are an "adaptation" of a
   CC BY-SA corpus of unstated version.
2. **Independence re-measured on the 15-register norm data or a real brand corpus** — the n=6 probe
   had two degenerate columns and this project's own precedent says four to six hand-written
   samples cannot judge redundancy.
3. **Vendored to safetensors under our own SHA, with a hard-coded `["C","D","E","I","N"]`
   label-order fixture.** The repo ships `pytorch_model.bin` only. transformers 5.14.1 defaults to
   `weights_only=True`, which mitigates arbitrary-code execution, but a safetensors conversion in
   our own storage is cleaner and also mitigates the four-year abandonment risk: pinned by SHA,
   "abandoned" costs support, not reproducibility.

---

## 4. What to reject, and why

Grouped by reason. Where a model fails on more than one ground, it appears under the ground that is
decisive on its own.

### 4.1 Redundant with formality (or with features we already compute)

**`s-nlp/roberta-base-formality-ranker`** — also licence-blocked (§4.2), but the redundancy finding
is the one worth keeping because it is a positive result for the instrument we ship. At our
654-word document regime it agrees with the CDI at rho **0.74–0.89** (shared r² up to 0.784), and
**our CDI matched or beat it against the human Pavlick ratings in all four genres** (answers 0.8379
vs 0.8348; blog 0.8915 vs 0.8854; email 0.9015 vs 0.8794; news 0.7368 vs 0.7353) *while the model
was being scored on its own training data*. Its honest held-out news figure from its own card is
**0.4003**, which is 0.08 *worse* than Pavlick & Tetreault's own 2016 feature-engineered baseline of
0.48 on News. An eight-term unsupervised function-word index is as good as a 125M-parameter
transformer at ranking documents by human-rated formality.

**`StyleDistance/styledistance_synthetic_only`** and **`StyleDistance/styledistance`** — rejected on
**redundancy by construction**, which is stronger evidence than any correlation. Their own Table 9
training-feature list includes, verbatim: *Usage of Personal Pronouns*, *Usage of Prepositions*,
*Frequent Usage of Determiners* (three of the CDI's eight inputs), *Frequent Usage of Punctuation*
(our expressiveness axis), *Usage of Active Voice* (our `passive_rate`), *Usage of Present-Focused
Tense and Words* (our `focuspresent`) and *Usage of Contractions* (a shipped Layer 1 rule). The
model was trained to be sensitive to what we already measure, then compresses it into one
uninterpretable scalar. MEASURED R² 0.531 with our CDI on a formality-spanning corpus, against an
OLS ceiling of 0.537 on our own 13 features — our feature set explains essentially all of it.
Published S-o-C is **0.31 against a 0.50 chance baseline**, below chance on the only benchmark that
controls for content. `styledistance` (the 50%-natural checkpoint) is strictly worse on provenance:
its natural half is the Wegmann 2022 Reddit CAV triplets, so the unlicensed-Reddit concern
propagates on top of the GPT-4/AttrPrompt OpenAI terms-of-use question that MIT on the weights does
not cure. If the family is ever revisited, pin `synthetic_only`, never this one, despite it being the
healthier dependency (31,111 versus 143 downloads/30d). **Its genuine residue is sentence rhythm and
clause chaining** — its farthest pair was `plain_decl`/`long_flowing` at 8.31 versus 105 words per
sentence. Test a `sentence_length_distribution` and a `mean_clause_depth` feature off the spaCy
parse we already run **first**, at zero licence risk and full interpretability.

### 4.2 Licence-blocked

Three operational rules apply, each already precedented in this project.

**First: absent licence metadata is not permissive.** Treat "no licence field" and `other` as
unlicensed and disqualifying. We reject Brysbaert concreteness for exactly this missing grant
(`research/18-brysbaert-licence-settled.md`: "There is no reuse grant of any kind"), so accepting an
unlicensed checkpoint would be indefensible.

* **`AnnaWegmann/Style-Embedding`** — `cardData.license` is **`None`**, no `license` tag, no
  licensing statement in the raw README (verified). The MIT `nlpsoc/Style-Embeddings` *code* repo
  does not license the *weights*, and the underlying STEL data carries, verbatim from Wegmann &
  Nguyen 2021 p.254 footnote, "MIT License with exceptions for proprietary Yahoo data", over a 2018
  Reddit sample. **Painful, because its MEASURED topic-invariance is the best in the set** (0.77
  same-voice/same-topic gap, 12/12 same-voice nearest neighbour). It would fail anyway on redundancy:
  R² 0.718 with our CDI on a formality-spanning corpus, comparable in kind to the already-rejected
  Heylighen-Dewaele F-score (0.984) and Biber Dimension 1 (−0.98), and three of the four STEL
  dimensions it is validated on (formal/informal, complex/simple, contraction) are features we
  already compute. Pickle-only, no safetensors, is a third objection for a tool sold on
  auditability. Worth **one** LegalPrecedent look for written permission, nothing more.
* Same rule, rejected without deeper assessment: `cardiffnlp/twitter-roberta-base-irony` (63,030
  downloads), `j-hartmann/emotion-english-distilroberta-base` (**514,388 downloads/30d and 503
  likes — popularity is not a licence**), `GroNLP/mdebertav3-subjectivity-english`,
  `textattack/roberta-base-CoLA`, `Harshveer/autonlp-formality_scoring_2-32597818`,
  `Blablablab/multilingual-style-representation`, `j-hartmann/concreteness-english-distilroberta-base`,
  the ~14 `sofom/Style-Embedding-*` forks, and `cointegrated/roberta-base-formality`, whose card
  says verbatim "**probably** MIT (as the base model), but please double-check the GYAFC terms of
  usage" — when the only person who could resolve it writes "probably", it is unresolved.

**Second: the API field is necessary but not sufficient, because HuggingFace's own Terms of Service
disclaim it.** Verbatim from `https://huggingface.co/terms-of-service`: licences travel with content,
which "is intended to remain under the terms of such license when further accessed, distributed, or
used", and "Neither party is permitted to remove reference to any such license"; responsibility is
entirely ours, "You are solely and exclusively responsible for your use of the Services!"; and there
is **no clause in which HF reviews, verifies or guarantees licence metadata**. The field is an
unverified self-declaration. Two MEASURED failure modes prove it:

* **`s-nlp/deberta-large-formality-ranker`, `s-nlp/xlmr_formality_classifier`,
  `s-nlp/mdistilbert-base-formality-ranker`, `s-nlp/mdeberta-base-formality-ranker`** — all four
  cards carry **two conflicting licence fields**, verbatim from the
  `mdistilbert-base-formality-ranker` YAML:

  ```yaml
  licenses:
  - cc-by-nc-sa      # non-commercial
  license: openrail++ # what the API reports
  ```

  The API surfaces only `license: openrail++` and silently drops the plural `licenses` key sitting
  directly above it. A tool reading only the API field would wrongly clear all four.
* **`HiTZ/deberta-base-metaphor-detection-en`** — see below. Apache-2.0 tag over a non-commercial
  corpus. A dependency review reading only the HF tag passes it; reading the corpus header fails it.

**Third: classify the restriction families rather than treating "not MIT" as one bucket.**

*Flatly disqualifying, no inheritance argument needed:* `cc-by-nc-4.0`, `cc-by-nc-sa-4.0`,
`cc-by-nc-nd-4.0`.

* **`s-nlp/roberta-base-formality-ranker`** — `cc-by-nc-sa-4.0`, verified verbatim today in both
  API `cardData.license` and the `license:cc-by-nc-sa-4.0` tag; the card body reads "Creative
  Commons Attribution-**NonCommercial**-ShareAlike 4.0 International License." Adobe use is
  commercial. This ends it before any measurement. GYAFC is additionally permission-gated: the
  `raosudha89/GYAFC-corpus` repository contains **only a README, no data**, GitHub reports
  `license: None`, and access is by "email us at gyafc.dataset@gmail.com, along with your
  affiliation and a short description of how you will be using the data". **Gated is not licensed.**
  The claim that GYAFC's own written terms say "non-commercial" is **UNVERIFIED** — that text is not
  on the page. What is verified is that four independent releases all hedged in the same direction,
  which is the best available evidence of what the upstream terms require.
* **`lwachowiak/Metaphor-Detection-XLMR`** — `cc-by-nc-sa-3.0`.

*Disqualifying via corpus despite clean weights:*

* **`HiTZ/deberta-base-metaphor-detection-en`** — weights are `apache-2.0` (verified today, SHA
  `3e074ec5750abd38e67939c6aa9179a28be2e861`). Trained on VUAM (Steen et al. 2010). The VUAMC TEI
  header (Oxford Text Archive, `ota:2541`, `header2541.xml`) reads, verbatim and re-verified live
  today: "Available for **non-commercial use** on condition that the terms of the **BNC Licence** are
  observed and that this header is included in its entirety with any copy distributed", and
  `<term type="license">`: "**Free for non-commercial use**". **Independently fatal on
  determinism-in-practice:** identical text, same pinned model, chunk size alone moves the rate from
  **8.89% to 21.39%** — 12.5pp, 2.41×, against a between-document SE of 0.487pp, a **26:1
  artifact-to-signal ratio**, worse than the 13.97pp `BigWords` tokenization artifact this project
  already fixed and, unlike tokenization, with no fix beyond pinning. Also 19 downloads,
  pickle-only, and redundancy **UNKNOWN** at n=5 hand-written registers (r = +0.48, uninterpretable
  in either direction at that n). **Genuinely the most interesting gap in the survey** — `THE_TOOL.md`
  §7 concedes figurative language is "100% hand-coded. Not automatable as executed", and promotional
  copy scored highest of five registers at 28.21%. Re-open only if a CC-BY or Apache figurative
  corpus appears, and start with the redundancy test on real 15-register data.
* **`CreativeLang/metaphor_detection_roberta_seq`** — `cc-by-2.0` on the weights, also VUAM-derived,
  so it inherits the same BNC non-commercial corpus problem. 61 downloads.
* Anything fine-tuned on Brysbaert concreteness — rights held exclusively by Psychonomic Society,
  already settled adversely here.

*Needs counsel, do not self-clear:* OpenRAIL / `openrail++` **does** permit commercial use
(preamble: "we took inspiration from open source permissive licenses regarding the grant of IP
rights") but attaches viral Attachment A use restrictions that propagate to all derivatives
("downstream derivative versions … will always have to include - at minimum - the same use-based
restrictions"). Two plausibly bite a brand-comparison product: "To defame, **disparage** or
otherwise harass others" and "For **fully automated decision making** that adversely impacts an
individual's legal rights or otherwise creates or modifies a binding, enforceable obligation". That
is a restriction on our **output**, categorically different from MIT.

*Unresolvable today, and therefore not a pass:*

* **`TurkuNLP/web-register-classification-multilingual`** — weights `apache-2.0` (verified today,
  SHA `a22ad8b652f6825ec1505dab779979e0f255d7ae`), base model `FacebookAI/xlm-roberta-large` (MIT),
  but the training corpus is unpublished: "Multilingual CORE Corpora, **which will be published
  soon**". Under our own rule that absent licence metadata is not permissive, **UNKNOWN is not a
  pass**; this is the same gap class that sank GYAFC and VUAM. This one is the painful rejection,
  because its independence result is the best in the survey: `IP` (informational persuasion) sits at
  rho **+0.055 random and −0.190 stratified** against our CDI, surviving the exact stratification
  that inflated every other candidate to 0.65–0.89, and persuasive intent is genuinely unreachable by
  a function-word ratio or a parse configuration. It also gives the right answer on brand copy where
  polite-guard failed: institutional bank → `IN=0.824, dtp=0.668`; direct retail → `IP=0.770,
  ds=0.680`. **But nobody joined two findings that must be joined:** that independence was measured
  on a corpus with no marketing text where `IP` ranges only **0.040–0.130** against a card threshold
  of 0.40 — i.e. where the label barely fires. That is precisely the regime the formality ranker's own
  lesson says you cannot interpret a correlation in: a near-constant output produces a near-zero
  correlation that reads as independence and is the signature of a **dead measurement**. Keep as an
  opt-in add-on conditional on (a) the corpus published under a permissive licence, (b) independence
  re-measured on real brand copy where `IP` reaches 0.770, (c) a chunk-aggregation scheme for a
  multi-label sigmoid with a defensible interval — an untested hypothesis today. 560M parameters and
  1.48s per 512-token document on CPU also ends interactive use.

**The uncomfortable structural finding, and the reason this refusal is durable rather than a timing
problem:** licence cleanliness and usefulness are **anti-correlated** in this space. The two cleanest
chains found anywhere — `Intel/polite-guard` (`apache-2.0` weights plus `cdla-permissive-2.0` data)
and `SamLowe/roberta-base-go_emotions` (`mit` weights with a real LICENSE file plus `apache-2.0`
data, re-verified live today) — both fail on other grounds. Meanwhile every model that measures
something we lack fails licence verification. Permissively licensed style and figurative-language
corpora barely exist.

Safe for commercial use, for the record: `mit`, `apache-2.0`, `bsd-3-clause`, `cc-by-4.0` (with a
real attribution obligation) and `cdla-permissive-2.0` — verified on **both** the weights **and**
every named training corpus, read from the source rather than the API tag.

### 4.3 Non-deterministic, or without a defensible interval

No candidate was rejected for *nondeterminism* in the sense of run-to-run variation — that is the
survey's headline surprise. Three were rejected for the adjacent and more damaging property of
**having no defensible interval**, which is a determinism-of-the-*number* failure rather than a
determinism-of-the-*computation* failure:

* **`StyleDistance/styledistance_synthetic_only`** and **`StyleDistance/styledistance`** — chunk
  width moves corpus distance from **0.2877 to 0.3519**, a spread of 0.0642 = **20% of the mean and
  twice its own bootstrap CI width** (bootstrap 95% CI [0.3283, 0.3595], width 0.0313), on text held
  constant. Chunk *offset* alone at fixed width moves it 0.0241. Mean-pooling normalised chunk
  vectors **estimates no defined population quantity**, so the resulting CI is descriptive, not
  inferential, and it cannot carry the interval every other measure in this instrument carries. That
  breaks the `Estimate | Insufficient` contract at the type level.
* **`HiTZ/deberta-base-metaphor-detection-en`** — the 12.5pp chunk-size artifact detailed in §4.2,
  invisible to any interval that could be computed. The ±0.95 between-document interval would sit
  next to a number carrying an unquantified 12.5pp bias.
* Method-level, for the record: **MC dropout** is disqualified outright — dropout masks are sampled
  at inference, and seeding makes the number *replayable*, not deterministic, so it becomes a
  function of RNG state and torch version and a Q1 profile stops being comparable to a Q3 profile on
  an upgrade. **Deep ensembles** are deterministic but measure checkpoint disagreement, not sampling
  error over the corpus. **Conformal prediction** is the methodologically right answer — deterministic
  given a fixed calibration set, distribution-free, with finite-sample coverage
  `1−α ≤ P(Y_test ∈ C(X_test)) ≤ 1−α + 1/(n+1)` (Angelopoulos & Bates, arXiv:2107.07511 v6, eq. 1,
  attributed to Vovk, Gammerman and Saunders) — and it is blocked not by determinism but by the same
  missing labels that block fine-tuning: their §3.2 says "choosing a calibration set of size n = 1000
  is sufficient for most purposes" and we have zero. **Temperature scaling** needs the same labels.

### 4.4 Wrong construct, or too costly

* **`SamLowe/roberta-base-go_emotions`** — rejected on **construct and domain, not licence**. This is
  the cleanest licence chain in the survey: `mit` weights with a real LICENSE file ("MIT License,
  Copyright (c) 2023 SamLowe"), the `go_emotions` dataset verified `apache-2.0` via the datasets API
  today, 935,796 downloads/30d, and bit-exact determinism — **every determinism number in this
  document came from this model.** It still fails. It is Reddit-trained affect attribution applied to
  brand copy, which is the neural restatement of a failure we have already measured: Empath scored
  SaaS infrastructure copy as "weather" and design copy as "deception"
  (`research/00f-empath-fails-on-brand-copy.md`). 28 correlated continuous probabilities collide head
  on with our ~6.75 effective dimensionality and our multiple-comparison discipline. Per-label F1 is
  weakest on exactly the brand-relevant labels: **annoyance 0.238, caring 0.372, approval 0.404** at
  the card's default 0.5 threshold, which the card's own tables show is known-suboptimal (F1-optimal
  0.10–0.45) — and fixing it is the labelled-data problem again. It is the **INFERRED** tier and
  cannot be calibrated at all without ~1000 in-domain labels we do not have. **Two supporting numbers
  should be discarded, not cited:** the r_expr ≈ 1.000 figures were an artefact of an expressiveness
  column that was 0.0 in 5 of 6 registers, and the earlier r = +0.982 with the CDI was n=4. The
  durable objection is construct, and it does not need either number.
* **`Intel/polite-guard`** — `apache-2.0` weights over `cdla-permissive-2.0` data, the cleanest
  pairing in the survey, and it fails outright on our text. On the project's own DTC retail exemplar
  it classified **13 of 22 lines of ordinary retail copy as impolite**, several above p=0.99:
  "Sign up now" at p=0.991, "Never pay full price again" at p=1.000, "Start here" at p=0.994. The
  institutional bank exemplar collapses to `neutral=0.986`, no discrimination at the formal end. On
  2,000 real sentences the argmax distribution is `{polite: 281, somewhat: 149, neutral: 715,
  impolite: 855}` at mean confidence 0.854 — confidently calling 43% of ordinary English impolite.
  It is **not** our imperative rate in disguise (rho = +0.0716 with imperative rate, +0.1587 with
  second-person rate); it is measuring something genuinely else, and that something else is wrong on
  our text. Domain shift: trained on synthetic customer-service dialogue where a bare imperative is
  rude, applied to marketing copy where a bare imperative is the house style. A tool that tells a
  retailer "Sign up now" is impolite at p=0.991 destroys the instrument's credibility on first
  contact.
* **`rrivera1849/LUAR-MUD`** (and `LUAR-CRUD`, `gabrielloiseau/LUAR-MUD-sentence-transformers`) —
  **wrong construct, established from published evidence before licence or determinism mattered**:
  STEL-or-Content **0.03** against a 0.50 chance baseline, and the StyleDistance authors classify it
  as content-**aware** — "an authorship representation model which does not explicitly train
  content-independent representations". It is an author/topic detector. Anyone reaching for it because
  "authorship equals style" is reaching for a topic detector. `apache-2.0` is genuinely clean and
  irrelevant. Two structural blockers regardless: `trust_remote_code=True` executes `config.py` and
  `model.py` at load, a supply-chain surface the weight SHA does not cover, and the 3-D episodic input
  `(batch, num_samples_per_author, seq_len)` does not map onto a brand corpus.
* **`facebook/bart-large-mnli`** and **`cross-encoder/nli-deberta-v3-base`** — zero-shot
  classification makes the label set a free parameter, so the analyst's prompt determines the score.
  That reintroduces precisely the unauditability we reject hosted LLMs for. Determinism would hold;
  construct validity would not.
* **Readability and text complexity as a category** — reject regardless of licence. Pavlick &
  Tetreault Table 6 shows **Flesch-Kincaid grade level reaching Spearman 0.45 / 0.54 / 0.63 / 0.41
  against human formality ratings**, the second-best baseline in their table. MEASURED, character
  length alone against human formality: rho +0.375 / +0.537 / +0.592 / +0.377. Readability *is* a
  formality proxy in this data, and Flesch-Kincaid is ~20 lines of deterministic Python with no
  licence issue. A 110M-parameter dependency to re-measure our own axis is a bad trade.
  (`valurank/en_readability`, `Tymoteusz/distilbert-base-uncased-kaggle-readability`,
  `krupper/text-complexity-classification`, and the German/Spanish variants, all abandoned,
  unlicensed or wrong-language anyway.)
* **"Professional tone" does not exist.** `search=professional+tone` returned **zero results**;
  `search=tone-classification` returned only finbert financial-sentiment models and audio/speech tone
  models — wrong modality entirely. Anyone claiming a HuggingFace "tone" model in the brand-voice
  sense is pattern-matching on the word.
* **Cost, for the models that would otherwise have survived.** MEASURED on this machine: metaphor
  base `pytorch_model.bin` is **735,407,023 bytes**, 1.4GB on disk after download, **40.5s** cold
  start, 2.09s warm load, and **9.3s to score a 25,000-word corpus** on CPU against a current
  instrument that scores 2,000 words in well under a second with no download. TurkuNLP is 560M
  parameters at **1.48s per 512-token document**. 9.3s is not fatal for a batch corpus profile, but
  it ends "interactive" and it ends "no download", and going from ~50MB to ~1.45GB is a material
  change to the deployment story for a tool whose pitch is that it is a small auditable instrument.

---

## 5. The style-versus-topic problem for embeddings

This gets its own section because it is the most useful finding in the whole survey and because the
trap is invisible from the outside: **an embedding distance answers "is this on-topic" while
appearing to answer "is this on-brand", and both produce a plausible dashboard number in the same
0–1 range.**

### 5.1 The measurement

MEASURED, 2 voices × 2 topics at ~100 words each, mean cosine similarity:

| Model | same-VOICE | same-TOPIC | Ranks by |
|---|---|---|---|
| `sentence-transformers/all-MiniLM-L6-v2` | 0.3185 | 0.4315 | **TOPIC** |
| `sentence-transformers/all-mpnet-base-v2` | 0.2422 | 0.4866 | **TOPIC** (gap 0.24) |
| `BAAI/bge-base-en-v1.5` | 0.6310 | 0.6643 | **TOPIC** |
| `StyleDistance/styledistance` | 0.9806 | 0.7442 | STYLE (gap 0.24) |
| `AnnaWegmann/Style-Embedding` | 0.9530 | 0.1810 | STYLE (gap 0.77) |

Scaled to 2 voices × 6 topics, nearest neighbour is same-voice, chance ≈ 45%:

| Model | NN same-voice | reading |
|---|---|---|
| `StyleDistance/styledistance` | 12/12 (100%) | style dominates |
| `AnnaWegmann/Style-Embedding` | 12/12 (100%) | style dominates |
| `BAAI/bge-base-en-v1.5` | 6/12 (50%) | **at chance — uninformative** |
| `sentence-transformers/all-mpnet-base-v2` | **1/12 (8%)** | **inverted — an active topic detector** |

**`all-mpnet-base-v2` at 8% is the cleanest confirmation of this project's premise anywhere in the
research.** It is not merely uninformative about style; it reliably groups by topic **against**
style, picking the same-topic neighbour 11 times out of 12. Feeding it a brand corpus and calling
the result a voice distance produces a number that **moves when the brand changes product line and
sits still when the brand changes its tone of voice.** That is the exact inverse of the product's
claim.

An earlier, independent 2×2 (coffee/banking × formal/casual, near-parallel wording, MiniLM) reached
the same conclusion by a different route: mean same-topic similarity 0.3677 versus same-style
0.2317.

### 5.2 Why this is a trap and not merely a limitation

Three reasons it is worse than an ordinary measurement error:

1. **The failure is silent and directionally plausible.** A topic-sensitive distance produces a
   number that looks right. Copy about the flagship product clusters tightly; copy about a new
   category sits further out. A brand manager reads "these pages are drifting off-brand" and acts on
   it, when what the instrument detected was a product launch. Conversely, a competitor writing about
   identical products scores as highly on-brand. **There is no symptom to notice.** Compare the
   polite-guard failure, which announced itself immediately by calling "Sign up now" impolite — that
   one is safe precisely because it is obviously wrong.
2. **It re-imports a confound this design explicitly excludes.** `THE_TOOL.md` §7 refuses topic
   categories on the ground that they "measure what a brand *sells*, not how it speaks — `food` runs
   6.07× in restaurant reviews". An embedding distance smuggles that same confound back in behind a
   number that looks more sophisticated than a `food` word count and is far harder to audit. The
   design decision would be reversed without anyone deciding to reverse it.
3. **MTEB rewards exactly the property that is fatal here.** `BAAI/bge-base-en-v1.5` and
   `mixedbread-ai/mxbai-embed-large-v1` carry full `model-index` blocks in cardData (bge-base MTEB
   AmazonPolarityClassification accuracy 93.386825; mxbai 93.84025000000001). Those are
   retrieval/STS/classification scores — topic-sensitivity scores. **A high MTEB number is evidence
   AGAINST a model for this purpose, not for it,** and it is the number a reviewer would reach for
   first. `all-mpnet-base-v2` has **no** model-index at all, so any "MTEB score" quoted for it is
   not from its card.

### 5.3 The style-embedding sub-family does not have this defect, and is still rejected

I will not flatten this into a no. Content-independent style representation is a real research area
with primary sources: Wegmann & Nguyen (2021), "Does It Capture STEL?", EMNLP 2021, ACL Anthology
`2021.emnlp-main.569`, which introduces STEL; Wegmann, Schraagen & Nguyen (2022), "Same Author or
Just Same Topic?", RepL4NLP @ ACL 2022, `2022.repl4nlp-1.26`, which introduces STEL-or-Content; and
Patel et al. (2025), "StyleDistance", NAACL 2025, arXiv:**2410.12757**v2. At corpus level these
models rank by voice 100% of the time across 6 topics, pass this project's own null test with
Cohen's d = 64 (500 random half-splits of one corpus give mean d = 0.0031 against cross-brand
d = 0.3863), and with formality controlled they correlate ~0.0 with our entire 13-feature vector
while still separating passages that differ in rhythm and clause structure.

They are still rejected, for four independent reasons any one of which suffices — §4.1 for
redundancy-by-construction, §4.2 for licence, §4.3 for the absent interval — plus the one that
belongs in this section:

**The published content-independence evidence is below chance.** StyleDistance Table 3, extracted
verbatim from the PDF, STEL-or-Content averages: StyleDistance 0.29, StyleDistance Synth 0.31,
Wegmann et al. 2022 0.22, LISA 0.03, LUAR 0.03, roberta-base 0.05. **Chance is 0.50**, verified
twice from primary sources — Wegmann & Nguyen 2021 Table 3 caption, verbatim, "Random performance is
at 0.5", and Wegmann et al. 2022, verbatim, "The performance for the new task is low (< 0.5 which
corresponds to a random baseline)." Being *below* chance is not noise: it means the models
systematically prefer the paraphrase (same content, different style) over the same-style text.
Content still wins at sentence level. The authors themselves refuse to treat the benchmark as
sufficient, verbatim: "performance should only be considered in combination with other evaluation
approaches … as on this task alone models might perform well because they punish same content
information." And generalisation is weak — their Table 4 shows out-of-distribution style features
retain about 50% of performance (S-o-C 0.31 → 0.18). Brand voice axes a customer cares about will
frequently be out-of-distribution.

**A tool sold on auditability cannot put a number in front of a compliance officer whose best
published validation is worse than a coin flip.**

### 5.4 What to do instead, and it costs an afternoon

The residual signal the style embeddings genuinely found, with formality controlled, was **sentence
rhythm and clause chaining** — the farthest pair was `plain_decl`/`long_flowing` at 8.31 versus 105
words per sentence, and the nearest was `we_first`/`you_first`, which our pronoun profile separates
trivially and the embedding does not.

**Test a `sentence_length_distribution` feature and a `mean_clause_depth` feature off the spaCy
parse we already run, before considering any 124M-parameter transformer.** Grieve already reports
that binned sentence-length profiles reach 12% versus 6% for the mean (`THE_TOOL.md` §4f). Zero new
dependencies, zero licence risk, full interpretability, and an interval that fits the existing
machinery. **If they capture most of the residual, this stream closes entirely.**

### 5.5 Also note, for anyone who does reach for an embedding

Two silent-truncation traps MEASURED at runtime: `all-MiniLM-L6-v2`'s real limit is
**`max_seq_length` 256**, not the 512 its `config.json` implies, and `all-mpnet-base-v2`'s is
**384**. `sentence_bert_config.json` is the value sentence-transformers actually enforces. Anyone
assuming 512 silently truncates. And `Alibaba-NLP/gte-*-en-v1.5` advertise 8192 tokens but require
`trust_remote_code=True`, which executes custom modelling code at load — a supply-chain surface the
weight SHA does not cover.

All sixteen generic semantic embedding models surveyed (`MiniLM`, `mpnet`, `bge`, `e5`, `gte`,
`mxbai`, `nomic` families) are **rejected on construct, independent of licence or benchmark.** Their
licences are mostly clean. It does not help.

---

## 6. Integration requirements if we adopt

These apply to `jeniakim/hedgehog` in its off-path validator role, and they must be written **before**
the first model lands, not after. Several are cheap now and expensive later.

### 6.1 Tier assignment

**A model-derived measure is DESCRIBED at best, and only when the named reference is the model
artifact rather than the construct. It is never OBSERVED.**

`BRAND_VOICE_METRICS.md` defines OBSERVED as "A count or rate, with its interval. Arithmetic on the
text", DESCRIBED as "A stylometric characterisation against a named reference", and INFERRED as "A
psychological or brand attribution" that ships **only** with local human-validation evidence. Three
criteria actually separate the tiers, and they are not "neural versus arithmetic":

| Criterion | OBSERVED | DESCRIBED | INFERRED |
|---|---|---|---|
| Is the construct definable **without** the model? | Yes — the model is a fallible detector of an independently defined thing | Yes, relative to a named reference | No — the construct is whatever the labels encode |
| Does a competent human **with the codebook** reproduce the value? | Yes | Yes, given the reference | No |
| Does the number mean anything **outside** the model's training distribution? | Yes | Yes | No |

`passive_rate` passes all three: "sentence contains a passive construction" is defined by English
grammar, not by spaCy, and a linguist with the same definition and no parser gets the same count.
spaCy's parser is a fallible instrument for an externally defined quantity — like a thermometer,
which is also not arithmetic on the air. When it mislabels, it is **wrong**, against a standard that
exists independently.

A hedge-cue rate is a borderline case and should be tiered **DESCRIBED**. "Hedge" is defined by
Hyland's taxonomy and reproduced in the CC BY 4.0 Shen & Tao list, so there *is* an
model-independent standard — but the Szeged annotation scheme's five-way `C/D/E/I/N` distinction is
the model's own, and inter-annotator agreement on uncertainty cues is itself a research finding.

Two consequences the reporting layer must enforce:

1. **The reference is the artifact, not the construct.** Permitted: "3.6 hedge cues per 100 tokens
   as flagged by `jeniakim/hedgehog@d3a64a1c`, which reports macro F1 0.89 on the Szeged Uncertainty
   Corpus." **Banned:** "your copy hedges 3.6% of the time." The first is a DESCRIBED claim about a
   named instrument; the second is an OBSERVED claim we cannot support.
2. **It slides to INFERRED the instant it is interpreted.** "Your copy sounds tentative / uncertain /
   evasive" is INFERRED and needs local validation evidence to ship at all. Note the uncomfortable
   corollary, which applies to every neural candidate: **the only commercially interesting reading is
   the INFERRED one, which means the tier that permits shipping is not the tier anyone wants to buy.**

### 6.2 Calibration

**None is possible, and the honest position is to stop treating any model output as a probability.**

Making a softmax interpretable requires, at minimum: a labelled in-domain validation set (~1000
examples per Angelopoulos & Bates §3.2; we have **zero**); a definition of what the probability is
over; reliability diagnostics (expected calibration error, reliability curve) which need labels to
compute; and **in-domain** labels specifically, because calibration does not transfer across domain
shift and brand copy is neither Reddit nor 1990s British newsprint.

There is exactly one legitimate move available, and hedgehog already takes it: **use `argmax` to get
a hard per-token label and report a rate.** A count needs no calibration because it is not claiming
to be a probability. That converts the calibration problem into the chunking problem — which for
hedgehog is MEASURED at zero (12 cues at every stride 200–500) and for every other candidate is
fatal.

Two calibration items remain open and belong in the build, per §3.5: derive the hedge-rate length
gate from its own base rate via `research/nreq_table.md`'s `n_req` method rather than reusing an
existing `MIN_WORDS` entry, and re-measure whether `OVERDISPERSION = 1.26` transfers to this rate
rather than assuming it.

### 6.3 Chunk aggregation

**The unit of the interval is the DOCUMENT. Chunks pool inside a document and contribute no degrees
of freedom.**

MEASURED, 6 documents × ~863 words, 3 chunks each at chunk=510:

| Unit of analysis | mean | s | SE | 95% interval |
|---|---|---|---|---|
| **Document (correct)** | 2.52% | 1.19 | 0.487 | ±0.95 (t, df=5) |
| Chunk (wrong) | 5.25% | 6.84 | 1.612 | ±3.16 |

Chunk ICC within document MEASURED at **−0.240** (design effect 0.52). The negative ICC is itself
the finding: chunks within a document are not positively correlated the way a clustered-sampling
model predicts, because **a chunk boundary is an artifact of the tokenizer, not a property of the
text.** A chunk is not a sample of anything — resampling the brand's copy would not reproduce these
chunks. Treating chunks as documents would inflate `n` and understate the interval by a factor of
about 3.3 here.

The required hierarchy is token → chunk → document → corpus:

```
doc_score   = Σ_chunks hits / Σ_chunks tokens     # token-weighted, NOT the mean of chunk rates
corpus_mean = mean(doc_scores)                    # unweighted over documents
SE          = sd(doc_scores) / sqrt(n_docs)
df          = n_docs − 1
```

Token-weighting inside the document is load-bearing: a trailing 40-token chunk must not carry the
same weight as a 510-token chunk. The mean itself differs (2.52 versus 5.25) because unweighted
chunk means over-weight short final chunks.

Pin `chunk=510, stride=0` and record it in the fingerprint. And disclose what this interval covers:
**sampling variability of which documents were sampled, and nothing else.** It contains no term for
model error, and for hedgehog the chunk-artifact term is MEASURED at zero — which is the only reason
it is honest to display it at all.

### 6.4 The no-model fallback

Six requirements. Item 3 is the one most likely to be got wrong.

1. **Separate namespace, separate module, lazy import.** `voiceprint.py` gets no `torch` or
   `transformers` import at module scope. Neural measures live in `neural/` with the import inside
   the function body. `import voiceprint` must not fail, slow down, or behave differently on a
   machine with no torch. **Verify by a CI job with torch uninstalled** that proves `voiceprint.py`
   imports and produces byte-identical non-neural output.
2. **No neural output may be an input to any existing feature.** The CDI, expressiveness,
   narrativity, stance and pronoun profile are computed from the spaCy parse and nothing else. Make
   this a **tested** invariant, not a convention: a test asserts the full fingerprint dict for a
   fixed input is byte-identical with the model present and absent, excluding the neural keys.
3. **Absence returns the existing refusal type, not a null.** `prototype/voiceprint.py` already
   defines `Measure = Estimate | Insufficient`, where `Insufficient` is a different *type* so no
   renderer can display a number. Add `Unavailable(reason)` to the same union. A missing model then
   becomes structurally identical to a too-short text. **Not `None`, not `0.0`, not `"N/A"`** — a
   type the rendering layer cannot coerce into a number.
4. **The instrument version records absence explicitly.** The fingerprint hash includes
   `neural: {}` versus `neural: {hedge: "jeniakim/hedgehog@d3a64a1c…", chunk: 510, stride: 0}`. Two
   profiles, one with and one without, are **not comparable**, and `compare.py` must refuse — the
   same refusal it already performs across spaCy versions. Do not let it silently compare on the
   shared features: the presence of the model implies a different code path and a different reviewer
   expectation.
5. **Default off, opt-in flag, never auto-download.** Auto-download in a scoring path is a silent
   network dependency, and a first run that downloads a model is a first run that behaves
   differently from every subsequent run.
6. **SHA verification is mandatory and pinned to the commit, not the tag.** `main` is mutable.

### 6.5 What provenance must be recorded

Per model, in-repo and immutable. Items 1–3 make the licence claim auditable; 6–7 make the
measurement claim auditable. Both are needed because our positioning asserts both.

1. **Model ID plus exact git revision SHA** — not a tag or branch, those move.
   (`jeniakim/hedgehog` @ `d3a64a1c24dce72e4a52c63570f7faa744678f55`.)
2. **SHA-256 of every file used at inference** — weights, config, tokenizer, vocab, merges —
   computed locally and asserted at load time.
3. **Verbatim licence snapshot**: the LICENSE file if present, the `license:` field from the API
   response, and the **raw API JSON with retrieval timestamp**.
4. **Full raw model card** (`README.md`) at that revision. **Cards get edited** — the claims we
   relied on must be frozen. For hedgehog specifically, freeze the worked `perhaps` → `E` example,
   because it is our label-order fixture.
5. **Training-data provenance as stated by the card**, plus each named dataset's licence fetched
   from the datasets API, with timestamp — and where the corpus is not on HuggingFace, the upstream
   page text (for hedgehog, the Szeged ShareAlike sentence quoted in §3.2).
6. **Runtime manifest**: torch / transformers / numpy versions, BLAS identity from
   `torch.__config__.show()`, CPU architecture, thread count, batch size, padding mode, dtype.
7. **Golden-output fixture**: input texts → expected outputs, asserted **bit-exact** in CI. This is
   the engineering answer to the unverified cross-architecture risk in §3.4.
8. **Counsel decision record**: who approved, on what basis, on what date, for **which revision**.

Prefer `model.safetensors` over `pytorch_model.bin` wherever a choice exists. hedgehog ships only a
pickle at its pinned revision; transformers 5.14.1 defaults to `weights_only=True` (verified in
`modeling_utils`), which mitigates arbitrary-code execution, but the vendored safetensors conversion
in §3.7 item 3 is cleaner and should happen before any scoring-path use.

### 6.6 The biggest risk to manage: precedent creep from a count to a probability

`hedgehog` is admissible for a narrow and specific set of reasons — discrete argmax per token, a
reported rate, chunk boundaries MEASURED not to move it, the existing multinomial interval machinery
inherited unchanged, and a human able to audit the flagged words. **Nothing else in the survey has
those properties.**

The realistic failure is not technical. It is that admitting hedgehog gets summarised internally as
"we allow neural models now", the three-part rule in §2.4 collapses to "pinned local is fine", and
TurkuNLP's `IP` sigmoid or go_emotions' 28 probabilities walk in behind it. At that point we ship a
continuous, uncalibratable number with a chunk-width artifact of 20% of its mean or 12.5pp, carrying
a t-interval with an unquantified bias term, displayed in the same column and under the same "95%"
label as a calibrated multinomial interval with a measured K = 1.26. **Two numbers labelled 95% with
incomparable epistemic content in one table is the most misleading thing we could build, and it sits
exactly on the differentiator we sell.**

Mitigations, all in §6.1–6.5, all cheap now: the three-part rule stated as a rule about **provider
APIs and output types** rather than about neural models; `batch_size=1`, `padding=False`, fp32,
pinned torch and tokenizer; the golden-output fixture asserted bit-exact in CI; the torch-uninstalled
CI job; `Unavailable` as a type rather than a null; the model identity and chunk policy inside the
fingerprint hash with `compare.py` refusing across it; and default off, opt-in, never auto-download.

### 6.7 And note what we actually sell, because it is not reproducibility

**Auditability is** — a third party recomputing the number from the text and the published rule. A
pinned transformer is *reproducible* ("you can re-run our binary") but not *auditable* ("you can
check our arithmetic"). `THE_TOOL.md` §7 rejects LIWC's `Analytic`, `Clout` and `Authentic` as
"Vendor-declared non-transparent; three have no published formula". **A checkpoint's formula is 110
million floats.** We cannot hold LIWC to a standard we exempt ourselves from.

`hedgehog` survives that test only because its output is a count of cues at **named token
positions**: hand a human the twelve flagged words and they can judge them one by one against
Hyland's taxonomy. That property — not determinism, not licence, not the correlation with the CDI —
is what makes it the single admissible candidate, and it is the property that must be preserved in
any reporting layer that displays it.

---

## 7. Open questions

1. **Does the ShareAlike licence on the Szeged Uncertainty Corpus reach the hedgehog weights?**
   ShareAlike permits commercial use, so the question is narrowly whether trained weights are an
   "adaptation" triggering copyleft on our side. **UNKNOWN, and unsettled in general.** The corpus
   page states no version of the CC BY-SA licence, which is itself a defect and may matter. Deferred,
   not answered, by keeping hedgehog off the scoring path. Blocks scoring-path entry only.
2. **Does the hedge-rate independence result survive real data?** r(CDI, hedge_rate) = −0.104 and
   r(modal_rate, hedge_rate) = +0.319 come from **n=6 synthetic registers with two degenerate
   columns**. This project's own precedent (POS entropy r=0.994 on four exemplars, independent on
   real 15-register data) says that evidence cannot settle redundancy in either direction. Re-run
   against `norms/liwc22_norms.csv` register data or a real brand corpus.
3. **What is the length gate for a hedge rate, and does K = 1.26 transfer?** At 3.61 cues per 100
   wordpieces in the highest-scoring register and 0 in two others, the base rate is low and the
   `n_req` gate will be high — plausibly above the 654-word CDI gate, which would materially narrow
   where the measure can be reported at all. Derive it before deciding the measure is worth having.
4. **Do `sentence_length_distribution` and `mean_clause_depth` off the existing spaCy parse capture
   most of what the style embeddings' residual was detecting?** An afternoon of work, no new
   dependency, no licence risk, full interpretability. **If yes, the embedding stream closes
   permanently** and §5 becomes a settled rejection rather than a deferred one. This is the
   highest-leverage open item in the document.
5. **Cross-architecture, cross-BLAS and cross-torch reproducibility.** UNVERIFIED — one machine (M4
   Max, arm64), one BLAS (Accelerate, `USE_MKL=OFF`), one torch (2.13.0). PyTorch explicitly
   disclaims "different platforms" and cross-release reproducibility in its own first sentence. There
   is **no citable published magnitude** for AVX2-versus-AVX-512 transformer divergence and none
   should be invented. Closable by engineering (pinned runtime plus container digest plus golden
   fixture in CI), not by argument.
6. **Will the Multilingual CORE Corpora be published under a permissive licence, and does `IP`
   independence survive on text where the label actually fires?** These two must be answered
   *together*: the +0.055/−0.190 independence result was measured where `IP` ranges 0.040–0.130
   against a 0.40 threshold, which is exactly the near-constant-output regime where a low correlation
   is the signature of a dead measurement rather than of independence. A permissive corpus licence
   alone is not enough to re-open TurkuNLP; it also needs independence re-measured on brand copy
   where `IP` reaches 0.770, and a chunk-aggregation scheme for a multi-label sigmoid with a
   defensible interval, which is an untested hypothesis today.

Two further items, noted rather than open, because they gate more than this decision: **~1000
labelled in-domain examples** is the single highest-leverage missing input in the project — it
unlocks conformal prediction, temperature scaling and the §6 validation protocol simultaneously —
and **a permissively licensed figurative-language corpus** is the only thing that would re-open
metaphor detection, which remains the most interesting unreached construct in the survey and a gap
`THE_TOOL.md` §7 already concedes.
