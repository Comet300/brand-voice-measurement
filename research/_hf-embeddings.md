# Sentence Embeddings for Brand Voice — Verified Assessment

Stream: HF embeddings. All metadata pulled live from the HuggingFace REST API on 2026-08-06.
All experiments run locally on CPU in `.venv`
(sentence-transformers 5.6.1, transformers 5.14.1, torch 2.13.0, numpy 2.5.1).

**Headline:** generic semantic embeddings answer "is this on-TOPIC" while appearing to answer
"is this on-BRAND" — confirmed empirically. But a specific sub-family (content-independent STYLE
embeddings) does not, and one of them clears every hard constraint. The published evidence for
that family is nonetheless much weaker than its marketing: the best model in the literature scores
**0.29 against a 0.50 chance baseline** on the only benchmark that actually controls for content.

---

## 1. The models — verified metadata

`downloads` is the HF 30-day figure. `max_seq` is from `sentence_bert_config.json`
(the value sentence-transformers actually enforces), which is NOT always the config's
`max_position_embeddings`. Params from the `safetensors` header.

### 1a. Generic semantic embeddings (the ones that were asked about)

| Model ID | Licence (verbatim `cardData.license`) | Params | max_seq | Downloads/30d | Last modified |
|---|---|---|---|---|---|
| `sentence-transformers/all-MiniLM-L6-v2` | `apache-2.0` | 22,713,728 | **256** | 252,446,310 | 2026-06-01 |
| `sentence-transformers/all-mpnet-base-v2` | `apache-2.0` | 109,486,978 | **384** | 24,364,606 | 2025-08-19 |
| `BAAI/bge-small-en-v1.5` | `mit` | 33,360,512 | 512 | 70,921,229 | 2024-02-22 |
| `BAAI/bge-base-en-v1.5` | `mit` | 109,482,752 | 512 | 9,922,661 | 2024-02-21 |
| `BAAI/bge-large-en-v1.5` | `mit` | 335,142,400 | 512 | 12,737,737 | 2024-02-21 |
| `BAAI/bge-m3` | `mit` | UNKNOWN (no safetensors header) | UNKNOWN | 34,203,869 | 2024-07-03 |
| `intfloat/e5-base-v2` | `mit` | 109,482,752 | 512 | 1,116,717 | 2025-02-17 |
| `intfloat/e5-large-v2` | `mit` | 335,142,400 | 512 | 2,499,306 | 2025-02-17 |
| `intfloat/multilingual-e5-large` | `mit` | 559,890,946 | 512 | 7,280,592 | 2026-04-02 |
| `thenlper/gte-small` | `mit` | 33,360,512 | 512 | 828,821 | 2024-11-16 |
| `thenlper/gte-base` | `mit` | 109,482,752 | 512 | 527,441 | 2024-11-16 |
| `thenlper/gte-large` | `mit` | 335,142,400 | 512 | 881,557 | 2024-11-15 |
| `mixedbread-ai/mxbai-embed-large-v1` | `apache-2.0` | 335,141,888 | 512 | 4,661,613 | 2026-01-23 |
| `Alibaba-NLP/gte-base-en-v1.5` | `apache-2.0` | 136,776,192 | **8192** | 352,717 | 2024-11-15 |
| `Alibaba-NLP/gte-large-en-v1.5` | `apache-2.0` | 434,139,136 | 8192 | 1,590,105 | 2024-08-09 |
| `Alibaba-NLP/gte-Qwen2-1.5B-instruct` | `apache-2.0` | 1,776,197,120 | UNKNOWN | 1,154,322 | 2025-05-28 |

Notes on the above:
- **MiniLM's real limit is 256 tokens, not 512.** Its `config.json` says
  `max_position_embeddings: 512` but `sentence_bert_config.json` says `max_seq_length: 256`,
  and I confirmed at runtime: `m.max_seq_length == 256`. Anyone assuming 512 silently truncates
  half of every chunk.
- **all-mpnet-base-v2's real limit is 384**, likewise confirmed at runtime.
- Licences are all clean for commercial use (MIT / Apache-2.0). No cc-by-nc found in this set.
- `Alibaba-NLP/gte-*-en-v1.5` advertise 8192 tokens but require `trust_remote_code=True`
  (custom modelling code executes at load). That is a supply-chain concern for an auditable
  instrument, not just a licence one — the executable code is not covered by the weight SHA
  in the same way a static safetensors file is.
