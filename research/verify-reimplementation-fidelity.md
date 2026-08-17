# Adversarial Verification: "A spaCy-based reimplementation will produce LIWC-comparable numbers"

Role: adversarial verifier. Task was to try to **break** the claim on the mechanics of counting,
not to support it. Date: 2026-07-30. Environment: macOS darwin 25.5.0, Python 3.12.11,
spaCy **3.8.14** + `en_core_web_sm` **3.8.0** in `.venv`.

Every number below is either (a) quoted from a source I opened, or (b) measured by a script I
ran on this machine. No number is asserted from memory. Where a source is silent, I say
UNDOCUMENTED rather than inferring.

---

## 0. Verdict up front

**REFUTED** for numerical comparability. **PARTIALLY TRUE, conditionally**, for rank-order
comparability — and the condition fails on exactly the corpus a brand-voice tool would use.

The claim fails for a reason stronger than "the summary variables are proprietary" (which the
research phase already established). It fails at the level of **word counting**, i.e. the
denominator of every single percentage variable, before any dictionary or formula question is
reached. And the killer is not that spaCy is wrong — it is that **LIWC's own vendor documents
two mutually incompatible tokenizers under its own brand**, so "LIWC-comparable" does not
name a single target.

---

## 1. The decisive finding: there is no single "LIWC number" to be comparable to

Source: <https://docs.receptiviti.com/frameworks/proportional-frameworks/liwc>, retrieved
2026-07-30, HTTP 200, 99,154 bytes saved to `/tmp/recep_liwc.html`. Section heading verbatim:
**"LIWC API vs LIWC Academic Desktop Processing Differences: What to Expect"**. Receptiviti is
the vendor with, per the LIWC-22 EULA, exclusive commercial distribution rights to LIWC — so
this is a first-party statement about LIWC's own behaviour, not third-party commentary.

The table, extracted verbatim from the page HTML:

| Feature | API Behavior | Desktop Behavior |
|---|---|---|
| **URLs** | "Counts the URL as a unit, but does **not** analyze the words or punctuation inside it." | "Counts both punctuation and words within the URL." |
| **Hashtags** | "Counts `#` under `OtherP`. Attempts to split the following word unless it matches a dictionary entry exactly." | "Doesn't count `#` under `OtherP`. Only scores the word if it matches the dictionary as a whole." |
| **Numbers with Punctuation** | "Treats punctuated numbers as a **single item**. E.g., `20,000.00` = one number." | "Counts each part separately (e.g., 20,000.00 = three numbers)." |
| **Parentheses** | "Counts full pairs as one unit, and adds 1 to `OtherP` for a pair like `(some text)`." | "Also counts parentheses in pairs, but adds 2 to `OtherP` for `(some text)`." |
| **Dictionary Bigrams** | "Counts each word in a bigram (e.g., \"each other\") **separately**." | "Treats dictionary bigrams as **one token**, affecting word and six-letter word counts." |
| **Titles (Mr., Ms.)** | "Counts both with and without periods as words and **doesn't** trigger sentence breaks." | "Period titles cause a **sentence break**; both forms are skipped unless matched in the dictionary." |
| **OtherP Category** | "Recognizes more symbols (including mathematical ones)." | "Fewer symbols are assigned to this category." |
| **Ellipses (...)** | "Groups all ellipsis forms under `OtherP` as a single unit." | "Treats `...` as separate punctuation unless encoded as a true ellipsis." |
| **Hyphens & Apostrophes** | "**Always splits** on hyphens and apostrophes to count words independently." | "**Does not split**, potentially causing proportional measures > 1." |

Also on the same page, verbatim:

> "The LIWC dictionary is composed of approximately 6,400 words, word stems, and select emoticons."
> "LIWC measures will range between `0` and `1`."
> "The asterisk denotes the acceptance of all letters, hyphens, or numbers following its appearance."

Five things follow, and each independently damages the claim:

1. **The two official LIWC implementations disagree with each other on nine counting rules.**
   The vendor documents this as expected behaviour, not as a bug. "LIWC-comparable" is therefore
   ambiguous: comparable to which?
2. **The Desktop row on Hyphens & Apostrophes is an admission of a defect.** "Does not split,
   potentially causing proportional measures > 1." A percentage-of-total-words variable
   exceeding 100% means the numerator counts sub-word matches against a denominator that
   doesn't. So LIWC-22 desktop's own arithmetic is not internally closed on hyphenated text —
   which is precisely the register a brand-voice tool targets.
3. **The Dictionary Bigrams row answers the token-consumption question — for the desktop only,
   and in the direction that maximally diverges from spaCy.** "Treats dictionary bigrams as
   **one token**, affecting word and six-letter word counts." So on the desktop, matched
   multi-word entries *do* consume their tokens and *do* shrink WC. The API does the opposite.
   §4 below quantifies what that costs.
4. **The API scale is 0–1, the desktop scale is percentages.** So even a perfect
   reimplementation of one path is off by a factor of 100 from the other.
5. **The "approximately 6,400 words" figure contradicts the LIWC-22 manual's "over 12,000
   words, word stems, phrases, and select emoticons"** (manual p.5, extracted text line 204).
   The dictionary served by the commercial API is not the LIWC-22 dictionary described by the
   LIWC-22 manual. This corroborates the licensing reader's `liwc15` finding from a second,
   independent part of Receptiviti's docs.

---

## 2. What the primary manuals do and do not specify about counting

### LIWC-22 Development Manual (local corpus, `pdftotext -layout`)

Line 204–215, verbatim:

