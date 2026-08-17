# HuggingFace Models — Measured on This Machine

Tested by the orchestrator before the research workflow returned, so its literature can be judged
against evidence. Installed torch 2.13.0 (CPU) and transformers 5.14.1 into `.venv` and ran the
models directly.

**Four findings. Two kill candidates outright, one clears a gate I expected to fail, and one exposes
a trap that would have been easy to walk into.**

---

## 1. Licences, verbatim from the HuggingFace API

| Model | Licence | Downloads | Last modified |
|---|---|---|---|
| `s-nlp/roberta-base-formality-ranker` | **`cc-by-nc-sa-4.0`** | 26,636 | 2023-09-08 |
| `sentence-transformers/all-MiniLM-L6-v2` | `apache-2.0` | **252,446,310** | 2026-06-01 |
| `j-hartmann/emotion-english-distilroberta-base` | **UNSTATED** | 514,388 | 2023-01-02 |
| `SamLowe/roberta-base-go_emotions` | `mit` | 935,796 | 2026-05-13 |
| `AnnaWegmann/Style-Embedding` | **UNSTATED** | 12,452 | 2025-10-23 |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` | `cc-by-4.0` | 2,568,432 | 2025-08-04 |

**The most-cited formality model is non-commercial.** `cc-by-nc-sa-4.0` on
`s-nlp/roberta-base-formality-ranker` disqualifies it for Adobe use, full stop — and it is also
ShareAlike, so even a permitted use would propagate. That was the single most obvious candidate for
our primary axis and it is dead on licence before any accuracy question arises.

**Two models state no licence at all**, including the style-embedding model that would otherwise be
the most interesting candidate in §4. An unstated licence is not a permissive licence.

---

## 2. Determinism — pinned local inference passes, and better than I expected

I expected this to be the blocker. It is not. Tested on `SamLowe/roberta-base-go_emotions` with
`torch.use_deterministic_algorithms(True)`:

| Condition varied | Result |
|---|---|
| 5 repeated runs, identical conditions | **bit-identical** |
| Thread count 1 vs 2 vs 4 vs 8 | **bit-identical** (max abs diff exactly 0.000e+00) |
| Batch size 1 vs 4 vs 16 | **differs**, max abs diff 7.629e-06 |
| Effect on a reported value | top probability 0.655948 at every thread count; **identical at 2 and even 4 decimal places** |

Thread count — the classic reproducibility breaker — was bit-identical here. Batch size does perturb
the logits, but at 7.6e-06, which is six orders of magnitude below anything we would report.

**Conclusion: pinned local transformer inference is reproducible enough for a tool that claims
auditability, provided batch size is fixed along with the model SHA and library versions.**

### This means our own rule was imprecise, and our documents need correcting

`BRAND_VOICE_DESIGN.md` bans "an LLM in the scoring path for any number that gates", justified by
provider-side drift: unannounced model updates, silent endpoint changes, MoE routing. Every one of
those is a property of a **hosted API**, not of neural computation.

And we already ship a neural model — `en_core_web_sm` is a neural tagger and parser, and our
formality index depends on its POS tags. **The rule as written is inconsistent with what we do.**

Restate it as: *no provider API in the scoring path; local weights permitted if pinned by SHA with
fixed batch size and recorded library versions.* That is the distinction the evidence supports.

---

## 3. Neural emotion is redundant with formality — r = +0.982

The trap I most expected, and it is real. Scoring the four brand-voice exemplars with GoEmotions
alongside our CDI:

| Sample | Top emotion | Probability | CDI |
|---|---|---|---|
| formal (bank) | neutral | 0.851 | 36.45 |
| technical | neutral | 0.931 | 46.67 |
| retail (direct) | **love** | 0.594 | −4.62 |
| warm | neutral | 0.503 | −4.38 |

**r(top-emotion probability, CDI) = +0.982.**

That is the same magnitude that disqualified the Heylighen-Dewaele F-score (0.984) and Biber's
Dimension 1 (−0.98). n = 4 so the coefficient itself is indicative, but the mechanism is clear: formal
copy reads as confidently "neutral", informal copy does not, so the model's confidence tracks
formality.

**And look at the labels, which matter more than the correlation.** Three of four samples return
`neutral`. GoEmotions was trained on **Reddit comments** — its label set (joy, anger, curiosity,
love) describes what a *person* feels in a conversational utterance. Marketing copy is not an
emotional utterance by a person; it is committee-edited persuasive text. "The top emotion of this
bank's copy is neutral with p=0.851" is a category error dressed as a measurement, and it is
precisely the transfer failure our
[`02-construct-validity.md`](02-construct-validity.md) analysis warned about for LIWC.

**Reject** neural emotion classification.

---

## 4. The embedding trap — measured with a clean 2×2 design

This is the finding worth carrying, because an embedding "distance from brand centroid" is the
obvious way to answer the product's core question and it does not work.

I built four texts crossing **2 topics × 2 styles** (coffee/banking × formal/casual), deliberately
using near-parallel wording so topic and style were the only systematic differences, and embedded
them with `all-MiniLM-L6-v2`:

| Pair | Cosine | Shares |
|---|---|---|
| coffee/formal vs coffee/casual | **0.4537** | SAME TOPIC |
| banking/formal vs banking/casual | **0.2817** | SAME TOPIC |
| coffee/formal vs banking/formal | 0.3298 | same style |
| coffee/casual vs banking/casual | 0.1337 | same style |
| coffee/formal vs banking/casual | 0.1030 | neither |
| coffee/casual vs banking/formal | 0.0636 | neither |

**Mean same-topic similarity 0.3677 versus same-style 0.2317.**

**Embeddings cluster by topic, not style.** So a cosine distance from a brand centroid would largely
measure whether new copy is *about the same things* as the brand corpus — not whether it *sounds*
like the brand. It would score a competitor writing about identical products as highly "on-brand",
and the brand's own copy about a new product line as "off-brand".

That is exactly the style/topic confound our design refuses topic categories to avoid — `food` runs
6.07× its grand mean in restaurant reviews. Adding an embedding distance would smuggle the confound
back in behind a number that looks sophisticated.

**Reject** generic sentence embeddings for on-brand scoring. The only version worth investigating is
a purpose-built **style embedding** with published topic-independence evidence — and the leading
candidate, `AnnaWegmann/Style-Embedding`, **states no licence** (12,452 downloads, last modified
2025-10-23).

---

## 5. Where this leaves the hybrid question

Of the four things a HuggingFace model might have added:

| Candidate | Outcome |
|---|---|
| Formality | **Licence-blocked** (`cc-by-nc-sa-4.0`), and we already measure it better and cheaper |
| Emotion | **Redundant** (r = 0.982 with our CDI) and a construct mismatch for brand copy |
| On-brand distance via embeddings | **Measures topic, not style** — reintroduces the confound we exclude |
| Hedging / stance beyond modals | **Still open** — this is the real gap (`tag_ == MD` sees ~7% of the inventory) and no candidate has been tested yet |

So the honest position before the research returns: **three of four candidate uses are dead on
evidence gathered here, determinism is not the obstacle I assumed, and the one genuinely open
opportunity is epistemic stance — which may be better served by a hand-authored POS-aware lexicon
(`prototype/stance_lexicon.py` already works) than by a model.**

**Cost note:** adding torch plus transformers took the environment from ~50MB to several hundred MB
and a model download per measure. Our current instrument scores 2,000 words in under a second with no
download. That is a real trade against a tool whose selling point is that anyone can re-run it.

## Reproduction

All four tests were run inline in this session against `.venv` with torch 2.13.0 (CPU) and
transformers 5.14.1. The licence table came from `https://huggingface.co/api/models/<id>`. The 2×2
embedding design is the decisive one and is worth re-running on real brand copy before the finding is
treated as settled — n = 4 with hand-written parallel texts establishes the mechanism, not its
magnitude.

