# Empirical Probe: spaCy vs LIWC Counting, and Syntactic Feature Viability

Run by the orchestrator on the actual machine, not reasoned from documentation. Everything
here is a measured result that a design must accommodate.

Environment: fresh venv at `.venv`, Python 3.12.11,
**spaCy 3.8.14**, **en_core_web_sm 3.8.0**, pipeline
`['tok2vec', 'tagger', 'parser', 'attribute_ruler', 'lemmatizer', 'ner']`.

## 0. Install gotcha, confirmed

`pip install spacy` alone yields a package that **fails to import**:

```
ModuleNotFoundError: No module named 'click'
  spacy/cli/_util.py:18  from click import NoSuchOption
```

spaCy 3.8.14 resolves typer 0.27.0, which no longer hard-depends on `click`, but spaCy's CLI
module imports `click` directly at package-import time. Fix: install `click>=8.0` explicitly.
Resolved set that works: spacy 3.8.14, thinc 8.3.13, numpy 2.5.1, pydantic 2.13.4,
typer 0.27.0, click 8.4.2, weasel 1.0.0, srsly 2.5.3, catalogue 2.0.10.

Pin `click` explicitly in the dependency list. This is not theoretical — it broke on first
install here.

## 1. Tokenization divergences from LIWC's counting model

LIWC counts *words* and has multi-word dictionary entries. spaCy's tokenizer splits on
different boundaries. Measured cases:

| Input | spaCy tokens | LIWC-relevant consequence |
|---|---|---|
| `I don't have time.` | `I / do / n't / have / time / .` | LIWC has `don't have` as a **single `lack` entry**. spaCy has split it across three tokens, two of which (`do`, `n't`) are separate LIWC categories (`auxverb`, `negate`). Matching must run over token *sequences*, not tokens. |
| `We can't wait` | `We / ca / n't / wait` | `ca` is not a word. Any dictionary lookup on token text alone fails; needs `norm_`/lemma or sequence matching. |
| `state-of-the-art` | `state / - / of / - / the / - / art` | 1 display word becomes 4 words + 3 punctuation. Inflates `article`, `prep`, and function-word rates; deflates `BigWords`. |
| `brand's` | `brand / 's` | `'s` becomes a token. Changes the word denominator. |
| `:)` | `:)` with **`is_punct=True`** | LIWC codes `:)` as a **positive-tone word** (manual p.5). Filtering `is_punct` silently deletes an affect signal. |
| `🔥` | `🔥` with `is_punct=False`, `pos=NOUN` | Emoji survive a punct filter but count as ordinary words, inflating the denominator. Inconsistent with the `:)` treatment. |
| `gotta` | `got / ta` | Netspeak splits into non-words. |
| `https://example.com/a?b=1` | single token | Good — but LIWC's corpus prep **removed URLs entirely** (manual p.34). To compare against LIWC norms we must strip URLs too. |
| `#BrandVoice` | `# / BrandVoice` | Hash split off. |
| `Dr. Smith went to Acme Inc. on Jan. 5. He stayed.` | correct 2 sentences | spaCy handles abbreviations correctly; a naive period-split gives 5. |

### The BigWords result — the headline number

`BigWords` is defined by LIWC as "percent words 7 letters or longer". Marketing copy is dense
with hyphenated compounds, and the tokenization choice changes the answer dramatically. On a
39-word sample of realistic brand copy (`purpose-built`, `state-of-the-art`,
`forward-thinking`, `world-class`, `one-size-fits-all`):

| Tokenization | Words | Big words | BigWords |
|---|---|---|---|
| spaCy default | 39 | 8 | **20.51%** |
| whitespace (compound = 1 word) | 29 | 10 | **34.48%** |

**Divergence: 13.97 percentage points.**

For scale, the between-register standard deviation of `BigWords` across all sixteen LIWC norm
corpora is roughly 2.5 to 6.7 (manual Table 3). So an arbitrary, undocumented tokenization
decision moves this variable by **two to five standard deviations** — far more than any real
difference between two brands. The same mechanism perturbs every function-word rate, because
splitting `state-of-the-art` injects three extra `article`/`prep` tokens.

**Design consequence.** Tokenization is not an implementation detail to be settled later; it
is a measurement instrument choice that dominates the signal. It must be specified, frozen,
version-pinned, and reported alongside every number. Two brand profiles computed under
different tokenizer versions are not comparable.

### The WPS / sentence-segmentation result

`WPS` is a LIWC summary variable *and* an input to `Analytic`. Web copy is full of headline
stacks and bullet lists with no terminal punctuation. Measured on a four-line stack
(`Ships free / Order today / No minimum / Cancel anytime`):

- Intended: 4 sentences, WPS = 2.00
- spaCy parser: **2 sentences**, WPS = **4.00** — a 2x error