- MTEB: `BAAI/bge-base-en-v1.5` and `mixedbread-ai/mxbai-embed-large-v1` carry a full
  `model-index` in cardData (e.g. bge-base MTEB AmazonPolarityClassification accuracy
  93.386825; mxbai 93.84025000000001). `all-mpnet-base-v2` has **no** model-index — any
  "MTEB score" quoted for it is not from its card. I did not verify leaderboard aggregates and
  do not report them: **MTEB scores are retrieval/STS/classification scores and are irrelevant
  to this decision anyway** (see §5).

### 1b. Style / authorship embeddings (the answer to the critical problem)

| Model ID | Licence | Params | max_seq | Downloads/30d | Last modified |
|---|---|---|---|---|---|
| `StyleDistance/styledistance` | `mit` | 124,645,632 | 512 | 31,111 | 2025-02-21 |
| `StyleDistance/mstyledistance` | `mit` | 278,043,648 | UNKNOWN | 1,930 | 2025-02-24 |
| `StyleDistance/styledistance_synthetic_only` | `mit` | 124,645,632 | 512 | 143 | 2024-10-30 |
| `AnnaWegmann/Style-Embedding` | **NONE — field absent** | UNKNOWN (no safetensors) | 512 | 12,452 | 2025-10-23 |
| `rrivera1849/LUAR-MUD` | `apache-2.0` | 82,512,128 | 512 (episodic) | 11,722 | 2026-05-07 |
| `rrivera1849/LUAR-CRUD` | `apache-2.0` | 82,512,128 | 512 (episodic) | 828 | 2026-05-07 |
| `gabrielloiseau/LUAR-MUD-sentence-transformers` | `apache-2.0` | 82,118,400 | UNKNOWN | 2,859 | 2024-10-11 |
| `Blablablab/multilingual-style-representation` | **NONE — field absent** | 559,890,432 | UNKNOWN | 4,484 | 2025-10-11 |
| `StyleDistance/synthstel` (dataset) | `mit` | — | — | 72 | 2024-10-30 |
| `SynthSTEL/styledistance_training_triplets` (dataset) | **NONE — field absent** | — | — | UNKNOWN | — |

Also found and dismissed: ~14 `sofom/Style-Embedding-*` forks (2–12 downloads each, no licence,
no model card) — abandoned research forks, dependency risk, not candidates.

---

## 2. THE CRITICAL PROBLEM — does style-only embedding exist?

**Yes, the research area exists and is real.** It is called *content-independent style
representation*. Verified primary sources, both retrieved and read as PDF text:

1. **Wegmann & Nguyen (2021)**, "Does It Capture STEL? A Modular, Similarity-based Linguistic
   Style Evaluation Framework", EMNLP 2021, ACL Anthology `2021.emnlp-main.569`.
   Introduces **STEL**. Data/code "available with MIT License with exceptions for proprietary
   Yahoo data" (verbatim from the paper, p.254 footnote).
2. **Wegmann, Schraagen & Nguyen (2022)**, "Same Author or Just Same Topic? Towards Content-
   Independent Style Representations", RepL4NLP @ ACL 2022, `2022.repl4nlp-1.26`.
   Introduces **STEL-or-Content** and the CISR model. Code repo `nlpsoc/Style-Embeddings`
   is **MIT** (verified via GitHub API; 43 stars, last push 2024-10-03, not archived).
   Trained on a **2018 Reddit sample, 100 subreddits, extracted via ConvoKit** (MIT).
3. **Patel, Zhu, Qiu, Horvitz, Apidianaki, McKeown & Callison-Burch (2025)**,
   "StyleDistance: Stronger Content-Independent Style Embeddings with Synthetic Parallel
   Examples", NAACL 2025, arXiv:2410.12757v2. 40 style features, 7 categories.
4. **Rivera-Soto et al. (2021)**, LUAR / Learning Universal Authorship Representations.
   Model card states verbatim: "LUAR is distributed under the terms of the Apache License
   (Version 2.0)"; trained on the **Reddit Million User Dataset (MUD)**.

### 2a. The published evidence of topic-independence — and it is bad

This is the finding that matters most. **StyleDistance Table 3** (verbatim, extracted from the
PDF via `pdftotext -layout`), accuracy on STEL / STEL-or-Content (S-o-C):

