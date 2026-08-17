# 04 — LIWC-22: Licensing, Interfaces, and Integration Feasibility

**Research question:** Can LIWC-22 legally and technically be used inside a software product (a brand-voice
analysis tool), and if not, what exactly is the fallback?

**Researcher note:** I am not a lawyer and this is not legal advice. Everything below is a report of what the
published documents say, quoted verbatim where precision matters, with ambiguity flagged explicitly. Anything
I could not establish from a page I actually opened is marked **UNKNOWN**.

**Date of research:** 2026-07-30. All web pages fetched live on that date.

---

## 0. EXECUTIVE ANSWER (the BUILD-OR-BLOCK verdict)

**BLOCK, on the academic path.** The LIWC-22 academic license — the only one with a published price and the
only one that ships the Command Line Interface — forbids commercial use in unusually blunt language, forbids
use "for the benefit of any outside party," and forbids sharing beyond your lab group. There is no
commercial-use option in the FastSpring web store at all.

**The vendor's own designated commercial path is the Receptiviti API** (`api.receptiviti.com`), a paid
subscription with published starting prices. But:

1. The Receptiviti v2 OpenAPI specification exposes a response field named **`liwc15`** — not `liwc22`. See
   §4.4. This is the single most important technical finding: it is not established from public docs that the
   commercial API serves the LIWC-22 dictionary rather than LIWC2015.
2. The Receptiviti Terms of Use effective 2026-04-13 contain a **"Derivative Scoring System"** prohibition and
   a **"General prohibition"** clause that are far more restrictive than a typical API ToS. They prohibit using
   the Scores in any way that "reduces or eliminates your functional reliance on the API," prohibit retaining
   benchmarks, and require destroying downstream models on termination. See §4.6. For a brand-voice tool that
   wants to derive its own norms or thresholds from scores, these clauses are directly on point.

**Viable non-LIWC fallback exists and is clean:** Empath (MIT licensed, LIWC-shaped, 194 categories) — see §9.
Building your own dictionaries in the documented `.dic`/`.dicx` format is also unencumbered, because the
*format* is documented in the public LIWC2001 manual (§5.4) while only the *word lists* are proprietary.

---

## 1. LICENSE TIERS AND PRICE

### 1.1 The two-tier structure (liwc.app/buy)

Source: <https://www.liwc.app/buy> (fetched 2026-07-30)

The page presents exactly **two** tiers, and routes them to two different vendors.

> "LIWC is a scientific research tool made for use in academic, university-based settings. The academic
> licenses for LIWC may only be purchased by scholars/students for use in academic research being conducted in
> university settings — all other users must purchase a commercial license through Receptiviti."

**Tier 1 — Academic & University Licenses.** Verbatim:

> "Academic licenses may be purchased by students, staff, and faculty who are studying or working in university
> settings. LIWC-22 cannot be used for research being conducted for, on behalf of, or in conjunction with any
> commercial entity. LIWC-22 may only be used for purely academic research and educational purposes — all other
> use cases require a commercial license."

Link target: `https://liwcsoftware.onfastspring.com`

**Tier 2 — Non-academic & Commercial Licenses.** Verbatim:

> "Non-academic/Commercial licenses are required for all users working outside of a university setting,
> including those working for a for-profit company, non-profit organization, government agency, government
> contractor, or any other type of research institution."

Link target: `https://www.receptiviti.com/liwc`

**Note:** there is no "student" tier distinct from "academic," no "professional" tier, and no "site" tier
listed on this page. A network/site license is mentioned only in the FAQ (§1.4).

### 1.2 Academic prices — ACTUAL FIGURES (FastSpring store)

The `/buy` page shows no prices. I retrieved the actual prices from the FastSpring storefront's embedded
`viewdata` JSON blob (`<script id="viewdata" type="application/x-view-json">`).

Source: <https://liwcsoftware.onfastspring.com> (fetched 2026-07-30)

| Product ID | Display name | Price (as served) | Price ex-VAT |
|---|---|---|---|
| `liwc-22-30-day-license` | LIWC-22 (30-Day License) | €16.95 | €14.01 |
| `liwc-22-90-day-license` | LIWC-22 (90-Day License) | €36.95 | €30.54 |
| `liwc-22-1-year-license` | LIWC-22 (1-Year License) | €60.95 | €50.37 |
| `liwc-22-3-year-license` | LIWC-22 (Long-term License) | €142.95 | €118.14 |

**IMPORTANT CAVEAT ON CURRENCY:** the storefront geolocalizes. The JSON returned
`"currency":"EUR","country":"RO","taxPriceType":"included","taxType":"VAT"` — i.e. these are the Romania/EUR
VAT-inclusive prices as served to this machine's IP. I attempted to force USD via `?currency=USD` and
`?country=US`; **both were ignored** and still returned EUR/RO. **USD list prices are UNKNOWN.**

**Term:** All four are **fixed-duration, not perpetual.** The EULA confirms: *"The software is licensed to you
for a fixed duration as specified at the time of purchase (e.g., 30 days, 1 year, 3 years)."* Note this is a
fixed *term* license, not an auto-renewing subscription — the FastSpring product objects contained no
`subscription` or `recurring` keys.

**Bulk discounts (verbatim from the FastSpring product descriptions):**
- 3-year: "Bulk discounts available when purchasing 3 or more long-term licenses at once. Discounts are applied
  automatically."
- 1-year and 90-day: "Bulk discounts available when purchasing 10 or more 1-Year Licenses at once."
- 30-day: no bulk-discount line.

**Eligibility restated at point of sale** (all four products):
> "NOTE: These licenses may ONLY be purchased by students/scholars at universities."

### 1.3 Commercial price

**No commercial price for the LIWC desktop application is published anywhere.** The `/buy` page's "Purchase
Commercial License" link does not go to a store — it goes to a marketing page,
<https://www.receptiviti.com/liwc>, which has a "Start the Conversation" contact form. The EULA directs
commercial enquiries to `sales@receptiviti.com`.

Receptiviti *API* pricing IS published — see §4.2. But that is API access, not a desktop-app license. **I could
not determine whether Receptiviti even sells a commercial license for the LIWC-22 desktop binary at all, at
any price.** The FAQ language ("Non-academic rights are held by Receptiviti, Inc.") suggests they hold the
rights, but no product page for a commercial desktop license exists. This requires contacting the vendor.

### 1.4 Site / network licensing (FAQ only)

Source: <https://www.liwc.app/help/faq>

The FAQ confirms network/university-wide licenses exist, that pricing depends on the number of concurrent
users, and that IT coordinates setup with LIWC. **No price is published.** Bulk academic discounts are
"automatically applied at checkout," with tiers "subject to change."

### 1.5 Seat and activation mechanics (FAQ)

These matter for any automation plan, because they cap how many machines/CI runners you could ever use:

- Each license includes **"2 separate, concurrent activations"** — either one machine with two users, or two
  machines with one copy each.
- **Deactivation cap:** each serial number permits **"3 deactivations/reactivations under different
  users/devices"**, regardless of how many licenses were purchased. Verbatim: *"it is not possible to deactivate
  your installations in order to switch devices/users in perpetuity."* Ten licenses = up to 20 activations, but
  still only 3 swaps.
- Bulk purchases share **one serial number** (5 licenses = 1 serial good for 10 activations).
- License term **"begins at the time of purchase"**, not at activation: a 1-year license bought Jan 1 expires
  Dec 31 "regardless of when you activated your copy."

**Inference (flagged as inference):** the 3-swap lifetime cap makes ephemeral/containerized CI activation
practically impossible even setting the license terms aside, since each new container would consume a swap.

---

## 2. THE CRUX — WHAT THE LICENSE ACTUALLY PERMITS

### 2.1 The LIWC-22 EULA, in full

Source: <https://www.liwc.app/help/eula>, dated **April 19, 2024**. Retrieved verbatim via `curl` + HTML strip
(WebFetch declined to reproduce it verbatim, so I fetched the raw HTML). Full text preserved below, paragraph
by paragraph, because every paragraph is load-bearing.

> "The downloadable LIWC program includes the actual LIWC software and the LIWC-22, LIWC2015, LIWC2007, and
> LIWC2001 dictionaries. By installing and using the LIWC program, you and Pennebaker Conglomerates, Inc. (PCI)
> agree to the following:"

> "All of the data you analyze on your computer will not be shared in any form with PCI. After purchasing LIWC,
> the only internet connection between your copy of LIWC and PCI will be in validating your license code. The
> only identifiable information kept with PCI will include your name, email, and billing information that you
> shared when purchasing the program. All credit card information is destroyed once payment is made. Your
> personal information will not be shared with nor sold to other entities."

> "The LIWC program is supplied as is. Our lawyer – who has a fondness for very big words and complex sentences
> – has asked that we put in all of the following: Pennebaker Conglomerates Inc disclaims all warranties,
> expressed or implied, including, without limitation, the warranties of merchant ability and of fitness for any
> purpose. Neither Pennebaker Conglomerates Inc. nor anyone else who has been involved in the creation,
> production or delivery of this product assumes any liability for damages, direct or consequential, which may
> result from the use of the software."

> "You may not share or redistribute the LIWC application or any of its components with anyone or use LIWC for
> the benefit of any outside party."

> "The LIWC program is to be used for academic purposes only by non-commercial organizations such as schools or
> universities. LIWC is to be used for academic research that does not earn revenue, and your research also
> cannot be in collaboration with any commercial entities."

> "Commercial licenses are available and must be purchased separately. The commercial licenses for the LIWC
> program are granted by Receptiviti Inc. Questions about commercial licenses should be directed to
> sales@receptiviti.com. If you are downloading the LIWC program for use by any organization other than a school
> or university, you should assume your use is commercial and must therefore contact Receptiviti Inc. to obtain a
> commercial license. You should not assume your use is non-commercial simply because you are not selling access
> to the LIWC program or a product or service built around the LIWC program or because you have some other
> definition of "non-commercial use" in mind. If you have any questions as to whether your use is non-commercial
> or commercial, you should assume your use is commercial, and the onus is on you to ask for permission from
> Receptiviti before using the LIWC program."

> "This is not free software. On purchase of the LIWC program, you receive a unique serial number which grants
> you a non-exclusive, non-transferable license to install and use the LIWC program and documentation on up to
> two computers per single-user license, or the number of computers stated on a multi-user license."

> "The software is licensed to you for a fixed duration as specified at the time of purchase (e.g., 30 days, 1
> year, 3 years). You may use the software only during the valid license period and within the scope of the terms
> agreed upon. Any attempt to use the software beyond the expiration of your license, including but not limited
> to modifying, manipulating, or circumventing the licensing or validation procedures to extend usage, is
> strictly prohibited and constitutes a violation of this agreement."

> "You are not allowed to modify, reverse engineer, decompile, disassemble or use for any derivative works the
> LIWC program or any of the LIWC components for any purpose. You may not share the LIWC program with anyone
> outside your lab group or use the LIWC program for the benefit of any outside party. If you want to perform any
> research or process data for an outside party that is not part of an academic or educational setting, that is a
> commercial use. As such, you must contact Receptiviti to obtain a commercial license. Pennebaker Conglomerates
> Inc. reserves all rights not expressly granted to you in this End User License Agreement. The onus is on you to
> ensure that you comply with this End User License Agreement and all of its restrictions. If you have any
> concerns about whether or not you will be in compliance, please ask us in advance."

> "April 19, 2024"

### 2.2 Forensic answers to the five sub-questions

#### (a) Does any license permit EMBEDDING LIWC in a product?

**Academic license: NO.** Two clauses bear directly:

> "You may not share or redistribute the LIWC application or any of its components with anyone or use LIWC for
> the benefit of any outside party."

> "You are not allowed to modify, reverse engineer, decompile, disassemble or use for any derivative works the
> LIWC program or any of the LIWC components for any purpose."

Shipping LIWC inside a product distributes "the LIWC application or any of its components." The EULA also
pre-empts the obvious rationalisation:

> "You should not assume your use is non-commercial simply because you are not selling access to the LIWC
> program **or a product or service built around the LIWC program**..."

That phrase — "a product or service built around the LIWC program" — is the exact shape of the proposed
brand-voice tool, and the EULA names it as commercial.

**Commercial license: UNKNOWN.** No commercial license text for the desktop app is published. Would require
contacting `sales@receptiviti.com`.

#### (b) Automated / batch / programmatic invocation?