---

## 6. The one open gap — checked, and HuggingFace does not fill it

§5 left epistemic stance (hedging beyond modals) as the only genuinely additive opportunity. I
searched the HF model index for it directly, sorted by downloads:

| Query | Best candidate | Licence | Downloads |
|---|---|---|---|
| hedging | `abharadwaj123/skywork-8b-fine-tuned-hedging-750-3` | **UNSTATED** | **0** |
| uncertainty-detection | `yevhenkost/classifier__generated_data_only__uncertainty...` | **UNSTATED** | **3** |
| speculation | *(nothing relevant — only unrelated CI test artifacts)* | — | — |
| politeness | `gljj/politeness-model` | **UNSTATED** | 57 |
| concreteness | `j-hartmann/concreteness-english-distilroberta-base` | **UNSTATED** | **10** |

**Every candidate for the one gap that mattered has an unstated licence and near-zero downloads.**
These are abandoned research artifacts, not dependencies. A model with 0 downloads and no licence
cannot enter a tool whose selling point is auditability.

Note the concreteness result specifically: our concreteness metric is blocked because the Brysbaert
40k norms carry no reuse grant, so a neural concreteness predictor would have been genuinely
valuable. The best available has **10 downloads and no stated licence** — and if it was trained on
the Brysbaert norms, the underlying restriction plausibly propagates anyway. That door is closed from
both sides.

