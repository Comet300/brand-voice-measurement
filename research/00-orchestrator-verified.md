# Orchestrator-Verified Facts

These were verified directly by the orchestrator against primary sources, not by a research
sub-agent. Treat them as established. Where a sub-agent's finding contradicts one of these,
this file wins.

## 1. The LIWC-22 norm table is published openly, outside the licensed software

The LIWC-22 Development Manual, page 15 footnote 3, points to:

    https://www.liwc.app/static/documents/LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx

Downloaded 2026-07-30, HTTP 200, 60,349 bytes, valid XLSX. No authentication, no licence
click-through, no paywall. Saved to `norms/LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx`
and converted to `norms/liwc22_norms.csv`.

Contents: **117 variables × 16 corpora**, each corpus with a mean and a standard deviation.
Sheet is dated 2022-12-14.

The 16 columns are the 15 Test Kitchen corpora plus a `Total` column:

    Applications, Blogs, Conversations, Emails, Facebook, Movies, Novels, NYT,
    Reddit, Short Stories, SOC, Speeches, TAT, Tweets, Yelp, Total

The 117 variables are the full LIWC-22 output set, including the four summary variables and
the punctuation variables that Table 2 of the manual omits:

    WC, Analytic, Clout, Authentic, Tone, WPS, BigWords, Dic,
    Linguistic, function, pronoun, ppron, i, we, you, shehe, they, ipron, det, article,
    number, prep, auxverb, adverb, conj, negate, verb, adj, quantity,
    Drives, affiliation, achieve, power,
    Cognition, allnone, cogproc, insight, cause, discrep, tentat, certitude, differ, memory,
    Affect, tone_pos, tone_neg, emotion, emo_pos, emo_neg, emo_anx, emo_anger, emo_sad, swear,
    Social, socbehav, prosocial, polite, conflict, moral, comm, socrefs, family, friend,
    female, male,
    Culture, politic, ethnicity, tech,
    Lifestyle, leisure, home, work, money, relig,
    Physical, health, illness, wellness, mental, substances, sexual, food, death,
    need, want, acquire, lack, fulfill, fatigue,
    reward, risk, curiosity, allure,
    Perception, attention, motion, space, visual, auditory, feeling,
    time, focuspast, focuspresent, focusfuture,
    Conversation, netspeak, assent, nonflu, filler,
    AllPunc, Period, Comma, QMark, Exclam, Apostro, OtherP

**Why this matters for the design.** Norms and the licensed scoring engine are separable
concerns. Whatever happens with LIWC licensing, register-matched *reference distributions*
for standardising a score are already in hand, published by the instrument's own authors. A
z-score or percentile against a named register does not require owning LIWC. Note carefully
what this does and does not license: it gives us the *reference means and SDs*, not the
dictionary and not the summary-variable formulas.

Also note the manual's Table 3 is a *subset* — five columns (Twitter, Conv, Blogs, NYT,
Others) selected from these sixteen. Use the XLSX, not Table 3, as the norm source: it is
strictly more informative and per-register rather than collapsing eleven corpora into
"Others".

## 2. No corpus in the Test Kitchen is marketing, advertising, or brand copy

From Table A1 (manual pages 33-35), the fifteen corpora in full, with description, years,
and the population they were sampled from:

| Corpus | Description | Years | Population N |
|---|---|---|---|
| Applications | Technical college admissions essays | 2018-2019 | 2,500 |
| Blogs | Individual blogs from blogger.com | 1999-2004 | 37,296 |
| Conversations | Natural conversations | 1996-2019 | 4,000 |
| Enron Emails | Internal emails from Enron | 1995-2001 | 5,367 |
| Facebook | Facebook user timelines (mypersonality.com) | 2004-2012 | 141,000 |
| Movies | Transcribed movie dialogue | 1912-2014 | 19,970 |
| Novels | Novels from Project Gutenberg | 1789-1970 | 2,523 |
| NYT | New York Times articles | 1989-2017 | 18,312 |
| Reddit | Individuals' Reddit comments | 2019-2020 | 50,000 |
| Short Stories | Short stories | 1819-2016 | 2,092 |
| SOC | Stream of consciousness essays | 2015-2016 | 1,574 |
| Speeches | U.S. Congressional speeches | 1994-2016 | 357,080 |
| TAT | Thematic Apperception Test responses | 2011-2019 | 14,000 |
| Tweets | Tweets from individual accounts | 2016-2020 | >1.5 million |
| Yelp | Published Yelp reviews | 2010-2019 | 1,048,366 |

Every one of these is either an individual writing about themselves, an individual reacting
to something, fiction, journalism, or political speech. **There is no commercial persuasive
copy of any kind.** The nearest neighbours by register are Applications (formal, persuasive,
self-promotional, but written by a single person about themselves), Speeches (formal,
persuasive, institutional voice, but political and spoken), and NYT (formal written prose,
but journalistic and deliberately impersonal).

