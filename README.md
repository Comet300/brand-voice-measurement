# Measuring brand voice without a licensed dictionary

An attempt to build a deterministic, auditable style-measurement instrument for brand copy using
only spaCy, numpy and openly published psycholinguistic research — no proprietary dictionary, no
language model in the scoring path, no network call when scoring.

**The honest headline: it partly works, and the failures are the interesting part.** This repository
is the full record, including the measurements that killed features we wanted to ship.

---

## What works

**The formality axis.** The Categorical-Dynamic Index, published verbatim in an open-access CC-BY
paper (Pennebaker, Chung, Frazee, Lavergne & Beaver 2014, *PLoS ONE* 9(12):e115844):

    CDI = 30 + article + preposition − personal pronoun − impersonal pronoun
              − auxiliary verb − conjunction − adverb − negation

Measured against a licensed LIWC-22 export of the same 12 documents, this reconstructs LIWC's
`Analytic` at **r = 0.9993 per document, Spearman ρ = 1.000** — perfect ranking — with an affine fit
whose RMSE is 0.63 points on a 57-point span.

**Corpus-level agreement with the licensed tool.** On a 2,389-word corpus, scoring with spaCy alone:

| | ours | LIWC-22 | difference |
|---|---|---|---|
| formality (CDI) | 12.25 | 12.63 | **−0.38** |
| `we` / `you` / `i` | 4.77 / 4.31 / 0.00 | 4.78 / 4.32 / 0.00 | ≤0.01 |

**Things the licensed tool cannot do at all.** Passive voice, imperative mood, modality and verbless
fragments, from the dependency parse rather than a word list.

**A passing null test.** Across all 462 balanced splits of one corpus into halves, the instrument
declared the halves different in **6.9%** of cases against a 5% nominal rate. It does not manufacture
differences within a single brand corpus, and it validates the K = 1.26 overdispersion factor on an
independent corpus.

**Uncertainty as a type, not a footnote.** Every metric returns `Estimate | Insufficient`. Below a
variable's length gate the return value *is not a number*, so no rendering layer can display one.

## What does not work

- **Coverage.** LIWC-22 emits 118 variables. **13 reproduce usably**; the ceiling with unlimited text
  is about 20. **81 need the dictionary** — every affect, cognition, social, drives and perception
  category. `research/full_coverage.py` is the audit.
- **Emotion and sentiment.** Not reachable without a psychometric dictionary over a broad vocabulary.
- **The subset is the *affordable* half, not the high-signal half.** At preserving inter-register
  geometry it scores r = 0.629, **beating only 15% of random 14-variable draws**. The length gate
  selects frequent variables (median gate 550 words for punctuation versus 5,892 for everything
  else), and frequent variables cluster.
- **Anything under ~336 words.** Zero of 111 candidate metrics clear their threshold. Taglines,
  buttons and subject lines are not measurable distributionally — ever, not "yet".
- **Individual documents.** In a 12-document corpus, only 3 of 66 pairs were separable. The corpus is
  measurable; the documents are not.
- **Other languages.** Tested on the same 12 documents translated: cross-language agreement is
  **r = 0.255** with the instrument held constant. Romanian marks the definite article as an enclitic
  suffix, so its article rate as tokens is **26× lower** than English while actual definiteness use is
  within 5%. Function-word rates are not a language-independent construct.
- **Neural models.** All four candidate uses refused on measurement, not preference: the popular
  formality model is `cc-by-nc-sa-4.0`; neural emotion correlates **r = 0.982** with our own formality
  index and is Reddit-trained; sentence embeddings cluster by **topic (0.368) over style (0.232)**, so
  a "distance from brand centroid" would score a competitor's copy about the same products as
  on-brand. See `HUGGINGFACE_DECISION.md` and `research/24-huggingface-measured.md`.

## Why not just ask a language model?

Because the measurement has to be independent of the generator. If you generate copy with a model and
score it with a model, you are grading your own homework, and "provably on-brand" collapses.