> "The internal dictionary is composed of over 12,000 words, word stems, phrases, and select
> emoticons. ... For example, the word cried is part of 10-word categories: affect, tone_pos,
> emotion, emo_neg, emo_sad, verbs, focuspast, communication, linguistic, and cognition. Hence,
> if the word cried is found in the target text, each of these 10 subdictionary scale scores
> will be incremented. ... the dictionary includes the stem hungr* which allows for any target
> word that matches the first five letters to be counted as 'food' word (including hungry,
> hungrier, hungriest). **The asterisk, then, denotes the acceptance of all letters, hyphens, or
> numbers following its appearance.**"

Line 223–227, verbatim:

> "Dictionaries can now accommodate numbers, punctuation, short phrases, and even regular
> expressions. These additions allow the user to read \"netspeak\" language ... For example,
> \"b4\" is coded as a preposition and \":)\" is coded as a positive tone word."

Grep results over the full 2,095-line extracted manual:

- `emoji` — **0 hits**. Confirmed by `grep -c -i emoji` on both manuals: 0 and 0.
- `emoticon` — **1 hit** (line 204, "select emoticons").
- `lower.?case|upper.?case|case.sensitiv|capitaliz` — **0 hits**. Case handling is undocumented
  for LIWC-22.
- `words per sentence` — 2 hits, both descriptive ("Average words per sentence"). **No sentence
  boundary rule is stated anywhere in the LIWC-22 manual.**

So the LIWC-22 manual specifies: trailing-wildcard semantics (loosely), multi-category
incrementing, that phrases and punctuation can be entries, and that `:)` is a tone_pos word.
It does **not** specify: tokenization, what a word is, case folding, sentence detection, whether
matched phrases consume tokens, maximum phrase length, Unicode emoji, or the `.dicx` format.

### LIWC2001 manual (local corpus) — the only place LIWC ever documented tokenization

This is the crucial archaeology. LIWC2001 is the last version whose manual specifies counting
mechanics, and its rules are the **opposite** of spaCy's on every point that matters.

Line 352–361, verbatim:

> "When words start or end with hyphens, they are read by LIWC2001 as part of the word.
> LIWC2001, for example, lists \"self-esteem\" as a meaningful word in one of its dictionaries.
> In cases of hyphenated phrases such as \"this-or-that\" LIWC2001 will search for a single word
> and won't find it. To correct, change \"this-or-that\" to \"this - or - that\". ... Watch out
> for hyphens between phrases, as in \"we went to the store-I don't know why.\" LIWC2001 will
> think that \"store-I\" is one word."

Line 333–338, verbatim:

> "Common verb contractions are in the dictionary and do not need to be changed. These include:
> don't, won't, isn't, shouldn't, can't, couldn't, I'm, I'll, I'd, we're, we'd, you're, he's,
> it's, etc. **Most others will be simply counted as possessive nouns: \"Sally's shoes\" will be
> counted the same way as \"Sally's going to the store.\"**"

Line 340–351, verbatim:

> "Two of the 74 output variables are based on end-of-sentence markers: words per sentence (WPS)
> and percentage of sentences ending in question marks (Qmarks). **All periods (.), question
> marks, and exclamation points are counted as end of sentence marks.** ... common abbreviations
> (such as \"Dr.\", \"Ms.\", \"U.S.A.\", \"D.O.A.\") will be counted as multiple sentences unless
> the periods are removed. Be careful that the removal of the periods doesn't make a new word.
> For example, the United States, or \"U.S.\", becomes \"US\" (1st person plural pronoun) when the
> periods are removed. ... Because \"a.m.\" without the periods is a verb, \"am\", change time to
> 6am or 7:30pm."

Line 362–364, verbatim:

> "Note that LIWC2001 **ignores all other punctuation marks**: commas, colons, semi-colons,
> quotation marks, asterisks, pound signs, as well as @, #, $, %, ^, &, (, ), +, =, etc. unless
> they represent emoticons."

Line 295–296, verbatim: "LIWC2001 converts all text files to lower case before processing them".

Line 507–508, verbatim: "All variables (except raw word count [WC], words per sentence [WPS],
and percentage of sentences ending in question marks [Qmarks]) reflect **percentage of total
words**."

Line 216–217, verbatim, on wildcards: "Word-stems are partial words terminated by an asterisk.
Thus, in the dictionary, use of an asterisk (*) at the end of the word signals LIWC2001 to
**ignore all subsequent letters**."

Line 159–171 documents a *user setting* for numerals: "The 'Extras…' item of the 'Categories'
menu allows you to determine how LIWC2001 handles numerals (e.g. 12, 38, 156), abbreviations
(e.g. U.S.A.) and emoticons ... you can have LIWC2001 ignore them ... or have them listed as
separate categories ... Numerals can also be added to an assigned number category."

**Consequence.** Whether numerals count toward the denominator was historically a *user-toggled
option*. LIWC-22's behaviour is undocumented. So "total words" — the denominator of all ~111
percentage variables — is not a fixed quantity even within the LIWC product line.

### liwc.app help pages (retrieved 2026-07-30)

<https://www.liwc.app/help/howitworks> — verbatim: LIWC "reads a given text and compares each
word in the text to the list of dictionary words," then "calculates the percentage of total
words in the text that match each of the dictionary categories." Each dictionary is "a list of
words, word stems, emoticons, and other specific verbal constructions." Length caveat: "the
more words that you analyze, the more trustworthy are the results," and anything "with fewer
than 25-50 words" warrants skepticism.

**Silent on**: tokenization, the definition of a word, punctuation stripping, contractions,
hyphens, apostrophes, emoji, wildcard syntax, n-gram handling, longest-match precedence, case
sensitivity, sentence-boundary detection.

