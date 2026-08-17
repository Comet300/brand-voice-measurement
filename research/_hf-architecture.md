# Pinned Local HuggingFace Models — Architecture Assessment

Assessment of whether pinned local HF models should enter the brand voice instrument, and if so how.
Everything below marked "measured" was run in this session against `.venv` (torch 2.13.0,
transformers 5.14.1, spaCy 3.8.14, sentence-transformers 5.6.1 — all already installed).

**Verdict in one line: NO neural model clears all five hard constraints simultaneously. The
architecture below is specified anyway, because it is the only shape that would be admissible, and
because specifying it is what makes the refusal defensible rather than merely conservative.**

---

## 0. A defect in my own probe, disclosed

My first pass counted `[CLS]` and `[SEP]` as metaphor tokens, because the metaphor model emits
`LABEL_1` (I-METAPHOR) at position 0 and `LABEL_0` (B-METAPHOR) at the final position on every
input. That inflated every rate and produced a nonsense 60% metaphor rate on flat copy. Caught by
running a wholly literal control sentence ("The cat sat on the mat...") and printing the per-token
labels: the only two flagged tokens were the special tokens.

All figures in this document are post-correction (`word_ids() is not None`, or slicing `[1:-1]`).
The corrected numbers *strengthened* the adverse chunking finding rather than weakening it, so the
conclusion does not rest on the bug. Recorded because a measurement instrument that hides its own
measurement errors has no standing to demand determinism from anyone else.

---

## 1. THE TIERING QUESTION

**Valentin's instinct is right, but the reason he gave is not the strongest one available.**

The weak argument — "it is not arithmetic on the text" — does not survive contact with what we
already ship. `passive_rate` is not arithmetic on the text either. It is arithmetic on the output of
a *neural* model: en_core_web_sm's dependency parser, a statistical model with weights, trained on
OntoNotes, which is wrong some percentage of the time. If "arithmetic on the text" is the criterion,
`passive_rate` and `imperative_rate` are not OBSERVED, and we already tier them as OBSERVED. The
criterion as stated is inconsistent with the shipped instrument.

So the tier boundary is not neural-vs-arithmetic. Three criteria actually distinguish the tiers:

| Criterion | OBSERVED | DESCRIBED | INFERRED |
|---|---|---|---|
| Is the construct **definable without the model**? | Yes — the model is a *detector* of an independently defined thing | Yes, relative to a named reference | No — the construct is whatever the labels encode |
| Does a **competent human with the codebook** reproduce the value? | Yes | Yes, given the reference | No |
| Does the number **mean anything without the model's training distribution**? | Yes | Yes | No |

`passive_rate` passes all three: "sentence contains a passive construction" is defined by English
grammar, not by spaCy. A linguist with the same definition and no parser gets the same count.
spaCy's parser is a *fallible instrument for an externally defined quantity* — exactly like a
thermometer, which is also not arithmetic on the air. If the parser mislabels, it is **wrong**, and
wrong against a standard that exists independently.

A metaphor-detector score fails criterion 1 and 3. "Metaphor" is not defined by English grammar; it
is defined by **MIPVU** (Steen et al. 2010), a 200-page annotation protocol whose inter-annotator
agreement is itself a research finding. The number the model emits is not "the metaphor rate" — it
is "the rate at which a DeBERTa fine-tuned on 4 registers of 1990s British English approximates the
MIPVU judgements of the VU Amsterdam annotators." There is no model-independent standard the score
can be wrong against. Change the model, the construct changes.

**Conclusion: a neural model score is DESCRIBED at best, and only when the reference is named as the
model artifact itself, not as the construct.**

