# HuggingFace Gatekeeping — Determinism and Licensing

Stream: GATEKEEPING. Two questions decide whether ANY HF model can enter the scoring path.
Everything below was executed or fetched on 2026-08-06. Probe scripts are preserved next to this
note so every number is reproducible: `research/gatekeep_det_probe.py` (repeat/batch/pad/thread
bit-exactness), `research/gatekeep_boundary_risk.py` (the 2-decimal flip question),
`research/gatekeep_independence.py` + `research/gatekeep_registers.py` (CDI redundancy),
`research/gatekeep_chunking.py` (saturation), `research/gatekeep_emotions_indep.py`,
`research/gatekeep_hedgehog.py`. Run with `HF_HOME` set and the project venv.

Test machine: Apple M4 Max, arm64, torch **2.13.0** built with `BLAS_INFO=accelerate`,
`USE_MKL=OFF`, `USE_MKLDNN=OFF`, `CPU capability usage: DEFAULT`; transformers 5.14.1;
numpy 2.5.1; Python 3.12.11. **One machine, one BLAS, one torch version.** That bounds every
claim below and is stated again in §1.7.

---

## HEADLINE

**Determinism is not the blocker. Licensing and redundancy are.**

Pinned local transformer inference is **bit-exact** across repeat runs, across processes, and
across thread counts — provided batch size and padding are pinned. The one model that measures
formality is `cc-by-nc-sa-4.0` (disqualifying) and its training corpus (GYAFC) is
permission-gated. The one genuinely independent, licence-plausible candidate found is
`jeniakim/hedgehog`, and its blocker is a ShareAlike training corpus plus abandonment risk.

---

# QUESTION 1 — IS PINNED LOCAL TRANSFORMER INFERENCE REPRODUCIBLE?

## 1.1 What PyTorch itself says (a: the documentation)

From `https://docs.pytorch.org/docs/2.7/notes/randomness.html`, verbatim:

> "Completely reproducible results are not guaranteed across PyTorch releases, individual
> commits, or different platforms."

> "results may not be reproducible between CPU and GPU executions, even when using identical
> seeds."

`torch.use_deterministic_algorithms()` — verbatim from
`https://docs.pytorch.org/docs/2.7/generated/torch.use_deterministic_algorithms.html`:

> lets you "configure PyTorch to use deterministic algorithms instead of nondeterministic ones
> where available", and "throw an error if an operation is known to be nondeterministic (and
> without a deterministic alternative)."

Its definition of determinism, verbatim, is the load-bearing sentence for us:

> "algorithms which, given the same input, and when run on the same software and hardware,
> always produce the same output"

**Read that carefully: PyTorch's own definition of determinism is scoped to identical software
AND hardware.** It is not a claim about portability. Also verbatim:

> "This setting alone is not always enough to make an application reproducible."

**Crucially for us:** essentially every operation in the nondeterministic list is qualified
"when called on a CUDA tensor" or "when attempting to differentiate". The CPU-side entries are
`index_put_`/`put_` with `accumulate=True`, `index_copy`, and `Tensor.__getitem__` when
differentiating. **A forward-only, inference-mode, CPU transformer classifier touches none of
them.** `atomicAdd` is never mentioned on either page — that is a CUDA concern, and our path is
CPU. This is why the empirical result below is bit-exact rather than merely close.

## 1.2 What is actually bit-exact (empirical, `SamLowe/roberta-base-go_emotions`, 28 labels)

| Axis varied | Bit-exact? | Max logit divergence |
|---|---|---|
| 5 repeat runs, identical config | **YES** | **0.0** |
| Separate OS processes (4 runs) | **YES** (identical SHA-256 of the logit array) | **0.0** |
| `OMP`/torch threads = 1, 2, 4, 8 | **YES** | **0.0** |
| Batch size 1 → 2 → 4 → 8 (with padding) | NO | 9.54e-06 |
| Pad-to-512 vs no padding, batch 1 | NO | 3.34e-06 |

Two findings, and they point in opposite directions:

1. **Thread count had ZERO effect.** Not "small" — bit-identical at 1, 2, 4 and 8 threads, in
   separate processes. The brief expected `OMP_NUM_THREADS` to matter. On this architecture it
   does not, because transformer inference is dominated by GEMMs whose reduction order Accelerate
   does not vary with the thread pool, and there is no cross-batch reduction in a forward pass.
