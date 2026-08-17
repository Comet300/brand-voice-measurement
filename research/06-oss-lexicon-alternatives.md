# Openly-Licensed Alternatives to the LIWC-22 Dictionary

**Research date:** 2026-07-30
**Question:** if LIWC-22 licensing blocks a commercial brand-voice analysis tool, what open stack gets closest?
**Method:** primary sources only — PyPI/GitHub metadata, publisher-hosted PDFs, licence pages, the local
corpus in `extracted/`, plus live installation/execution tests.
Every number below is either quoted from a source I opened or computed by me from a file I downloaded.
Anything I could not establish is marked **UNKNOWN** or "I could not verify".

**Conventions used in this file**
- `[VERBATIM]` = exact quote from a source I opened.
- `[COMPUTED]` = I derived the number myself from a downloaded artefact; the command is shown.
- `[INFERENCE]` = my reasoning, not a source claim.
- `UNKNOWN` = not stated in any source I opened. I did not guess.

---

## 0. The licensing problem, stated precisely (why this file exists)

Before surveying alternatives, the constraint has to be exact. I read the LIWC-22 EULA and purchase page.

**From https://www.liwc.app/buy** (two tiers, no prices published on that page):
- `[VERBATIM]` Academic tier: "LIWC-22 cannot be used for research being conducted for, on behalf of, or in
  conjunction with any commercial entity."
- Non-academic/Commercial tier: "required for all users working outside of a university setting" — covering
  "a for-profit company, non-profit organization, government agency, government contractor". Purchased
  through Receptiviti.
- Prices: **UNKNOWN** — no figures appear on that page. I did not open the FastSpring storefront.

**From https://www.liwc.app/help/eula** (version dated April 19, 2024):
- `[VERBATIM]` Clause 5: "You may not share or redistribute the LIWC application or any of its components with
  anyone" — or use it "for the benefit of any outside party".
- `[VERBATIM]` Clause 11: "You may not share the LIWC program with anyone outside your lab group."
- `[VERBATIM]` Clause 11: "You are not allowed to modify, reverse engineer, decompile, disassemble or use for
  any derivative works the LIWC program."
- `[VERBATIM]` Clause 7: "The LIWC program is to be used for academic purposes only by non-commercial
  organizations such as schools or universities."
- `[VERBATIM]` "If you have any questions as to whether your use is non-commercial or commercial, you should
  assume your use is commercial."
- `[VERBATIM]` Clause 11: to "process data for an outside party that is not part of an academic or educational
  setting, that is a commercial use".
- `[VERBATIM]` Clause 10: "a non-exclusive, non-transferable license to install and use the LIWC program and
  documentation on up to two computers".
- `[VERBATIM]` Clause 13: "The software is licensed to you for a fixed duration as specified at the time of
  purchase."
- Clause 9: `[VERBATIM]` "Commercial licenses are available and must be purchased separately", granted by
  Receptiviti Inc.

**What the EULA does NOT say** (I looked for these and did not find them): there is no clause specifically
naming *dictionary extraction*, and there is no clause addressing downstream use of LIWC *output* (as opposed
to the program) inside a commercial product. Those two scenarios are not spelled out in the text I read.

`[INFERENCE]` For a shipped product this means: (a) the `.dic` file cannot be bundled or redistributed, full
stop; (b) a per-seat academic licence is unusable; (c) the commercial route is a Receptiviti negotiation with
unpublished pricing, i.e. an unbounded procurement dependency. That is exactly the risk this survey exists to
de-risk.

---

## 1. The `liwc` and `liwc-text-analysis` PyPI packages — parsers, not dictionaries

### 1.1 `liwc` (chbrown)

- PyPI: https://pypi.org/project/liwc/ · Repo: https://github.com/chbrown/liwc-python
- Version **0.5.0**, released **Dec 16, 2019**. Earlier releases: 0.4.2 (Dec 9 2019), 0.4.1 and 0.4.0
  (Oct 4 2018), 0.3.0 (Oct 20 2017).
- Licence: **MIT** — `[VERBATIM]` "Copyright (c) 2012-2020 Christopher Brown. [MIT Licensed](LICENSE.txt)."
- Author: Christopher Brown (chrisbrown@utexas.edu / io@henrian.com).
- Summary field on PyPI, `[VERBATIM]`: "Linguistic Inquiry and Word Count (LIWC) analyzer (proprietary data
  not included)".
- Package size: `liwc-0.5.0.tar.gz` 4.7 kB, wheel 5.1 kB. `[INFERENCE]` A 5 kB wheel is dispositive on its own
  — there is no dictionary inside it.
- Last commit on `master`: **2020-07-11**, message `[VERBATIM]` "Expand on options for obtaining LIWC and
  discourage subversion". Stars 240, forks 53, 9 open issues (as of this survey). Not archived.
- **Maintenance status:** effectively dormant — last release Dec 2019, last commit July 2020, i.e. ~6 years
  stale. Not archived, so not formally abandoned.

**Dictionary confirmed absent, from the README I read in full:**
- `[VERBATIM]` "The LIWC lexicon is proprietary, so it is _not_ included in this repository."
- `[VERBATIM]` "The lexicon data can be acquired (purchased) from [liwc.net](http://liwc.net/)."
- `[VERBATIM]` "If you are a researcher at an academic institution, please contact Dr. James W. Pennebaker
  directly. For commercial use, contact Receptiviti, which is the company that holds exclusive commercial
  license."
- `[VERBATIM]` "This is not an official LIWC product nor is it in any way affiliated with the LIWC
  development team or Receptiviti."
- `[VERBATIM]` "Finally, please do not open an issue in this repository with the intent of subverting
  encryption implemented by the LIWC developers."

**API (verbatim from README):**
```python
import liwc
parse, category_names = liwc.load_token_parser('LIWC2007_English100131.dic')
```
- `[VERBATIM]` "`parse` is a function from a token of text (a string) to a list of matching LIWC categories
  (a list of strings)"
- `[VERBATIM]` "`category_names` is all LIWC categories in the lexicon (a list of strings)"
- Counting is left to the caller: `Counter(category for token in tokens for category in parse(token))`.
- Important caveat, `[VERBATIM]`: "The LIWC lexicon only matches lowercase strings, so you will most likely
  want to lowercase your input text before passing it to `parse(...)`."
- Expected `.dic` format (verbatim from README): a `%`-delimited numbered category header, then
  `word<TAB>catnum...` rows such as `a 1 10`, `abdomen* 146 147`, `about 1 16 17`.
- The README names the specific file `LIWC2007_English100131.dic`.

### 1.2 `liwc-text-analysis` (evanll)

- PyPI: https://pypi.org/project/liwc-text-analysis/ · Repo:
  https://github.com/evanll/liwc-text-analysis-python
- Version **1.0.2**, released **Sep 3, 2019** (1.0.1 same day). Requires Python >= 3.6.
- Description, `[VERBATIM]`: "A python package for the Linguistic Inquiry and Word Count (LIWC) dictionary."
- Author: "Evan Lalopoulos" (evan.lalopoulos.2017@my.bristol.ac.uk).
- **Licence: the PyPI page shows no licence classifier and no licence metadata field.** However the GitHub
  repo root listing (which I retrieved) contains a `LICENSE` file of 1072 bytes. `[INFERENCE]` 1072 bytes is
  the typical length of an MIT licence text, but **I could not verify the licence type** — I did not open the
  file contents, and PyPI itself declares nothing. Treat the licence of this package as **UNVERIFIED**.
- Last commit: **2019-09-04**, message "Add examples". Repo created 2019-09-04. Stars 40, forks 11, 7 open
  issues. Not archived. **Maintenance status: abandoned in all but name — the repo has three commits total,
  all on its first day, ~7 years ago.**

**Dictionary confirmed absent:** the PyPI page states the package "requires the proprietary LIWC dictionary
file (.dic), that can be obtained from" LIWC.net. The user passes its path to the constructor.

**API (verbatim from README):**
```python
>>> from liwc import Liwc
>>> liwc = Liwc(LIWC_FILEPATH)
>>> print(liwc.search('happy'))
['affect', 'posemo']
>>> print(liwc.parse('I love ice cream.'.split(' ')))
Counter({'verb': 1, 'present': 1, 'affect': 1, 'posemo': 1, 'bio': 1, 'sexual': 1, 'social': 1})
```
Note the namespace collision: this package also imports as `liwc`, so it **cannot be installed alongside
chbrown's `liwc`**. `[INFERENCE]` — both claim the top-level `liwc` module name.

### 1.3 What a user must legally supply

Both packages are pure parsers. To use either, the user must independently obtain a machine-readable LIWC
`.dic` file under a licence that permits their use. Per §0 above, for a commercial product that means a
Receptiviti commercial licence, and even then the EULA's clause 5 ("may not share or redistribute … any of
its components") means **the tool may not ship the dictionary — each end user would need their own licensed
copy and would have to point the tool at it.** `[INFERENCE]` This makes a "bring-your-own-dictionary" design
the only LIWC-compatible architecture: the tool ships the parser and the pipeline, never the lexicon.

`[INFERENCE]` These two packages are therefore *not alternatives to LIWC* — they are the **BYO-dictionary
escape hatch**. They are worth keeping in the design as an optional high-fidelity path for users who already
own a licence, while the open stack below is the default.

**Other parsers found** (same BYO-dictionary posture, no dictionary shipped):
- `seanrife/psyLex` (18 stars, Python) — `[VERBATIM]` "A collection of functions for the psychological
  analysis of corpora using LIWC-style dictionaries." Two functions: `readDict()`, `wordCount()`. Notably it
  differs from LIWC on stemming: `[VERBATIM]` "The original LIWC program used a wildcard-style method ('*')…
  psyLex identifies dictionary words with wildcards and uses a stemmer (the Porter Stemming Algorithm by
  default)". `[VERBATIM]` "results obtained from psyLex may differ from those obtained with LIWC."
- `EricWiener/liwc-analysis` (16 stars) — description `[VERBATIM]` "Driver for LIWC2015 analysis. LIWC2015
  dictionary not included."
- `alex-mcleod/py_liwc` (14 stars, last touched 2013-era repo).
- `miserman/lingmatch` (R) — `read.dic()` reads `[VERBATIM]` "LIWC's `.dic` format". See §6.4, this one is
  much more than a parser.

---

## 2. Empath (Fast, Chen & Bernstein — Stanford HCI, CHI 2016)

Paper: `empath-chi-2016.pdf` (https://hci.stanford.edu/publications/2016/ethan/empath-chi-2016.pdf) — I
downloaded and text-extracted it; line numbers below refer to my `pdftotext -layout` extraction.
Repo: https://github.com/Ejhfast/empath-client · PyPI: https://pypi.org/project/empath/

### 2.1 What it measures and how it was built

- `[VERBATIM]` (abstract, line 26): "alyzes text across 200 built-in, pre-validated categories we"
- `[VERBATIM]` (line 22): "than 1.8 billion words of modern fiction"
- `[VERBATIM]` (line 44): "Empath learns word embeddings from 1.8 billion words of fiction, makes a vector
  space from these embeddings that measures the similarity"
- `[VERBATIM]` (line 90): "lary of 59,690 words onto Empath's 200 categories (and be-)"
- Corpus source, `[VERBATIM]` (line 301-303): "a dataset of modern fiction from Wattpad, a community of
  amateur writers. This corpus contains more than 1.8 billion words of fiction written by hun[dreds…]"
- Model: skip-gram neural embedding. `[VERBATIM]` (line 300): vocabulary size 40,000, "h the number of hidden
  nodes in the network (150)". Category membership by cosine similarity, `[VERBATIM]` "a minimum cosine
  similarity of 0.5 offered the best performance", with categories capped at "a maximum of 200 words".
- Seed terms: `[VERBATIM]` "We selected up to five seed words that best approximated each LIWC category".
- Explicitly framed against LIWC, `[VERBATIM]` (line 49): "popular lexicons, LIWC is small: it has only 40
  topical and emotional categories, many of which contain fewer than 100 words."

### 2.2 Actual size (measured, not claimed)

`[COMPUTED]` I downloaded `empath/data/categories.tsv` (135,655 bytes) and counted:
```
categories: 194        (NOT 200 — the paper says 200, the shipped file has 194)
unique terms: 7,642
category size: min 15, max 169, mean 83.5, median 81
```
Verified independently by installing the package: `len(Empath().cats)` → **194**.

`[INFERENCE]` The 200-vs-194 gap is a real, checkable discrepancy between the paper and the shipped artefact.
Cite 194 for anything operational.

### 2.3 Validation against LIWC — the reported correlations

The paper's Table 3 compares 13 LIWC categories. `[VERBATIM]` transcription of Table 3:

| LIWC Cat.   | Empath | Empath+Crowd | Emolex | GI    |
|-------------|--------|--------------|--------|-------|
| Positive    | 0.944  | 0.950        | 0.955  | 0.971 |
| Negative    | 0.941  | 0.936        | 0.954  | 0.945 |
| Sadness     | 0.890  | 0.907        | 0.852  |       |
| Anger       | 0.889  | 0.894        | 0.837  |       |
| Achievement | 0.915  | 0.903        |        | 0.817 |
| Religion    | 0.893  | 0.908        |        | 0.902 |
| Work        | 0.859  | 0.820        |        | 0.745 |
| Home        | 0.919  | 0.941        |        |       |
| Money       | 0.902  | 0.878        |        |       |
| Health      | 0.866  | 0.898        |        |       |
| Sex         | 0.928  | 0.935        |        |       |
| Death       | 0.856  | 0.901        |        |       |
| **Average** | **0.900** | **0.906** | **0.899** | **0.876** |

- `[VERBATIM]` abstract: "path's data-driven, human validated categories are highly correlated (r=0.906) with
  similar categories in LIWC."
- `[VERBATIM]`: "Empath shares overall average Pearson correlations of 0.90 (unsupervised) and 0.906 (crowd)
  with LIWC (Table 3)."
- `[VERBATIM]`: "Over the emotional categories, Empath and LIWC agree at correlations of 0.884
  (unsupervised) and 0.90 (crowd), comparing favorably with EmoLex's correlation of 0.899. Over GI's
  benchmark categories, Empath reports 0.893 (unsupervised) and 0.91 (crowd) correlations against LIWC,
  stronger performance than GI (0.876)."
- `[VERBATIM]`: "On average, adding a crowd filter to Empath improves its correlations with LIWC by 0.006."
- Google News embeddings instead of fiction: `[VERBATIM]` "its average unsupervised correlation with LIWC
  decreased to 0.84", with "death (0.91)" better but "religion (0.78) and work (0.69)" much worse.
- Seed sensitivity: `[VERBATIM]` "In permuting Empath's seed terms, we found it retained high unsupervised
  agreement with LIWC (between 0.82 and 0.88)."
- Benchmark anchors, `[VERBATIM]`: "We found a benchmark correlation of 0.876 between GI and LIWC over
  positive emotion, negative emotion, religion, work, and achievement, and a correlation of 0.899 between
  EmoLex and LIWC over positive emotion, negative emotion, anger, and sadness."

**Validation corpus:** `[VERBATIM]` "a mixed textual dataset evenly divided among tweets, StackExchange
opinions, movie reviews, hotel reviews, and chapters sampled from four classic novels on Project Gutenberg
(David Copperfield, Moby Dick, Anna Karenina, and The Count of Monte Cristo). This mixed corpus contains more
than 2 million words in total across 4500 individual documents."

`[INFERENCE]` **Critical scope caveat for a brand-voice tool: r≈0.90 was measured over only 12–13 emotional
and topical content categories. It says NOTHING about function-word categories** (pronouns, articles,
prepositions, auxiliaries) — Empath has no such categories at all. Since the LIWC summary variables are built
almost entirely from function words (§6), Empath cannot contribute to Analytic or Clout.

### 2.4 Known weaknesses (the paper's own Limitations section, verbatim)

- `[VERBATIM]` "it is possible that other more qualitative properties are important to lexical categories.
  Two lexicons can be statistically similar on the basis of word counts, and yet one might be easier to
  interpret than the other, offer more representative words, or present fewer false positives or negatives."
- `[VERBATIM]` "Do they offer the right balance and breadth of topics? We have not evaluated Empath over
  these more qualitative aspects of usability."
- `[VERBATIM]` "Second, we have not tested how well Empath's categories generalize beyond the core set it
  shares with LIWC."
- `[VERBATIM]` "What makes for a good set of seed terms? And how do we best discover them?"
- Fiction bias, `[VERBATIM]`: "Empath, like any data-driven system, is ultimately at the mercy of its data —
  garbage in, garbage out… Just because fictional characters often pull guns out of gloveboxes, for example,
  does not mean the two should be strongly connected in Empath's categories."
- `[VERBATIM]` "Fiction may suffer from the overly fanciful plot events and motifs that surround death (e.g.
  suffocation, torture)".
- Crowd filter is not reliably an improvement, `[VERBATIM]`: "the improvement is not statistically
  significant. Even more surprisingly, the crowd does not always improve agreement at the level of individual
  categories." Example given: `[VERBATIM]` "the word 'semester' appears in LIWC's work category, but the
  crowd removed it from Empath."

### 2.5 Licence and maintenance

- **Licence: MIT.** I fetched `LICENSE.txt` from the repo directly. `[VERBATIM]` "Copyright (c) 2016 Ethan
  Fast / Permission is hereby granted, free of charge, to any person obtaining a copy of this software and
  associated documentation files (the 'Software'), to deal in the Software without restriction, including
  without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
  copies of the Software…"