**Academic license: YES, explicitly and enthusiastically — but only for academic users.** This is the one
surprising permission. LIWC-22 ships a CLI expressly designed for pipeline integration
(<https://www.liwc.app/help/cli>):

> "Academic licenses for LIWC-22 come with a brand new command line interface (CLI) ... The CLI makes it easy
> for users to integrate their LIWC analyses into their typical workflow and analytic pipelines. For example, it
> is now possible to run LIWC analyses directly from Python or R."

But note the gate at the top of the same page:

> "NOTE: The Command Line Interface for LIWC-22 is only available to academic users."

**So: programmatic invocation is permitted, but only in the scenario where the commercial purpose is
forbidden.** The two permissions are disjoint. This is the central structural trap.

**Also note:** the CLI is available to academic users; a headless license-validation server
(`LIWC-22-license-server`) is explicitly provided for "a remote server, HPC environments, etc." So the vendor
has anticipated and blessed server-side batch use — for academics.

#### (c) Redistributing the dictionary file?

**NO, unambiguously.** The EULA's first sentence defines the dictionaries as part of the program:

> "The downloadable LIWC program includes the actual LIWC software and the LIWC-22, LIWC2015, LIWC2007, and
> LIWC2001 dictionaries."

and then:

> "You may not share or redistribute the LIWC application **or any of its components** with anyone."

The dictionaries are components. There is no separate dictionary clause and no carve-out. Additionally the
dictionary repository is gated: <https://www.liwc.app/dictionaries> requires a serial number to log in, and
states *"The LIWC dictionary repository is only available for academic users."*

Corroboration from a third party: the MIT-licensed `liwc` PyPI package's own description says *"The LIWC
lexicon is proprietary, so it is not included in this repository, but this Python package requires it. The
lexicon data can be acquired (purchased) from liwc.net"* (<https://pypi.org/pypi/liwc/json>). The tooling
ecosystem treats the dictionary as non-redistributable.

#### (d) Analysing text on behalf of third-party clients?

**NO — this is called out by name and defined as commercial.** Verbatim:

> "If you want to perform any research or **process data for an outside party** that is not part of an academic
> or educational setting, **that is a commercial use.** As such, you must contact Receptiviti to obtain a
> commercial license."

and reinforced twice by:

> "...or use LIWC for the benefit of any outside party."

The FAQ extends this even to academics moonlighting: *"Academics doing consulting or advising work also need a
commercial license."*

#### (e) Commercial use of the OUTPUT scores?

**AMBIGUOUS on the LIWC academic EULA — and this ambiguity matters.** The LIWC-22 EULA contains **no clause
that mentions the output, the scores, or the results at all.** It restricts the *program*, its *components*,
and the *purpose of use*. It does not assert ownership of, or restrict downstream use of, the numbers LIWC
produces.

However, the restriction bites one level up: since the *use* must be "academic research that does not earn
revenue," you cannot lawfully *generate* the scores for a commercial purpose in the first place under the
academic license. So the output question is moot on the academic path — the generation is already prohibited.

**Flag:** I could not find any clause in the LIWC-22 academic EULA asserting rights over output scores. If that
matters to a decision, it should be confirmed with the vendor in writing, because the *Receptiviti* agreement
takes the opposite approach and restricts Scores heavily (§4.6) — the contrast suggests the omission in the
LIWC EULA may be deliberate, or may simply be an older document that predates the concern. **This is
inference, not established fact.**

### 2.3 The "assume you are commercial" burden-shifting clause

Worth isolating, because it changes the risk calculus. The EULA explicitly shifts the burden of proof onto the
licensee and instructs them to resolve ambiguity *against* themselves:

> "If you have any questions as to whether your use is non-commercial or commercial, **you should assume your
> use is commercial**, and **the onus is on you** to ask for permission from Receptiviti before using the LIWC
> program."

> "The onus is on you to ensure that you comply with this End User License Agreement and all of its
> restrictions. If you have any concerns about whether or not you will be in compliance, please ask us in
> advance."

The FAQ adds that non-university use includes *"for-profit companies, non-profits, government agencies or
contractors, other research institutions"* — an extremely wide net that leaves essentially only enrolled
students and university employees inside the academic tier.

---

## 3. INTERFACES — CLI, BATCH, SDKs, OUTPUT FORMATS

### 3.1 Is there a CLI? YES.

Source: <https://www.liwc.app/help/cli>, plus the vendor's own example scripts (§3.4) which are the most
precise documentation of the flags.

**Two binaries are installed and put on PATH automatically:**

> "By default, the LIWC-22 CLI and the LIWC-22 License Validatin Application [sic] are added to your OS
> environment when you install LIWC-22. This means that you should not need to add either to your "PATH"
> environment variable manually, and you should be able to call `LIWC-22-license-server` and/or `LIWC-22-cli`
> directly from your command line/terminal immediately following installation."

- `LIWC-22-cli` — the analysis CLI
- `LIWC-22-license-server` — headless license validation daemon, "released with v1.10.0 and later"

**Hard prerequisite (a real operational constraint):**

> "In order to call the LIWC-22 CLI, you must first run one of the two following applications: The LIWC-22
> desktop application ... [or] The LIWC-22 license validation application"

The example scripts triple-emphasise this (the comment is literally repeated three times in the source):

> `# Make sure that you have either the LIWC-22 GUI or LIWC-22-license-server running in the background —`
> `#     it is required for the CLI to function correctly :)`

So the CLI is **not** a standalone binary: it requires a companion licensed process alive in the background.
Any embedding design must account for a sidecar daemon plus phoning home for license validation.

### 3.2 Exact invocation syntax and flags

The help page documents `--mode` and one full example; the vendor's Python example script documents the rest.
Consolidated flag list (every flag below appears verbatim in a source I opened):

| Flag | Short | Meaning | Source |
|---|---|---|---|
| `--mode` | `-m` | Analysis mode. `wc` = "word count" (the LIWC analysis). | help/cli |
| `--help` | — | Per-mode help: `LIWC-22-cli --mode wc --help` | help/cli |
| `--input` | — | Input path: a folder of texts, a single file (CSV), or the literal `console` | help/cli + .py |
| `--output` | — | Output path, or the literal `console` for stdout | help/cli + .py |
| `--dictionary` | — | `LIWC2001` \| `LIWC2007` \| `LIWC2015` \| `LIWC22`, **or an absolute path to an external `.dicx`/`.dic`** | .py example |
| `--row-id-indices` | — | 1-based column index/indices holding row identifiers (CSV input) | .py example |
| `--column-indices` | — | 1-based column index/indices holding the text to analyze (CSV input) | .py example |
| `--console-text` | — | The literal text to analyze when `--input console` | .py example |

**Verbatim example from the help page (folder in, CSV out):**

```
LIWC-22-cli --mode wc --input "C:/Users/Ryan/Ryan's Embarrassingly Bad Poetry/texts" --output "C:/Users/Ryan/Ryan's Embarrassingly Bad Poetry/results/LIWC-22 Results.csv"
```

**Verbatim examples from `LIWC-22-cli_Example.py`** (see §3.4 for URL):

```python
cmd_to_execute = ["LIWC-22-cli", "--mode", "wc", "--input", inputFolderTXT, "--output", outputLocation]

cmd_to_execute = ["LIWC-22-cli", "--mode", "wc", "--dictionary", liwcDict,
                  "--input", inputFolderTXT, "--output", outputLocation]

cmd_to_execute = ["LIWC-22-cli", "--mode", "wc", "--input", inputFileCSV,
                  "--row-id-indices", "1", "--column-indices", "2", "--output", outputLocation]

cmd_to_execute = ["LIWC-22-cli", "--mode", "wc", "--input", "console",
                  "--console-text", inputString, "--output", outputLocation]
```

**Modes:** only `wc` is documented by name. The help page says the CLI supports *"most LIWC-22 analyses
(including LIWC, MEM, Contextualizer, and more)"* but **the exact mode strings for MEM / Contextualizer / LSM /
Narrative Arc are UNKNOWN** — they live only in the per-mode `--help` output, which requires an installed,
licensed copy. **No macOS-specific example is given anywhere**, and the only complete examples use Windows
paths; macOS invocation is presumably identical but is **not documented**.

**Runtime note (observed in the example script's captured console output):** the CLI prints
`Picked up JAVA_TOOL_OPTIONS: -Dfile.encoding=UTF-8` — so **the CLI is a JVM application** (inference from
that log line, but a strong one). Relevant to packaging/footprint if embedding were ever licensed.

### 3.3 Documented file-in / CSV-out batch mode? YES.

- **Input formats (LIWC Analysis, from <https://www.liwc.app/help/liwc>):** *"LIWC-22 is able to read texts
  contained in separate .txt, MS Word, or PDF files ... if you have all of your texts in a single spreadsheet
  (CSV or MS Excel), the same analysis can be performed."* The local manual adds RTF and `.docx`
  (`LIWC-22Manual-DevelopmentandPsychometrics.txt` lines ~102-107).
- **Output formats:** CSV (primary), **newline-delimited JSON (`.ndjson`)**, and **raw JSON to stdout**. The
  manual (line ~117) states output *"can be exported in several formats of your choosing, including
  spreadsheets (e.g., CSV for MS Excel), a newline-delimited JSON, and so on."* The Python example demonstrates
  both `.ndjson` output and `--output console` returning a parseable JSON line:

```python
results = subprocess.check_output(cmd_to_execute, shell=True).strip().splitlines()
results_json = json.loads(results[1])
```

**Batching guidance (performance, from help/cli) — matters for cost modelling:**

> "For the best performance, we recommend calling upon the CLI to analyze text in as large of batches as
> possible. ... such an approach [one call per text] will incur considerable overhead and, additionally, will not
> take advantage of LIWC-22's optimized word counting engine. ... batches of 1,000 texts will ultimately process
> exponentially faster (on a per-text basis) than batches of 100 texts."

Observed throughput from the vendor's own captured console output in the example script: 2,737 CSV rows /
5.40M words processed to 100% in a single call; and a folder run showing "Number of Texts Analyzed: 1304; Total
Words Analyzed: 2.62M" at 47.75%. **No wall-clock timings are given, so throughput per second is UNKNOWN.**

### 3.4 Python / R packages, SDK, local HTTP API?

- **There is NO official Python package and NO official R package.** What exists is two *example scripts* in
  personal GitHub repos of the LIWC-22 manual's lead author (Ryan L. Boyd), linked from the help page:
  - <https://github.com/ryanboyd/liwc-22-cli-python/blob/main/LIWC-22-cli_Example.py> (dated 2022-03-17)
  - <https://github.com/ryanboyd/liwc-22-cli-r/blob/main/LIWC-22-cli_Example.R> (dated 2023-03-03)
  Raw content fetched successfully. **The GitHub API returned no metadata for these repos from this machine, so
  I could not verify their license, stars, or last-push date. Their license status is UNKNOWN.**
  The recommended pattern is `subprocess.call(...)` in Python and `shell()`/`system()` in R.
- **The R script warns:** `shell()` "might not work on your system, depending on your OS ... You may instead
  need to use the `system()` function."
- **R-specific gotcha (verbatim from help/cli):** *"most command lines/terminals have a limit on the number of
  characters that can be used in a single line. This means, for example, that you can not pass a 10,000-word
  text to your command line."*
- **Local HTTP API: NO.** The only local server is `LIWC-22-license-server`, which is a license validator, not
  an analysis endpoint. **No documented local HTTP analysis API exists.** (Whether the license server exposes
  an undocumented HTTP port is UNKNOWN and probing it would require an installed copy — and note that
  "modifying, manipulating, or circumventing the licensing or validation procedures" is prohibited by the
  EULA.)
- **The home page claims** the desktop app *"also connects with Python and R while relying on the LIWC
  processing engine"* — this refers to the subprocess pattern above, not to a package.

### 3.5 The full LIWC-22 output variable set

Captured verbatim from the vendor's Python example script (the result of `--mode wc` on a 20-word string). This
is the definitive public list of LIWC-22 output column names — useful for schema design regardless of which
path is chosen:

```
Segment, WC, Analytic, Clout, Authentic, Tone, WPS, BigWords, Dic,
Linguistic, function, pronoun, ppron, i, we, you, shehe, they, ipron, det, article,
number, prep, auxverb, adverb, conj, negate, verb, adj, quantity,
Drives, affiliation, achieve, power,
Cognition, allnone, cogproc, insight, cause, discrep, tentat, certitude, differ, memory,
Affect, tone_pos, tone_neg, emotion, emo_pos, emo_neg, emo_anx, emo_anger, emo_sad, swear,
Social, socbehav, prosocial, polite, conflict, moral, comm, socrefs, family, friend, female, male,
Culture, politic, ethnicity, tech,
Lifestyle, leisure, home, work, money, relig,
Physical, health, illness, wellness, mental, substances, sexual, food, death,
need, want, acquire, lack, fulfill, fatigue, reward, risk, curiosity, allure,
Perception, attention, motion, space, visual, auditory, feeling,
time, focuspast, focuspresent, focusfuture,
Conversation, netspeak, assent, nonflu, filler,
AllPunc, Period, Comma, QMark, Exclam, Apostro, OtherP
```

(118 keys as printed. Note `Dic` = percent of words captured by the dictionary — a useful coverage diagnostic.)

**How the numbers are computed** (<https://www.liwc.app/help/liwc>):
> "Most of the LIWC output variables are percentages of total words within a text. For example, imagine you
> have analyzed a blog and discover that the Positive Emotions (emo_pos) number was 4.20. That means that 4.20
> percent of all the words in the blog were positive emotion words."
> "A few LIWC variables are calculated differently from the others: word count (WC), words per sentence (WPS),
> and the summary measures."

**Summary measures are proprietary but reconstructible:**
> "LIWC-22 contains four summary measures: Analytical Thinking, Clout, Authenticity, and Emotional Tone. Each
> of the summary measures are algorithms derived from various LIWC variables based on previous empirical
> research. The numbers are standardized scores that have been converted to percentiles (based on the area under
> a normal curve) ranging from 1 to 99. **Although the algorithms are proprietary, you can compute them by going
> to the research articles on which they are based.**"

That last sentence is significant for a build-your-own path: the vendor itself points to the published papers
as the route to the formulas (Pennebaker et al. 2014 for Analytic; Kacewicz et al. 2014 for Clout; Newman et
al. 2003 for Authenticity; Cohn et al. 2004 cited for Tone).

**Summary measures can be missing:**
> "you may find that several summary measures are not computed for a given text if it lacks the necessary
> information. For instance, consider a text containing only the word "Stop." ... LIWC-22 considers this data as
> missing rather than providing an inaccurate score."

---

## 4. IS THERE AN OFFICIAL CLOUD API? — RECEPTIVITI

### 4.1 Relationship to LIWC

Source: <https://www.receptiviti.com/liwc> and
<https://docs.receptiviti.com/frameworks/proportional-frameworks/liwc>

> "Receptiviti operates as the commercial arm of LIWC (the academic offering)."

> "With LIWC's inventor, Dr. Jamie Pennebaker, as our co-founder and our team of linguistics, psychology, and
> technology experts..."

> "Receptiviti's science team has developed over 2,600 additional categories using the same validated
> methodology established in LIWC's original design. Some of these are made available to customers as
> proportion-based measures (like LIWC Extension), while others are used internally."

**There is no official LIWC-branded cloud API.** `liwc.app` offers no API; the only vendor-sanctioned network
path is Receptiviti.

### 4.2 Receptiviti pricing — ACTUAL PUBLISHED FIGURES

Source: <https://www.receptiviti.com/pricing> (fetched 2026-07-30). Verbatim bullets:

> "Web API starts at $500/month (expansion frameworks); Core frameworks $1,000 each"
> "Usage tiers: 250k, 1M, or 10M words/month"
> "Pricing scales with frameworks selected + word volume"
> "Container API pricing - contact us"

**Critical for this project: LIWC is a Core framework, i.e. the $1,000-each tier, not the $500 tier.**

> "Many organizations begin with one or both of our Core frameworks — Big Five Personality or LIWC & LIWC
> Extension."

Core Frameworks listed: "Flagship Package: Big 5"; "Foundational Science: LIWC & LIWC Extension".
Expansion Frameworks listed: Motivations Package, Emotions Framework, Interpersonal Package, DISC Personality,
Cognition Package, Toxicity.

**Commitment:**
> "Every Receptiviti engagement starts with a 3-month minimum commitment."

The ToU makes this a hard money obligation (§6(c)(iii)): *"you shall pay the Base Fee for each of the first
three months following the expiration of the Trial Period (the "Commitment Period"), notwithstanding any
earlier termination by you ... such aggregate Base Fee will be immediately due and payable."*

**AMBIGUITY FLAG:** the exact mapping of "$1,000 each" Core framework fee to the 250k/1M/10M word tiers is not
published. It is not stated whether $1,000/month buys the 250k tier with LIWC, or whether the framework fee and
the volume fee are additive. **The precise LIWC-inclusive monthly price is UNKNOWN** and must be quoted by
sales. Also, the FAQ states plainly: *"LIWC is not available via self-checkout, so you need to contact our
sales team to add the package to your plan."*

**Overages:** *"Receptiviti includes reasonable, pre-defined overage rates in every contract."* The ToU calls
this the "Additional Word Fee ... at the rate specified in the Plan Terms per additional word." **The actual
per-word overage rate is UNKNOWN (it lives in the Plan Terms).**

**Annual option:** *"annual subscriptions provide a single yearly word allotment, which allows greater
flexibility between projects."*

**Free trial (two different definitions found — flagging the discrepancy):**
- docs FAQ: *"a free 10-day trial ... During the trial period you can select among a limited group of
  frameworks."*
- ToU §6(a), which is the binding one and is stricter: *"until the earlier of: (a) ten (10) days ... or (b) the
  analysis of 100,000 words."*
- Trial auto-converts: *"Your trial will expire 10 days after you sign up, at which point you will
  automatically convert to the fee-based plan that you signed up for."* Cancelling requires ≥3 days notice or
  incurs "an administrative fee."

### 4.3 Endpoints, auth, limits — from the actual OpenAPI spec

I located and downloaded the machine-readable spec (found by grepping the Docusaurus bundle
`/assets/js/main.3bf4342a.js` for the Scalar config): **<https://docs.receptiviti.com/api/v2.openapi.yaml>**
(`openapi: 3.1.1`, `info.title: Receptiviti API`, `info.version: 2.0.0`, 884 lines).

**Server:** `https://api.receptiviti.com/v2`

**Auth:** HTTP Basic. `securitySchemes.basicAuth: {type: http, scheme: basic}`, applied globally via
`security: [{basicAuth: []}]`. API Key = username, API Secret = password. From getting-started:
`requests.post(url, auth=(api_key, api_secret), data=data)` and
`curl -u <YOUR_API_KEY>:<YOUR_API_SECRET>`.

**Complete endpoint list (v2, verbatim from the spec's `paths`):**

| Method | Path | Summary (verbatim) |
|---|---|---|
| GET | `/ping` | Test API authentication |
| POST | `/analyze/{context}` | Analyze text using a Receptiviti norming context |
| POST | `/analyze/custom/{customContext}` | Analyze text using a custom norming context |
| POST | `/sandbox/{context}` | Sandbox to simulate calling /analyze/{context} |
| GET | `/norming` | Get a list of available norming contexts |
| GET | `/norming/custom` | (list custom norming contexts) |
| POST | `/norming/custom` | (create custom norming context) |
| — | `/norming/custom/{customContext}/one` | (custom norming pass one) |
| — | `/norming/custom/{customContext}/two` | (custom norming pass two) |
| DELETE | `/norming/custom/{customContext}` | (delete custom norming context) |
| GET | `/usage` | Get account usage statistics |

**Parameters:**
- `context` (path, required): *"The context name. Must be either spoken or written."* Example: `"written"`.
- `customContext` (path): *"Must be a valid custom norm name that you have created and is saved in your
  account."*
- `output` (query): `enum: [json, csv]`, `default: "json"` — **CSV output is natively supported.**

**Request body:** an **array** of `sample` objects. Schema: `{request_id?: string, text: string}` with `text`
required. Example: `{ "request_id": "req-1", "text": "This is some text to analyze..." }`

**IMPORTANT INCONSISTENCY:** the spec's `sample` schema uses the field name **`text`**, but every code example
in the getting-started docs uses **`content`** (`'content': 'my text sample....'`, and the legacy v1 docs also
use `content`). **I could not determine which field name the live v2 endpoint actually accepts** — this needs
an actual API key to resolve. Flagging as a real integration gotcha.

**Bulk:** there is no separate bulk endpoint in v2 — the same `/analyze/{context}` takes an array. (v1 had
`POST /v1/score/bulk`, now deprecated: *"the score endpoint is deprecated and is not recommended for new users
of the Receptiviti API as of late 2022."*) The marketing page describes it as: *"Send multiple text samples in
a single POST call to the bulk endpoint. All scores are returned in one synchronous response — no polling or
job management required."*

**Rate limits and size limits (verbatim):**
- Payload: HTTP 413, `"code": "request_body_too_large"`, `"message": "Request body exceeds maximum allowance of
  10MB"`.
- Rate: HTTP 429, `"code": "account_rate_limit_exceeded"`, `"message": "Rate limit exceeded. Retry in
  542.587995ms."` — **note the spec does NOT state the numeric requests-per-second limit for v2.**
- docs FAQ: *"Each API request must not exceed 10MB in total payload size ... you may include up to 1,000
  individual texts within that 10MB limit."*
- **Legacy v1 documented an explicit rate:** *"Limited to 10 requests per second per user"* (plus 10MB / 1,000
  objects). **Whether 10 req/s still applies in v2 is UNKNOWN** — v2 docs omit the number.

**Trial-request warning in the spec (verbatim, appears on both analyze endpoints):**
> "⚠️ Any use of `Test Request` while authenticated will count against your word count allotment in the current
> cycle."

**`/usage` response fields:** `word_limit`, `words_used`, `words_remaining`, `percent_used`, `start_date`,
`end_date`. Example shows `"word_limit": 250000` — consistent with the published 250k entry tier.

**Latency claim (marketing, unverified):** *"receive structured psychological measurement across 200+
dimensions ... in under 65ms"*. **I could not verify this.**

**Determinism claim (marketing):** *"Deterministic output — the same text always returns the same scores."*

### 4.4 Framework / measure names returned — AND THE LIWC15-vs-LIWC22 PROBLEM

**This is the most decision-relevant technical finding in this document.**

The v2 spec's `analysis` schema enumerates the top-level response objects. Verbatim keys and descriptions:

| Response key | Description (verbatim from spec) |
|---|---|
| `response_id` | The Receptiviti-defined UUID for this analysis |
| `request_id` | The optional user-defined ID for this analysis |
| `norming` | The norming context used for the analysis |
| `version` | The API version code |
| `summary` | High-level details about the sample, such as word count |
| `big_5` | Big 5 scores |
| `social_dynamics` | Social Dynamics scores |
| `drives` | Drives scores |
| `cognition` | Cognition scores |
| `temporal_and_orientation` | Temporal and Orientation scores |
| `sallee` | SALLEE scores |
| `sparse_sallee` | Sparse SALLEE scores |
| **`liwc15`** | **LIWC15 scores** |
| `liwc_extension` | LIWC Extension scores |
| `disc_dimensions` | DISC Dimensions scores |
| `needs` | Needs scores |
| `values` | Values scores |
| `interpersonal_circumplex` | Interpersonal Circumplex scores |
| `beta` | Beta scores |

**`grep -i liwc v2.openapi.yaml` returns only `liwc15` and `liwc_extension`. There is no `liwc22` key
anywhere in the v2 OpenAPI specification.**

Corroborating evidence pointing the same way — the LIWC framework doc's example response
(<https://docs.receptiviti.com/frameworks/proportional-frameworks/liwc>) uses a key `"liwc"` whose child fields
are **LIWC2015-era names, not LIWC-22 names**: `positive_emotion_words`, `negative_emotion_words`,
`anxiety_words`, `anger_words`, `sad_words`, `perceptual_processes`, `see`/`hear`/`feel`,
`biological_processes`, `informal_language`, `netspeak`, `assent`, `nonfluencies`, `filler_words`,
`differentiation`, `relativity`, `personal_concerns`. Compare with the LIWC-22 CLI output in §3.5, which uses
`emo_pos`, `emo_neg`, `emo_anx`, `emo_anger`, `emo_sad`, `Perception`, `visual`/`auditory`/`feeling`,
`Physical`, `Conversation`, `differ`, `Lifestyle`. **These are two different taxonomies.** The API doc's
example is the 2015 taxonomy.

The same doc also states the category counts side by side:
> "LIWC 2015 classifies language into 94 psychologically-relevant categories, and LIWC22 has expanded that
> number to 102."

and describes the dictionary as *"approximately 6,400 words, word stems, and select emoticons"* — whereas the
LIWC-22 manual states the LIWC-22 internal dictionary is *"composed of over 12,000 words, word stems, phrases,
and select emoticons"* (local corpus, `LIWC-22Manual-DevelopmentandPsychometrics.txt` line ~205). **6,400 is
approximately the LIWC2015 dictionary size, not LIWC-22's.**

**CONCLUSION (marked as strong inference, not vendor confirmation):** the public Receptiviti v2 documentation
consistently describes and schematises **LIWC2015**, not LIWC-22. Whether Receptiviti serves LIWC-22 at all —
under a different framework name, a different plan, or a newer undocumented key — **I could not determine from
public pages.** If the brand-voice tool's requirement is specifically LIWC-22 categories (e.g. `socbehav`,
`prosocial`, `polite`, `moral`, `curiosity`, `allure`, `wellness`, `illness`, `substances`, `mental`, which are
LIWC-22 additions absent from LIWC2015), **this is a hard question to put to Receptiviti sales in writing
before signing anything.**

**Additional confirmed divergence — API vs desktop are NOT numerically identical.** The docs devote a whole
table to it, headed *"LIWC API vs LIWC Academic Desktop Processing Differences: What to Expect."* Verbatim
differences:

| Feature | API Behavior | Desktop Behavior |
|---|---|---|
| URLs | "Counts the URL as a unit, but does not analyze the words or punctuation inside it." | "Counts both punctuation and words within the URL." |
| Hashtags | "Counts `#` under `OtherP`. Attempts to split the following word unless it matches a dictionary entry exactly." | "Doesn't count `#` under `OtherP`. Only scores the word if it matches the dictionary as a whole." |
| Numbers with Punctuation | "Treats punctuated numbers as a single item. E.g., `20,000.00` = one number." | "Counts each part separately (e.g., 20,000.00 = three numbers)." |
| Parentheses | "adds 1 to `OtherP` for a pair like `(some text)`." | "adds 2 to `OtherP` for `(some text)`." |
| Dictionary Bigrams | "Counts each word in a bigram (e.g., "each other") separately." | "Treats dictionary bigrams as one token, affecting word and six-letter word counts." |
| Titles (Mr., Ms.) | "Counts both with and without periods as words and doesn't trigger sentence breaks." | "Period titles cause a sentence break." |
| OtherP Category | "Recognizes more symbols (including mathematical ones)." | "Fewer symbols are assigned to this category." |
| Ellipses (...) | "Groups all ellipsis forms under `OtherP` as a single unit." | "Treats `...` as separate punctuation unless encoded as a true ellipsis." |
| Hyphens & Apostrophes | "Always splits on hyphens and apostrophes to count words independently." | "Does not split, potentially causing proportional measures > 1." |

Receptiviti's own FAQ understates this as *"minor differences in the way they count words."* The table above is
not minor for a tokenization-sensitive tool. **Note the last row: the desktop app can produce proportional
measures greater than 1.**

**Scale note:** *"LIWC measures will range between 0 and 1"* on the API — whereas the desktop CLI emits
percentages (0-100), as seen in §3.5 where `Dic: 100` and `function: 70`. Any switch between paths requires a
scale conversion.

**Minimum word counts (docs/overview/word-count-guidelines):**

| Framework | Bare Minimum Word Count |
|---|---|
| Personality - Big 5 | 350 |
| Drives / Cognition / Social Dynamics / Needs and Values / DISC / Interpersonal Circumplex / Fast and Slow Thinking | 350 |
| LIWC (Summary Variables) | 50-200 |
| LIWC (Linguistic Dimensions) | 50-200 |
| LIWC (Other Grammar) | 50-200 |
| LIWC (Psychological Processes) | 200 |
| LIWC Extension | 200 |
| Emotions (SALLEE) | 1 |
| Temporal and Orientation | 200 |
| Toxicity | 10 - 20 |

> "At word counts below the minimum requirement (even as low as a single word), proportional scores remain
> accurate, reflecting the proportion of relevant words in the analyzed text, but offer limited
> interpretability."

### 4.5 Data retention and privacy

Source: <https://www.receptiviti.com/privacy>

> "Receptiviti only retains the language sample for a few seconds while it is being analyzed, after which the
> sample is immediately, automatically and permanently deleted."

> "Data that is submitted by you for analysis by the API is not stored or saved by the API. Submitted data
> temporarily exists in RAM during the analysis process and is discarded immediately and automatically once
> analysis is complete. Data you submit to the API is never saved to persistent storage or logged. Word count
> metadata is retained solely for the purpose of tracking your account usage of the API. All requests to the API
> are encrypted between the user and Receptiviti's infrastructure using TLS encryption. For account metadata,
> objects are encrypted using server-side encryption with either Amazon S3-managed keys (SSE-S3) or customer
> master keys (CMKs) stored in AWS Key Management Service (AWS KMS)."

docs FAQ: *"Q: Does Receptiviti store my data? A: No. And no human can or will ever read the text that you
send to the API."*

**Data residency:** *"Receptiviti stores data in the United States."* and *"The Personal Information Receptiviti
collects is maintained in Canada and the United States."* Transfers use *"the European Commission's Standard
Contractual Clauses."*

**⚠️ MAJOR JURISDICTIONAL RESTRICTION — this is easy to miss and could be disqualifying.** From the Terms of
Use, second paragraph:

> "The API is not intended to be used by or in relation to the personal information of persons in the State of
> California or in the European Union or European Economic Area, or with or in relation to personal information
> relating to persons in those locations ("Restricted Areas")."

And this is elevated into a warranty you make on sign-up:

> "REPRESENT AND WARRANT THAT YOU HAVE THE RIGHT, POWER, AND AUTHORITY TO ENTER INTO THIS API AGREEMENT,
> INCLUDING WITHOUT LIMITATION THAT YOU WILL NOT AND DO NOT INTEND TO USE OR ACCESS THE API IN ANY MANNER
> RELATED TO THE RESTRICTED AREAS"

**Flag:** For any EU/EEA- or California-touching product this is a direct conflict, and it is a *representation
and warranty*, not merely a disclaimer. It appears to be squarely relevant to a brand-voice tool operating in
or on content from those regions. Needs legal review and a written vendor answer.

**Containerized option (removes the transmission concern, not the licence concerns):**
> "in addition to the web-based API, we also offer a containerized, Dockerized version of the API that can be
> installed within your technology environment."
> "Run the API inside your own environment. No data leaves your infrastructure. HIPAA-ready."
Container pricing is "contact us" — **UNKNOWN**.

### 4.6 Receptiviti Terms of Use — the restrictive clauses (THE CRUX FOR THE API PATH)

Source: <https://www.receptiviti.com/terms-of-use>, **effective April 13, 2026**. Note the transition regime:

> "For customers who subscribed before April 13, 2026, the Terms of Use effective September 1, 2021 apply:
> https://www.receptiviti.com/terms-of-use-2021-09-01
> For customers who subscribed on or after April 13, 2026, the Terms of Use effective April 13, 2026 apply"

Since a new subscription today falls under the April 2026 terms, those are the operative ones. (**I did not open
the 2021 version; its contents are UNKNOWN.** Given the tightened AI-related language in the 2026 version, they
likely differ materially — inference.)

**Key definitions (verbatim):**

> "(o) "Scores" means the numerical outputs generated through the API for one or more measures within a
> Framework."

> "(p) "Derivative Scoring System" means any model, algorithm, process, or system that is trained, tuned, or
> evaluated using the Scores or other output of the API and that is capable, whether directly or indirectly, of
> producing the same or substantially similar scores, measures, classifications, or outputs as the API without
> continued access to the API."

> "(t) "Your Applications" means software applications that rely upon or are developed by relying upon the API."

**License grant (§2) — narrow, revocable, internal-use-shaped:**

> "we hereby grant you a limited, revocable, non-exclusive, non-transferable, non-sublicensable license during
> the term of this API Agreement to: (a) use the API solely for your internal business purposes in developing
> Your Applications that will communicate and interoperate with the API, and external marketing efforts directly
> related to such applications"

> "You acknowledge that there are no implied licenses granted under this API Agreement. We reserve all rights
> that are not expressly granted."

> "You hereby agree that Your Applications require a license pursuant to this API Agreement, and, for clarity,
> software applications developed by relying upon the API (for example, by making repeated calls to the API to
> develop an algorithm or create a process) may not be used, sold, reproduced, copied, distributed, or otherwise
> exploited without a license."

**Use restrictions (§3) — the ones that bite a brand-voice product:**

> "(a) copy, modify, or create derivative works of the API, the Scores, or any other output of the API in whole
> or in part;"

> "(b) rent, lease, lend, sell, license, sublicense, assign, distribute, publish, transfer, or otherwise make
> available the API, the Scores, or any other output of the API, in whole or in part, except to the sole extent
> that Your Applications incorporate or rely upon the API in accordance with this API Agreement;"

> "(c) unless with our explicit written consent, train any artificial intelligence, machine learning or deep
> learning model (or create a dataset, documents, or information for the purpose of any of the foregoing, and
> such restriction including any active or passive scraping or reading of information or use of the API by a
> human or non-human user), reverse engineer, disassemble, decompile, decode, adapt, or otherwise attempt to
> derive or gain access to any software component, algorithm or use of an algorithm, dictionary, or any other
> proprietary feature of or trade secret related to the API, in whole or in part;"

> "For clarity and without limiting the foregoing, you may not use the API, the Scores, or any other output of
> the API to train, fine-tune, supervise, reward, evaluate, or otherwise create or improve any Derivative Scoring
> System, nor to reduce or eliminate Your ongoing need to access the API for the generation of such Scores."

> "(f) combine or integrate the API with any software, technology, services, or materials not authorized by the
> Company;"

> "(h) use the API, including in any of Your Applications, to replicate or attempt to replace the user
> experience or functionality of the API, or otherwise deliver a service, or create software, services, products,
> systems, methods or processes that are duplicative or a flow-through of the services of the API or that remove
> a person's or entity's (including Your) need for the API, including, without limitation, by extracting and/or
> reusing heuristics, thresholds or other operational learnings from outputs (including Scores) generated
> through the API;"

> "(i) perform, publish, or retain, or permit the performing, publishing, or retaining of, any benchmark or
> performance tests or analysis relating to the API, the Scores, or any other output of the API"

**The catch-all "General prohibition" (verbatim, in full):**

> "General prohibition: Without limitation to the foregoing restrictions, outputs of the API, including but not
> limited to Scores, may not be used in any manner that results in any model, system, process, workflow, policy,
> or operational decision-making capability being able to produce substantially similar classifications,
> outcomes, or actions, or otherwise approximate or substitute for the functional contribution of the API, in
> whole or in part, where such use reduces or eliminates your functional reliance on the API, regardless of
> whether such capability is achieved through direct training on the outputs, indirect use during evaluation, or
> any other analytical or operational use."

**The narrow safe harbour (verbatim, in full) — read this carefully, it defines the only compliant design:**

> "Permitted Conditioning Use: Notwithstanding the foregoing restrictions, you may use the Scores as external
> input features, conditioning variables, or control signals in downstream systems or models, provided that:
> i. such systems do not reproduce or approximate the scoring logic of the API;
> ii. the Scores are not used as ground-truth labels or supervisory targets; and
> iii. continued access to the API is required to generate or obtain such Scores."

**Interpretation for a brand-voice tool (marked INFERENCE):** the safe harbour permits calling the API at
runtime and feeding scores forward as live features. It appears to prohibit: (1) computing brand-voice norms or
thresholds from a corpus of API scores and then shipping those thresholds (§3(h) "extracting and/or reusing
heuristics, **thresholds** or other operational learnings"), (2) using API scores as labels to train your own
scorer (§3(c) and (ii)), and (3) any design where the tool keeps working after the subscription lapses (§(iii)
and the "reduces or eliminates your functional reliance" test). **Retaining benchmarks is separately prohibited
by §3(i)** — which bears directly on any published or internal comparison of LIWC-vs-alternatives. This is my
reading, not a legal opinion; a lawyer must read §3 against the actual product design.

**Termination consequences (§12(d)-(e)) — destruction and certification:**

> "Upon termination of this API Agreement for any reason, all licenses and rights granted to you under this API
> Agreement will also terminate and you must cease using and you must destroy and permanently erase from all
> devices and systems you directly or indirectly control, all copies of the API, Company Marks, and all programs,
> models, algorithms, or otherwise that were generated or trained using the API, the Scores, or any other output
> of the API. ... For avoidance of doubt, any models, systems, or artifacts that function as a Derivative Scoring
> System shall be deemed to have been generated or trained using the API."

> "you shall promptly deliver to the Company a written confirmation that you have complied fully with your
> obligations under section 12(d) ... in the form attached to this agreement as Schedule A."

Also: *"this API Agreement will terminate immediately and automatically without any notice if you violate any
of the terms and conditions."*

**Liability cap (§11) — worth flagging for procurement:**

> "ANY DAMAGES, IN THE AGGREGATE, IN EXCESS OF $50"

i.e. Receptiviti's total liability to you is capped at fifty dollars.

**No support entitlement (§5):** *"This API Agreement does not entitle you to any support for the API."* And
Updates may break you: *"Updates may adversely affect how Your Applications communicate with the API. You are
required to make any changes to the Applications that you are required for integration as a result of such
Update at your sole cost and expense."*

**Publicity (§13(a)):** Receptiviti gets a licence to use your trademarks/logos "solely for the purposes of
identifying you as a customer," and you grant it by agreeing. Bidirectional, but note it is not opt-in.

### 4.7 Receptiviti developer resources

- Python and R packages exist and are official-ish: docs home advertises "Receptiviti API R package" and
  "Receptiviti API Python package"; the API page says *"Clean REST endpoints with Python and R packages.
  Postman-ready."* **I did not open the package repos, so their exact names, versions, and licenses are
  UNKNOWN.**
- A **CSV Upload Tool** exists in the dashboard: *"a basic user interface we provide where you can upload a CSV
  file of text to have it scored and returned as a separate CSV. This is an easy way for people with no
  programming experience to use the API."*
- A **Visualization UI** exists with charts including a Language Style Matching chart (so LSM is available on
  the commercial side too, at least in the UI).
- **Custom norming** is a first-class API feature (`/norming/custom`, two-pass: `.../one`, `.../two`). Context
  metadata example shows `min_word_count: 350`. Relevant for brand-specific baselines — and notably, custom
  norming is the *vendor-sanctioned* way to get brand-specific baselines without falling foul of the
  "thresholds" prohibition (inference).
- **HuggingFace:** receptiviti.com links to <https://huggingface.co/Receptiviti>. The HF API returned **0
  models** for `author=Receptiviti`, so there is no public model artifact there (or it is not exposed via the
  models endpoint). Nothing openly licensed found.
- `labs.receptiviti.com` and `dashboard.receptiviti.com` exist; **not opened (auth-gated).**

---

## 5. THE DICTIONARY FILE

### 5.1 Formats: `.dic` (legacy) and `.dicx` (LIWC-22)

From <https://www.liwc.app/help/liwc>:
> "you can load an external dictionary file from your computer, which can be in either the "old" LIWC dictionary
> format (.dic) or the newer LIWC-22 dictionary format (.dicx)."

From <https://www.liwc.app/help/workbench>:
> "the LIWC-22 Dictionary Workbench can read both old LIWC dictionary formats (e.g., LIWC2007 and LIWC2015
> dictionaries) as well as the new LIWC-22 dictionary format."

**One-way conversion** — local corpus, `LIWC-22Manual-DevelopmentandPsychometrics.txt` line 155 (footnote 1):
> "Note that the older LIWC dictionary format (.dic) can be converted into the newer format (.dicx) but the new
> cannot be converted into the old format."

### 5.2 Is the format documented?

**`.dic` — YES, fully, in the public LIWC2001 manual** (local corpus,
`Linguistic_inquiry_and_word_count_LIWC.txt`, lines 176-215). This is a complete, implementable spec. Verbatim:

> "External dictionaries must be plain text files set out in the following format."

```
%
1              I
2              me
3              my
4              we
5              us
6              our
7              singular
8              plural
9              possess
%
me             27
mine           379
my             379
myself         27
our            689
us             58
we'*           48
```

> "If your external dictionary includes category definitions, they must precede the dictionary and be enclosed
> between % delimiters as shown above. If your dictionary doesn't include category definitions, LIWC2001 will use
> the default internal categories. There must only be one category definitions per line beginning with the
> category number and followed by the category name separated from the number by space(s) and/or tab(s).
> LIWC2001 will accept up to 99 categories. Each number refers to the category to which each word is assigned.
> ... The dictionary list comprises one word or word-stem per line followed by a list of category numbers with
> which the word is associated. Again all elements in the line are separated by space(s) and/or tab(s)."

Independently corroborated by the MIT-licensed `liwc` PyPI package, which documents the same structure for
`LIWC2007_English100131.dic`:
```
%
1   funct
2   pronoun
[...]
%
a   1   10
abdomen*    146 147
about   1   16  17
```

**`.dicx` — NOT formally documented in any source I opened.** The LIWC-22 manual describes its *capabilities*
but not its byte layout:
> "For LIWC-22, we have completely rebuilt the text processing engine, including the flexibility of
> LIWC-formatted dictionaries. Dictionaries can now accommodate numbers, punctuation, short phrases, and even
> regular expressions. ... For example, "b4" is coded as a preposition and ":)" is coded as a positive tone
> word."
> "the underlying format of the LIWC-22 dictionary is considerably more flexible and dynamic than past versions"

**Inference (flagged):** the `x` suffix and the Workbench's spreadsheet-like word×category grid presentation
suggest `.dicx` may be a delimited/tabular format rather than the `%`-delimited `.dic`, but **I could not
verify this** — and note the EULA prohibits reverse engineering, so determining it empirically from a shipped
file would itself be a licensing question.

### 5.3 Can a user-supplied custom dictionary be run through LIWC? Can LIWC read third-party dictionaries?

**YES to both, and this is a first-class documented feature.**
- GUI: *"On the Dictionary tab, you will see a list of LIWC's internal dictionaries as well as any external
  dictionaries that you have previously used. ... you can load an external dictionary file from your
  computer."*
- CLI: `--dictionary "C:/Users/Ryan/Dictionaries/Personal Values Dictionary.dicx"` (from the vendor's Python
  example — the comment reads *"you can specify the absolute path to an external dictionary file that you would
  like to use, and LIWC will load this dictionary for processing"*).
- Dictionary Workbench: create from blank, from a built-in template, or by loading an external file; add
  rows (words) and columns (categories); automatic error flagging; "Check For Problems" tab.

**⚠️ IMPORTANT LIMITATION on custom dictionaries** (<https://www.liwc.app/help/liwc>):
> "Note that not all LIWC-22 dimensions are available when using a custom dictionary; for example, calculation
> of the "Analytic Thinking" summary measure relies on LIWC-22's internal dictionaries and cannot be calculated
> when using a custom dictionary file."

So a bring-your-own-dictionary strategy loses the four summary measures (Analytic, Clout, Authentic, Tone) —
which for a brand-voice tool are arguably the most interpretable outputs.

### 5.4 Is any LIWC dictionary available under an open license?

**NO. I found no LIWC dictionary of any version under any open license.**

Evidence:
1. LIWC-22 EULA bundles all four dictionaries (LIWC-22, LIWC2015, LIWC2007, LIWC2001) into the
   non-redistributable "components."
2. The dictionary repository is serial-number-gated and academic-only:
   > "In order to access the LIWC dictionary repository, you need to have a valid, active LIWC-22 license."
   > "Note: The LIWC dictionary repository is only available for academic users. If you are a commercial user
   > and you would like to access LIWC for use in other languages, please contact Receptiviti."
3. Even the oldest version (LIWC2001) is behind the same EULA — no "public domain after N years" provision
   exists in any document I read.
4. The `liwc` PyPI package (MIT) ships **code only**: *"The LIWC lexicon is proprietary, so it is not included
   in this repository."* It targets `LIWC2007_English100131.dic` which *"must be available on any system where
   this package is used"* and *"can be acquired (purchased)"*.
5. The SLR paper notes translated dictionaries *"are accessible to paid users on LIWC's official website"*
   (`2503.05992v2.txt` line ~1403).

**Flag:** copies of LIWC `.dic` files circulate on the internet. Their presence does not confer a licence, and
the EULA's redistribution prohibition means using such a copy would be a licensing question regardless of how
it was obtained. I did not seek out, download, or verify any such copy.

### 5.5 Dictionary size and structure facts (for scoping a build-your-own)

From `LIWC-22Manual-DevelopmentandPsychometrics.txt` (local corpus, lines ~204-215):
> "The internal dictionary is composed of over 12,000 words, word stems, phrases, and select emoticons. Each
> dictionary entry is part of one or more categories, or subdictionaries. ... For example, the word cried is part
> of 10-word categories: affect, tone_pos, emotion, emo_neg, emo_sad, verbs, focuspast, communication,
> linguistic, and cognition."

(**Note an apparent typo in the vendor's own manual: `cried` is listed under `tone_pos`, which is almost
certainly meant to be `tone_neg`. Recording it because it's verbatim.**)

> "Most, but not all, of the LIWC-22 categories are arranged hierarchically. All sadness words, by definition,
> belong to the broader "emo_neg", "emotion", "tone_neg", as well as the overall "affect" category."

> "the dictionary includes the stem hungr* which allows for any target word that matches the first five letters
> to be counted as "food" word (including hungry, hungrier, hungriest). The asterisk, then, denotes the
> acceptance of all letters, hyphens, or numbers following its appearance."

Per-category entry counts are given in the manual's Table 2 (e.g. Friends = 102 entries, Wellness = 118
entries, and from help/howitworks: *"the "cognitive processes" dictionary includes over 1,000 entries"*, *"The
"affiliation" dictionary includes over 350 entries"*).

Category totals across versions (Receptiviti docs): LIWC2015 = 94 categories; LIWC-22 = 102 categories. The
LIWC-22 CLI emits 118 output keys (§3.5) — the difference being summary measures, punctuation, and
diagnostics.

Version dictionary sizes (SLR, `2503.05992v2.txt` line ~342): *"LIWC2015 ... uses dictionaries with as many as
4500 words, while LIWC-22's internal dictionary contains 12000 words."*

---

## 6. WHAT LIWC-22 DOES BEYOND DICTIONARY COUNTING — THE COMPANION MODULES

The LIWC-22 manual frames this as the version's defining change (`LIWC-22Manual...txt` line ~128):
> "An important distinguishing characteristic of LIWC-22 is that the program includes a group of companion
> processing modules that provide additional analytic methods for language researchers."

Complete enumeration (from the manual §"Companion Processing Modules" plus the site's own feature nav):

| # | Module | What it computes |
|---|---|---|
| 1 | **LIWC Analysis** (core) | Per-text percentage of words matching each of ~102 dictionary categories, plus WC, WPS, BigWords, Dic, punctuation counts, and the 4 summary measures. Supports segmentation (N segments, ~N words per segment, by special char, by carriage returns). |
| 2 | **Dictionary Workbench** | Build/edit dictionaries via point-and-click word×category grid; structural + conceptual error checking; **Evaluate Internal Consistency** computing **Cronbach's α and KR-20** plus category-level and word-level means/SDs; **Add Dictionary Words** which auto-suggests semantically similar words from pre-trained embedding models. |
| 3 | **Compare Frequencies** (Compare N-gram Frequencies) | Statistical comparison of two corpora. Computes n-gram frequencies plus **Log Likelihood (LL)**, **%DIFF**, and **Bayesian Information Criterion (BIC)**; emits word clouds per corpus. Settings: N-gram N, min frequency, min word count, token-level vs document-level comparison, stop lists. |
| 4 | **Meaning Extraction** (MEM) | Psychometric topic modelling (Chung & Pennebaker 2008). Steps: (1) lemmatise, (2) find most common words across texts, (3) build document-term matrix. **Explicitly does NOT do step 4** (the PCA with varimax rotation): *"Currently, the Meaning Extraction module in LIWC-22 will do Steps 1-3 for you. Future updates of LIWC-22 may include Step 4 as well."* You export the DTM and factor-analyse it in R/Python/SPSS. |
| 5 | **Language Style Matching** (LSM) | Similarity of two or more texts in **function-word** usage. Per-category formula with `0.0001` in the denominator *"to prevent dividing by zero"*, averaged into a composite. Offers **Pairwise Comparison** and **One-to-Many Comparison** variants, each at Person-Level and Group-Level. |
| 6 | **Narrative Arc** (Arc of Narrative) | Three processes — **Staging**, **Plot Progression**, **Cognitive Tension** (Boyd, Blackburn et al. 2020) — tracked across N segments (default recommendation: 5). Emits **Narrativity scores from -100 to +100** per dimension plus an overall (mean of the 3). Scaling via **z-score** or **linear feature scaling (min-max 0-100)**; LFS recommended. Optional **peak/valley** segment indices and individual per-segment points. |
| 7 | **Contextualizer** | Keywords-in-context (KWIC). Extracts N words before/after each hit for either a LIWC dictionary category or a custom word list; supports wildcards (`happ*`). Exportable for downstream LIWC/MEM analysis. |
| 8 | **Word frequencies and word clouds** | Frequency tables and saveable word-cloud images. |
| 9 | **Case Studies** | *"brings the other modules into a single location to allow users to focus on and explore a single text."* |
| 10 | **Prepare Transcripts** | *"helps users to clean conversation transcripts to run different types of LIWC analyses."* |

**Note on availability:** modules 9 (Case Studies) and 10 (Prepare Transcripts) appear in the manual but **not**
in the website's "LIWC-22 Features" navigation, which lists only LIWC Analysis, Dictionary Workbench, Compare
Frequencies, Meaning Extraction, Language Style Matching, Narrative Arc, Contextualizer, CLI. **Whether Case
Studies and Prepare Transcripts survive in current builds is UNKNOWN.**

**Which modules the CLI exposes:** *"most LIWC-22 analyses (including LIWC, MEM, Contextualizer, and more)"* —
LSM and Narrative Arc are **not named** as CLI-accessible. **UNKNOWN whether they are.**

---

## 7. SUPPORTED LANGUAGES AND NON-ENGLISH DICTIONARIES

### 7.1 What exists

From <https://www.liwc.app/dictionaries> (verbatim):
> "Currently, we have translated versions of several LIWC dictionaries (mostly the 2007 and 2015 LIWC
> dictionaries, but some others), including: Brazilian Portuguese, Chinese (Simplified), Chinese (Simplified,
> v1.5), Chinese (Traditional), Chinese (Traditional, v1.5), Dutch, French, German, Italian, Japanese, Marathi,
> Norwegian, Romanian, Russian, Serbian, Spanish, Turkish, and Ukrainian."

The LIWC-22 manual's list (line ~1152) largely matches, with per-language citations, and adds the crucial
qualifier:
> "To date, these translations have relied primarily on the LIWC2001, LIWC2007, or LIWC2015 dictionaries."

**So: there is effectively NO LIWC-22-era non-English dictionary.** Non-English means older taxonomies.

### 7.2 License status of translations

**Academic-only, gated, not redistributable.** Verbatim from the manual:
> "The various LIWC dictionary translations, as well as other published dictionaries, are available to academic
> users at the LIWC dictionary repository (https://www.liwc.app/dictionaries)."

And from the repository page itself:
> "The LIWC dictionary repository is only available for academic users. If you are a commercial user and you
> would like to access LIWC for use in other languages, please contact Receptiviti."

Corroborated by the SLR: *"These translated dictionaries are accessible to paid users on LIWC's official
website"* (`2503.05992v2.txt` line ~1403).

**Commercial access to non-English:** must go through Receptiviti — and Receptiviti's own API page says the
approach is translation-then-English, not native dictionaries: *"Analyze non-English text by pairing with a
translation step upstream."*

### 7.3 The vendor's own recommendation: don't translate the dictionary, translate the text

This is a strong, useful signal for a build-vs-buy decision. Verbatim from the manual (lines ~1175-1189):

> "WARNING: Translating LIWC into another language sounds deceptively simple. It's not. We can provide multiple
> emails from people who have tried and ultimately gave up after years of effort. Orchestrating a scientific,
> psychologically, and culturally valid translation of the LIWC dictionary often requires a team of full-time
> researchers working exclusively for a year or more on the translation process. The translation of LIWC is not
> for the faint of heart."

> "We and others have begun to encourage a much simpler approach: machine translation. Rather than translating
> the dictionary, we strongly recommend translating your text samples into English and then running the English
> LIWC on them. We know, we know, Google Translate doesn't do a perfect job. However, LIWC is heavily based on
> the analysis of common function, emotion, and other everyday words which all translate with great reliability.
> In general, automated translations of text data provide results that are quite trustworthy (Barbosa et al.,
> 2021; Meier et al., 2021; Windsor et al., 2019)."

> "Seriously — we have worked with many very, very serious scholars who were dedicated to creating a
> high-quality dictionary translation, yet ultimately never finished."

**Also note the SLR's caution** (`2503.05992v2.txt` line ~1395): *"While LIWC2015 includes a German dictionary
as its sole non-English option..."* — i.e. only one translation was ever bundled in-product; the rest are
community contributions in the repository.

**Non-native-speaker caveat** (SLR, line ~1405): *"Non-native speakers often use a more restricted vocabulary
in their communications, potentially influencing the outcomes generated by LIWC."*

---

## 8. VERSION CURRENCY — IS LIWC-22 STILL CURRENT IN 2026?

**YES. LIWC-22 is the current release as of 2026-07-30. I found no LIWC-24, LIWC-25, LIWC-26, or any other
newer version.**

Evidence:
1. The liwc.app home page headline is still *"Introducing LIWC-22"* and *"The new LIWC-22 toolbox."* A regex
   scan of the home page HTML for `liwc[- ]?(22|24|25|26|2015|2007|2001)` returned **only `LIWC-22`**.
2. Every navigation label and help page is LIWC-22 ("LIWC-22 Features", "LIWC-22 EULA", "LIWC-22 CLI").
3. The entire product catalogue on the FastSpring store is LIWC-22 (four `liwc-22-*` SKUs, nothing newer).
4. <https://www.liwc.app/help/psychometrics-manuals> lists LIWC-22 as the newest entry (Boyd, Ashokkumar,
   Seraj, & Pennebaker, 2022), then LIWC2015 and older. Nothing after 2022.
5. The EULA was refreshed on **April 19, 2024** and still enumerates the bundled dictionaries as "the LIWC-22,
   LIWC2015, LIWC2007, and LIWC2001 dictionaries" — i.e. the vendor was actively maintaining the legal
   documents in 2024 with LIWC-22 still newest.
6. The LIWC-22 manual (local corpus, line ~82) positions LIWC-22 as *"the fifth"* version, last updated
   **2022-02-16**.

**So LIWC-22 has been the current release for ~4.5 years.** The active development appears to have moved to the
commercial side: Receptiviti's copyright reads "© Copyright Receptiviti Inc. 2026", its ToU was revised
2026-04-13, and it advertises "over 2,600 additional categories" developed by its own science team plus "200+"
dimensions and "12 frameworks" — none of which are in the academic product.

**Caveat:** the CLI page references "v1.10.0 and later" for the license-validation app, so the *application*
receives point releases even though the *dictionary version* stays at LIWC-22. **The current LIWC-22 app build
number is UNKNOWN** (would require the download page or an installed copy).

---

## 9. OPEN-SOURCE / ALTERNATIVE LEXICON LANDSCAPE (the fallback options)

### 9.1 Empath — the strongest clean fallback

- Repo: <https://github.com/Ejhfast/empath-client>; PyPI `empath` 0.89.
- **License: MIT.** Verified by fetching
  <https://raw.githubusercontent.com/Ejhfast/empath-client/master/LICENSE.txt> — *"Copyright (c) 2016 Ethan
  Fast ... Permission is hereby granted, free of charge, to any person obtaining a copy of this software and
  associated documentation files (the "Software"), to deal in the Software without restriction, including
  without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
  copies..."*
- **The lexicon ships with the package** — unlike the `liwc` package, there is no separate proprietary data
  purchase.
- Self-described positioning (README): *"Empath is a tool for analyzing text across lexical categories (similar
  to LIWC), and also generating new lexical categories to use for an analysis."* Paper:
  <https://hci.stanford.edu/publications/2016/ethan/empath-chi-2016.pdf> (CHI 2016).
- **API shape maps cleanly onto LIWC's:** `lexicon.analyze(text, normalize=True)` returns a dict of
  category→proportion; `categories=[...]` selects a subset; raw counts by default.
- **194 built-in categories** counted from the README's example output, including many that overlap LIWC
  conceptually: `positive_emotion`, `negative_emotion`, `achievement`, `power`, `affection`, `trust`,
  `optimism`, `politeness`, `deception`, `dominant_personality`, `dominant_heirarchical` [sic], `leader`,
  `communication`, `work`, `money`, `health`, `family`, `friends`, `sexual`, `death`, `religion`, `technology`,
  `business`, `shopping`, `fashion`, `beauty`, `warmth`, `zest`, `pride`, `shame`, `joy`, `sadness`, `anger`,
  `fear`, `disgust`, `surprise`, `nervousness`, `contentment`, `sympathy` …
- **Killer feature for a brand-voice tool:** on-the-fly category generation from seed words via word embeddings
  — `lexicon.create_category("colors", ["red","blue","green"])` returns ~100 expanded terms. This is
  functionally the Dictionary Workbench's "Add Dictionary Words," under MIT.
- **Gaps vs LIWC-22:** no function-word/grammatical categories (no pronoun/article/preposition/auxverb
  breakdown), therefore **no Analytic Thinking, Clout, Authenticity, or Tone summary measures, and no LSM**
  (LSM is defined on function words). Category set is bottom-up/topical, not psychometrically validated the way
  LIWC's is. **PyPI metadata lists license as `UNKNOWN`** even though the repo has LICENSE.txt — a packaging
  bug, not a licensing one, but worth noting if your compliance tooling reads PyPI metadata.
- **UNVERIFIED:** the GitHub API returned no metadata from this machine, so I could not check stars,
  last-commit date, or archived status. **Empath's maintenance status is UNKNOWN** (last PyPI version 0.89; the
  copyright is 2016).

### 9.2 NRC Emotion Lexicon (EmoLex) — NOT clean for commercial use

Source: <http://saifmohammad.com/WebPages/NRC-Emotion-Lexicon.htm> (fetched via WebFetch; direct curl returned
HTTP 406).

- Download link is labelled *"Non-Commercial Use Only — Research or Educational."*
- *"The lexicon mentioned in this page can be used freely for non-commercial research and educational
  purposes."*
- *"The lexicon is made freely available for research, and has been commercially licensed to companies for a
  small fee."*
- *"If interested in commercial use of the lexicon, contact the author: saif.mohammad@nrc-cnrc.gc.ca"*
- *"Do not redistribute the data."* / *"You may not rent or license the use of the lexicon nor otherwise permit
  third parties to use it."*
- *"All intellectual property rights in and to the lexicon shall remain the property of NRC."*

**Verdict: same structural problem as LIWC — free for research, paid licence for commercial. But the fee is
described as "small," and there is a documented commercial licensing route, which LIWC's desktop app lacks.**
An unblocked-but-paid option worth pricing.

### 9.3 VADER — clean but narrow

- PyPI `vaderSentiment` 3.3.2, **license: "MIT License"** (from PyPI JSON `info.license`). Repo:
  `cjhutto/vaderSentiment`.
- Sentiment/valence only (compound, pos/neu/neg) — **not** a multi-category psycholinguistic lexicon. Useful as
  a component, not a LIWC substitute.
- The SLR notes researchers comparing LIWC against *"NLTK VADER"* and finding them *"per..."* [comparable]
  (`2503.05992v2.txt` line ~1323).

### 9.4 Build-your-own dictionaries — legally the cleanest path

Feasible because the **format is public while only the word lists are proprietary**:
- The `.dic` format is fully specified in the public LIWC2001 manual (§5.2 above) and independently
  reimplemented in the MIT-licensed `liwc` PyPI package. Writing a `.dic`/`.dicx` parser + percentage counter
  is a small amount of work.
- The counting semantics are fully documented publicly: percentage of total words per category, `*` wildcard
  stemming (*"denotes the acceptance of all letters, hyphens, or numbers following its appearance"*),
  hierarchical roll-up, multi-category membership.
- The four summary measures are *"proprietary"* but the vendor states *"you can compute them by going to the
  research articles on which they are based"* — and names the articles (§3.5).
- Psychometric validation methodology is documented: Cronbach's α and KR-20 on a corpus of your choosing, plus
  category- and word-level means/SDs, with the vendor's own caution that *"a high internal consistency
  statistic does not inherently mean that a dictionary is "good"."*
- The Workbench page even offers a free demo dataset: `liwc-22-demo-data.zip` — *"we provide here for a demo
  dataset that you are free to download for learning/exploratory purposes. Please examine the README and LICENSE
  files before using this dataset."* **I did not download it; its license is UNKNOWN.**

**The known cost:** you get no LIWC-comparable validated norms, no cross-study comparability with the ~20,000
(liwc.app) / 25,000 (Receptiviti docs) / 34,000 (receptiviti.com marketing — note the three figures disagree
across the vendor's own pages) published LIWC studies, and no legal right to call the output "LIWC scores."

### 9.5 Known LIWC limitations relevant to whether it's even the right tool

Worth recording because they weaken the "must have LIWC" premise. From the SLR (`2503.05992v2.txt` ~line 1388):
> "by its technical constraints, such as the inability to account for negation or understanding the context in a
> discussion [S29]. For instance, according to LIWC, the sentence "This is not good" contains positive emotion,
> since the word "good" is associated with positive emotion in LIWC's dictionary."

And the vendor's own candour (<https://www.liwc.app/help/howitworks>):
> "Don't forget that LIWC, like all text analysis tools, is a relatively crude instrument. It can sometimes make
> errors in identifying and counting individual words. Consider the word "mad" ... Sometimes, however, it
> expresses joy ("he's mad for her") or mental instability ("mad as a hatter")."
> "An important thing to remember is that the more words that you analyze, the more trustworthy are the results.
> A text of 10,000 words yields far more reliable results than one of 100 words. Any text with fewer than 25-50
> words should be looked at with a certain degree of skepticism."

**That 25-50 word floor is a hard constraint on any brand-voice tool analysing short copy** (headlines, CTAs,
product titles, social posts). Receptiviti's own thresholds are stricter still: 50-200 words for LIWC
linguistic dimensions, 200 for psychological processes (§4.4).

---

## 10. LEGAL POSTURE OPTIONS

Five distinct paths. For each: what it is, the specific blocker or condition, and what remains unknown.

### Option A — Buy the academic license and shell out to `LIWC-22-cli`

**Technically the best fit.** The CLI exists, takes folder/CSV input, emits CSV/NDJSON/stdout-JSON, is
explicitly designed for Python/R pipelines, has a headless license server for servers and HPC, and produces the
full 118-variable LIWC-22 output including the four summary measures.

**BLOCKER — decisive, multiple independent grounds:**
1. Eligibility: purchasable only by *"students, staff, and faculty who are studying or working in university
   settings."* FastSpring restates it per-SKU: *"These licenses may ONLY be purchased by students/scholars at
   universities."*
2. Purpose: *"The LIWC program is to be used for academic purposes only ... academic research that does not earn
   revenue, and your research also cannot be in collaboration with any commercial entities."*
3. Embedding/redistribution: *"You may not share or redistribute the LIWC application or any of its components
   with anyone or use LIWC for the benefit of any outside party."*
4. Third-party processing: *"If you want to perform any research or process data for an outside party that is
   not part of an academic or educational setting, that is a commercial use."*
5. The EULA pre-rebuts the workaround: *"You should not assume your use is non-commercial simply because you
   are not selling access to the LIWC program **or a product or service built around the LIWC program**."*
6. Even ignoring the above: the 2-activation / 3-lifetime-deactivation cap makes scaled or containerized
   deployment impractical.

**CONDITION under which it becomes viable:** only if the work is genuinely academic, university-affiliated,
revenue-free, and has no commercial collaborator. A brand-voice product does not meet this.

**Legitimate narrow use:** an academic-affiliated researcher could use it for *validation* — e.g. establishing
that a self-built dictionary correlates with LIWC-22 — but §3(i)-style benchmark-retention concerns do not
apply here (that clause is Receptiviti's, not PCI's), and the LIWC EULA has no output-restriction clause
(§2.2(e)). **Whether such validation is itself "commercial" if it informs a commercial product is exactly the
ambiguity the EULA tells you to resolve against yourself. Requires vendor confirmation in writing.**

### Option B — License a commercial LIWC-22 desktop license from Receptiviti

**BLOCKER: I could not establish that this product exists.** The `/buy` page's "Purchase Commercial License"
button leads to a marketing page, not a store. No commercial desktop EULA, no price, no SKU is published
anywhere I looked. The FAQ says non-academic rights *"are held by Receptiviti, Inc."* and that they'll *"treat
you right at a fair price"* — which is a sales invitation, not a product.

**CONDITION:** contact `sales@receptiviti.com` and ask three specific questions: (1) Do you license the LIWC-22
desktop binary + CLI for commercial use? (2) If yes, does that license permit embedding/redistribution in a
product, and automated invocation? (3) What is the price and term? **All three are UNKNOWN.**

### Option C — License the Receptiviti API (the vendor's designated commercial path)

**Cleanest on eligibility, hardest on downstream rights.**

Known: `POST https://api.receptiviti.com/v2/analyze/{written|spoken}`, HTTP Basic auth, array of samples, JSON
or CSV output, 10MB / 1,000 texts per request, `/usage` for metering, custom norming contexts available, data
not persisted (RAM only, TLS, no logging), containerized deployment available.

Pricing: *"Web API starts at $500/month (expansion frameworks); Core frameworks $1,000 each"*; LIWC is a Core
framework; tiers 250k / 1M / 10M words per month; **3-month minimum commitment, non-refundable**; overage rates
in Plan Terms.

**BLOCKERS / CONDITIONS, in priority order:**
1. **⚠️ It may not be LIWC-22.** The v2 OpenAPI spec's only LIWC keys are `liwc15` and `liwc_extension`; the
   LIWC framework doc's example response uses LIWC2015 category names and cites a ~6,400-entry dictionary and
   "94 categories." **Must be resolved in writing before signing.** If the requirement is LIWC-22 categories,
   this could be a hard blocker.
2. **⚠️ The "Restricted Areas" warranty.** *"The API is not intended to be used by or in relation to the
   personal information of persons in the State of California or in the European Union or European Economic
   Area."* You *represent and warrant* compliance on sign-up. Directly relevant to any EU/California-touching
   product. Needs legal review.
3. **⚠️ Derivative Scoring System + General prohibition.** You may not use Scores to train/tune/evaluate
   anything that could reproduce them, may not extract *"heuristics, thresholds or other operational
   learnings"*, and may not do anything that *"reduces or eliminates your functional reliance on the API."* The
   only safe harbour is: scores as live input features, not as labels, with continued API access required.
   Architecturally this means **permanent runtime dependency and recurring cost — no caching your way to
   independence.** Deriving brand-voice norms from a score corpus and shipping them appears to be prohibited;
   the sanctioned alternative is the API's own custom-norming feature.
4. **No benchmarking.** §3(i) prohibits performing, publishing, *or retaining* benchmark or performance
   analyses of the API or its Scores. This constrains even internal evaluation artifacts.
5. **Termination = destroy + certify.** On termination you must destroy all downstream models/artifacts and
   deliver a signed Schedule A compliance certificate.
6. **Liability capped at $50.** No support entitlement. Updates may break you at your own cost.
7. API-vs-desktop tokenization differences are documented and non-trivial (§4.4) — scores are not
   interchangeable with any published LIWC-22 desktop result, and the API scale is 0-1 vs desktop 0-100.
8. Exact LIWC-inclusive monthly price is **UNKNOWN**; per-word overage rate is **UNKNOWN**; container price is
   **UNKNOWN**; v2 numeric rate limit is **UNKNOWN**; whether the request field is `text` or `content` is
   **UNKNOWN**.

### Option D — Use an openly-licensed older LIWC dictionary

**BLOCKER: no such thing exists.** No LIWC dictionary of any version (2001, 2007, 2015, 22) is available under
an open license. The EULA bundles all four into the non-redistributable components; the repository is
serial-gated and academic-only; there is no age-based release provision; and the MIT-licensed `liwc` Python
package explicitly ships code without data because *"The LIWC lexicon is proprietary."*

**CONDITION: none. This option is closed.** Copies found in the wild do not carry a licence.

### Option E — Build your own dictionaries (optionally + an open lexicon)

**No licensing blocker.** The `.dic` format is publicly specified in the LIWC2001 manual and independently
reimplemented under MIT; the counting semantics (percent-of-total-words, `*` wildcard stemming, multi-category
membership, hierarchical roll-up) are fully documented on public pages; the summary-measure source papers are
named by the vendor; the psychometric validation method (Cronbach's α, KR-20, category/word-level means) is
documented.

Best combined with **Empath (MIT)** as a ready-made 194-category starting lexicon that ships its data and can
generate new categories from seed words via embeddings.

**CONDITIONS / COSTS:**
1. **You cannot call the output "LIWC."** Doing so would be a trademark question. Use your own category names.
2. **Do not derive your word lists from LIWC's** — deriving them from an inspected LIWC dictionary would run
   into the EULA's *"use for any derivative works"* prohibition, and if you have API access, into
   Receptiviti's §3(c) dictionary-derivation clause.
3. **No comparability with the LIWC literature.** You lose the ability to cite the 20,000-34,000 published LIWC
   studies as validation for your measures.
4. **No validated norms.** LIWC-22 ships descriptive statistics and norms (a separate published document); you
   would need to build your own baselines from your own corpus.
5. **Function words matter and are the hard part.** LIWC's most distinctive claim is that *"function words
   account for about 55% of everyday language"* and carry the psychological signal; Analytic Thinking, Clout,
   Authenticity, and LSM are all function-word constructions. Empath does not cover function words at all, so
   this part must be built from scratch (though function-word lists — pronouns, articles, prepositions,
   auxiliaries — are linguistically standard and not proprietary to LIWC).
6. **Validation burden is real:** the vendor claims LIWC-22's dictionary development involved *"more than two
   dozen students"* evaluating dictionaries and *"a professional team of coders, designers, and developers
   [spending] over a year."*
7. NRC EmoLex is an option only with a paid commercial licence from NRC (described as "a small fee") — not free
   for commercial use, and no redistribution.

---

## 11. WHAT I COULD NOT DETERMINE (and would require contacting the vendor)

Questions to put to **`sales@receptiviti.com`** in writing:

1. **Does the Receptiviti API serve the LIWC-22 dictionary/taxonomy, or LIWC2015?** The v2 OpenAPI response key
   is `liwc15` and the docs' example uses LIWC2015 category names, a ~6,400-word dictionary, and "94
   categories." If LIWC-22 is available, under what response key, and is it included in the Core LIWC
   framework fee?
2. **Is there a commercial license for the LIWC-22 desktop application + CLI at all?** If so: price, term,
   whether it permits embedding/redistribution in a product, whether it permits automated/batch invocation,
   whether it permits processing third-party client data, and whether the CLI is included (the academic page
   says the CLI is *"only available to academic users"* — does a commercial license change that?).
3. **Exact price** for the Core LIWC framework at each word tier (250k / 1M / 10M), the per-word overage rate,
   and the containerized-API price.
4. **The Restricted Areas clause** — how does it apply to a product whose users or content may be in the EU/EEA
   or California? Is there an addendum/DPA that changes it?
5. **The Derivative Scoring System boundary** — does computing brand-specific baselines/thresholds from Scores
   fall inside "Permitted Conditioning Use" or inside the prohibition on *"extracting and/or reusing heuristics,
   thresholds or other operational learnings"*? (The existence of the custom-norming API endpoints suggests the
   sanctioned answer is "use our custom norming," but this should be confirmed.)
6. **Numeric rate limit for v2** (legacy v1 documented 10 req/s; v2 docs omit the number).
7. **Request body field name:** `text` (per the OpenAPI `sample` schema) or `content` (per every code example)?
8. **Whether the 2021-09-01 Terms differ materially** from the 2026-04-13 Terms, and whether any grandfathering
   is negotiable.

Questions to put to **liwc.app / Ryan Boyd / James Pennebaker** (via <https://www.liwc.app/contact>):

9. **Is the `.dicx` format specified anywhere?** Is there a published schema, or a documented converter?
10. **Which `--mode` strings does `LIWC-22-cli` accept?** (Only `wc` is documented publicly; MEM,
    Contextualizer are named but not their mode strings; LSM and Narrative Arc are not confirmed as
    CLI-accessible at all.)
11. **Is the LIWC-22 app still under active development, or is LIWC-22 terminal?** (No new version in ~4.5
    years; EULA last touched April 2024.)
12. **Under the academic license, does PCI assert any rights over the output scores?** (The EULA is silent —
    unusually so, given Receptiviti's agreement is heavily output-restrictive.)

**Other items I could not verify:**
- **USD list prices** for the academic SKUs (storefront ignored currency/country overrides; only EUR/RO
  VAT-inclusive prices obtained).
- **License, maintenance status, and last-commit dates** of `ryanboyd/liwc-22-cli-python`,
  `ryanboyd/liwc-22-cli-r`, `Ejhfast/empath-client`, and `cjhutto/vaderSentiment` — the GitHub REST API
  returned no metadata from this machine for any repo I queried (raw.githubusercontent.com worked fine, so this
  is an API-access issue, not a repo-existence issue).
- **The Receptiviti Python and R package names/versions/licenses** — advertised in docs but I did not open the
  package repos.
- **The `liwc-22-demo-data.zip` license.**
- **The Receptiviti 2021-09-01 Terms of Use** (not opened).
- **The `dashboard.receptiviti.com/docs` API Documentation** referenced as the binding "API Documentation" in
  the ToU definitions — auth-gated, not opened. **Note this means the contractually-referenced documentation is
  not the public docs site I read.**
- **The 65ms latency claim** and the "200+ dimensions" count.
- **Whether Case Studies and Prepare Transcripts modules still ship** in current LIWC-22 builds.
- **The current LIWC-22 application build number.**
- **Whether `LIWC-22-license-server` exposes an HTTP analysis endpoint** (would require an installed copy; also
  a licensing question).

---

## 12. DISCREPANCIES AND ODDITIES WORTH RECORDING

1. **Study-count inflation across the vendor's own pages:** liwc.app says *"20,000 scientific articles"*;
   Receptiviti's LIWC docs page says *"over 25,000 academic publications"* in one paragraph and *"more than
   25,000 published studies"* in another; receptiviti.com/liwc and /api say *"more than 34,000 published
   studies"* and *"34,000+ Peer-reviewed research citations."* Three different numbers on three pages of the
   same corporate family.
2. **Trial definition conflict:** docs FAQ says "10-day trial"; the binding ToU §6(a) says *"the earlier of
   (a) ten (10) days ... or (b) the analysis of 100,000 words."*
3. **Request field name conflict:** OpenAPI `sample` schema requires `text`; every code example uses `content`.
4. **Category count vs output count:** LIWC-22 is described as 102 categories, but `--mode wc` emits 118 keys.
5. **Manual typo:** the LIWC-22 manual lists `cried` under `tone_pos` in its 10-category example; should
   almost certainly be `tone_neg`.
6. **Receptiviti FAQ understatement:** calls the API-vs-desktop differences *"minor differences in the way they
   count words"* and gives one example (`"10,000"`), while its own docs table lists nine substantive
   tokenization divergences — including one that can push desktop proportional measures above 1.
7. **CLI page typo:** *"LIWC-22 License Validatin Application"*.
8. **The academic CLI paradox:** the vendor built and documented exactly the automation interface a product
   would need, and then restricted it to the one user class forbidden to build products.
9. **MEM is incomplete by design:** the module stops at the document-term matrix and does not perform the PCA
   step that defines the Meaning Extraction Method — *"Future updates of LIWC-22 may include Step 4 as well
   (stay tuned!)"*, written in a product that has not shipped a new version since 2022.
10. **The vendor's Python example uses `shell=True`, which is a command-injection hazard.** Its final block
    reads `subprocess.check_output(cmd_to_execute, shell=True)` while every earlier block correctly uses
    `subprocess.call(list)` with no shell. If any of this example is ever used as a template, the
    `--console-text` value is attacker-influenced text and must NOT be passed through a shell. Use the list
    form without `shell=True`. Note also that the `--console-text` path is doubly ill-advised because command
    lines have length limits (the vendor's own R guidance: *"you can not pass a 10,000-word text to your
    command line"*) — file/CSV input is both safer and faster.

---

## Sources

Every source below was actually opened during this research on 2026-07-30.

### liwc.app (Pennebaker Conglomerates, Inc.) — academic product
- <https://www.liwc.app/> — home page, navigation, product claims
- <https://www.liwc.app/buy> — the two license tiers, eligibility language, links to both vendors
- <https://www.liwc.app/help/eula> — **LIWC-22 End User License Agreement, dated April 19, 2024. Retrieved
  verbatim in full via `curl` + HTML-to-text (WebFetch would not reproduce it verbatim).** Reproduced complete
  in §2.1.
- <https://www.liwc.app/help/faq> — OS compatibility, non-university users, activations/deactivations, network
  licenses, license start date, bulk discounts, LIWC2015 upgrade policy, tax exemption
- <https://www.liwc.app/help/cli> — CLI availability restriction, `LIWC-22-cli` / `LIWC-22-license-server`,
  `--mode`/`--input`/`--output`, batching guidance, Python/R integration guidance
- <https://www.liwc.app/help/liwc> — LIWC Analysis input/output formats, `.dic`/`.dicx` loading, custom-dictionary
  limitation on summary measures, output interpretation, the four summary measures and their source papers
- <https://www.liwc.app/help/howitworks> — counting mechanism, hierarchy, multi-category membership, the
  25-50-word reliability floor, the "mad" caveat
- <https://www.liwc.app/help/workbench> — Dictionary Workbench, reads both `.dic` and `.dicx`, Cronbach's α /
  KR-20, Add Dictionary Words embeddings, benchmark datasets, `liwc-22-demo-data.zip`
- <https://www.liwc.app/help/mem> — Meaning Extraction Method; steps 1-3 only, step 4 deferred
- <https://www.liwc.app/help/lsm> — Language Style Matching; function-word basis, `0.0001` denominator,
  pairwise vs one-to-many, person- vs group-level
- <https://www.liwc.app/help/aon> — Narrative Arc; Staging / Plot Progression / Cognitive Tension, -100..+100
  narrativity, z-score vs LFS scaling, peaks/valleys, 5-segment default
- <https://www.liwc.app/help/contextualizer> — KWIC, wildcards, custom word lists
- <https://www.liwc.app/help/compare-frequencies> — n-gram comparison, LL / %DIFF / BIC, stop lists, word clouds
- <https://www.liwc.app/help/psychometrics-manuals> — manual index confirming LIWC-22 (2022) is newest
- <https://www.liwc.app/help> — help index / feature list
- <https://www.liwc.app/dictionaries> — dictionary repository: serial-gated, academic-only, full translation
  list

### FastSpring store (academic purchase channel)
- <https://liwcsoftware.onfastspring.com> — **actual prices**, extracted from the embedded
  `<script id="viewdata" type="application/x-view-json">` JSON. Four SKUs: `liwc-22-30-day-license` €16.95,
  `liwc-22-90-day-license` €36.95, `liwc-22-1-year-license` €60.95, `liwc-22-3-year-license` €142.95
  (EUR/Romania, VAT included). Also fetched with `?currency=USD` and `?country=US` (both ignored) and
  `/liwc-22-1-year-license`.

### receptiviti.com (Receptiviti Inc.) — commercial arm
- <https://www.receptiviti.com/liwc> — LIWC/Receptiviti relationship, "commercial arm," 2,600 additional
  categories, normed-measures methodology
- <https://www.receptiviti.com/pricing> — **published pricing**: $500/mo expansion, $1,000 each Core, LIWC is
  Core, 250k/1M/10M tiers, 3-month minimum, overages, annual option, framework list, pricing FAQ
- <https://www.receptiviti.com/api> — endpoint mention, Basic Auth, bulk POST, containerized deployment,
  65ms/200+/34,000 claims, SDK mention, translation-upstream approach to non-English
- <https://www.receptiviti.com/terms-of-use> — **API License Agreement effective April 13, 2026.** Definitions
  (Scores, Derivative Scoring System, Your Applications), §2 License Grant, §3 Use Restrictions (a)-(j) +
  General prohibition + Permitted Conditioning Use, §4 Your Applications, §5 No Support, §6 Fees / Trial /
  Commitment Period, §7-8 IP, §11 $50 liability cap, §12 Termination + destruction + Schedule A, §13 Publicity,
  Restricted Areas clause
- <https://www.receptiviti.com/privacy> — retention ("a few seconds", RAM-only, never logged, never persisted),
  TLS, SSE-S3/KMS, US/Canada residency, SCCs, right of erasure

### docs.receptiviti.com (Receptiviti API documentation; `docs-v2.receptiviti.com` redirects here)
- <https://docs-v2.receptiviti.com> → <https://docs.receptiviti.com/> — docs home, v2/v1 selector
- <https://docs.receptiviti.com/sitemap.xml> — full page inventory used to target the pages below
- **<https://docs.receptiviti.com/api/v2.openapi.yaml>** — **the machine-readable OpenAPI 3.1.1 spec, v2.0.0
  (884 lines).** Discovered by grepping the Docusaurus bundle
  <https://docs.receptiviti.com/assets/js/main.3bf4342a.js> for the Scalar `url:` config. Source of: server URL,
  basicAuth, all 11 endpoint paths, `sample` schema (`text` field), `analysis` schema (**`liwc15`**,
  `liwc_extension`, and 16 other keys), `output` json/csv param, `context` spoken/written, 413 10MB, 429
  rate-limit, `/usage` fields, custom-norming context example
- <https://docs.receptiviti.com/api-reference> and <https://docs.receptiviti.com/api-ref> — JS-rendered Scalar
  shells (no static content; led to the spec above)
- <https://docs.receptiviti.com/overview/getting-started> — Python/cURL/Postman examples, `POST
  /v2/analyze/written`, `content` field, `auth=(api_key, api_secret)`, CSV Upload Tool, norming contexts
- <https://docs.receptiviti.com/frameworks/proportional-frameworks/liwc> — **LIWC framework doc**: full example
  response with LIWC2015-style category names, "94 vs 102 categories", "approximately 6,400 words", the
  nine-row **API vs Academic Desktop processing differences** table, 0-1 scale, hierarchy, `hungr*` stemming
- <https://docs.receptiviti.com/overview/word-count-guidelines> — minimum word counts per framework
- <https://docs.receptiviti.com/faq> — trials, plans/pricing, payment, 10MB/1,000 texts, "Does Receptiviti store
  my data? No", containerized option, **"How do the LIWC measures differ from the academic version"**, "LIWC is
  not available via self-checkout"
- <https://docs.receptiviti.com/1.0/api-reference/score-bulk> — legacy v1 `POST /v1/score/bulk`, deprecated late
  2022, **"Limited to 10 requests per second per user"**, 10MB, 1,000 objects

### Vendor example code (the most precise CLI documentation available)
- <https://raw.githubusercontent.com/ryanboyd/liwc-22-cli-python/main/LIWC-22-cli_Example.py> — dated
  2022-03-17 by Ryan L. Boyd. Source of `--dictionary`, `--row-id-indices`, `--column-indices`,
  `--console-text`, `--input console`, `--output console`, the `.ndjson` output option, the **full 118-key
  LIWC-22 output variable list**, the JVM `JAVA_TOOL_OPTIONS` log line, throughput samples, and the tripled
  "license server must be running" warning
- <https://raw.githubusercontent.com/ryanboyd/liwc-22-cli-r/main/LIWC-22-cli_Example.R> — dated 2023-03-03;
  `shell()` vs `system()` caveat, `shQuote()` pattern

### Alternative / open lexicons
- <https://pypi.org/pypi/liwc/json> — `liwc` 0.5.0, **MIT**, *"Linguistic Inquiry and Word Count (LIWC)
  analyzer (proprietary data not included)"*; independent documentation of the `.dic` format; confirms the
  lexicon must be purchased
- <https://raw.githubusercontent.com/Ejhfast/empath-client/master/LICENSE.txt> — **Empath is MIT**, © 2016 Ethan
  Fast
- <https://raw.githubusercontent.com/Ejhfast/empath-client/master/README.md> — Empath API, 194 categories,
  `create_category()` embedding expansion, "similar to LIWC" positioning, CHI 2016 paper link
- <https://pypi.org/pypi/empath/json> — version 0.89; PyPI license metadata reads `UNKNOWN` (packaging bug)
- <https://pypi.org/pypi/vaderSentiment/json> — 3.3.2, license "MIT License"
- <http://saifmohammad.com/WebPages/NRC-Emotion-Lexicon.htm> — NRC EmoLex terms of use: free for
  non-commercial research/education, commercial licensing by contacting the author, no redistribution, NRC
  retains IP
- <https://huggingface.co/api/models?author=Receptiviti> — returned 0 models

### Local corpus (`extracted/`)
- `LIWC-22Manual-DevelopmentandPsychometrics.txt` (Boyd, Ashokkumar, Seraj & Pennebaker 2022; last updated
  2022-02-16). Lines cited: ~14-24 (ownership/citation), ~82 (LIWC-22 = fifth version), ~91-120 (text
  processing module, input formats, output formats incl. newline-delimited JSON, GUI + CLI), ~128-200
  (companion modules: dictionary workbench, word frequencies/clouds, MEM, narrative arc, LSM, contextualizer,
  case studies, prepare transcripts), **155 (the `.dic`→`.dicx` one-way conversion footnote)**, ~204-215
  (12,000+ entries, `cried` in 10 categories, hierarchy, `hungr*` stemming, regex/punctuation/phrase support),
  ~502/520/531 (per-category entry counts), ~1152-1189 (**translations list and the "do not translate the
  dictionary" warning**)
- `Linguistic_inquiry_and_word_count_LIWC.txt` (LIWC2001 manual, Pennebaker/Booth era). Lines **176-215: the
  complete, publicly documented `.dic` external-dictionary format specification** — `%`-delimited category
  header, `number<tab>name`, up to 99 categories, `word<tab>cat<tab>cat` body, whitespace-separated. Also ~80-84
  (`DefaultCopy.dic`, `Pronoun.dic` sample files), ~309-311 (TEXT/ASCII input requirement), ~553-568 (target
  vs dictionary words)
- `2503.05992v2.txt` (Sajadi, Damevski & Chatterjee 2025, "Psycholinguistic Analyses in Software Engineering
  Text: A Systematic Literature Review"). Lines ~342-350 (LIWC2015 ~4500 words vs LIWC-22 12000 words; LIWC-22
  new features), ~1323 (VADER comparison), ~1388-1394 (**negation/context limitation: "This is not good"**),
  ~1395-1407 (**German as LIWC2015's sole non-English option; translations "accessible to paid users"**;
  non-native-speaker vocabulary caveat), ~1451-1461 (dictionary size limits, food-category context example)
- `TausczikPennebaker2010.txt` — present in the corpus and consulted for context on LIWC's psychological
  interpretation; not cited for any licensing or interface claim in this document.