2. **Batch size and padding DO perturb**, at ~1e-5 logits / ~2e-6 probability. Cause is not
   nondeterminism: it is that padding changes the tensor shapes handed to BLAS, which changes
   kernel selection and therefore floating-point accumulation order. It is a *deterministic*
   function of batch composition — the same batch always gives the same answer — but it means a
   text's score depends on **what else was in its batch**. That is the real hazard, and it is
   fully controllable.

## 1.3 THE KEY PRACTICAL QUESTION (d): does it ever change a rounded score?

Measured over **672 scores** (24 brand-copy-like sentences × 28 labels),
`/tmp/gatekeep_boundary_risk.py`:

```
observed_perturbation_eps                 2.14e-06
min_distance_to_rounding_boundary         2.51e-05   (11x larger than eps)
scores_within_eps_of_boundary             0
observed_2dp_flips                        0
analytic_P_flip_per_score                 4.29e-04
n_scores_before_one_flip_expected         ~2333
```

**Answer, stated honestly in two parts:**

- **If batch size and padding are pinned: the flip probability is exactly ZERO, not small.**
  Output is bit-exact, so rounding cannot differ. This is the defensible configuration.
- **If batch size or padding is allowed to vary: the flip probability is ~1 in 2333 per
  reported score.** Not zero. A profile reporting ~10 model-derived numbers, recomputed
  quarterly, would hit a 2-decimal disagreement roughly once every ~230 profile-recomputations.
  That is rare enough to be invisible in testing and frequent enough to eventually appear in
  front of a customer, in a product whose entire pitch is reproducibility. **Do not rely on
  "close enough"; pin the batch.**

The honest framing: "deterministic enough" is the wrong claim to make. **"Bit-exact under a
pinned configuration" is available and is a strictly stronger claim.** Take the stronger one.

## 1.4 What must be pinned (the answer to d, operationally)

1. **Model SHA** — the git revision, not the tag. `revision="<sha>"` on every
   `from_pretrained`, plus SHA-256 of the weight file verified at load.
2. **`batch_size = 1` and `padding = False`.** This is the single most important item and it is
   free: it removes the only perturbation observed. Score one unit at a time.
3. **torch version**, exactly (`==2.13.0`), and transformers exactly. PyTorch disclaims
   cross-release reproducibility in its own first sentence.
4. **`torch.inference_mode()` + `model.eval()`** — no dropout, no grad, no autograd
   nondeterminism surface.
5. **`dtype=torch.float32` explicitly.** Do not accept whatever the checkpoint carries.
6. **Record but do not rely on:** thread count (measured irrelevant here — record it anyway so a
   future divergence is diagnosable), BLAS identity, CPU architecture.
7. **Pin the tokenizer too.** It is part of the artifact; a tokenizer change silently changes
   chunk boundaries.

Thread count is *not* on the must-pin list on the evidence — but pinning `torch.set_num_threads(1)`
costs nothing and makes the claim unconditional. Recommend it.

## 1.5 Is ONNX Runtime more reproducible? (c)

**On the published evidence, no — and for cross-machine use it is arguably worse.** I found no
ONNX Runtime document claiming bit-reproducibility. What the docs do say
(`https://onnxruntime.ai/docs/performance/model-optimizations/graph-optimizations.html`),
verbatim:

- GELU/Attention approximations: "The impact on accuracy is negligible based on our evaluation",
  "F1 score for a BERT model on SQuAD v1.1 is almost same (87.05 vs 87.03)". **"Almost same" is
  the opposite of the guarantee we need.**
- Layout optimizations "change the data layout for applicable nodes", and for offline-serialized
  models: "if model has layout optimized for AVX2, the offline model would require CPUs that
  support AVX2", with the instruction to use "the exact same options ... and hardware".

That last clause is decisive: ONNX Runtime's optimizer **bakes an instruction-set assumption into
the artifact**. That converts the AVX2-vs-AVX-512-vs-NEON question from a latent numerical risk
into an explicit portability constraint. Three optimization levels
(`ORT_DISABLE_ALL`/`BASIC`/`EXTENDED`/`ENABLE_ALL`) each change the graph, and all are on by
default.

If ONNX is ever used, it must be `ORT_DISABLE_ALL` — which discards the reason to use it.
**Recommendation: stay on PyTorch CPU, pinned. Do not adopt ONNX for reproducibility reasons.**
INT8-quantized ONNX (offered for `SamLowe/roberta-base-go_emotions`) is strictly disqualified:
quantization changes outputs by far more than 1e-6.