**Why this matters.** A brand voice tool has no register-matched baseline available and
cannot manufacture one from LIWC's norms. Two consequences follow, and both are design
constraints rather than nuisances:

1. Standardising brand copy against the `Total` column, or against any single Test Kitchen
   corpus, will produce systematically misleading z-scores. The tool must not present such a
   z-score as "how this brand compares to normal language".
2. The tool's *primary* baseline has to be a corpus we build ourselves — a competitor set, a
   category set, or the brand's own history. LIWC's published norms are useful as a secondary,
   clearly-labelled anchor ("more formal than New York Times articles") and for sanity
   checks, not as the reference distribution.

The manual is candid about why this bites (pages 14-15): "every corpus in Table 3 has its own
unique linguistic fingerprint", and base rates "vary considerably depending on what people
are talking about and the context of their communication."

## 3. The summary variables are explicitly declared non-transparent

Manual page 8, Step 7 of dictionary development, verbatim:

> In addition to standard LIWC dimensions based on percentage of total words, four summary
> variables were calculated: analytical thinking (Pennebaker et al., 2014), clout (Kacewicz
> et al., 2014), authenticity (M. L. Newman et al., 2003), and emotional tone (Cohn et al.,
> 2004). Each summary variable builds upon previously-published research from our lab;
> measures are calculated, then converted to percentiles based on standardized scores from
> large comparison corpora. **The summary variables are the only non-transparent dimensions
> in the LIWC-22 output.** The summary measures have been adjusted against new norms but are
> conceptually consistent with the scores calculated in LIWC2015.

(Emphasis added.) The vendor states in its own documentation that these four are not
disclosed. Page 20 adds that they are "standardized composite variables transformed to a
scale from 1 to 100".

So Analytic, Clout, Authentic, and Tone cannot be reimplemented faithfully from the manual.
Any independent implementation is an *approximation of unknown fidelity* and must be named
and reported as our own measure, never as "Analytic" or "Clout". Whether the underlying
papers disclose enough to approximate them is a separate question, delegated to the
verification phase.

## 4. Corpus inclusion criteria set a de facto floor on text length

Manual page 34: to be eligible for the Test Kitchen, a file had to have "a minimum of 100
words, written in English, with a minimum LIWC 'Dic' score of 65". Files over 10,000 words
were trimmed to a random contiguous 10,000-word window.

Two readings, both useful. First, the norms are computed on texts of at least 100 words, so
applying them to a 12-word tagline is extrapolating past the data the norms were built on.
Second, the instrument's own authors treated 100 words as the floor for a text being worth
scoring at all — which is a far lower bar than *stable* measurement of a low-base-rate
category, but it is a published floor and a useful minimum to cite.

The published mean word counts also show how much the norms depend on document length:
Emails average 316 words, Conversations 586, NYT 744, Applications 1,506, Tweets 4,442
(aggregated per account, not per tweet), Movies 6,633. Comparing a brand's 200-word product
page against the Movies column is comparing across a 30x difference in document length as
well as a register difference.

## 5. Environment baseline

- `python3` 3.12.11 via pyenv. `pip3` present. `uv` absent.
- spaCy **not** installed. No `liwc` package installed. No spaCy models present.
- `pymupdf4llm` installed; poppler (`pdftotext`, `pdfinfo`) installed.
- LIWC-22 desktop application **not** installed; no licence held.
- Platform macOS darwin 25.5.0, zsh.

## Sources

- `extracted/LIWC-22Manual-DevelopmentandPsychometrics.txt`
  (pages 8, 14-15, 20, 33-35), extracted with `pdftotext -layout` from
  `LIWC-22Manual-DevelopmentandPsychometrics.pdf`.
- https://www.liwc.app/static/documents/LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx
  retrieved 2026-07-30.

## 6. The `liwc` PyPI package: MIT code, no dictionary, wrong format

Verified against the PyPI JSON API (`https://pypi.org/pypi/liwc/json`) on 2026-07-30:

- `liwc` version **0.5.0**, license **MIT**, source `https://github.com/chbrown/liwc-python`
- Summary, verbatim: *"Linguistic Inquiry and Word Count (LIWC) analyzer (proprietary data not
  included)"*
- Description, verbatim: *"The LIWC lexicon is proprietary, so it is not included in this
  repository, but this Python package requires it. The lexicon data can be acquired
  (purchased) from liwc.net."*

Three things follow, all design-relevant:

1. **The package confirms the licensing split.** The *code* is MIT; the *dictionary* is
   proprietary and must be bought. An open-source parser existing does not make the lexicon
   available. This is direct corroboration from a third party that the dictionary cannot be
   redistributed.