Beyond that, a model's `formality: 0.55` is a generated token, not a measurement: it is not
reproducible across runs, it changes when a provider updates weights without announcement, it carries
no confidence interval, and it never refuses — it will happily score a three-word tagline where
nothing is statistically measurable. And you cannot show anyone *why* it said 0.55.

The distinction that survived the evidence is narrower than "no neural networks": **no provider API in
the scoring path; pinned local weights are acceptable.** Determinism turned out not to be the
obstacle — thread counts 1/2/4/8 were bit-identical and batch-size perturbation was 7.6e-06. This
project already ships a neural model, since spaCy's tagger is one.

---

## Layout

| path | what |
|---|---|
| `THE_TOOL.md` | **start here** — what the instrument is, the complete feature set with every length gate |
| `BRAND_VOICE_ARCHITECTURE.md` | approach, diagrams, per-metric extraction rules |
| `BRAND_VOICE_METRICS.md` | metric definitions, three claim tiers, the refusal list, validation protocol |
| `BRAND_VOICE_DESIGN.md` | licensing position, module structure, build phases, kill criteria |
| `BRAND_VOICE_CAPABILITIES.md` | capability boundary by corpus size, hard limits, reading list |
| `EXPANSION_PLAN.md` | what to add, and what was refuted when measured |
| `HUGGINGFACE_DECISION.md` | the neural-model evaluation |
| `prototype/voiceprint.py` | the working instrument |
| `research/` | ~100 notes and ~50 reproducible scripts behind every number |
| `research/nreq_table.md` | the authoritative per-variable length gates |
| `research/25-spacy-proposal-tested.md` | the LIWC-agreement, cross-lingual and coverage measurements |

## Running it

```bash
python -m venv .venv && .venv/bin/pip install spacy numpy 'click>=8.0' openpyxl
.venv/bin/python -m spacy download en_core_web_sm
.venv/bin/python scripts/fetch_norms.py        # register anchors, not redistributed here

.venv/bin/python prototype/voiceprint.py --test              # 6 regression tests
.venv/bin/python prototype/voiceprint.py yourfile.txt
.venv/bin/python prototype/voiceprint.py --compare a.txt b.txt
```

`pip install spacy` alone yields a broken import — typer no longer depends on click, so pin
`click>=8.0` explicitly.

## What is not in this repository, and why

- **The 12-document corpus and its LIWC-22 export.** Stimulus material for a live study; publishing
  it would contaminate the study. The four scripts that need it say so when run.
- **LIWC's published norm workbook.** Openly downloadable with no stated licence — `scripts/fetch_norms.py`
  fetches it rather than redistributing it.
- **Source PDFs and their extracted text.** Third-party copyright.
- **No LIWC dictionary, in any form.** Never used, never reconstructed from a leaked copy.

## Licensing position

No LIWC dependency, by necessity: the LIWC-22 EULA forbids products built around it. Notably, the
project's conclusion was **not to acquire a licence** — as a non-licensee the exposure is a weak
copyright question about an artifact never touched; as a licensee it becomes an accepted contractual
prohibition, and comparison-as-benchmark is itself barred. See `BRAND_VOICE_DESIGN.md`.

This repository's own code is MIT. The research notes quote published papers briefly, with
attribution, for commentary.

## Honest positioning

Not "a brand voice tool." Explainable, auditable, version-stable style measurement with confidence
intervals and refusals — useful where an approval decision must be justified and "the model said so"
is not acceptable. That is narrower than the obvious pitch, and it is what this architecture is
actually good at.

Two costs stated up front: weaker concurrent validity by the field's own standard (Humphreys & Wang
2018 say to benchmark against an existing dictionary; the EULA bars exactly that), and **the premise
is untested on long-form copy** — the only study measuring whether brand copy predicts perceived brand
personality found R² ≈ 0.10, the weakest of three signals, on 14-word tweets.