## 1.6 Comparison to what we ALREADY ship (e) — our existing rule IS inconsistent

`en_core_web_sm` 3.8.0 (MIT) pipeline: `['tok2vec','tagger','parser','attribute_ruler','lemmatizer','ner']`.
`tok2vec`, `tagger` and `parser` are neural (thinc 8.3.13). **We already run neural inference in
the scoring path, and the CDI depends on it** — every closed-class rate comes from the tagger, and
`stance` comes from the dependency parse. Verified: 5 runs give identical tags, deps and heads.

The comparison is uncomfortable for the existing rule:

| | `en_core_web_sm` (shipped) | pinned HF classifier |
|---|---|---|
| Neural | yes | yes |
| Determinism observed | identical output, 5 runs | **bit-exact** logits, 5 runs + 4 processes + 4 thread counts |
| Version-pinnable | yes (3.8.0) | yes (git SHA — *finer* granularity than a spaCy version) |
| SHA-verifiable weights | not routinely done | yes, safetensors + SHA-256 |
| Output type | **argmax label** (tags/deps) | **continuous probability** |
| Cross-version stability | **UNVERIFIED by us** | UNVERIFIED by us |

**Conclusion: on determinism grounds there is no principled line that admits `en_core_web_sm` and
excludes a pinned, SHA-verified HF classifier. If anything the HF artifact is the better-controlled
one.** The existing rule, if stated as "no neural models", is inconsistent and should be restated.

**But there is one real asymmetry, and it favours the status quo.** spaCy's tagger output is an
**argmax over a discrete label set**. A 1e-6 logit perturbation almost never changes an argmax —
it would need a near-tie between two tags. A transformer *probability* is reported continuously, so
a 1e-6 perturbation lands directly in the reported number and can cross a rounding boundary
(§1.3). **The right restatement of the rule is therefore not "neural is fine" but:**

> Neural components are admissible in the scoring path when (i) the artifact is version-pinned and
> SHA-verified, (ii) inference is forward-only on CPU under a pinned batch/padding configuration,
> and (iii) **the reported quantity is a count, a rate, or a discrete label — not a raw
> probability.** Continuous model probabilities require an explicit reproducibility argument.

That rule admits `en_core_web_sm`, admits `hedgehog` (which yields a *count* of hedge cues),
and correctly forces a harder look at anything reporting a pooled probability.

## 1.7 What I could NOT verify — stated plainly

These are the gaps that matter most for the Q1→Q3 comparability claim, and I could not close them
on one machine:

- **Cross-architecture (AVX2 vs AVX-512 vs ARM NEON).** Not tested. I had arm64/Accelerate only.
  This is the single largest open risk and PyTorch explicitly disclaims it ("different platforms").
- **Cross-torch-version.** Not tested; only 2.13.0 available. PyTorch disclaims it in its first
  sentence, so assume it breaks and pin.
- **Cross-BLAS (MKL vs OpenBLAS vs Accelerate).** Not tested. This build had `USE_MKL=OFF`.
- **Quantified published magnitudes for the above.** I did not find a citable published
  measurement of AVX2-vs-AVX-512 transformer output divergence. **UNKNOWN — do not invent one.**

**Mitigation that removes the whole class of risk:** pin the artifact *and* the runtime together
(lockfile + container image digest), and store a **golden-output fixture** — a small set of texts
with their expected scores, asserted bit-exact in CI. If the runtime, BLAS or CPU ever changes, the
fixture fails loudly instead of silently shifting a customer's Q3 profile. This is the concrete
engineering answer to "is a Q1 profile comparable to a Q3 profile": **make it a tested invariant,
not an assumption.**

---

# QUESTION 2 — LICENSING AND PROVENANCE

## 2.1 Licences that actually appear (a)

The HF REST API does **not** expose total counts per licence (cursor pagination only; no
`X-Total-Count` returned for model list queries — verified). So licence *prevalence* is
**UNKNOWN**; I refuse to invent counts. What is verified is which licence strings exist and how
they bear on commercial use:

