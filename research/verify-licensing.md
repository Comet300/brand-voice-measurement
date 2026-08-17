# verify-licensing.md — Adversarial verification of "We can build a brand voice product that uses the LIWC-22 dictionary and its category scores"

Adversarial verifier. Brief: try to REFUTE. Default to REFUTED absent affirmative permission.
Date of retrieval: 2026-07-30. All quotes below were retrieved by me in this session unless marked
`[corpus]` (local extracted text) — nothing here is repeated from the research phase without my own re-check.

**Verdict: PARTIALLY_TRUE — refuted on the default reading, permitted only on a narrow paid path.**

---

## 1. What the claim decomposes into

"Uses the LIWC-22 dictionary and its category scores" is ambiguous across four architectures, which
have four different licensing answers. The whole verification turns on separating them:

| # | Architecture | Verdict |
|---|---|---|
| A | Ship/embed the LIWC-22 dictionary word lists inside our product | **REFUTED — prohibited** |
| B | Buy academic LIWC-22, drive `LIWC-22-cli` from our pipeline, sell the result | **REFUTED — prohibited** |
| C | Reimplement LIWC-22's categories/summary formulas ourselves | **REFUTED as "uses LIWC-22" — not obtainable, and separately blocked** |
| D | Pay Receptiviti for the LIWC framework via the Receptiviti API | **CONFIRMED as permitted — with five hard constraints** |

The claim as written asserts the general capability. D is real, so the claim is not wholly false.
A/B/C are the paths a team would default to, and all three are prohibited. Hence PARTIALLY_TRUE.

---

## 2. Primary source: the LIWC-22 EULA (retrieved in full, verbatim)

Source: <https://www.liwc.app/help/eula>, dated **April 19, 2024**. Fetched with curl, HTML stripped,
11,154 bytes. This is the complete operative text; the page has no other licence terms.

Clauses that prohibit the claim:

**(1) Scope — the dictionary IS the program.** Sentence 1:
> "The downloadable LIWC program includes the actual LIWC software and the LIWC-22, LIWC2015,
> LIWC2007, and LIWC2001 dictionaries."

This matters because every downstream restriction on "the LIWC program ... or any of its components"
therefore reaches the LIWC-22 dictionary itself. There is no separate, more permissive dictionary licence.

**(2) Redistribution and third-party benefit — blocks architecture A and most of B:**
> "You may not share or redistribute the LIWC application or any of its components with anyone or use
> LIWC for the benefit of any outside party."

Two independent prohibitions in one sentence: (i) no redistribution of *any component* (the dictionary),
(ii) no use *for the benefit of any outside party*. A brand-voice product scores a customer's copy —
that customer is an outside party. Note (ii) bites even if we never ship the dictionary file.

**(3) Academic-only, no-revenue:**
> "The LIWC program is to be used for academic purposes only by non-commercial organizations such as
> schools or universities. LIWC is to be used for academic research that does not earn revenue, and
> your research also cannot be in collaboration with any commercial entities."

**(4) The anti-workaround clause — pre-emptively names our exact product shape:**
> "You should not assume your use is non-commercial simply because you are not selling access to the
> LIWC program **or a product or service built around the LIWC program** or because you have some
> other definition of 'non-commercial use' in mind."

This is decisive. "A product or service built around the LIWC program" is a literal description of a
brand-voice product. The vendor anticipated the argument and closed it.

**(5) Third-party analysis is commercial by definition:**
> "If you want to perform any research or process data for an outside party that is not part of an
> academic or educational setting, that is a commercial use."

**(6) Reverse engineering AND derivative works — blocks architecture C's LIWC-derived route.** The
research phase under-reported this clause; it is broader than reverse engineering alone:
> "You are not allowed to modify, reverse engineer, decompile, disassemble **or use for any derivative
> works** the LIWC program **or any of the LIWC components** for any purpose."

"Any of the LIWC components" includes the dictionaries, and "for any purpose" removes the academic
carve-out. So deriving our own dictionary *from* LIWC-22's word lists is prohibited even for a
licensed academic.