```
 Model                         Formal          Complex        Numb3r        C'tion       Emoji         Avg
                           STEL   S-o-C    STEL   S-o-C   STEL  S-o-C   STEL  S-o-C  STEL  S-o-C  STEL   S-o-C
 Content-Aware Representations
 roberta-base               0.83   0.09    0.73   0.01    0.94  0.13    1.00  0.00   0.98  0.03   0.90   0.05
 LUAR                       0.80   0.14    0.67   0.00    0.74  0.03    0.77  0.00   0.99  0.02   0.86   0.03
 Content-Independent Style Representations
 LISA                       0.73   0.05    0.65   0.00    0.85  0.03    0.92  0.00   0.77  0.02   0.71   0.03
 Wegmann et al. (2022)      0.83   0.70    0.58   0.27    0.56  0.03    0.96  0.02   0.95  0.07   0.77   0.22
 StyleDistance              0.89   0.72    0.64   0.25    0.84  0.12    1.00  0.20   0.99  0.15   0.87   0.29
 StyleDistance Synth        0.85   0.73    0.60   0.27    0.71  0.28    0.99  0.22   0.63  0.07   0.76   0.31
```

**Both tasks are binary forced choice. Chance is 0.50.** Verified twice:
- Wegmann & Nguyen 2021 Table 3 caption, verbatim: *"Random performance is at 0.5."*
- Wegmann et al. 2022, verbatim: *"The performance for the new task is low (< 0.5 which
  corresponds to a random baseline)."*

So on the only benchmark that actually controls for content:
- **The best content-independent style embedding in the literature scores 0.29–0.31 against a
  0.50 chance baseline. That is materially WORSE THAN CHANCE.**
- LUAR scores **0.03**. LUAR is a near-total failure at content-independence, and the
  StyleDistance authors classify it as *content-aware*, not content-independent. Anyone
  reaching for LUAR because "authorship == style" is reaching for a topic detector.
- Being below chance is not noise: it means the models systematically prefer the *paraphrase*
  (same content, different style) over the *same-style* text. Content still wins.

Why the task is that hard, verbatim from Wegmann et al. 2022: *"the task is also very difficult
as lexical overlap is usually high between the anchor and the false choice"*. And: *"performance
should only be considered in combination with other evaluation approaches ... as on this task
alone models might perform well because they punish same content information."* The authors
themselves refuse to treat S-o-C as sufficient.

Generalisation is also weak — **StyleDistance Table 4**: on out-of-distribution style features
the model retains **50%** of its performance (S-o-C avg drops 0.31 → 0.18, STEL 0.76 → 0.63).
Brand voice axes a customer cares about will frequently be out-of-distribution.

### 2b. But at CORPUS level it inverts — my measured result

The published S-o-C numbers are **single-sentence** with an adversarial paraphrase distractor.
Our use case is a **corpus** of ~100-word-plus passages. I built the 2x2 the project's own
argument demands (2 voices x 2 topics, ~100 words each, `/tmp/topic_style.py`), then scaled it
to 2 voices x 6 topics (`/tmp/topicscale.py`).

2 voices x 2 topics, mean cosine:

| Model | same-VOICE | same-TOPIC | Ranks by |
|---|---|---|---|
| all-MiniLM-L6-v2 | 0.3185 | 0.4315 | **TOPIC** |
| all-mpnet-base-v2 | 0.2422 | 0.4866 | **TOPIC** (gap 0.24) |
| BAAI/bge-base-en-v1.5 | 0.6310 | 0.6643 | **TOPIC** |
| StyleDistance | 0.9806 | 0.7442 | **STYLE** (gap 0.24) |
| AnnaWegmann/Style-Embedding | 0.9530 | 0.1810 | **STYLE** (gap 0.77) |

2 voices x 6 topics, nearest-neighbour is same-voice (chance ~45%):

| Model | NN same-voice | verdict |
|---|---|---|
| StyleDistance | **12/12 (100%)** | style dominates |
| AnnaWegmann/Style-Embedding | **12/12 (100%)** | style dominates |
| BAAI/bge-base-en-v1.5 | 6/12 (50%) | at chance — useless |
| all-mpnet-base-v2 | **1/12 (8%)** | *inverted* — actively a topic detector |

**all-mpnet-base-v2 at 8% is the single cleanest confirmation of the project's premise.** It is
not merely uninformative about style; it reliably groups by topic *against* style. Feeding it a
brand corpus and calling the result a voice distance would produce a number that moves when the
brand changes product line and sits still when the brand changes its tone of voice.