| Licence tag | Commercial use | Verdict for us |
|---|---|---|
| `apache-2.0` | yes, patent grant | **CLEAN** |
| `mit` | yes | **CLEAN** |
| `bsd-3-clause` | yes | CLEAN |
| `cc-by-4.0` | yes, attribution | **CLEAN with attribution obligation** |
| `cc-by-sa-4.0` | yes, **ShareAlike** | **RISK — copyleft on adaptations** |
| `cc-by-nc-4.0` | **NO** | **DISQUALIFYING** |
| `cc-by-nc-sa-4.0` | **NO** | **DISQUALIFYING** |
| `cc-by-nc-nd-4.0` | **NO**, plus NoDerivatives | **DISQUALIFYING** |
| `openrail` / `creativeml-openrail-m` | yes, but with **use-based restrictions** | Needs counsel; behavioural conditions propagate downstream |
| `llama3.x` / bespoke community licences | conditional (MAU thresholds, naming, acceptable-use) | Needs counsel; not "open" |
| `gpl-3.0` / `agpl-3.0` | yes, but strong copyleft | **RISK** for a proprietary product |
| `other` / absent | **UNKNOWN** | **Treat as unlicensed = DISQUALIFYING** |

**The most important operational rule: absent licence metadata is not permissive.** Verified cases
of *no* licence field at all on otherwise-attractive models:
`j-hartmann/emotion-english-distilroberta-base` (514,388 downloads/30d, 503 likes — popularity is
no evidence of licence), `textattack/roberta-base-CoLA`,
`j-hartmann/concreteness-english-distilroberta-base`, `GroNLP/mdebertav3-subjectivity-english`.
All four are disqualified on that basis alone, regardless of merit.

This project already applies exactly this standard to Brysbaert concreteness
(`research/18-brysbaert-licence-settled.md`: "There is no reuse grant of any kind"). **Consistency
demands the same treatment of unlicensed HF models.** It would be indefensible to reject Brysbaert
for a missing grant and accept an unlicensed HF checkpoint.

## 2.2 Does a model inherit its training data's restrictions? (b)

**The honest answer is that this is unsettled, and I am not counsel.** What can be stated:

- The two positions are (i) model weights are an **adaptation/derivative** of the training corpus,
  so corpus terms flow through; (ii) training is a **transformative statistical process** and the
  weights are a new work not distributing the corpus. Litigation and regulatory practice as of
  now have not produced a settled rule.
- A uploader's declared licence (e.g. MIT) covers **only what the uploader can grant.** If the
  corpus licence in fact reaches the weights, an MIT tag on the repo does not cure it. HF's own
  ToS supports this reading, verbatim: content "is intended to remain under the terms of such
  license when further accessed, distributed, or used" and "Neither party is permitted to remove
  reference to any such license."
- **Practical posture:** treat a non-commercial or ShareAlike corpus as a live risk requiring
  counsel sign-off, not as cured by the repo tag.

**FLAG FOR COUNSEL — the specific risk cases named in the brief, all verified:**

- **GYAFC / Yahoo L6** (`s-nlp/roberta-base-formality-ranker`). The corpus is **not
  redistributed**; the GitHub repo has **no licence file** and access is by emailing the authors
  with "your affiliation and a short description of how you will be using the data". The model
  itself is tagged **`cc-by-nc-sa-4.0`**. So this one does not even need the inheritance question
  answered — **the model licence alone disqualifies it.** (The commonly-repeated Yahoo L6
  prerequisite is *not* stated on the GYAFC repo page and I could not confirm it from the ACL
  landing page; **UNKNOWN**, and moot given the NC tag.)
- **GoEmotions / Reddit** (`SamLowe/roberta-base-go_emotions`). Model licence **`mit`** with a
  real `LICENSE` file present (verified: "MIT License, Copyright (c) 2023 SamLowe"). Dataset
  `google-research-datasets/go_emotions` is tagged **`apache-2.0`** (verified via the datasets
  API). This is the cleanest chain found. Residual risk is not the licence but the **underlying
  Reddit content and its authors' terms** — Reddit's API terms are not the dataset's licence, and
  the dataset licence covers Google's annotations. Counsel question, lower severity.
- **Brysbaert norms.** Already settled adversely in this project
  (`research/18-brysbaert-licence-settled.md`): "all rights are held exclusively by Psychonomic
  Society, Inc.", supplementary data "available to authorized users". Any HF model fine-tuned on
  Brysbaert concreteness inherits an unresolved question from a corpus we have already concluded
  we may not reuse. `j-hartmann/concreteness-english-distilroberta-base` additionally has **no
  licence** and **10 downloads/30d**. Reject twice over.