**(7) Burden-shifting — the reason the default answer must be "no":**
> "If you have any questions as to whether your use is non-commercial or commercial, you should assume
> your use is commercial, and the onus is on you to ask for permission from Receptiviti before using
> the LIWC program."
> "The onus is on you to ensure that you comply with this End User License Agreement and all of its
> restrictions."

This clause is the licence's own instruction to resolve ambiguity against the licensee. It converts
my brief's "absence of permission is a blocker" from a methodological stance into the vendor's own
stated rule.

**(8) What the EULA does NOT say — checked, and this is a real gap.** I searched the full retrieved
text: there is **no clause anywhere asserting rights over the output scores**. Words absent from the
EULA entirely: "output", "score", "results", "derivative scoring". So the EULA restricts the program,
its components, the purpose of use, and derivative works — but never claims ownership of the numbers.
This does not rescue the claim, because generating those numbers commercially is prohibited upstream.
It is a genuine open question only for someone who already holds a commercial licence.

**(9) No perpetual licence:**
> "The software is licensed to you for a fixed duration as specified at the time of purchase (e.g.,
> 30 days, 1 year, 3 years)."

---

## 3. New primary source the research phase missed: LIWC2015 Operator's Manual

I downloaded <https://s3-us-west-2.amazonaws.com/downloads.liwc.net/LIWC2015_OperatorManual.pdf>
(HTTP 200, 575,186 bytes) and ran `pdftotext -layout`. Page ~21 contains a **dictionary-specific
prohibition that appears nowhere in the LIWC-22 EULA**:

> "Important reminder: LIWC dictionaries are for research purposes only and cannot be shared with
> other labs. **Any commercial use of the LIWC dictionaries is forbidden.** If you would like to use
> part or all of any LIWC dictionary, contact LIWCpermissions@receptiviti.com. Note that Receptiviti,
> Inc. oversees all commercial use and licensing of LIWC."

Two things follow:
1. This is the most on-point sentence in any source I opened. The claim says "uses the LIWC-22
   dictionary"; the vendor says commercial use of the dictionaries is forbidden, full stop.
2. It appears in the context of the **Export Internal Dictionaries** feature — i.e. the vendor
   anticipated that a licensee would export the word lists and closed that route explicitly.