2. **It targets the wrong LIWC generation.** It reads `LIWC2007_English100131.dic` (the
   description even pins an MD5). LIWC-22 uses a different, later format. So even holding a
   LIWC-22 licence, this package is not the integration path.
3. **Its own example tokenizer is `re.finditer(r'\w+')`** — a bare word-character regex. That
   cannot match LIWC's multi-word entries (`don't have`, `of course`, `have to`) and would
   split `don't` into `don` and `t`. It is a demonstration, not a measurement instrument, and
   the package's README says as much ("you may want to use a smarter tokenizer"). Consistent
   with the empirical divergences measured in
   [00b-empirical-tokenization-probe.md](00b-empirical-tokenization-probe.md).

Source: https://pypi.org/pypi/liwc/json and https://github.com/chbrown/liwc-python

## 7. Licensing: independently re-verified, with one claim only partially confirmed

I re-checked the licensing reader's two most consequential claims against the live sources.

### CONFIRMED: the academic/commercial split and its wording

`https://www.liwc.app/buy` fetched directly (HTTP 200). The reader's quotes are verbatim and
accurate. Key text, confirmed word-for-word:

> "LIWC is a scientific research tool made for use in academic, university-based settings. The
> academic licenses for LIWC may only be purchased by scholars/students for use in academic
> research being conducted in university settings — all other users must purchase a commercial
> license through Receptiviti."

> "LIWC-22 cannot be used for research being conducted for, on behalf of, or in conjunction
> with any commercial entity. LIWC-22 may only be used for purely academic research and
> educational purposes — all other use cases require a commercial license."

> "Non-academic/Commercial licenses are required for all users working outside of a university
> setting, including those working for a for-profit company, non-profit organization,
> government agency, government contractor, or any other type of research institution."

There are exactly two tiers, routing to two different vendors (FastSpring for academic,
Receptiviti for commercial). The page's own navigation confirms the feature list the reader
described, including a **Command Line Interface** page, and modules for Language Style
Matching, Meaning Extraction, Narrative Arc, Contextualizer, Compare Frequencies, and a
Dictionary Workbench.

An Adobe-employed engineer building a brand voice tool is squarely inside "working for a
for-profit company". **The academic licence is not available for this work.** That is settled,
and it is the single most important constraint on the project.

### PARTIALLY CONFIRMED: whether the commercial API serves LIWC-22 or LIWC2015

The reader reported finding a response field named `liwc15` (not `liwc22`) in Receptiviti's v2
OpenAPI specification, and flagged it as the most important technical finding.

I could not reach a machine-readable spec to confirm the field name directly:
`api.receptiviti.com/v2/openapi.json`, `api.receptiviti.com/openapi.json`, and
`docs.receptiviti.com/openapi.json` all returned 404.

What I *can* confirm from the public documentation supports the underlying concern:
`https://docs.receptiviti.com/frameworks/` describes its proportional frameworks as "**LIWC**,
LIWC Extension, Emotions (SALLEE), Temporal and Orientation, and Cognition" — **unversioned
throughout**. Every occurrence of the string on that page is bare "LIWC". Nowhere in the
public docs I fetched does Receptiviti state which LIWC dictionary generation it serves.

So the honest position is: **the version served by the commercial API is not established by
public documentation.** Whether the field is literally named `liwc15` remains unconfirmed by
me, but the substantive risk the reader identified is real and independently visible — a buyer
cannot tell from public pages whether they are getting LIWC-22 or LIWC2015.

This matters because Table 4 of the LIWC-22 manual shows several categories changed
materially between LIWC2015 and LIWC-22 (some split, some renamed), so the two are not
interchangeable. **Resolve this by asking the vendor directly before any purchase decision.**
It is a question for Valentin to put to Receptiviti sales, not something further web research
can settle.

Sources checked: https://www.liwc.app/buy, https://docs.receptiviti.com/,
https://docs.receptiviti.com/frameworks/, and three attempted OpenAPI endpoints (all 404), all
on 2026-07-30.

## 8. Correction: the summary-variable reconstruction claim, resolved

The lexicon reader's *headline* asserted "three of LIWC's four summary variables have
published, reimplementable formulas". **That headline overstates its own body text and must
not be carried into the design.** Its §6.3 is careful and correct; the summary line is not.

Settling it against primary sources:

| Variable | Published formula? | Status |
|---|---|---|
| `Analytic` | **Yes** — CDI, in an open-access CC-BY paper | Reconstructible. Verified by me, r = 0.998 at corpus level. See [00e](00e-analytic-reconstruction.md). |
| `Authentic` | **Partly** — five standardized logistic betas in Newman et al. 2003 Table 3 | A *deception classifier*, not LIWC's Authentic. Reader read the full text and transcribed the coefficients; inputs are z-scores, and one input category ("exclusive words") was **retired** from modern LIWC. Not a route to LIWC's variable. |
| `Clout` | **Unverified** — Kacewicz et al. 2014 is paywalled | The reader states plainly: *"I COULD NOT VERIFY WHETHER THIS PAPER PUBLISHES A CLOUT FORMULA. I did not read the paper. Anyone claiming to know the Clout formula from this citation without institutional access is guessing."* Correct posture. UNKNOWN. |
| `Tone` | **No** | No published composite. UNKNOWN. |

So the accurate count is **one of four fully reconstructible**, one partially informed by a
related but non-equivalent published classifier, two unknown. This matches
[00-orchestrator-verified.md](00-orchestrator-verified.md) §3 and
[00e](00e-analytic-reconstruction.md), and it matches the internals reader's independent
conclusion.

**Valuable secondary finding from the same reader:** a GitHub reimplementation of all four
summary variables exists and its coefficients (0.12, 0.25, 0.5, 0.7, 0.3, 0.6, plus logistic
squashing and offsets) **appear in no published source — they are invented.** Its `analyticRaw`
also diverges from the published CDI (uses `pronoun` rather than `ppron`+`ipron`, drops the +30
constant). Anyone searching for a shortcut will find this code and it will look authoritative.
It is not. Do not use it, and do not treat agreement with it as validation.

**Process note:** two readers reached the same correct conclusion in their bodies while one
mislabelled it in its headline. This is exactly why the workflow verifies claims rather than
relaying summaries, and why the deliverables must cite the body text of these notes rather than
the headlines.

## 9. LICENSING: THE BINDING CONSTRAINT (verification phase, EULA-sourced)

The adversarial licensing verifier retrieved the LIWC-22 EULA in full
(`https://www.liwc.app/help/eula`, dated 19 April 2024) and returned **PARTIALLY_TRUE —
refuted on the default reading, permitted only on a narrow paid path.**

It decomposed "use LIWC-22 in a product" into four architectures. Three are prohibited:

| Architecture | Verdict |
|---|---|
| A. Ship/embed the LIWC-22 dictionary in our product | **PROHIBITED** |
| B. Buy academic LIWC-22, drive its CLI from our pipeline, sell the result | **PROHIBITED** |
| C. Reimplement LIWC-22's categories and summary formulas | **not obtainable, separately blocked** |
| D. Pay Receptiviti for the LIWC framework via their API | **PERMITTED, with five hard constraints** |

The operative EULA clauses, quoted by the verifier from the live page:

1. **The dictionary is part of the licensed program**, so every restriction reaches it:
   *"The downloadable LIWC program includes the actual LIWC software and the LIWC-22, LIWC2015,
   LIWC2007, and LIWC2001 dictionaries."* There is no separate, more permissive dictionary
   licence.
2. **No redistribution, and no third-party benefit:** *"You may not share or redistribute the
   LIWC application or any of its components with anyone or use LIWC for the benefit of any
   outside party."* Two prohibitions in one sentence. The second bites even if we never ship
   the dictionary file — scoring a customer's copy benefits an outside party.
3. **Academic-only and no-revenue:** *"LIWC is to be used for academic research that does not
   earn revenue, and your research also cannot be in collaboration with any commercial
   entities."*
4. **An anti-workaround clause that names our exact product shape:** *"You should not assume
   your use is non-commercial simply because you are not selling access to the LIWC program
   **or a product or service built around the LIWC program**..."*

Clause 4 is decisive. "A product or service built around the LIWC program" is a literal
description of the thing being designed. The EULA anticipated the workaround and closed it.

**Therefore, binding on the design:**

- The **academic licence is unavailable** for this work (Adobe is a for-profit entity), and
  buying it and driving its CLI would breach clauses 2, 3 and 4 simultaneously. This is not a
  grey area.
- The **only compliant path to genuine LIWC scores is the paid Receptiviti API**, with the
  further unresolved question of whether it serves LIWC-22 or LIWC2015 (§7 above) and the
  "Derivative Scoring System" restrictions the licensing reader flagged — which specifically
  prohibit using scores in ways that reduce reliance on the API, i.e. they restrict deriving our
  own norms or thresholds from returned scores. That is directly adverse to how a brand voice
  tool wants to work.
- **The default architecture must therefore be LIWC-free.** Build on open resources, name our
  own measures, and treat LIWC as an optional external validation path if Valentin ever decides
  to pay for it.

This is what makes [00e](00e-analytic-reconstruction.md) valuable rather than merely
interesting: the one summary variable that is reconstructible from open sources is also the one
that coincides with the dominant axis of variation ([00d](00d-effective-dimensionality.md)) and
with an established practitioner dimension. That is the seed of a defensible LIWC-free product.