- **Szeged Uncertainty Corpus** (`jeniakim/hedgehog`) — *not* in the brief's list but it is the
  binding issue for my best candidate. Verified from `rgai.inf.u-szeged.hu/node/160`, verbatim:
  "The resources can be used free of charge under the licence Creative Commons Attribution Share
  Alike." **No version number is given** — itself a defect. ShareAlike is *not* non-commercial, so
  commercial use is permitted; the question is whether the weights are an "adaptation" triggering
  ShareAlike on our side. **This project has already rejected AFINN for ODbL copyleft and
  SentiWordNet for propagating ShareAlike** (`research/21-consistency-audit.md` item 5).
  Consistency says hedgehog gets the same scrutiny.

## 2.3 What HuggingFace's own ToS says (c)

From `https://huggingface.co/terms-of-service` (effective 2022-09-15), verbatim:

- Licences travel with content: such content "is intended to remain under the terms of such license
  when further accessed, distributed, or used"; "Neither party is permitted to remove reference to
  any such license."
- Responsibility is entirely the user's: "You are solely responsible for the Content you post";
  "Any Content you download, access or use from us or another User, is at your own risk"; "You are
  solely and exclusively responsible for your use of the Services!"
- No warranty of accuracy: content is provided "as is" and "as available"; "We disclaim all
  warranties or guarantees of any kind, express or implied"; "We further disclaim all warranties
  or guarantees about the accuracy, reliability or benefits of any Services."
- **There is no clause in which HF reviews, verifies or guarantees licence metadata.**

**Consequence: the `license:` field is an unverified self-declaration by an uploader, and HF
explicitly disclaims its accuracy.** So "the API says MIT" is necessary but not sufficient. We
must archive the evidence ourselves (§2.4).

## 2.4 A defensible provenance record (d)

Retain, per model, in-repo and immutable:

1. **Model ID + exact git revision SHA** (not a tag/branch — those move).
2. **SHA-256 of every downloaded file** used at inference (weights, config, tokenizer, vocab,
   merges), computed locally and asserted at load time.
3. **Verbatim licence snapshot**: the `LICENSE` file if present, the `license:` field from the API
   response, and the raw API JSON, all with retrieval timestamp.
4. **Full model card archive** (`README.md` raw) at that revision — cards get edited; the claims we
   relied on must be frozen.
5. **Training-data provenance as stated by the card**, plus the licence of each named dataset
   fetched from the datasets API, with timestamp.
6. **Runtime manifest**: torch/transformers/numpy versions, BLAS identity from
   `torch.__config__.show()`, CPU architecture, thread count, batch size, padding mode, dtype.
7. **Golden-output fixture**: input texts → expected outputs, asserted bit-exact in CI (§1.7).
8. **Counsel decision record**: who approved, on what basis, on what date, for which revision.

Items 1–3 make the licence claim auditable; 6–7 make the *measurement* claim auditable. Both are
needed, because our positioning asserts both.

**Prefer `model.safetensors` over `pytorch_model.bin`.** Note `jeniakim/hedgehog` ships only
`pytorch_model.bin` at its pinned revision — a pickle. transformers 5.14.1 defaults to
`weights_only=True` (verified in `modeling_utils`), which mitigates arbitrary-code execution, but
a safetensors conversion committed to our own storage would be cleaner.

---

# CANDIDATE ASSESSMENT — independence is where most of these die

## The independence test, and a warning about my own evidence

I built a 6-register probe (`/tmp/gatekeep_registers.py`: legal, corporate, brand-warm,
casual-expressive, support-plain, narrative), grew each past the CDI's 654-word gate, and
correlated model output against our shipped CDI via `prototype/voiceprint.py`.

**Stated up front: n=6 synthetic registers is weak evidence, and this project has already been
burned by exactly this.** `research/22-what-to-add-measured.md` records that four hand-written
exemplars gave POS entropy r=0.994 and sentence-length CV r=0.947 — apparently redundant features
that turned out independent on the real 15-register data. My correlations below are **directional
only**. Two of them are outright degenerate: `expressiveness` was 0.0 in 5 of 6 registers (my
texts lacked punctuation variety), which manufactured spurious r≈1.000 against several emotion
labels, and `adjective_density` returned **Insufficient in 6/6** registers. Any adopt decision
must re-run this against `norms/liwc22_norms.csv` register data or a real brand corpus.

## `s-nlp/roberta-base-formality-ranker` — REJECT (licence, and it fails at our text length)

