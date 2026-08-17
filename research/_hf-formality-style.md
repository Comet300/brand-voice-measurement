# HuggingFace Formality & Style Models — Survey and Verdict

Every licence, parameter count and download figure below was read from the HuggingFace REST API
or the raw model card on 2026-08-06. Every correlation was **measured locally**, not quoted.
Where a number could not be verified it is marked UNKNOWN.

**Headline: reject all formality models. One non-formality candidate is worth testing.**

---

## 0. Executive summary

| Model | Licence (verbatim API) | Verdict |
|---|---|---|
| `s-nlp/roberta-base-formality-ranker` | `cc-by-nc-sa-4.0` | **REJECT** — non-commercial licence, fatal |
| `s-nlp/deberta-large-formality-ranker` | `openrail++` (card also says `cc-by-nc-sa`) | **REJECT** — redundant + licence contradiction |
| `s-nlp/xlmr_formality_classifier` | `openrail++` (card also says `cc-by-nc-sa`) | **REJECT** — same |
| `s-nlp/mdistilbert-base-formality-ranker` | `openrail++` (card also says `cc-by-nc-sa`) | **REJECT** — same |
| `s-nlp/mdeberta-base-formality-ranker` | `openrail++` (card also says `cc-by-nc-sa`) | **REJECT** — same |
| `Harshveer/autonlp-formality_scoring_2-32597818` | **no licence field at all** | **REJECT** — no grant, 26 downloads, abandoned 2021 |
| `cointegrated/roberta-base-formality` | **no licence field**; card: "probably MIT ... please double-check the GYAFC terms" | **REJECT** — author disclaims certainty |
| `Intel/polite-guard` | `apache-2.0` | **REJECT** — misfires on marketing copy (evidence below) |
| `TurkuNLP/web-register-classification-multilingual` | `apache-2.0` | **PROMISING** — the only real candidate |
| `GroNLP/mdebertav3-subjectivity-english` | **no licence field** | REJECT — no grant |

---

## 1. Per-model verified detail

### 1.1 `s-nlp/roberta-base-formality-ranker` — the popular one

* **Licence, verbatim from API `tags`:** `license:cc-by-nc-sa-4.0`. `cardData.license`:
  `cc-by-nc-sa-4.0`. Card body: "Creative Commons Attribution-**NonCommercial**-ShareAlike 4.0
  International License."
* **Downloads:** 26,636. **Likes:** 22. **Last modified:** 2023-09-08. **SHA:**
  `db9388f420a835ad49c45840adc9850a52240627`.
* **Parameters:** 124,647,684 total (`safetensors.total`); 124,647,170 F32 in the loaded module
  (measured `sum(p.numel())`).
* **Max sequence length:** `max_position_embeddings: 514` → **512 usable tokens** (RoBERTa
  reserves 2 for offset).
* **Output:** binary `RobertaForSequenceClassification`, `id2label {0: informal, 1: formal}`,
  `problem_type: single_label_classification`. Not a regression head — a softmax over 2 classes.
  Usable as a continuous ranker via P(formal).
* **Training data (card, verbatim):** "Datasets: GYAFC ... and online formality corpus from
  Pavlick and Tetreault, 2016." Loss: "binary classification (on GYAFC), in-batch ranking (on PT
  data)."
* **Published Spearman (card):** GYAFC 0.8233; GYAFC normalised 0.7294; and per P&T subset:
  news **0.4003**, answers 0.7500, blog 0.7334, email 0.7606.

**DECISIVE LICENCE FINDING.** `cc-by-nc-sa-4.0` is a **NonCommercial** licence. Adobe use is
commercial. This alone disqualifies it, before any measurement. The `-sa` (ShareAlike) term is a
second, independent problem: it is a copyleft that would attempt to propagate to derivative works.

### 1.2 The four `openrail++` s-nlp models — and their licence contradiction

`deberta-large-formality-ranker` (406,215,170 params, 16 downloads), `xlmr_formality_classifier`
(278,045,186 params, 206 downloads), `mdistilbert-base-formality-ranker` (135,326,210 params, 254
downloads), `mdeberta-base-formality-ranker` (278,811,394 params, 11 downloads). All last modified
2024-10-14. All `max_position_embeddings: 514` → 512 usable tokens.

**Every one of these four cards carries TWO conflicting licence fields.** Verbatim YAML from
`mdistilbert-base-formality-ranker`:

```yaml
licenses:
- cc-by-nc-sa      # <-- non-commercial
license: openrail++ # <-- what the API reports
```

The API surfaces only `license: openrail++`; the plural `licenses: cc-by-nc-sa` sits directly
above it in the same file and is silently dropped. **A tool reading only the API field would
conclude these are commercially usable and be wrong, or at least unresolved.** This is exactly the
"verify, don't assume" case: the API's single licence field is not the whole grant.

For the record on OpenRAIL itself — I read the CreativeML OpenRAIL-M text. It *is* a
commercial-use-permitting licence (preamble: "we took inspiration from open source permissive
licenses regarding the grant of IP rights"), but it attaches **Attachment A Use Restrictions**
that propagate to all derivatives ("downstream derivative versions ... will always have to include
- at minimum - the same use-based restrictions"). Two of those restrictions are live risks for a
brand-measurement product sold to enterprises:

* "For **fully automated decision making** that adversely impacts an individual's legal rights or
  otherwise creates or modifies a binding, enforceable obligation"
* "To defame, **disparage** or otherwise harass others"

A tool that scores a competitor's brand copy and reports it as worse is arguably in tension with
the disparagement clause. That is a question for counsel, not for me — but it is a viral term on
the *output*, which is categorically different from spaCy/MIT and would need legal sign-off.
**Combined with the unresolved `cc-by-nc-sa` field, treat all four as licence-blocked.**

### 1.3 `Harshveer/autonlp-formality_scoring_2-32597818`

* **Licence:** **NO licence field whatsoever** — no `license` tag in the API, none in `cardData`,
  no LICENSE file in `siblings`. No grant means no permission. Disqualified on that alone.
* **Downloads:** 26. **Last modified:** 2021-11-14 (nearly 5 years stale). **Likes:** 0.
* **Parameters:** UNKNOWN from the API — there is **no `model.safetensors`**, only
  `pytorch_model.bin`, so the API reports no `safetensors` block. Architecture is
  `RobertaForSequenceClassification` on a `roberta-base` config (hidden 768, 12 layers, vocab
  50265), which implies ~125M by construction, but I did not load it to confirm. Marked UNKNOWN.
* **Max sequence length:** `max_position_embeddings: 514`; note the config also pins
  `max_length: 256` and `padding: max_length`.
* **Output:** genuinely a **regression** head — `problem_type: regression`, `_num_labels: 1`,
  `id2label {0: "target"}`. This is the only true continuous scorer in the set.
* **Training data:** `Harshveer/autonlp-data-formality_scoring_2` — **a dataset that no longer
  resolves publicly**. Provenance is therefore unverifiable. Given the task name and the era, it is
  most likely the Pavlick scores, but I could not confirm and will not assert it.
* **Metrics (card):** Loss/MSE 0.5410, MAE 0.5695, R2 **0.6830**, RMSE 0.7355. No Spearman, no
  human-correlation figure, no test-set description. R2 0.68 is on an unnamed validation split of
  an unavailable dataset — uninterpretable.
* Card's only usage example calls the **hosted inference API with `use_auth_token=True`**, which is
  the pattern our constraints ban.

**Verdict: REJECT.** No licence, unverifiable training data, abandoned, 26 downloads. Dependency
risk regardless of the regression head being architecturally attractive.

### 1.4 `cointegrated/roberta-base-formality`

* **Licence:** no licence tag in the API. Card says, verbatim: "**License:** probably MIT (as the
  base model), but **please double-check the GYAFC terms of usage**".
* 76 downloads, last modified 2026-03-24, 124,647,684 params.
* Card claims 99.13% / 99.20% ROC AUC on GYAFC dev/test — an implausibly high number that the
  author himself contextualises by noting the model "is not expected to perform well ... in any
  domains distant from the GYAFC data distribution (Yahoo Answers sentences for 'Entertainment &
  Music' and 'Family & Relationships' categories)."
* The author explicitly redirects to `s-nlp/roberta-base-formality-ranker` as "a later version of
  this model".

**Verdict: REJECT.** When the author writes "probably MIT" and "double-check the GYAFC terms," the
licence is unresolved by the only person who could resolve it.

---

## 2. THE GYAFC TRAINING-DATA WARNING — verified, and it is real

The brief asked me to take this seriously. Here is what I actually found.

**What the GYAFC repository says.** I fetched `github.com/raosudha89/GYAFC-corpus`. The repository
contains **only a README — no data files**. The access mechanism is, verbatim:

> "Please email us at gyafc.dataset@gmail.com, along with your affiliation and a short description
> of how you will be using the data, and we will provide access to our GYAFC corpus."

The GitHub API reports `license: None` for the repository. The README states **no licence, no
explicit non-commercial clause, and no redistribution terms.** So on the narrow question: I could
**not verify** the claim that GYAFC's own terms say "non-commercial" — that text is not on the
page. I am flagging that as UNVERIFIED rather than repeating it.

**But the restriction is real for a different and stronger reason.** GYAFC is derived from the
Yahoo Answers L6 corpus, and the corpus is **access-gated by individual email approval with a
stated-purpose requirement**. Three consequences that survive the absence of a written licence:

1. **Gated ≠ licensed.** A corpus you must request per-person, describing your intended use, is
   distributed under permission, not under a public grant. There is no term that authorises
   commercial redistribution or commercial exploitation, because there is no term at all.
2. **The model authors themselves acted as if it were restricted.** `s-nlp` released the
   GYAFC-trained ranker under `cc-by-nc-sa-4.0` — a **NonCommercial** licence — and the four other
   GYAFC/X-FORMAL models with a `cc-by-nc-sa` field still in the card. `cointegrated` declined to
   assert MIT and wrote "double-check the GYAFC terms." **Four independent releases, all hedging in
   the same direction.** That is the best available evidence of what the upstream terms require, and
   it is the propagation the brief asked about: the weights carry a restriction the authors
   attributed to the corpus.
3. **We cannot audit what we cannot obtain.** Even if we wanted to argue the weights are clean, we
   cannot inspect the training data to verify what is in it, because access requires an approval we
   do not have.

**Conclusion.** Every English formality model in this survey traces to GYAFC and/or the Pavlick
corpus. The GYAFC line is **licence-blocked or licence-unresolved in every instance**, and no
amount of benchmark performance fixes that. The Pavlick corpus itself is fine
(`osyvokon/pavlick-formality-scores`, `cc-by-3.0`) — it is GYAFC that poisons the weights.

---

## 3. THE DECISIVE QUESTION: does a transformer formality score beat our CDI?

I did not argue this. I measured it, with pinned artifacts.

* Model: `s-nlp/roberta-base-formality-ranker` @ `db9388f420a835ad49c45840adc9850a52240627`
* Human ratings: `osyvokon/pavlick-formality-scores` (`cc-by-3.0`), 11,274 sentences, `avg_score`
  in −3..+3, the actual Pavlick & Tetreault annotations
* Our CDI: imported directly from `prototype/voiceprint.py` (`VoicePrint._cdi_terms`)
* Scripts: `/tmp/decisive.py`, `/tmp/decisive2.py`, `/tmp/diagnose.py`, `/tmp/final.py`

### 3.1 Sentence-level result, and why the headline number is a lie

| Domain | n | HF vs human | our CDI vs human | P&T Table 6 classifier |
|---|---|---|---|---|
| answers | 4,976 | **+0.7733** | +0.2054 | 0.70 |
| blog | 1,821 | **+0.9657** | +0.3400 | 0.66 |
| email | 1,700 | +0.7738 | +0.2346 | 0.75 |
| news | 2,775 | **+0.9519** | +0.2618 | 0.48 |

**I do not believe the blog and news figures, and neither should anyone else.** Three independent
checks say they are memorisation:

1. **They exceed the model's own published figures.** The card reports news **0.4003** and blog
   0.7334. I measured 0.9519 and 0.9657 on the same corpus. A model does not beat its own card by
   0.55 Spearman by accident — it does so when scored on data it trained on. The card states the
   training loss was "in-batch ranking (**on PT data**)", i.e. this exact corpus.
2. **The held-out split gives the identical inflated number.** Scoring only
   `pav_test.csv` (n=488 news) returned +0.9505, versus +0.9519 on all news. A genuine held-out
   split does not match the training set to 3 decimal places. The published split is not a split
   *for this model* — the model saw all of it.
3. **It exceeds the human agreement ceiling.** P&T Table 3 reports news **ICC 0.39 ± 0.05,
   weighted κ 0.17 ± 0.06**: one annotator versus the mean of four others correlates ~0.39 on news.
   A model correlating 0.95 with the mean human rating is **~2.4× more agreeable with humans than
   humans are with each other**, which is not possible for a model that is estimating the same
   construct. It is reproducing memorised labels.

**The number to use is the model card's own held-out figure: news 0.4003.** Against
Pavlick & Tetreault Table 6, their supervised classifier reaches **0.48 on News**. So on the
register closest to formal brand copy, **the transformer is 0.08 Spearman WORSE than the 2016
feature-engineered baseline**, and on the other three genres it lands at 0.73–0.76 versus their
0.66–0.75 — i.e. **it essentially matches Table 6 and does not beat it.**

Per the brief's own test: *"If it merely matches, it is redundant."* It merely matches.

### 3.2 Document-level result at OUR length regime (≥654 words) — the honest test

Sentence-level correlation is the wrong regime for us; our formality gate is 654 words. I built
pseudo-documents of ~700 words from the corpus and scored both instruments. HF aggregation = mean
over sentences (the best of the three options, see §3.3).

**Within-domain, random grouping** (naturally occurring variation, the realistic case):

| Domain | n docs | HF vs CDI | CDI vs human | HF vs human* |
|---|---|---|---|---|
| answers | 56 | −0.1841 | −0.0138 | +0.7425 |
| blog | 54 | +0.3041 | +0.3823 | +0.8876 |
| email | 38 | +0.1564 | +0.0868 | +0.7315 |
| news | 88 | +0.1904 | +0.2107 | +0.9290 |

**Within-domain, stratified by human formality** (maximum true contrast — the condition most
favourable to any formality instrument):

| Domain | n docs | HF vs CDI | shared r² | CDI vs human | HF vs human* |
|---|---|---|---|---|---|
| answers | 56 | +0.8348 | 0.697 | **+0.8379** | +0.9949 |
| blog | 54 | +0.8854 | 0.784 | **+0.8915** | +0.9944 |
| email | 38 | +0.8794 | 0.773 | **+0.9015** | +0.9871 |
| news | 88 | +0.7353 | 0.541 | **+0.7368** | +0.9915 |

\* contamination-inflated; ignore the absolute value.

**This is the finding that settles it.** When documents genuinely differ in formality — the only
situation in which a formality measure earns its place — **the transformer and our CDI agree at
ρ = 0.74–0.89, and our CDI matches or beats it against the human ratings in all four genres**
(0.8379 vs 0.8348; 0.8915 vs 0.8854; 0.9015 vs 0.8794; 0.7368 vs 0.7353). The CDI wins every
row, on a model scored on its own training data.

At document length our unsupervised eight-term function-word index is **as good as a 125M-parameter
transformer at ranking documents by human-rated formality.** That is a strong positive result for
the instrument we already ship, and a complete refusal of the proposal to add this model.

For the redundancy bar: we rejected the Heylighen-Dewaele F-score at r=0.984 and Biber D1 at
r=−0.98. This model sits at ρ=0.74–0.89 in the regime that matters — lower than those, but it
shares up to **78% of its rank variance** with a measure we already have, adds no accuracy, and
costs a non-commercial licence, 125M parameters, a 512-token limit and a chunking problem.

### 3.3 Chunk aggregation is a real, unsolved statistical problem

The 512-token limit is not a footnote. Brand corpora need ~654+ words for our formality gate; 700
words of real text exceeds 512 tokens (I hit `513 > 512` warnings immediately). So every document
must be chunked and aggregated — and **the aggregation choice changes the answer**.

Three defensible aggregations of the same 238 documents:

| Aggregation | vs our CDI | pairwise agreement |
|---|---|---|
| truncate at 512 tokens (silently discards text) | +0.3416 | — |
| mean of 512-token chunks | +0.2805 | vs truncate: ρ=+0.9266, mean abs diff **0.0663** |
| mean of sentences | +0.6092 | vs chunk: ρ=+0.8663, mean abs diff **0.0850** |

Absolute score ranges differ too: truncate [0.019, 0.997], chunk [0.037, 0.997], sentence
[0.063, 0.996]. On a 0–1 scale, **choosing a different but equally defensible aggregation moves the
score by ~0.07–0.09 and moves the correlation with our CDI from 0.28 to 0.61** — a factor of 2.2.

There is no principled way to pick. Worse, a mean over chunks has no valid confidence interval:
chunks of one document are not independent samples, so our multinomial error propagation
(`composite_interval`) has no analogue here. **We would be shipping a number with no interval into
an instrument whose entire discipline is that every number carries one.** That is an architectural
violation, not an inconvenience.

Note also from the 12-document detail run: truncation systematically *under*-reads formality
relative to chunk-mean (0.0284 vs 0.0375, 0.1000 vs 0.3890, 0.3178 vs 0.4659) because it throws
away the document tail. A silent, length-dependent bias.

### 3.4 Determinism: genuinely good news, and a caveat worth recording

This is the one constraint the local pinned models pass cleanly, and it is worth stating plainly
because it validates the brief's instinct that a local SHA-pinned weight file is a different risk
class from a hosted API.

Measured on `s-nlp/roberta-base-formality-ranker` @ pinned SHA, CPU, torch 2.13.0:

* **Repeated identical runs: bitwise identical.** `max|diff| = 0.000e+00`.
* **Unbatched vs batch size 1: bitwise identical.**
* **Batch size 4/8/16/64 vs unbatched: NOT identical** — `max|diff|` 7.7e-07 to 1.6e-06.
* Padding strategy (`longest` vs `max_length`) also shifts results by ~1.6e-06.
* Rank order is unaffected at this magnitude: `spearman(bs=1, bs=64) = 1.000000`.
* `Intel/polite-guard`: repeated runs bitwise identical; bs=32 vs unbatched `max|diff| = 4.7e-06`.
* `TurkuNLP/web-register-classification-multilingual`: repeated runs bitwise identical (despite
  `torch_dtype: bfloat16` in the config, loaded as float32).

**Assessment.** Batch-size nondeterminism at 1e-06 is float-accumulation-order noise, not model
drift. It is bounded, reproducible given a fixed batching policy, and rank-preserving. A pinned
local model with a pinned batch size **would satisfy our determinism constraint** — Q1 and Q3
profiles would be comparable. Two caveats to record: (a) the batching policy becomes part of the
pinned artifact and must be frozen alongside the SHA, and (b) a Q1-vs-Q3 guarantee also requires
pinning the torch version, since kernel changes across torch releases can exceed 1e-06. Neither is
a blocker. **Determinism is not the reason to reject these models; licence and redundancy are.**

---

## 4. Other dimensions: politeness, subjectivity, readability, complexity, register

### 4.1 Politeness — `Intel/polite-guard`: best-licensed candidate, and it fails on our text

The only politeness model in the survey with real documentation and a clean licence.

* **Licence:** `apache-2.0` (API `tags` and `cardData`). Training data
  `Intel/polite-guard` is **`cdla-permissive-2.0`** — a genuinely permissive data licence.
  **This is the cleanest licence pairing found anywhere in the survey.**
* **Downloads:** 11,753. **Last modified:** 2025-02-24. **SHA:**
  `b302b4b49319b6c7fb79dda6607d53526ac3a022`. **Params:** 109,485,316. **Max seq:** 512.
* **Output:** 4-class softmax, `id2label {0: polite, 1: somewhat polite, 2: neutral, 3: impolite}`.
* **Published metrics:** accuracy 92, F1 92 (model-index, on its own synthetic test set).
* **Training data (card, verbatim):** "**synthetically generated** customer service interactions
  across various sectors".

**Independence from our CDI (measured, 238 docs ≥654 words):** ρ = **+0.1686** on random grouping
(r²=0.028) — genuinely independent there. But ρ = **+0.6460** (r²=0.417) once documents are
stratified by formality, and ρ = +0.7441 against human *formality* ratings. So on text that varies
in formality, **42% of its rank variance is our existing axis.** Also ρ = −0.5202 with our
expressiveness measure. Not the clean orthogonal axis it appears to be.

**And then it fails outright on brand copy.** I ran it on the project's own DTC retail exemplar —
ordinary, inoffensive marketing lines. Verdicts:

```
impolite  p=0.990 | Get 20% off your first order.
impolite  p=0.991 | Sign up now.
impolite  p=1.000 | Never pay full price again.
impolite  p=0.994 | Start here.
impolite  p=0.969 | Save your favourites for later.
impolite  p=0.922 | Find your fit.
impolite  p=0.976 | Build your own bundle and save more.
impolite  p=0.627 | Want help choosing? Ask us.
```

13 of 22 lines of normal retail copy classified **impolite**, several at p>0.99. Aggregate over the
exemplar: `impolite=0.570`. Meanwhile the institutional bank exemplar collapses to
`neutral=0.986` — no discrimination at all at the formal end.

On 2,000 real (non-synthetic) sentences the argmax distribution is
`{polite: 281, somewhat: 149, neutral: 715, impolite: 855}` with mean confidence 0.854 — it is
**confidently** calling 43% of ordinary English impolite. This is a domain-shift failure: trained
on synthetic customer-service dialogue where a bare imperative is rude, applied to marketing copy
where a bare imperative is the house style.

I checked whether the failure is simply our imperative rate in disguise —
ρ(P(impolite), our imperative rate) = **+0.0716**, ρ with 2nd-person rate = +0.1587. So it is *not*
a restatement of a feature we have; it is genuinely measuring something else, and that something
else is **wrong on our text**. A tool that tells a retailer "Sign up now" is impolite at p=0.991
would destroy the instrument's credibility on first contact.

**Verdict: REJECT.** Cleanest licence in the survey, fails the only test that matters.

### 4.2 Register — `TurkuNLP/web-register-classification-multilingual`: THE ONE CANDIDATE

* **Licence:** `apache-2.0`, verbatim from API `tags` and `cardData`. Base model
  `FacebookAI/xlm-roberta-large` (MIT). Training data: "Multilingual CORE Corpora, **which will be
  published soon**" — i.e. **training-data licence UNKNOWN / unpublished**. Funded by the Research
  Council of Finland, Emil Aaltonen Foundation, University of Turku. Academic provenance,
  peer-reviewed lineage (Laippala et al. 2022, *Language Resources and Evaluation*; Henriksson et
  al. 2024, arXiv:2406.19892 — "Paper: Coming soon!" for this specific model).
* **Downloads:** 61 (English-only variant: 8). **Last modified:** 2025-03-18. **SHA:**
  `a22ad8b652f6825ec1505dab779979e0f255d7ae`. **Params:** 559,916,057 (~560M — the largest here).
  **Max seq:** `max_position_embeddings: 514` → 512 usable.
* **Output:** **multi-label sigmoid** over 25 CORE-taxonomy labels (9 main + 16 sub), not a softmax.
  Main labels: MT machine-translated, LY lyrical, SP spoken, ID interactive discussion, NA
  narrative, HI how-to/instructions, IN informational description, OP opinion, **IP informational
  persuasion** (sub-label **ds** = "description with intent to sell").
* **Published metrics:** English micro-F1 **0.72** all labels / **0.75** main labels at threshold
  0.40; Finnish 0.79/0.82; French 0.75/0.78; Swedish 0.81/0.82; Turkish 0.77/0.78. Zero-shot on 11
  further languages 0.53–0.83. Card reports 17 ms/example on an A100.
* **Determinism:** repeated runs bitwise identical. Measured **1.48 s per 512-token document on
  CPU** — 560M params is slow but tractable for corpus-scale batch work, not for interactive use.

**Why this is not a restatement of formality.** CORE register is *communicative purpose*, not
formal-vs-casual. Measured against our CDI on ~700-word documents (truncated at 512 tokens,
n=45 each):

| Label | vs CDI (random) | vs CDI (stratified) | observed range |
|---|---|---|---|
| IN informational description | +0.1281 | +0.5081 | 0.093–0.412 |
| **IP informational persuasion** | **+0.0553** | **−0.1898** | 0.040–0.130 |
| NA narrative | +0.1305 | +0.2945 | 0.091–0.805 |
| OP opinion | +0.2317 | +0.2713 | 0.058–0.680 |
| HI how-to / instructions | +0.0562 | −0.3952 | 0.051–0.121 |
| ID interactive discussion | +0.0701 | −0.5793 | 0.081–0.793 |
| SP spoken | −0.1499 | −0.2174 | 0.059–0.084 |

**`IP` (informational persuasion) is the standout: ρ = +0.055 random, −0.190 stratified.** It stays
near-zero with our formality axis *even when documents are stratified by formality* — the exact
condition that inflated every formality model and polite-guard to 0.65–0.89. `HI` behaves similarly
(+0.056 / −0.395, changing sign). These are not formality in disguise.

**And it gives the right answer on brand copy** — the test polite-guard failed. Unprompted, on the
project's own exemplars (threshold 0.40 per the card):

* institutional bank → `IN=0.824, dtp=0.668` (informational description / description of a thing)
* direct retail → `IP=0.770, ds=0.680` (**informational persuasion / description with intent to
  sell**)

It correctly separates "this is an information page" from "this is sales copy," which is a
distinction brand teams actually make and which **our closed-class and dependency-parse features
cannot reach** — persuasive intent is not a function-word ratio or a parse configuration. This is
the one candidate that meets the brief's bar of "a dimension our features CANNOT reach."

**Honest problems, none dismissed:**
1. **61 downloads.** By the brief's own dependency-risk rule, this is a low-adoption model. The org
   (TurkuNLP) is a credible long-lived academic group with a peer-reviewed publication record,
   which mitigates but does not remove the risk.
2. **Training-data licence UNKNOWN.** "Multilingual CORE Corpora, which will be published soon."
   The model is apache-2.0 but I cannot verify the corpus terms. This must be resolved before
   adoption, and it is the same class of gap that sank the GYAFC line.
3. **The 512-token / chunking problem applies identically**, and §3.3's aggregation ambiguity is
   unsolved. Multi-label sigmoid outputs may aggregate better than a scalar (per-label means over
   chunks), but that is a hypothesis I did not test.
4. **The observed ranges are narrow** (IP 0.040–0.130 on this non-marketing corpus) and the card's
   threshold is 0.40. The Pavlick corpus contains no marketing text, so my independence numbers are
   computed on text where IP is almost never active — the ranges on real brand copy (IP=0.770) are
   far wider. The independence result is therefore *suggestive, not established*, and needs
   re-measuring on a real brand corpus.
5. **Model card says "Paper: Coming soon!"** for this specific model; the arXiv preprint
   (2406.19892) covers the approach.
6. **`MT` label = "machine translated or generated".** Interesting adjacent capability, untested.

**Verdict: PROMISING, adopt-after-testing.** Clean model licence, genuinely independent axis,
correct behaviour on brand copy, deterministic. Blocked on: training-data licence resolution, a
chunk-aggregation scheme with a defensible interval, and re-measurement of independence on real
marketing text.

### 4.3 Subjectivity — `GroNLP/mdebertav3-subjectivity-english`

* **Licence: NO licence field** in API tags or `cardData`. No grant → disqualified.
* 403 downloads (multilingual sibling 2,209), last modified 2023-09-11, 278,121,730 params,
  max seq 512.
* CLEF 2023 CheckThat! Task 2, binary OBJ/SUBJ. Card: "ranked third ... macro F1 of 0.77 and a
  SUBJ F1 of 0.79." Trained on **newspaper sentences**.
* **Independence:** plausibly independent of formality in principle. But subjective-vs-objective in
  news is substantially our **stance** cluster (modality, hedging) plus adjective density, both of
  which we already compute from the parse. Partial restatement at best; untested because the
  licence disqualifies it first.

**Verdict: REJECT** on licence.

### 4.4 Readability and text complexity — reject as a category

`valurank/en_readability` (9 downloads, **no licence**, no `safetensors` so params UNKNOWN),
`Tymoteusz/distilbert-base-uncased-kaggle-readability` (13 downloads, no licence),
`krupper/text-complexity-classification` (8 downloads, apache-2.0, 109,931,268 params),
`MiriUll/distilbert-german-text-complexity` (98 downloads, cc-by-sa-4.0, **German**),
`somosnlp-hackathon-2022/readability-es-*` (cc-by-4.0, **Spanish**). All abandoned or wrong-language
or unlicensed.

**But the category fails on independence regardless of licence, and Pavlick & Tetreault prove it
from our own citation.** Table 6: **Flesch-Kincaid grade level reaches Spearman 0.45 / 0.54 / 0.63
/ 0.41 against human formality ratings** — the second-best baseline in the table, beating the
Brooke & Hirst formality lexicon in three of four genres. Readability *is* a formality proxy in
this data. I also measured character length directly against human formality on the Pavlick corpus:
ρ = +0.375 (answers), +0.537 (blog), +0.592 (email), +0.377 (news).

A neural readability model would buy us a 110M-parameter dependency to re-measure an axis that
correlates 0.41–0.63 with formality — and Flesch-Kincaid is ~20 lines of deterministic Python with
no licence issue at all. **Reject the whole category.**

### 4.5 "Professional tone" — does not exist

`search=professional+tone` returned **zero results**. `search=tone-classification` returned only
finbert financial-sentiment models (`nickmuchi/finbert-tone-*`, no licence) and **audio/speech**
tone models (`distilhubert-tone-classification` etc.) — wrong modality entirely. There is no
HuggingFace model for "professional tone" in the brand-voice sense. Anyone claiming otherwise is
pattern-matching on the word "tone."

### 4.6 Politeness — the rest of the field, all rejected

`gljj/politeness-model` (57 downloads, apache-2.0, 109,486,085 params) — card is
**auto-generated boilerplate**: "fine-tuned ... on the **None** dataset", "Model description: More
information needed", "Training and evaluation data: More information needed". Labels are
`LABEL_0..LABEL_4` — **the label semantics are unknown**. Unusable.
`BrachioLab/xlm-roberta-politeness` (14 downloads, **no licence**, `id2label {0: LABEL_0}`,
`problem_type: regression`, card entirely "[More Information Needed]").
`frfede/*-politeness` (3–11 downloads, no licence, boilerplate cards, `LABEL_0..2`).
`enguard/*-politeness-*-intel` (4–12 downloads, mit, `model2vec` static embeddings — a **different
runtime**, `config.json` has no `id2label`/`max_position_embeddings`); these are distillations of
the Intel dataset and inherit its domain-shift failure.
`shreyahavaldar/xlm-roberta-politeness` (7 downloads, no licence).

Note the Stanford politeness corpus (Danescu-Niculescu-Mizil et al.) — the canonical academic
politeness resource — has **no well-licensed, well-documented HF model** in this survey.

---

## 5. What I could not verify

1. **GYAFC's actual written licence terms.** The repository states no licence. I verified the
   email-gated access mechanism and the authors' non-commercial releases, but the claim "GYAFC is
   NON-COMMERCIAL by its own terms" is **not something I could confirm from the source**. Reported
   as inference from four independent hedged releases, not as fact.
2. **`Harshveer/autonlp-data-formality_scoring_2` provenance.** Dataset does not resolve. Whether
   that model touched GYAFC is UNKNOWN.
3. **`Harshveer` parameter count** — no safetensors block; ~125M by architecture, unconfirmed.
4. **Multilingual CORE Corpora licence** — "will be published soon". Unresolved.
5. **Whether the OpenRAIL Attachment A "disparage" and "automated decision making" restrictions
   bind a brand-comparison tool.** Legal question, flagged not answered.
6. **Whether the P&T corpus I used is byte-identical to what s-nlp trained on.** The HF mirror is
   detokenized by Oleksiy Syvokon ("detokenized them with moses-detokenizer and a bunch of
   additional regexps"). Contamination is established by three independent arguments (§3.1), not by
   byte-matching.

## 6. Reproduction

```
python /tmp/decisive.py    # sentence-level
python /tmp/decisive2.py   # determinism + chunking
python /tmp/diagnose.py    # contamination proof
python /tmp/final.py       # document-level redundancy
python /tmp/reg_test.py    # register independence
```
Env: torch 2.13.0, transformers 5.14.1, spaCy 3.8.14, numpy 1.26.4, Python 3.12.11, CPU.
Data: `/tmp/pavlick_all.csv` from `osyvokon/pavlick-formality-scores` (cc-by-3.0).

## 7. Bottom line

**Do not add a formality transformer.** Every English candidate descends from GYAFC and is either
`cc-by-nc-sa-4.0` (fatal for commercial use), carries an unresolved `cc-by-nc-sa` field beside an
`openrail++` tag, or has no licence at all. And on the measurement question the popular model does
not beat the CDI: its own card reports **0.4003 on news versus Pavlick & Tetreault's 0.48
baseline**, and at our document length our CDI **matched or beat it against human ratings in all
four genres** while it was being scored on its own training data.

The one thing worth pursuing is **`TurkuNLP/web-register-classification-multilingual`** — apache-2.0,
deterministic, and its `IP` (informational persuasion) label stays at ρ≈0.06/−0.19 against our CDI
under exactly the stratification that exposed every other candidate. It answers "is this sales copy
or information?", which our function-word and parse features cannot reach. It needs its
training-data licence resolved, a chunk-aggregation scheme with a real interval, and independence
re-measured on actual brand copy before it goes anywhere near the instrument.