Caveat I must state: this is the LIWC**2015** manual, not the LIWC-22 manual. It is direct evidence of
the vendor's position on "the LIWC dictionaries" as a class (the same S3 bucket, same rights-holder,
same permissions address), and the LIWC-22 EULA covers LIWC2015's dictionary too. But it is not
LIWC-22-specific text. I grep'd the LIWC-22 Development Manual [corpus] for `share|commercial|
permission|forbidden|copyright` — it contains no equivalent dictionary clause, only the cover-page
statement (§4 below). So the LIWC-22-specific prohibition rests on the EULA's "any of its components",
not on a dedicated dictionary sentence.

The same manual also gives the original, blunter form of the summary-variable disclosure:
> "Four summary variables based on algorithms that the Pennebaker Lab has published over the last
> several years. ... **Due to prior commercial agreements, the precise algorithms are not available.**"

---

## 4. Are the four summary variables themselves proprietary? — Yes, and the vendor says so twice

**LIWC-22 Development Manual, p.7** [corpus, lines 309-311, my own re-read]:
> "measures are calculated, then converted to percentiles based on standardized scores from large
> comparison corpora. **The summary variables are the only non-transparent dimensions in the LIWC-22
> output.**"

**liwc.app/help/liwc, retrieved this session, verbatim:**
> "LIWC-22 contains four summary measures: Analytical Thinking, Clout, Authenticity, and Emotional
> Tone. Each of the summary measures are algorithms derived from various LIWC variables based on
> previous empirical research. The numbers are standardized scores that have been converted to
> percentiles (based on the area under a normal curve) ranging from 1 to 99. **Although the algorithms
> are proprietary**, you can compute them by going to the research articles on which they are based."

Careful reading — this sentence is routinely over-read in both directions:
- It **does** state the algorithms are proprietary. So Analytic/Clout/Authentic/Tone as *LIWC
  variables* cannot be reimplemented to spec.
- It **does not** grant any licence. "You can compute them by going to the research articles" is a
  statement of scientific fact about the literature, not a permission to use LIWC. And it is
  hedged/false in practice: the underlying constructs are published, but the weights and the
  raw→percentile transform are not, so what you can compute is a *correlate*, not the variable.
- The percentile transform depends on the Test Kitchen corpus, which the manual says [corpus, lines
  359-360, 1484]: "the Test Kitchen corpus is not readily available for research use and cannot be
  made publicly available" and "the Test Kitchen corpus is not public and cannot be shared in raw
  form." So even a licensee cannot reproduce the normalisation.

**Separate check — is the *naming* proprietary?** I found no trademark assertion for the variable
names. liwc.app's homepage carries no ™/® marks (grep'd: zero hits). The Receptiviti terms define
"Company Marks" as "the Company's proprietary trademarks, trade names, branding, or logos" without
enumerating them, and my USPTO API attempt returned 404 (endpoint moved), so I could not check the
register. **UNVERIFIED**: whether "LIWC" is a registered mark. I decline to assert either way.
Design consequence regardless: naming our own field `clout` and shipping a number that is not LIWC's
Clout is a misrepresentation problem independent of trademark law.

---

## 5. The automation trap: the CLI and the permission are disjoint

<https://www.liwc.app/help/cli>, retrieved verbatim:
> "**NOTE: The Command Line Interface for LIWC-22 is only available to academic users.**"

and on the same page:
> "The CLI makes it easy for users to integrate their LIWC analyses into their typical workflow and
> analytic pipelines. For example, it is now possible to run LIWC analyses directly from Python or R"
> "the LIWC-22 license validation application is designed to make life much, much easier for folks who
> need to use LIWC in a 'headless' type of environment (e.g., a remote server, HPC environments, etc.)"

So the only pipeline-ready LIWC-22 interface exists exclusively on the licence tier that forbids our
use case. Automated invocation is technically supported and contractually unavailable to us. This is
not a grey area — it is an explicit tier gate on the page documenting the feature.

Corroborating operational blocker from <https://www.liwc.app/help/faq> (retrieved):
> "Every serial number allows for 3 deactivations/reactivations under different users/devices,
> regardless of how many licenses you have purchased. ... it is not possible to deactivate your
> installations in order to switch devices/users in perpetuity."

Three lifetime reactivations per serial makes containerised/CI deployment impossible on its own terms.

<https://www.liwc.app/help/faq>, on who may buy:
> "The LIWC-22 licenses that are available on the web store are only available for use by academics and
> students working in university settings. Non-academic/Commercial licenses are required for all other
> uses, including those working for a for-profit company, non-profit organization, government agency,
> government contractor, or any other type of research institution."
> "Additionally, if you are an academic who is planning to use LIWC for non-academic work, such as
> consulting or advising, a commercial license is required."

<https://www.liwc.app/buy> (retrieved):
> "LIWC-22 cannot be used for research being conducted for, on behalf of, or in conjunction with any
> commercial entity. LIWC-22 may only be used for purely academic research and educational purposes —
> all other use cases require a commercial license."

<https://www.liwc.app/dictionaries> (retrieved) — the dictionary repository is gated:
> "In order to access the LIWC dictionary repository, you need to have a valid, active LIWC-22 license."
> "Note: The LIWC dictionary repository is only available for academic users. If you are a commercial
> user ... please contact Receptiviti."

---

## 6. The permitted path, examined adversarially: Receptiviti API

I retrieved <https://www.receptiviti.com/terms-of-use> in full (750 KB HTML → 161 lines of text),
effective **April 13, 2026**, and also the superseded 2021-09-01 version for comparison.

### 6.1 The claim survives here — there IS affirmative permission

This is where I must report against my own adversarial prior. The grant is explicit:

§2 License Grant:
> "we hereby grant you a limited, revocable, non-exclusive, non-transferable, non-sublicensable license
> during the term of this API Agreement to: (a) use the API solely for your internal business purposes
> in developing Your Applications that will communicate and interoperate with the API"

§1(t): "'Your Applications' means software applications that rely upon or are developed by relying upon the API."

§3(b) carves out product use from the no-redistribution rule:
> "rent, lease, lend, sell, license, sublicense, assign, distribute, publish, transfer, or otherwise
> make available the API, the Scores, or any other output of the API, in whole or in part, **except to
> the sole extent that Your Applications incorporate or rely upon the API in accordance with this API
> Agreement**"

And **Permitted Conditioning Use** is an express safe harbour:
> "Notwithstanding the foregoing restrictions, you may use the Scores as external input features,
> conditioning variables, or control signals in downstream systems or models, provided that: i. such
> systems do not reproduce or approximate the scoring logic of the API; ii. the Scores are not used as
> ground-truth labels or supervisory targets; and iii. continued access to the API is required to
> generate or obtain such Scores."

Further, Receptiviti markets this exact use case. <https://www.receptiviti.com/liwc> lists under
customer outcomes:
> "**Branding & Marketing** — Elevate brand messaging, increase audience engagement, lower customer
> acquisition costs, and maximize ROI."

and <https://www.receptiviti.com/for-marketing-communications> exists as a dedicated page with an
Edelman testimonial. So a brand-voice product is a vendor-anticipated, vendor-solicited use.

**This is why the verdict is not REFUTED.** A blanket "LIWC cannot be used for a brand voice product"
would be wrong and would be caught in the first vendor conversation.

### 6.2 But five constraints materially reshape the product

**(a) Deriving reusable norms/thresholds is prohibited.** §3(h):
> "use the API ... to replicate or attempt to replace the user experience or functionality of the API,
> or otherwise deliver a service, or create software ... that are duplicative or a flow-through of the
> services of the API or that remove a person's or entity's (including Your) need for the API,
> including, without limitation, **by extracting and/or reusing heuristics, thresholds or other
> operational learnings from outputs (including Scores) generated through the API**"

General prohibition paragraph:
> "outputs of the API, including but not limited to Scores, may not be used in any manner that results
> in any model, system, process, workflow, policy, or operational decision-making capability being able
> to produce substantially similar classifications, outcomes, or actions ... **where such use reduces
> or eliminates your functional reliance on the API**, regardless of whether such capability is
> achieved through direct training on the outputs, indirect use during evaluation, or any other
> analytical or operational use."

§1(p) defines "Derivative Scoring System" and §3(c) adds:
> "you may not use the API, the Scores, or any other output of the API to train, fine-tune, supervise,
> reward, evaluate, or otherwise create or improve any Derivative Scoring System, nor to reduce or
> eliminate Your ongoing need to access the API for the generation of such Scores."

Design consequence: a brand's "voice baseline" computed from scored copy and then **stored and reused
to score future copy without API calls** is precisely a reusable threshold extracted from Scores.
The permitted shape is live scoring on every evaluation, with the baseline held as data that still
requires the API to interpret. Note the tension: §3(h) forbids reusing thresholds, while the vendor's
own docs (§6.3) actively sell custom norming. Reconcile in writing with the vendor before building.

**(b) No benchmarking, and it extends to retention.** §3(i):
> "perform, publish, or **retain**, or permit the performing, publishing, or retaining of, any benchmark
> or performance tests or analysis relating to the API, the Scores, or any other output of the API"

This constrains even an internal "LIWC vs our open-stack alternative" evaluation artifact — the kind of
document this very research project is producing. Note this clause is **not new**: it is verbatim
identical in the 2021-09-01 terms, which I retrieved and diffed.

**(c) Termination destroys downstream artifacts.** §12(d):
> "you must cease using and you must destroy and permanently erase from all devices and systems you
> directly or indirectly control, all copies of the API, Company Marks, and all programs, models,
> algorithms, or otherwise that were generated or trained using the API, the Scores, or any other
> output of the API. ... For avoidance of doubt, any models, systems, or artifacts that function as a
> Derivative Scoring System shall be deemed to have been generated or trained using the API."

Combined with the 3-month minimum commitment (pricing page: "Every Receptiviti engagement starts with a
3-month minimum commitment") and §12(b)'s "We may immediately terminate or suspend ... in our sole
discretion at any time and for any reason", the vendor can end the product at will and the customer's
accumulated voice baselines must be destroyed.

**(d) The EU/EEA/California restriction is a representation and warranty, not a disclaimer.** This is
the constraint I consider most under-weighted in the research phase, and it is fatal for an
Adobe-scale deployment. Preamble, immediately before the acceptance block:
> "The API is not intended to be used by or in relation to the personal information of persons in the
> State of California or in the European Union or European Economic Area, or with or in relation to
> personal information relating to persons in those locations ('**Restricted Areas**')."

Then the all-caps acceptance block converts it into a warranty:
> "BY CLICKING THE 'SIGN UP' BUTTON ... YOU ... (B) **REPRESENT AND WARRANT** THAT YOU HAVE THE RIGHT,
> POWER, AND AUTHORITY TO ENTER INTO THIS API AGREEMENT, INCLUDING WITHOUT LIMITATION THAT YOU **WILL
> NOT AND DO NOT INTEND TO USE OR ACCESS THE API IN ANY MANNER RELATED TO THE RESTRICTED AREAS**"

Coupled with §10 (full indemnification of Receptiviti) and §11 (liability capped at **$50** in the
aggregate). Brand copy is often not personal information, so this may be navigable for brand-voice
work specifically — but any feature that scores *user-generated* text (reviews, social replies,
support transcripts) from EU or California persons breaches a warranty, and the risk allocation is
entirely one-sided. This needs a legal decision, not an engineering one.

**(e) It is not clear the API serves LIWC-22 at all.** I independently re-verified the research
phase's most surprising claim, and it holds:
- <https://docs.receptiviti.com/api/v2.openapi.yaml> (884 lines, fetched): `grep -i liwc` returns
  **only** `liwc15: description: LIWC15 scores` and `liwc_extension: description: LIWC Extension
  scores` (lines 402-407, plus the same two keys in the response example at 438-439). There is no
  `liwc22` key anywhere in the spec.
- <https://docs.receptiviti.com/frameworks/proportional-frameworks/liwc> (fetched) states:
  "**The LIWC dictionary is composed of approximately 6,400 words, word stems, and select emoticons.**"
  and "the word *cried* is part of **five** different categories: sadness, negative emotion, overall
  affect, verbs, and past focus."
  Compare LIWC-22 Development Manual p.6 [corpus, lines 204-208]: "composed of **over 12,000** words,
  word stems, phrases, and select emoticons" and "the word cried is part of **10**-word categories:
  affect, tone_pos, emotion, emo_neg, emo_sad, verbs, focuspast, communication, linguistic, and
  cognition." The API doc's example response likewise uses LIWC2015-era names
  (`positive_emotion_words`, `informal_language`).
- The same page says "LIWC 2015 classifies language into 94 psychologically-relevant categories, and
  LIWC22 has expanded that number to 102" — i.e. it is *aware* of LIWC-22 while documenting 2015's
  dictionary size and 2015's hierarchy.
- <https://docs.receptiviti.com/faq> confirms the two are not numerically interchangeable: "The
  academic version of LIWC and the LIWC API are built on the same specs, but do have some minor
  differences in the way they count words. For example, '10,000' is counted as one word in the LIWC
  API, but as two words (ten thousand) in the academic version."
  The LIWC framework page publishes a nine-row API-vs-desktop tokenisation difference table, and notes
  API scores range 0 to 1 while desktop scores are percentages.

**Therefore: on public documentation, the commercially licensable path appears to deliver LIWC2015,
not LIWC-22.** That is a direct hit on the claim's wording. I cannot prove the negative — the docs may
lag the implementation, and I have no API key to test — but the team cannot assert "our product uses
the LIWC-22 dictionary" on the strength of anything published. This must be confirmed in writing
with Receptiviti sales before it appears in a design document.

**(f) Cost and gating.** <https://www.receptiviti.com/pricing> (retrieved): "Web API starts at
$500/month (expansion frameworks); **Core frameworks $1,000 each**" with "Usage tiers: 250k, 1M, or
10M words/month", and "Many organizations begin with one or both of our Core frameworks — Big Five
Personality or **LIWC & LIWC Extension**." So LIWC is a $1,000 Core framework, not the $500 entry
point. <https://docs.receptiviti.com/faq>: "LIWC is not available via self-checkout, so you need to
contact our sales team to add the package to your plan." A containerised option exists per
<https://www.receptiviti.com/api> ("Containerized deployment — Run the API inside your own
environment. No data leaves your infrastructure. HIPAA-ready.") but pricing is "contact us".

### 6.3 One finding that cuts FOR the product, which I went looking to disprove

I expected the research phase's "you may not derive norms" conclusion to be airtight and tried to
confirm it. It is not airtight: **Receptiviti sells custom norming as a documented feature.**

<https://docs.receptiviti.com/norming-and-base-rates> (retrieved):
> "Establishing your own norms allows for tailored comparisons that reflect the specific populations or
> contexts relevant to your analysis. Using different norming contexts—such as **industry-specific
> language, cultural variations, or genre-based benchmarks**—enhances the precision and relevance of
> your insights."

<https://docs.receptiviti.com/norming-and-base-rates/norming>:
> "3. A Custom Norming Dataset: With custom norming, the scores for each data point are compared only
> against the data that you have provided for custom norming, making it reflective of your use case and
> data sources."

The OpenAPI spec backs this with real endpoints: `POST /norming/custom` ("Create a new custom norming
context"), `/norming/custom/{customContext}/one` and `/two` (first- and second-pass norming),
`GET /norming` ("A list of both Receptiviti and custom norming contexts"), and
`/analyze` variants that take a norming context (lines 32-277 of v2.yaml).

This directly addresses the register-mismatch problem the rest of the research identified (no marketing
copy in LIWC's Test Kitchen norms) — the vendor's answer is "bring your own corpus and norm against it,
server-side." Crucially, that is *compatible* with §3(h), because the norm lives inside the API and
continued API access is still required. It is the derived-and-exported threshold that is prohibited,
not the norming concept.

**But one caveat I could verify:** the norming docs say normed measures are "such as those found in
Receptiviti's **Big 5 Personality, Needs and Values, DISC, and Fast and Slow Thinking** frameworks."
LIWC is documented under **Proportional** Frameworks, a different category. I could not confirm from
public docs that custom norming applies to LIWC measures at all (`/frameworks/normed-frameworks` and
`/frameworks/proportional-frameworks` both 404). **UNVERIFIED — must be asked.**

---

## 7. Architecture C, closed off separately

Even setting the EULA aside, "reimplement LIWC-22" fails on availability, not just permission:
- Word lists: `liwc.app/dictionaries` is serial-number gated and academic-only (quoted §5).
- Dictionary export from a licensed copy: prohibited by the LIWC2015 manual's "Any commercial use of
  the LIWC dictionaries is forbidden" and by the EULA's "use for any derivative works ... any of the
  LIWC components for any purpose."
- Summary variables: proprietary per two vendor sources (§4), and the percentile norm corpus "cannot
  be made publicly available" [corpus].
- What IS available: the norms **workbook**. I re-verified the local copy at
  `research/LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx`
  (60,349 bytes; internal `docProps/core.xml` shows created 2022-01-29, modified 2022-12-15). It is
  linked from manual footnote 3 [corpus, line 643] and downloadable without auth. **I searched its
  shared-strings table (136 strings) for `copyright|licen|rights|permission|cite` — zero hits.** So the
  workbook ships with *no* licence grant. Under my brief's rule, absence of a permissive clause is a
  blocker: freely downloadable ≠ licensed for commercial redistribution. It is safe to *read*; it is
  not established as safe to *ship*.

---

## 8. The one LIWC-adjacent capability that is cleanly usable

Language Style Matching is a *method*, not a dictionary. Its formula is published in the peer-reviewed
literature, and the vendor's own help page describes the modes without asserting proprietary status.
<https://www.liwc.app/help/lsm> (retrieved):
> "One-to-Many Comparison — Use when interested in the fit of each person within the whole group. LSM
> is calculated between each person and the combined (i.e., weighted average) language of the rest of
> the group members."
> "despite the simplicity of the formula above, there are many ways that LSM can be calculated"

Note the vendor publishes the formula only as an **image** on that page (the retrieved text says "Below
is the formula" with no formula following). So the equation must be sourced from the literature, not
from liwc.app. And LSM computed over a non-LIWC function-word inventory (e.g. spaCy POS, or a
clean-room dictionary) carries no LIWC licence burden at all — the categories are grammatical, not
proprietary word lists.

---

## 9. What I could not verify

1. Whether the Receptiviti API actually serves the LIWC-22 dictionary. Public docs say 6,400 words /
   5 categories for `cried` / `liwc15` response key — all LIWC2015. No API key to test. **This is the
   single most important open question and it goes to the literal wording of the claim.**
2. Whether custom norming is available for LIWC (proportional) measures, or only for normed frameworks.
3. Whether any commercial licence for the LIWC-22 **desktop binary + CLI** exists at any price. No
   product page, no SKU, no published terms. `liwc.app/buy`'s "Purchase Commercial License" link goes
   to a marketing page with a contact form.
4. The commercial licence text itself. Not published anywhere. Everything in §6 is the *API* agreement,
   which may not be the same instrument as a dictionary licence.
5. Whether "LIWC" is a registered trademark. USPTO API endpoint returned 404; liwc.app carries no ™/®.
6. Whether the freely-downloadable norms workbook may be redistributed. No licence text in the file.
7. Container-API pricing and terms — "contact us" only.
8. The contractually-binding API Documentation is at `https://dashboard.receptiviti.com/docs`
   (§1(b), (c)), which is auth-gated. The public `docs.receptiviti.com` I read is NOT the document the
   contract incorporates. Every doc-based finding above therefore rests on non-binding material.