- Licence **`cc-by-nc-sa-4.0`** (verbatim from API and card front-matter). **Non-commercial.
  Disqualifying for Adobe. This alone ends it.**
- 124,647,684 params; `max_position_embeddings` 514; outputs `{0: informal, 1: formal}`.
- 26,636 downloads/30d, 22 likes, last modified **2023-09-08**.
- Even setting licence aside, it **fails our length constraint in an instructive way.** Scored as
  512-token chunks with mean-pooled probability, it returned **0.9955 for our most informal
  register** (casual_expressive, CDI −29.70) and 0.9966 for legal (CDI 64.00) — it **saturates at
  ~0.99 on any multi-sentence input**. Chunk-level r with CDI was −0.0105, which naively looks
  like independence and is in fact **the signature of a dead measurement**.
- Scored per-sentence and mean-pooled (as trained — GYAFC is sentence-level), the signal returns
  and so does the redundancy: **r = +0.680, rho = +0.486 with our CDI.** Partly-to-substantially
  redundant with what we already ship.
- **This is the single most important methodological lesson in this report: a low correlation with
  the CDI is not evidence of independence. It can equally mean the model has stopped measuring
  anything.** Any future candidate must be checked for output variance across registers *before*
  its correlation is interpreted. A model whose output range collapses is not independent, it is
  broken at our text length.

## `SamLowe/roberta-base-go_emotions` — PROMISING, but not on this evidence

- Licence **`mit`**, real `LICENSE` file present. Training data `go_emotions` tagged
  **`apache-2.0`**. **Cleanest licence chain found.**
- 124,667,678 params; `max_position_embeddings` 514; 28 multi-label sigmoid outputs.
- **935,796 downloads/30d, 684 likes, last modified 2026-05-13** — actively maintained, by far the
  healthiest dependency profile of any candidate here.
- Determinism: **bit-exact** on repeats/processes/threads; the §1.2–1.3 measurements are this model.
- Independence: `r(CDI, neutral) = +0.375`. Encouragingly modest. **But** most of the 28 labels
  never fire on brand copy (only 9 exceeded 0.05 mean), and the `r_expr ≈ 1.000` figures are
  artefacts of my degenerate expressiveness column — I do **not** believe them and neither should
  anyone else.
- Real obstacles beyond evidence quality: (i) it outputs a **continuous probability**, which is the
  case §1.6 says needs an explicit reproducibility argument; (ii) **28 correlated outputs collide
  head-on with our ~6.75 effective dimensionality** and our multiple-comparison discipline;
  (iii) Reddit-trained on short conversational turns — **domain mismatch with brand copy is
  severe**, and this project has already documented an analogous failure
  (`research/00f-empath-fails-on-brand-copy.md`).
- **Verdict: promising, do not adopt yet.** It would need to be reduced to a small number of
  pre-specified, interpretable aggregates and re-tested on real register data.

## `jeniakim/hedgehog` — ADOPT-AFTER-TESTING (the one genuinely valuable candidate)

This is the only candidate that measures something our closed-class and dependency-parse features
**demonstrably cannot reach**, at a text length brands have, with a plausible licence.

- Licence **`mit`** (verbatim, API + card front-matter).
- BERT token-classification, 5 labels: `C` certain, `D` doxatic, `E` epistemic, `I`
  investigation, `N` condition. `max_position_embeddings` 512. Parameter count **UNKNOWN** from
  the API (`safetensors` field null at the pinned revision; it ships `pytorch_model.bin`).
- 479 downloads/30d, 4 likes, last modified **2022-03-30**. **Low popularity and four years
  stale — a genuine abandonment/dependency risk that must be weighed against its value.**
- **It fills a documented, quantified hole.** Correct citation is
  `research/_expand-metadiscourse.md` §7 (not research/22): our detector is `tag_ == MD` only, and
  against the 449-item CC BY stance list only **11 of 155 hedge items are modals — a 93% non-modal
  share**, i.e. `MD` "sees at most 7% of the hedge inventory". Verified live:
  - "We **believe** this is **probably** the best approach" → `believe`=D, `probably`=E
  - "**If** you need more capacity..." → `If`=N
  - "Results **suggest** a modest improvement" → `suggest`=E

  Not one of those is an `MD` modal. Our current detector scores all three as zero hedging.