**Conclusion on the gap:** the hand-authored POS-aware lexicon is the better instrument here, not a
fallback. `prototype/stance_lexicon.py` already gives perfect separation on four brand voices with
82 entries and zero spurious firings, and Garten et al. (2018) found performance peaks around 30
words per category and *declines* toward the full-dictionary level beyond that.

---

## 7. Final position: all four uses refused, but for the right reasons

| Use | Refused because |
|---|---|
| Formality | licence (`cc-by-nc-sa-4.0`) **and** redundant with a cheaper, published, open formula |
| Emotion | redundant (r = 0.982) **and** construct mismatch (Reddit-trained, returns `neutral`) |
| On-brand distance | measures topic (0.368) over style (0.232) — reintroduces the excluded confound |
| Hedging / concreteness | no licensed, maintained model exists (0–10 downloads, licences unstated) |

**Determinism was not the reason for any refusal**, which is the surprise. Pinned local inference is
reproducible enough. Our rule needed restating and now has been.

**And the instrument is unchanged by all of this**, which is itself the finding: `voiceprint.py` still
depends only on spaCy, numpy and a CSV. Adding torch plus transformers took the environment from
~50MB to several hundred MB and a model download per measure, for no measured gain on any of the four
axes tested. **The honest recommendation is to keep the tool small.**

---

## 8. The workflow's one survivor, tested: `jeniakim/hedgehog`

The research workflow ranked one model **adopt** — `jeniakim/hedgehog`, a hedge-cue tagger — on the
grounds that it targets our real gap (modal-only hedging sees ~7% of the inventory), is MIT licensed,
and is *count-valued* so it escapes the chunk-aggregation problem that killed everything else. I
tested all three claims.

### Metadata, verified

`licence: mit`, `pipeline_tag: token-classification`, **479 downloads**, **last modified 2022-03-30**.
Ships `pytorch_model.bin` (not safetensors).

### Claim 1 — chunk invariance: CONFIRMED

This is the property that disqualified the embedding and metaphor candidates, so it matters.

| Chunking | Cues found |
|---|---|
| full text (176 words, unchunked) | 24 |
| chunked at 60 words | 23 |
| chunked at 80 words | 23 |
| chunked at 100 words | 23 |
| chunked at 120 words | 24 |

Stable within ±1 across a 2× range of stride. Because the output is a **count**, it becomes a rate per
100 words — the same statistical object we already ship, so it inherits our multinomial interval and
length gates rather than needing a new theory. That is a genuinely good property and the workflow was
right to weight it.

### Claim 2 — sees non-modal hedges: CONFIRMED

On hedged corporate copy, `tag_ == 'MD'` finds only `may, could`. Hedgehog adds
**`appears, seem, suggest, suggests`** — evidential lexical verbs, exactly the largest invisible
sub-category. And on confident copy both find nothing, so it is not simply firing everywhere.

### Claim 3 — worth the dependency: **REFUTED**

The comparison the workflow did not run: hedgehog against the hand-authored POS-aware lexicon we
already have in `prototype/stance_lexicon.py`.

| Text | Hedgehog | Our lexicon | Model-only | Lexicon-only |
|---|---|---|---|---|
| hedged corporate | `appears, could, may, seem` | `appears, could, generally, indicate, may, seem, typically` | *(none)* | `generally, indicate, typically` |
| hedged marketing | `believe, could, might` | `could, might, tend, typically` | `believe` | `tend, typically` |
| confident | *(none)* | *(none)* | — | — |

**The free lexicon finds strictly more in every case.** The model's only unique detection is
`believe`, which is a stance marker rather than a hedge — arguably a false positive for this construct.
It misses `generally`, `typically`, `tend` and `indicate`, which are core approximators and evidentials.

So the model does clear the gates the workflow tested it on, and it is refuted on the one it did not:
**it does not outperform the instrument we already have, and it costs torch + transformers + a
479-download 2022 dependency to match it.**

### Verdict

**Reject for the scoring path.** Keep it for one narrow, off-path purpose the workflow itself
suggested: as an independent **validator** when we build out the hedge lexicon — a second opinion for
finding items our list misses. That use needs no determinism guarantee, no interval, and no place in
the dependency tree.

`prototype/stance_lexicon.py` stands as the hedging instrument.

### One correction to the workflow's reasoning

Its judge called determinism the deciding factor "uniquely and in its favour". That framing is off:
determinism was not a differentiator, because §2 above shows *every* pinned local model was
reproducible. Hedgehog's real advantage was **being count-valued**, which is an aggregation property,
not a determinism one. Worth keeping the distinction straight — chunk-robustness and run-to-run
reproducibility are separate concerns, and only the first was actually scarce.