- `[INFERENCE]` MIT + "sell copies" + the lexicon living inside the repo as `empath/data/categories.tsv`
  means **the category data is redistributable in a commercial product.** This is the single most important
  licensing fact in this document. (Caveat: PyPI's `license` metadata field reads `UNKNOWN` — the MIT grant
  is in the repo's `LICENSE.txt`, not the package metadata.)
- Stars 348, forks 60, 36 commits total.
- **Last commit: 2017-04-22** ("Update README.md"). Last substantive code commit: **2016-06-06** ("with cat
  construction cache").
- **Last PyPI release: 0.9 on 2016-06-06** (18 releases total, all between 2016-04-17 and 2016-06-06). PyPI's
  `info.version` reports **0.89** while a 0.9 release exists in the releases dict — a minor metadata oddity.
- **Maintenance status: unmaintained for ~9–10 years.** Not archived.

### 2.6 VERIFIED GOTCHA — `create_category()` is dead

I installed the package and inspected the source:
```python
def __init__(self, backend_url="http://54.148.189.209:8000"):
def create_category(self,name,seeds,model="fiction",size=100,write=True):
    resp = requests.post(self.backend_url + "/create_category", json={...})
```
The on-demand category generation — the paper's headline contribution — is an **HTTP call to a hardcoded EC2
IP address**. I tested it live:
```
curl http://54.148.189.209:8000/  -> HTTP:000 (no response)
requests.post(...)                -> ConnectionError: ConnectionResetError(54, 'Connection reset by peer')
```
**The backend is offline. `create_category()` cannot work.** Also `http://empath.stanford.edu` returned
nothing. `[INFERENCE]` Empath is usable **only** as a static 194-category / 7,642-term lexicon. The
"generate new categories from seed words" capability — which is what would let you build brand-specific
categories — is gone unless someone retrains the embedding themselves. Plan around this.

### 2.7 Verified API surface (from my own installation)

```python
from empath import Empath
lexicon = Empath()
lexicon.analyze(doc, categories=None, tokenizer='default', normalize=False)
lexicon.create_category(name, seeds, model='fiction', size=100, write=True)  # BROKEN, see 2.6
```
- `[VERBATIM]` README: "By default, Empath will return raw counts."
- Tokenizer options are `'default'` (bare `doc.split()`) and `'bigrams'`. `[INFERENCE]` `doc.split()` means
  **no punctuation stripping** — `"trust."` will not match `trust`. Any real use needs a custom tokenizer.
- Normalisation divides by total token count, so values are proportions of all tokens.
- Live smoke test on marketing-like copy:
  `analyze("Our premium skincare collection delivers clinically proven results you can trust.",
  normalize=True)` → `{'art': 0.0909, 'toy': 0.0909, 'shopping': 0.0909, 'valuable': 0.0909}`.
  `[INFERENCE]` "art" and "toy" firing on cosmetics copy is a concrete demonstration of the fiction-corpus
  false-positive problem, and of the punctuation issue (`trust.` did not match).
- Models named in README for `create_category`: `[VERBATIM]` "fiction, nytimes, and reddit".

---

## 3. NRC lexicons (Saif M. Mohammad, National Research Council Canada)

### 3.1 The licence terms — quoted exactly, because this is what trips people up

The **same 10-clause terms-of-use block appears on every NRC lexicon page** I opened (EmoLex, VAD, Emotion
Intensity). Download links are labelled, `[VERBATIM]`: "(Non-Commercial Use Only -- Research or Educational)".

Quoting the operative clauses `[VERBATIM]`:

1. **Research Use** — the lexicon "can be used freely for non-commercial research and educational purposes."
2. **Citation** — "Cite the papers associated with the lexicon in your research papers and articles that make
   use of them."
3. **Media Mentions** — "In news articles and online posts on work using the lexicon, cite the lexicon."
   Suggested wording: "We make use of the \<resource name\>, created by \<author(s)\> at the National
   Research Council Canada." Also: "We would appreciate a hyperlink to the lexicon home page and an email to
   the contact author".
4. **Credit** — "If you use the lexicon in a product or application, then acknowledge this in the 'About'
   page" and other relevant documentation, naming resource, authors, and NRC — e.g. "This
   application/product/tool makes use of the \<resource name\>, created by \<author(s)\>".
5. **No Redistribution** — "Do not redistribute the data. Direct interested parties to the lexicon home
   page." And: "You may not rent or license the use of the lexicon nor otherwise permit third parties to use
   it."
6. **Proprietary Notice** — users must ensure "any copyright notices, trademarks or other proprietary right
   notices placed by NRC on the lexicon remains in evidence."
7. **Title** — "All intellectual property rights in and to the lexicon shall remain the property of NRC."
8. **Commercial Licence** — "If interested in commercial use of the lexicon, contact the author:
   saif.mohammad@nrc-cnrc.gc.ca"
9. **Disclaimer** — NRC "disclaims any responsibility for the use of the lexicon and does not provide
   technical support", and "makes no representation and gives no warranty of any kind with respect to the
   accuracy, usefulness, novelty, validity" or completeness.
10. **Limitation of Liability** — "You will not make claims of any kind whatsoever upon or against NRC or the
    creators of the lexicon".

EmoLex page adds, `[VERBATIM]`: it is "made **freely available for research**, and has been commercially
licensed to companies for a small fee."

`[INFERENCE]` **This is the trap.** Clause 4 mentions "product or application", which reads permissive and is
routinely misread as a green light. It is not a grant — clause 1 restricts use to non-commercial, clause 5
forbids redistribution outright, and clause 8 requires a separate commercial licence. **For a commercial
brand-voice tool, all NRC lexicons are OUT unless a paid licence is obtained from Mohammad.** Clause 5 also
means you cannot bundle them even under a BYO model without the user fetching their own copy. Fee for a
commercial licence: **UNKNOWN** (the page says only "a small fee", no figure).

Ethics guidance the pages point to (worth reading before use): "Emotion Lexicons: Ethics and Data Statement",
"Ethics Sheet for Automatic Emotion Recognition and Sentiment Analysis" (2022), "Best Practices in the
Creation and Use of Emotion Lexicons" (2023).

### 3.2 NRC Emotion Lexicon (EmoLex)

- URL: https://saifmohammad.com/WebPages/NRC-Emotion-Lexicon.htm
- Version **0.92 (2010)**; `[VERBATIM]` "*Publicly Released*: 10 July 2011"; readme last updated Aug 2022.
- Copyright line, `[VERBATIM]`: "Copyright (C) 2011 National Research Council Canada (NRC)".
- Size, `[VERBATIM]`: "14,182 unigrams (words)"; a sense-level version of "~25,000 senses".
- 10 categories: 2 sentiments `[VERBATIM]` "negative, positive"; 8 emotions `[VERBATIM]` "anger,
  anticipation, disgust, fear, joy, sadness, surprise, trust".
- Scores, `[VERBATIM]`: "0 (not associated) or 1 (associated)" at word level; sense level "not associated,
  weakly, moderately, or strongly associated".
- Method, `[VERBATIM]`: "**Manual:** By crowdsourcing on Mechanical Turk." Domain: "General".
- Languages: English plus `[VERBATIM]` "over 100 languages by translating the English terms using Google
  Translate (August 2022)" — described as "English to 108 languages". Caveat given: `[VERBATIM]` "some of the
  translations may still be incorrect".
- Download: direct ZIP link, no registration form.
- Cite: Mohammad & Turney, *Computational Intelligence* 29(3), 436–465, 2013, "Crowdsourcing a Word-Emotion
  Association Lexicon"; and the NAACL-HLT 2010 workshop paper.
- Independent size check: lingmatch's curated copy (`emolex`) reports **28,480 terms across 8 categories** —
  note this differs from the 14,182 headline; `[INFERENCE]` likely a different packaging (possibly including
  translations or the DepecheMood-aligned 8-category variant; the lingmatch `emolex` row lists categories
  "afraid, amused, angry, annoyed, dont_care, happy, inspired, sad", which are **DepecheMood's** labels, not
  EmoLex's). Treat the lingmatch `emolex` row as mislabelled. I could not verify which artefact it holds.

### 3.3 NRC VAD Lexicon

- URL: https://saifmohammad.com/WebPages/nrc-vad.html
- **v2.1, March 2025**; v1 released July 2018.
- Dimensions, `[VERBATIM]`: valence = "the positive--negative or pleasure--displeasure dimension"; arousal =
  "the excited--calm or active--passive dimension"; dominance = "the powerful--weak or 'have full
  control'--'have no control' dimension".
- Sizes: page summary says `[VERBATIM]` "more than 20,000 English words"; v2 paper title covers "over 55k
  English Terms"; the lexicons index page gives v2.1 as `[VERBATIM]` "~55,000 terms (25k unigrams; 10k MWEs)"
  and v1.0 as "~20,000 words".
- Score range: v1 `[VERBATIM]` "the scores range from 0 (lowest V/A/D) to 1 (highest V/A/D)". The lexicons
  index page lists v2.1 range as `[VERBATIM]` "−1 to 1". `[INFERENCE]` The range changed between versions —
  do not assume 0–1 for v2.
- Method, `[VERBATIM]`: "manual annotation using Best--Worst Scaling", ratings "substantially more reliable
  than those in existing lexicons". NRC REB protocol 2017-98.
- Cite: Mohammad, arXiv:2503.23547 (2025) for v2; Mohammad, ACL 2018 (Melbourne) for v1; IJCNLP-AACL 2025 for
  MWEs.

### 3.4 NRC Emotion Intensity Lexicon (NRC-EIL) — formerly Affect Intensity (NRC-AIL)

- URL: https://saifmohammad.com/WebPages/AffectIntensity.htm
- `[VERBATIM]` "Version: 1"; "Released: March 2020". Earlier v0.5 was named the NRC Affect Intensity Lexicon.
- Size, `[VERBATIM]`: "close to 10,000 entries for eight emotions that Robert Plutchik argued to be basic or
  universal" — "anger, anticipation, disgust, fear, joy, sadness, surprise, and trust".
- Scores, `[VERBATIM]`: "the scores range from 0 to 1"; "A score of 1 means that the _w_ conveys the highest
  amount of emotion _e_."
- Cite: Mohammad, "Word Affect Intensities", LREC-2018, Miyazaki (arXiv:1704.08798).
- lingmatch's curated copy (`nrc_eil`) reports **5,975 terms, 8 categories, weighted** — smaller than the
  "close to 10,000" headline. `[INFERENCE]` likely thresholded or deduplicated during curation. UNKNOWN why.

### 3.5 NRC Hashtag lexicons (automatically created)

From https://saifmohammad.com/WebPages/lexicons.html, `[VERBATIM]` sizes:
- **NRC Hashtag Emotion Lexicon** v0.2 (2013) — "16,862 unigrams"; eight emotions from emotion-hashtag
  tweets; strength "0 to ∞ (association strength)".
- **NRC Hashtag Sentiment Lexicon** v1.0 (2013) — "54,129 unigrams; 316,531 bigrams; 308,808 pairs";
  sentiment from sentiment-hashtag tweets, "−∞ to ∞".
- **NRC Hashtag Affirmative/Negated Context Lexicons** v1.0 (2014) — "Affirmative: 36,357 unigrams, 159,479
  bigrams · Negated: 7,592 unigrams, 23,875 bigrams".
- Also on the same page: **Emoticon Lexicon (Sentiment140)** v1.0 2014 — "62,468 unigrams; 677,698 bigrams;
  480,010 pairs"; **Yelp Restaurant Sentiment Lexicon** v1.0 2014 — "39,274 unigram entries… 276,651 bigram
  entries"; **Amazon Laptop Sentiment Lexicon** v1.0 2014 — "26,577 unigram entries… 155,167 bigram entries".

Same terms of use. `[INFERENCE]` The Hashtag lexicons are derived from Twitter and scored on an unbounded
scale; they are the **worst** fit of the NRC family for formal marketing copy — wrong register, unbounded
scores requiring their own normalisation, and no meaningful mapping to LIWC's category structure.

### 3.6 Other Mohammad-hosted lexicons noted (same terms)

`[VERBATIM]` from the lexicons index: **NRC WorryWords** v1.0 2024, "~44,000 terms", anxiety "−3 (calmness) to
3 (anxiety)"; **NRC Words of Warmth (WoW)** v1.0 2025, "~31,000 terms (26k unigrams; 5k MWEs)", measuring
"warmth, competence, sociability, trust", −1 to 1; **NRC Word–Colour Association Lexicon** v0.92 2011,
"~14,000 words; ~25,000 senses"; **MSOL** v0.1 2009, "76,400 terms", binary pos/neg; **SCL-NMA** v1.0 2016
"~3,200 terms"; **SemEval-2015 English Twitter Sentiment Lexicon** v1.0 2015 "~1,500 terms"; **SCL-OPP** v1.0
2016 "~1,200 terms".

`[INFERENCE]` **Words of Warmth is conceptually the closest open analogue to LIWC's Clout** (it explicitly
measures competence and warmth), but it carries the same non-commercial terms, so it is unavailable for the
same reason. Worth flagging as the thing to licence if a paid NRC deal is ever pursued.

---

## 4. VADER — what it actually does, and its fit for marketing copy

Repo: https://github.com/cjhutto/vaderSentiment · Paper: Hutto & Gilbert, ICWSM-14.

### 4.1 Licence

- **MIT.** `[VERBATIM]` README: "It is fully open-sourced under the `[MIT License]` (we sincerely appreciate
  all attributions and readily accept most contributions, but please don't hold us liable)."
- NLTK's `nltk_data` index independently lists `vader_lexicon` with `[VERBATIM]` License "MIT License",
  authors "C.J. Hutto and Eric Gilbert".
- `[INFERENCE]` Cleanly usable in a commercial product, redistributable, no attribution obligation beyond
  the MIT notice (the citation request is a courtesy, not a licence term).

### 4.2 What it measures

- Lexicon size, `[VERBATIM]`: "Over 9,000 token features were rated… This left us with just over **7,500
  lexical features** with validated valence scores".
  `[COMPUTED]` I downloaded `vader_lexicon.txt`: **7,520 entries**, valence range **−3.9 to +3.4**.
  (Note: the README describes the *rating* scale as −4 to +4; the realised means span −3.9 to 3.4.)
- Construction, `[VERBATIM]`: "Sentiment ratings from 10 independent human raters (all pre-screened, trained,
  and quality checked for optimal inter-rater reliability)… rated on a scale from '[–4] Extremely Negative' to
  '[4] Extremely Positive'… We kept every lexical feature that had a non-zero mean rating, and whose standard
  deviation was less than 2.5".
- Example valences, `[VERBATIM]`: "'okay' has a positive valence of 0.9, 'good' is 1.9, and 'great' is 3.1,
  whereas 'horrible' is –2.5, the frowning emoticon :( is –2.2, and 'sucks' and it's slang derivative 'sux'
  are both –1.5."
- Outputs: **compound**, `[VERBATIM]` "computed by summing the valence scores of each word in the lexicon,
  adjusted according to the rules," then normalised between −1 and +1; described as a "normalized, weighted
  composite score". Suggested thresholds: positive ≥ 0.05, neutral between −0.05 and 0.05, negative ≤ −0.05.
- **pos/neu/neg** are `[VERBATIM]` "ratios for proportions of text that fall in each category". Crucial
  caveat, `[VERBATIM]`: "these proportions represent the 'raw categorization' of each lexical item… they **do
  not** account for the VADER rule-based enhancements such as word-order sensitivity for sentiment-laden
  multi-word phrases, degree modifiers, word-shape amplifiers, punctuation amplifiers, negation polarity
  switches, or contrastive conjunction sensitivity."
- The rule layer (this is what distinguishes VADER from a plain lexicon), `[VERBATIM]`: "these heuristics go
  beyond what would normally be captured in a typical bag-of-words model. They incorporate **word-order
  sensitive relationships** between terms." Rules include degree modifiers (`[VERBATIM]` "intensity *boosters*
  such as 'very' and intensity *dampeners* such as 'kind of'"), capitalisation emphasis, punctuation
  amplifiers (exclamation marks), negation polarity switches, and contrastive conjunctions ("but").
- Empirical rule magnitude, `[VERBATIM]`: "for 95% of the data, using a degree modifier increases the positive
  sentiment intensity of example (a) by 0.227 to 0.36, with a mean difference of 0.293 on a rating scale from
  1 to 4."

### 4.3 Applicability to formal marketing copy vs social media — what the source actually claims

The repo makes a domain claim in both directions, and it is important not to overstate either:
- Intended domain, `[VERBATIM]`: "specifically attuned to sentiments expressed in social media"; the lexicon
  is called especially suited to "microblog-like contexts".
- Broader claim, `[VERBATIM]`: it "works well on texts from other domains", and the lexicon "is also
  generally applicable to sentiment analysis in other domains."
- The evidence behind the broader claim: the repo ships four ground-truth datasets — `[VERBATIM]` "5,190
  sentence-level snippets from 500 New York Times opinion news editorials/articles"; "10,605 sentence-level
  snippets from rotten.tomatoes.com"; "3,708 sentence-level snippets from 309 customer reviews on 5 different
  products"; plus tweets.
- **I could not verify the per-domain F1 / correlation figures from the paper** — the repo README does not
  reproduce the paper's Table 4/5 performance numbers, and I did not obtain the ICWSM-14 PDF. So: the claim
  "works well on other domains" is stated by the authors and backed by the existence of an NYT-editorial
  ground-truth set, but **the exact NYT-domain accuracy figure is UNKNOWN to me.**

`[INFERENCE]` For brand-voice work on formal marketing copy, VADER's realistic role is narrow but real:
1. Its lexicon is MIT and shippable, so it is a legitimate open substitute for LIWC's `tone_pos`/`tone_neg`
   *valence signal*.
2. Several of its rules are actively **wrong-register** for marketing copy: capitalisation emphasis and
   exclamation-mark amplification will systematically inflate compound scores on ad copy and CTAs (which use
   caps and exclamation marks as *design conventions*, not affect). Emoticon/slang entries will almost never
   fire on brand copy, so a large slice of the lexicon is dead weight.
3. It produces a **document-level composite**, not a percentage-of-words category count. That makes it
   structurally different from LIWC output and it cannot be dropped into a LIWC-style feature vector without
   deciding what it is standing in for.
4. `[INFERENCE]` If used for a Tone analogue, the defensible configuration is to use VADER's *lexicon
   valences* with LIWC-style percentage-of-words aggregation, and to disable or at least flag the
   caps/punctuation amplifiers. That is a deviation from VADER-as-published and must be documented as such.

### 4.4 Maintenance

- Stars ~5,036, forks ~1,058, 135 commits on `master`, 56 open issues, 11 open PRs.
- **Releases section is empty** — no tagged releases on GitHub. Repo `updated_at` 2026-07-27, so the
  repository is still being touched. Not archived.
- `[INFERENCE]` VADER is the healthiest project in this survey by activity and adoption, and the least
  licence-encumbered. It is also the narrowest in what it measures.

---

## 5. The rest of the lexicon landscape — licence and the LIWC-ish gap each fills

### 5.1 General Inquirer (Harvard IV-4 + Lasswell)

- **The canonical site is DEAD.** `www.wjh.harvard.edu` no longer resolves (`getaddrinfo ENOTFOUND`). I read
  the content via the Wayback Machine (`http://web.archive.org/web/2019id_/http://www.wjh.harvard.edu/~inquirer/`).
- Composition, `[VERBATIM]`: "General Inquirer tag categories from four sources: (1) the Harvard IV-4
  dictionary, (2) the Lasswell value dictionary, (3) several categories recently constructed, and (4)
  'marker' categories primarily developed as a resource for disambiguation".
- Size, `[VERBATIM]` from the spreadsheet guide: "Each of the spreadsheet's **11,788 rows** begins with an
  entry word or word sense in strict alphabetical order. The second column indicates whether the entry word
  appeared in the Harvard ('H4'), Lasswell ('Lvd') or both ('H4Lvd') dictionaries. The following **182
  columns** each show the assignments for a specified category." Version 1.02, as of August 20, 2000.
- Lasswell provenance, `[VERBATIM]`: "The Lasswell dictionary entries remain exactly those developed by
  Namenwirth and Weber, as described in their book *Dynamics of Culture*."
- Harvard expansion, `[VERBATIM]`: "The Harvard dictionary shown in the spreadsheet was expanded in 1998 to
  include almost all words, except for special cases such as proper names, that occur 4 or more times per
  million according to the Thorndyke-Lorge counts."
- Selected `[VERBATIM]` category sizes: Positiv "1,915 words of positive outlook"; Negativ "2,291 words of
  negative outlook"; Pstv "1045 positive words"; Ngtv "1160 negative words"; **Strong "1902 words implying
  strength"**; **Power "689 words… indicating a concern with power, control or authority"**; Weak "755 words
  implying weakness"; Submit "284 words… connoting submission to authority or power"; Active "2045 words
  implying an active orientation"; Passive "911 words indicating a passive orientation"; Ovrst "'Overstated',
  696 words indicating emphasis"; Undrst "'Understated', 319 words indicating de-emphasis and caution";
  Academ "153 words relating to academic, intellectual or educational matters"; Econ@ "510 words of an
  economic, commercial, industrial, or business orientation"; Virtue "719 words"; Vice "685 words";
  Pleasur "168 words"; Pain "254 words"; Arousal "166 words"; EMOT "311 words related to emotion".
- **LICENCE — this is the blocker.** `[VERBATIM]` from the GI homepage: "it is not packaged to be commercially
  available, nor do we intend to commit ourselves to providing the support services such availability would
  require. For the last several years, we have made the system available for **academic research purposes**…
  **To obtain a copy for academic purposes, please email us from your 'edu' address.** Please comply carefully
  with the terms of use in the short 'license' section of the documentation that comes the the download,
  **including the request not to distribute the General Inquirer on your own.**"
- Contact given: Roger Hurwitz (rhhu@csail.mit.edu). `[VERBATIM]` "please put 'Inquirer' as the first word in
  any email you send to Roger."
- **I could not verify the exact text of the "short license section"** — it ships inside the download, which
  requires an .edu email. So the precise licence wording is **UNKNOWN**; what IS on the record is
  academic-only access plus an explicit no-redistribution request.
- **Gap it would fill:** GI is the only resource surveyed with rich *Strong/Weak/Power/Submit/Active/Passive*
  (Osgood semantic-differential) categories — the closest lexical proxy anywhere to LIWC's Clout construct,
  plus Overstated/Understated which map onto brand assertiveness. Losing it is the biggest single content gap.
- `[INFERENCE]` A `.dic`-format copy of the Inquirer exists in the lingmatch OSF repository (`inquirer.dic`,
  263,444 bytes — I downloaded it: **226 categories, 8,623 entries**). That copy's redistribution status is
  **unclear and I would not rely on it** — the upstream author explicitly requests no third-party
  distribution, and a third party hosting it on OSF does not create a licence. **Flag this to legal before
  use.** Do not treat "it's on OSF" as permission.

### 5.2 Loughran-McDonald financial sentiment dictionaries

- URL: https://sraf.nd.edu/loughranmcdonald-master-dictionary/ · Site notice `[VERBATIM]` "**Updated: March,
  2026**"; data coverage 1993–2025.
- **Licence, quoted in full — this is the whole of it:** `[VERBATIM]` "The dictionary/sentiment lists are free
  for use in academic research." and `[VERBATIM]` "For commercial licenses, please contact us at
  loughranmcdonald@gmail.com."
- Categories, `[VERBATIM]`: "negative, positive, uncertainty, litigious, strong modal, weak modal, and
  constraining", plus a Complexity field covering `[VERBATIM]` "the words included in the lexicon developed in
  our 2024 JFQA measure for measuring firm complexity."
- Per-word data includes `[VERBATIM]` "counts, proportion of total, average proportion per document, standard
  deviation of proportion per document", document counts, the seven category flags, complexity, syllable
  count, and source.
- Versioning, `[VERBATIM]`: "The sentiment words are flagged with a number indicating the year in which they
  were added to the list." A negative year marks removal.
- Base lexicon, `[VERBATIM]`: "The base dictionary is derived from release 4.0 of 2of12inf," which "does not
  contain abbreviations, acronyms, British English, hyphenated words, names, or phrases." Extended with tokens
  from "all 10-K type filings for the full EDGAR 10-K archive and earnings calls from CapIQ."
- Formats: CSV and XLSX (`Loughran-McDonald_MasterDictionary_1993-2025.csv`).
- **Per-category word counts: UNKNOWN from the page.** It states none. (lingmatch's curated copy
  `loughranmcdonald` reports **4,159 terms across 9 categories**: "Negative, Positive, Uncertainty, Litigious,
  Constraining, Superfluous, …" — I could not verify that against the upstream file.)
- **Gap it would fill:** `strong modal` / `weak modal` are a direct, purpose-built proxy for **hedging vs
  assertion** — one of the most decision-relevant brand-voice dimensions, and closer to Clout's "confident vs
  tentative" framing than anything in LIWC's own public categories. `uncertainty` maps onto LIWC `tentat`;
  `litigious` and `constraining` have no LIWC counterpart and are genuinely useful for regulated-industry copy.
- **Licence verdict:** academic-research-only grant; commercial use requires contacting the authors. **OUT for
  a commercial product without a negotiation.** Same posture as NRC, less bureaucratic.

### 5.3 MPQA Subjectivity Lexicon (Wilson, Wiebe & Hoffmann 2005)

- **Canonical host is DEAD** (`mpqa.cs.pitt.edu` does not resolve). Read via Wayback:
  `http://web.archive.org/web/2020id_/https://mpqa.cs.pitt.edu/lexicons/subj_lexicon/`.
- **LICENCE — the good news.** `[VERBATIM]` from the archived page: "Subjectivity Lexicon **Made available
  under the terms of GNU General Public License**. They are distributed without any warranty."
- Access on the live site was gated: `[VERBATIM]` "To access the MPQA Subjectivity Lexicon, please fill out
  the following form" (name, institution, e-mail). `[INFERENCE]` A registration form does not override a GPL
  grant on the data itself; once obtained under GPL, GPL terms govern. But GPL is **copyleft** — see verdict.
- `[COMPUTED]` I obtained `subjclueslen1-HLTEMNLP05.tff` from a GitHub mirror and counted:
  **8,221 entries** — by type: `strongsubj` 5,569, `weaksubj` 2,652; by priorpolarity: negative 4,911,
  positive 2,718, neutral 570, both 21, weakneg 1.
- Format (verbatim from the README I read): `type=strongsubj len=1 word1=abuse pos1=verb stemmed1=y
  priorpolarity=negative`.
  - `[VERBATIM]` "A clue that is subjective in most context is considered strongly subjective (strongsubj),
    and those that may only have certain subjective usages are considered weakly subjective (weaksubj)."
  - `[VERBATIM]` "stemmed1 - y (yes) or n (no)… If stemmed1=y, this means that the clue should match all
    unstemmed variants of the word with the corresponding part of speech."
  - `[VERBATIM]` "priorpolarity - positive, negative, both, neutral. The prior polarity of the clue. Out of
    context, does the clue seem to evoke something positive or something negative."
- Cite: Wilson, Wiebe & Hoffmann (2005), HLT/EMNLP 2005; clues largely from Riloff & Wiebe (2003).
- **The README contains no licence clause** — I read it in full. The GPL statement exists only on the
  (now-dead) website. `[INFERENCE]` Preserve the Wayback capture as evidence if this is relied upon.
- **Gap it would fill:** the **strongsubj/weaksubj distinction is unique** — nothing in LIWC or in any other
  open resource here separates "inherently opinionated" from "contextually opinionated" vocabulary. For brand
  voice this maps onto *objective/factual vs evaluative/promotional register*, which is a real axis LIWC
  cannot measure. Also POS-tagged, so it composes well with spaCy.
- **Licence verdict:** usable commercially, **but GPL is viral.** If the lexicon file is bundled, the
  distribution question becomes non-trivial (data-vs-program is a contested area of GPL interpretation).
  `[INFERENCE]` Safest posture: use it, but keep it in a separately-distributed data package, and get legal
  sign-off. Do not silently vendor a GPL file into a proprietary product.

### 5.4 AFINN (Finn Årup Nielsen)

- Repo: https://github.com/fnielsen/afinn · **Licence: Apache-2.0** (stated in the repo sidebar).
  `[INFERENCE]` Apache-2.0 is permissive and commercially safe including redistribution — the best licence in
  this entire survey.
- `[COMPUTED]` I downloaded the data files and counted entries and score ranges directly:
  | File | entries | score range |
  |---|---|---|
  | `AFINN-en-165.txt` | **3,382** | −5 to +5 |
  | `AFINN-111.txt` | **2,477** | −5 to +5 |
  | `AFINN-96.txt` | **1,480** | −5 to +5 |
  | `AFINN-emoticon-8.txt` | **96** | −3 to +4 |
  | `AFINN-da-32.txt` (Danish) | **3,552** | −5 to +5 |
  (The repo README states **none** of these sizes or the score range — `[VERBATIM]` confirmed absent. All the
  numbers above are mine, from the files.)
- What it measures: single-dimension sentiment valence, integer-weighted. `[VERBATIM]` repo description:
  "AFINN sentiment analysis in Python: Wordlist-based approach for sentiment analysis."
- Languages supported by the Python package: English (default), Danish, Finnish, Swedish, Turkish, plus an
  `emoticons=True` option.
- API, `[VERBATIM]`: `from afinn import Afinn; afinn = Afinn(); afinn.score('This is utterly excellent!')` →
  `3.0`.
- Cite: Nielsen, "A new ANEW: evaluation of a word list for sentiment analysis in microblogs", ESWC2011
  "Making Sense of Microposts" workshop, CEUR vol. 718, pp. 93–98, May 2011.
- Repo activity: 129 commits, 473 stars, 220 forks. **Releases section empty** — no tagged releases; last
  release date **UNKNOWN**.
- **Gap it would fill:** a small, permissively-licensed, integer-weighted valence list. Overlaps VADER almost
  entirely and is smaller and cruder (no rule layer, microblog-derived). `[INFERENCE]` Include only as a
  cross-check / ensemble member for Tone; it adds no construct VADER lacks.

### 5.5 SentiWordNet 3.0

- Repo: https://github.com/aesuli/SentiWordNet
- **Licence: CC BY-SA 4.0.** `[VERBATIM]` from the data file header itself: "SentiWordNet is distributed under
  the Attribution-ShareAlike 4.0 Unported (CC BY-SA 4.0) license." Repo page adds `[VERBATIM]` "this license
  allows the use of SentiWordNet in commercial applications, provided that the application mentions the use"
  and that "SentiWordNet is attributed to its authors."
  (NLTK's index lists it as `[VERBATIM]` "Creative Commons Attribution ShareAlike 3.0 Unported license" —
  a version discrepancy between distributions. The file header says 4.0; trust the file.)
- Version, `[VERBATIM]`: "The current version of SentiWordNet is 3.0, which is based on WordNet 3.0."
  File header: `[VERBATIM]` "# SentiWordNet v3.0.0 (1 June 2010)".
- What it measures, `[VERBATIM]`: "SentiWordNet assigns to each synset of WordNet three sentiment scores:
  positivity, negativity, objectivity." Format from the file header: `[VERBATIM]` "POS ID PosScore NegScore
  SynsetTerms Gloss", and "The objectivity score can be calculated as: ObjScore = 1 - (PosScore + NegScore)".
- `[COMPUTED]` I downloaded `SentiWordNet_3.0.0.txt` (117,686 lines) and counted: **117,660 synset rows**, of
  which **29,095 have a non-zero PosScore or NegScore** (i.e. ~75% of synsets are fully objective).
  The repo page states no synset count — `[VERBATIM]` confirmed absent.
- Repo: 339 stars, 73 forks, **6 commits total.** `[INFERENCE]` Static artefact, not a maintained project.
  That is fine for a frozen lexicon.
- **Dependency caveat:** it is keyed on WordNet 3.0 **synset IDs**, not words. Using it requires word-sense
  disambiguation (or a naive first-sense/average-over-senses heuristic that discards most of its value).
  WordNet's own licence is separate — NLTK records it as `[VERBATIM]` "WordNet 3.0 Copyright 2006 by Princeton
  University. All rights reserved… Permission to use, copy, modify and distribute this software and database
  and its documentation for any purpose" fee-free with notice retention. I could not open
  wordnet.princeton.edu/license-and-commercial-use (HTTP 403), so the **full** WordNet licence text is
  **UNVERIFIED by me**, though the NLTK-recorded summary indicates commercial use is permitted.
- **Gap it would fill:** sense-level rather than word-level sentiment, and an explicit **objectivity** score.
  `[INFERENCE]` The objectivity dimension is genuinely interesting for brand voice (factual vs evaluative
  copy) and partially duplicates MPQA's subjectivity axis without the GPL problem. The WSD requirement is a
  significant engineering cost. **ShareAlike is a real constraint** if the lexicon or a derivative of it is
  redistributed — CC BY-SA on data can force the derived dataset to be BY-SA too.

### 5.6 WordNet-Affect (Strapparava & Valitutti, LREC 2004)

- Pages: https://wndomains.fbk.eu/wnaffect.html and https://wndomains.fbk.eu/download.html
- What it is, `[VERBATIM]`: "an extension of WordNet Domains, including a subset of synsets suitable to
  represent affective concepts", tagged with "affective labels" (a-labels).
- Valence a-labels (four), `[VERBATIM]`: positive, negative, ambiguous — for states "whose valence depends on
  semantic context" such as *surprise#1* — and neutral.
- Primary a-labels, `[VERBATIM]`: "emotion (anger#1, fear#1), mood (animosity#1, amiable#1), trait
  (aggressiveness#1, competitive#1), cognitive state (confusion#2, dazed#2), physical state (illness#1, all in
  #1), hedonic signal (hurt#3, suffering#4), emotion-eliciting situation (awkwardness#3, out of danger#1),
  emotional response (cold sweat#1, tremble#2), behaviour (offense#1, inhibited#1), attitude (intolerance#1,
  defensive#1), sensation (coldness#1, feel#3)."
- **Size: UNKNOWN.** `[VERBATIM]` The page gives no synset or word counts. The only quantity mentioned is the
  corpus behind the Affective-Weight function, "a large corpus of texts (100 millions of words)".
- **Licence.** The `wnaffect.html` page has **no licence text** — only `[VERBATIM]` "FBK-irst © 2009. All
  Rights Reserved." The download page states `[VERBATIM]` "WordNet Domains is licensed under a Creative
  Commons Attribution 3.0 Unported License" — **but that statement is scoped to WordNet *Domains*, and no
  separate licence is listed for the WordNet-Affect component.** Access requires `[VERBATIM]` "fill the form
  with your data (they will be maintained in a database at FBK) and accept the agreement terms" — and **the
  agreement text is not shown on the page.** So: **the licence status of WordNet-Affect specifically is
  UNVERIFIED.** `[INFERENCE]` CC BY 3.0 would be commercially fine if it covers Affect, but I would not
  assume it does. This resource is a legal unknown, not a legal green light.
- Cite: Strapparava & Valitutti, "WordNet-Affect: an affective extension of WordNet", LREC 2004, pp. 1083–1086.
- **Gap it would fill:** the **mood / trait / attitude** distinction is unique — no other resource separates a
  transient emotion from a stable disposition, which is arguably exactly what "brand voice" is (a stable
  trait, not a momentary mood). `[INFERENCE]` Conceptually the most interesting resource in this list for the
  problem at hand, and the one whose licence I am least able to confirm. Worth a direct email to FBK.

### 5.7 Moral Foundations Dictionary (MFD 1.0, MFD 2.0, eMFD)

**MFD 1.0** (Graham & Haidt) — https://moralfoundations.org/other-materials/
- `[COMPUTED]` I downloaded `moral foundations dictionary.dic` (5,291 bytes): **11 categories, 324 entries.**
  Categories: HarmVirtue, HarmVice, FairnessVirtue, FairnessVice, IngroupVirtue, IngroupVice,
  AuthorityVirtue, AuthorityVice, PurityVirtue, PurityVice, MoralityGeneral.
- Attribution, `[VERBATIM]`: "created by Jesse Graham and Jonathan Haidt"; "For use with the Linguistic
  Inquiry and Word Count program".
- **LICENCE: none stated.** `[VERBATIM]` The only rights language on the page is the footer: "© Copyright 2024
  by MoralFoundations.org. All rights reserved." Commercial use is **not addressed anywhere** on the page —
  no permissions grant, no redistribution clause, no non-commercial restriction, no citation requirement.
  `[INFERENCE]` "All rights reserved" with no grant is the **worst** licence posture in this survey — worse
  than an explicit non-commercial restriction, because there is nothing to comply with. Default copyright
  applies. **Do not bundle.**

**MFD 2.0** — hosted at https://osf.io/xakyw/, mirrored in `medianeuroscience/emfd`
- `[COMPUTED]` I downloaded `mfd2.0.dic` (24,574 bytes): **10 categories, 2,103 entries.** Categories:
  care.virtue, care.vice, fairness.virtue, fairness.vice, loyalty.virtue, loyalty.vice, authority.virtue,
  authority.vice, sanctity.virtue, sanctity.vice. (Note: no MoralityGeneral, unlike 1.0.)
- Licence: **UNKNOWN** — I did not find a licence statement. The mirroring repo `emfdscore` is **GPL-3.0**
  (I fetched its LICENSE file and confirmed the GPLv3 preamble), but that covers the *code*, not the
  dictionary data. `[INFERENCE]` The data licence is unresolved.

**eMFD (Extended MFD)** — https://github.com/medianeuroscience/emfd
- `[VERBATIM]` README: "Hopp, F. R., Fisher, J. T., Cornell, D., Huskey, R., & Weber, R. (2020). The extended
  Moral Foundations Dictionary (eMFD): Development and applications of a crowd-sourced approach to extracting
  moral intuitions from text. *Behavior Research Methods*, https://doi.org/10.3758/s13428-020-01433-0"
- Repo: 46 stars, 13 forks, `updated_at` 2026-07-06. Ships `emfd_scoring` (for text scoring) and `emfd_amp`
  (for behavioural paradigms). Licence of the data: **UNKNOWN**.
- lingmatch's curated `mfd` entry reports **2,104 terms, 10 categories** — consistent with my MFD 2.0 count.
- **Gap it would fill:** LIWC-22 has a single `moral` category (356 entries per the manual). MFD gives ten
  foundation-specific axes. `[INFERENCE]` For brand voice this maps onto value-signalling (sustainability =
  sanctity/care; "fair trade" = fairness; "join our community" = loyalty), which is a real and increasingly
  important brand dimension LIWC handles crudely. **Attractive construct, unusable licence.** The eMFD paper
  is the route to a licence conversation.

### 5.8 Concreteness (Brysbaert, Warriner & Kuperman 2014)

- DOI 10.3758/s13428-013-0403-5, *Behavior Research Methods* 46(3), 904–911. I downloaded the publisher PDF
  (OpenAlex `oa_status: bronze`, PDF at
  https://link.springer.com/content/pdf/10.3758/s13428-013-0403-5.pdf).
- Size, `[VERBATIM]` from the abstract: "Concreteness ratings are presented for **37,058 English words and
  2,896 two-word expressions** (such as zebra…)". Also `[VERBATIM]` in the body: "This left us with a list of
  37,058 words and 2,896 two-word expressions." (Title says "40 thousand" = 37,058 + 2,896 ≈ 39,954.)
- Scale, `[VERBATIM]`: "a **5-point rating scale** going from abstract to concrete and to use the letter N
  when you do not [know the word]"; anchors `[VERBATIM]` "1=very abstract (language-based), 5=very concrete
  (experience-based)".
- Collection: crowdsourced (Amazon Mechanical Turk); responders restricted; `[VERBATIM]` "Abstract (language
  based) / Concrete (experience based)" anchoring.
- Data location, `[VERBATIM]`: "Electronic supplementary material The online version of this article
  (doi:10.3758/s13428-013-0403-5) contains supplementary material". **The `crr.ugent.be` links are dead** —
  I probed `crr.ugent.be/archives/1330` and `/programs-data/word-ratings`: both HTTP 404.
- **Licence: UNKNOWN.** `bronze` OA on OpenAlex means free-to-read at the publisher with **no open licence**.
  The paper text I read contains no data licence statement. `[INFERENCE]` Psycholinguistic norm datasets are
  conventionally reused freely with citation, and OpenAlex records a 2018 re-release of this data via
  `[VERBATIM]` "The Data Ark project (https://osf.io/view/DataArk/)… shared with the authors' permission" —
  which is evidence of intended free reuse, but **is not a licence grant I can quote.** Norms datasets are a
  grey zone: widely redistributed in practice, rarely explicitly licensed. Flag for legal.
- lingmatch's curated copy `crr_concreteness`: **39,954 terms, 2 categories (concreteness, familiar),
  weighted** — exactly matches 37,058 + 2,896. Good corroboration.
- **Gap it would fill:** LIWC-22 has **no concreteness dimension at all.** Its closest proxy is `BigWords`
  (`[VERBATIM]` "Percent words 7 letters or longer"), which is a crude orthographic stand-in. Concreteness is
  a *first-class brand-voice variable* — "soft, breathable cotton" vs "innovative comfort solutions" is
  precisely a concreteness contrast, and it is one of the most actionable things a copy tool can report.
  `[INFERENCE]` **This is a case where the open stack is STRICTLY BETTER than LIWC-22, not merely a
  substitute.** Worth saying out loud in the design doc.

### 5.9 Age of Acquisition (Kuperman, Stadthagen-Gonzalez & Brysbaert 2012)

- DOI 10.3758/s13428-012-0210-4, *Behavior Research Methods* 44, 978–990. Publisher PDF downloaded
  (bronze OA).
- Size, `[VERBATIM]` abstract: "We present age-of-acquisition (AoA) ratings for **30,121 English content words
  (nouns, verbs, and adjectives)**." Body confirms `[VERBATIM]` "The selection resulted in a total of 30,121".
- Measurement, `[VERBATIM]`: participants reported "(in years) at which they thought they had learned the
  word." Explicitly **not** a Likert scale — `[VERBATIM]` "we did not ask participants to use a 7-point Likert
  rating scale, because this artificially restricts the response range and is [not…]".
- Rater demographics, `[VERBATIM]`: "Their ages ranged from 15 to 82 years, with 8% of the responders being
  younger than 20 years, 47% from 20 to [30…]".
- There is an **Erratum**: DOI 10.3758/s13428-013-0348-8 (2013). `[INFERENCE]` Use the corrected data.
- **Licence: UNKNOWN** (bronze OA, no licence statement in the paper).
- lingmatch's `crr_aoa`: **31,105 terms, 1 weighted category `age_of_acquisition`** — slightly more than
  30,121; UNKNOWN why (possibly includes the erratum additions).
- **Gap it would fill:** reading-level / accessibility. LIWC-22 has nothing comparable. `[INFERENCE]` For
  brand voice this is directly actionable — "is our copy pitched at a 7-year-old's vocabulary or a
  15-year-old's?" — and it is a much better accessibility measure than `BigWords` or a Flesch score because
  it is empirically grounded per-word rather than syllable-counted.

### 5.10 Word frequency norms — SUBTLEX-US (Brysbaert & New 2009)

- DOI 10.3758/BRM.41.4.977, *Behavior Research Methods* 41(4), 977–990. Publisher PDF downloaded.
- Corpus, `[VERBATIM]`: "In the end, **8,388 films and television episodes** were retained, with a total of
  **51.0 million words** (16.1 million from television series, 14.3 million from films before 1990, and 20.6
  million from films after 1990)." Source `[VERBATIM]`: "Subtitles were downloaded from the Web site
  www.opensubtitles.org."
- Availability, `[VERBATIM]`: "The new SUBTL frequency norms from the SUBTLEXUS corpus are **freely available
  for research purposes** from http://brm.psychonomic-journals.org/content/supplemental".
  `[INFERENCE]` "**freely available for research purposes**" is a research-scoped grant, not an open licence.
  Commercial redistribution status: **UNKNOWN / likely restricted.** This is a genuine constraint that is
  routinely ignored in practice.
- Why subtitles, `[VERBATIM]`: "frequencies based on television and film subtitles are better than frequencies
  based on [written registers]". Comparison baselines given `[VERBATIM]`: "KF (based on 1 million words;
  Kučera & Francis, 1967); Celex (based on 17.9 million words); HAL (based on 130 million words)".
- Optimal corpus size finding, `[VERBATIM]`: "frequency counts for high-frequency words reach a stable level
  at a corpus size of [~2-4 million]" while "the gain to be made levels off at a corpus size of 16 million
  words. This is rather small." HF/LF split: `[VERBATIM]` "N = 3,754 and 27,572 for high- and low-frequency
  words".
- **Gap it would fill:** a normative baseline for "is this word unusual?", needed for distinctiveness scoring
  and for any TF-IDF-style brand-signature analysis. LIWC has nothing like it (LIWC-22 added a word-frequency
  feature per the SLR, but it is inside the paid product).
- `[INFERENCE]` **Alternative with a clean licence:** if SUBTLEX's research-only grant is a problem, frequency
  norms can be computed from any permissively-licensed corpus (e.g. Wikipedia dumps, CC-licensed web crawls).
  Frequency is the one resource in this survey that is **cheap to regenerate from scratch**, so it should
  never be a licensing blocker. Recommend generating rather than importing.

### 5.11 Warriner, Kuperman & Brysbaert (2013) VAD norms

- DOI 10.3758/s13428-012-0314-x, *Behav Res* 45, 1191–1207. Publisher PDF downloaded.
- Size, `[VERBATIM]` title/abstract: "Norms of valence, arousal, and dominance for **13,915 English lemmas**".
  Body: `[VERBATIM]` "13,915 words, of which 22.5% are most often used as adjec[tives]".
- Scale, `[VERBATIM]`: rated "on three dimensions using a **9-point scale**"; "The scale ranges from 1 (happy
  [excited; controlled]) to 9 (unhappy [calm; in control])" with `[VERBATIM]` "select the middle of the scale
  (rating 5)" for neutral. Anchors were then reoriented — `[VERBATIM]` "we did anchor our scales in the same
  direction, with… a more intuitive low-to-high scale (e.g., sad to happy rather than happy to sad) across all
  three dimensions."
- Observation counts, `[VERBATIM]`: "281,735 observations for dominance (74% [of the] data pool)"; "more than
  87%" of lists had "15 ratings each".
- Distribution, `[VERBATIM]`: "Electronic supplementary material The online version of this article
  (doi:10.3758/s13428-012-0314-x) contains supplementary material".
- **Licence: UNKNOWN** (bronze OA; no data licence in the paper). Same grey zone as §5.8/5.9.
- lingmatch's `crr_vad`: **13,915 terms, 3 weighted categories** — exact match, good corroboration.
- **Gap it would fill:** this is the **open, commercially-cleaner substitute for NRC-VAD.** Same three
  dimensions, human-rated, 13,915 lemmas vs NRC-VAD v1's ~20,000 — and *without* NRC's explicit
  non-commercial clause. `[INFERENCE]` **This is the single most important licence arbitrage in the survey:
  if you need valence/arousal/dominance, use Warriner rather than NRC-VAD.** Warriner's licence is unstated
  (grey), NRC's is explicitly non-commercial (red). Grey beats red.
- `[INFERENCE]` **Dominance is the best open proxy for LIWC's Clout available with a non-red licence.**
  Kacewicz's Clout is about status/confidence; Warriner's dominance dimension is literally
  "powerful/weak, in-control/out-of-control" rated per word. It is not the same construct and must not be
  labelled Clout, but it is a defensible, citable, brand-relevant dimension of its own.

### 5.12 Others encountered (noted for completeness, not deeply verified)

From the lingmatch catalogue (§6.4), all sizes `[VERBATIM]` from `dict_info.csv`; **licences not verified by
me for any of these**:
- `huliu` (Bing Liu opinion lexicon) — 6,789 terms, positive/negative. NLTK's index lists `opinion_lexicon`
  as `[VERBATIM]` "Creative Commons Attribution 4.0 International", "Copyright (C) 2011 Bing Liu".
  `[INFERENCE]` **CC BY 4.0 is commercially clean and redistributable** — one of the few unambiguously safe
  sentiment lists besides VADER/AFINN.
- `anew` (Affective Norms for English Words) — 1,034 terms, pleasure/arousal/dominance. `[INFERENCE]` ANEW is
  the predecessor to Warriner and is known to be access-restricted; Warriner supersedes it in size and
  availability. Skip.
- `labmt` (labMT / Dodds hedonometer) — 3,934 terms, weighted sentiment.
- `senticnet` — 100,000 terms, weighted sentiment. `slangsd` — 64,061. `depechemood` — 114,000 terms across 8
  emotions. `[INFERENCE]` Large automatically-derived lists; licence and precision both unverified.
- `galc` (Geneva Affect Label Coder) — 274 terms, **38 emotion categories** — by far the finest-grained
  emotion taxonomy found (Admiration_Awe, Amusement, Anger, Anxiety, Beingtouched, Boredom, Compassion…).
- `agency_communion` — 447 terms, 2 categories (agency, communion). `[INFERENCE]` **Directly relevant to
  brand voice** — agency/communion is the canonical social-perception pair (≈ competence/warmth), i.e. another
  Clout-adjacent construct.
- `personal_values` — 1,068 terms, 14 categories (Openness, Self_Transcendence, Conservation,
  Self_Enhancement, security…) — Schwartz values. `[INFERENCE]` Brand-values signalling.
- `personality` — 532 terms, 9 categories (Extroversion, Introversion, Agreeable…).
- `regulatory_mode` — 68 terms, 2 categories (Locomotion, Assessment).
- `wwbp_*` (World Well-Being Project) — `wwbp_empathy_distress` 9,343 terms; `wwbp_affect_intensity` 2,208;
  `wwbp_prospection` 556 (FUTURE/PAST/PRESENT_OR_NOT); `wwbp_wellbeing` 5,216 across 10; `wwbp_age` 10,797;
  `wwbp_sex` 7,137. `[INFERENCE]` `wwbp_prospection` is a plausible open substitute for LIWC's
  focuspast/focuspresent/focusfuture triad. Licence unverified.
- `mpqa_arguing` — 217 terms, 17 categories (assessments, authority, causation, conditionals, contrast,
  difficulty…). `[INFERENCE]` **Argumentation structure — nothing in LIWC covers this**, and it is highly
  relevant to persuasive marketing copy. Same GPL question as §5.3.
- `emote` — 2,197 terms, 10 categories incl. valence, arousal, imagery, concreteness, meaning, familiarity.
- `whissell` (Dictionary of Affect in Language) — 8,748 terms, 3 categories (pleasantness, activation,
  imagery).
- `stopwords` — 12,741 terms, 5 categories (Currencies, DatesandNumbers, GenericLong, Geographic, Names).
- `adict` — 12,168 terms, **36 social categories** (ability_positive/negative, agency_positive/negative…),
  `[VERBATIM]` "General, socially-focused categories, automatically expanded from manual lists."
- `cost_benefit` (154 terms), `prosocial` (145), `gendered_wording` (82 terms: feminine/masculine),
  `securitization` (260), `humor` (4,997 weighted), `insults` (637), `offensive` (1,383), `banbuilder` (199),
  `nrc_color` (13,518 across 11 colours), `sentiwordnet` (24,123), `mwnop` (1,299), `emosenticnet` (13,175),
  `sd_8k` (173), `sd_imdb` (550), `nrc_yelp` (30,376), `allslang` (10,109), `lusi`/`lusi_netspeak`,
  `pornography`, `banned`, `google_banned`.

---

## 6. The four LIWC summary variables — EXACTLY what is public and what is not

This is the load-bearing section. I chased all four source papers and both LIWC manuals to primary sources.

### 6.1 The vendor's own statements — quoted from primary sources

**LIWC2015 Operator's Manual** (I downloaded it from
`https://s3-us-west-2.amazonaws.com/downloads.liwc.net/LIWC2015_OperatorManual.pdf`, 908 lines extracted).
This is the source of the sentence everyone cites second-hand. Verbatim, from the "new set of language
dimensions" section:

> `[VERBATIM]` "Four summary variables based on algorithms that the Pennebaker Lab has published over the
> last several years. References to the relevant papers are available in the Pennebaker, Boyd, Jordan,
> Blackburn, and Chung (2015) language manual. **Due to prior commercial agreements, the precise algorithms
> are not available.** Note that the four summary variables have been re-scaled so that they reflect a
> 100-point scale ranging from 0 to 100."

Also from the same manual:
> `[VERBATIM]` "Most LIWC2015 output variables are expressed as percentage of total words. There are six
> exceptions: word count (WC; raw word count), (WPS; mean words per sentence), and four summary variables:
> Analytic, Clout, Authentic, and Tone. Each of the summary variables are **standardized composites based on
> previously published research. The composites have been converted to percentiles based on large corpora of
> texts** described in the LIWC2015 Language Manual."

And a constraint that matters architecturally:
> `[VERBATIM]` "Tip: The following variables can only be turned on when using the LIWC2015 internal
> dictionary: Analytic, Clout, Authentic, Tone."

Directional definitions (verbatim, the only semantic spec the vendor publishes):
> `[VERBATIM]` "Analytical thinking -- a high number reflects formal, logical, and hierarchical thinking;
> lower numbers reflect more informal, personal, here-and-now, and narrative thinking."
> `[VERBATIM]` "Clout -- a high number suggests that the author is speaking from the perspective of high
> expertise and is confident; low Clout numbers suggest a more tentative, humble, even anxious style."
> `[VERBATIM]` "Authentic -- higher numbers are associated with a more honest, personal, and disclosing text;
> lower numbers suggest a more guarded, distanced form of discourse."
> `[VERBATIM]` "Emotional tone -- a high number is associated with a more positive, upbeat style; a low number
> reveals greater anxiety, sadness, or hostility. A number around 50 suggests either a lack of emotionality or
> different levels of ambivalence."

**LIWC2015 Language Manual** (downloaded from the same S3 bucket), Step 7:
> `[VERBATIM]` "A major change from earlier versions of LIWC is the inclusion of four new summary variables:
> analytical thinking (Pennebaker et al., 2014), clout (Kacewicz et al., 2012), authenticity (Newman et al.,
> 2003), and emotional tone (Cohn et al., 2004). Each summary variable was derived from previously published
> findings from our lab and **converted to percentiles based on standardized scores from large comparison
> samples. It must be emphasized that the summary variables are the only non-transparent dimensions in the
> LIWC2015 output.**"

**LIWC-22 Development Manual** (local corpus, `LIWC-22Manual-DevelopmentandPsychometrics.txt`), Step 7 at
**lines 305–311**:
> `[VERBATIM]` "Step 7. Addition of Summary Variables. In addition to standard LIWC dimensions based on
> percentage of total words, four summary variables were calculated: analytical thinking (Pennebaker et al.,
> 2014), clout (Kacewicz et al., 2014), authenticity (M. L. Newman et al., 2003), and emotional tone (Cohn et
> al., 2004). Each summary variable builds upon previously-published research from our lab; **measures are
> calculated, then converted to percentiles based on standardized scores from large comparison corpora. The
> summary variables are the only non-transparent dimensions in the LIWC-22 output.** The summary measures have
> been adjusted against new norms but are conceptually consistent with the scores calculated in LIWC2015."

**https://www.liwc.app/help/liwc** (current vendor help page):
> `[VERBATIM]` "Each of the summary measures are algorithms derived from various LIWC variables based on
> previous empirical research."
> `[VERBATIM]` "**Although the algorithms are proprietary, you can compute them by going to the research
> articles on which they are based.**"
> `[VERBATIM]` outputs are "standardized scores that have been converted to percentiles (based on the area
> under a normal curve)" and range "from 1 to 99".
> `[VERBATIM]` Analytic is "a factor-analytically derived dimension based on several categories of function
> words"; "Originally published as the Categorical-Dynamic Index, or CDI".
> `[VERBATIM]` Clout was "developed based on the results from a series of studies where people were
> interacting with one another".
> `[VERBATIM]` Authentic was "originally derived from a series of studies where people were induced to be
> honest or deceptive".
> `[VERBATIM]` "calculation of the 'Analytic Thinking' summary measure relies on LIWC-22's internal
> dictionaries" — so it is unavailable with a user-supplied custom dictionary.
> Missing-data behaviour, `[VERBATIM]`: "Summary Measures depend on the presence of a certain amount of
> information within a text to yield meaningful results." For very short input, "LIWC-22 considers this data as
> missing rather than providing an inaccurate score." (The **threshold word count is UNKNOWN** — not stated.)

**Independent third-party confirmation** — the local SLR (`2503.05992v2.txt`, **lines 234–236**):
> `[VERBATIM]` "The Summary Variables stand as the only non-transparent dimensions within the LIWC program, as
> the precise calculations leading to the values assigned to these categories remain unknown."

`[INFERENCE]` Note the internal tension in the vendor's own messaging: the Operator's Manual says the
algorithms "are not available", while the current help page says "you can compute them by going to the
research articles". Both are true in a specific sense — **the constructs are published, the productionised
composites (weights, norms, percentile tables) are not.** That distinction is the whole answer to the
question. See 6.3.

`[INFERENCE]` **Scale-range discrepancy, flagged:** the LIWC2015 Operator's Manual says the summary variables
were re-scaled to `[VERBATIM]` "a 100-point scale ranging from 0 to 100", while the current liwc.app help page
says they range `[VERBATIM]` "from 1 to 99". Both quotes are accurate to their sources. The difference is
probably a percentile-convention detail (percentiles of a normal curve cannot reach 0 or 100), but **which is
authoritative for LIWC-22 is UNKNOWN.** Do not hardcode either bound.

### 6.2 ANALYTIC — the formula IS public, verbatim, and I verified it runs

**Source: Pennebaker, Chung, Frazee, Lavergne & Beaver (2014), "When Small Words Foretell Academic Success:
The Case of College Admissions Essays", PLOS ONE 9(12): e0115844, DOI 10.1371/journal.pone.0115844.**
Gold open access, `[VERBATIM]` "Copyright: © 2014 Pennebaker et al… Creative Commons Attribution License".
I downloaded the publisher PDF and extracted it; quotations below are from my extraction, page 5 of 10.

**THE FORMULA, transcribed exactly as printed** (the PDF renders `=` as `5`; I have restored it and marked
the restoration):

> `[VERBATIM]` "In addition, a simpler unit-weighted CDI was created:
> **CDI[=]30 + article + preposition - personal pronoun - impersonal pronoun – auxiliary verb – conjunction –
> adverb – negation.**"

So, unambiguously:

```
CDI = 30 + article + preposition
         - personal_pronoun - impersonal_pronoun - auxiliary_verb
         - conjunction - adverb - negation
```
Eight LIWC categories, all **unit-weighted (weight = 1)**, plus a constant **30**. All terms are
**percentages of total words** (LIWC's native output scale).

Supporting facts, all `[VERBATIM]` from the same page:
- Why 30: "Note that the value 30 was added to the word percentages so that the resultant score was typically
  positive."
- Why unit-weighted at all: "The reason for the unit-weighted CDI score was to construct a simple,
  **transparent** algorithm that could be applied to other samples."
- The PCA version: "A principal components analysis on the eight dimensions yielded a single factor that
  accounted for **35.1% of the variance**… two had positive loadings (articles, prepositions) and the
  remainder had negative loadings (personal pronouns, impersonal pronouns, auxiliary verbs, conjunctions,
  adverbs, and negations). For each person, a single standardized factor score was computed using the factor
  loadings."
- **Equivalence of the two versions:** "The factor analytically derived component score from the single factor
  was highly correlated with the simpler additive model, **r(25,973)[=].98**, allowing us to simply add the
  percentage of articles and prepositions and subtract the remaining six function word categories."
- Reliability: "The unstandardized Cronbach's alpha of the 8-item index was **.71**."
- Coverage: "The eight function word categories represented a total of approximately **370 words** and
  accounted for **57.1% (SD[=]3.58%)** of all words used in the essays".
- Preprocessing in that study: LIWC was run per essay and "These averaged values across the two essays per
  participant were used for further analyses."
- The paper also prints the full 8×8 inter-category Pearson correlation matrix (Table 2, N=25,973 df), which
  is enough to **re-derive the PCA loadings independently** if the factor-score version is ever wanted.
  `[INFERENCE]` This is a genuinely useful, under-appreciated fact: the published correlation matrix means the
  factor-analytic variant is reconstructible from public data, not just the unit-weighted one.

**What is public:** the complete unit-weighted formula, the sign of every term, the constant, the reliability,
and the correlation matrix needed to rebuild the weighted variant.
**What is NOT public:** (a) the mapping from raw CDI to the 1–99 percentile scale, i.e. the reference-corpus
mean and SD LIWC uses; (b) whatever adjustments LIWC-22 made "against new norms"; (c) the exact membership of
LIWC's own eight category word lists (that is the proprietary `.dic`).

**I VERIFIED THE FORMULA IS COMPUTABLE FROM OPEN RESOURCES.** Using the GPL `adicat_function.dic` from
§6.4 (759 entries, 12 categories, independently authored) I implemented the CDI and ran it:

| text | n tokens | CDI | category percentages |
|---|---|---|---|
| formal/NYT-like: "The committee released a report on the effects of the new regulation, which the agency published in the register of the department of commerce." | 24 | **80.00** | article 29.2, prep 20.8, interrog 4.2 |
| conversational: "I mean I just think you know I would have done it but I really did not want to and so I just did not do anything about it." | 29 | **−45.86** | adverb 20.7, auxverb 17.2, conj 6.9, ipron 10.3, negate 6.9, ppron 20.7, prep 6.9 |

`[COMPUTED]` The direction and magnitude match the published construct exactly (formal writing high,
narrative/conversational low) and bracket the LIWC-22 manual's own reference values — NYT Analytic 87.62,
conversations 11.03 (Table 3, line 655). **Analytic is reproducible in an open stack.** The raw CDI needs its
own percentile normalisation against a corpus you choose; it will not equal LIWC's number, but it measures the
same construct on a defensible scale.

### 6.3 CLOUT, AUTHENTIC, TONE — what the papers actually disclose

I obtained all three source papers. The answer is different for each, and it matters.

#### CLOUT — Kacewicz, Pennebaker, Davis, Jeon & Graesser
- Citation confirmed via Crossref: *Journal of Language and Social Psychology*, **2014, vol. 33, pp. 125–143,
  DOI 10.1177/0261927x13502654** (OpenAlex records the year as 2013 — it is a 2013-online / 2014-print
  article; LIWC's own manuals cite it inconsistently as "2012" in the LIWC2015 Language Manual and "2014" in
  the LIWC-22 manual).
- **Open access status: CLOSED.** OpenAlex: `{'is_oa': False, 'oa_status': 'closed', 'oa_url': None,
  'any_repository_has_fulltext': False}`. The Sage page returned only a cookie/access wall. I probed four
  candidate mirror URLs; none served the PDF.
- **I COULD NOT VERIFY WHETHER THIS PAPER PUBLISHES A CLOUT FORMULA.** I did not read the paper. Anyone
  claiming to know the Clout formula from this citation without institutional access is guessing.
- What IS on the record about Clout's *composition*, from the vendor: `[VERBATIM]` "developed based on the
  results from a series of studies where people were interacting with one another", and the construct is about
  status/confidence. The paper's title — "Pronoun Use Reflects Standings in Social Hierarchies" — establishes
  that the input variables are **pronouns**.
- `[INFERENCE]` The widely-repeated folk formula (roughly: more `we`+`you`, fewer `i`, more `social`) is
  consistent with the title and the vendor description, but **I found no published source stating weights.**
  It should be treated as a reconstruction, not a formula.

#### AUTHENTIC — Newman, Pennebaker, Berry & Richards (2003)
- "Lying Words: Predicting Deception from Linguistic Styles", *Personality and Social Psychology Bulletin*,
  DOI 10.1177/0146167203029005010. OpenAlex says **closed**, but I located a full-text copy and read it
  (`communicationcache.com/uploads/1/0/8/8/10887248/lying_words-_predicting_deception_from_linguistic_styles.pdf`).
- **THIS PAPER DOES PUBLISH COEFFICIENTS.** Table 3 gives logistic-regression betas. The row labelled
  "General prediction equation: All 5 studies combined" (accuracy 59/62/61, adjusted R² = 8) is, verbatim:

  | LIWC Category | coefficient |
  |---|---|
  | First-person pronouns | **.260** |
  | Third-person pronouns | **.250** |
  | Negative emotion | **−.217** |
  | Exclusive words | **.419** |
  | Motion verbs | **−.259** |

- Sign convention, `[VERBATIM]` from the Table 3 note: "**Coefficients in the negative direction mean that
  liars used the category at a higher rate.** All coefficients are significant at p < .05 or better."
  So the equation predicts *truthfulness*; higher = more honest.
- Input scaling, `[VERBATIM]`: "LIWC categories were standardized within study by converting the percentages
  to **z scores**." — **not** raw percentages. This is a crucial difference from the CDI.
- The paper shows the equation form explicitly in footnote 3, `[VERBATIM]`: "Study 1 was predicted with the
  following equation: (z score for negative emotion words * –.268) + (z score for sense words * .270) + (z
  score for exclusive words * .452) + (z score for motion verbs * –.310)."
  `[INFERENCE]` Applying that template to the general-equation row yields the reconstructible expression:
  ```
  Authenticity_raw = .260*z(first-person pronouns) + .250*z(third-person pronouns)
                   - .217*z(negative emotion)     + .419*z(exclusive words)
                   - .259*z(motion verbs)
  ```
  This is a **derivation from published coefficients plus the paper's own stated equation form** — mark it as
  such, not as "the LIWC formula".
- Performance, `[VERBATIM]`: "the general equation explained 8% of the variance and correctly classified 59%
  of liars and 62% of truth-tellers, χ²(6, N = 568) = 49.82, p < .001, for an overall accuracy rate of 61%."
  Cross-situation reliability, `[VERBATIM]`: "The overall alpha was .93".
- Category-level effect sizes (Table 4, mean weighted Cohen's d across 5 studies), `[VERBATIM]`:
  First person .36 (reliability .43); Third person .16 (.28); Negative emotion −.15 (.36); Exclusive words
  .54 (.55); Motion verbs −.20 (.40).
- **Honest caveats the paper itself states**, `[VERBATIM]`: "the markers were more consistent among the
  abortion studies, and the general equation explained a notably smaller percentage of the variance in the
  nonabortion studies." Per-study accuracy ranged from 48% (Study 5, adjusted R² = 0) to 67% (Study 3).
- **CRITICAL TERMINOLOGY TRAP:** two of the five predictors — **"Exclusive words"** (`but, except, without`)
  and **"Inclusive"** — **were REMOVED from LIWC in 2015.** The LIWC2015 Language Manual lists among removed
  categories, `[VERBATIM]`: "Inhibition words / Inclusives / Exclusives". Modern LIWC has `differ`
  (differentiation) as the nearest successor. So the 2003 formula **cannot be applied to LIWC-22 output
  verbatim** — the largest-coefficient term (.419) refers to a category that no longer exists.
  `[INFERENCE]` This is probably a large part of why LIWC's Authentic is "adjusted against new norms" and why
  the productionised version cannot be recovered from the paper.

#### TONE — Cohn, Mehl & Pennebaker (2004)
- "Linguistic Markers of Psychological Change Surrounding September 11, 2001", *Psychological Science* 15(10),
  DOI 10.1111/j.0956-7976.2004.00741.x. OpenAlex says **closed**; I located and read a copy
  (`pdodds.w3.uvm.edu/files/papers/others/2004/cohn2004a.pdf`).
- **The paper's construct is "emotional positivity", and its definition is a plain difference**, `[VERBATIM]`:
  "The emotional-positivity index was calculated as **the difference between the LIWC scores for positive
  emotion words (e.g., happy, good, nice) and negative emotion words (e.g., kill, ugly, guilty)**. Across time
  periods, these scores were virtually mirror images. Higher scores indicate greater overall emotional
  positivity."
- Restated in the Figure 1 caption, `[VERBATIM]`: "Emotional positivity was calculated as the difference
  between scores for positive and negative emotion words."
- So: `emotional_positivity = posemo − negemo` (both as percentage of total words). **No weights, no
  constant.** That is the entire published formula.
- Scaling used in that study, `[VERBATIM]`: "Participants' scores were expressed as **changes from baseline
  standardized within preoccupation group**" — i.e. the paper reports deviations from a per-person baseline in
  SD units, not an absolute 1–99 score.
- Same paper also documents a related composite worth noting, `[VERBATIM]`: "The psychological-distancing index
  is a **factor-analytically derived composite variable based on the LIWC scores for articles and words of
  more than six letters and inverse scores for first-person singular pronouns, words indicating discrepancy
  from reality (e.g., would, should, could), and present-tense verbs.**" With the interpretation, `[VERBATIM]`:
  "Low-scoring samples can be described as using personal, experiential language with a focus in the here and
  now. High-scoring samples can be characterized as having an abstract, impersonal, and rational tone."
  `[INFERENCE]` This is an **Analytic-adjacent composite from a different paper**, and it is fully specified
  (5 components, signs given, though weights are "factor-analytically derived" and not printed). It is another
  reconstructible option, and it uses `BigWords`/six-letter words which is trivially computable without any
  dictionary at all.
- Also worth recording for calibration: `[VERBATIM]` "LIWC checks each word of a document against an internal
  dictionary of more than 2,300 words and word stems" — the 2001-era dictionary size.
- **What is NOT public:** how `posemo − negemo` becomes a 1–99 percentile, and how LIWC-22's newer
  `tone_pos`/`tone_neg` (1,020 and 1,530 entries respectively per the LIWC-22 manual, line 484–485) differ in
  effect from the 2004 posemo/negemo.

### 6.3.1 Summary: what IS and IS NOT publicly documented about the four formulas

| Variable | Construct published? | Component variables published? | Signs published? | **Numeric weights published?** | Normalisation to 1–99 published? |
|---|---|---|---|---|---|
| **Analytic** | Yes | **Yes — all 8** | **Yes** | **YES — all unit (1.0) + constant 30** | **No** |
| **Clout** | Yes (status/confidence, pronoun-based) | **Not verified by me** — paper is paywalled | Not verified | **NO / UNVERIFIED** | No |
| **Authentic** | Yes | **Yes — 5** | **Yes** | **YES — .260/.250/−.217/.419/−.259 (logistic betas, z-scored inputs)** | No |
| **Tone** | Yes | **Yes — 2** | **Yes** | **YES — trivially: +1 posemo, −1 negemo** | No |

`[INFERENCE]` The headline finding for the tool design: **three of the four summary variables have published,
citable, reimplementable formulas. Clout is the one genuine gap, and its gap is a paywall, not a secret.**
For all four, the *percentile normalisation against LIWC's proprietary reference corpora is unavailable* — so
an open reimplementation can reproduce the **constructs and the rank-ordering**, but never the **absolute
LIWC-comparable numbers**. Any open implementation must therefore (a) publish its own norming corpus, and
(b) never call its outputs "Analytic"/"Clout"/"Authentic"/"Tone" in a way implying LIWC equivalence. Naming
them after the underlying constructs (e.g. "categorical–dynamic index", "emotional positivity") is both more
honest and legally safer.

### 6.4 Open reimplementations found on GitHub

I searched GitHub code and repositories extensively. Findings:

**(a) `BowTiedSwan/liwc-toolkit`** — https://github.com/BowTiedSwan/liwc-toolkit
- Created 2026-07-22, updated 2026-07-22. **0 stars.** TypeScript monorepo. Description `[VERBATIM]`: "Open
  LIWC-style Linguistic Inquiry and Word Count engine… Original 15k-entry English lexicon generated from
  WordNet, LIWC2015-inspired taxonomy, analytic/clout/authentic/tone summary variables. No proprietary LIWC
  content".
- **This is the only project I found that attempts all four summary variables.** Its own header comment is
  admirably candid — `[VERBATIM]` from `packages/core/src/summary.ts`:
  > "IMPORTANT: the exact LIWC2015 algorithms for these four variables are proprietary ("Due to prior
  > commercial agreements, the precise algorithms are not available" — LIWC2015 Operator's Manual). The
  > implementations below are **ORIGINAL approximations** built from the linguistic components documented in
  > the source papers; **they are NOT validated reproductions of LIWC output**"
- Its actual implementation (verbatim from the file):
  ```ts
  const analyticRaw = get('article') + get('prep')
    - (get('pronoun') + get('auxverb') + get('adverb') + get('conj') + get('negate'));
  const analytic = round2(logistic(0.12 * analyticRaw));
  const cloutRaw = get('we') + get('you') + 0.5 * get('shehe') - get('i');
  const clout = round2(logistic(0.25 * cloutRaw));
  const authenticRaw = 0.7 * get('i') + get('differ') + get('discrep') - get('negemo') - get('motion');
  const authentic = round2(logistic(0.3 * (authenticRaw - 1)));
  const toneRaw = get('posemo') - get('negemo');
  const tone = round2(logistic(0.6 * (toneRaw + 0.5)));
  ```
- `[INFERENCE]` Assessment: **the coefficients (0.12, 0.25, 0.5, 0.7, 0.3, 0.6, and the offsets) are invented
  — they appear in no published source.** The logistic squashing is also invented. Note its `analyticRaw`
  differs from the published CDI: it uses `pronoun` (all pronouns) instead of `ppron + ipron` separately, and
  drops the +30 constant. Its `authenticRaw` uses `differ`+`discrep` as stand-ins for the retired "exclusive"
  category, with made-up weights, and ignores third-person pronouns which the 2003 paper includes. **Do not
  copy these formulas.** The repo's honesty is its main value; treat it as prior art demonstrating the problem,
  not as a solution. Zero stars, one day old, no validation reported.

**(b) `aaddrick/written-voice-replication` and `lawrence3699/agent-skills-corpus`** — contain a Claude skill
with even cruder approximations, verbatim:
```python
analytic_raw = articles_pct + prepositions_pct + cog
clout_raw = we_pron_pct + social - i_pron_pct
authenticity_raw = i_pron_pct + neg_emo - articles_pct
```
`[INFERENCE]` `authenticity_raw` here has **the wrong sign on negative emotion** — Newman et al. found liars
used *more* negative emotion (coefficient −.217 predicting truth), so adding `neg_emo` to authenticity inverts
the published finding. This is a concrete example of the folk-formula degradation problem.

**(c) `Jihyeonbae/UNGDC` / `liwc_predicts_regime`** — an accurate prose description, no formulas. `[VERBATIM]`:
"There are four summary variables; Analytical, Clout, Authenticity, and Emotional Tone. Each are constructed
based on LIWC features as well as other psychological literature [@boyd2015; @cohn2004; @kacewicz2014;
@newman2003]. These summary variables range from 1 to 99, after standardization."
`[INFERENCE]` Useful because it independently confirms the 1–99 range and the four-paper provenance.

**(d) `miserman/lingmatch`** (R, CRAN) — **the most substantial find in this whole survey.**
- **Licence: `GPL (>= 2)`** (confirmed from CRAN metadata). Version **1.0.7**, published **2024-05-03**;
  development 1.0.8. Author Micah Iserman. 11 stars but actively maintained (`updated_at` 2025-10-06).
- CRAN Description, `[VERBATIM]`: "Measure similarity between texts. Offers a variety of processing tools and
  similarity metrics… Implements forms of Language Style Matching (Ireland & Pennebaker, 2010) and Latent
  Semantic Analysis (Landauer & Dumais, 1997)."
- **It ships its own function-word dictionary**, `lma_dict()`. Documentation, `[VERBATIM]`: "Returns a list of
  function words based on the Linguistic Inquiry and Word Count 2015 dictionary **(in terms of category names
  -- words were selected independently)**."
- **THIS IS THE KEY SENTENCE IN THIS ENTIRE DOCUMENT.** The category taxonomy is LIWC-2015's; the word lists
  are original work. `[INFERENCE]` That means it is a **clean-room function-word dictionary** — LIWC-compatible
  category names, no LIWC content, GPL licence. It is precisely what an Analytic/CDI reimplementation needs.
- Categories (12), `[VERBATIM]`: "ppron, ipron, article, adverb, conj, prep, auxverb, negate, quant, interrog,
  number, interjection", plus a 13th non-word `special` option for regex handling of ellipses/emoji/etc.
- LSM support, `[VERBATIM]`: "`lma_dict(1:7)`… the standard 7 category lsm categories" = ppron, ipron, article,
  adverb, conj, prep, auxverb.
- `[COMPUTED]` I read `R/lma_dict.R` in full and separately downloaded the `.dic` packaging
  (`adicat_function.dic` from the project's OSF repository): **12 categories, 759 entries** (668 exact-match,
  91 wildcard-prefixed). lingmatch's own catalogue confirms: `[VERBATIM]` `adicat_function`, "759" terms, "12"
  categories, note "**Same as lingmatch's internal dictionary.**"
- **The 8 categories the CDI needs — article, prep, ppron, ipron, auxverb, conj, adverb, negate — are ALL
  present.** I used exactly this file to compute the working CDI in §6.2.
- It also reads LIWC's own format if the user has one: `read.dic()` handles `[VERBATIM]` "LIWC's `.dic`
  format", so it doubles as the BYO-dictionary path.
- **Companion dictionary repository at https://osf.io/y6g5b** — I enumerated it via the OSF API: **38 files**,
  and its `dict_info.csv` catalogues **59 dictionaries** with structured metadata (terms, ncategories,
  weighted, term_type, categories, constructor, subject). This is a curated, machine-readable index of
  essentially the entire open-lexicon landscape, in a uniform `.dic`/`.csv` format. `[INFERENCE]` Enormously
  useful as an *index*; **but the per-dictionary licences are NOT recorded in `dict_info.csv`** (I checked all
  14 columns: `short, name, description, note, constructor, subject, terms, term_type, weighted,
  regex_characters, categories, ncategories, original_max, osf` — **no licence column**). So the repository
  aggregates data whose upstream licences differ wildly, including at least one (`inquirer.dic`) whose upstream
  author explicitly asks for no third-party distribution, and several NRC files that are non-commercial-only.
  **Do not treat this repository as a licence-cleared bundle.** Use it to find things, then clear each one
  upstream individually.

**(e) Parsers with no dictionary** — `psyLex`, `liwc-analysis`, `py_liwc`, `COVFEFE`, `clips/hades`,
`tasukuigarashi/j-liwc2015` (Japanese LIWC2015, 13 stars). None reimplement the summary variables.

**(f) What I searched for and did NOT find:** a GitHub search for repositories matching "LIWC summary
variables analytic clout authentic tone" returned exactly **1** result (BowTiedSwan). Searches for "LIWC open
source alternative dictionary reimplementation", "psycholinguistic text analysis lexicon open license
LIWC-style categories stars:>10", and "empath lexicon LIWC alternative categories text analysis stars:>20"
returned **0** results each. A code search for the literal string "Due to prior commercial agreements"
returned exactly 1 hit (BowTiedSwan's comment). `[INFERENCE]` **There is no mature, validated, openly-licensed
reimplementation of the LIWC summary variables in existence.** This is a real gap, and it means the tool would
be building something genuinely new rather than adopting something proven — plan validation effort accordingly.

---

## 7. Embedding / LLM alternatives to dictionary counting

### 7.1 The strongest evidence for LLMs: Rathje et al. 2024 (PNAS)

**Rathje, Mirea, Sucholutsky, Marjieh, Robertson & Van Bavel (2024), "GPT is an effective tool for
multilingual psychological text analysis", PNAS 121(34): e2308950121, DOI 10.1073/pnas.2308950121.**
`[VERBATIM]` "This open access article is distributed under Creative Commons Attribution License 4.0 (CC BY)."
I read the full text via EuropePMC (PMC11348013).

**Scale of the comparison**, `[VERBATIM]` abstract: "Across 15 datasets (n = 47,925 manually annotated tweets
and news headlines), we tested whether different versions of GPT (3.5 Turbo, 4, and 4 Turbo) can accurately
detect psychological constructs (sentiment, discrete emotions, offensiveness, and moral foundations) across 12
languages."

**THE HEADLINE NUMBER**, `[VERBATIM]`: "We found that **GPT (r = 0.59 to 0.77) performed much better than
English-language dictionary analysis (r = 0.20 to 0.30)** at detecting psychological constructs as judged by
manual annotators."

Detail, `[VERBATIM]`: "We found very high correlations (r = 0.56 to 0.74) between GPT-3.5 Turbo and human
ratings, and even higher correlations for GPT-4 (r = 0.66 to 0.75) and GPT-4 Turbo (r = 0.59 to 0.77)."

**Which dictionaries were beaten** — this is essential context, `[VERBATIM]`: "we compared GPT's performance to
the performance of two popular dictionary methods used in the study the dataset was taken from: **the LIWC
method of measuring sentiment**, and the [NRC] method of measuring discrete emotions." Methods section:
`[VERBATIM]` "Dictionary sentiment analysis was conducted using **LIWC 2015**"; "For the discrete emotion
analysis, we used the **NRC dictionaries** for Anger, Fear, Joy, and Sadness." Also `[VERBATIM]` "Dictionary
analysis was only used for dataset 7." — **the dictionary comparison rests on ONE of the fifteen datasets
(213 manually annotated headlines).**

**GPT-vs-dictionary agreement was weak**, `[VERBATIM]`: "We found positive correlations ranging between
dictionary methods and GPT output… while GPT output and dictionary method output were correlated, the
correlations were not particularly strong."

**Reproducibility findings** (directly relevant to a shipped product), `[VERBATIM]`:
- "Even when the temperature is set to 0 (which provides GPT's most deterministic output), **GPT is not
  completely deterministic**, and the responses of the same GPT model can vary. **This could cause
  reproducibility issues** when using GPT for psychological text analysis."
- Measured test–retest, 1 day apart: "**We found that the weighted Cohen's kappa values ranged between 0.93
  for Tsonga to 0.99 in Swahili, Hausa, Yoruba, and Kinyarwanda.**"
- The important caveat: "**Note that our runs were only 1-d apart; other work has reported lower reliability
  if GPT runs are several months apart.** This is potentially an issue for doing reproducible analysis;
  however, the output of human annotators, like GPT, is also not reproducible and usually has far lower
  test–retest reliability."
- Model drift is acknowledged: "One potential limitation of using GPT is that it continues to evolve over time
  and may provide very different estimates from one version [to another]". Cross-version correlations:
  `[VERBATIM]` "very high correlations between GPT-3.5 Turbo and GPT-4 (between r = 0.67 and r = 0.79), as well
  as high correlations between GPT-4 and GPT-4 Turbo (between r = 0.76 and r = 0.86), indicating that different
  versions of GPT provide very similar (albeit **not exact**) output".
- Prompt-language invariance: `[VERBATIM]` "the weighted Cohen's kappa value between the English-prompted and
  the Indonesian-prompted runs was 0.95".

**THE PAPER'S OWN ARGUMENT FOR WHY DICTIONARIES REMAIN DEFENSIBLE** — quoted at length because it is the
single best citation for this design decision:
> `[VERBATIM]` "While we make the case that GPT (and other prompt-based large language models) might be better
> than several other text analysis tools due to its ease of use and high accuracy, **there are several cases
> when researchers may want to consider existing methods. While we show that GPT surpasses the accuracy of
> dictionary methods at detecting manually annotated sentiment, researchers may still wish to use dictionary
> methods because the results are more interpretable or build on existing research. GPT is a "black box," and
> it is difficult to know why it is producing the responses it provides. Thus, while GPT is good at predicting
> manually annotated sentiment with high accuracy, other more interpretable methods may also be useful for
> understanding psychological processes.**"

And a construct-validity point that reframes the whole r=0.20-to-0.30 result:
> `[VERBATIM]` "some of these dictionary methods, such as LIWC, **were not necessarily designed to detect
> manually annotated sentiment. For instance, LIWC has been validated to be a measure that correlates with
> people's behaviors or self-reports.**"

`[INFERENCE]` **This is the crux.** The r=0.20–0.30 figure is *not* evidence that dictionaries are bad at what
they were built for. It is evidence they are bad at a task they were not built for (predicting a human
annotator's sentiment label on a headline). For brand voice, the target is not "what would an annotator label
this" — it is "how does this brand's stylistic profile differ, measurably and reproducibly, from that brand's",
which is a *relative, aggregate, style* question. That is dictionaries' home turf, not GPT's.

**Cost**, `[VERBATIM]`: "the GPT API costs money to use, with GPT-4 being the most expensive. These price
concerns might be especially pronounced for researchers in non-WEIRD contexts. However, this price of the GPT
API is still much lower than other research costs—such as the cost of hiring human annotators… GPT's API costs
have reduced with successive model updates". **No dollar figures are given in the paper** — cost per token:
**UNKNOWN from this source.** Also flagged, `[VERBATIM]`: "researchers with fewer resources may still want to
consider the many modern LLMs that are free or open-source (such as… LLaMA), which often approach the accuracy
of GPT at many tasks."

**Privacy**, `[VERBATIM]`: "GPT uses text it receives for further training, raising important ethical
considerations when using GPT to analyze private or sensitive data." `[INFERENCE]` For a brand-voice tool this
is material — client marketing copy is often pre-release/embargoed material.

**Where GPT was NOT better**, `[VERBATIM]`: "while GPT works well without any fine-tuning (zero-shot), in most
cases **it did not surpass the accuracy of fine-tuned LLMs**"; and it "struggled with… more complex constructs
(e.g., the moral foundation of purity)". Few-shot prompting was unreliable: `[VERBATIM]` "finding this
sometimes did increase, but other times decreased performance."

### 7.2 The open-vocabulary embedding tradition: Schwartz et al. 2013

**Schwartz, Eichstaedt, Kern, Dziurzynski, Ramones, Agrawal, Shah, Kosinski, Stillwell, Seligman & Ungar
(2013), "Personality, Gender, and Age in the Language of Social Media: The Open-Vocabulary Approach",
PLOS ONE 8(9): e73791.** Gold OA, 1,739 citations. PDF downloaded and extracted.

- The framing, `[VERBATIM]`: "We call approaches like ours, which do not rely on a priori word or category
  judgments, **open-vocabulary analyses**." Contrasted with `[VERBATIM]` "closed-vocabulary word-category
  analyses" / "a priori fixed [categories]".
- Design, `[VERBATIM]`: "we compare a closed vocabulary analysis (relying on a priori word category human
  judgments) and an open vocabulary analysis (not relying on a priori word category judgments)."
- The concrete argument for open vocabulary, `[VERBATIM]`: "Yarkoni investigated LIWC categories along with
  single words in [blogs, finding] single word results which would not have been caught with LIWC, such as
  '**hug**' correlating positively with agreeableness (**there is no physical affection category in LIWC**)".
- Scale advantage noted, `[VERBATIM]`: "For example, they find only 13 significant word correlations for
  [personality in the smaller study]" — i.e. open-vocabulary methods need large N to produce stable findings.
- LIWC size at the time, `[VERBATIM]`: "version of LIWC includes 64 different categories of language".
- `[VERBATIM]` "open-vocabulary analyses can yield additional insights (correlations between person[ality and
  language]) [beyond] traditional a priori word-category approaches."

`[INFERENCE]` The honest reading: open-vocabulary methods **discover** dimensions a fixed dictionary misses,
which is a genuine and important capability. But what they produce is a per-corpus, per-outcome-variable
correlate list — it is **not a stable measurement instrument.** You cannot ship "the hug feature" as a brand
metric; it exists only relative to the outcome you regressed against and the corpus you fit on. For a product
that must give the same answer next quarter on a new brand, that is disqualifying as the primary layer,
though excellent as an exploratory/discovery layer.

**Tooling:** `DLATK: Differential Language Analysis ToolKit` (Schwartz et al., EMNLP 2017 system demo,
https://aclanthology.org/D17-2010.pdf) is the reference open-vocabulary implementation. PDF downloaded.
`[INFERENCE]` Worth noting as the mature tool in this tradition; I did not audit its licence.

### 7.3 What the local SLR says about interpretability (independent corroboration)

`2503.05992v2.txt` §6.3 "LIWC and Large Language Models", **lines 1568–1583**, `[VERBATIM]`:
> "With the rise of Large Language Models (LLM), researchers and practitioners are increasingly leveraging
> advanced machine learning-based methods to analyze text. However, **unlike LIWC, LLMs operate as black-box
> models, making their decision-making processes difficult to interpret.** While LLMs excel in generating
> human-like text and handling various NLP tasks, they **often lack transparency** when it comes to
> understanding how specific psychological or emotional dimensions in text are being analyzed. In contrast,
> LIWC offers a well-established, **interpretable** framework for extracting psycholinguistic insights, using
> predefined categories backed by years of validation in psychological research. This allows for **clear,
> consistent analysis** of psychological aspects in text, providing insights that are more directly
> interpretable and reliable for examining human factors."

And its recommended architecture, `[VERBATIM]`: "one promising approach involves **integrating** LIWC to
enhance their ability to analyze text… LIWC categories have already been utilized as input in various machine
learning models… **this hybrid approach offers a promising direction**."

Also from the same SLR, on dictionary limitations (RQ5), `[VERBATIM]`: concerns divide into "(1) inherent
limitations of LIWC as a lexicon-based tool, e.g., limited language [coverage]" and domain-vocabulary gaps —
`[VERBATIM]` "there is room for improving its SE-specific vocabulary." `[INFERENCE]` The direct analogue for
this project is that **no general dictionary has marketing-specific vocabulary**, which is an argument for a
custom brand/marketing category layer, not for abandoning dictionaries.

### 7.4 What embeddings/LLMs buy, and what they cost — synthesis

**What they buy** (evidence-backed):
1. Much higher agreement with human annotators on labelling tasks — r 0.59–0.77 vs 0.20–0.30 (Rathje, on 1
   dataset of 213 headlines).
2. Zero-shot multilingual coverage without translating a dictionary — Rathje: 12 languages, and
   `[VERBATIM]` dictionary "translation process is costly and time-intensive".
3. Discovery of constructs absent from any fixed taxonomy (Schwartz's "hug"/agreeableness).
4. Handling of negation, sarcasm, and context that word counting cannot reach.
5. No lexicon licensing problem at all for an open-weights model.

**What they cost:**
1. **Interpretability.** `[VERBATIM]` "GPT is a 'black box,' and it is difficult to know why it is producing
   the responses it provides." For a tool whose output is advice to a copywriter, "your Analytic score is low
   because you use 2.1% articles vs the category norm of 6.8%" is actionable; "the model rates your tone 4/10"
   is not.
2. **Reproducibility.** Non-determinism at temperature 0 (Rathje, verbatim); kappa 0.93–0.99 at 1 day but
   `[VERBATIM]` "lower reliability if GPT runs are several months apart"; and cross-version drift (r 0.67–0.86
   between GPT versions). `[INFERENCE]` A brand-voice tool's core promise is *longitudinal comparability* —
   "has our voice drifted since Q1?" A measuring instrument that itself drifts cannot answer that question.
   This is the single strongest argument for the dictionary layer.
3. **Cost and dependency.** Per-call API cost (figures UNKNOWN from sources opened), rate limits, vendor
   availability, and an external dependency on a provider's model lifecycle.
4. **Privacy.** `[VERBATIM]` "GPT uses text it receives for further training" — unacceptable for embargoed
   client copy without an enterprise no-training agreement.
5. **No absolute norms.** Dictionaries come with published population norms (the LIWC-22 manual's Table 3 is
   exactly this). An LLM score has no reference distribution unless you build one — and rebuilding it is
   invalidated by every model update.

**Why a dictionary approach is still defensible — the argument I would put in the design doc:**
`[INFERENCE]`
- **Construct match.** Brand voice is a *stylistic, aggregate, relative* property. Function-word rates are
  the most reproducible, least topic-confounded signal available, and the CDI/LSM literature is built on
  exactly this. Rathje's own caveat concedes that LIWC "was not necessarily designed to detect manually
  annotated sentiment" — so its poor showing on that benchmark is close to irrelevant here.
- **Determinism.** A dictionary count is a pure function of (text, lexicon version). Byte-identical inputs
  give byte-identical outputs, forever. That makes diffs, regression tests, audit trails, and
  quarter-over-quarter comparison trivially valid.
- **Explainability by construction.** Every score decomposes to the exact matched tokens. A copywriter can be
  shown the words.
- **Zero marginal cost, offline, private.** No API, no data egress.
- **Norms exist.** Published reference distributions (LIWC-22 manual Table 3; Brysbaert norms; SUBTLEX) let
  you say "unusual" rather than just "different".
- **The two are complementary, not rival.** The SLR's own recommendation is hybrid: `[VERBATIM]` "integrating
  LIWC to enhance their ability to analyze text". `[INFERENCE]` The defensible architecture is a
  **deterministic dictionary core for the measured metrics, with an optional LLM layer confined to
  interpretation, summarisation, and rewrite suggestions — never to producing the numbers.** That keeps the
  numbers reproducible and auditable while still getting LLM fluency where it adds value.

---

## 8. COMPARISON TABLE

Licence colour key: **GREEN** = permissive, commercially usable and redistributable. **AMBER** = usable but
with a real constraint (copyleft / ShareAlike / unstated-but-conventionally-free). **RED** = commercial use
requires a separate paid licence, or no grant exists.

| Resource | Measures | Licence | Colour | Size (verified where marked ✓) | Format | Last release / status | Maps to LIWC? |
|---|---|---|---|---|---|---|---|
| **LIWC-22** (baseline) | 118 vars, 4 summary | Proprietary; academic non-commercial or Receptiviti commercial | RED | ~12,000 dict words (SLR) | `.dic` (encrypted) | 2022, active commercial | — (is LIWC) |
| `liwc` (chbrown) | parser only | MIT | GREEN | 5 kB, no data | Python | v0.5.0 Dec 2019; commit Jul 2020 | BYO `.dic` |
| `liwc-text-analysis` | parser only | **UNVERIFIED** (no PyPI licence) | AMBER | 5.7 kB, no data | Python | v1.0.2 Sep 2019; abandoned | BYO `.dic` |
| **Empath** | 194 topical/emotional cats | **MIT** | **GREEN** | ✓194 cats / 7,642 terms | `.tsv` | v0.9 Jun 2016; **unmaintained ~10y; backend DEAD** | r≈0.90 on **12 content cats only**; no function words |
| **VADER** | sentiment valence + rules | **MIT** | **GREEN** | ✓7,520 entries, −3.9…3.4 | `.txt` + Python | no tagged releases; repo active | Tone (valence) only |
| **AFINN** | sentiment valence | **Apache-2.0** | **GREEN** | ✓3,382 (en-165) | `.txt` | releases empty; UNKNOWN | Tone (valence) only |
| **Bing Liu opinion lexicon** | pos/neg | CC BY 4.0 (per NLTK) | **GREEN** | 6,789 (lingmatch) | word lists | 2011 | tone_pos/tone_neg |
| **lingmatch `lma_dict` / `adicat_function`** | **12 function-word cats** | **GPL (>=2)** | AMBER | ✓12 cats / 759 entries | R + `.dic` | v1.0.7 May 2024; **active** | **ALL 8 CDI inputs; LIWC-2015 names, independent words** |
| **SentiWordNet 3.0** | pos/neg/objectivity per synset | CC BY-SA 4.0 | AMBER | ✓117,660 synsets (29,095 non-zero) | `.txt` | Jun 2010; static | tone_pos/neg + objectivity; needs WSD |
| **MPQA subjectivity** | strong/weak subj + polarity | **GPL** | AMBER | ✓8,221 (5,569 strong / 2,652 weak) | `.tff` | 2005; **host dead** | no LIWC equivalent (subjectivity) |
| **Warriner VAD** | valence/arousal/dominance, 9-pt | **UNSTATED** (bronze OA) | AMBER | 13,915 lemmas | supp. `.csv` | 2013 | **dominance ≈ best open Clout proxy** |
| **Brysbaert concreteness** | concreteness, 1–5 | **UNSTATED** (bronze OA) | AMBER | ✓37,058 words + 2,896 MWEs | supp. `.csv` | 2014; crr.ugent.be links dead | **no LIWC equivalent** (better than BigWords) |
| **Kuperman AoA** | age of acquisition, years | **UNSTATED** (bronze OA) | AMBER | 30,121 content words (+erratum) | supp. `.csv` | 2012 (erratum 2013) | **no LIWC equivalent** |
| **SUBTLEX-US** | word frequency | "free for **research** purposes" | RED-ish | 51.0M words / 8,388 films | supp. | 2009 | none (regenerable) |
| **General Inquirer (H4 + Lasswell)** | 182 cats incl. Strong/Weak/Power/Active | **Academic only + no-redistribution request** | **RED** | ✓11,788 rows × 182 cats | `.xls` | v1.02 Aug 2000; **site dead** | **closest lexical Clout proxy — unavailable** |
| **Loughran-McDonald** | 7 financial sentiment + complexity | "free for **academic** research"; commercial = contact | **RED** | 4,159 terms / 9 cats (lingmatch) | `.csv`/`.xlsx` | **Mar 2026; actively maintained** | **strong/weak modal ≈ hedging/assertion** |
| **NRC EmoLex** | 8 emotions + 2 sentiments, binary | **Non-commercial only** | **RED** | 14,182 unigrams | `.txt` | v0.92 (2010), readme 2022 | emo_anx/anger/sad + tone |
| **NRC VAD** | valence/arousal/dominance | **Non-commercial only** | **RED** | ~55k terms (v2.1) / ~20k (v1) | `.txt` | **v2.1 Mar 2025** | dominance ≈ Clout proxy |
| **NRC Emotion Intensity** | 8 emotions, graded 0–1 | **Non-commercial only** | **RED** | ~10,000 entries | `.txt` | v1 Mar 2020 | graded emotion |
| **NRC Hashtag Emotion/Sentiment** | emotions / sentiment from tweets | **Non-commercial only** | **RED** | 16,862 / 54,129 unigrams | `.txt` | v0.2 / v1.0, 2013 | wrong register for marketing |
| **NRC Words of Warmth** | warmth/competence/sociability/trust | **Non-commercial only** | **RED** | ~31,000 terms | `.txt` | v1.0 2025 | **conceptually closest to Clout** |
| **MFD 1.0** | 11 moral foundation cats | **"All rights reserved", no grant** | **RED** | ✓11 cats / 324 entries | `.dic` | ~2009 | `moral` (1 cat in LIWC) |
| **MFD 2.0 / eMFD** | 10 moral foundation cats | **UNKNOWN** (code is GPL-3.0) | **RED** | ✓10 cats / 2,103 entries | `.dic` | 2020; repo active 2026 | `moral` |
| **WordNet-Affect** | emotion/mood/trait/attitude a-labels | **UNVERIFIED** (Domains is CC BY 3.0; Affect unstated) | AMBER | **UNKNOWN** | WordNet ext. | 2004/2009; form-gated | **trait vs mood — unique** |
| **lingmatch OSF repo** | index of 59 dictionaries | **mixed / NOT licence-cleared** | AMBER | ✓38 files, 59 catalogued | `.dic`/`.csv` | active | index only |
| **GPT / LLM (Rathje)** | any construct via prompt | vendor ToS | — | n/a | API | continuous drift | r 0.59–0.77 vs annotators |

---

## 9. MINIMUM VIABLE OPEN STACK

### 9.1 The recommended stack

**Tier 1 — GREEN licences only. Ship this. Zero legal exposure, fully redistributable.**

| Component | Licence | Buys you |
|---|---|---|
| **spaCy** POS/morphology/dependency parse | MIT | Function-word categories *derived from grammar* rather than word lists: articles (DET+definite/indefinite), prepositions (ADP), auxiliaries (AUX), conjunctions (CCONJ/SCONJ), adverbs (ADV), pronouns (PRON + PronType), negation (`neg` dep). Plus WPS, and `BigWords` (≥7 chars) which needs nothing at all. |
| **Empath** 194 categories | **MIT** | Topical/emotional content coverage. Documented r≈0.90 vs LIWC on 12 content categories. |
| **VADER** lexicon | **MIT** | Valence for the Tone analogue (use lexicon valences with percentage-of-words aggregation; disable caps/`!` amplifiers for marketing register). |
| **AFINN** | Apache-2.0 | Independent valence cross-check / ensemble member. |
| **Bing Liu opinion lexicon** | CC BY 4.0 | Second independent pos/neg word list. |

`[INFERENCE]` **The critical insight that makes Tier 1 viable: LIWC's function-word categories are
grammatical categories, and spaCy computes them from grammar with no lexicon at all.** Articles, prepositions,
auxiliaries, conjunctions, adverbs, pronoun person/number, and negation are all POS/morph features. This
sidesteps the dictionary licensing problem entirely for **exactly the eight categories the published Analytic
formula needs** — and does so more accurately than a word list, because it disambiguates by context ("to" as
ADP vs particle; "that" as DET vs PRON vs SCONJ). A word list cannot do that; spaCy can. This should be the
architectural centrepiece.

**Tier 2 — AMBER, adds substantial capability, needs a legal decision per item.**

| Component | Licence risk | Buys you |
|---|---|---|
| **lingmatch `adicat_function`** (759 entries, 12 cats) | GPL — keep in a separate data package | A clean-room, LIWC-2015-*named* function-word dictionary. Value: a **validation cross-check against the spaCy-derived categories**, and the LSM 7-category standard for style-matching. Independently authored, so no LIWC content. |
| **Brysbaert concreteness** (37,058 + 2,896) | Unstated (bronze OA); cite and flag | **Concreteness — a dimension LIWC does not have.** Highest-value single addition for brand voice. |
| **Warriner VAD** (13,915) | Unstated (bronze OA); cite and flag | Valence/arousal/**dominance**. The dominance dimension is the best non-RED Clout-adjacent measure available. |
| **Kuperman AoA** (30,121) | Unstated (bronze OA); cite and flag | Reading level / accessibility, empirically per-word. |
| **MPQA subjectivity** (8,221) | GPL + host dead (preserve Wayback evidence) | strongsubj/weaksubj — the objective-vs-evaluative register axis. |
| **SentiWordNet** (117,660 synsets) | CC BY-SA (ShareAlike) | Sense-level sentiment + explicit objectivity. Requires WSD; consider skipping on cost/benefit. |
| Word-frequency norms | **Generate your own** from a permissively-licensed corpus rather than importing SUBTLEX | Distinctiveness / "unusual word" scoring, with a clean licence. |

**Tier 3 — DO NOT SHIP.** All NRC lexicons, General Inquirer, Loughran-McDonald, all MFD variants. Every one
is either explicitly non-commercial or has no grant at all. Each is a licence negotiation, not a dependency.

**Optional Tier 0 — BYO LIWC.** Ship `liwc` (MIT parser) and let a user who owns a LIWC licence point the tool
at their own `.dic`. Never bundle the file. This gives licence-holders full fidelity while the open stack
remains the default for everyone else.

### 9.2 Summary-variable reconstruction: what the open stack can actually produce

| LIWC summary var | Open reconstruction | Fidelity | Basis |
|---|---|---|---|
| **Analytic** | **Full formula, verified running.** `CDI = 30 + article + prep − ppron − ipron − auxverb − conj − adverb − negate`, all inputs from spaCy POS/morph (cross-checked against `adicat_function`) | **HIGH** — construct-identical, published formula, unit weights. **Cannot** match LIWC's 1–99 percentile without LIWC's norms → publish your own norms. | Pennebaker et al. 2014, PLOS ONE, verbatim |
| **Tone** | `emotional_positivity = pos − neg`, using VADER/AFINN/Bing Liu lexicons | **MEDIUM-HIGH** — formula is a plain difference and fully published; only the *word lists* differ from LIWC's | Cohn et al. 2004, verbatim |
| **Authentic** | Reconstructible from published logistic betas (.260 / .250 / −.217 / .419 / −.259 on z-scored inputs) — **but the .419 term ("exclusive words") refers to a category LIWC itself retired in 2015** | **LOW-MEDIUM** — publishable and citable, but the largest term has no modern equivalent, and LIWC's own version is re-normed. Report as "linguistic-honesty index (Newman et al. 2003)", never as LIWC Authentic. | Newman et al. 2003 Table 3, verbatim |
| **Clout** | **NOT RECONSTRUCTIBLE.** Source paper paywalled; I could not verify that it publishes a formula at all. | **NONE** | — |
| **Clout substitutes** | Warriner **dominance** (AMBER); `agency_communion` (447 terms); GI Strong/Weak/Power (RED); LM strong/weak modal (RED); NRC Words of Warmth (RED) | Partial, different construct, must be renamed | — |

### 9.3 Percentage of LIWC-22 coverage — computed, with method stated

I counted from the LIWC-22 Development Manual's Table 2 (local corpus, lines 435–560). Method: I classify each
named LIWC-22 variable as *approximable* if a Tier-1/Tier-2 open resource measures the same or a closely
equivalent construct.

**Denominator.** The manual's Table 2 enumerates 7 summary/statistic variables, ~22 Linguistic Dimensions,
~40 Psychological Process variables (Drives, Cognition, Affect, Social), and ~49 Expanded Dictionary variables
(Culture, Lifestyle, Physical, States, Motives, Perception, Time orientation, Conversational) — **~118 total**,
matching the commonly cited figure.

| Block | Count | Approximable | How |
|---|---|---|---|
| Text statistics (WC, WPS, BigWords, Dic) | 4 | **4 / 4 (100%)** | Trivially computable; `Dic` becomes "% matched by *our* lexicon" |
| Summary variables (Analytic, Clout, Authentic, Tone) | 4 | **3 / 4 (75%)** as constructs; **0/4** as LIWC-comparable numbers | §9.2 |
| Linguistic Dimensions (function, pronoun, i/we/you/shehe/they, ipron, det, article, number, prep, auxverb, adverb, conj, negate, verb, adj, quantity) | ~22 | **~20 / 22 (~91%)** | **spaCy POS + morphology.** Pronoun person/number from `PronType`/`Person`/`Number`. Weakest: `quantity` (semantic, not grammatical) |
| Drives (affiliation, achieve, power) | 4 | **~2 / 4 (50%)** | Empath has `achievement`-adjacent and social cats; `power` is the weak one (GI Power is RED) |
| Cognition (allnone, cogproc, insight, cause, discrep, tentat, certitude, differ, memory) | 10 | **~5 / 10 (50%)** | `allnone`/`negate`/`differ` from grammar+small closed lists; `insight`/`cause`/`tentat`/`certitude` need curated lists — **buildable but must be authored** |
| Affect (Affect, tone_pos, tone_neg, emotion, emo_pos, emo_neg, emo_anx, emo_anger, emo_sad, swear) | 10 | **~8 / 10 (80%)** | VADER/AFINN/Bing Liu for valence; **Empath has `hate`, `nervousness`, `sadness`, `aggression`, `cheerfulness`, `swearing_terms`** |
| Social (Social, socbehav, prosocial, polite, conflict, moral, comm, socrefs, family, friend, female, male) | 12 | **~9 / 12 (75%)** | Empath has `help`, `family`, `friends`, `communication`, `politeness`-adjacent, `aggression`; `female`/`male` from spaCy pronoun morph + small noun lists. **`moral` is weak** (MFD is RED) |
| Expanded: Culture, Lifestyle, Physical (politic, ethnicity, tech, leisure, home, work, money, relig, health, illness, wellness, mental, substances, sexual, food, death) | ~19 | **~17 / 19 (~89%)** | **Empath's strongest area** — it has direct analogues for nearly all: `politics`, `technology`, `leisure`, `home`, `work`, `money`, `religion`, `medical_emergency`, `health`, `sexual`, `eating`, `death` |
| Expanded: States + Motives (need, want, acquire, lack, fulfill, fatigue, reward, risk, curiosity, allure) | 10 | **~4 / 10 (40%)** | Sparse. Empath has `optimism`, `fear`/`risk`-adjacent, `sleep`/`fatigue`; `allure`, `fulfill`, `acquire`, `lack` have no clean analogue |
| Expanded: Perception (attention, motion, space, visual, auditory, feeling) | 7 | **~6 / 7 (~86%)** | Empath has `hearing`, `sight`-adjacent (`vision`), `movement`; **Brysbaert concreteness is a superior overall perceptual-grounding measure** |
| Expanded: Time orientation (time, focuspast, focuspresent, focusfuture) | 4 | **4 / 4 (100%)** | **spaCy verb tense morphology** (`Tense=Past/Pres`) + modal detection — arguably *more accurate* than LIWC's word lists |
| Expanded: Conversational (netspeak, assent, nonflu, filler) | 5 | **~4 / 5 (80%)** | `lusi_netspeak` (1,161 terms, 12 cats) or small authored lists. **Near-irrelevant for formal marketing copy anyway** |

**Overall estimate: approximately 86 of ~118 variables (≈73%) are approximable**, of which roughly
**55–60 (≈50% of total) are HIGH-confidence** (grammatical categories via spaCy, text statistics, time
orientation, and Empath's well-validated content categories where r≈0.90 was actually measured) and the
remainder MEDIUM/LOW.

**Stated honestly: ~70–75% construct coverage, ~50% high-confidence coverage, and 0% numeric comparability
with LIWC output.** `[INFERENCE]` This is my own classification, not a source claim. The exact percentage
depends on how generously "approximable" is defined; I have tried to be conservative and would defend
"roughly three-quarters of the constructs, half of them well".

### 9.4 What is IRRECOVERABLY LOST

**1. Numeric comparability with any published LIWC result.** The single biggest loss. Every LIWC study, every
norm table, every benchmark is on LIWC's scale with LIWC's word lists. Open scores are not comparable to any
of it. The LIWC-22 manual's own Table 3 norms (NYT Analytic 87.62, Twitter 42.86, conversations 11.03) become
unusable as reference points. `[INFERENCE]` Consequence: the tool must build and publish its own norming
corpus, and must never state or imply LIWC equivalence.

**2. Clout, entirely.** No published formula I could verify, no open lexicon for status/power language that
isn't RED (General Inquirer's Power/Strong/Submit, NRC Words of Warmth, LM strong/weak modal are all
unavailable). Warriner dominance and `agency_communion` are *different constructs* that must be named
differently. **This is the one construct where the open stack has no honest answer.**

**3. Authentic at usable fidelity.** The formula exists but its largest-weight input ("exclusive words") was
retired from LIWC in 2015 and has no exact successor. Reconstruction is a *citable index from a 2003 deception
study*, not LIWC's Authentic — and note that study's own numbers are modest (61% accuracy, 8% variance
explained, and near-chance on 2 of 5 studies).

**4. The 4,933-word Linguistic + 12,000-word total curated dictionary and its psychometrics.** LIWC-22 ships
per-category KR-20 reliabilities (manual Table 2) from a 15,000-text corpus, and multi-decade validation. The
open stack has published validation only for Empath's 12 content categories, at r≈0.90, on a 2M-word mixed
corpus that contains **no marketing copy at all** (tweets, StackExchange, movie/hotel reviews, 4 Victorian
novels). `[INFERENCE]` Nothing in the open stack has been validated on the register this tool targets. That is
a real, unavoidable, disclosable limitation.

**5. Fine-grained curated psychological categories.** `insight`, `cause`, `tentat`, `certitude`, `discrep`,
`allure`, `fulfill`, `acquire`, `lack`, `memory`, `curiosity`, `power`, `moral`. These are hand-built
psychological constructs with no open equivalent. They must be authored from scratch (feasible — they are
small, 26–383 entries each per the manual — but then they are *your* dictionary, with your validation burden,
not a validated instrument).

**6. Empath's category generation.** Verified dead (§2.6). The ability to spin up a bespoke "luxury" or
"sustainability" category from seed words is gone. Custom categories must be authored by hand or by
independently training embeddings.

**7. Multilingual coverage.** LIWC has official validated translations. The open stack is English-centric
(AFINN has 4 extra languages; NRC has 100+ but is RED). `[INFERENCE]` Non-English brand voice is out of scope
for the open stack without significant additional work.

### 9.5 What the open stack GAINS over LIWC-22

Worth stating, because it is not merely a downgrade:
- **Concreteness** (37,058 words, human-rated) — LIWC has no such dimension; `BigWords` is a crude proxy. This
  is arguably *the* most actionable brand-voice metric ("your copy is abstract; competitors are concrete").
- **Age-of-acquisition** (30,121 words) — an empirically grounded reading-level measure LIWC lacks.
- **Valence/arousal/dominance as continuous per-word norms** — LIWC's affect categories are binary membership.
- **Subjectivity strength** (MPQA strongsubj/weaksubj) — objective-vs-evaluative register; no LIWC analogue.
- **Grammatical precision.** spaCy disambiguates by context where LIWC pattern-matches strings. LIWC's own
  manual notes `article` has KR-20 of only 0.61 and Cronbach's α of 0.12 with just "3/103" entries — a parser
  is plainly better at identifying determiners than a 3-word list with 103 patterns.
- **Full transparency and auditability.** Every score decomposes to matched tokens; the lexicons are
  inspectable; nothing is encrypted. LIWC's summary variables are explicitly `[VERBATIM]` "the only
  non-transparent dimensions".
- **No per-seat licence, no expiry, no vendor.** LIWC's EULA is `[VERBATIM]` "for a fixed duration" on "up to
  two computers".

---

## 10. THINGS I COULD NOT VERIFY (read this before relying on anything above)

1. **Whether Kacewicz et al. (2014) publishes a Clout formula.** The paper is closed access (OpenAlex:
   `oa_status: 'closed'`, no OA location); Sage served an access wall; four candidate mirrors failed. This is
   the single most consequential gap in the survey.
2. **LIWC-22 / Receptiviti pricing.** No figures on any page I opened. UNKNOWN.
3. **The General Inquirer's actual licence text.** It ships inside a download gated on an `.edu` email. Only
   the homepage's academic-only statement and no-redistribution *request* are on the record.
4. **The licence of `liwc-text-analysis`.** PyPI declares nothing; a 1072-byte `LICENSE` file exists in the
   repo but I did not read its contents.
5. **WordNet-Affect's licence.** CC BY 3.0 is stated for WordNet *Domains*; nothing is stated for the Affect
   layer, and the click-through agreement text is not published. Also its size is UNKNOWN.
6. **The full WordNet licence text.** wordnet.princeton.edu/license-and-commercial-use returned HTTP 403. I
   have only NLTK's abbreviated record of it.
7. **Data licences for the Brysbaert/Warriner/Kuperman norms.** All are "bronze" OA — free to read, no licence
   declared. Conventionally reused freely; formally unstated. There is indirect evidence of intended free reuse
   (OpenAlex records a 2018 Data Ark re-release `[VERBATIM]` "shared with the authors' permission").
8. **VADER's per-domain accuracy figures** (specifically NYT-editorial performance). The README does not
   reproduce the ICWSM-14 performance tables and I did not obtain that paper.
9. **Loughran-McDonald per-category word counts.** Not stated on the site; would require opening the CSV.
10. **What artefact lingmatch's `emolex` row actually holds.** Its listed categories are DepecheMood's labels,
    not EmoLex's, and its 28,480-term count does not match EmoLex's 14,182. Likely a labelling error in the
    catalogue.
11. **WebSearch was unavailable** for this session (only WebFetch loaded; `ToolSearch "select:WebSearch"`
    returned no match). I substituted the DuckDuckGo HTML endpoint as a search proxy, the OpenAlex / Crossref /
    EuropePMC APIs for bibliographic lookup, and the GitHub MCP tools for code search. Bing's HTML endpoint
    returned unrelated German news for a quoted-phrase query and was useless. `web.archive.org` is blocked for
    WebFetch but reachable via `curl`, which is how I recovered the General Inquirer and MPQA pages.
12. **Empath's category-generation quality if the backend were revived.** Untestable — the server is down.
13. **Whether the LIWC-22 (as opposed to LIWC2015) manual repeats the "prior commercial agreements" wording.**
    I grepped the local LIWC-22 manual for "prior commercial" and got no hit; LIWC-22 uses "non-transparent"
    instead. The "prior commercial agreements" phrase is specifically from the **LIWC2015 Operator's Manual**.

## 11. OPEN QUESTIONS FOR THE DESIGN

1. Is GPL acceptable for a bundled data file (lingmatch `adicat_function`, MPQA)? If not, the spaCy-only path
   for function words still works — this is a nice-to-have, not load-bearing.
2. Is the tool willing to ship a construct named something other than Analytic/Clout/Authentic/Tone? If it must
   badge LIWC-equivalent names, the whole open path is off the table on both accuracy and trademark grounds.
3. What norming corpus will the tool use? This is unavoidable work and determines whether scores mean anything.
   Marketing copy norms do not exist publicly; they must be built.
4. Is Clout in scope at all? If yes, it needs either institutional access to Kacewicz (to check for a formula),
   a paid GI/NRC/LM licence, or an explicit decision to ship a renamed dominance/agency measure instead.
5. Should "bring your own LIWC `.dic`" be a first-class feature (Tier 0)? It costs little and serves the
   licence-holding minority at full fidelity.
6. Is an LLM layer wanted for interpretation only? Recommended architecture keeps it strictly out of number
   generation.

---

## Sources

Every URL below is one I actually opened during this research.

### LIWC primary sources (vendor)
- https://www.liwc.app/buy — licence tiers
- https://www.liwc.app/help/eula — End User Licence Agreement, version dated April 19, 2024
- https://www.liwc.app/help/liwc — current summary-measure documentation
- https://s3-us-west-2.amazonaws.com/downloads.liwc.net/LIWC2015_OperatorManual.pdf — **source of the "Due to
  prior commercial agreements, the precise algorithms are not available" quote**
- https://s3-us-west-2.amazonaws.com/downloads.liwc.net/LIWC2015_LanguageManual.pdf — Step 7, "only
  non-transparent dimensions"
- https://www.liwc.net/LIWC2007LanguageManual.pdf — fetched (955 lines); contained no licence/algorithm text

### Local corpus (`extracted/`)
- `LIWC-22Manual-DevelopmentandPsychometrics.txt` — Step 7 at **lines 305–311**; Table 2 category inventory at
  **lines 435–560**; Table 3 corpus norms at **lines 629–700** (Analytic/Clout/Authentic/Tone at lines
  655–658); LIWC-22 vs LIWC2015 correlations at **lines 1005–1008**; validity discussion (self-report
  correlations .05–.40, averaging ~.15–.20) at **lines ~560–580**; removed-category notes at **lines 823–867**
- `2503.05992v2.txt` (Sajadi/Damevski/Chatterjee 2025 SLR) — non-transparency statement at **lines 234–236**;
  dictionary sizes at **lines 340–343**; §6.3 "LIWC and Large Language Models" at **lines 1566–1610**
- `TausczikPennebaker2010.txt`, `Linguistic_inquiry_and_word_count_LIWC.txt` — grepped; no licence or
  summary-variable formula content found

### The four summary-variable source papers
- **Analytic:** https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0115844 and the PDF at
  https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0115844&type=printable — Pennebaker,
  Chung, Frazee, Lavergne & Beaver (2014), PLOS ONE 9(12):e0115844. **CDI formula on page 5 of 10.** CC BY.
- **Authentic:** Newman, Pennebaker, Berry & Richards (2003), *PSPB*, DOI 10.1177/0146167203029005010 — full
  text read at
  http://communicationcache.com/uploads/1/0/8/8/10887248/lying_words-_predicting_deception_from_linguistic_styles.pdf
  (Table 2 category list, **Table 3 logistic coefficients**, Table 4 effect sizes, footnote 3 equation form)
- **Tone:** Cohn, Mehl & Pennebaker (2004), *Psychological Science* 15(10), DOI
  10.1111/j.0956-7976.2004.00741.x — full text read at
  https://pdodds.w3.uvm.edu/files/papers/others/2004/cohn2004a.pdf (emotional-positivity and
  psychological-distancing definitions in Method)
- **Clout:** Kacewicz, Pennebaker, Davis, Jeon & Graesser — *Journal of Language and Social Psychology* 33,
  125–143, DOI 10.1177/0261927x13502654. Metadata via https://api.crossref.org and https://api.openalex.org.
  https://journals.sagepub.com/doi/10.1177/0261927X13502654 returned an access wall. **PAPER NOT READ.**

### Python packages / parsers
- https://pypi.org/project/liwc/
- https://github.com/chbrown/liwc-python (README read in full; commit history via GitHub MCP)
- https://pypi.org/project/liwc-text-analysis/
- https://github.com/evanll/liwc-text-analysis-python (root listing + commit history)
- https://github.com/seanrife/psyLex (README)
- https://github.com/miserman/lingmatch (README, `R/lma_dict.R` read in full)
- https://miserman.github.io/lingmatch/reference/lma_dict.html
- https://miserman.github.io/lingmatch/articles/dictionary_creation.html
- https://crandb.r-pkg.org/lingmatch — CRAN metadata (licence `GPL (>= 2)`, v1.0.7, 2024-05-03)

### Empath
- https://github.com/Ejhfast/empath-client (repo, README, `LICENSE.txt` read in full, commit history)
- https://hci.stanford.edu/publications/2016/ethan/empath-chi-2016.pdf (downloaded, `pdftotext`-extracted,
  629 lines; Table 3 correlations, Limitations section)
- https://raw.githubusercontent.com/Ejhfast/empath-client/master/empath/data/categories.tsv (downloaded,
  counted)
- https://pypi.org/pypi/empath/json (release history)
- Installed `empath` in a venv; inspected `Empath.__init__`, `.analyze`, `.create_category`, `empath/helpers.py`
  source; live-tested the backend at `http://54.148.189.209:8000` and `http://empath.stanford.edu` (both dead)

### VADER
- https://github.com/cjhutto/vaderSentiment
- https://raw.githubusercontent.com/cjhutto/vaderSentiment/master/README.rst (read in full)
- https://raw.githubusercontent.com/cjhutto/vaderSentiment/master/vaderSentiment/vader_lexicon.txt (downloaded,
  counted: 7,520 entries)

### NRC (Saif Mohammad)
- https://saifmohammad.com/WebPages/NRC-Emotion-Lexicon.htm
- https://saifmohammad.com/WebPages/nrc-vad.html
- https://saifmohammad.com/WebPages/AffectIntensity.htm
- https://saifmohammad.com/WebPages/lexicons.html

### Other lexicons
- https://github.com/fnielsen/afinn ; data files `AFINN-en-165.txt`, `AFINN-111.txt`, `AFINN-96.txt`,
  `AFINN-emoticon-8.txt`, `AFINN-da-32.txt` (all downloaded and counted)
- https://github.com/aesuli/SentiWordNet ; `data/SentiWordNet_3.0.0.txt` (downloaded, 117,686 lines, header
  read, synsets counted)
- General Inquirer via Wayback (`web.archive.org` reachable via curl, blocked for WebFetch):
  `http://web.archive.org/web/2019id_/http://www.wjh.harvard.edu/~inquirer/` (homepage, licence statement),
  `.../homecat.htm` (category descriptions and counts), `.../spreadsheet_guide.htm` (11,788 rows × 182
  columns). **Live host `www.wjh.harvard.edu` no longer resolves.**
- MPQA via Wayback: `http://web.archive.org/web/2020id_/https://mpqa.cs.pitt.edu/lexicons/subj_lexicon/`
  (GPL statement). Lexicon file and README from
  https://raw.githubusercontent.com/wjko2/Domain-Agnostic-Sentence-Specificity-Prediction/master/resources/subjclueslen1-HLTEMNLP05.tff
  and the Illinois GitLab mirror of the README. **Live host `mpqa.cs.pitt.edu` no longer resolves.**
- https://sraf.nd.edu/loughranmcdonald-master-dictionary/ (Loughran-McDonald)
- https://wndomains.fbk.eu/wnaffect.html and https://wndomains.fbk.eu/download.html (WordNet-Affect)
- https://moralfoundations.org/other-materials/ and
  `https://moralfoundations.org/wp-content/uploads/files/downloads/moral%20foundations%20dictionary.dic`
  (downloaded, counted: 11 cats / 324 entries)
- https://github.com/medianeuroscience/emfd (README) ;
  `https://raw.githubusercontent.com/medianeuroscience/emfdscore/master/emfdscore/dictionaries/mfd2.0.dic`
  (downloaded, counted: 10 cats / 2,103 entries) ;
  `https://raw.githubusercontent.com/medianeuroscience/emfdscore/master/LICENSE` (GPL-3.0, code only)
- https://www.nltk.org/nltk_data/ — licence records for `opinion_lexicon` (CC BY 4.0), `sentiwordnet`
  (CC BY-SA 3.0), `vader_lexicon` (MIT), `subjectivity` (Pang & Lee, CC BY 4.0), `wordnet`

### Psycholinguistic norms (all publisher PDFs downloaded and text-extracted)
- Brysbaert, Warriner & Kuperman (2014) concreteness — https://link.springer.com/content/pdf/10.3758/s13428-013-0403-5.pdf
- Warriner, Kuperman & Brysbaert (2013) VAD — https://link.springer.com/content/pdf/10.3758%2Fs13428-012-0314-x.pdf
- Kuperman, Stadthagen-Gonzalez & Brysbaert (2012) AoA — https://link.springer.com/content/pdf/10.3758/s13428-012-0210-4.pdf
  (erratum: DOI 10.3758/s13428-013-0348-8)
- Brysbaert & New (2009) SUBTLEX-US — https://link.springer.com/content/pdf/10.3758/BRM.41.4.977.pdf
- Dead links probed and confirmed 404: `crr.ugent.be/archives/1330`,
  `crr.ugent.be/programs-data/word-ratings`, `crr.ugent.be/programs-data/subtitle-frequencies`

### Embedding / LLM alternatives
- Rathje, Mirea, Sucholutsky, Marjieh, Robertson & Van Bavel (2024), PNAS 121(34):e2308950121 — read via
  https://europepmc.org/articles/PMC11348013?pdf=render (CC BY). pnas.org returned HTTP 403.
- Schwartz et al. (2013), PLOS ONE 8(9):e73791 —
  https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0073791&type=printable
- Schwartz et al. (2017), DLATK, EMNLP system demo — https://aclanthology.org/D17-2010.pdf
- Boyd & Schwartz (2021), "Text Analysis for Psychology: Methods, Principles, and Practices" — located at
  https://psyarxiv.com/h2b8t/download but the fetch returned HTML, not the PDF; **not read**

### lingmatch OSF dictionary repository (enumerated via the OSF API)
- https://osf.io/y6g5b — `https://api.osf.io/v2/nodes/y6g5b/files/osfstorage/` (paginated; 38 files enumerated)
- `dict_info.csv` (20,546 bytes) downloaded from
  `https://files.osf.io/v1/resources/y6g5b/providers/osfstorage/5f799de11cfe690206cf9e1c` — 59 dictionaries,
  14 metadata columns, **no licence column**
- `adicat_function.dic` downloaded from `.../5f77f1e839d7e301c6eb8864` (12 cats / 759 entries) — **used to
  compute the working CDI in §6.2**
- `inquirer.dic` downloaded from `.../5f78f72039d7e301f1eb5121` (226 cats / 8,623 entries) — **redistribution
  status questionable, see §5.1**

### GitHub searches performed (via GitHub MCP)
- Repo search `LIWC summary variables analytic clout authentic tone` → **1 result** (BowTiedSwan/liwc-toolkit)
- Repo search `LIWC dictionary in:name,description,readme stars:>5` → 39 results (reviewed)
- Repo search `moral foundations dictionary` → 9 results
- Repo searches `LIWC open source alternative dictionary reimplementation`,
  `psycholinguistic text analysis lexicon open license LIWC-style categories stars:>10`,
  `empath lexicon LIWC alternative categories text analysis stars:>20` → **0 results each**
- Code search `"Due to prior commercial agreements" LIWC algorithms` → **1 result**
- Code search `"articles + prepositions" "auxiliary" "pronouns" analytic clout authentic tone` → 4 results
- Code search `"analytical thinking" "clout" "authentic" LIWC formula` → 20 results (reviewed)
- Code search `filename:subjclueslen1-HLTEMNLP05.tff` → 3 results
- Files read: `BowTiedSwan/liwc-toolkit:packages/core/src/summary.ts`,
  `chbrown/liwc-python:README.md`, `miserman/lingmatch:README.md` and `R/lma_dict.R`,
  `medianeuroscience/emfd:README.md`, `seanrife/psyLex:README.md`

### Bibliographic APIs used
- https://api.openalex.org (OA status, DOIs, PDF locations, abstracts)
- https://api.crossref.org (Kacewicz citation details)
- https://www.ebi.ac.uk/europepmc/webservices/rest/search (Rathje OA location)
- https://crandb.r-pkg.org (lingmatch licence)
- https://api.osf.io (lingmatch dictionary repository)
- https://html.duckduckgo.com/html/ (used as a search proxy; WebSearch was unavailable)