- **Card-claim risk investigated and resolved favourably.** The card warns the model "cannot be
  used directly with Transformers `pipeline` and classes; doing so would generate incorrect
  outputs." I tested this: with `AutoModelForTokenClassification` and labels ordered
  `["C","D","E","I","N"]`, it **reproduced the card's own example exactly** (`perhaps` → `E`, all
  other tokens → `C`). The hazard is real but specific: `config.json` carries useless
  `LABEL_0..LABEL_4`, so **the label order must be hard-coded and asserted against a fixture**.
  Without that, a silent relabelling would be undetectable.
- **Determinism: bit-exact**, 3 repeats identical counts.
- **It solves the chunk-aggregation problem structurally, which is why it is the best fit here.**
  Because it is token classification, the document-level statistic is a **RATE — hedge cues per
  100 tokens — the same statistical object as every other measure we ship**, so it inherits our
  existing multinomial-interval machinery and length gates instead of needing a new theory of
  pooled probabilities. Measured stride sensitivity at 200/300/400/500 wordpieces: **12 cues at
  every stride.** Chunk boundaries did not move the number. That is the cleanest answer to
  constraint 5 available from any candidate.
- **Independence: r(CDI, hedge_rate) = −0.104, rho = −0.200.** Independent of formality. Overlap
  with our existing `modal_rate` is only **r = +0.319**, so it is not a re-measurement of what we
  already have. It also behaves sensibly: `support_plain` scored highest (3.61/100, all `N`
  conditionals — "If it does not arrive, look in your spam folder"), legal and narrative scored 0.
- **Blockers, three real ones:** (i) Szeged corpus is **CC BY-SA, version unstated** — ShareAlike,
  the same copyleft family this project already rejected twice; needs counsel. (ii) Four-year-stale,
  479 downloads/30d, ships only a pickle, and label order is undocumented in config. If counsel
  clears ShareAlike, mitigate (ii) by vendoring: convert to safetensors, store under our own SHA,
  hard-code and fixture-assert label order. (iii) **The competing non-neural option below.**

### The comparison that actually decides hedgehog: it is not competing with `MD`, it is competing with a CC BY lexicon

I nearly filed this as "fills a 93% gap" and stopped. That would have been the wrong analysis.
`research/_expand-metadiscourse.md` already identifies a **CC BY 4.0** route to the same construct
— the Shen & Tao (2021) 449-item Hyland-derived stance list (figshare
`10.6084/m9.figshare.13720711.v2`, licence confirmed via the figshare API). **So the honest
question is not "does hedgehog beat `tag_ == MD`" (it trivially does) but "does hedgehog beat a
CC BY lexicon plus spaCy POS/dep guards?"** — an option with a cleaner licence, no new dependency,
and no neural component at all.

That same note names the lexicon route's hard part, twice: *about* is "a preposition in 'a book
about design' but an approximator in 'about twenty pounds'", and *doubt* the noun vs the verb needs
"a VERB POS constraint". Those guards are hand-built, per-item, and are exactly where a word-list
approach leaks. So I tested hedgehog on minimal pairs holding the word constant and varying only
the context:

| Sentence | Target | hedgehog |
|---|---|---|
| "Results **suggest** a modest improvement." | evidential → hedge | **`suggest`=E** ✓ |
| "Please **suggest** a topic for the next webinar." | imperative request → not a hedge | **none** ✓ |
| "It **appears** the cache was stale." | evidential → hedge | **`appears`=E** ✓ |
| "She **appears** on stage at eight." | literal → not a hedge | **none** ✓ |
| "We **doubt** the delay will affect delivery." | verb → hedge | **`doubt`=E** ✓ |
| "There is some **doubt** about the timeline." | noun | `some`=E, `doubt`=E (defensible) |
| "We shipped **about** twenty new templates." | approximator → hedge | **missed** ✗ |
| "This is a book **about** design systems." | preposition → not a hedge | none ✓ (correct) |

**This is the genuine argument for the model over the lexicon, and it is a specific one:**
hedgehog resolves `suggest`/`appears`/`doubt` **by context, with no hand-written guard**, getting
all four of the hardest minimal pairs right — including the two *negative* cases where a naive
lexicon would produce a false positive. It misses approximator *about*, so it is not a superset.

**Consequence for the recommendation:** the two routes are complementary, not substitutes, and the
lexicon should be built first because its licence is cleaner and it needs no new dependency. The
defensible role for hedgehog is **as a validation instrument against which the lexicon's POS guards
are tuned and their false-positive rate measured** — a role that does not put a CC BY-SA-derived
artifact in the shipped scoring path at all, and therefore **does not require the ShareAlike
question to be resolved.** If it later earns a place in the scoring path, that is a second decision
needing counsel. Framed this way it is adoptable now, at low risk, for real value.