<https://www.liwc.app/help/liwc> — verbatim: "Most of the LIWC output variables are percentages
of total words within a text." "WC is the raw number of words within a file. WPS is the mean
number of words within each sentence within the file." On short texts: "LIWC-22 considers this
data as missing," which "typically occurs with very short texts." **No numeric minimum is
published.**

<https://www.liwc.app/help/workbench> — I fetched it specifically looking for dictionary entry
syntax. It documents the GUI (Add Row, Add Column, X-marks-membership, "Check For Problems")
and format support ("can read both old LIWC dictionary formats ... plus the new LIWC-22
dictionary format") but states **nothing** about wildcards, phrases, regex, punctuation
entries, case sensitivity, `.dicx` internals, or match resolution.

`https://www.liwc.app/help/dictionaries` — **HTTP 404** (checked directly with curl). The full
help index (scraped from `/help`) is: aon, cli, compare-frequencies, contextualizer, eula, faq,
howitworks, liwc, lsm, mem, privacy, psychometrics-manuals, tutorial-videos, workbench. There
is no tokenization or dictionary-format page.

**Conclusion of §2: the counting mechanics of LIWC-22 are not publicly specified.** A
reimplementation cannot be made to agree with an unspecified target. This is a stronger
objection than "it will diverge" — it is "there is no documented behaviour to converge on."

---

## 3. Measured divergences, per axis, with direction and magnitude

All measurements from scripts in `/tmp/bvprobe/`. The scaling metric is LIWC's **own published
within-register standard deviation**, taken from the official companion norms workbook
(`research/liwc22_norms.csv`, derived from
`LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx`, sheet dated 2022-12-14). A policy-induced
spread exceeding 1 SD means the arbitrary implementation choice moves the number more than a
typical document-to-document difference inside the reference corpus.

### 3.0 Raw spaCy tokenization of the hard cases (measured)

| Input | spaCy 3.8.14 tokens | LIWC's documented/implied treatment |
|---|---|---|
| `I don't have time.` | `I / do / n't / have / time / .` | `don't have` is a **single `lack` dictionary entry** (manual line 543). Desktop consumes it as **one token**. |
| `We can't wait.` | `We / ca / n't / wait / .` | `ca` is not a word. Any exact-match lookup on `token.text` fails. |
| `state-of-the-art` | `state / - / of / - / the / - / art` (7 tokens) | LIWC2001: read as **part of the word** (1 word). Receptiviti API: always splits. |
| `the brand's promise` | `the / brand / 's / promise` | LIWC2001: "Sally's shoes" counted as one possessive noun. |
| `Prices from 20,000.00 dollars.` | `Prices / from / 20,000.00 / dollars / .` — number is **one** token | Desktop: "**three** numbers". API: one. spaCy agrees with the API here, not the desktop. |
| `:) :( :-) ;-) :D` | 5 tokens; `:)`, `:(`, `:-)` have **`is_punct=True`**, `;-)` is `pos_=X`, `:D` is `is_punct=False`/`pos_=PUNCT` | LIWC-22 codes `:)` as a **positive tone word** (manual line 227). A pipeline filtering `is_punct` **deletes an affect signal**. Note spaCy is internally inconsistent: `:D` is not `is_punct`. |
| `Love it 🔥😀❤️` | `Love / it / 🔥 / 😀 / ❤ / ️` — 4 emoji tokens from 3 glyphs (ZWJ/VS16 splits `❤️`), `is_punct=False`, `pos_` in {VERB, ADJ, X, NUM} | The word "emoji" appears **0 times** in either LIWC manual. Behaviour UNKNOWN. spaCy counts them as ordinary words, inflating the denominator, and inconsistently with `:)`. |
| `👍` alone | 1 token, `is_punct=False`, **`pos_=PUNCT`** | spaCy's own attributes contradict each other on the same glyph class. |
| `gotta wanna gonna b4 u lol haha omg` | `got / ta / wanna / gon / na / b4 / u / lol / haha / omg` | `b4` is a LIWC **preposition** entry (manual line 227). spaCy splits `gotta`→`got`/`ta` and `gonna`→`gon`/`na`, producing non-words. |
| `Visit https://example.com/a?b=1 now` | URL is **one** token | Desktop: "Counts both punctuation and words within the URL." API: as a unit. LIWC's own Test Kitchen **stripped URLs before scoring** (manual line 1557). Three different behaviours. |
| `#BrandVoice @acme` | `# / BrandVoice / @acme` | API counts `#` under `OtherP`; desktop does not. |
| `Mr. Smith met Ms. Jones at Acme Inc. on Jan. 5. He left.` | **2 sentences** (correct) | LIWC2001: "**All** periods ... are counted as end of sentence marks" → 5 sentences. Receptiviti desktop: "Period titles cause a **sentence break**." spaCy is *better* and therefore *divergent*. |
| `Ships free\nOrder today\nNo minimum\nCancel anytime` | **2** sentences (parser merges across newlines) | Intended: 4. WPS error of 2x. |

### 3.1 Total words — the denominator (direction: **spaCy inflates**; magnitude: up to **1.86x**)

Measured on a 39-word realistic hero/social/longform brand corpus (`/tmp/bvprobe/p2.py`,
`p3.py`):

| Counting policy | WC (small sample) | WC (3-channel corpus) |
|---|---|---|
| spaCy all non-space tokens | 65 | 157 |
| spaCy non-punct tokens | 46 | 121 |
| spaCy `is_alpha` only | 41 | 107 |
| no-split, desktop-like regex | 36 | 102 |
| whitespace split | 35 | 100 |

**Range 35–65, ratio 1.86x** on the small sample; 100–157, **1.57x** on the larger one.
Direction is systematic: spaCy splits, so it inflates WC, so it **deflates every percentage
whose numerator does not also split**.

Note also: `n't` has `is_alpha=False`. So an `is_alpha` denominator filter **silently deletes
negation**. And `'s`, `n't`, `'re`, `'ll` all have `is_punct=False`, so a `not is_punct` filter
keeps them as words — which no LIWC version does.

### 3.2 BigWords (direction: **spaCy under-reports**; magnitude: **10.5 pp = 1.5–2.5 SD**)

`BigWords` is "percent words 7 letters or longer". Measured on the 3-channel corpus:

| Policy | BigWords |
|---|---|
| whitespace | 31.31% |
| no-split (desktop-like) | 30.39% |
| spaCy `is_alpha` | 21.50% |
| spaCy non-punct | 20.83% |
| spaCy all tokens | 20.83% |

**Spread = 10.48 percentage points**, all from tokenization alone. Against LIWC's own SDs:

| Reference register | mean | SD | policy spread in SD |
|---|---|---|---|
| Total | 17.13 | 6.80 | **1.54** |
| NYT | 24.77 | 4.54 | **2.31** |
| Tweets | 15.98 | 5.63 | **1.86** |
| Blogs | 14.19 | 4.21 | **2.49** |
| Yelp | 14.34 | 4.45 | **2.36** |

An earlier probe (`00b-empirical-tokenization-probe.md`) measured 13.97 pp on a
hyphen-dense 39-word sample. My independent measurement on a different corpus gives 10.48 pp.
Both are >1.5 SD. **The prior finding replicates.**

Mechanism: splitting `state-of-the-art` (16 chars, 1 big word) into `state/of/the/art`
(4 short words) both removes a big word and adds four small ones. Receptiviti's desktop row
names exactly this: bigrams as one token "affecting word and **six-letter word counts**."

### 3.3 Function-word rates (direction: **spaCy inflates article/prep numerators AND the
denominator**; magnitude: 0.3–1.3 SD)