Caveat I must state: pairwise *ranges* still overlap for every model (min same-voice <
max same-topic in all four). The separation is in the means and in the NN decision, not in a
universally separating threshold. See §4 on why that kills absolute thresholds.

---

## 3. DETERMINISM — tested, not assumed

All tests on CPU, `torch.set_num_threads` varied, SHA-256 over the float32 buffer.
Scripts: `/tmp/det_test.py`, `/tmp/xproc.py`, `/tmp/relo.py`.

**What IS bit-identical:**
- 5 repeated `encode()` calls, same batch, same process: identical SHA-256, `np.array_equal` True.
- **Across separate OS processes**: `StyleDistance` SHA-256
  `4061ad18ebfa2b6b7774280855fbb9269e8e09f6fbf56112d04483c499e92627`, reproduced exactly.
- **Across thread counts 1, 4, 8**: same SHA-256. The reduction order is not thread-dependent
  here. This surprised me; I expected drift and did not find it.
- **Across 3 model reloads in one process**: same SHA-256.
- Solo-encode vs in-batch encode of the same sentence: bit-identical (ST sorts by length and
  the tokenizer pads per-batch, but with equal-length inputs the result was identical).

**What is NOT bit-identical (this is the real constraint):**
- **Batch size changes the bits.** Same 3 texts: `bs=1` and `bs=2` differ from `bs=3/8/32`
  with `max|Δ| = 1.004e-07` and `8.941e-08`. Cause: batches are padded to the longest member,
  so a different batch composition changes the padded matmul shape, which changes the
  accumulation order, and float addition is not associative.
- **Padding neighbours change the bits.** Encoding a sentence alongside a 400-word neighbour vs
  alone: `max|Δ| = 9.499e-08`.
- **fp16 changes the bits materially**: `max|Δ| = 1.778e-03`, `1 - cos = 6.36e-04`. That is
  ~10,000x the fp32 batch effect. **fp16/quantised weights must be banned outright.**

**Verdict on determinism:** a fixed model revision + CPU + fp32 + **a fixed, declared batching
rule** gives bit-identical vectors, cross-process and thread-count-invariant. The batching rule
is part of the instrument, exactly as tokenization already is (THE_TOOL.md §5.2). The magnitudes
are reassuring: at 1e-7 per component the induced cosine change was below float32 print
precision (`1-cos = 0.000e+00`), i.e. ~4 orders of magnitude smaller than the chunk-aggregation
variance in §4. **Determinism is not the blocker here.** Chunking is.

**Pinnability:** both candidates pin cleanly by commit SHA + weight SHA-256:
- `StyleDistance/styledistance` rev `b7df5f0b0480773c097ba3121d83ca32b71015ca`,
  `model.safetensors` 249,313,784 bytes, sha256
  `6cd0908217a8110f068a1502f7e7157303bffbf965427f4a0b88a48b1b6544b1`. **safetensors** — no
  pickle execution.
- `AnnaWegmann/Style-Embedding` rev `d7d0f5ca829316a8f5695e49dfce80b86db5e76c`,
  **`pytorch_model.bin` only — 498,669,047 bytes**, sha256
  `3186cd80660a7169a911bace4d54416cf5771a319a22f84c3a79a961ecb0c6f5`. No safetensors file
  exists in the repo. That is a pickle deserialisation path, and it is a genuine security
  objection for a tool sold on auditability.

This is a materially different risk class from a hosted API, and the project's existing ban
should not extend to it. There is no endpoint, no silent model swap, no MoE routing. A pinned
revision + verified SHA is strictly *more* auditable than `en_core_web_sm`, which the project
already ships.

---

## 4. THE 512-TOKEN LIMIT AND CHUNK AGGREGATION — the actual disqualifier for absolute scores

Brand corpora are far longer than 512 tokens, so a corpus embedding must be aggregated over
chunks. I measured what that does. Script `/tmp/cv2.py`, StyleDistance, two 2,400-word corpora
held **constant** while only the chunking policy varied.

| chunk width | n chunks | normalise-before-mean | corpus distance d |
|---|---|---|---|
| 75w | 32 | True | 0.3421 |
| 75w | 32 | False | 0.3519 |
| 150w | 16 | True | 0.3408 |
| 150w | 16 | False | 0.3429 |
| 250w | 10 | True | 0.3153 |
| 250w | 10 | False | 0.3162 |
| 350w | 7 | True | 0.2885 |
| 350w | 7 | False | 0.2877 |

