# 05 — spaCy Linguistic Processing Layer: Capabilities Research

Research date: **2026-07-30**. All version claims below were established by opening live
sources on that date (PyPI JSON API, GitHub API, spacy.io, context7) **and** by installing
spaCy into a throwaway venv on this machine and running probe scripts. Nothing here is
answered from model memory.

Verification environment (this machine, verified):
- macOS darwin 25.5.0, arm64, 16 CPUs.
- Python 3.12.11 (pyenv). Venv at `/tmp/spv`.
- spaCy **3.8.14** + `en_core_web_sm` **3.8.0** installed and exercised.

Legend used throughout:
- **[VERIFIED-LOCAL]** — I ran it here and observed the output.
- **[SOURCE]** — a source I opened states it.
- **[INFERENCE]** — my reasoning, not stated by any source.
- **[UNKNOWN]** — I tried to establish it and could not.

---

## 1. CURRENT VERSION AND INSTALL STORY

### 1.1 Latest release

**spaCy 3.8.14, uploaded 2026-03-29T10:40:07Z.** [SOURCE: `https://pypi.org/pypi/spacy/json`,
`info.version`]

Release cadence observed from the PyPI `releases` map (upload dates, verbatim):

| version | upload date |
|---|---|
| 3.8.0 | 2024-09-11 |
| 3.8.7 | 2025-05-23 |
| 3.8.8 | 2025-11-07 |
| 3.8.9 | 2025-11-13 |
| 3.8.10 | 2025-11-17 |
| 3.8.11 | 2025-11-17 |
| 3.8.12 | 2026-03-23 |
| 3.8.13 | 2026-03-23 |
| 3.8.14 | 2026-03-29 |

### 1.2 There is no spaCy 4.x — this is the single most important version fact

The only 4.x artifacts on PyPI are **pre-releases**: `4.0.0.dev1` (2023-06-23),
`4.0.0.dev2` (2024-01-25), `4.0.0.dev3` (2024-04-22). [SOURCE: PyPI releases map]

**No 4.0.0.dev has been published in over two years** (last: 2024-04-22, i.e. ~27 months
before today). Meanwhile 3.8.x is still receiving releases (three in March 2026).
[SOURCE: PyPI releases map]

GitHub confirms: the six most recent GitHub releases of `explosion/spaCy` are all
`release-v3.8.x`, all with `prerelease=false`. `v4` and `v5` branches **exist** but have
produced no release. [SOURCE: `gh api repos/explosion/spaCy/releases`,
`gh api repos/explosion/spaCy/branches`]

`explosion/spaCy` repo health: **33,785 stars, 229 open issues, pushed 2026-05-19,
archived=false, license MIT.** [SOURCE: `gh api repos/explosion/spaCy`]

**Design implication:** pin to `spacy>=3.8,<3.9`. Do not design for a 4.x API. The task
brief warned "any 4.x" might exist — it does not, as of 2026-07-30. [VERIFIED-LOCAL +
SOURCE]

### 1.3 Python version support — 3.12 is fully supported

`requires_python` on the spaCy 3.8.14 sdist/wheel metadata is verbatim:

```
<3.15,>=3.9
```

[SOURCE: `https://pypi.org/pypi/spacy/json`, `info.requires_python`]

Trove classifiers list Python **3.9, 3.10, 3.11, 3.12, 3.13, 3.14**. [SOURCE: same]

License: **MIT** (`info.license` == `MIT`, plus classifier
`License :: OSI Approved :: MIT License`). Development Status ::
5 - Production/Stable. [SOURCE: same]

**Python 3.12.11 works.** [VERIFIED-LOCAL] `pip install spacy` into a 3.12.11 venv
resolved and installed 3.8.14, and after the fix in §1.4 `import spacy` succeeded:
`spacy 3.8.14 / py 3.12.11`.

### 1.4 ***LIVE INSTALL BREAKAGE*** — `pip install spacy` is broken today without a `click` pin

This is a real, reproducible, today-only-if-you-are-unlucky defect that I hit on the first
install attempt. **[VERIFIED-LOCAL]**

A clean `python3.12 -m venv` + `pip install spacy` produced a working-looking install that
**crashes on `import spacy`**:

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "/tmp/spv/lib/python3.12/site-packages/spacy/__init__.py", line 18, in <module>
    from .cli.info import info  # noqa: F401
  File "/tmp/spv/lib/python3.12/site-packages/spacy/cli/__init__.py", line 4, in <module>
    from . import download as download_module  # noqa: F401
  File "/tmp/spv/lib/python3.12/site-packages/spacy/cli/download.py", line 21, in <module>
    from ._util import SDIST_SUFFIX, WHEEL_SUFFIX, Arg, Opt, app
  File "/tmp/spv/lib/python3.12/site-packages/spacy/cli/_util.py", line 18, in <module>
    from click import NoSuchOption
ModuleNotFoundError: No module named 'click'
```

Root cause, established by inspection: **spaCy declares `typer<1.0.0,>=0.3.0` and relies on
`typer` to transitively pull in `click`, but `typer` 0.27.0 dropped its `click`
dependency.** [VERIFIED-LOCAL]

- spaCy's declared requirement, read from installed metadata: `typer<1.0.0,>=0.3.0`.
  It does **not** name `click` at all. [VERIFIED-LOCAL: `importlib.metadata.requires('spacy')`]
- `spacy/cli/_util.py` line 18 does `from click import NoSuchOption`. [VERIFIED-LOCAL]
- typer's own `requires_dist`, per PyPI, by version: [SOURCE: `https://pypi.org/pypi/typer/<v>/json`]

  | typer | click requirement |
  |---|---|
  | 0.15.4 | `click<8.2,>=8.0.0` |
  | 0.19.2 | `click>=8.0.0` |
  | 0.20.0 | `click>=8.0.0` |
  | **0.27.0** | **NO CLICK DEP** |

- typer 0.27.0 is the current latest. [SOURCE: `https://pypi.org/pypi/typer/json`]

Fix confirmed working: `pip install click` → `import spacy` succeeds. [VERIFIED-LOCAL]

**Design implication (high confidence):** our dependency manifest must pin `click`
explicitly (e.g. `click>=8.0`) or pin `typer<0.27`. Do not rely on the transitive chain.
This affects reproducibility of a fresh install *today*.

[UNKNOWN] Whether Explosion has an open issue/fix for this. I did not search their issue
tracker for it specifically, so I cannot say whether 3.8.15 will fix it.

### 1.5 Model packages: sizes, accuracy, speed

Models are **not on PyPI**; they are GitHub release assets of `explosion/spacy-models`.
All numbers below are quoted from the release bodies and asset metadata.
[SOURCE: `gh api repos/explosion/spacy-models/releases/tags/<tag>`]

The latest English core models are **all 3.8.0, published 2024-09-30**. There is no 3.8.1+
for sm/md/lg/trf. [SOURCE: full tag listing via `gh api .../releases?per_page=100 --paginate`]

| package | version | asset bytes (.whl) | asset MiB | "Model size" (release body) | vectors |
|---|---|---|---|---|---|
| `en_core_web_sm` | 3.8.0 | 12,806,118 | 12.2 | **12 MB** | 0 keys, 0 unique, 0 dim |
| `en_core_web_md` | 3.8.0 | 33,480,380 | 31.9 | **31 MB** | 684,830 keys, 20,000 unique, 300 dim |
| `en_core_web_lg` | 3.8.0 | 400,658,291 | 382.1 | **382 MB** | 684,830 keys, 342,918 unique, 300 dim |
| `en_core_web_trf` | 3.8.0 | 457,421,864 | 436.2 | **436 MB** | 0 keys, 0 unique, 0 dim |

All four declare `spaCy: >=3.8.0,<3.9.0`, License **MIT**, Author **Explosion**.
[SOURCE: release bodies]

Accuracy table, verbatim from the four release bodies:

| metric | sm | md | lg | trf |
|---|---|---|---|---|
| TOKEN_ACC | 99.86 | 99.86 | 99.86 | 99.86 |
| TOKEN_P | 99.57 | 99.57 | 99.57 | 99.57 |
| TOKEN_R | 99.58 | 99.58 | 99.58 | 99.58 |
| TOKEN_F | 99.57 | 99.57 | 99.57 | 99.57 |
| TAG_ACC | 97.29 | 97.31 | 97.38 | **98.12** |
| SENTS_P | 92.01 | 92.14 | 92.03 | **94.11** |
| SENTS_R | 89.39 | 89.17 | 89.24 | **83.63** |
| SENTS_F | **90.68** | 90.63 | 90.62 | 88.56 |
| DEP_UAS | 91.77 | 91.84 | 92.04 | **95.19** |
| DEP_LAS | 89.92 | 89.98 | 90.21 | **93.84** |
| ENTS_P | 84.30 | 84.40 | 85.21 | **89.73** |
| ENTS_R | 84.36 | 85.07 | 85.87 | **90.13** |
| ENTS_F | 84.33 | 84.73 | 85.54 | **89.93** |

**Three non-obvious readings of this table, all decision-relevant:**

1. **TOKEN_ACC is identical (99.86) across all four.** All four share the same rule-based
   tokenizer; the statistical model does not change tokenization. [SOURCE: table]
   [INFERENCE] So our divergence-from-LIWC problem (§8) is *not* fixable by buying a
   bigger model.
2. **sm → lg buys almost nothing for our metrics.** TAG_ACC +0.09, DEP_LAS +0.29,
   SENTS_F −0.06 — for 382 MB instead of 12 MB. The only real lg/md gain is word vectors,
   which a LIWC-style dictionary tool does not need. [SOURCE: table] [INFERENCE on the
   "not needed" part]