---

## 10. Narrowest clearly-permitted posture

Stated so it can go into a design doc as-is:

1. **Do not ship, embed, export, or derive from any LIWC dictionary of any version.** Prohibited by
   the LIWC-22 EULA ("any of its components", "use for any derivative works ... for any purpose") and
   by the LIWC2015 manual ("Any commercial use of the LIWC dictionaries is forbidden").
2. **Do not buy an academic licence for this.** It forbids commercial use, third-party analysis,
   revenue-earning use, and "a product or service built around the LIWC program" by name; the CLI that
   makes automation possible is academic-only; and 3 lifetime reactivations kills containerisation.
3. **If LIWC scores are required, the only path is a paid Receptiviti API subscription** — LIWC is a
   $1,000/month Core framework on top of a $500/month base, sales-gated, 3-month minimum — used as a
   live runtime dependency, calling the API for every scoring event.
4. **Under that subscription: never persist derived thresholds or train anything on Scores.** Use
   server-side custom norming contexts rather than exporting brand baselines. Do not retain internal
   benchmark analyses of the API. Expect to destroy all Score-derived artifacts on termination.
5. **Get legal sign-off on the Restricted Areas warranty before any EU/EEA/California text touches the
   API**, given $50 liability cap plus full indemnity.
6. **Confirm in writing with Receptiviti that the API serves the LIWC-22 dictionary** before any
   document, spec, or customer-facing material says "LIWC-22". Public docs indicate LIWC2015.
7. **Build the default product on the licence-free stack**: spaCy-derived grammatical categories
   (articles, prepositions, pronouns, auxiliaries, negation, tense), published open lexicons with
   verified licences, the published CDI formula as *our* metric under *our* name, and Language Style
   Matching over a clean-room function-word inventory. Treat LIWC as an optional, separately-licensed
   validation reference — never the core dependency.
8. **Never name an output field after a LIWC variable** (`clout`, `authentic`, `tone`, `analytic`)
   unless the number came from a licensed LIWC run. Those four are proprietary and non-reproducible;
   a same-named field computed differently is a misrepresentation regardless of licence.