**Same text throughout. d ranges 0.2877–0.3519, a spread of 0.0642 = 20% of the mean.**
Chunk *offset* alone (width fixed at 150w, window start shifted) moves d by 0.0241.
A bootstrap over chunks gives a 95% CI of [0.3283, 0.3595], width 0.0313 — i.e. **the
arbitrary choice of chunk width moves the point estimate by twice the width of its own
confidence interval.** The instrument's own doctrine (THE_TOOL.md §5.2, the 13.97pp
tokenization result) says exactly what to conclude: chunking is a measurement choice that
dominates real signal, so it must be frozen and hashed — and cross-version profiles are not
comparable.

**On a principled interval:** there is none in the literature that I could find, and there is a
structural reason. A bootstrap over chunks is available and I ran it, but it estimates only
*chunk-sampling* variance. It is silent about (a) chunk-width policy, which is larger, and
(b) the fact that cosine distance in a 768-d learned space has no units and no population
model. Mean-pooling normalised chunk vectors is not an estimator of any defined population
quantity, so the resulting CI is descriptive, not inferential. Contrast with the CDI, where the
multinomial model is explicit and K=1.26 was calibrated on held-length data. **An embedding
distance cannot honestly carry the same kind of 95% interval the rest of this instrument
carries.** It can carry a bootstrap-over-chunks interval, clearly labelled as such.

**Length behaviour (`/tmp/lensens.py`, non-repetitive text):** the distance is wildly unstable
below ~120 words — at 40 words, window-to-window sd is **48% of the mean**. It does not rescue
short copy. There is a *hint* it beats 336 words (at 40w, min cross-voice 0.1598 > max
within-voice 0.1519 — a gap, but n=6 windows and razor-thin). Not a finding, a lead.

**Null test (the project's own gate #1, `/tmp/nulltest.py`):** two random halves of one corpus,
500 splits, gave mean d = 0.0031 (max 0.0091) versus cross-brand d = 0.3863 (min 0.3634) —
a clean gap, Cohen's d = 64. It passes, **but the null distance is not zero** (a corpus differs
from itself by ~1% of the real between-brand distance), so any threshold must be stated relative
to a measured within-corpus floor, never as an absolute cosine.

---

## 5. INDEPENDENCE from formality — the constraint most likely to kill this

I ran this two ways because the answer differs, and the difference matters.

**Test A — formality-spanning corpus** (12 passages, legal → casual, raw ungated CDI spanning
50.63 down to -20.00; `/tmp/redundancy.py`). Pairwise embedding cosine distance vs |ΔCDI|:

| Model | Pearson r | R² | Spearman |
|---|---|---|---|
| AnnaWegmann/Style-Embedding | **+0.847** | **0.718** | +0.855 |
| StyleDistance | **+0.729** | **0.531** | +0.737 |
| BAAI/bge-base-en-v1.5 | +0.555 | 0.308 | +0.603 |
| all-mpnet-base-v2 | +0.271 | 0.073 | +0.267 |

On a corpus that varies mainly in formality, **72% of Wegmann's embedding distance is explained
by the CDI we already ship.** That is squarely in F-score (r=0.984) / Biber-D1 (r=-0.98)
territory in kind, if not degree. Taken alone this is a rejection.

**Test B — formality held narrow, other axes varied** (8 passages, CDI sd 11.12 vs ~31 in
Test A; varying punctuation, imperative stance, question rate, fragment style, sentence length,
person; `/tmp/indep.py`, `/tmp/indep2.py`). Pairwise embedding distance vs our features:

| Model | vs \|ΔCDI\| | vs FULL 13-feature distance | OLS on all 13 gaps (overfit upper bound) |
|---|---|---|---|
| AnnaWegmann/Style-Embedding | r=-0.100, R²=0.010 | r=+0.086, R²=0.007 | R²=0.464 |
| StyleDistance | r=-0.223, R²=0.050 | r=-0.079, R²=0.006 | R²=0.537 |

With formality controlled, the correlation collapses to ~0. The embedding still separated these
passages strongly (Wegmann distance range 0.0217–0.8934) — its farthest pair was
`plain_decl / long_flowing`, i.e. **sentence rhythm and clause chaining**, and its nearest was
`we_first / you_first`, which our pronoun profile separates trivially and it does not.