3. **trf has the WORST sentence recall (SENTS_R 83.63 vs sm's 89.39), and the worst
   SENTS_F (88.56 vs sm's 90.68).** [SOURCE: table] This matters enormously to us: our
   words-per-sentence metric depends on sentence segmentation. Buying the 436 MB
   transformer model would make our WPS metric *worse* while making dependency parsing
   better (DEP_LAS 93.84 vs 89.92). [INFERENCE on the tradeoff framing]

**Speed / words-per-second: [UNKNOWN from sources.]** The release bodies contain no
throughput figures. `https://spacy.io/models/en` renders "Unable to load model details
from GitHub" for all four packages and contains no speed column [SOURCE: WebFetch of that
page]. `https://spacy.io/usage/processing-pipelines` states no words-per-second numbers
[SOURCE: WebFetch]. I measured throughput myself instead — see §2.6.

### 1.6 The `en_core_web_hftrf` model — a trap worth knowing about

There **is** a newer English model release: `en_core_web_hftrf-3.8.1`, published
**2026-03-20**. It is the newest English release by 18 months. Release body, verbatim:

> Repackaged English transformer pipeline (roberta-base) for use with
> `spacy-transformers>=1.4.0` and `spacy>=3.8.0`.
>
> This is the `en_core_web_trf` 3.6.1 model with:
> - Transformer weights converted from torch pickle to safetensors format
> - Updated dependency pins for spacy 3.8.x and spacy-transformers 1.4.x
> - Renamed to `en_core_web_hftrf` to avoid conflicts with the official model

[SOURCE: `gh api repos/explosion/spacy-models/releases/tags/en_core_web_hftrf-3.8.1`]

Asset: `en_core_web_hftrf-3.8.1-py3-none-any.whl`, 460,326,531 bytes (439.0 MiB).
It is **not** installable via `python -m spacy download`; the body gives a direct wheel URL:

```bash
pip install https://github.com/explosion/spacy-models/releases/download/en_core_web_hftrf-3.8.1/en_core_web_hftrf-3.8.1-py3-none-any.whl
```

**Caution [INFERENCE]:** it is built from `en_core_web_trf` **3.6.1**, i.e. an older
underlying model than `en_core_web_trf` 3.8.0. It is a safetensors-compat repackage, not
an accuracy upgrade. Its accuracy scores are [UNKNOWN] — the release body has no accuracy
table. Do not reach for it unless a torch-pickle/safetensors security policy forces it.

### 1.7 How models are installed and pinned

Installation command, verbatim from every release body:

```bash
pip install spacy
python -m spacy download en_core_web_sm
```

[VERIFIED-LOCAL] `python -m spacy download en_core_web_sm` worked, downloading
`en_core_web_sm-3.8.0-py3-none-any.whl (12.8 MB)` and reporting
`Successfully installed en-core-web-sm-3.8.0`.

[VERIFIED-LOCAL] `python -m spacy validate` output:

```
================ Installed pipeline packages (spaCy v3.8.14) ================
ℹ spaCy installation: /tmp/spv/lib/python3.12/site-packages/spacy

NAME             SPACY            VERSION
en_core_web_sm   >=3.8.0,<3.9.0   3.8.0   ✔
```

**Pinning recommendation for reproducibility [INFERENCE, based on the mechanics above]:**
`python -m spacy download` is *not* reproducible — it resolves "compatible latest" against
a compatibility table fetched at runtime (note the `Loading compatibility table...` line
above). For a reproducible build, put the direct wheel URL in the manifest:

```
en_core_web_sm @ https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl
```

Checksums are published in the release bodies and should be recorded. For
`en_core_web_sm-3.8.0`:
- `.tar.gz`: `14a2f31bc476af87019819ea8c9948fabdfd473a442edd6b1cba62bf0c2c0f55`
- `.whl`: `1932429db727d4bff3deed6b34cfc05df17794f4a52eeb26cf8928f7c1a0fb85`

[SOURCE: release body]

---

## 2. PIPELINE ARCHITECTURE

### 2.1 The built-in components and what each creates

Verbatim overview table from `https://spacy.io/usage/processing-pipelines`
(Name / Component / Creates / Description): [SOURCE]

| Name | Component | Creates | Description |
|---|---|---|---|
| tokenizer | `Tokenizer` | `Doc` | "Segment text into tokens." |
| tagger | `Tagger` | `Token.tag` | "Assign part-of-speech tags." |
| parser | `DependencyParser` | `Token.head`, `Token.dep`, `Doc.sents`, `Doc.noun_chunks` | "Assign dependency labels." |
| ner | `EntityRecognizer` | `Doc.ents`, `Token.ent_iob`, `Token.ent_type` | "Detect and label named entities." |
| lemmatizer | `Lemmatizer` | `Token.lemma` | "Assign base forms." |
| textcat | `TextCategorizer` | `Doc.cats` | "Assign document labels." |
| custom | custom components | `Doc._.xxx`, `Token._.xxx`, `Span._.xxx` | "Assign custom attributes, methods or properties." |

Important structural note, verbatim in substance from the same page: the tokenizer "isn't
part of the regular pipeline" and does not appear in `nlp.pipe_names`, because it converts
a text string into a `Doc` rather than taking a `Doc`. [SOURCE]

Registered factory string names (for `nlp.add_pipe`), from the same page: `tagger`,
`parser`, `ner`, `entity_linker`, `entity_ruler`, `textcat`, `textcat_multilabel`,
`lemmatizer`, `trainable_lemmatizer`, `morphologizer`, `attribute_ruler`, `senter`,
`sentencizer`, `tok2vec`, `transformer`. [SOURCE]

Per-component API detail from context7 (`/websites/spacy_io`):

- **Morphologizer** — "A trainable pipeline component to predict morphological features and
  coarse-grained POS tags following the Universal Dependencies UPOS and FEATS annotation
  guidelines." Assigned attributes: "Predictions are saved to `Token.morph` and
  `Token.pos`." [SOURCE: context7 → https://spacy.io/api/morphologizer]
- **Sentencizer** — "Pipeline component for rule-based sentence boundary detection… By
  default, sentence segmentation is performed by the `DependencyParser`, so the
  `Sentencizer` lets you implement a simpler, rule-based strategy that doesn't require a
  statistical model to be loaded." Assigns `Token.is_sent_start`; sentences via `Doc.sents`.
  Config settings: `punct_chars` (default `None`), `overwrite` (default `False`, v3.2),
  `scorer`. [SOURCE: context7 → https://spacy.io/api/sentencizer]
- **Lemmatizer** — configured with a `mode` setting, e.g. `config = {"mode": "rule"}`.
  [SOURCE: context7 → https://spacy.io/api/lemmatizer]

### 2.2 ***THE ENGLISH PIPELINE HAS NO MORPHOLOGIZER*** — critical for us

[VERIFIED-LOCAL] `nlp.pipe_names` and `nlp.component_names` for `en_core_web_sm` 3.8.0:

```
PIPE_NAMES:      ['tok2vec', 'tagger', 'parser', 'attribute_ruler', 'lemmatizer', 'ner']
COMPONENT_NAMES: ['tok2vec', 'tagger', 'parser', 'senter', 'attribute_ruler', 'lemmatizer', 'ner']
DISABLED:        ['senter']
```

This matches the release bodies exactly for all four English models: [SOURCE]
- Default Pipeline: `tok2vec`, `tagger`, `parser`, `attribute_ruler`, `lemmatizer`, `ner`
  (trf substitutes `transformer` for `tok2vec`)
- Components: same **plus `senter`** (trf has no `senter`)

**There is no `morphologizer` in any English model.** So `token.pos_` and `token.morph`
are produced by the **rule-based `attribute_ruler`** mapping from the fine-grained
`token.tag_`, not by a statistical morphologizer.

spaCy's own docs confirm the mechanism: "spaCy can assign morphological features through a
rule-based approach, which uses the **token text** and **fine-grained part-of-speech
tags**" to produce coarse POS plus features; and the `AttributeRuler` can "map
**fine-grained tags** to **coarse-grained tags** for languages without statistical
morphologizers." [SOURCE: https://spacy.io/usage/linguistic-features]

**Consequences [INFERENCE, but tightly grounded]:**
- `token.pos_` in English is a *deterministic function of* `token.tag_`. It carries no
  independent information. Do not treat POS and TAG as two independent signals.
- `token.morph` in English is likewise tag-derived and therefore **coarser and less
  reliable than in languages with a real morphologizer**. Treat English `morph` as a
  convenience view over `tag_`, not as a separate annotation layer.
- The published `TAG_ACC` (97.29 for sm) is therefore also effectively the ceiling on POS
  and morph accuracy for English. There is no separate `POS_ACC`/`MORPH_ACC`/`LEMMA_ACC`
  in the English release bodies — I looked; those rows are simply absent. [SOURCE: release
  bodies] So **POS_ACC, MORPH_ACC and LEMMA_ACC for the English models are [UNKNOWN].**

### 2.3 Dependencies between components — measured, not guessed

[VERIFIED-LOCAL] `nlp.analyze_pipes(pretty=False)` on `en_core_web_sm`:

```
tok2vec            assigns=['doc.tensor']                                             requires=[]
tagger             assigns=['token.tag']                                              requires=[]
parser             assigns=['token.dep','token.head','token.is_sent_start','doc.sents'] requires=[]
attribute_ruler    assigns=[]                                                          requires=[]
lemmatizer         assigns=['token.lemma']                                             requires=[]
ner                assigns=['doc.ents','token.ent_iob','token.ent_type']               requires=[]
PROBLEMS: {'tok2vec': [], 'tagger': [], 'parser': [], 'attribute_ruler': [], 'lemmatizer': [], 'ner': []}
```

**GOTCHA [VERIFIED-LOCAL]: `analyze_pipes` reports `attribute_ruler` as `assigns=[]` and
every component as `requires=[]`.** This is misleading and must not be used as the source
of truth for ordering. In reality:
- `attribute_ruler` *is* what sets `token.pos_` and `token.morph` in English (§2.2), yet
  declares nothing.
- `lemmatizer` in rule mode *does* need POS. spaCy's docs state it plainly: rule-based
  lemmatization "requires `Token.pos` to be set by a previous component."
  [SOURCE: https://spacy.io/usage/linguistic-features]
- I confirmed the declared-requirement gap: a bare `spacy.blank("en")` +
  `lemmatizer(mode="rule")` reports `requires: []` and `problems: {}` — spaCy does **not**
  warn you. [VERIFIED-LOCAL]

The true dependency chain for English, reconstructed from the above [INFERENCE, grounded]:

```
tokenizer ──> tok2vec ──> tagger ──> attribute_ruler ──> lemmatizer
                    \                  (tag→pos, tag→morph)   (needs pos)
                     \──> parser  (dep, head, is_sent_start, sents, noun_chunks)
                      \──> ner
```

- `tagger`, `parser`, `ner` each consume `doc.tensor` from `tok2vec` (they are listeners).
  [INFERENCE from `tok2vec assigns doc.tensor` + spaCy's tok2vec-listener architecture]
- `attribute_ruler` consumes `token.tag` and produces `pos`/`morph`.
- `lemmatizer` consumes `token.pos`.
- `doc.noun_chunks` requires the parser.
- `doc.sents` requires parser **or** senter **or** sentencizer.

**Practical rule [INFERENCE]: you cannot excise `attribute_ruler` if you want `pos_`,
`morph`, or correct lemmas — even though `analyze_pipes` implies it contributes nothing.**

[VERIFIED-LOCAL] `doc.has_annotation(...)` on a full-pipeline doc returns `True` for all of
`DEP, TAG, POS, LEMMA, MORPH, SENT_START, ENT_IOB` — a good runtime assertion to use.

### 2.4 Disabling vs excluding components

Verbatim distinction from `https://spacy.io/usage/processing-pipelines`: [SOURCE]

- **Disable** — the component and its data load with the pipeline, "but it will be disabled
  by default and not run as part of the processing pipeline." Re-enable with
  `nlp.enable_pipe`. On save, "the disabled component will be included but disabled by
  default."
- **Exclude** — "Don't load the component and its data with the pipeline," and afterwards
  "there will be no reference to the excluded component."
- v3.0 semantics change: `disable` now means load-but-disable; not loading at all is the
  new `exclude` argument.
- `enable=` on `spacy.load()`: "If `enable` is set, all components except for those in
  `enable` are disabled." Conflicting `enable`/`disable` entries raise an error.
- `nlp.select_pipes` is a context manager; components are "restored automatically" at the
  end of the `with` block, and it also returns an object with a `restore()` method.
- `nlp.pipe(..., disable=...)` disables components only for that call.
- Inspection: `nlp.pipeline`, `nlp.pipe_names`, `nlp.components` ("including disabled
  components"), `nlp.component_names`, `nlp.disabled`.
- Modification: `remove_pipe`, `rename_pipe`, `replace_pipe`.
- **`nlp.disable_pipes` is not documented on that page; the documented shortcut is
  `nlp.select_pipes`.** [SOURCE] [INFERENCE: `disable_pipes` is legacy; prefer
  `select_pipes` or load-time `exclude`.]

The docs explicitly cite our exact case: "`en_core_web_sm` ships both `parser` and
`senter`, but the `senter` is disabled by default." [SOURCE] — matching my
`DISABLED: ['senter']` observation. [VERIFIED-LOCAL]

[VERIFIED-LOCAL] Excluding works as documented, and `enable_pipe("senter")` turns the
shipped-but-disabled senter on:

```python
n4 = spacy.load("en_core_web_sm",
                exclude=["parser","ner","lemmatizer","attribute_ruler","tagger"])
n4.enable_pipe("senter")
# n4.pipe_names == ['tok2vec', 'senter']
```

### 2.5 `nlp.pipe` batching and `n_process`

Verbatim from `https://spacy.io/usage/processing-pipelines`: [SOURCE]

- "the statistical models are usually more efficient if you let them work on batches of texts."
- `nlp.pipe` "takes an iterable of texts and yields processed `Doc` objects," and "The
  batching is done internally."
- It "returns a generator that yields `Doc` objects – not a list," so wrap in `list()`.
- `as_tuples=True`: input becomes `(text, context)` tuples, output `(doc, context)` tuples
  — "useful for carrying metadata into custom attributes." [INFERENCE: this is exactly how
  we should carry a document ID / brand ID alongside each text.]
- Multiprocessing via the `n_process` option on `nlp.pipe`.
- "starting many processes with multiprocessing can add a lot of overhead," and "the
  default start method `spawn` used in macOS/OS X (as of Python 3.8) and in Windows can be
  slow for larger models" — "because the model data is copied in memory for each new
  process."
- "for shorter tasks, especially with `spawn`, fewer processes with a larger batch size can
  be faster." "The optimal `batch_size` setting will depend on the pipeline components, the
  length of your documents," process count, and available memory.
- GPU: "Multiprocessing is not generally recommended on GPU because RAM is too limited,"
  and if attempted "it is only possible using `spawn` due to limitations in CUDA."
- Transformers: "In Linux, transformer models may hang or deadlock with multiprocessing due
  to an issue in PyTorch." Workarounds given: use `spawn` instead of `fork`, or
  `torch.set_num_threads(1)` before loading models.

### 2.6 ***MEASURED THROUGHPUT*** — real numbers from this machine

No source I opened publishes words-per-second for the 3.8 models, so I measured. All runs:
macOS arm64, 16 CPUs, Python 3.12.11, spaCy 3.8.14, `en_core_web_sm` 3.8.0, best-of-N
timing via `nlp.pipe`. [VERIFIED-LOCAL]

**Run A — synthetic repeated marketing copy** (30 docs × 2,000 tokens = 60,000 tokens):

| configuration | best tok/s |
|---|---|
| full sm pipeline | 8,442 |
| full sm, `batch_size=8` | 8,157 |
| full sm, `batch_size=256` | 8,508 |
| full sm, `n_process=4, batch_size=8` | 7,822 |
| full sm, `n_process=8, batch_size=8` | 7,676 |
| `exclude=["ner"]` | 14,794 |
| `exclude=["ner","lemmatizer","attribute_ruler"]` | 17,491 |
| senter only (`['tok2vec','senter']`) | 21,501 |
| `blank("en")` + `sentencizer` | 3,100,461 |
| tokenizer only (`blank("en")`) | 9,613,138 |

**Run B — 30 *distinct* generated docs** (~38,953 tokens, to defeat caching):

| configuration | best tok/s |
|---|---|
| full sm pipeline | 8,837 |
| full sm, `n_process=4` | 8,705 |
| `exclude=["ner"]` | 14,706 |
| `exclude=["ner","lemmatizer","attribute_ruler"]` | 17,369 |
| senter only | 21,547 |
| `blank("en")` + `sentencizer` | 2,904,466 |
| tokenizer only | 7,446,924 |

**Run C — REAL PROSE** (81 chunks of the local LIWC corpus, 46,191 tokens). *These are the
numbers to plan with:*

| configuration | best tok/s |
|---|---|
| full sm pipeline | **8,646** |
| `blank("en")` + `sentencizer` | **383,293** |
| tokenizer only | **437,589** |

**Reading these numbers:**

1. **Full `en_core_web_sm` on real prose: ~8,600 tokens/sec single-process on an M-series
   Mac.** Stable across all three corpora (8,442 / 8,837 / 8,646), so this is a trustworthy
   planning figure. [VERIFIED-LOCAL]
2. **The tokenizer-only and sentencizer numbers in runs A and B (millions of tok/s) are
   inflated by spaCy's tokenizer cache**, because my synthetic vocab was small. On real
   prose the same configs drop to ~437k and ~383k tok/s — a 17x correction. **Do not quote
   the run A/B tokenizer numbers.** [VERIFIED-LOCAL; the run-C comparison is the evidence.]
   [INFERENCE: the cache is per-word-type, so throughput on tokenizer-bound workloads
   depends on type/token ratio.]
3. **`n_process` made things SLOWER, every time** (7,676–8,705 vs 8,442–8,837 baseline).
   On macOS `spawn` with a 12 MB model and 16 CPUs, the copy-and-IPC overhead exceeds the
   gain at this corpus size. This directly corroborates the docs' `spawn` warning.
   [VERIFIED-LOCAL] [INFERENCE: `n_process` may still win for much larger corpora; I did
   not find the crossover point — that is [UNKNOWN].]
4. **`batch_size` barely mattered** (8,157–8,508 across 8→256). Not a useful tuning knob
   for this pipeline/document shape. [VERIFIED-LOCAL]
5. **Excluding components is the real speed lever:**
   - drop `ner` → **~1.7x** (8.6k → 14.7k)
   - drop `ner`+`lemmatizer`+`attribute_ruler` → **~2.0x** (8.6k → 17.4k)
   - senter-only → **~2.5x** (8.6k → 21.5k)
   - rule-based sentencizer, no statistical model at all → **~44x** on real prose
     (8.6k → 383k)
   [VERIFIED-LOCAL]

**[VERIFIED-LOCAL] `n_process` gotcha on macOS:** `nlp.pipe(..., n_process=4)` called at
module level crashed with:

```
RuntimeError:
        An attempt has been made to start a new process before the
        current process has finished its bootstrapping phase.
        ...
            if __name__ == '__main__':
                freeze_support()
```

Because macOS uses `spawn`, **any code path using `n_process` must be inside an
`if __name__ == "__main__":` guard** (or otherwise import-safe). This will bite us if
`n_process` is exposed from a library entry point that a notebook or a web worker imports.

---

## 3. WHAT spaCy DOES THAT A LIWC-STYLE DICTIONARY COUNT CANNOT

A LIWC-style dictionary is a bag-of-words counter: it maps surface forms to categories and
sums. It has no notion of sentence, structure, or grammatical role. The LIWC-22 manual
confirms the model: "if the word cried is found in the target text, each of these 10
subdictionary scale scores will be incremented." [SOURCE:
`LIWC-22Manual-DevelopmentandPsychometrics.txt`, lines 204–211]

Below, each spaCy capability that adds information a dictionary cannot produce, with the
concrete access pattern. All access patterns were executed here. [VERIFIED-LOCAL]

### 3.1 Sentence segmentation → correct words-per-sentence

**Why a dictionary cannot do this:** WPS requires knowing sentence *boundaries*. LIWC does
list `WPS` — "Words per sentence / Average words per sentence" [SOURCE: LIWC-22 manual line
444] — but it derives it from punctuation heuristics ("End of sentence markers and
hyphens" is a whole section of the 2001 manual, lines 339, 352–363). Punctuation-only
segmentation fails on marketing copy: headlines with no terminal period, bullet fragments,
em-dashes, "Ready to start?" fragments.

Access pattern:
```python
sents = list(doc.sents)                       # Iterator[Span]
n_sents = len(sents)
token.is_sent_start                           # bool per token
doc.has_annotation("SENT_START")              # guard before trusting doc.sents
```

spaCy offers **four** options, verbatim from `https://spacy.io/usage/linguistic-features`:
[SOURCE]
1. Dependency parser — "provides the most accurate sentence boundaries based on full
   dependency parses."
2. `SentenceRecognizer` (`senter`) — "a simpler and faster alternative to the parser that
   only sets sentence boundaries."
3. `Sentencizer` — "sets sentence boundaries using a customizable list of sentence-final
   punctuation."
4. Custom function writing to `Token.is_sent_start`.

Stated tradeoff, verbatim: "The recall for the `senter` is typically slightly lower than
for the parser", which is "better at predicting sentence boundaries when punctuation is not
present." Also: boundaries can only be set "**before** a document is parsed", and the
parser "respects already set boundaries." [SOURCE]

[INFERENCE, important] Option 3 (`Sentencizer`) is *the same class of algorithm LIWC uses*
— punctuation lookup. If we want a WPS metric that is better than LIWC's, we must use the
parser (or `senter`), not the sentencizer. That costs us the 44x speed factor from §2.6.
This is a genuine, quantified design tradeoff.

[VERIFIED-LOCAL] Concrete case where this matters: `"Ever wondered why"` (no terminal
punctuation) is correctly returned as one sentence by the parser.

### 3.2 POS and fine-grained tags

Access pattern:
```python
token.pos_    # coarse UPOS: VERB, NOUN, AUX, PRON, ADJ, ADV, DET, ADP, PART, INTJ, SCONJ, CCONJ, NUM, PUNCT, SYM, PROPN, X
token.tag_    # fine-grained PTB: VB, VBD, VBG, VBN, VBP, VBZ, MD, NN, NNS, NNP, PRP, PRP$, JJ, RB, TO, UH, WP, WRB, ...
token.pos     # int hash
```

The 49-value tagger label set is published in the release bodies, verbatim: `$`, `''`, `,`,
`-LRB-`, `-RRB-`, `.`, `:`, `ADD`, `AFX`, `CC`, `CD`, `DT`, `EX`, `FW`, `HYPH`, `IN`, `JJ`,
`JJR`, `JJS`, `LS`, `MD`, `NFP`, `NN`, `NNP`, `NNPS`, `NNS`, `PDT`, `POS`, `PRP`, `PRP$`,
`RB`, `RBR`, `RBS`, `RP`, `SYM`, `TO`, `UH`, `VB`, `VBD`, `VBG`, `VBN`, `VBP`, `VBZ`,
`WDT`, `WP`, `WP$`, `WRB`, `XX`, `_SP`, and a backtick. [SOURCE: en_core_web_sm-3.8.0
release body, "Label Scheme"] (trf's set has 48 — it lacks `_SP`.)

**What a dictionary cannot do:** disambiguate homographs by role. [VERIFIED-LOCAL]
examples from my probes:
- `"ship"` in `"We ship worldwide"` → `pos=VERB tag=VBP`. In `"the ship"` it would be a
  noun. A dictionary counting "ship" cannot tell these apart.
- `"Free shipping on all orders."` → root is `shipping/NN`, i.e. a **verbless fragment**.
  A dictionary sees a normal sentence; spaCy sees no finite verb. This is exactly the
  signal a brand-voice tool wants ("we write in fragments").
- `"do"` in `"don't"` → `pos=AUX tag=VBP`, distinguishable from lexical `do`.

**Caveat (§2.2):** in English `pos_` is derived from `tag_` by `attribute_ruler`, so these
are one signal, not two.

### 3.3 Morphological features

Access pattern (all [VERIFIED-LOCAL]):
```python
str(token.morph)          # 'Mood=Ind|Number=Sing|Person=3|Tense=Past|VerbForm=Fin'
token.morph.get("Tense")  # ['Past']   -> ALWAYS A LIST, [] when absent
token.morph.to_dict()     # {'Mood':'Ind','Number':'Sing',...}
```

Observed feature values on `"She was writing letters. We do not agree."` [VERIFIED-LOCAL]:

| token | `str(token.morph)` | `.get("Tense")` |
|---|---|---|
| She | `Case=Nom\|Gender=Fem\|Number=Sing\|Person=3\|PronType=Prs` | `[]` |
| was | `Mood=Ind\|Number=Sing\|Person=3\|Tense=Past\|VerbForm=Fin` | `['Past']` |
| writing | `Aspect=Prog\|Tense=Pres\|VerbForm=Part` | `['Pres']` |
| letters | `Number=Plur` | `[]` |
| do | `Mood=Ind\|Tense=Pres\|VerbForm=Fin` | `['Pres']` |
| **not** | **`Polarity=Neg`** | `[]` |
| agree | `VerbForm=Inf` | `[]` |
| . | `PunctType=Peri` | `[]` |

**Directly useful morph features for brand voice [INFERENCE, from the observed values]:**
- `Polarity=Neg` — a morphological negation flag independent of the `neg` dep label.
- `Tense=Past/Pres` + `Aspect=Prog/Perf` — tense/aspect profile ("we write in the present
  tense").
- `Person=1/2/3` + `Number=Sing/Plur` on pronouns — the "we/you" voice axis, robustly,
  including possessives (`our` → `Number=Plur|Person=1|Poss=Yes|PronType=Prs`).
- `Mood=Ind` vs `VerbForm=Inf` — indicative vs base form, an imperative signal (§4.4).
- `Degree=Pos` on adjectives; `PronType=Dem/Art/Prs`.

**GOTCHA [VERIFIED-LOCAL]: `token.morph.get(...)` returns a LIST, not a string.**
`token.morph.get("Tense")` → `['Past']`. Code written as `if token.morph.get("Tense") ==
"Past"` will silently never fire. Use `"Past" in token.morph.get("Tense")`.

**GOTCHA [VERIFIED-LOCAL]: English `morph` is *not* fully populated.** `"Buy now."` gives
`Buy → VerbForm=Inf` but `now → morph=` (empty). `by → morph=` (empty). Absence of a
feature is not evidence of its opposite.

### 3.4 Dependency parsing — the biggest capability gap

The 45-label parser scheme is published verbatim in the release bodies: `ROOT`, `acl`,
`acomp`, `advcl`, `advmod`, `agent`, `amod`, `appos`, `attr`, `aux`, **`auxpass`**, `case`,
`cc`, `ccomp`, `compound`, `conj`, `csubj`, **`csubjpass`**, `dative`, `dep`, `det`,
`dobj`, `expl`, `intj`, `mark`, `meta`, **`neg`**, `nmod`, `npadvmod`, `nsubj`,
**`nsubjpass`**, `nummod`, `oprd`, `parataxis`, `pcomp`, `pobj`, `poss`, `preconj`,
`predet`, `prep`, `prt`, `punct`, `quantmod`, `relcl`, `xcomp`. [SOURCE: en_core_web_sm
3.8.0 release body]

**This is the ClearNLP/OntoNotes scheme, NOT Universal Dependencies.** Note `nsubjpass`,
`auxpass`, `dobj`, `neg` — these do not exist in UD (UD uses `nsubj:pass`, `aux:pass`,
`obj`, and has no `neg`). Sources confirm the training provenance: "ClearNLP
Constituent-to-Dependency Conversion (Emory University)" and "OntoNotes 5". [SOURCE:
release bodies] **[INFERENCE, high value] Any recipe copied from a UD-based tutorial (or
from stanza, which is UD) will silently match nothing in spaCy English.** This is a
concrete portability trap for our codebase.

Access patterns [VERIFIED-LOCAL]:
```python
token.dep_          # 'nsubjpass'
token.head          # Token
token.children      # generator of immediate dependents
token.subtree       # generator: token + all descendants  (NEGATION SCOPE)
token.lefts / token.rights
token.left_edge / token.right_edge   # Token at span boundary
token.ancestors
sent.root           # the ROOT token of a sentence Span
doc.has_annotation("DEP")
```

Verified subtree/edge behaviour on `"We do not compromise on quality or price."`:
```
neg token 'not' head='compromise'
head.subtree   = ['We','do','not','compromise','on','quality','or','price','.']
head children  = [('We','nsubj'),('do','aux'),('not','neg'),('on','prep'),('.','punct')]
head.left_edge = We    head.right_edge = .
```

This is what a dictionary fundamentally cannot do: it can count "not", but it cannot tell
you that the negation governs "compromise on quality or price".

What we get from the parse that no dictionary can give (all detailed in §4):
- negation scope, voice/passivity, clause complexity, modality, subject-person analysis.
- Also **dependency distance** as a syntactic-complexity proxy — and textdescriptives
  computes it for us (§7).

### 3.5 Lemmatization

Access pattern: `token.lemma_`, `token.lemma` (hash).

[VERIFIED-LOCAL] Observed lemmas: `written→write`, `made→make`, `data→datum`,
`n't→not`, `'s→be`, `is/was/were→be`, `us→we`, `mistakes→mistake`, `refunds→refund`.

**Why this beats a stem wildcard:** LIWC's `hungr*` is a *prefix* rule. It cannot relate
`was`/`is`/`were` to `be`, `made` to `make`, or `data` to `datum`. Lemmatization handles
irregular morphology; prefix wildcards cannot. [INFERENCE from the observed lemmas +
LIWC's stated asterisk semantics]

**GOTCHA [VERIFIED-LOCAL]: `data → datum`.** Aggressive/pedantic lemmas will surprise you.
Also `us → we`, which is right linguistically but means a naive lemma-keyed dictionary
counts "us" under "we".

`English models have no `LEMMA_ACC` published` — the release bodies omit that row entirely.
[SOURCE: release bodies] So lemma accuracy is [UNKNOWN].

### 3.6 Noun chunks

Access: `doc.noun_chunks` → `Iterator[Span]`. Verbatim: "Noun chunks are 'base noun
phrases' – flat phrases that have a noun as their head." [SOURCE:
https://spacy.io/usage/linguistic-features]

Requires the parser; it is implemented per-language via "syntax iterators": "Functions that
compute views of a `Doc` object based on its syntax. At the moment, only used for noun
chunks." The docs do **not** enumerate which languages implement them. [SOURCE: same]
[INFERENCE: English does, since it worked here; other languages may raise `NotImplementedError`.]

[VERIFIED-LOCAL] `"Our award-winning support team helps Acme Corp customers in Berlin every day."`
```
[('Our award-winning support team', root='team', root.dep_='nsubj'),
 ('Acme Corp customers',            root='customers', root.dep_='dobj'),
 ('Berlin',                         root='Berlin',    root.dep_='pobj')]
```
Note each chunk exposes `.root` and `.root.dep_` — so you get "what is the subject noun
phrase" for free, which is a nominalization / concreteness signal a dictionary can't give.

### 3.7 Named entities

Access: `doc.ents` (`Iterator[Span]`, each with `.label_`, `.start`, `.end`),
`token.ent_type_`, `token.ent_iob_`.

18 labels, verbatim from release bodies: `CARDINAL`, `DATE`, `EVENT`, `FAC`, `GPE`,
`LANGUAGE`, `LAW`, `LOC`, `MONEY`, `NORP`, `ORDINAL`, `ORG`, `PERCENT`, `PERSON`,
`PRODUCT`, `QUANTITY`, `TIME`, `WORK_OF_ART`. [SOURCE]

[VERIFIED-LOCAL] Same sentence: `[('Acme Corp','ORG'), ('Berlin','GPE'), ('every day','DATE')]`.

[INFERENCE] Chief brand-voice use of NER is **exclusion**, not counting: brand names,
product names and place names should be masked out of dictionary counts and of the
type/token ratio, or a brand that says its own name a lot will look lexically repetitive.
ENTS_F is only 84.33 (sm) / 89.93 (trf), so this masking is itself noisy. [SOURCE for the
F-scores: release bodies]

---

## 4. STYLE FEATURES: PASSIVE, MODALITY, HEDGING, IMPERATIVE, QUESTION, NEGATION

I built a 22-case labelled probe set of realistic brand/marketing sentences and scored
three recipes against it. Recipes and results are all [VERIFIED-LOCAL].

### 4.1 Reliability summary (measured on my 22-case probe)

| feature | recipe | mismatches | verdict |
|---|---|---|---|
| Questions | last non-space token is `?` | **0 / 22** | **RELIABLE** |
| Imperatives | ROOT `tag_=="VB"`, no subject child, no `MD`/`TO` aux child | **1 / 22** | **MOSTLY RELIABLE** |
| Passive | any token with `dep_ in {nsubjpass, auxpass, csubjpass}` | **2 / 22** | **FRAGILE on fragments** |

This is a small hand-built probe, not a benchmark. It establishes *failure modes*, not
population accuracy. [INFERENCE: real accuracy on our corpus is [UNKNOWN] until we label
a sample of actual brand copy.]

### 4.2 PASSIVE VOICE

**Recipe (works):**
```python
def is_passive(sent):
    return any(t.dep_ in ("nsubjpass", "auxpass", "csubjpass") for t in sent)
```

[VERIFIED-LOCAL] Correct on: canonical `by`-passive, agentless passive, `get`-passive.

```
"The report was written by the team."
   report  dep=nsubjpass head=written
   was     dep=auxpass   head=written   pos=AUX  tag=VBD
   written dep=ROOT      tag=VBN
   by      dep=agent     head=written              <-- agent detection
"Mistakes were made."        -> nsubjpass + auxpass  ✓ (agentless)
"He got fired yesterday."    -> got dep=auxpass, lemma='get' ✓ (get-passive)
```

Bonus: the **`agent` dep label** distinguishes agentive from agentless passive
(`by the team` → `by dep=agent`). Agentless passive is the stronger "evasive voice"
signal. [VERIFIED-LOCAL]

**FAILURE MODE 1 — verbless fragments are missed (2/2 in my probe):** [VERIFIED-LOCAL]
```
"Made in Italy."     root=Made/VBN/ROOT   -> NO nsubjpass, NO auxpass  -> reported ACTIVE
"Built for teams."   root=Built/VBN/ROOT  -> NO nsubjpass, NO auxpass  -> reported ACTIVE
```
These are headline passives with the copula elided — extremely common in marketing copy.
**Mitigation [INFERENCE, untested]:** add a fragment rule — `sent.root.tag_ == "VBN"` and
root has no `nsubj`/`nsubjpass` child. I did not measure this rule's false-positive rate,
so it is unvalidated.

**FAILURE MODE 2 — reduced/participial passives are missed (by design):** [VERIFIED-LOCAL]
```
"The data collected last year shows growth."
   data      dep=nsubj  head=shows      <-- active subject of main clause
   collected dep=acl    head=data       <-- reduced passive relative, tag=VBN
```
`collected` is a passive participle modifying `data`, but there is no `nsubjpass`. Catching
it needs `t.tag_=="VBN" and t.dep_ in ("acl","amod")`. [INFERENCE — I confirmed the parse
but did not validate the extra rule's precision.]

**FAILURE MODE 3 — adjectival passives are FALSE POSITIVES:** [VERIFIED-LOCAL]
```
"The door is closed."
   door   dep=nsubjpass head=closed
   is     dep=auxpass   head=closed
   closed dep=ROOT      tag=VBN
```
spaCy labels this a passive. Linguistically `closed` here is a state/adjective, not an
action passive. There is **no annotation that distinguishes them** — the parse is identical
to a true passive. [INFERENCE] This is an irreducible ceiling on passive-voice precision,
not a bug we can engineer around. Brand copy is full of "is designed", "is built",
"is trusted", so this will inflate our passive rate. **Flag this in the tool's output as a
known bias.**

### 4.3 MODALITY

**Recipe (works, very reliable):** modals are exactly `tag_ == "MD"`.
[VERIFIED-LOCAL] On `"We must ship. You should try. We could help. It will work. We may
expand. We ought to try. We have to go."`:

```
must   tag=MD pos=AUX dep=aux  lemma=must   head=ship
should tag=MD pos=AUX dep=aux  lemma=should head=try
could  tag=MD pos=AUX dep=aux  lemma=could  head=help
will   tag=MD pos=AUX dep=aux  lemma=will   head=work
may    tag=MD pos=AUX dep=aux  lemma=may    head=expand
ought  tag=MD pos=AUX dep=ROOT lemma=ought  head=ought
all MD tokens: ['must','should','could','will','may','ought']
```

`MD` is a closed class and the tagger nails it. `MD` is in the published label scheme.
[SOURCE: release body]

**Deontic vs epistemic split by lemma [INFERENCE, standard linguistics, not from a source I
opened]:** obligation = `must, should, shall, ought`; ability/permission = `can, could,
may, might`; prediction = `will, would`. Grouping is a design choice, not a spaCy fact.

**GOTCHA [VERIFIED-LOCAL]: `ought` got `dep=ROOT`, not `dep=aux`.** So do not filter
modals by `dep_=="aux"`; filter by `tag_=="MD"` alone.

**GOTCHA [VERIFIED-LOCAL]: semi-modals ("have to", "need to") are NOT `MD` and my naive
recipe found none.** The real parse is:
```
"You have to see this."   have dep=ROOT tag=VBP ; to dep=aux tag=TO head=see ; see dep=xcomp head=have
"We need to talk."        need dep=ROOT tag=VBP ; to dep=aux tag=TO head=talk; talk dep=xcomp head=need
```
Note `to` attaches to the **xcomp verb** (`see`), *not* to `have`. My first attempt looked
for an `aux`/`TO` child of `have` and returned `[]`. The correct recipe:
```python
# have/need + xcomp whose own children include an aux TO
semi = [t for t in doc
        if t.lemma_ in ("have","need")
        and any(c.dep_ == "xcomp" and any(g.dep_=="aux" and g.tag_=="TO" for g in c.children)
                for c in t.children)]
```
[VERIFIED-LOCAL for the parse structure; the corrected recipe itself is [INFERENCE] — I
diagnosed why the naive version failed but did not re-run the fixed version.]
**Alternative and simpler: match "have to"/"need to" as PhraseMatcher multi-word entries
(§5).**

### 4.4 IMPERATIVES

**Recipe (1 miss / 22):**
```python
def is_imperative(sent):
    root = sent.root
    if root.pos_ not in ("VERB","AUX"): return False
    if root.tag_ != "VB": return False                      # base form
    if [c for c in root.children
        if c.dep_ in ("nsubj","nsubjpass","expl","csubj")]: return False   # no subject
    if any(c.dep_=="aux" and c.tag_ in ("MD","TO") for c in root.children): return False
    return True
```

[VERIFIED-LOCAL] Correct on: `"Buy now."` (`Buy/VB/ROOT`, `VerbForm=Inf`),
`"Please try our new product."` (`Please` → `intj`, `try/VB/ROOT`),
`"Don't miss out."` (`miss/VB/ROOT` with `n't` → `dep=neg`), `"Sign up and save 20%."`
(`Sign/VB/ROOT`; the second imperative `save` is `dep=conj` — so a *sentence-level* flag
undercounts imperative *verbs*; count `conj` children with `tag_=="VB"` too),
`"Discover what's possible."`, `"Let us help you."`.

Correctly rejects: `"We ship worldwide."` (`ship/VBP`, has `nsubj`),
`"You can cancel anytime."` (`cancel/VB` but has `nsubj` **and** an `MD` aux — this is
exactly why both guards are needed), `"Free shipping on all orders."` (`shipping/NN`).

**FAILURE MODE [VERIFIED-LOCAL]:**
```
"Get started today."   root = started/VBD/ROOT   -> is_imperative == False (WRONG)
```
The tagger reads `Get started` as `Get/VB` + `started/VBD` and makes `started` the ROOT.
`"Get started"` is one of the most common CTAs in existence, so this miss matters.
[INFERENCE] Mitigation: also accept a sentence whose **first** token is `tag_=="VB"` with
no preceding subject, regardless of ROOT. Unvalidated.

### 4.5 QUESTIONS

**Recipe (0 misses / 22) — the most reliable feature:**
```python
def is_question(sent):
    toks = [t for t in sent if not t.is_space]
    return bool(toks) and toks[-1].text == "?"
```
[VERIFIED-LOCAL] Correct on wh-questions (`"What makes us different?"`), yes/no
(`"Do you want to save money?"`), fragments (`"Ready to start?"` — root is `Ready/JJ`, so
no syntactic recipe would work, but punctuation does), and correctly returns False for
`"Ever wondered why"` (rhetorical, no `?`).

**Syntactic question detection is comparatively fragile.** [VERIFIED-LOCAL] Tag questions
parse oddly: `"That's great, isn't it?"` → ROOT is `is`, and `'s` is `dep=ccomp` of `is` —
an inverted, unintuitive tree. Relying on structure here would be a mistake; the `?` is
robust.

[INFERENCE] Sub-typing is cheap and safe: wh-question if any token has
`tag_ in ("WP","WP$","WRB","WDT")`; else yes/no. Rhetorical questions with no `?` are
undetectable by this recipe and will be missed — accept that.

### 4.6 NEGATION AND NEGATION SCOPE

spaCy English gives **three independent negation signals** [VERIFIED-LOCAL]:

1. **`dep_ == "neg"`** — the syntactic negation relation, with a head:
   ```
   "We do not compromise..."          not   dep=neg head=compromise
   "Don't miss out."                  n't   dep=neg head=miss
   "...we never will."                never dep=neg head=will      <-- 'never' is neg too
   "That's great, isn't it?"          n't   dep=neg head=is
   ```
2. **`token.morph` contains `Polarity=Neg`** — on `not` and `n't`.
3. **Negative determiners are NOT `neg`:** `"No refunds are available."` → `No dep=det
   head=refunds`, and `No` has **empty morph**. So `dep_=="neg"` misses determiner
   negation. [VERIFIED-LOCAL]

**Scope recipe (this is the real payoff over a dictionary):**
```python
for t in doc:
    if t.dep_ == "neg":
        scope = list(t.head.subtree)        # everything the negation governs
        # or, tighter: t.head plus its non-subject children's subtrees
```
[VERIFIED-LOCAL] `"We do not compromise on quality or price."` →
`t.head.subtree == ['We','do','not','compromise','on','quality','or','price','.']`.

So we can answer "is this positive-emotion word inside a negation scope?" — i.e. correctly
score "not happy" as not-positive. A LIWC dictionary counts `not` in NEGATE and `happy` in
POSEMO independently, and reports positive tone. **This is the single clearest demonstration
of spaCy adding information a dictionary cannot.** The Tausczik & Pennebaker and LIWC-22
manuals describe no negation-scope mechanism. [INFERENCE from their bag-of-words model as
documented at LIWC-22 manual lines 204–211.]

**GOTCHA [VERIFIED-LOCAL]: `t.head.subtree` over-scopes.** It includes the *subject*
(`We`) which is not semantically negated. Use `t.head` plus the subtrees of its non-subject
children for a tighter scope. Untested refinement.

**GOTCHA [VERIFIED-LOCAL]: morphological negation is invisible.**
`"This is unhelpful and impossible."` → `unhelpful` and `impossible` have
`morph=Degree=Pos`, `dep_=acomp`/`conj`. **No negation signal at all.** Prefixal negation
(`un-`, `im-`, `non-`, `dis-`) requires a lexicon; spaCy will not give it to us.

### 4.7 HEDGING

**There is no spaCy annotation for hedging.** [VERIFIED-LOCAL — I looked at the parse of a
deliberately hedged sentence and there is no hedge label anywhere.] Hedging is inherently
lexical; it must be a dictionary category. spaCy's contribution is *disambiguation and
scoping*, not detection.

[VERIFIED-LOCAL] `"It seems somewhat possible that we could perhaps help."`:
```
seems     pos=VERB tag=VBZ dep=ROOT      <-- hedge verb, but no 'hedge' label
somewhat  pos=ADV  tag=RB  dep=advmod head=possible
possible  pos=ADJ  tag=JJ  dep=oprd   head=seems
could     pos=AUX  tag=MD  dep=aux    head=help      <-- epistemic modal = hedge
perhaps   pos=ADV  tag=RB  dep=advmod head=help
```

Buildable recipe [INFERENCE, grounded in the observed annotations]:
- epistemic modals via `tag_=="MD"` and `lemma_ in {may,might,could,would}`
- hedge adverbs: a lexicon, filtered to `pos_=="ADV"` + `dep_=="advmod"` (so "just" as an
  adverb is a hedge, but "just" as an adjective — "a just cause" — is not; **that
  filtering is the thing a dictionary cannot do**)
- hedge verbs: lexicon (`seem, appear, suggest, tend, believe`) filtered to `pos_=="VERB"`
- `Mood=Cnd`-style conditionals via `mark` + `if`

I could not verify any published hedging accuracy for this approach. [UNKNOWN]

### 4.8 ***MAJOR FRAGILITY: CASE***

[VERIFIED-LOCAL] The tagger's behaviour on the same words in different case:

| text | root | root tag | tags | passive? |
|---|---|---|---|---|
| `Buy Now And Save` | Buy | VB | `['VB','RB','CC','VB']` | False |
| `buy now and save` | buy | VB | `['VB','RB','CC','VB']` | False |
| `Get Started Today` | Started | VBN | `['VB','VBN','NN']` | **True** |
| `get started today` | started | VBN | `['VB','VBN','NN']` | **True** |
| **`BUY NOW`** | **NOW** | **NNP** | **`['NNP','NNP']`** | False |
| `Our Platform Was Designed By Engineers` | Designed | VBN | `['PRP$','NNP','VBD','VBN','IN','NNS']` | True |
| `our platform was designed by engineers` | designed | VBN | `['PRP$','NN','VBD','VBN','IN','NNS']` | True |

Findings:
1. **Title Case is mostly benign** — `Buy Now And Save` and `buy now and save` tag
   identically. Only `Platform` shifted `NN → NNP`.
2. **ALL CAPS IS CATASTROPHIC** — `"BUY NOW"` tags as `NNP NNP`. The imperative verb `BUY`
   becomes a proper noun. **Every** syntactic feature (imperative, passive, modality) fails
   on all-caps text.
3. `"Get Started Today"` is misparsed as a passive **in both cases** — so that error is
   lexical/structural, not a casing artifact.

**Design implication [INFERENCE, strongly grounded]:** brand copy contains ALL-CAPS
headlines, buttons and CTAs constantly. We must **detect all-caps spans and either
lowercase them before parsing or exclude them from syntactic metrics**, and we must report
what fraction of the corpus was so treated. Ignoring this will silently corrupt the
imperative and passive rates — the two headline brand-voice metrics.

---

## 5. DICTIONARY MATCHING

### 5.1 The documented guidance

Verbatim from spaCy's own docs, on the exact question we are asking: [SOURCE: context7 →
https://spacy.io/usage/rule-based-matching, "When should I use the token matcher vs. the
phrase matcher?"]

> The PhraseMatcher is optimized for finding exact instances of large terminology lists or
> gazetteers, including multi-token phrases, and supports case-insensitive matching. The
> Matcher is more flexible, allowing for abstract representations of tokens based on lexical
> attributes, linguistic features, operators, and set membership, though it is less
> performant than the PhraseMatcher.

`PhraseMatcher.__init__` docs, verbatim: "Setting a different `attr` to match on will change
the token attributes that will be compared… By default, the incoming `Doc` is checked for
sequences of tokens with the same `ORTH` value, i.e. the verbatim token text. Matching on
the attribute `LOWER` will result in case-insensitive matching." Parameters: `vocab`,
`attr` (default `ORTH`), `validate` (default `False`). Also: "PhraseMatcher accepts match
patterns in the form of `Doc` objects." [SOURCE: context7 → https://spacy.io/api/phrasematcher]

`Matcher` supported pattern attributes, verbatim list: `ORTH`, `TEXT`, `NORM`, `LOWER`,
`LENGTH`, `IS_ALPHA`, `IS_ASCII`, `IS_DIGIT`, `IS_LOWER`, `IS_UPPER`, `IS_TITLE`,
`IS_PUNCT`, `IS_SPACE`, `IS_STOP`, `IS_SENT_START`, `LIKE_NUM`, `LIKE_URL`, `LIKE_EMAIL`,
`SPACY`, `POS`, `TAG`, `MORPH`, `DEP`, `LEMMA`, `SHAPE`, `ENT_TYPE`, `ENT_IOB`, `ENT_ID`,
`ENT_KB_ID`, `_` ("Properties in custom extension attributes"), `OP`. Operators: `!`, `?`,
`+`, `*`, `{n}`, `{n,m}`, `{n,}`, `{,m}`. [SOURCE: context7 → https://spacy.io/api/matcher]

### 5.2 ***MEASURED*** performance — the decisive result

I built a LIWC-scale dictionary (20,000 single-word entries + 166 multi-word + 1,319 stems)
and matched it against 80 docs / **45,802 tokens** of real prose from the local corpus.
[VERIFIED-LOCAL]

| mechanism | patterns | build | match | throughput | hits |
|---|---|---|---|---|---|
| **PhraseMatcher(attr="LOWER")** | 20,166 | 0.47 s | 0.007 s | **7,010,779 tok/s** | 28,802 |
| **Matcher with `{"LOWER":{"REGEX":"^stem"}}`** | 1,319 | 0.10 s | 2.120 s *(on only 7,064 tokens)* | **3,332 tok/s** | 1,491 |
| pure-Python `set` + prefix-trie | 21,319 | — | 0.018 s | **2,568,949 tok/s** | 27,262 |

**The `Matcher`-with-REGEX approach is ~2,100x slower than PhraseMatcher** (3,332 vs
7,010,779 tok/s) — and that was with 15x *fewer* patterns and a corpus 6.5x smaller. It had
to be benchmarked on a subset because it was too slow to run on the full corpus.
**Conclusion: never implement wildcard stems as per-stem REGEX Matcher patterns.**
[VERIFIED-LOCAL]

Also note: at ~7M tok/s, PhraseMatcher is **~800x faster than the sm pipeline itself**
(8,646 tok/s, §2.6). **Dictionary matching is free; the linguistic pipeline is the entire
cost.** [VERIFIED-LOCAL] [INFERENCE: therefore optimise the pipeline, never the matcher.]

### 5.3 (a) Wildcard stems like `frustr*`

**PhraseMatcher CANNOT do prefix matching.** [VERIFIED-LOCAL] Proof:
```python
pm.add("NEGEMO", [nlp.make_doc("frustr")])
# on "I am frustrated by this frustrating frustration. frustr"
# -> matches only the literal token 'frustr'.
#    'frustrated', 'frustrating', 'frustration' DO NOT match.
```

LIWC's semantics, verbatim from the LIWC-22 manual: "the dictionary includes the stem
`hungr*` which allows for any target word that matches the first five letters to be counted
as 'food' word (including hungry, hungrier, hungriest). **The asterisk, then, denotes the
acceptance of all letters, hyphens, or numbers following its appearance.**" [SOURCE:
`LIWC-22Manual-DevelopmentandPsychometrics.txt` lines 213–215; identical wording in the
2001 manual, lines 588–591]. The 2001 manual adds: "use of an asterisk (*) at the end of
the word signals LIWC2001 to ignore all subsequent letters" [line 216–217].

**Two viable implementations, both measured:**

*Option A — prefix trie over `token.lower_` (recommended).* [VERIFIED-LOCAL] 2,568,949
tok/s, ~35 lines of Python:
```python
class StemIndex:
    def __init__(self, stems):
        self.minlen = min(len(s) for s in stems)
        self.buckets = {}
        for s in stems:
            self.buckets.setdefault(s[:self.minlen], []).append(s)
    def lookup(self, w):
        return [s for s in self.buckets.get(w[:self.minlen], ()) if w.startswith(s)]
```
Verified behaviour: `frustrated/frustrating/frustration → ['frustr']`,
`hungry/hungriest → ['hungr']`, `happiness → ['happ']`, `anger → ['anger']`,
`angry → []` (correct — `anger` is not a prefix of `angry`), `frust → []`.

*Option B — offline stem expansion into PhraseMatcher.* Expand each stem against a fixed
vocabulary at build time, then add every expansion as an exact PhraseMatcher pattern.
Fastest at match time but **cannot match a word absent from the expansion vocabulary**
(neologisms, typos, brand coinages). [INFERENCE — I did not benchmark this variant.]

**CRITICAL DIVERGENCE [VERIFIED-LOCAL]: the asterisk crosses hyphens, but spaCy's tokenizer
splits them.** LIWC's `frustr*` accepts "all letters, hyphens, or numbers" after the stem.
spaCy tokenizes:
```
're-frustrated' -> ['re', '-', 'frustrated']    # LIWC matches the WHOLE string
'frustr-ation'  -> ['frustr', '-', 'ation']     # LIWC matches the WHOLE string
'frustr8'       -> ['frustr8']                  # agrees
```
So per-token stem lookup **cannot** reproduce LIWC on hyphenated forms — the string LIWC
matches doesn't exist as a token. See §8 for the tokenizer fix.

### 5.4 (b) Multi-word entries like "of course" and "have to"

**PhraseMatcher handles these natively** — patterns are `Doc` objects, so multi-token
phrases just work. [SOURCE: https://spacy.io/api/phrasematcher] [VERIFIED-LOCAL: `"of
course"` matched as span `(0,2)`.]

LIWC-22 supports them too: "Dictionaries can now accommodate numbers, punctuation, short
phrases, and even regular expressions." [SOURCE: LIWC-22 manual line 223]

**"of course" is a great example of why we need the parse too.** [VERIFIED-LOCAL]
```
"Of course, we deliver."
   Of     pos=ADV tag=RB dep=advmod head=course
   course pos=ADV tag=RB dep=advmod head=deliver
```
spaCy analyses it as an adverbial, distinguishable from the noun "course" in "a golf
course" — so we can avoid counting "of course" when it isn't the discourse marker.

**"have to" is the harder case** — see §4.3. Two tokens, non-adjacent structure. Matching
it as a PhraseMatcher bigram `"have to"` is far simpler than the dependency recipe, and I
recommend it. [INFERENCE]

### 5.5 (c) Tens of thousands of entries

**PhraseMatcher scales fine.** 20,166 patterns → 0.47 s build, 7M tok/s match.
[VERIFIED-LOCAL] The docs say it is "optimized for finding exact instances of large
terminology lists or gazetteers". [SOURCE]

The LIWC-22 dictionary is "composed of over 12,000 words, word stems, phrases, and select
emoticons" [SOURCE: LIWC-22 manual line 204] — **well within** what I measured at 20k. The
2001 dictionary was "2,300 words and word stems" [line 582]. Scale is a non-issue.

[INFERENCE] Build cost is paid once at process start; amortise it by constructing the
matcher in the component's `__init__`, never per document.

### 5.6 Which `attr` to match on — a real correctness decision

[VERIFIED-LOCAL] On `"We don't quit and we cannot stop"`, tokens are
`[('We','we','we'), ('do','do','do'), ("n't",'not','not'), ('quit','quit','quit'),
('and','and','and'), ('we','we','we'), ('can','can','can'), ('not','not','not'),
('stop','stop','stop')]` (text, norm_, lemma_).

Matching the single pattern `"not"`:

| `attr` | what matched | note |
|---|---|---|
| `LOWER` | `['not']` | **MISSES `n't` entirely** |
| `NORM` | `["n't", 'not']` | catches both — `n't`.norm_ == 'not' |
| `LEMMA` | `["n't", 'not']` | catches both |

**This is a correctness bug waiting to happen.** A LIWC NEGATE category matched on `LOWER`
will undercount negation in any text with contractions — which is all brand copy.
[VERIFIED-LOCAL]

`attr="LEMMA"` is more aggressive still: pattern `"be"` matched **`is` and `were`** in "It
is great, they were fine". [VERIFIED-LOCAL] Powerful, but it will diverge from LIWC wildly,
since LIWC is surface-form based.

**GOTCHA [VERIFIED-LOCAL]: `attr="LEMMA"` patterns must be built with `nlp(...)`, not
`nlp.make_doc(...)`.** Otherwise:
```
ValueError: [E155] The pipeline needs to include a lemmatizer in order to use Matcher or
PhraseMatcher with the attribute LEMMA. Try using `nlp()` instead of `nlp.make_doc()` ...
```
This also means building a 20k-pattern LEMMA matcher costs a **full pipeline run over all
20,000 patterns** — vastly more than the 0.47 s I measured for `LOWER` with
`nlp.tokenizer.pipe`. [INFERENCE]

**Recommendation [INFERENCE]:** use `attr="NORM"` as the default — it fixes contractions
while staying surface-oriented, and pattern construction stays cheap
(`nlp.tokenizer.pipe`). Additionally add explicit `n't` surface forms for LIWC fidelity.

### 5.7 Overlapping and multi-category matches

**PhraseMatcher returns ALL matches including overlaps and duplicates — which is exactly
what LIWC needs.** [VERIFIED-LOCAL] With `love` registered under both `AFFECT` and
`POSEMO`, `of course` under `CERTAIN`, and `course` under `ADVERB`:

```
"Of course we love this."
   CERTAIN  'Of course'  (0,2)
   ADVERB   'course'     (1,2)     <-- nested inside the above
   POSEMO   'love'       (3,4)
   AFFECT   'love'       (3,4)     <-- same span, second category
```

This is the right default. LIWC-22 is explicitly multi-category and hierarchical: "the word
`cried` is part of 10-word categories: affect, tone_pos, emotion, emo_neg, emo_sad, verbs,
focuspast, communication, linguistic, and cognition. Hence, if the word `cried` is found in
the target text, **each of these 10 subdictionary scale scores will be incremented**."
[SOURCE: LIWC-22 manual lines 206–209]

**⚠ TRAP [VERIFIED-LOCAL]: `spacy.util.filter_spans` SILENTLY DESTROYS multi-category
counts.**
```python
filter_spans(pm(doc, as_spans=True))
# -> [('CERTAIN','Of course'), ('POSEMO','love')]
```
`AFFECT/love` and `ADVERB/course` are **gone**. `filter_spans` keeps the longest
non-overlapping set — correct for NER, catastrophically wrong for LIWC. Likewise
`Matcher(greedy="LONGEST")` collapses to one match. [VERIFIED-LOCAL: `Matcher
greedy="LONGEST"` on "of course" → a single `('A','Of course')`.]

**Design rule [INFERENCE, high confidence]: do NOT call `filter_spans` on dictionary
matches. Do NOT write results to `doc.ents` (which forbids overlaps).** Keep raw match
triples and aggregate per category. If we need longest-match-wins *within one category*
(e.g. count "of course" as CERTAIN but not also "course" as ADVERB), apply
`filter_spans` **per category**, never globally.

### 5.8 Matcher attribute support — probed empirically

[VERIFIED-LOCAL] I probed each pattern key against a real doc:

| pattern | result |
|---|---|
| `{"LOWER":"love"}` | OK |
| `{"LEMMA":"love"}` | OK |
| `{"POS":"VERB"}` | OK |
| `{"TAG":"MD"}` | OK (0 matches — none present) |
| `{"MORPH":"Polarity=Neg"}` | OK (0 matches) |
| `{"MORPH":{"IS_SUBSET":["Tense=Pres"]}}` | OK, 2 matches |
| `{"DEP":"nsubjpass"}` | OK (0 matches) |
| `{"LOWER":{"IN":["love","hate"]}}` | OK |
| `{"LOWER":{"FUZZY1":"love"}}` | OK |
| `{"LOWER":{"REGEX":"^lov"}}` | OK (but see §5.2 — catastrophically slow at scale) |
| `{"POS":"ADJ","OP":"+"}` | OK |
| `{"LOWER":"very","OP":"?"},{"POS":"ADJ"}` | OK |
| **`{"_":{"liwc_cat":"POSEMO"}}`** | **FAIL — `TypeError: an integer is required`** |

**GOTCHA [VERIFIED-LOCAL]:** matching on a custom extension attribute via `_` **failed**
with `TypeError: an integer is required`, even though the docs list `_` as a supported key
and I had registered the extension with `Token.set_extension("liwc_cat", default=None)`.
I did not isolate the exact cause (likely a type constraint on extension values used in
patterns). **Do not design around `{"_": {...}}` patterns without prototyping first.**
[UNKNOWN: whether a different extension value type would work.]

`FUZZY1` works, which is a genuinely useful option for typo tolerance in
user-generated brand copy. [VERIFIED-LOCAL]

### 5.9 EntityRuler — wrong tool for us

[INFERENCE, grounded in §5.7] `EntityRuler` writes to `doc.ents`, and `doc.ents` cannot
contain overlapping spans. Since LIWC is inherently multi-category and overlapping, using
EntityRuler for dictionary categories would force us to discard exactly the information we
need. Its documented purpose is "Assign named entities based on pattern rules and
dictionaries" [SOURCE: processing-pipelines component table] — entity assignment, not
category counting. **Use it only if we want brand/product-name masking (§3.7).**

### 5.10 `spacy-lookups-data` / `attribute_ruler` — not dictionary tools

- **`attribute_ruler`** — "Assign token attribute mappings and rule-based exceptions"
  [SOURCE: processing-pipelines table]. It **overwrites token attributes** (tag, pos, morph,
  lemma). It is the tag→POS mapper (§2.2). Using it for LIWC categories would mean
  corrupting linguistic annotations to store counts. Wrong tool.
- **`spacy-lookups-data`** — latest **1.0.5, released 2023-07-28**, MIT, declares **no
  spaCy dependency**, Development Status 5. [SOURCE: `https://pypi.org/pypi/spacy-lookups-data/json`]
  It ships lemmatizer/lexeme lookup tables for `Lookups`. It is infrastructure for
  lemmatization, not a user-facing dictionary mechanism. **Note:** `textdescriptives`
  depends on `spacy[lookups]>=3.6.0`, so we will get it transitively anyway. [SOURCE:
  textdescriptives PyPI `requires_dist`]

### 5.11 Custom component + extension attributes — YES, this is the right place

[VERIFIED-LOCAL] I built the full pattern end to end and it works:

```python
from spacy.language import Language
from spacy.tokens import Doc
from spacy.matcher import PhraseMatcher

Doc.set_extension("liwc_counts", default=None, force=True)
Doc.set_extension("liwc_wc", default=0, force=True)
Doc.set_extension("liwc_pct", force=True, getter=lambda d: {
    k: 100.0 * v / max(1, d._.liwc_wc) for k, v in (d._.liwc_counts or {}).items()})

@Language.factory("liwc_dict", default_config={"categories": {}})
def make_liwc(nlp, name, categories):
    return LiwcCounter(nlp, categories)

class LiwcCounter:
    def __init__(self, nlp, categories):
        self.pm = PhraseMatcher(nlp.vocab, attr="LOWER")
        for cat, terms in categories.items():
            self.pm.add(cat, list(nlp.tokenizer.pipe(terms)))   # cheap: tokenizer only
    def __call__(self, doc):
        counts = {}
        for mid, s, e in self.pm(doc):
            cat = doc.vocab.strings[mid]
            counts[cat] = counts.get(cat, 0) + 1
        doc._.liwc_counts = counts
        doc._.liwc_wc = len([t for t in doc if not t.is_punct and not t.is_space])
        return doc
```

Observed output [VERIFIED-LOCAL]:
```
pipe_names: ['tok2vec','tagger','parser','attribute_ruler','lemmatizer','ner','liwc_dict']
"Of course we love this. It is always great and we never regret it."
counts: {'CERTAIN': 2, 'POSEMO': 2, 'NEGATE': 1}   wc: 14
pct:    {'CERTAIN': 14.29, 'POSEMO': 14.29, 'NEGATE': 7.14}
```

Why this is the right design [INFERENCE, grounded]:
- The `@Language.factory` + `default_config` shape means the dictionary path is part of the
  serialisable pipeline config, so `nlp.to_disk()` round-trips the configuration.
- `default=` extensions store computed counts; `getter=` extensions compute derived
  percentages **lazily**, so we don't pay for metrics nobody reads. [VERIFIED-LOCAL: the
  `liwc_pct` getter and a `wps` getter both computed correctly on access.]
- Registering on `Doc` (not `Token`) keeps memory flat.
- `Doc.has_extension("x")` / `Doc.get_extension("x")` let us assert setup.
  [VERIFIED-LOCAL: `get_extension("liwc")` returned the 4-tuple
  `(None, None, None, None)` = (default, method, getter, setter).]

**SERIALIZATION GOTCHA [VERIFIED-LOCAL] — this will lose data if missed:**
```
DocBin(store_user_data=True)  roundtrip -> Doc._.liwc == {'POSEMO': 1, 'NEGATE': 1}   ✓
DocBin(store_user_data=False) roundtrip -> Doc._.liwc == None                          ✗ SILENT LOSS
```
`store_user_data` defaults to `False`. **Any caching of processed docs via `DocBin` must
pass `store_user_data=True`**, or all custom category counts vanish with no error.

**CONTRACTION GOTCHA [VERIFIED-LOCAL] in the working component:** with NEGATE =
`["not","never","no"]` and `attr="LOWER"`, the doc `"We don't quit and we never will."`
scored `{'NEGATE': 1}` — it caught `never` but **missed `n't`**. Tokens were
`['We','do',"n't",'quit','and','we','never','will','.']`. Fix per §5.6: use `attr="NORM"`
or add `n't` explicitly.

---

## 6. THE ECOSYSTEM

All statuses below were established on 2026-07-30 from PyPI JSON and the GitHub API, and —
where noted — by actually installing the package into the spaCy 3.8.14 / Python 3.12 venv.

### 6.1 Health table

| package | latest | last release | license | declared spaCy dep | GitHub (stars / pushed / archived) | works on 3.8.14? |
|---|---|---|---|---|---|---|
| **textdescriptives** | 2.8.4 | **2024-12-16** | Apache-2.0 | `spacy[lookups]>=3.6.0` | 366 / 2026-05-05 / no | **PARTIAL** — 6 of 7 components OK, `/quality` and `/all` FAIL [VERIFIED-LOCAL] |
| **spacytextblob** | 5.1.0 | **2025-10-30** | MIT | `spacy>=3.8.7` | 59 / 2025-10-30 / no | **YES** [VERIFIED-LOCAL] |
| **asent** | (installed OK) | — | MIT | — | 115 / 2025-10-20 / no | **YES** [VERIFIED-LOCAL] |
| **negspacy** | 1.1.0 | **2026-04-20** | MIT | `spacy<4.0,>=3.8` | 280 / 2026-04-20 / no | not installed; deps are correct for 3.8 |
| **spacy-transformers** | 1.4.0 | **2026-03-17** | MIT | `spacy<4.1.0,>=3.5.0` | 1,408 / 2026-03-27 / no | deps OK (py `<4.0,>=3.10`) |
| **textacy** | 0.13.0 | **2023-04-02** | Apache-2.0 (PyPI `NOASSERTION` on GH) | `spacy~=3.0` | 2,239 / **2023-09-22** / no | **resolves** [VERIFIED-LOCAL dry-run] |
| **spacymoji** | 3.1.0 | **2023-05-10** | MIT | `spacy<4.0.0,>=3.0.0` | — | deps OK |
| **spacy-lookups-data** | 1.0.5 | 2023-07-28 | MIT | none | — | transitive dep of textdescriptives |
| **spacy-readability** | 1.4.1 | **2019-01-29** | MIT | **`spacy>=2.0,<3.0`** | 56 / 2019-04-01 / **ARCHIVED** | **NO — HARD FAIL** [VERIFIED-LOCAL] |
| **empath** | 0.89 | **2016-06-06** | UNKNOWN on PyPI / MIT on GH | none | 348 / **2017-04-22** / no | not a spaCy component |
| **spacy-wordnet** | 0.1.0 | 2022-09-19 | mit | `spacy>=2` | — | [UNKNOWN] |
| **spacy-experimental** | 0.6.4 | 2023-11-02 | MIT | **`spacy<3.8.0,>=3.3.0`** | — | **NO — excludes 3.8** [SOURCE: PyPI] |
| **spacy-huggingface-pipelines** | 0.0.4 | 2023-06-02 | MIT | `spacy<4.0.0,>=3.0.0` | — | [UNKNOWN] |
| **vaderSentiment** | 3.3.2 | **2020-05-22** | MIT | none | — | not a spaCy component |
| **nrclex** | 4.1.0 | **2026-03-03** | MIT | none | — | not a spaCy component |
| **text2emotion** | 0.0.5 | **2020-09-02** | MIT | none | — | not a spaCy component |
| **liwc** (pypi) | 0.5.0 | **2019-12-16** | MIT | none | — | "proprietary data not included" |
| **liwc-analysis** | 1.2.4 | **2019-03-17** | [UNKNOWN] | none | — | "LIWC2015 dictionary not included" |
| **lexical-diversity** | 0.1.1 | 2020-03-04 | [UNKNOWN] | none | — | not a spaCy component |
| **pyphen** | 0.17.2 | 2025-01-20 | [UNKNOWN] | none | — | syllable/hyphenation lib |

[SOURCE: `https://pypi.org/pypi/<pkg>/json` for every row; `gh api repos/<owner>/<repo>`
for the GitHub columns.]

### 6.2 ***ABANDONED — DO NOT USE***

**`spacy-readability` / `mholtzscher/spacy_readability` — DEAD.**
- Last release **1.4.1, 2019-01-29** — over 7 years ago.
- GitHub repo is **`archived=true`**, last push 2019-04-01. [SOURCE: `gh api
  repos/mholtzscher/spacy_readability`]
- Declares **`spacy>=2.0,<3.0`** — structurally incompatible with spaCy 3.x. [SOURCE: PyPI]
- [VERIFIED-LOCAL] `pip install --dry-run spacy-readability` **fails** — pip tries to
  build spaCy 2.x from source: `ERROR: Failed to build 'thinc' when getting requirements to
  build wheel` / `ERROR: Failed to build 'spacy' when installing build dependencies for
  spacy`.
- It is nonetheless **still listed in spaCy's universe.json** as `spacy_readability`,
  slogan "Add text readability meta data to Doc objects", computing "Flesch-Kincaid grade
  level, Flesch-Kincaid reading ease, Dale-Chall", categories `pipeline`. [SOURCE:
  `https://raw.githubusercontent.com/explosion/spaCy/master/website/meta/universe.json`]
  **The universe directory is NOT curated for liveness. Do not treat a universe listing as
  evidence of maintenance.** [INFERENCE, but directly evidenced by this case.]

**`empath` — effectively abandoned as a package.**
- Last release **0.89, 2016-06-06** (all four of 0.87–0.9 uploaded the same day).
- GitHub `Ejhfast/empath-client`: 348 stars, last push **2017-04-22**, 9 open issues,
  MIT. [SOURCE: `gh api`]
- PyPI `license` field is literally `UNKNOWN`; GitHub says MIT. **License is ambiguous on
  PyPI.** [SOURCE: PyPI JSON]
- Declares **no spaCy dependency** — it is not a spaCy pipeline component at all. It is a
  standalone lexicon-category API (and historically called a remote server for new
  categories).
- **Not listed in the portion of universe.json I read.** [SOURCE]
- [INFERENCE] Its conceptual value — 200 auto-generated lexicon categories — is real, but
  as a *dependency* it is a 9-year-old unmaintained package with an unclear PyPI license.
  If we want Empath categories, vendor the lexicon data (subject to licence diligence),
  don't depend on the package.

**`textacy` — stale, not dead.**
- Last release **0.13.0, 2023-04-02**; GitHub last push **2023-09-22** (≈3 years ago),
  2,239 stars, 35 open issues, GH license `NOASSERTION` (PyPI text says Apache 2.0,
  "Copyright 2016 Chartbeat, Inc."). Development Status **4 - Beta**. [SOURCE: PyPI + gh api]
- Declares `spacy~=3.0`, which is satisfied by 3.8.14, and [VERIFIED-LOCAL] a `pip install
  --dry-run textacy` **resolves cleanly**: `Would install ... textacy-0.13.0 ...
  scikit-learn-1.9.0 scipy-1.18.0 networkx-3.6.1 ...`.
- **Risk:** it pulls a heavy scientific stack (scikit-learn, scipy, networkx, floret,
  jellyfish, cytoolz, cachetools, narwhals). [VERIFIED-LOCAL from the dry-run plan]
- What it offers us: text statistics, readability, lexical diversity, keyterm extraction,
  semi-structured information extraction, n-gram/entity extraction.
- **Not present in the portion of universe.json I read.** [SOURCE]
- [INFERENCE] Verdict: 3-year-dormant Beta with a large dependency footprint. Do not adopt
  as a core dependency. If we need one or two of its formulas, reimplement them.

**`spacy-experimental` — incompatible.** Declares `spacy<3.8.0,>=3.3.0`, which **excludes
3.8.x**. [SOURCE: PyPI] Do not plan on it.

**`vaderSentiment` (2020-05-22), `text2emotion` (2020-09-02), `liwc` (2019-12-16),
`liwc-analysis` (2019-03-17), `lexical-diversity` (2020-03-04)** — all 5–7 years without a
release, none is a spaCy component. [SOURCE: PyPI]

### 6.3 HEALTHY and worth using

**`spacytextblob` 5.1.0 — HEALTHY, VERIFIED WORKING.**
- Released **2025-10-30**; `requires_python <3.14,>=3.9`; declares **`spacy>=3.8.7`**
  (i.e. actively tracking current spaCy); license MIT (`license_expression: MIT`);
  Development Status 5. GitHub `SamEdwardes/spacytextblob`: 59 stars, pushed 2025-10-30,
  7 open issues, MIT. [SOURCE: PyPI + gh api]
- In universe.json as `spacy-textblob`, "Adds TextBlob-powered sentiment analysis via a
  `._.blob` extension on `Doc`, `Span`, and `Token`", tags sentiment/textblob. [SOURCE]
- [VERIFIED-LOCAL] Installed and ran:
  ```
  nlp.add_pipe('spacytextblob')
  "This product is absolutely wonderful but shipping was terrible."
  -> polarity 0.0   subjectivity 1.0
  -> assessments [(['absolutely','wonderful'], 1.0, 1.0, None), (['terrible'], -1.0, 1.0, None)]
  ```
- **Note the polarity of 0.0**: +1.0 and −1.0 cancelled to exactly zero. Document-level
  polarity is a poor brand-voice feature; the per-phrase `assessments` list is the useful
  output. [VERIFIED-LOCAL] [INFERENCE on the recommendation.]

**`asent` — HEALTHY, VERIFIED WORKING, and handles negation.**
- GitHub `KennethEnevoldsen/asent`: 115 stars, pushed **2025-10-20**, **0 open issues**,
  MIT. [SOURCE: gh api]
- universe.json: `asent`, "Asent", "Rule-based, VADER-inspired sentiment analysis with a
  modular ruleset and built-in visualizers for interpreting predictions", categories
  pipeline+models. [SOURCE]
- [VERIFIED-LOCAL] `nlp.add_pipe('asent_en_v1')` then
  `"I am not very happy with this terrible service."` →
  `neg=0.441 neu=0.559 pos=0.0 compound=-0.7442 n_sentences=1`, and token polarities
  `[('happy', -2.21482), ('terrible', -2.1)]`.
  **`happy` scored NEGATIVE (−2.21) because asent applied the negation and intensifier.**
  This is precisely the negation-scope-aware scoring a LIWC dictionary cannot do (§4.6),
  already implemented and maintained.
- [UNKNOWN] I did not capture asent's PyPI version/last-release date (my package sweep did
  not include it); GitHub push date 2025-10-20 is the freshness evidence I have.

**`negspacy` 1.1.0 — HEALTHY (fresh), not yet tested here.**
- Released **2026-04-20** — one of the freshest packages in this survey; declares
  `spacy<4.0,>=3.8`; `requires_python >=3.10`; MIT; Development Status 5. GitHub
  `jenojp/negspacy`: 280 stars, pushed 2026-04-20, 3 open issues, MIT. [SOURCE: PyPI + gh api]
- [INFERENCE] It implements NegEx-style negation detection **over `doc.ents`**, which is a
  clinical-NLP idiom. Since our dictionary matches should *not* live in `doc.ents` (§5.7,
  §5.9), negspacy may not fit our architecture directly. Worth a prototype, not a
  commitment.
- **Not present in the portion of universe.json I read.** [SOURCE]

**`spacy-transformers` 1.4.0 — HEALTHY.** Released **2026-03-17**; `spacy<4.1.0,>=3.5.0`;
`requires_python <4.0,>=3.10`; MIT; Dev Status 5. GitHub: 1,408 stars, pushed 2026-03-27,
2 open issues. [SOURCE: PyPI + gh api] Note it declares `<4.1.0`, i.e. it is pre-emptively
4.x-ready.

**`spacymoji` 3.1.0 — usable but stale.** Last release 2023-05-10; `spacy<4.0.0,>=3.0.0`;
MIT; Dev Status 5. In universe.json (`spacymoji`, "emoji detection and metadata"). [SOURCE:
PyPI + universe.json] [INFERENCE] Relevant to us because spaCy already tokenizes emoji
separately (§8) but tags them `NOUN`; spacymoji would give proper emoji flags/descriptions.

**`nrclex` 4.1.0 — surprisingly alive.** Released **2026-03-03**; MIT; `requires_python
>=3.9`; "An affect generator based on TextBlob and the NRC affect lexicon." No spaCy
dependency. [SOURCE: PyPI] [INFERENCE] The NRC Emotion Lexicon is the closest
freely-available analogue to LIWC's emotion categories. **Licence diligence required on the
NRC lexicon data itself, which is separate from the MIT package licence.** [UNKNOWN: NRC
lexicon terms — I did not open them.]

### 6.4 Is there an existing LIWC-adjacent spaCy component?

**No.** [SOURCE + INFERENCE]

- Searching universe.json for LIWC returned nothing: "No entries for **LIWC**, **empath**,
  **textacy**, **negation**, or **hedging** appear in the portion provided." The fetch was
  truncated, so this is not exhaustive. [SOURCE: universe.json fetch]
- The two PyPI packages named for LIWC are both dictionary *parsers* requiring you to own
  the proprietary data, and both are ~7 years stale: `liwc` 0.5.0 (2019-12-16), summary
  "Linguistic Inquiry and Word Count (LIWC) analyzer (**proprietary data not included**)";
  `liwc-analysis` 1.2.4 (2019-03-17), "Driver for LIWC2015 analysis. **LIWC2015 dictionary
  not included.**" [SOURCE: PyPI]
- The nearest maintained dictionary-scoring component in universe.json is **`eMFDscore`**:
  "eMFDscore : Extended Moral Foundation Dictionary Scoring for Python", dictionary/lexicon
  scoring of moral information including "moral patient, agent, and attribute words" and
  vice–virtue metrics; GitHub `medianeuroscience/emfdscore`; categories research+teaching;
  tags morality, dictionary, sentiment. [SOURCE: universe.json] [INFERENCE] Useful as an
  *architectural reference* for "lexicon scoring as a spaCy component", not as a dependency.

**Conclusion [INFERENCE, high confidence]: the LIWC-style counting layer must be written by
us.** §5.11 shows it is ~40 lines. The ecosystem has no maintained component to reuse, and
the only candidates require a LIWC licence we do not have.

Other universe entries found and noted for completeness: `spacy-sentiws` (German SentiWS
token-level sentiment, `Liebeck/spacy-sentiws`), `concepcy` (ConceptNet wrapper,
`JulesBelveze/concepcy`). [SOURCE: universe.json]

---

## 7. `textdescriptives` IN DETAIL

### 7.1 Status: PARTIALLY BROKEN on current spaCy — verified here

| fact | value | source |
|---|---|---|
| latest version | **2.8.4** | PyPI |
| last release | **2024-12-16** (2.8.3 the day before) | PyPI |
| license | **Apache-2.0** | PyPI + GitHub |
| requires_python | `>=3.9` | PyPI |
| declared dep | **`spacy[lookups]>=3.6.0`** (no upper bound) | PyPI `requires_dist` |
| Dev Status | 5 - Production/Stable | PyPI |
| GitHub | 366 stars, **0 open issues**, pushed **2026-05-05**, not archived | gh api |
| recent commits | 2026-03-20 "Merge pull request #382 from HLasse/docs-kinc", 2026-03-19 "docs: Added note to kincaid" | gh api |
| citation | "TextDescriptives: A Python package for calculating a large variety of statistics from text", preprint **arxiv.org/abs/2301.02057** | docs site |

**The signature of the problem:** the repo is being touched (commits through 2026-05) but
**no release has shipped since 2024-12-16**. Recent commits are documentation-only. So
fixes are not reaching PyPI. [SOURCE: gh api releases + commits]

### 7.2 ***THE BREAKAGE*** — `textdescriptives/quality` and `/all` fail

[VERIFIED-LOCAL] `pip install textdescriptives` into the spaCy 3.8.14 / Python 3.12 venv
succeeded and `import textdescriptives` worked (`td version: 2.8.4`, `spacy 3.8.14`). But:

```
nlp.add_pipe("textdescriptives/all")
...
confection._errors.ConfigValidationError:

Config error for 'textdescriptives/quality'
textdescriptives/quality -> top_ngram_range	at root: [2, 4] is not typing.Tuple[int, int]
textdescriptives/quality -> duplicate_n_gram_fraction_range	at root: [5, 10] is not typing.Tuple[int, int]
```

Per-component results, measured: [VERIFIED-LOCAL]

```
OK   textdescriptives/descriptive_stats           -> 15 keys
OK   textdescriptives/readability                 -> 23 keys
OK   textdescriptives/dependency_distance         -> 27 keys
OK   textdescriptives/pos_proportions             -> 44 keys
OK   textdescriptives/coherence                   -> 46 keys
OK   textdescriptives/information_theory          -> 47 keys
FAIL textdescriptives/quality  -> ConfigValidationError (Tuple[int,int])
FAIL textdescriptives/all      -> ConfigValidationError (same, via /quality)
```

**6 of 7 components work. `/quality` breaks, and it takes `/all` down with it.**

Root cause: the config values are serialised as JSON lists `[2, 4]` but the factory
signature annotates them `Tuple[int, int]`, and **current `confection` rejects the list**.
Versions in play: `confection 1.3.3`, `pydantic 2.13.4`, `textdescriptives 2.8.4`.
[VERIFIED-LOCAL]

**Workarounds I tried, and all failed:** [VERIFIED-LOCAL]
1. **Downgrade confection to 1.2.0** → refused: `spacy 3.8.14 requires confection<2.0.0,>=1.3.2,
   but you have confection 1.2.0 which is incompatible.` So the older confection that would
   accept lists is **excluded by spaCy's own pin**. Dead end.
2. **Pass real tuples via `add_pipe(config={...})`** → `ValueError`. The config round-trips
   through JSON-ish serialisation, so tuple-ness is lost before validation.
3. **Construct `Quality` directly** → `TypeError: Quality.__init__() got an unexpected
   keyword argument 'symbols'`. The constructor signature differs from the factory's
   config; I did not find the correct kwargs.

**Is it fixed upstream? No.** I read `src/textdescriptives/components/quality.py` on `main`
and the annotations are **still** `top_ngram_range: Tuple[int, int]` (line 370) and
`duplicate_n_gram_fraction_range: Tuple[int, int]` (line 372). [SOURCE: `gh api
repos/HLasse/TextDescriptives/contents/src/textdescriptives/components/quality.py?ref=main`]

Issue search for `confection` / `Tuple` / `ConfigValidationError` in that repo returned 4
issues, **all closed**, none matching this failure (closest: #343
"quality.duplicate_ngram_fraction(...) expected values ?", 2024-04-09). [SOURCE: `gh api
search/issues`] **[INFERENCE] This defect appears unreported; the repo shows 0 open issues.**

### 7.3 The metrics it DOES provide — enumerated by running it

[VERIFIED-LOCAL] I added each component in isolation and diffed the keys returned by
`td.extract_dict(doc)`. **48 metrics across 6 working components:**

**`textdescriptives/descriptive_stats` — 14 metrics**
```
n_characters, n_sentences, n_tokens, n_unique_tokens, proportion_unique_tokens,
sentence_length_mean, sentence_length_median, sentence_length_std,
syllables_per_token_mean, syllables_per_token_median, syllables_per_token_std,
token_length_mean, token_length_median, token_length_std
```
**Directly relevant [INFERENCE]:** `sentence_length_mean` is a words-per-sentence metric
(LIWC's `WPS`) **plus median and std**, which LIWC does not provide. Std of sentence length
is a genuine brand-voice feature ("we vary our rhythm"). `proportion_unique_tokens` is
type/token ratio.

**`textdescriptives/readability` — 8 metrics**
```
automated_readability_index, coleman_liau_index, flesch_kincaid_grade,
flesch_reading_ease, gunning_fog, lix, rix, smog
```

**`textdescriptives/dependency_distance` — 4 metrics**
```
dependency_distance_mean, dependency_distance_std,
prop_adjacent_dependency_relation_mean, prop_adjacent_dependency_relation_std
```
[INFERENCE] This is the syntactic-complexity proxy from §3.4, computed for us. Mean
dependency distance is a well-established complexity measure and is **exactly** the kind of
metric a dictionary cannot produce.

**`textdescriptives/pos_proportions` — 17 metrics**
```
pos_prop_ADJ, pos_prop_ADP, pos_prop_ADV, pos_prop_AUX, pos_prop_CCONJ, pos_prop_DET,
pos_prop_INTJ, pos_prop_NOUN, pos_prop_NUM, pos_prop_PART, pos_prop_PRON, pos_prop_PROPN,
pos_prop_PUNCT, pos_prop_SCONJ, pos_prop_SYM, pos_prop_VERB, pos_prop_X
```
[INFERENCE] These overlap heavily with LIWC's function-word categories (pronouns,
prepositions, conjunctions, articles, auxiliary verbs) but are **grammatically derived
rather than dictionary-derived** — a cleaner signal, and one whose divergence from LIWC we
should expect and document.

**`textdescriptives/coherence` — 2 metrics**
```
first_order_coherence, second_order_coherence
```
**⚠ [VERIFIED-LOCAL] The coherence component emitted a runtime warning referencing
`sent.similarity(...)`.** `similarity` requires **word vectors**, which `en_core_web_sm`
does not have (0 keys, 0 vectors, §1.5). **Coherence values from `en_core_web_sm` are
meaningless.** Using coherence forces us onto `en_core_web_md` (31 MB) or `lg` (382 MB).
[INFERENCE on the conclusion; the warning and the sm vector counts are verified.]

**`textdescriptives/information_theory` — 3 metrics**
```
entropy, per_word_perplexity, perplexity
```

**`textdescriptives/quality` — [UNKNOWN].** I could not instantiate it, so I cannot list its
metrics. From the failing config I can name four of its *parameters*: `top_ngram_range`,
`top_ngram_min_count`, `duplicate_n_gram_fraction_range`, plus (from the failed direct
construction) `symbols`, `contains`, `top_ngram_chars_range`,
`duplicate_lines_chr_fraction`, `duplicate_paragraphs_chr_fraction`,
`short_long_sentence_length_threshold`, `quality_thresholds`. [VERIFIED-LOCAL from error
messages] The actual output metric names are [UNKNOWN].

### 7.4 Extraction API

[VERIFIED-LOCAL] `td.extract_dict(doc)` returns a **list of dicts** (one per doc), with a
`text` key plus all metric keys. Metrics are cumulative across added components — adding
`information_theory` on top of the others yielded 47 keys total.

The docs site names an `Extractor` page covering `extract_df` / `extract_dict`, but the
landing page I fetched did not contain the signatures. [SOURCE:
`https://hlasse.github.io/TextDescriptives/`] I verified `extract_dict` works by calling it;
**`extract_df`'s exact signature is [UNKNOWN]** (docs page not opened).

Component strings verified to exist in spaCy's factory registry after
`import textdescriptives`: [VERIFIED-LOCAL]
```
textdescriptives/all
textdescriptives/coherence
textdescriptives/dependency_distance
textdescriptives/descriptive_stats
textdescriptives/information_theory
textdescriptives/pos_proportions
textdescriptives/quality
textdescriptives/readability
```

### 7.5 Verdict

**Can it "replace a lot of hand-written code"? Substantially yes — with three caveats.**
[INFERENCE, grounded in §7.2–7.4]

It genuinely gives us 48 verified metrics (readability, descriptive stats, dependency
distance, POS proportions, information theory) that we would otherwise hand-write and
hand-test. Apache-2.0 is permissive. It is in the spaCy universe with a citable paper.

Caveats, in order of severity:
1. **`/all` is unusable — we must add the six working components individually.** Naive
   integration via `/all` fails at startup. This must be encoded in our code and in a test,
   or an innocent refactor to `/all` will break the build.
2. **No release in ~19 months** while spaCy shipped 8 releases, and a real incompatibility
   has gone unfixed and apparently unreported. **Maintenance risk is real.** Mitigation: our
   own smoke test asserting the six components load and produce the expected key count, so
   a future `confection`/`pydantic` bump that breaks a seventh component fails loudly.
3. **Coherence needs vectors** — meaningless with `en_core_web_sm`. Either drop coherence or
   accept `md`.

---

## 8. PRACTICAL CONCERNS: TOKENIZATION DIVERGENCE FROM LIWC

### 8.1 How spaCy tokenizes

Documented algorithm, verbatim from `https://spacy.io/usage/linguistic-features`: [SOURCE]
- Invariant: "`doc.text == input_text` should always hold true."
- "First, the raw text is split on whitespace characters", then "the tokenizer processes the
  text from left to right", checking per substring: "Does the substring match a tokenizer
  exception rule?" and "Can a prefix, suffix or infix be split off?"
- prefix = "Character(s) at the beginning"; suffix = "Character(s) at the end";
  infix = "Character(s) in between, e.g. `-`, `--`, `/`, `…`".
- Exceptions are a "Special-case rule to split a string into several tokens or prevent a
  token from being split", and "The special case rules also have precedence over the
  punctuation splitting."
- Customisation hooks: `prefix_search`, `suffix_search`, `infix_finditer`, `token_match`,
  `url_match`; debug with `nlp.tokenizer.explain(text)`.
- Hyphens specifically: "If you do not want the tokenizer to split on hyphens between
  letters, you can modify the existing infix definition" from `lang/punctuation.py`.
- **Warning:** modifying `nlp.Defaults` after loading a trained pipeline won't take effect —
  "you should modify `nlp.tokenizer` directly."

### 8.2 ***MEASURED*** tokenization behaviour

[VERIFIED-LOCAL] All 42 cases run through `en_core_web_sm`:

**Contractions — split, with a nonword first piece:**
```
"don't"     -> 2  ['do', "n't"]
"can't"     -> 2  ['ca', "n't"]        <-- 'ca' is not a word
"won't"     -> 2  ['wo', "n't"]        <-- 'wo' is not a word
"I'm"       -> 2  ['I', "'m"]
"we're"     -> 2  ['we', "'re"]
"it's"      -> 2  ['it', "'s"]
"y'all"     -> 2  ["y'", 'all']
"she'd've"  -> 3  ['she', "'d", "'ve"]
"cannot"    -> 2  ['can', 'not']       <-- one word becomes two
"gonna"     -> 2  ['gon', 'na']
"wanna"     -> 1  ['wanna']            <-- INCONSISTENT with gonna
"'tis"      -> 2  ["'", 'tis']
"o'clock"   -> 1  ["o'clock"]
```

**Hyphenation — always split (3 tokens for a 1-word compound):**
```
"state-of-the-art" -> 7  ['state','-','of','-','the','-','art']
"well-being"       -> 3  ['well','-','being']
"e-mail"           -> 3  ['e','-','mail']
"co-founder"       -> 3  ['co','-','founder']
"self-service"     -> 3  ['self','-','service']
```

**URLs / emails — kept whole (good):**
```
"https://example.com/path?a=1" -> 1
"www.example.com"              -> 1
"hello@example.com"            -> 1
```

**Hashtags split, @mentions don't (inconsistent):**
```
"#brandvoice" -> 2  ['#','brandvoice']
"@acme"       -> 1  ['@acme']
```

**Numbers / symbols:**
```
"$1,000.50" -> 2  ['$','1,000.50']
"10%"       -> 2  ['10','%']
"3.14"      -> 1
```

**Emoji, emoticons, netspeak:**
```
"I love it 😍🔥" -> 5  ['I','love','it','😍','🔥']   <-- emoji ARE separate tokens
":-)"          -> 1
"<3"           -> 1
"wow!!!"       -> 4  ['wow','!','!','!']
"..."          -> 1
"u r gr8"      -> 3
```

**Whitespace and abbreviations:**
```
"so   spaced" -> 3  ['so','  ','spaced']   <-- a WHITESPACE TOKEN exists
"Ph.D."  -> 1     "U.S.A." -> 1     "e.g."  -> 1
"etc."   -> 2  ['etc','.']                 <-- INCONSISTENT with e.g.
"naïve café" -> 2                          <-- accents fine
```

### 8.3 Token flags on tricky tokens

[VERIFIED-LOCAL] `"Visit https://acme.com/x now #sale 😍 don't @me 50% $9.99"`:

| token | pos_ | is_alpha | is_punct | like_url | like_num | is_stop | lemma_ |
|---|---|---|---|---|---|---|---|
| Visit | VERB | True | False | False | False | False | visit |
| https://acme.com/x | PROPN | False | False | **True** | False | False | (self) |
| now | ADV | True | False | False | False | True | now |
| **#** | **SYM** | False | **True** | False | False | False | # |
| sale | NOUN | True | False | False | False | False | sale |
| **😍** | **NOUN** | **False** | **False** | False | False | False | 😍 |
| do | AUX | True | False | False | False | True | do |
| **n't** | PART | **False** | **False** | False | False | **True** | **not** |
| @me | VERB | False | False | False | False | False | @me |
| 50 | NUM | False | False | False | True | False | 50 |
| **%** | NOUN | False | **True** | False | False | False | % |

Three flag traps [VERIFIED-LOCAL]:
- **Emoji are `is_punct=False`, `is_alpha=False`, `pos_=NOUN`.** So filtering by
  `not is_punct` **keeps** emoji, and filtering by `is_alpha` **drops** them. Neither is
  obviously right; decide explicitly.
- **`n't` is `is_alpha=False` and `is_punct=False`** — so an `is_alpha` word filter
  **silently deletes negation**. This is a correctness bug, not a style choice.
- **`%` is `is_punct=True` but `pos_=NOUN`.** `#` is `is_punct=True`, `pos_=SYM`.

### 8.4 ***THE WORD COUNT ITSELF IS AMBIGUOUS*** — and it is the denominator of every metric

[VERIFIED-LOCAL] For `"We don't quit. Visit https://acme.com — it's 100% free!"`:
```
tokens: ['We','do',"n't",'quit','.','Visit','https://acme.com','—','it',"'s",'100','%','free','!']

len(doc)                                          = 14
len([t for t in doc if not t.is_punct and not t.is_space]) = 10
len([t for t in doc if t.is_alpha])               =  6
len(text.split())                                =  9
```

**Four defensible definitions, spanning 6 to 14 — a 2.3x range.** Every LIWC percentage is
`count / WC`, so **the choice of WC changes every single output number.** LIWC-22 reports
`WC = Total word count` [SOURCE: LIWC-22 manual line 439], but the manual I read does not
specify its tokenization rule precisely enough for me to replicate it. **LIWC's exact WC
definition is [UNKNOWN] from the sources I opened.**

[INFERENCE, high confidence] This must be a single, documented, tested decision in the
tool, surfaced in the output — not an implicit consequence of a list comprehension. My
recommendation: `not is_punct and not is_space`, plus an explicit rule for emoji and for
`n't`.

### 8.5 What LIWC does differently — from the local corpus

The 2001 manual is the most explicit source on LIWC's own tokenization: [SOURCE:
`Linguistic_inquiry_and_word_count_LIWC.txt`]
- §"End of sentence markers and hyphens" (lines 339, 352–363).
- Line 352: "When words start or end with hyphens, they are read by LIWC2001 as **part of
  the word**."
- Line 354: "In cases of hyphenated phrases such as 'this-or-that' LIWC2001 will search
  [the dictionaries]…"
- Lines 359–361: "Watch out for hyphens between phrases, as in 'we went to the store-I
  don't know why.'… hyphens so that both words will be counted."
- Line 363: mentions "quotation marks, asterisks, pound signs, as well as @, #, $, %, ^, &,
  (, ), +, =, etc."
- Lines 216–217: "use of an asterisk (*) at the end of the word signals LIWC2001 to ignore
  all subsequent letters."

LIWC-22 additions: "Dictionaries can now accommodate numbers, punctuation, short phrases,
and even regular expressions. These additions allow the user to read 'netspeak' language…
For example, **'b4' is coded as a preposition and ':)' is coded as a positive tone word**."
[SOURCE: LIWC-22 manual lines 223–230] The `netspeak` category has examples
`:), u, lol, haha*` [line 564], and LIWC reports punctuation categories including
`All punctuation`, `Apostrophes`, `Other punctuation` [lines 774–780].

LIWC's own corpus preprocessing included "removal of email addresses, urls, high numbers
(>5) letters or punctuation marks in a row, html or related tags or code, etc." — and notes
"on rare occasions, this reduced the word count" [SOURCE: LIWC-22 manual lines 1557–1558].

### 8.6 The concrete divergences, enumerated

| phenomenon | LIWC | spaCy | consequence |
|---|---|---|---|
| **Hyphenated compounds** | one word ("read as part of the word", 2001 §) | **3 tokens** (`well`,`-`,`being`) | spaCy's WC is inflated; `well-being` never matches a `well-being` dictionary entry |
| **Stem asterisk across hyphens** | `frustr*` accepts "letters, hyphens, or numbers" | `frustr-ation` → `['frustr','-','ation']` | **the string LIWC matches does not exist as a token** |
| **Contractions** | `don't` counted with apostrophe handling; `Apostrophes` is its own category | `['do',"n't"]`, and `ca`/`wo` are nonwords | WC inflated; `n't` misses a `not` dictionary entry unless `attr="NORM"` (§5.6) |
| **`cannot`** | one word | `['can','not']` | WC inflated by 1 per occurrence |
| **Emoji** | `:)` is a **dictionary entry** in `netspeak`/positive tone | separate token, `pos_=NOUN`, no category | must add emoji to our dictionary ourselves |
| **Hashtags** | `#` listed among punctuation | `['#','brandvoice']` | hashtag text becomes a bare word; `#` counts as punctuation |
| **URLs** | LIWC's *corpus prep* removed urls | kept as one token, `like_url=True` | we must decide: mask (LIWC-like) or count |
| **`wanna` vs `gonna`** | n/a | `wanna`→1, `gonna`→2 | spaCy is internally inconsistent |
| **`e.g.` vs `etc.`** | n/a | `e.g.`→1, `etc.`→2 | spaCy is internally inconsistent |
| **Whitespace runs** | n/a | produce a **token** (`'  '`) | must filter `is_space` or WC is wrong |

### 8.7 Fixes, verified

**Fix 1 — keep hyphenated words whole.** [VERIFIED-LOCAL]
```python
from spacy.util import compile_infix_regex
inf = list(nlp.Defaults.infixes)
keep = [p for p in inf if "-|–|—|--|---|——|~" not in p]   # removed exactly 1 pattern
nlp.tokenizer.infix_finditer = compile_infix_regex(keep).finditer
```
Before: `['state','-','of','-','the','-','art','well','-','being','co','-','founder']`
After:  `['state-of-the-art', 'well-being', 'co-founder', 'e-mail', '2020', '-', '2021']`

Note it correctly still splits the *numeric* range `2020-2021`, because that is a different
infix pattern. This aligns spaCy with LIWC's "hyphens are part of the word" rule.

**⚠ Untested consequence [INFERENCE]:** the tagger and parser were **trained on
hyphen-split text** (the label scheme even contains a `HYPH` tag). Changing the infix rule
puts out-of-distribution tokens in front of the statistical models and **may degrade POS
and parse accuracy**. I did not measure that degradation — **[UNKNOWN]**. This is the
sharpest tension in the whole design: LIWC fidelity and parse accuracy pull in opposite
directions. Recommendation: run two tokenizations, or measure the degradation before
committing.

**Fix 2 — keep contractions whole.** [VERIFIED-LOCAL]
```python
from spacy.symbols import ORTH
nlp.tokenizer.add_special_case("don't", [{ORTH: "don't"}])
# "I don't know" -> ['I', "don't", 'know']
```
Same out-of-distribution caveat, and worse: `n't` carries the `Polarity=Neg` morph and the
`neg` dep label (§4.6). **Merging contractions would destroy our negation detection.**
[INFERENCE, grounded in §4.6] **Recommendation: do NOT do this. Instead use `attr="NORM"`
(§5.6), which fixes dictionary matching without touching tokenization.**

**Fix 3 — inspect what the tokenizer did.** [VERIFIED-LOCAL]
```python
nlp.tokenizer.explain("don't state-of-the-art")
# [('SPECIAL-1','do'), ('SPECIAL-2',"n't"), ('TOKEN','state-of-the-art')]
```
Shows which rule fired per token. Invaluable for debugging count divergence.

### 8.8 Bottom line on LIWC parity

**[INFERENCE, high confidence] Byte-exact parity with official LIWC output is not
achievable via spaCy, and pursuing it is the wrong goal.** Grounds:
1. Different tokenization at four independent points (hyphens, contractions, `cannot`,
   punctuation runs), each shifting WC — the denominator of every metric (§8.4, §8.6).
2. LIWC's exact WC rule is not specified in the manuals I read (§8.4) — **[UNKNOWN]** — so
   we could not verify parity even if we implemented it.
3. LIWC-22's dictionary is proprietary and not installed on this machine, so no
   ground-truth comparison is possible here.
4. LIWC's own preprocessing removed URLs and emails (§8.5), which is a corpus decision, not
   a tokenizer decision.

Recommendation: state "LIWC-*style*", document our WC definition, and if parity ever
matters, validate against real LIWC-22 output on a held-out sample rather than by reasoning
about rules.

---

## 9. ALTERNATIVES WORTH NAMING FOR CONTRAST

### stanza
**stanza 1.14.0, released 2026-07-15** — the freshest release of anything in this research
(15 days old). Apache License 2.0; `requires_python >=3.9`; declares spaCy only as optional
extras (`spacy; extra == "tokenizers"`, `spacy; extra == "visualization"`). GitHub
`stanfordnlp/stanza`: 7,856 stars, 88 open issues, pushed **2026-07-30** (today), not
archived, GH license `NOASSERTION`. [SOURCE: PyPI + gh api]

**When it beats spaCy here [INFERENCE]:** stanza is neural end-to-end and outputs **true
Universal Dependencies**, including a real **morphological analyser (UPOS + XPOS + FEATS)**
rather than spaCy English's tag→POS rule mapping (§2.2). If our brand-voice metrics need
trustworthy morphology (mood, voice as a *morphological* feature, aspect) or if we
internationalise, stanza's annotations are richer and its UD labels are portable to other
languages and to the linguistics literature. It also typically posts higher parsing
accuracy on standard benchmarks. **Cost:** it is torch-based and much slower than spaCy's
CPU `sm` pipeline, and it has no PhraseMatcher-equivalent, so we would hand-write the
dictionary layer anyway. [UNKNOWN: stanza's actual throughput — I did not benchmark it.]

### Stanford CoreNLP
GitHub `stanfordnlp/CoreNLP`: 10,100 stars, 182 open issues, pushed **2026-06-28**, not
archived, **license GPL-3.0**. [SOURCE: gh api]

**When it beats spaCy here [INFERENCE]:** CoreNLP has capabilities spaCy lacks outright —
**constituency parsing**, coreference resolution, OpenIE, and a mature sentiment
annotator. Constituency parses give clause-level structure (S, SBAR, VP nesting) that is a
more direct measure of "clause complexity" than dependency distance. Coreference would let
us track referential chains ("we" → the brand) across sentences.

**⚠ The blocker is legal, not technical: CoreNLP is GPL-3.0** [SOURCE: gh api], versus MIT
for spaCy and Apache-2.0 for textdescriptives/stanza. For a tool that may be distributed or
embedded commercially, GPL-3.0 is a licence-compatibility decision that must go to whoever
owns that call — not an engineering preference. It is also a JVM dependency requiring a
server process. **Recommendation: do not adopt without an explicit licensing decision.**

### NLTK
**nltk 3.10.0, released 2026-07-08**; Apache License, Version 2.0; `requires_python >=3.10`.
GitHub `nltk/nltk`: 14,683 stars, 258 open issues, pushed **2026-07-29**, Apache-2.0.
[SOURCE: PyPI + gh api]

**When it beats spaCy here [INFERENCE]:** NLTK is a *toolkit of corpora and algorithms*
rather than an annotation pipeline, and it is the natural home for the pieces spaCy has no
opinion about: WordNet (sense/hypernym lookups for lexicon expansion), the VADER sentiment
implementation, readability and collocation utilities, and stemmers (Porter/Snowball) if we
ever want stemming rather than lemmatization. For **building and expanding our LIWC-style
dictionary offline**, NLTK's WordNet access is more convenient than anything in spaCy.
It is a poor choice for the runtime annotation layer: slower, no unified `Doc`, no
PhraseMatcher-class gazetteer engine, and its taggers/parsers are well behind spaCy's.

### spacy-transformers
**1.4.0, released 2026-03-17**; MIT; `spacy<4.1.0,>=3.5.0`; `requires_python <4.0,>=3.10`;
GitHub 1,408 stars, pushed 2026-03-27, 2 open issues. [SOURCE: PyPI + gh api]

**When it beats spaCy's CPU models here [INFERENCE, but with hard numbers behind it]:** it
is what powers `en_core_web_trf`, whose parsing is materially better —
**DEP_LAS 93.84 vs 89.92, DEP_UAS 95.19 vs 91.77, TAG_ACC 98.12 vs 97.29** [SOURCE:
release bodies]. Since our passive/imperative/negation-scope recipes ride entirely on the
parse (§4), a ~4-point LAS gain would directly reduce the failure modes I measured.

**But two facts argue against it for this tool:**
1. **trf's sentence segmentation is WORSE: SENTS_F 88.56 vs sm's 90.68, SENTS_R 83.63 vs
   89.39** [SOURCE: release bodies]. Our words-per-sentence metric would degrade.
2. Cost: 436 MB model, plus torch, plus the documented Linux multiprocessing hang ("In
   Linux, transformer models may hang or deadlock with multiprocessing due to an issue in
   PyTorch") [SOURCE: processing-pipelines]. I did not benchmark trf throughput —
   **[UNKNOWN]** — but it will be far below the 8,646 tok/s I measured for `sm`.

[INFERENCE] Reasonable use: run `sm` for production throughput, and `trf` on a sample to
**quantify** how much our style-feature rates move — turning §4's failure modes from
anecdotes into an error bar.

---

## 10. RECOMMENDATIONS FOR THE TOOL (all [INFERENCE], grounded above)

1. **Pin `spacy>=3.8,<3.9` AND pin `click` explicitly.** There is no spaCy 4.x (§1.2), and
   `pip install spacy` is currently broken without `click` (§1.4).
2. **Use `en_core_web_sm`.** lg buys +0.29 DEP_LAS for 370 extra MB (§1.5). Move to `md`
   only if we adopt textdescriptives coherence, which needs vectors (§7.3).
3. **Word count is a first-class, documented, tested decision** — it is the denominator of
   every metric and ranges 6–14 for one sentence (§8.4).
4. **PhraseMatcher with `attr="NORM"` for the dictionary; a prefix trie for stems.** Never
   per-stem REGEX in `Matcher` (2,100x slower, §5.2). `NORM` fixes the `n't` undercount
   (§5.6).
5. **Never call `filter_spans` on dictionary matches; never write them to `doc.ents`.**
   Both destroy the multi-category counts LIWC requires (§5.7).
6. **Custom `@Language.factory` component + `Doc` extensions.** ~40 lines, verified working
   (§5.11). If we cache docs, `DocBin(store_user_data=True)` — the default silently drops
   our counts.
7. **Detect and neutralise ALL-CAPS spans before parsing.** `"BUY NOW"` tags as `NNP NNP`
   and every syntactic feature fails (§4.8).
8. **Adopt textdescriptives, but add the six working components individually, never
   `/all`**, and add a smoke test asserting they load (§7.2, §7.5).
9. **Ship passive-voice with a documented precision caveat.** Adjectival passives ("the
   door is closed") are indistinguishable from true passives in the annotations (§4.2).
10. **Do not use `spacy-readability`** (archived, spaCy 2.x, install fails) or
    `spacy-experimental` (excludes 3.8). Treat universe.json listings as no evidence of
    maintenance (§6.2).
11. **`n_process` is not a win here** (measured slower every time) and requires a
    `__main__` guard on macOS. Get speed by excluding components instead — up to 2.5x
    (§2.6).
12. **Decide the hyphen tokenization tradeoff explicitly.** Keeping hyphens whole matches
    LIWC but feeds out-of-distribution tokens to the tagger/parser; the accuracy cost is
    unmeasured (§8.7).

---

## Sources

### Live web / API sources opened on 2026-07-30

- `https://pypi.org/pypi/spacy/json` — version 3.8.14, `requires_python <3.15,>=3.9`,
  MIT, classifiers, full release history, `requires_dist`.
- `https://pypi.org/pypi/typer/json` and `https://pypi.org/pypi/typer/{0.15.4,0.19.2,0.20.0,0.27.0}/json`
  — establishing that typer 0.27.0 dropped its `click` dependency.
- `https://pypi.org/pypi/<pkg>/json` for: textdescriptives, spacy-readability, textacy,
  spacytextblob, empath, spacy-transformers, spacy-lookups-data, spacymoji, negspacy,
  vaderSentiment, nrclex, text2emotion, spacy-wordnet, lexical-diversity, pyphen, liwc,
  liwc-analysis, spacy-huggingface-pipelines, spacy-experimental, stanza, nltk.
- `gh api repos/explosion/spacy-models/releases/tags/en_core_web_sm-3.8.0` (and md, lg, trf)
  — full release bodies: pipeline lists, vectors, sources, license, model size, complete
  label schemes, complete accuracy tables, checksums, install commands.
- `gh api repos/explosion/spacy-models/releases/tags/en_core_web_hftrf-3.8.1` — the
  safetensors repackage release body.
- `gh api repos/explosion/spacy-models/releases?per_page=100 --paginate` — full English
  model release tag inventory.
- `gh api repos/explosion/spaCy/releases`, `.../branches` — v3.8.x-only releases; `v4`/`v5`
  branches exist with no release.
- `gh api repos/{explosion/spaCy, explosion/spacy-transformers, HLasse/TextDescriptives,
  chartbeat-labs/textacy, SamEdwardes/spacytextblob, mholtzscher/spacy_readability,
  KennethEnevoldsen/asent, Ejhfast/empath-client, jenojp/negspacy, stanfordnlp/stanza,
  stanfordnlp/CoreNLP, nltk/nltk}` — stars, open issues, pushed_at, archived, license.
- `gh api repos/HLasse/TextDescriptives/releases`, `.../commits`,
  `.../contents/src/textdescriptives/components/quality.py?ref=main`,
  `gh api search/issues?q=repo:HLasse/TextDescriptives...` — release gap, doc-only recent
  commits, unfixed `Tuple[int,int]` annotations at lines 370/372, no matching open issue.
- `https://spacy.io/models/en` (WebFetch) — names the four English packages; **renders
  "Unable to load model details from GitHub"** with no accuracy/size/speed data.
- `https://spacy.io/usage/processing-pipelines` (WebFetch) — component/creates table,
  factory names, `nlp.pipe` batching, `n_process` and `spawn`/macOS/Windows/GPU/PyTorch
  warnings, disable-vs-exclude semantics, `select_pipes`, inspection attributes. States no
  throughput numbers.
- `https://spacy.io/usage/linguistic-features` (WebFetch) — noun_chunks definition and
  syntax-iterator caveat, the four sentence-segmentation options and the senter-vs-parser
  recall tradeoff, `Token.morph`/`MorphAnalysis`, the rule-based tag→POS/morph path,
  attribute_ruler's role, tokenizer algorithm and prefix/suffix/infix/exception
  customisation, the hyphen-infix advice, the `nlp.Defaults` warning.
- `https://raw.githubusercontent.com/explosion/spaCy/master/website/meta/universe.json`
  (WebFetch, **truncated**) — entries `spacy_readability`, `textdescriptives`,
  `spacy-textblob`, `asent`, `spacy-sentiws`, `eMFDscore`, `concepcy`, `spacymoji`. No
  LIWC/empath/textacy/negation/hedging entries in the portion returned.
- `https://hlasse.github.io/TextDescriptives/` (WebFetch) — component page list, spaCy v3
  statement, citation (arxiv.org/abs/2301.02057), support channels. Does not contain metric
  names or API signatures.
- context7 `/websites/spacy_io` — API detail for Sentencizer (assigned attributes, config
  defaults), Morphologizer (assigned attributes, config), Tagger construction,
  DependencyParser, Lemmatizer `mode`; `PhraseMatcher.__init__` (attr/ORTH/LOWER/validate);
  `Matcher` full supported-attribute table and operator table; and the verbatim
  "token matcher vs. phrase matcher" guidance from
  `https://spacy.io/usage/rule-based-matching`.
- context7 `resolve-library-id` for "spaCy" — returned `/websites/spacy_io`,
  `/explosion/spacy`, `/explosion/spacy-transformers`, `/explosion/spacy-llm`,
  `/explosion/spacymoji`.

### Local corpus (line numbers from the `pdftotext -layout` extractions)

- `extracted/LIWC-22Manual-DevelopmentandPsychometrics.txt`
  — lines 204–230 (dictionary size "over 12,000 words, word stems, phrases, and select
  emoticons"; the `cried`/10-categories multi-category example; the `hungr*` asterisk rule
  and "all letters, hyphens, or numbers"; LIWC-22 regex/phrase/netspeak support; "b4" and
  ":)"); line 439 (`Word count WC Total word count`); line 444 (`Words per sentence WPS
  Average words per sentence`); line 564 (netspeak examples `:), u, lol, haha*`); lines
  774–780 (punctuation/apostrophe categories); lines 1557–1558 (corpus preprocessing:
  removal of emails, urls, long letter/punctuation runs, html).
- `extracted/Linguistic_inquiry_and_word_count_LIWC.txt`
  — lines 216–217 (asterisk "ignore all subsequent letters"); lines 339, 352–363 ("End of
  sentence markers and hyphens"; hyphens read as part of the word; "this-or-that";
  punctuation character list); lines 582, 588–591 (2001 dictionary "2,300 words and word
  stems"; the `hungr*` example and asterisk semantics).
- `extracted/TausczikPennebaker2010.txt` and
  `extracted/2503.05992v2.txt` — used as the **real-prose
  benchmark corpus** for the §2.6 throughput and §5.2 matcher measurements (46,191 and
  45,802 tokens respectively). Not cited for factual claims.

### Local empirical verification (this machine, 2026-07-30)

Venv `/tmp/spv`: Python 3.12.11, spaCy **3.8.14**, `en_core_web_sm` **3.8.0**,
textdescriptives **2.8.4**, spacytextblob, asent, confection 1.3.3, pydantic 2.13.4,
numpy 2.5.1, thinc 8.3.13, typer 0.27.0. macOS arm64, 16 CPUs.

Probe scripts written and executed: `/tmp/verify1.py` (pipe names, `analyze_pipes`),
`/tmp/verify2.py` (POS/dep/morph on 22 style cases), `/tmp/bench2.py`, `/tmp/bench3.py`,
`/tmp/bench4.py` (throughput: synthetic-repeated, distinct-synthetic, real-prose),
`/tmp/match.py` (PhraseMatcher vs Matcher-REGEX vs pure Python at 20k patterns),
`/tmp/match2.py` (overlap handling, `filter_spans`, Matcher attribute probes, extension
attributes, DocBin round-trip), `/tmp/tok.py` (42 tokenization cases + token flags + WC
definitions), `/tmp/tok2.py` (infix/special-case customisation, noun_chunks,
`has_annotation`, morph API, negation subtree), `/tmp/recipe.py` (22-case labelled
passive/imperative/question scoring + modality), `/tmp/stems.py` (stem trie, hyphen
divergence, case fragility), `/tmp/final.py` (custom factory + extensions + NORM/LEMMA
matching), `/tmp/td.py`, `/tmp/td2.py`, `/tmp/td3.py`, `/tmp/td4.py` (textdescriptives
component-by-component metric enumeration and failure isolation).