Not OBSERVED — no model-independent definition, not human-reproducible.
Not automatically INFERRED — it is not a psychological attribution; MIPVU is a *linguistic* protocol
with published guidelines, which is exactly what DESCRIBED means ("stylometric characterisation
against a named reference").

Two consequences that must be enforced in the reporting layer:

1. **The reference must be the artifact, not the construct.** Permitted string: "12.4% of words are
   flagged as metaphorical by `HiTZ/deberta-base-metaphor-detection-en@3e074ec5`, which scores
   F1 73.79 on VUAM." Banned string: "your copy is 12.4% metaphorical." The first is a DESCRIBED
   claim about a named instrument. The second is an OBSERVED claim we cannot support.
2. **It slides to INFERRED the moment it is interpreted.** "Your copy is figurative/imaginative/
   evocative" is INFERRED and needs local validation evidence to ship at all. This matters because
   the *only commercially interesting reading* of a metaphor score is the INFERRED one — which means
   the tier that permits shipping is not the tier anyone wants to buy.

**The general rule for the tier table:** a model output is DESCRIBED if the model is a fallible
detector of an externally defined construct AND the artifact is named in the claim. It is INFERRED
if the construct is defined by the training labels. It is never OBSERVED, because OBSERVED means
another party can audit the number from the text and the codebook — and no one can audit a
transformer forward pass without the transformer.

---

## 2. UNCERTAINTY — what is implementable and deterministic

Researched all four options. **Conformal prediction is the right method and we cannot use it**, for
a reason that is not about determinism.

### Coverage guarantee, verified

From Angelopoulos & Bates, *A Gentle Introduction to Conformal Prediction and Distribution-Free
Uncertainty Quantification*, arXiv:2107.07511 (v6, 7 Dec 2022), extracted from the PDF text layer:

> 1−α ≤ P(Y_test ∈ C(X_test)) ≤ 1−α + 1/(n+1)     [their eq. (1)]

Theorem 1 is attributed to Vovk, Gammerman and Saunders, and requires `(X_i,Y_i)_{i=1..n}` and
`(X_test,Y_test)` to be **i.i.d.** The guarantee holds "no matter what (possibly incorrect) model is
used or what the (unknown) distribution of the data is" — genuinely distribution-free and
non-asymptotic, as briefed. Deterministic given a fixed calibration set: `q̂` is the
`⌈(n+1)(1−α)⌉/n` empirical quantile of the calibration scores, which is a sort and an index.

**The blocker, verbatim from their §3.2:** "Roughly speaking, our conclusion will that be choosing a
calibration set of size n = 1000 is sufficient for most purposes." And from §1: "we reserve a
moderate number (e.g., 500) of fresh i.i.d. pairs ... unseen during training ... **for use as
calibration data**."

Conformal prediction does not manufacture uncertainty from nothing. It **transfers** it from a
labelled calibration set. Per constraint 6 we have no labelled brand-voice data, so we cannot build
the calibration set, so there is no `q̂`. Conformal prediction is not blocked by our determinism
rule — it is blocked by the same missing labels that block fine-tuning. **This is the single most
important finding in this section: the method that looked most promising fails on the labelled-data
constraint, not the determinism constraint.**

A second, deeper problem even if labels appeared: i.i.d./exchangeability is violated by the thing we
actually do. Calibrating on brand A's copy and applying to brand B is a covariate shift, and every
customer corpus is a new distribution. Their §4.5 covers covariate shift but requires known
likelihood ratios, which we would not have.

### The other three

| Option | Deterministic? | Verdict |
|---|---|---|
| **MC dropout** | **No.** Dropout masks are sampled at inference. Seeding makes it *replayable*, not deterministic — the number becomes a function of RNG state, torch version and kernel scheduling. A Q1 profile stops being comparable to a Q3 profile on a torch upgrade. | **Disqualified by constraint 1.** Also it estimates the wrong thing: model-parameter uncertainty, not sampling uncertainty over the corpus. |
| **Deep ensembles** | **Yes**, if all N members are pinned and averaged. | Admissible but pointless here. N× the download and N× the inference (N × 700MB, N × 9.3s). And ensemble spread is *disagreement between checkpoints*, which is not a 95% interval over anything — it does not answer "would another sample of this brand's copy give a different number." |
| **Temperature scaling / calibration** | Yes — dividing logits by a fixed scalar T is deterministic. | **But T must be fitted on a labelled validation set** (Guo et al. 2017). Same blocker as conformal. And it is a monotone transform of the logits: it changes nothing about ranking or about which side of a threshold you land, it only makes the *probability* interpretable. Zero value for us without labels. |

### What IS implementable and deterministic

**The empirical between-document interval — the same machinery we already use, with the model
treated as a black-box feature extractor.** Do not put an interval on the softmax probability at
all. Put it on the *corpus aggregate*, computed from the spread of per-document scores:

    SE = s_doc / sqrt(n_docs),  interval = mean ± t_{0.975, n_docs−1} × SE

This is deterministic, needs no labels, and answers the question a brand actually asks ("is this the
brand's level, or this sample's?"). It is honest about what it covers: **sampling variability of
which documents were sampled, and nothing else.** It contains no term for model error, and the
reporting layer must say so, because the dominant error here is not sampling — it is the ±12.5pp
chunking artifact in §4 and the unquantified domain shift from 1990s BNC prose to brand copy.

**This is a weaker guarantee than our existing intervals**, and the asymmetry must be disclosed. Our
CDI interval is calibrated multinomial with a measured K = 1.26. A neural aggregate interval is a
between-document t-interval with an unquantified bias term. Displaying both in the same column
format with the same "95%" label would be the most misleading thing in the product.

---

## 3. CALIBRATION

**What is required to make a softmax probability interpretable, and we cannot supply any of it.**

A raw softmax is not a probability of anything. It is the output of a layer trained to minimise
cross-entropy on a specific label distribution, and modern networks are systematically
overconfident. Making it interpretable requires, at minimum:

1. **A labelled, in-domain validation set.** Both temperature scaling and conformal prediction need
   it; ~1000 examples per Angelopoulos & Bates §3.2. We have zero.
2. **A definition of what the probability is over.** `SamLowe/roberta-base-go_emotions` emits 28
   independent probabilities; the card itself says "Typically a threshold of 0.5 is applied." A
   threshold is a *decision rule*, not a measurement — and the card's own tables show the F1-optimal
   thresholds are **0.10 to 0.45, not 0.5** (annoyance 0.10, anger 0.15, admiration 0.25,
   amusement 0.45). So the vendor's default threshold is known-suboptimal, and choosing a better one
   is exactly the labelled-data problem again.
3. **Reliability diagnostics** (ECE, reliability curve) — which require labels to compute.
4. **In-domain labels specifically.** go_emotions is Reddit (the card states this); VUAM is 1990s
   BNC academic/news/fiction/conversation. Calibration does not transfer across domain shift, and
   brand copy is neither Reddit nor 1990s British newsprint.

**The honest position: with no labelled brand-voice data, no neural output in this instrument can be
calibrated, and therefore no neural probability can be reported as a probability.**

There is exactly one legitimate move available: **stop treating the output as a probability.** Use
`argmax` to get a hard per-token label and report a *rate* — a count over words, which needs no
calibration because it is not claiming to be a probability. That is what §4 measures. It works,
and it converts the calibration problem into the chunking problem, which turns out to be worse.

Note what is NOT available: the go_emotions per-label F1 figures on the card are **not** calibration.
They are performance on Reddit test data, and several are poor on exactly the labels a brand would
care about (annoyance F1 0.238, caring F1 0.372, approval F1 0.404 at threshold 0.5).

---

## 4. CHUNK AGGREGATION — and the finding that kills the strongest candidate

### Does the between-document logic apply to chunks? No, and the distinction matters

The established result is `SE = s_doc/sqrt(n_docs)`, not `sqrt(p(1−p)/N_total)`, because
between-document variance does not shrink with token pooling. **Chunks are not documents, and
treating them as such would inflate `n` and understate the interval.**

Measured (6 documents × ~863 words, 2 stylistic families, 3 chunks per document, chunk=510):

| Unit of analysis | mean | s | SE | 95% interval |
|---|---|---|---|---|
| **Document (correct)** | 2.52% | 1.19 | 0.487 | ±0.95 (t, df=5) |
| **Chunk (wrong)** | 5.25% | 6.84 | 1.612 | ±3.16 |

Chunk ICC within document measured at **−0.240** (design effect 0.52). The negative ICC is itself
the finding: chunks *within* a document are not positively correlated the way a clustered-sampling
model would predict, because the chunk boundary is an **artifact of the tokenizer**, not a property
of the text. A chunk is not a sample of anything — resampling the brand's copy would not produce
these chunks.

**So the correct hierarchy is: token → chunk → document → corpus, and the interval must be taken at
the DOCUMENT level, with chunks pooled inside a document as a weighted mean and contributing no
degrees of freedom.**

    doc_score   = Σ_chunks hits / Σ_chunks tokens        (token-weighted, NOT mean of chunk rates)
    corpus_mean = mean(doc_scores)                        (unweighted over documents)
    SE          = sd(doc_scores) / sqrt(n_docs)
    df          = n_docs − 1

Token-weighting inside the document matters: a trailing 40-token chunk must not carry the same weight
as a 510-token chunk. Note the mean itself differs (2.52 vs 5.25) because unweighted chunk means
over-weight short final chunks.

### The chunk-boundary artifact — the decisive measurement

Same text, same pinned model, same everything, **only the chunk size changed**:

| chunk (subtokens) | metaphor rate |
|---|---|
| 64 | 21.39% |
| 128 | 15.56% |
| 200 | 13.61% |
| 256 | 13.33% |
| 400 | 8.89% |
| 510 | 8.89% |

**8.89% → 21.39%: a 12.5 percentage-point spread, 2.41×, on identical input.** Offset sensitivity at
fixed chunk=510 is by contrast small (0.449pp spread over prefixes of 0–31 words), so the artifact is
specifically **chunk size**, not boundary position. Mechanism: a token-classification transformer
uses bidirectional context, so a token near a chunk edge is scored with truncated context, and
smaller chunks mean a higher proportion of edge tokens.

Two implications:

1. **Chunk size becomes part of the instrument** and must be frozen, hashed and recorded exactly
   like the tokenizer — which the project already does for spaCy (`BigWords` moves 13.97pp on
   tokenization choice). This is tractable. Pin `chunk=510, stride=0`.
2. **But it destroys the comparability claim in a way pinning does not fix.** 12.5pp of pure
   instrument artifact must be compared against real between-brand differences. Our own
   between-document SE on the same measure was 0.487pp. **The chunking artifact is ~26× the sampling
   SE.** Any brand-vs-brand difference smaller than 12.5pp is not measurable unless both sides used
   an identical chunking, and the artifact is invisible to the interval — the ±0.95 interval would be
   reported next to a number carrying an unquantified 12.5pp bias.

For comparison this is worse than the tokenization problem the project already fixed: 13.97pp on
`BigWords` was called "two to five between-register standard deviations, far more than any real brand
difference." The metaphor chunking artifact is the same order of magnitude, and unlike tokenization it
has no fix beyond pinning, because it is intrinsic to a 512-token bidirectional model reading a
25,000-word corpus.

A sliding window with overlap-averaging would reduce it, at a multiple of the inference cost, and it
does not eliminate it — it just moves the artifact into the stride parameter.

---

## 5. THE FALLBACK REQUIREMENT

Specifiable cleanly, and this part I have no objection to. The absence of a model must not change any
other number, which is achievable because no neural feature would feed any existing feature.

**Architecture: neural measures are a strictly additive, leaf-level plugin.**

1. **Separate namespace and separate module.** `voiceprint.py` gets no import of torch or
   transformers at module scope. Neural measures live in `neural/` with a lazy import inside the
   function body. `import voiceprint` must not fail, slow down, or behave differently on a machine
   with no torch. Verify by CI job with torch uninstalled.
2. **No neural output may be an input to any existing feature.** The CDI, expressiveness,
   narrativity, stance and pronoun profile are computed from the spaCy parse and nothing else. This
   is a *tested* invariant, not a convention: a test asserts the full fingerprint dict for a fixed
   input is byte-identical with the model present and absent, excluding the neural keys.
3. **Absence returns the existing refusal type, not a null.** The project already has
   `Estimate | Insufficient` where `Insufficient` is a different *type* so no renderer can display a
   number. Add `Unavailable(reason)` to the same union. A missing model is then structurally
   identical to a too-short text: there is nothing for the UI to render. Not `None`, not `0.0`, not
   `"N/A"` — a type the rendering layer cannot coerce.
4. **Instrument version must record absence explicitly.** The fingerprint hash includes
   `neural: {} ` vs `neural: {metaphor: "HiTZ/...@3e074ec5", chunk: 510}`. Two profiles, one with and
   one without, are **not comparable**, and `compare.py` must refuse — the same refusal it already
   performs across spaCy versions. This is the part most likely to be got wrong: a profile computed
   with a neural feature and one without must not silently compare on their shared features, because
   the presence of the model implies a different code path and a different reviewer expectation.
5. **Default off.** Opt-in flag, never auto-download. Auto-download in a scoring path is a silent
   network dependency, and a first run that downloads 700MB is a first run that behaves differently
   from every subsequent run.
6. **SHA verification is mandatory and must be pinned to the commit, not the tag.** `main` is
   mutable. Pin `revision="3e074ec5750abd38e67939c6aa9179a28be2e861"` and verify the file digest.

**On constraint 2 (no provider API):** I agree with Valentin that a local SHA-pinned weight file is a
materially different risk class from a hosted API, and the ban should not be extended by analogy. The
API ban is about *unannounced mutation of the artifact* — endpoint changes, MoE routing
nondeterminism, silent version bumps. A pinned local file has none of those properties. **Measured:
identical logit checksums (−23.2322750092) across separate processes and across `OMP_NUM_THREADS=1`
vs `4`.** Determinism is real and survives thread-count changes, which is a stronger result than I
expected and worth recording. torch version changes remain a risk and must be pinned in the lockfile
and recorded in the fingerprint.

So the neural models here are **not disqualified by constraints 1 or 2.** They are disqualified by
3 (licence), 4 (independence) and the §4 chunking artifact.

---

## 6. COST — measured on this machine, CPU

| Quantity | Measured |
|---|---|
| `pytorch_model.bin`, deberta-**base** metaphor | **735,407,023 bytes (735MB)**, via `x-linked-size` |
| `pytorch_model.bin`, deberta-**large** metaphor | **1,736,198,447 bytes (1.74GB)** |
| On-disk cache after download, base | **1.4GB** (blob + snapshot) |
| Cold start (download + load), base | **40.5s** |
| Warm load, base | **2.09s** |
| **Inference, 25,000 words, base, CPU** | **9.3s** (50 chunks at 510, 0.187s/chunk) |
| Subtoken:word ratio measured | 1.00 (this corpus) |
| all-MiniLM-L6-v2 load | 7.1s, 22.7M params |
| Style-Embedding load | 4.7s, 124.6M params |

Against the current instrument at "2,000 words in well under a second with no download":

- **Cold start goes from 0 to 40.5s** and 735MB of network.
- **Steady-state scoring of a 25,000-word corpus goes from sub-second to ~9.3s** — roughly a 10–40×
  slowdown, plus 2.09s warm load per process.
- Disk footprint goes from ~50MB (spaCy sm) to ~1.45GB.

9.3s is not fatal for a batch corpus profile. But it does end "interactive" and it ends "no
download," and 1.4GB is a material change to the deployment story for a tool whose pitch is that it
is a small auditable instrument. The deberta-**large** variant (F1 73.79 vs base) would be ~2.4× this.

---

## 7. CANDIDATES — verified against the HF API

Licence and metadata read from `https://huggingface.co/api/models/{id}`, verbatim.

### 7.1 `HiTZ/deberta-base-metaphor-detection-en` — the strongest candidate, and it fails

- **Licence (model):** `apache-2.0` (both `tags` and `cardData.license`) — clean.
- **Training-data provenance:** VUAM (Steen et al. 2010), per the model card.
- **TRAINING-DATA LICENCE — DISQUALIFYING.** Retrieved the VUAMC TEI header
  (`header2541.xml`, Oxford Text Archive, ota:2541). Verbatim `<availability>`:
  > "Available for **non-commercial use** on condition that the terms of the **BNC Licence** are
  > observed and that this header is included in its entirety with any copy distributed."

  And `<keywords><term type="license">`: **"Free for non-commercial use"**. The corpus is "a small
  subset of BNC Baby." **This is exactly the failure mode the brief warned about: Apache-2.0 weights
  carrying a non-commercial training corpus.** Adobe context is commercial use. A dependency review
  that reads only the HF licence tag would pass this model; reading the corpus header fails it.
- **Params:** 183,833,859 (measured). **Max seq:** 512 (`max_position_embeddings`).
- **Outputs:** token classification, 3 labels — `LABEL_0: B-METAPHOR, LABEL_1: I-METAPHOR,
  LABEL_2: O`. F1 73.79 / P 79.95 / R 68.50 on VUAM, per the card.
- **Popularity — DEPENDENCY RISK:** **19 downloads, 1 like, last modified 2024-02-29.** The large
  variant has 32 downloads. Per the brief's own rule, an abandoned model with ~12 downloads is a
  dependency risk regardless of benchmark scores. This is that model.
- **Determinism:** verified — identical checksums across processes and thread counts.
- **Format risk:** ships `pytorch_model.bin` (pickle), **no safetensors**. Loading a pickle executes
  arbitrary code. For an auditability-positioned tool this is a genuine supply-chain issue, on a
  repo with 19 downloads and no institutional release process.
- **Independence:** r = **+0.48** with CDI over 5 hand-written registers (n=5). *Not* evidence of
  independence — the project's own §1 warning in `22-what-to-add-measured.md` states four synthetic
  exemplars gave POS entropy r = 0.994 that turned out independent on real data, and that "four
  hand-written samples are not enough to judge redundancy." At n=5 this number is uninterpretable in
  either direction. Redundancy is **UNKNOWN**, not cleared.
- **Substantive interest:** it does discriminate (0.00% literal control, 12.50% literal technical,
  42.86% figurative). And it attacks a stated capability gap — `THE_TOOL.md` §7 lists "figurative
  language" as "100% hand-coded. Not automatable as executed." Promotional brand copy scored
  *highest* of five registers (28.21%) at mid-formality, which is the pattern that would make it
  interesting if any of the other constraints held.
- **Verdict: reject.** Non-commercial training data (fatal, standalone), 19 downloads, pickle-only,
  ±12.5pp chunking artifact, and redundancy unestablished.

### 7.2 `AnnaWegmann/Style-Embedding` — best construct fit, no licence, and redundant anyway

- **Licence: NONE. `tags` contains no `license:` entry; `cardData.license` is `None`.** Confirmed by
  reading the raw model card: no licence field, no licensing statement in the body. The GitHub repo
  `nlpsoc/Style-Embeddings` is MIT, but **the weights are not the repo** and no-licence means
  no grant of rights. **Disqualifying under constraint 3** ("must be VERIFIED, not assumed").
- **Training-data licence: also none.** `AnnaWegmann/StyleEmbeddingData` has no licence tag either.
  Provenance is **Reddit** (verified in the paper PDF: "Reddit sample with utterances from 100 active
  subreddits"). Reddit-derived data has its own well-known API/ToS complications for commercial use.
- **Params:** 124,645,632 (measured). **Max seq:** 512.
- **Outputs:** 768-dim mean-pooled sentence embedding. No score — a representation.
- **Popularity:** 12,452 downloads, 23 likes, last modified 2025-10-23. Healthiest of the candidates.
- **Determinism:** verified, identical checksums.
- **Paper:** Wegmann, Schraagen & Nguyen, "Same Author or Just Same Topic? Towards
  Content-Independent Style Representations," RepL4NLP 2022, `2022.repl4nlp-1.26` (paper CC BY 4.0).
- **Topic-invariance — genuinely impressive, measured:**

  | | all-MiniLM-L6-v2 | Style-Embedding |
  |---|---|---|
  | Same topic, opposite style | cos **0.5233** | cos **−0.1604** |
  | Same style, opposite topic | cos **0.0911** | cos **0.9926** |

  all-MiniLM groups by **topic** — so embedding dispersion over a brand corpus with a general
  sentence encoder is a *topic-homogeneity* measure, which `THE_TOOL.md` §7 explicitly rejects
  ("Topic categories measure what a brand sells, not how it speaks"). Style-Embedding inverts this
  cleanly and is the only candidate that measures style rather than subject.
- **INDEPENDENCE — FAILS.** PC1 of the style-embedding space over 5 registers is **r = −0.832 with
  the CDI**, explaining 68.5% of variance. And the paper's own validation is on STEL's **four style
  dimensions, named in the PDF: "formal vs. informal style, complex vs. simple style, contraction
  ... nb3r substitution."** We already ship formality (CDI), word-length/BigWords (complex/simple)
  and `contraction_rate`. **Three of the four dimensions this model is validated on are features we
  already compute.** This is the F-score/Biber-D1 failure mode again: a different parameterisation
  of an axis we have. Its reported accuracy is .64±.05 on the original STEL task.
- **Verdict: reject.** No licence (fatal, standalone), plus validated on dimensions we already ship.

### 7.3 `SamLowe/roberta-base-go_emotions` — clean licence, wrong instrument

- **Licence:** `mit` (model). **Training data:** `go_emotions`, verified `apache-2.0` on
  `google-research-datasets/go_emotions`. **The only candidate with a clean licence on both sides.**
- **Params:** 124,667,678 (from `safetensors.total`). **Max seq:** 512. Ships safetensors.
- **Popularity:** **935,796 downloads, 684 likes, last modified 2026-05-13.** By far the healthiest;
  no dependency risk.
- **Outputs:** 28 independent multi-label probabilities. Card: "Typically a threshold of 0.5 is
  applied." Accuracy 0.474 / P 0.575 / R 0.396 / F1 0.450 overall at 0.5.
- **Verdict: reject, on construct grounds rather than licence or hygiene.** (a) It is a *content/
  affect* measure, and `THE_TOOL.md` §7 rejects affect attribution — this is the INFERRED tier,
  needing local validation to ship at all. (b) Trained on Reddit comments; brand copy is a different
  register, and the card's per-label F1 is weak on exactly the brand-relevant labels
  (annoyance 0.238, caring 0.372, approval 0.404). (c) 28 correlated outputs against an instrument
  whose effective dimensionality is ~6.75 — the "dashboard of 118 numbers" failure the project
  already diagnosed. (d) The project already measured that a content-category dictionary (Empath)
  fails on brand copy, scoring SaaS infrastructure copy as *weather* and design copy as *deception*.
  A Reddit-trained emotion classifier is the neural version of the same mistake.

### 7.4 Rejected on licence at the API, without further testing

- `s-nlp/roberta-base-formality-ranker` — **`cc-by-nc-sa-4.0`** (non-commercial) AND predicts
  formality, which is redundant with the CDI by construction. Fails constraints 3 and 4
  independently. 26,636 downloads. The most-downloaded formality model on the Hub is unusable twice
  over.
- `s-nlp/mdistilbert-base-formality-ranker`, `s-nlp/xlmr_formality_classifier` — `openrail++`
  (behavioural use restrictions), and redundant with the CDI regardless.
- `lwachowiak/Metaphor-Detection-XLMR` — **`cc-by-nc-sa-3.0`**, non-commercial.
- `CreativeLang/metaphor_detection_roberta_seq` — `cc-by-2.0`; 61 downloads; also VUAM-derived, so
  it inherits the same BNC non-commercial corpus problem.
- `cardiffnlp/twitter-roberta-base-irony` — **no licence field** (`cardData.license: None`), 63,030
  downloads. Would have been interesting for the "funny ↔ serious" NN/g gap. No licence, no ship.
- `GroNLP/mdebertav3-subjectivity-english` — **no licence field**, 403 downloads.
- `gljj/politeness-model` — `apache-2.0`, but **57 downloads, card says "fine-tuned on the None
  dataset," "More information needed" for description, intended use and training data, and reports
  only a validation loss of 0.8862 over 75 training steps.** Unknown training data means unknown
  training-data licence and unverifiable construct. Also ships `optimizer.pt` and `training_args.bin`,
  i.e. an unpruned checkpoint dump.
- Humour: `Humor-Research/*` — top model 114 downloads, **no licence**. The "funny ↔ serious"
  dimension remains unavailable, as `THE_TOOL.md` §7 states.

---

## 8. VERDICT

**Adding neural models makes this instrument worse. Do not do it.**

Not because neural is disqualifying — the project already ships en_core_web_sm, and I verified that a
pinned local model is genuinely deterministic across processes and thread counts, so constraints 1
and 2 are *passable*. The rejection rests on four findings, each independently sufficient:

1. **Licence.** Every model that measures something we do not already have fails licence
   verification. Metaphor detection is Apache-2.0 weights over a corpus whose own header says
   "Free for non-commercial use" under the BNC Licence. Style-Embedding has **no licence at all**, on
   Reddit data. The clean-licence candidate (go_emotions) measures a construct the project already
   rejected. This is not bad luck; it is that permissive-licence style/figurative-language corpora
   barely exist.

2. **Independence.** The one candidate with the right construct shape is validated on STEL's four
   dimensions, three of which we already compute, and its PC1 correlates r = −0.83 with our CDI. The
   project has already rejected the Heylighen-Dewaele F-score (r = 0.984) and Biber D1 (r = −0.98) on
   exactly this basis. **Consistency requires rejecting this too.**

3. **The chunking artifact is worse than the tokenization artifact the project already fixed.**
   12.5pp / 2.41× on identical text from chunk size alone, versus a between-document SE of 0.487pp
   — a ~26:1 artifact-to-signal ratio. Pinning the chunk size makes runs *reproducible* without
   making the number *meaningful*, and it does not survive the "profile from Q1 comparable to Q3"
   test if the chunking ever changes. A 512-token bidirectional model reading a 25,000-word corpus
   has a structural mismatch with corpus-level measurement.

4. **The uncertainty story cannot be made to match the rest of the instrument.** Conformal prediction
   is the right method — deterministic, distribution-free, valid finite-sample coverage
   `1−α ≤ P ≤ 1−α+1/(n+1)` — and it needs ~1000 labelled calibration examples we do not have.
   Temperature scaling needs the same labels. MC dropout breaks determinism. Deep ensembles are
   deterministic but measure checkpoint disagreement, not sampling error. What remains is a
   between-document t-interval with an unquantified bias term, displayed next to a CDI interval that
   is calibrated multinomial with a measured K = 1.26. **Two numbers labelled "95%" with
   incomparable epistemic content in the same table is a defect, not a feature.**

### The strategic argument, which I think is the real one

The differentiator is not accuracy — it is that **every number can be recomputed by a third party
from the text and the published rule.** A compliance officer can be handed the CDI formula and a
word list and verify the number by hand. That is the entire basis for the regulated-copy positioning
in `THE_TOOL.md` §10, and it is what Adobe's LLM-based scorers cannot offer.

A transformer score cannot be audited that way by anyone, ever. It can only be *reproduced* by
re-running the same weights. Reproducibility and auditability are different properties, and the
instrument's value rests on the second. Admitting a neural score converts the tool from "you can
check our arithmetic" to "you can re-run our binary" — which is the LLM scorers' position, reached
with a worse model and a licence problem.

There is also a self-consistency test the project should apply to itself: it rejected `Analytic`,
`Clout` and `Authentic` for being "vendor-declared non-transparent" with "no published formula."
**A DeBERTa checkpoint has no published formula either.** Its formula is 184 million floats. If
non-transparency disqualifies LIWC's composites, it disqualifies this, and the project cannot hold
LIWC to a standard it exempts itself from.

### What I would revisit, and on what trigger

I am not arguing neural is permanently out. Three specific things would change the answer:

1. **A permissively licensed figurative-language corpus.** The construct is genuinely unreachable by
   closed-class and dependency features, promotional copy scored highest of five registers on it, and
   it fills a gap `THE_TOOL.md` §7 explicitly concedes. The blocker is the BNC licence, not the idea.
   If a CC-BY or Apache metaphor corpus appears, re-open — starting with the redundancy test on real
   register data (n=15 minimum, per the project's own methodological warning), not on n=5 exemplars.
2. **~1000 labelled in-domain examples.** This single asset unlocks conformal prediction, temperature
   scaling, and the validation protocol in §6 of `THE_TOOL.md`. It is the highest-leverage missing
   input in the whole project, and it gates far more than neural models.
3. **A style model with a licence, trained on non-Reddit data, validated on dimensions we do not
   already compute.** Style-Embedding proves the *technique* works — topic-invariant style
   representation is real and measurable (0.9926 vs −0.1604). It just has no licence and it
   re-measures formality.

Until at least (1)+(2) or (3) holds, the answer is no. **And the refusal is worth more than a
hedged yes:** "we evaluated pinned local transformers, verified their determinism, and rejected them
on training-data licence, redundancy with our formality axis, and a measured 12.5pp chunk-boundary
artifact" is a stronger statement to a compliance officer than any metaphor score would have been.

---

## 9. Reproduction

All measurements in-session against `.venv`
(torch 2.13.0, transformers 5.14.1, spaCy 3.8.14 + en_core_web_sm, sentence-transformers 5.6.1).

Key commands:

    # licence + metadata, no auth required
    curl -s "https://huggingface.co/api/models/HiTZ/deberta-base-metaphor-detection-en"
    curl -s "https://huggingface.co/api/datasets/google-research-datasets/go_emotions"

    # the disqualifying training-data licence
    curl -sL "https://ota.bodleian.ox.ac.uk/repository/xmlui/bitstream/handle/20.500.12024/2541/header2541.xml"
    # -> <availability>: "Available for non-commercial use ... terms of the BNC Licence"

    # download size without downloading
    curl -sI -L "https://huggingface.co/{id}/resolve/main/pytorch_model.bin" | grep -i x-linked-size

Caveats on my own numbers: the register probe is **n = 5 hand-written samples**, which by the
project's own standard in `22-what-to-add-measured.md` §1 is too few to judge redundancy — I report
r = +0.48 for metaphor as **UNKNOWN**, not as independence. The 6-document ICC probe uses synthetic
documents built by sampling from two sentence pools, so its absolute variance is not a brand-corpus
estimate; the *unit-of-analysis* conclusion (document, not chunk) is structural and does not depend
on that. The chunk-size sensitivity result is a property of the model and the pinning code, not of
the sample, and is the most robust adverse finding here.