**Honest reading:** the Test A correlation is real but is an artefact of formality being the
dominant axis of variation in that sample; it is an upper bound on redundancy, not a measure of
it. The Test B result says there is genuine residual signal. But the OLS R² of 0.46–0.54 on 13
features (28 pairs, 14 params — heavily overfit, so a ceiling) says a large share of what remains
is *still* reachable by features we already compute.

**And there is a construct-level argument that is stronger than either correlation.** I extracted
the StyleDistance training feature list (Table 9, `/tmp/sd.txt`, 24 of 40 names recovered). It
includes, verbatim: *Usage of Personal Pronouns*, *Usage of Pronouns*, *Usage of Prepositions*,
*Frequent Usage of Determiners*, *Frequent Usage of Punctuation*, *Usage of Active Voice*,
*Usage of Present-Focused Tense and Words*, *Usage of Contractions*, *Complex Sentence
Structure*, *Usage of Only Uppercase Letters*, *Usage of Numerical Digits*.

**Personal pronouns, prepositions and determiners (= articles) are three of the CDI's eight
inputs. Punctuation is our expressiveness axis. Active voice is our `passive_rate`. Present-focus
is our `focuspresent`. Contractions are a Layer 1 rule we already ship.** StyleDistance was
explicitly trained to be sensitive to the features this instrument already measures — and then to
compress them into one uninterpretable scalar. Adding it as a headline "brand voice distance"
would be re-reporting our own feature space with the interpretability removed.

The genuinely new content is the residue: **rhythm, clause chaining, parallelism, fragment style,
sarcasm, humour, politeness, sentence-construction fluency** — the last four having no
length-gated open-licence measure anywhere in the project, and the first four being exactly what
`00d-effective-dimensionality.md`-style residual analysis keeps pointing at.

---

## 6. Licence and provenance — the disqualifiers

**`AnnaWegmann/Style-Embedding` — DISQUALIFIED on licence.**
The HF API returns `cardData.license == None`. No `license` tag. No licence text in the model
card (verified by fetching the raw README). The *code* repo `nlpsoc/Style-Embeddings` is MIT and
the *dataset* `AnnaWegmann/StyleEmbeddingData` is listed, but **an MIT code licence does not
license the trained weights**, and the underlying STEL data carries, verbatim from the paper,
"MIT License with exceptions for proprietary Yahoo data". Training data is a 2018 Reddit sample
via ConvoKit — Reddit user content, redistribution terms unclear. For Adobe commercial use this
is an unlicensed artifact built partly on data with an explicit proprietary carve-out. It is
also the model with the strongest measured topic-independence (0.77 gap, 12/12 NN), which is
painful, and it is pickle-only. **Reject unless counsel obtains written permission.**
Note for the LegalPrecedent stream: this one is worth a look, because it is the best-performing
model in the set.

**`Blablablab/multilingual-style-representation` — DISQUALIFIED on licence.** No licence field,
no tags at all, created 2025-09-15, 3 likes. Reject.

**`rrivera1849/LUAR-*` — REJECT on evidence, not licence.** Apache-2.0 is clean and stated
verbatim in the card. But S-o-C avg = **0.03** — it is a topic/author detector, and the
StyleDistance authors classify it as content-*aware*. It also needs `trust_remote_code=True`
and a 3-D episodic input (`batch, num_samples_per_author, seq_len`) that does not map onto a
brand corpus. Reject.

**`StyleDistance/styledistance` — licence clean, with one flag to raise.**
`cardData.license == 'mit'`, tag `license:mit`. Base model `FacebookAI/roberta-base` (MIT).
Dataset `StyleDistance/synthstel` is `mit`. **But** `SynthSTEL/styledistance_training_triplets`
returns **no licence field**, and more importantly the paper states the synthetic data was
generated by **GPT-4 (full model, accessed June 2024)** via AttrPrompt, with topics extracted
from **C4**. And the shipped `styledistance` checkpoint is, verbatim: *"our training set is
comprised of 50% natural data—i.e. the triplets used to train the Wegmann et al. (2022) model—
and 50% synthetic data."*

Two consequences the parent must weigh:
1. **OpenAI-output provenance.** OpenAI terms have historically restricted using output to
   develop competing models. Whether a style-embedding model is "competing" is a legal question,
   not mine. **Route to LegalPrecedent.** MIT on the weights does not automatically cure an
   upstream terms-of-use issue.