The parser merges newline-separated fragments because there is no sentence-final punctuation
to anchor on. Any brand corpus ingested from HTML will hit this on every hero section, nav
label, bullet list, and CTA.

**Design consequence.** Sentence segmentation for marketing copy cannot rely on the parser
alone. Block-level HTML structure (`<li>`, `<h1>`, `<p>`, `<br>`) carries the sentence
boundaries and must be preserved through ingestion and injected as explicit boundaries. This
means the HTML-to-text step is part of the measurement instrument, not preprocessing.

## 2. Syntactic features: these genuinely work, and this is the case for spaCy

The features LIWC cannot produce at all are exactly the ones brand voice guidelines actually
talk about ("use active voice", "be direct", "don't hedge"). Measured separation on
purpose-built samples:

| Sample | Passive | Imperative | Modal (MD) | Question |
|---|---|---|---|---|
| Active/imperative marketing | 0.0% | **80.0%** | 0.0% | 0% |
| Passive corporate | **100.0%** | 0.0% | 4.5% | 0% |
| Modal/hedged | 0.0% | 0.0% | **20.0%** | 0% |
| Question-led | 0.0% | 33.3% | 9.1% | **100%** |

Clean, near-total separation on the dimension each sample was built to exhibit. These are
real, cheap, interpretable signals that no dictionary can produce.

### Recipes that work

- **Passive voice**: any token in the sentence with `dep_ in {nsubjpass, auxpass, agent}`.
  Correctly caught all four hard variants: canonical (`was designed by`), *get*-passive
  (`gets shipped` → `auxpass`), adjectival (`is optimized`), and reduced relative
  (`Products sold here are guaranteed`). Robust.
- **Modality/hedging**: `token.tag_ == "MD"`. Caught `may, might, could, should, would`
  exactly. Robust and trivially cheap.
- **Questions**: sentence ends in `?`. Trivially robust.

### Recipe that is fragile — found a real defect

**Imperative** detection via "ROOT is `VB` with no nominal subject" has a confirmed false
positive:

```
"Why wait?"  ->  ROOT='wait'(VB), no nsubj  ->  classified IMPERATIVE
```

It is an interrogative, not an imperative. The rule must additionally exclude sentences
ending in `?` and sentences containing a `WRB`/`WP` wh-word in the pre-root span.

Correctly *rejected* the two adversarial cases:
- `Ship dates vary by region.` → ROOT `vary`(VBP), `Ship` is `compound`. Not imperative. Good.
- `Faster checkout. Zero fees.` → ROOT is a NOUN. Not imperative. Good.

But note the last case exposes a deeper issue: **verbless elliptical headlines are extremely
common in marketing copy and fall outside every verb-based recipe**. `Faster checkout.`
`Zero fees.` register as neither active nor passive nor imperative. A design that reports
"passive voice rate" over a corpus of such fragments is computing a rate over a denominator
of sentences that mostly cannot be either. The rate must be reported over *sentences that
contain a finite verb*, with the verbless fraction reported separately as its own
(interesting) stylistic feature.

## 3. Punctuation must be retained

LIWC-22 outputs seven punctuation variables — `AllPunc, Period, Comma, QMark, Exclam,
Apostro, OtherP` (confirmed present in the published norm table, see
[00-orchestrator-verified.md](00-orchestrator-verified.md)). Exclamation-mark rate is a
genuinely useful brand-voice signal.

So the pipeline cannot discard punctuation, and it must treat `:)` as a word while treating
`.` as punctuation — a distinction spaCy's `is_punct` does not make. A custom classification
layer is required over spaCy's token attributes.

## 4. Bottom line for the design

1. spaCy is the right processing layer, but **for its syntax, not its counting**. The
   dependency parse buys features LIWC structurally cannot produce, and those features
   separate brand-voice styles cleanly.
2. A spaCy-based reimplementation of LIWC *category percentages* will not be numerically
   comparable to official LIWC output. Measured 14-point divergence on `BigWords` and 2x on
   `WPS` from tokenization alone, before any dictionary question is reached.
3. Therefore: do not claim LIWC compatibility, do not compare our numbers to published LIWC
   findings, and do not name our outputs after LIWC variables.
4. Tokenizer, model version, and HTML-to-text rules are part of the instrument. Pin them,
   record them in every profile, and treat a change to any of them as invalidating prior
   profiles.

## Reproduction

Probe scripts as run: `/tmp/tok_probe.py`, `/tmp/probe2.py`, `/tmp/probe3.py`. These should be
promoted into the repository as characterization tests when implementation starts — they
encode the divergences the design is built around, and they should fail loudly if a
dependency upgrade changes tokenization behaviour.