## Rejected without deep assessment

- `j-hartmann/emotion-english-distilroberta-base` — **no licence field at all**, despite 514,388
  downloads/30d. Popularity is not a licence.
- `cardiffnlp/twitter-roberta-base-sentiment-latest` — `cc-by-4.0` (clean), 2,568,432 dl/30d, but
  **sentiment is not brand voice**, tweet-trained (domain mismatch), and redundant with the
  valence work already scoped.
- `facebook/bart-large-mnli` (`mit`, 407,344,133 params) and `cross-encoder/nli-deberta-v3-base`
  (`apache-2.0`, 184,424,963) — zero-shot classification means **the label set becomes a free
  parameter**, i.e. the analyst's prompt determines the score. That reintroduces precisely the
  unauditability we reject hosted LLMs for. Determinism would hold; construct validity would not.
- `sentence-transformers/all-MiniLM-L6-v2` (`apache-2.0`, 22,713,728 params, **max_seq_length
  256**) and `all-mpnet-base-v2` (`apache-2.0`, 109,486,978, max_seq_length 384) — embeddings, not
  measurements. No interpretable axis, no norms, no intervals. Also note the 256/384 limits are
  *tighter* than 512.
- `textattack/roberta-base-CoLA` — no licence, 10,408 dl/30d, last touched 2021.
- `j-hartmann/concreteness-english-distilroberta-base` — no licence, **10 downloads/30d**,
  Brysbaert-adjacent provenance.
- `GroNLP/mdebertav3-subjectivity-english` — no licence field; subjectivity likely redundant with
  formality/stance.
- `gljj/politeness-model` — `apache-2.0` but 57 dl/30d, 0 likes, `LABEL_0..4` with no card
  documentation of what the labels mean. Unusable as a measurement without a construct definition.
- `cointegrated/roberta-base-formality` — no licence, **76 downloads/30d**. Also formality =
  redundant.
- All `mradermacher/*-GGUF` hits — quantized generative LLMs. Quantization plus generation:
  disqualified on determinism and on construct grounds.

---

## BOTTOM LINE

1. **Determinism is a solved problem, better than expected.** Bit-exact across repeats,
   processes and thread counts, given pinned batch size and padding. Do not settle for
   "deterministic enough" — the stronger claim is available for free. The unclosed risks are
   cross-architecture, cross-torch and cross-BLAS, all of which should be handled by pinning the
   runtime and asserting a golden-output fixture in CI rather than by argument.
2. **Our existing "no neural" rule is inconsistent** and should be restated as the three-part
   test in §1.6 — which keeps `en_core_web_sm`, admits count/rate-valued models, and puts the
   burden of proof on continuous probabilities.
3. **Licensing kills more candidates than determinism does.** Absent licence metadata must be
   read as unlicensed, and HF's ToS disclaims the accuracy of the metadata that is present.
4. **The formality model is redundant AND non-commercial** — the predicted failure mode, twice
   over. It also demonstrated that a low CDI correlation can mean a dead measurement rather than
   an independent one.
5. **Exactly one candidate is worth pursuing: `jeniakim/hedgehog`** — MIT, independent (r=−0.10
   with CDI), bit-exact, chunk-boundary-insensitive, count-valued so it fits our existing interval
   machinery, and it resolves hedge/non-hedge ambiguity **by context** on the exact minimal pairs
   (`suggest`, `appears`, `doubt`) where the CC BY lexicon route needs hand-built POS guards.
6. **But its right first role is off the scoring path.** A CC BY 4.0 lexicon already reaches the
   same construct with a cleaner licence and no new dependency, so build that first and use
   hedgehog to **measure the lexicon's false-positive rate**. That captures most of the value,
   needs no counsel decision, and defers the CC BY-SA inheritance question until there is evidence
   it is worth asking. If it is later proposed for the scoring path, gate on (a) counsel clearing
   ShareAlike, (b) re-testing independence on real register data rather than my n=6 synthetic
   probe, (c) vendoring to safetensors with a label-order fixture.
7. **Net recommendation to the instrument: add no HuggingFace model to the scoring path yet.**
   Determinism would permit it; licence cleanliness and redundancy do not, for every candidate
   examined. The single highest-value use of a HF model here is as an **off-path validator**.