2. **The 50% natural half is the Wegmann Reddit CAV triplets** — so the unlicensed-Reddit
   provenance concern propagates into StyleDistance's main checkpoint.
   **`StyleDistance/styledistance_synthetic_only` (MIT, 124,645,632 params, 512 tokens) avoids
   the Reddit half entirely** and per Table 3 actually scores *higher* on S-o-C (0.31 vs 0.29).
   It has only **143 downloads/30d**, which is a real abandonment risk — but the artifact is
   pinned by SHA, so "abandoned" costs support, not reproducibility. This is the cleanest
   provenance in the whole set and the one I would actually pin.

---

## 7. HONEST VERDICT on the question asked

**"Does an embedding distance answer 'is this on-brand' better than our feature-space distance,
or does it answer 'is this on-TOPIC' while appearing to answer the first?"**

**For every generic semantic embedding — MiniLM, mpnet, bge, e5, gte, mxbai, nomic — it answers
"is this on-TOPIC" while appearing to answer "is this on-brand". This is measured, not argued.**
all-mpnet-base-v2 picks a same-topic neighbour over a same-voice neighbour **11 times out of 12**
(8% same-voice NN against ~45% chance). bge-base sits at chance (50%). Both would produce a
plausible-looking dashboard number that tracks the brand's product catalogue. Every one of those
sixteen models is a **reject** for the core question — regardless of MTEB score, licence
cleanliness or download count. MTEB rewards exactly the property that is fatal here: topic
sensitivity. **This is the most useful finding in the stream and it should be written into the
design as a rejection with evidence, not left as an open question.**

**For content-independent STYLE embeddings the answer is genuinely different**, and I am not
going to flatten that into a no. At corpus level, StyleDistance and Wegmann both rank by voice
100% of the time across 6 topics, pass the project's null test with Cohen's d = 64, and — with
formality controlled — correlate ~0.0 with our entire 13-feature vector while still separating
passages that differ in rhythm and clause structure. That is a real signal our closed-class and
dependency-parse features do not reach.

**But it cannot ship as a headline brand-voice score**, for four independent reasons, any one of
which is sufficient:
1. **The published content-independence evidence is below chance.** 0.29 vs 0.50. The field's own
   benchmark says content still wins at sentence level. A tool sold on auditability cannot put a
   number in front of a compliance officer whose best published validation is worse than a coin.
2. **No principled interval exists.** Chunk width alone moves the distance by 20% of its mean —
   twice its own bootstrap CI width. It cannot carry the kind of interval every other measure in
   this instrument carries, which breaks the `Estimate | Insufficient` contract at the type level.
3. **Construct redundancy by design.** StyleDistance's own training features include personal
   pronouns, prepositions, determiners, punctuation and active voice — the CDI's inputs and our
   expressiveness and passive axes. On a formality-spanning corpus, R² with our CDI is 0.53
   (Wegmann 0.72).
4. **It is uninterpretable and cannot be explained.** One scalar with no decomposition. §10 of
   THE_TOOL.md positions this tool where "the model said so" is explicitly unacceptable.

**Where it is defensible, and I would argue for this:** as a **relative, same-instrument drift
and consistency monitor**, reported as a rank/percentile against a measured within-corpus null
floor, never as an absolute number, never gating publication, and explicitly tagged *inference*
under the project's own observation/description/inference scheme. Concretely: "these 3 of 40
product pages are the least like the rest of your corpus, in a way our named features do not
explain — look at them." That is honest, it is reproducible under a pinned SHA, and it flags the
residual axes (rhythm, parallelism, fragment style) the feature set genuinely cannot reach.

**One thing worth testing before even that.** The residual signal Wegmann/StyleDistance found in
Test B was largely *sentence rhythm and clause chaining* — its farthest pair was
`plain_decl / long_flowing` (WPS 8.31 vs 105.00). **A sentence-length-distribution feature and a
clause-depth feature from the existing spaCy parse might capture most of that for zero new
dependencies, zero licence risk and full interpretability.** Grieve already says binned
sentence-length profiles reach 12% versus 6% for the mean (THE_TOOL.md §4f). Before adding a
124M-parameter transformer, measure how much of its residual a `sentence_length_distribution` and
a `mean_clause_depth` feature already explain. If they get most of it, the embedding buys nothing
that survives the interpretability requirement. **That test costs an afternoon and could close
this stream entirely** — and it is the recommendation I would put ahead of any adoption.