Splitting hyphenated compounds injects real function words. Measured on the 3-channel corpus,
the tokens `of` and `the` in `state-of-the-art` exist **only** because of hyphen splitting.

| Variable | spread across policies | in SD (Total) | in SD (NYT) |
|---|---|---|---|
| `article` | 0.797 pp | 0.33 | 0.44 |
| `prep` (string-match subset) | 2.300 pp | 0.84 | **1.28** |

These are the CDI/Analytic inputs. `article` and `prep` enter the published formula with
**positive** sign; `ppron/ipron/auxverb/conj/adverb/negate` with **negative** sign (Pennebaker
et al. 2014). Hyphen splitting therefore pushes CDI **up** — a systematic, directional bias
toward "more analytic", concentrated in exactly the compound-adjective-dense copy that
marketing produces.

### 3.4 Negation (direction: **`attr="LOWER"` under-counts**; magnitude: **2.5 pp = 2.3–4.5 SD**)

Measured on the 3-channel corpus:

| Policy | negate |
|---|---|
| spaCy NORM (catches `n't`→`not`) | 6.61% |
| whitespace | 5.05% |
| no-split desktop-like | 4.90% |
| spaCy `is_alpha` | 4.67% |
| spaCy non-punct + LOWER | 4.13% |

**Spread 2.479 pp.** Against LIWC's SDs: Total **2.32 SD**, NYT **4.47 SD**, Blogs **3.12 SD**.

This is the single largest SD-scaled divergence I measured on a routine variable, and it comes
from one attribute choice (`LOWER` vs `NORM`) that a developer would make without thinking.
It also interacts with §4: LIWC's `negate` has "only about 8 primary negation words ... which
are parts of **247** different entries (e.g. 'wasn't happy')" (manual lines 569–571). Those 247
entries are multi-word, so they are subject to the consumption question.

### 3.5 WPS (direction: **spaCy over-reports on prose, under-reports on headline stacks**;
magnitude: **6.2 words = 1.0 SD vs NYT/Blogs**)

Measured on the 3-channel corpus:

| Sentence policy | WPS |
|---|---|
| spaCy parser sents | 10.08 |
| split on `.?!` (LIWC2001 documented rule) | 6.00 |
| split on `.?!` + newline | 3.92 |

**Spread = 6.16 words.** vs NYT SD 6.21 → **0.99 SD**; vs Blogs SD 6.03 → **1.02 SD**.
(vs Total the SD is 43.09 because the Total column mixes registers with 30x length differences,
so that comparison is uninformative — noted rather than used.)

Direction is register-dependent and therefore **not correctable by a constant**:
- On abbreviation-bearing prose, spaCy correctly keeps `Mr. Smith` in one sentence; LIWC2001's
  documented rule and Receptiviti's desktop both **break** there. spaCy gives *higher* WPS.
- On newline-separated headline stacks, spaCy **merges** fragments (measured: 4 intended
  sentences → 2 parsed). spaCy gives *lower* WPS than intended, though on this corpus the
  parser's 8 sentences vs `.?!`'s 11 went the other way because the parser split at `:)`.

WPS is a reported LIWC variable in its own right. Whether it enters Analytic is UNVERIFIED —
the published CDI formula (Pennebaker et al. 2014) does not contain it, and LIWC-22's actual
Analytic transform is undisclosed.

### 3.6 Apostro and punctuation (direction: **incoherent**; magnitude: unbounded)

`Apostro` is a real LIWC-22 output variable (present in the norms workbook). Measured:

| Policy | Apostro |
|---|---|
| apostrophe chars / no-split den | 6.86% |
| apostrophe chars / spaCy word den | 5.79% |
| spaCy tokens that ARE `'s`/`n't`/etc | 5.79% |

Spread 1.078 pp = 0.51 SD vs Total. **But vs NYT the norm is mean 0.00, SD 0.04 → spread =
27.1 SD.** That is a corpus artifact (NYT copy-editing strips apostrophes), already flagged in
the prior research. I record it to show the SD-scaling metric degenerates on near-zero-variance
variables, not as evidence of divergence.

The structural problem is worse than the number: **spaCy's `is_punct` does not partition
LIWC's word/punctuation boundary**. Measured contradictions on the same attribute:
- `:)` → `is_punct=True`, but LIWC-22 says it is a **positive tone word**.
- `:D` → `is_punct=False`, `pos_=PUNCT`.
- `👍` → `is_punct=False`, `pos_=PUNCT`.
- `🔥` → `is_punct=False`, `pos_=VERB`.
- `n't` → `is_punct=False`, `is_alpha=False`.
- `20,000.00` → `is_punct=False`, `pos_=PROPN` (in one context) / `NUM` (in another).

There is **no** single spaCy attribute that reproduces LIWC's word/punct split. A bespoke
classification layer is mandatory, and it will be a guess, because LIWC-22 never publishes the
rule.

On a 12-word tagline containing one `:)`, dropping it costs the full 8.3 pp of `tone_pos` —
i.e. the entire signal.

### 3.7 Emoji: UNDOCUMENTED, and spaCy's handling is unstable

`grep -c -i emoji` over both manuals: **0** and **0**. LIWC-22 documents only "select
emoticons" (ASCII). Whether Unicode emoji are matched, ignored, or counted as words by LIWC-22
is **UNKNOWN from any source I opened**.

spaCy measurements: `❤️` (heart + VS16) splits into **two tokens**. `😍😍😍` gives three tokens.
`pos_` varies across VERB/ADJ/PROPN/X/NUM/PUNCT for the same glyph class. So a spaCy pipeline
does not even have a *stable* emoji policy of its own, let alone a matching one.

For social brand copy this is a first-order problem, not an edge case.

---

## 4. The token-consumption question: the largest divergence I found

The LIWC-22 manual documents multi-word entries (`don't have` in `lack`, `have to` in `need`
and `focusfuture`, `don't care` in `fatigue`, `of course` in `certitude`, `mental health` in
`mental`, `i i` in `nonflu`, plus the 247 `negate` phrase entries). It **never states whether a
matched phrase consumes its tokens** — i.e. whether the constituent words still count toward
their own categories and toward WC.

Receptiviti's table resolves it, and reveals the two official LIWC paths take **opposite**
sides:
- Desktop: "Treats dictionary bigrams as **one token**, affecting word and six-letter word counts."
- API: "Counts each word in a bigram (e.g., \"each other\") **separately**."

I measured the cost. Text: `"We don't have time and you don't have to wait, so don't have second
thoughts."` — 18 spaCy words, 3 `don't have` matches.

| | `lack` | `auxverb` | `negate` | WC |
|---|---|---|---|---|
| Policy A: phrases do NOT consume (API-like) | 16.67% | 33.33% | 16.67% | 18 |
| Policy B: phrases DO consume (desktop-like) | 25.00% | 0.00% | 0.00% | 12 |
| **Δ** | **−8.33 pp** | **+33.33 pp** | **+16.67 pp** | **+6 words (50%)** |

Against LIWC's published SDs, an auxverb delta of 33 pp is roughly **10 SD** (Total auxverb SD
is on the order of 3). `negate` at +16.67 pp is **~15 SD** vs Total SD 1.07.

This is not a subtle divergence. **Two documented, official LIWC behaviours differ by ~10 SD on
the same text.** No reimplementation can be comparable to both, and the manual does not say
which one LIWC-22 desktop actually is (Receptiviti's characterisation of "Desktop" is
third-party-to-the-manual, though first-party to the product line).

Additional undocumented sub-questions I could not resolve from any source:
- **Longest-match-wins?** With `don't have` (lack) and `have to` (need/focusfuture) both in the
  dictionary, `don't have to` is ambiguous. I verified spaCy's `PhraseMatcher` returns **all
  overlapping matches** (measured: 10 matches on a 23-token text, including `don't have` at
  [1:4] overlapping `negate:not` at [2:3] and `auxverb:have` at [3:4]). LIWC's resolution order
  is UNDOCUMENTED.
- **Maximum phrase length.** UNDOCUMENTED.
- **Does a consumed phrase count 1 word or N?** UNDOCUMENTED. My Policy-B calculation assumed
  1; if it is N, the WC delta vanishes but the category deltas remain.

Note that spaCy's overlapping-match behaviour is *correct* for LIWC's multi-category model
(manual: `cried` increments 10 counters). The prior research correctly warns that
`spacy.util.filter_spans` and `Matcher(greedy="LONGEST")` destroy this. But "correct for
multi-category" and "correct for phrase consumption" are different requirements, and satisfying
one does not settle the other.

---

## 5. Wildcard semantics: `*less` is a leading wildcard, and it is a marketing-copy landmine

LIWC-22 manual line 543, the `lack` category exemplars, verbatim:

> `Lack    lack    don't have, didn't have, *less, hungry    89    0.03    0.65`

`*less` is a **leading** wildcard. The manual documents only the trailing form ("The asterisk,
then, denotes the acceptance of all letters, hyphens, or numbers following its appearance").
Leading-wildcard semantics are **UNDOCUMENTED**.

Measured against `/usr/share/dict/words` (235,976 entries): **1,693 words end in `less`**.
A naive `endswith("less")` rule fires on all of:

> seamless, effortless, priceless, limitless, flawless, timeless, painless, endless, fearless,
> boundless, peerless, relentless, matchless, stainless, wireless, countless, ageless — plus
> **unless, bless, less, regardless, nevertheless**

The first seventeen are the core vocabulary of benefit-claim marketing copy. Under any
implementation of `*less` they all score as **`lack`** — a category with **Cronbach's α = 0.03
and KR-20 = 0.65** (manual line 543), i.e. the least internally consistent category in the
instrument. Whether official LIWC-22 requires ≥1 preceding character, or excludes
`less`/`unless`/`bless` via competing exact entries, or applies longest-match, is
undetermined by any source I opened.

Trailing wildcards are also unbounded. Measured: `frustr*` matches **frustrate, frustration,
frustrative, frustratory, frustrately, frustrater** in the system dictionary. `hungr*` matches
**hungry, hungrier, hungriness, hungrily, hungrify**. The manual's stated rule accepts "all
letters, hyphens, or numbers following" with no length cap and no word-boundary condition — so
`frustr*` matching an arbitrarily long continuation is *specified* behaviour, not a bug. There
is no documented maximum-continuation rule to reimplement.

**Interaction with §3.1 that no source addresses:** the LIWC-22 rule says the asterisk accepts
"all letters, **hyphens**, or numbers". So under LIWC's own wildcard semantics, `hungr*` would
match `hungry-looking` as one word. Under spaCy's tokenizer that string is `hungry / - /
looking` and the stem matches only `hungry`. The wildcard rule and the tokenizer are coupled,
and only one half of the coupling is documented.

---

## 6. Is it at least rank-order comparable? Measured: only on the wrong corpus

This is the fallback claim, so I tested it directly rather than conceding it.

### 6.1 Best case — homogeneous academic prose (n=80 docs, ~250 words each)

Corpus: 250-word chunks of `TausczikPennebaker2010.txt` + `2503.05992v2.txt`. Low hyphen and
contraction density. Two policies: spaCy-default (splits) vs no-split desktop-like.

| var | mean A | mean B | bias | Pearson | Spearman | max abs diff |
|---|---|---|---|---|---|---|
| WC | 252.88 | 248.20 | +4.68 | 0.219 | 0.149 | 15.00 |
| BigWords | 31.64 | 33.38 | −1.74 | **0.969** | **0.947** | 5.04 |
| article | 5.31 | 5.77 | −0.46 | **0.972** | **0.968** | 3.03 |
| prep | 10.79 | 11.00 | −0.20 | **0.998** | **0.995** | 0.81 |
| auxverb | 3.21 | 3.24 | −0.03 | **1.000** | **0.998** | 0.28 |
| negate | 0.26 | 0.26 | +0.00 | **0.996** | **0.995** | 0.35 |
| WPS | 20.09 | 23.37 | −3.28 | 0.843 | 0.779 | 207.33 |

This is the pattern that *supports* a weakened claim: high correlation, non-zero bias.
On homogeneous prose the two policies rank documents nearly identically.

**But note WC itself: Pearson 0.219, Spearman 0.149.** The chunks were constructed to be
equal-length (250 whitespace words), so almost all remaining WC variance *is* the
policy-divergence noise. That is the mechanism to watch: whenever real between-document
variance in a variable is small relative to the divergence, rank-order collapses.

### 6.2 Realistic case — the divergent feature varies between documents

This is the brand-voice case. Different brands differ precisely in compound-adjective density
and contraction density (contractions are a canonical formality marker — Shopify Polaris's one
hard computable rule is "use contractions"). So the feature that *causes* the divergence is the
feature that *distinguishes* the brands.

40 synthetic "brands", hyphen density swept 0→0.20 while contraction density swept 0.20→0
(`/tmp/bvprobe/p8.py`, seed 11, 280 words each):

| var | mean A | mean B | bias | Pearson | Spearman | pairwise rank inversions |
|---|---|---|---|---|---|---|
| WC | 322.93 | 260.00 | +62.93 | 0.533 | 0.538 | **225/780 = 29%** |
| BigWords | 17.51 | 28.27 | −10.76 | 0.846 | 0.828 | **136/780 = 17%** |
| article | 14.08 | 16.92 | −2.85 | 0.976 | 0.967 | 49/780 = 6% |
| prep | 9.75 | 9.45 | +0.30 | 0.738 | 0.781 | **156/780 = 20%** |
| function (art+prep) | 23.83 | 26.37 | −2.54 | 0.767 | 0.763 | **158/780 = 20%** |

**One in five brand pairs is ranked in the opposite order on function-word density depending
solely on the tokenizer.** On BigWords it is one in six. Rank-order comparability is therefore
**not** a safe fallback for this application: it holds where the divergent feature is constant
and fails where it varies, and in brand voice it varies by construction.

A note on my own method: this corpus is synthetic and the sweep is adversarial by design (I
made hyphen and contraction density anti-correlated to maximise the effect). It establishes
that rank inversion is *possible at high rates*, not that 20% is the expected rate on a real
brand corpus. That is the residual uncertainty, and §8 gives the test that would resolve it.

---

## 7. Independent corroboration: the best-known published LIWC-alike documents its own disagreement

`quanteda.dictionaries::liwcalike()` (Ken Benoit) is the most widely used open LIWC-style
scorer. I read its source directly:
<https://raw.githubusercontent.com/kbenoit/quanteda.dictionaries/master/R/liwcalike.R>
(HTTP 200, 165 lines).

Its documentation block contains this worked example, verbatim from lines 30–41:

```r
#' txt <- c("The red-shirted lawyer gave her yellow-haired, red nose ex-boyfriend $300
#'             out of pity:(.")
#' liwcalike(txt, dict, what = "word")
#' liwcalike(txt, dict, what = "fasterword")
#' (toks <- quanteda::tokens(txt, what = "fasterword", split_hyphens = TRUE))
#' length(toks[[1]])
#' # LIWC says 12 words
```

That trailing comment — **"# LIWC says 12 words"** — is the maintainer recording that his
tokenizer's WC does not match LIWC's, on a deliberately chosen hyphen-and-emoticon test string.
He offers three tokenizer settings (`what="word"`, `what="fasterword"`, `split_hyphens`)
precisely because none of them is right.

My measurement of the same string with spaCy 3.8.14:

| tokenizer | count |
|---|---|
| spaCy all tokens | 23 |
| spaCy non-punct | 17 |
| regex `\w+` | 16 |
| whitespace | 13 |
| **LIWC (per Benoit)** | **12** |

spaCy's closest defensible word count is **17 against LIWC's 12 — a 42% overcount on one
13-orthographic-word phrase.** Note also that `pity:(.` tokenizes as `pity / :( / .`, so the
`:(` emoticon (a LIWC `emo_sad` exemplar) survives as a token but carries `is_punct=True`.

`liwcalike`'s own code confirms the design constraints too: it hard-codes
`quanteda::tokens(x, split_hyphens = TRUE)` (line 71) — i.e. it chose the *split* policy, the
one that diverges from LIWC2001's documented no-split rule and from Receptiviti's "Desktop"
row; it computes WPS as `ntoken(toks) / nsentence(x)` (line 74) using quanteda's own sentence
detector; and line 146 carries the comment `# Parenth -- note this is specified as "pairs of
parentheses"`, an acknowledgement that even the punctuation variables need special-casing.

I searched for a published study reporting agreement between an independent reimplementation
and official LIWC output. OpenAlex queries `LIWC replication open source implementation
agreement` and `comparing LIWC implementations tokenization` (per-page 8, both executed) surface
no such study; results were applications of LIWC and unrelated sentiment benchmarks. WebSearch
was unavailable in this environment (`ToolSearch "select:WebSearch"` returned "No matching
deferred tools found"), and the DuckDuckGo HTML endpoint returned zero parsed results for my
queries, so my search path was weak. **"No validation study exists" is a statement about my
search, not a proof of absence.** The prior research phase reached the same conclusion via
GitHub code search (`total_count 1`, an unvalidated 0-star repo).

---

## 8. The concrete test that would settle it empirically

The claim is testable and cheap to test, and it should be tested before any design commits.
Everything below is specified so a different engineer would get the same answer.

### Ground truth
A LIWC-22 desktop licence, run through `LIWC-22-cli --mode wc` (documented at
<https://www.liwc.app/help/cli>, which also states "The Command Line Interface for LIWC-22 is
only available to academic users" — so this test requires either an academic collaborator or an
explicit vendor arrangement; that is a real blocker, not a formality). Record the exact
application build number, because the counting rules are undocumented and may change.

Do **not** use the Receptiviti API as ground truth for a desktop-comparability claim, and vice
versa: §1 establishes they are different instruments. If the eventual production path is the
API, test against the API and scale by 100.

### Test corpus — 5 strata, 100 documents each, 200–800 words
1. **Clean prose** (press releases, About pages) — the easy case; establishes the ceiling.
2. **Compound-dense copy** (product marketing with ≥5% hyphenated compounds per 100 words).
3. **Contraction-dense conversational copy** (social, email, in-product microcopy).
4. **Fragment-dense copy** (hero sections, headline stacks, bullet lists, CTAs — no terminal
   punctuation).
5. **Symbol-dense social copy** (emoji, emoticons, hashtags, @mentions, URLs, prices).

Plus a **6th adversarial stratum of ~50 hand-built minimal pairs**, each isolating one
divergence: `state-of-the-art` vs `state of the art`; `don't have` vs `do not have`; `:)` vs
`smile`; `20,000.00` vs `20000`; `Mr. Smith` vs `Smith`; `#BuiltDifferent` vs `built
different`; `seamless` vs `smooth`; `❤️` vs `love`. These are the diagnostic instruments — the
strata give you the aggregate, the minimal pairs tell you which mechanism caused it.

### Variables under test
All 113 directly-computable LIWC-22 variables, reported separately, plus WC, WPS, Dic and the
7 punctuation variables. Do **not** report a single average agreement figure — the whole point
is that agreement is variable-specific. Exclude Analytic/Clout/Authentic/Tone from the
numerical test entirely (undisclosed transform; already-established as unreimplementable).

### Comparison statistics, per variable per stratum
1. **WC exact-match rate.** This is the gate. If WC does not match, no percentage can.
   Report the distribution of `(WC_ours − WC_liwc) / WC_liwc`.
2. **Bland–Altman**: mean bias and 95% limits of agreement, in percentage points **and** in
   units of the variable's within-register SD from the official norms workbook.
3. **Lin's concordance correlation coefficient** (not Pearson — CCC penalises both scale and
   location shift, which is exactly the failure mode here).
4. **Spearman ρ** and **pairwise rank-inversion rate** across documents.
5. **Max absolute deviation** and the identity of the worst document (feed it back to §6th
   stratum).

### Thresholds — set them before running, and set them honestly

| Claim | Gate |
|---|---|
| "Numerically comparable" | WC exact match ≥ 99%; **and** per-variable Bland–Altman bias < 0.10 SD with 95% LoA within ±0.25 SD; **and** Lin's CCC ≥ 0.95, **on every stratum**. |
| "Rank-order comparable" | Spearman ρ ≥ 0.90 **and** rank-inversion rate ≤ 5%, **on every stratum including 5**, for each variable individually. |
| "Not comparable" | anything else. |

The stratum-wise "every" quantifier is load-bearing. §6 shows the failure is
register-conditional: a pooled statistic would pass on stratum 1 and hide a 20% inversion rate
on strata 2 and 5.

### Predicted outcome, recorded now so the test can falsify me
Based on §3–§6 I predict: stratum 1 passes the rank-order gate for most function-word variables
and fails the numerical gate on WC and BigWords; strata 2–5 fail both gates for BigWords, WC,
WPS, negate, Apostro, netspeak, and any category containing multi-word or `*less` entries. If
that prediction is wrong I want to know, and this test would show it.

### The cheap partial test available today, with no licence
Freeze two candidate in-house tokenization policies and run the §6 protocol between **them**.
That measures instrument *self*-consistency without ground truth and costs nothing. If two
defensible in-house policies already disagree by >0.5 SD or invert >5% of ranks — which §6.2
says they will on marketing copy — then LIWC-comparability is refuted a fortiori, because you
cannot be comparable to an external target you cannot even be comparable to yourself against.

---

## 9. Sources opened, with what each contributed

| Source | Location | Contribution |
|---|---|---|
| Receptiviti LIWC framework doc | <https://docs.receptiviti.com/frameworks/proportional-frameworks/liwc> HTTP 200, saved `/tmp/recep_liwc.html` | The 9-row API-vs-Desktop tokenization table; 0–1 vs percentage scale; "approximately 6,400 words"; bigrams-as-one-token; "Does not split, potentially causing proportional measures > 1" |
| Receptiviti word-count guidelines | <https://docs.receptiviti.com/overview/word-count-guidelines> | LIWC Psychological Processes minimum 200 words; Linguistic Dimensions/Summary 50–200; "proportional scores remain accurate" below threshold but "offer limited interpretability" |
| LIWC-22 Development Manual | `extracted/LIWC-22Manual-DevelopmentandPsychometrics.txt` lines 204–227, 448–464, 540–567, 569–571, 1544, 1557 | Wildcard rule ("all letters, hyphens, or numbers following"); `:)`=tone_pos, `b4`=prep; `cried`→10 categories; `*less` in `lack`; multi-word exemplars; negate 8 words/247 entries; α/KR-20; 100-word corpus floor; URL stripping in corpus prep |
| LIWC-22 Manual — grep results | same file | `emoji`: **0 hits**. `case sensitiv|lower.?case|capitaliz`: **0 hits**. Sentence-boundary rule: **absent**. |
| LIWC2001 Manual | `extracted/Linguistic_inquiry_and_word_count_LIWC.txt` lines 159–171, 216–217, 295–296, 333–364, 507–508 | The only LIWC tokenization spec ever published: hyphens part of the word; contractions in dictionary, other apostrophes = possessive nouns; **all** periods end sentences; all other punctuation ignored unless emoticon; lowercase before processing; numerals a user-toggled option; "percentage of total words" |
| liwc.app /help/liwc | fetched 2026-07-30 | "percentages of total words"; WC/WPS definitions; summary measures missing on very short texts; no numeric minimum |
| liwc.app /help/howitworks | fetched 2026-07-30 | "percentage of total words"; "fewer than 25-50 words" caveat; silent on all tokenization questions |
| liwc.app /help/workbench | fetched 2026-07-30 | No wildcard/phrase/regex/case/`.dicx`/match-resolution spec |
| liwc.app help index + 404s | `curl` on `/help`, `/help/dictionaries`, `/help/wc`, `/help/dictionary-workbench` | `/help/dictionaries` = **HTTP 404**. Full index has 14 pages, none about tokenization or dictionary format. |
| quanteda.dictionaries `liwcalike.R` | <https://raw.githubusercontent.com/kbenoit/quanteda.dictionaries/master/R/liwcalike.R> HTTP 200 | Verbatim `# LIWC says 12 words` on a 13-word hyphen+emoticon test string; hard-codes `split_hyphens = TRUE`; `WPS = ntoken/nsentence`; `# Parenth -- note this is specified as "pairs of parentheses"` |
| LIWC-22 official norms | `research/liwc22_norms.csv` (from the vendor XLSX, sheet dated 2022-12-14) | Within-register means and SDs used to scale every divergence |
| `/usr/share/dict/words` | local, 235,976 entries | 1,693 words end in `less`; `frustr*` and `hungr*` expansions |
| OpenAlex | `api.openalex.org/works?search=...` ×2 | No reimplementation-vs-LIWC agreement study surfaced |
| My probe scripts | `/tmp/bvprobe/p1.py`–`p8.py` | All measurements in §3, §4, §6 |
| Prior research | `research/00b-empirical-tokenization-probe.md` | Independent prior measurement of 13.97 pp BigWords divergence and 2x WPS error — **replicated** here at 10.48 pp and 1.0 SD on different corpora |

### Things I could not verify
- **Whether LIWC-22 desktop actually behaves as Receptiviti's "Desktop" column describes.** That
  column is first-party to the product line but not to the LIWC-22 manual, and I have no licence
  to test it. It is the best available characterisation, not a verified one.
- **Which LIWC dictionary generation the commercial API serves.** The "6,400 words" figure is
  strong evidence for LIWC2015 over LIWC-22's "over 12,000", corroborating the licensing
  reader's `liwc15` finding, but the vendor never states a version. Must be asked directly.
- **LIWC-22's actual case-folding, numeral, emoji, phrase-length, and match-resolution rules.**
  Zero documentation exists in any source I opened. LIWC2001's rules are the only published
  ones and are 25 years old.
- **Whether `*less` in LIWC-22 excludes `less`/`unless`/`bless`.** Requires the dictionary file.
- **The real rank-inversion rate on an actual brand corpus.** My 20% figure is from a
  deliberately adversarial synthetic sweep. It proves high inversion is achievable, not that it
  is typical.
- **Whether any published reimplementation-agreement study exists.** WebSearch unavailable;
  search path was OpenAlex + DuckDuckGo HTML (which returned nothing parseable).
