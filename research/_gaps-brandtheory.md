# Unresolved Research Questions — Brand Voice Theory & Construct Measurement

**Purpose.** Catalogue of every question in `07-brand-voice-theory.md` and
`verify-construct-mapping.md` that our own notes record as unclosed, for handoff to an external
researcher who has web search (this project never had one — three separate verifiers flag that
`WebSearch` was unavailable for the entire project, and `verify-construct-mapping.md` §8 demonstrates
the cost: a prior agent's "no such study exists" conclusion was wrong, and the Xu et al. 2016 paper
existed all along).

**Written:** 2026-08-03. Source files read in full:
- `research/07-brand-voice-theory.md` (1,939 lines)
- `research/verify-construct-mapping.md` (611 lines)

**Cross-checked for closure against:** `12-dossier-reconciliation.md`, `13-verified-citations.md`,
`14-web-verified-additions.md`, `09-completeness-critique.md`, `BRAND_VOICE_METRICS.md`,
`BRAND_VOICE_CAPABILITIES.md`, `BRAND_VOICE_DESIGN.md`, `task_plan.md`.

**Rule I followed on precision.** Where our notes are vague about *what exactly* was unresolved, I
say the notes are vague rather than inventing a sharper question. Every citation, DOI and URL below
is transcribed from our notes; I invented none.

---

## A. THE PREMISE GAP (highest value — gates the product)

### A1. Does a brand's own LONG-FORM copy predict independently measured brand-voice / brand-personality perception better than R² ≈ 0.10?

**What is unknown.** Xu et al. (2016), ICWSM, doi:10.1609/icwsm.v10i1.14733 — the one study that ran
the exact experiment — measured brand-authored copy against survey-measured Aaker traits and found
**Official Announcement R² ≈ 0.10, significantly the weakest of three signals (p < 0.01)** versus
User Imagery ≈ 0.25 and Employee Imagery ≈ 0.25 (Figure 3 combined weights: 40.9% / 38.0% / 21.1%).
But their brand-authored channel was **680,056 tweets averaging 14.0 words**. Whether long-form
website / blog / email copy does better is untested by anyone.

**Why it matters.** Our tool reads *only* the brand-authored channel. If long-form performs no
better than 14-word tweets, the product is operating on the weakest leg of a tripod and every
"perceived voice" framing needs to be dropped in favour of pure within-brand description. If
long-form performs materially better, the reception framing survives.

**Already tried.** OpenAlex free-text searches (6 distinct queries recorded in
`verify-construct-mapping.md` §8, incl. `brand personality text analysis advertising language LIWC`
→ 321 hits, none on point; `organizational identity linguistic style consistency corporate
communication computational` → 10 hits, none on point). No WebSearch available. Xu et al. themselves
close the sample-size escape route with an undersampling footnote, so it is not an artefact.

**What a good answer looks like.** Either (i) a citation with unit of analysis, corpus length
distribution, and R²/effect size for a long-form brand-authored channel against a validated
perception scale; or (ii) a documented, searched absence — which is itself the finding, and lets us
state "untested" rather than "disproven."

**Notes verbatim (`verify-construct-mapping.md` §8):** *"Whether Xu et al.'s 'Official Announcement
is weakest' result generalises beyond Twitter... Nobody has tested it. This is the single most
important open question for the tool's premise and I am not going to paper over it."*

---

### A2. Does ANY study measure brand personality on a validated scale, independently measure stylometric/dictionary features of that same brand's copy, and report the correlation — beyond Xu et al.?

**What is unknown.** `07` §2.4 recorded this as "the single biggest evidentiary hole in the tool's
premise." `verify-construct-mapping.md` §0 **refuted** the note by finding Xu et al. So the claim
"no such study exists" is already falsified once. Whether there are others — particularly any using
LIWC-22-era categories rather than LIWC2001, or any on non-Twitter channels — is unknown.

**Why it matters.** Xu et al. is LIWC2001-era. Per `03-methodology-pitfalls.md`, the `Relativity`
and `Inclusive` branches were deleted in LIWC-22, so **the 12.2% Relativity contribution cannot be
reproduced on LIWC-22 at all.** A second, modern study would either corroborate the ~0.10 ceiling or
show it is an artefact of a 25-year-old category set.

**Already tried.** As A1. Note the explicit methodological lesson recorded in `14` §2: descriptive
keyword search is a weak existence test; exact-title and DOI resolution is the reliable one.

**What a good answer looks like.** Citations with: which personality/voice scale, N brands, N
raters, which feature set, which channel, and the reported R²/r per dimension.

---

### A3. What does committee editing / copyediting do to a stylometric signal?

**What is unknown.** `verify-construct-mapping.md` §4: OpenAlex search `effect of editing on
authorship attribution stylometric signal copyeditor` returned **count 0**. Verbatim: *"There is no
literature I could find on what committee editing does to a stylometric signal. This is a genuine
gap, and it is the gap the tool sits in."*

**Why it matters.** Brand copy is multi-authored, legally reviewed, and copyedited. Every stylometric
threshold we quote (Eder's ~5,000 words, §D1 below) comes from single-authored literary prose. If
editing attenuates the authorial signal substantially, our word-count floors are too low; if editing
*imposes* a house signal, brand-level attribution may actually be easier than author-level. We have
no evidence either way, and the direction of error is unknown.

**Already tried.** One OpenAlex query, count 0. No forensic-linguistics, journalism-studies, or
translation-studies literature was searched.

**What a good answer looks like.** Any empirical study measuring authorship-attribution accuracy or
function-word profile stability before vs after professional editing — forensic linguistics, house-style
studies, or newsroom corpora would all count.

---

## B. EFFECT SIZES WE COULD NOT VERIFY ON LINGUISTIC-FEATURE → OUTCOME LINKS

These are the rows in `07` §7.2 marked EMPIRICAL where we have the *direction* but not the *magnitude*,
or where the operationalisation is behind a paywall. Every one of them is currently cited in our
metric documentation.

### B1. Berger & Milkman (2012) — how was AROUSAL operationalised, and with which lexicon?

**What is unknown.** `07` §3.5 and the Sources list item 44: *"COULD NOT VERIFY: their
operationalisation of arousal."* Full text paywalled (DOI 10.1509/jmr.10.0353; OpenAlex reports no
OA copy; there is an SSRN preprint 10.2139/ssrn.1528077 and a practitioner version in *GfK Marketing
Intelligence Review* 5(1):18–23, doi:10.2478/gfkmir-2014-0022, which our notes flag as *"the
likeliest freely-readable route"* and which was never opened).

**Why it matters.** This is the canonical cite for "emotion in text predicts sharing" and our notes
establish it is routinely **mis-cited**: the driver is arousal, not valence, and LIWC-22 has no
arousal dimension. `verify-construct-mapping.md` §7 lists "'Emotional resonance' / 'virality' from
`Tone` or `tone_pos`" as a MAY-NOT-CLAIM. If we ever want an arousal feature we need to know what
lexicon they used and whether it is licence-clean. Warriner/Kuperman/Brysbaert (2013) VAD norms are
the obvious candidate but our notes never confirm Berger & Milkman used them — and those norms are
bronze-OA with **no explicit commercial grant** (`13` §3 item 15).

**Already tried.** Publisher paywall; abstract reconstructed from the OpenAlex inverted index. The
GfK open version was identified but never fetched.

**What a good answer looks like.** The named lexicon or coding scheme, whether it was human-coded or
dictionary-based, and — if dictionary — the licence terms. The GfK version may answer this for free.

---

### B2. Kronrod & Danziger (2013) — how was figurative language DETECTED computationally?

**What is unknown.** `07` §3.6 item 3 and Sources item 45: *"COULD NOT VERIFY how Kronrod &
Danziger detected figurative language computationally (human coders vs a lexicon). Full text
paywalled"* (DOI 10.1086/671998).

**Why it matters.** Two decisions ride on this. (1) Our notes use this paper as the evidence that
figurative-language effects are **moderated by hedonic vs utilitarian product category** — which is
the citation behind the "product category is a mandatory covariate for cross-brand comparison"
constraint in `07` §7.3. If the detection was human coding, the moderation finding stands but is
useless as a recipe. (2) `07` §7.2 row 4 recommends **not shipping a humour dimension at all**,
partly on the grounds that figurative/metaphor detection "is not something LIWC does and is hard in
spaCy." A published computational method would reopen that.

**Already tried.** Paywall. Two earlier conference versions were located by DOI (10.1037/e621072012-028,
10.1037/e620972012-033) but not opened.

**What a good answer looks like.** Whether detection was human coders (report ICC / agreement) or
automated (report the lexicon/classifier and any validation against human judgement).

---

### B3. Grieve (2007) — WHICH of the 39 measurement types actually won?

**What is unknown.** `07` §6.2 and Sources item 41. We have the abstract's conclusion (combining
many measurement types beats any single one) but **not the ranking**. Verbatim: *"COULD NOT VERIFY
which of the 39 measurement types performed best. That is the part I actually wanted, and it is in
the full text. UNKNOWN."*

**Why it matters.** This is the single best published head-to-head evaluation of stylometric feature
families on one dataset. Our feature set (closed-class function-word rates, punctuation rates,
dependency features, CDI, MATTR) was assembled from what is *computable and licence-clean*, not from
what is *empirically best-performing*. If Grieve's winners include something we omitted — character
n-grams, punctuation-only, word-length distributions — that changes the metric set.

**Already tried.** OpenAlex lists an OA location at `https://lirias.kuleuven.be/handle/123456789/331335`
which resolved to a **JS-only Primo discovery shell**. `13` §5 item 26 records the OA status as
**green with an accepted version in Lirias (KU Leuven)** — so a working repository copy is believed
to exist and we simply could not fetch it.

**What a good answer looks like.** The ranked table (or top ~5) of measurement types by attribution
accuracy, with the metric used.

---

### B4. Meire, Coussement, De Caigny & Hoornaert (2022) — the whole paper

**What is unknown.** Method, feature set, and findings. `07` §3.9 and Sources item 42:
*"COULD NOT VERIFY the method, which features, or the findings"* — ScienceDirect returned **403**,
and OpenAlex stores **no abstract**. DOI 10.1016/j.indmarman.2022.09.006, *Industrial Marketing
Management* 106:292–307, "Does it pay off to communicate like your online community? Evaluating the
effect of content and linguistic style similarity on B2B brand engagement."

**Why it matters.** Our notes call it *"the closest published match to framing (d)"* — brand-to-audience
style similarity as a predictor of engagement — and rank it **"High-priority acquisition target,
second only to Humphreys & Wang."** It is also B2B, which is our likely first market. If it reports
a usable effect size for style similarity → engagement, that is the only outcome-anchored evidence
for the LSM-shaped framing, which currently rests entirely on Ireland & Pennebaker's *reliability*
claim plus a published finding that humans don't perceive what LSM measures (§C1).

**Already tried.** ScienceDirect 403. No abstract in OpenAlex. No repository or author-hosted copy
searched.

**What a good answer looks like.** How "linguistic style similarity" was computed (LSM? cosine on
function words? something else), the engagement outcome, the effect size, and N.

---

### B5. Cruz, Leonhardt & Pezzuti (2017) — the effect sizes

**What is unknown.** `verify-construct-mapping.md` §4 and §8: abstract obtained verbatim via
OpenAlex, **effect sizes UNVERIFIED** (the Uchile repository record showed no OA PDF).
DOI 10.1016/j.intmar.2017.05.001.

**Why it matters.** This is described in our notes as *"the one brand-specific experimental link
from a LIWC-countable feature (`you`) to a receiver-side outcome"* — second-person pronoun presence
raising involvement and brand attitude, moderated by collectivism. `14` §1.1 then elevates it: the
pronoun profile becomes *"the best-evidenced feature bundle in the whole metric set for commercial
outcomes,"* and `second_person_rate` is one of our cheapest metrics (N_req = 1,057 words). We are
leaning on a paper we have read only the abstract of.

**Note:** `14` §1.1 records this paper as **open access (green)**, so a repository copy should be
findable — we simply did not find it.

**What a good answer looks like.** The reported effect sizes (F/β/d), the N per study, and whether
the field study on Facebook brand posts reports a separate coefficient from the two experiments.

---

### B6. Humphreys & Wang (2018) — the six-stage dictionary procedure, the construct-validity protocol, and the sampling/statistical guidance

**What is unknown.** `07` §3.1 and Sources item 34. Full text paywalled (OpenAlex: `oa_status =
closed`, `any_repository_has_fulltext = false`). We know from a search snippet of the Springer
chapter that the article *"walk[s] through a sample text analysis of top-down dictionary methods
across six stages"* but **could not read what the six stages are.** Also missing: the
construct-validity/reliability protocol, the sampling and statistical guidance, and any
LIWC-specific validation advice.

**Why it matters.** Our notes call it **"the single most important acquisition target for the
project"** and *"explicitly the methodology touchstone; the tool's validity argument will be judged
against it."* Our validation plan (`BRAND_VOICE_METRICS.md` §6) was designed without it.

**Already tried (five routes, all recorded).** OUP landing page (abstract only); ResearchGate PDF
link returned a 17-byte placeholder; Springer chapter PDF `10.1007/978-3-319-57413-4_26` returned
HTML not PDF; Springer landing page redirects to `idp.springer.com` auth; two guessed author-hosted
URLs 404'd.

**Named cheaper substitutes our notes identify but never obtained:** Humphreys, "Automated Text
Analysis," in *Handbook of Market Research*, pp. 633–664, doi:10.1007/978-3-319-57413-4_26 (2021),
whose snippet says it *"reprints material from the Web Appendix"* of the JCR article; and the earlier
online-first version doi:10.1007/978-3-319-05542-8_26-1 (2018), pp. 1–32.

**What a good answer looks like.** The six stages named, and the construct-validity checklist. If the
handbook chapter reprints the Web Appendix, that appendix alone may close it.

---

### B7. Frontiers in Psychology (2021) "Measuring Internet Slang Style in the Marketing Context" — the actual findings

**What is unknown.** `07` §2.4 and §3.9 pointer list, Sources item 48. We have only a search snippet
saying slang dimensions *"align with brand personality dimensions"* but have **"no influence on brand
attitude."** Our note says explicitly: *"I did not open the full text. Treat as a pointer only."*
doi:10.3389/fpsyg.2021.751806, and the URL was recorded, so it is open access.

**Why it matters.** If a slang-style instrument genuinely aligns with brand personality dimensions
*and* has no effect on brand attitude, that is a directly relevant negative result about the
style→perception→outcome chain. It is also the only candidate we found for a *published, validated
style instrument in a marketing context* — which would be prior art for the whole product category.

**Already tried.** Nothing; recorded as a pointer only. This one is cheap — the paper is open access.

---

### B8. Mohammadinodooshan & Carlsson (2025) ICWSM — the effect sizes and the engagement definition

**What is unknown.** `07` §3.9: *"No effect sizes, coefficients, CIs, or significance levels appear
in the abstract — those need the full PDF. UNKNOWN. Also unstated: which interaction types compose
the engagement rate."* doi:10.1609/icwsm.v19i1.35871, 5.5M tweets, 1,553 news publishers, 480M
interactions; four LIWC dimensions (Analytic, Clout, Perceptual, Risk). Public code exists at
`https://github.com/alireza-mon/liwc-news` and our notes say it is *"worth reading"* — nobody read it.

**Why it matters.** It is the largest-scale demonstration that dictionary features → engagement is a
workable analysis, and its headline pattern (effects **moderated by publisher type**, so no
context-free "high Clout is good") is one of our arguments against absolute scoring. But we cite a
directional pattern with no magnitudes. ICWSM is diamond OA via AAAI OJS, so the PDF should be free.

**Note this is a partial-drop candidate:** the paper uses Clout, which we refuse. The *moderation*
finding and the engagement-definition question survive; anything about reproducing their Clout
result does not.

---

## C. THE LSM / STYLE-SIMILARITY GAP

### C1. Ireland & Pennebaker (2010) — what are the 9 function-word categories, and what is the LSM formula?

**What is unknown.** `07` §3.8, §5(d), §7.3, and Sources item 40. Both the category list and the
formula. Verbatim: *"THE FORMULA IS PUBLISHED ONLY AS AN IMAGE (`/static/images/help/lsm/lsm-01.png`),
so I could not read it as text and will not reconstruct it. UNKNOWN as far as this session goes. The
full list of the 9 function-word categories is also not enumerated on that page — only examples
('articles, prepositions, conjunctions, and so on')."* The authoritative list is in the paper
(doi:10.1037/a0020386, *JPSP* 99(3):549–571) which is **paywalled at APA**. The only fragment we do
have is that *"the 0.0001 in the denominator is there to prevent dividing by zero."*

**Why it matters.** `07` §5 rates LSM/framing-(d) as *"the best-grounded framing here, and the one
whose limits are best documented,"* with a vendor-supported **One-to-Many mode** that is *"exactly
the 'is this asset on brand?' shape."* But it currently appears **nowhere** in
`BRAND_VOICE_METRICS.md`, `BRAND_VOICE_ARCHITECTURE.md` or `BRAND_VOICE_DESIGN.md` — grep finds no
LSM metric shipped. Our notes' own action item is unambiguous: *"Action: get the 9 categories from
the primary paper before implementing LSM."* Whether we can ship a function-word style-distance
metric at all turns on this.

**Second cite our notes name but never opened:** Gonzales, Hancock & Pennebaker (2010),
*Communication Research* 37(1):3–19, doi:10.1177/0093650209351468 — listed in the LIWC docs as the
other key LSM source and a possible alternative route to the formula.

**Already tried.** APA paywall on the paper; liwc.app publishes the formula only as a PNG the
fetcher could not read. No preprint, dissertation, or third-party reimplementation was searched.

**What a good answer looks like.** The nine category names verbatim, and the per-category similarity
formula with the composite step. Any reimplementation (R/Python package, replication paper) that
states both would also do — but it must be traceable to the paper, not to a blog.

**Licensing note for the researcher.** We are LIWC-free by decision. The nine *categories* are
closed-class function-word classes we can build word lists for ourselves; what we need is the
category definitions and the arithmetic, not LIWC's dictionary.

---

### C2. What is the empirical distribution of LSM scores on real text — do they compress at the ceiling?

**What is unknown.** `07` §5(d) failure mode 5, flagged explicitly as unverified: *"Function-word
rates are high and relatively stable across English text, so LSM scores cluster high (`[INFERENCE]`
— I did not verify the empirical distribution) and small differences may be hard to interpret."*

**Why it matters.** If LSM on marketing copy occupies, say, 0.85–0.95 with a within-brand SD of
0.01, then a "your asset scored 0.89" readout is uninterpretable noise and the metric should be
reported as a percentile against a brand-internal distribution, not as an absolute. This is a UI
and thresholding decision, not just a curiosity.

**Already tried.** Nothing — recorded as an inference, not a measurement.

**What a good answer looks like.** Any published descriptive statistics (mean, SD, range) of LSM
scores on a text corpus, ideally on written/edited prose rather than dyadic conversation.

---

## D. STYLOMETRIC TRANSFER AND WORD-COUNT THRESHOLDS

### D1. Does Eder's ~5,000-word saturation transfer from literary prose to marketing copy?

**What is unknown.** `07` §6.1 states the caveats explicitly and marks the transfer as
`[INFERENCE]`: *"(i) this is authorship attribution on literary prose, not brand voice on marketing
copy; (ii) transfer is `[INFERENCE]` — marketing copy is more formulaic and more multi-authored than
novels, **which could push the requirement either way**; (iii) the finding is about identifying an
author, which is framing (b); it does not directly license a threshold for (a), (d), (e) or (f)."*

**Why it matters.** This is the number a customer asks first. Our own measured floors (336 words for
anything, 654 for the CDI, ~25,000 per brand per channel for between-brand comparison) were derived
from binomial/multinomial arithmetic on LIWC's norm table, whose `Total` column contains **zero
marketing copy** — `verify-min-text.md` §12 says the thresholds should be recomputed on a real
marketing corpus and *"the direction of error is unknown per variable."* An independent
authorship-attribution or register-classification result on *commercial/edited* text would either
corroborate or move the whole gate table.

**Already tried.** Eder (2015) preprint read in full. Two adjacent Eder papers were located by DOI
but not read: Eder 2013 "Mind your corpus: systematic errors in authorship attribution"
(doi:10.1093/llc/fqt039) and Eder & Rybicki 2012 "Do birds of a feather really flock together"
(doi:10.1093/llc/fqs036) — the latter is relevant to framing (b)'s negative-class problem.

**What a good answer looks like.** A saturation curve or minimum-sample result on non-literary,
edited, or commercial text; or a documented absence, which would let us keep quoting Eder with the
transfer caveat attached rather than silently.

---

### D2. What is the magnitude of the function-word / topic correlation?

**What is unknown.** Flagged in `verify-topic-confound.md` §7 item 1 and escalated in
`09-completeness-critique.md` §5.6: Mikros & Argiri (2007) is *"the only source that directly claims
function words correlate with topic, available only as Stamatatos's characterisation. The magnitude
of the function-word/topic correlation is therefore UNKNOWN, which matters: it is the difference
between 'function words are a good control' and 'function words are a leaky control.'"*

**Why it matters.** This is load-bearing for the entire product. `verify-construct-mapping.md` §3
concludes that the topic confound is *"genuinely neutralisable"* precisely by restricting to
function-word and punctuation categories — a fix it rates stronger than any statistical control,
and one that costs us roughly half the instrument. If function words are a **leaky** control, that
whole argument weakens and the "same-industry comparison only" constraint becomes mandatory rather
than belt-and-braces.

**I am including this even though it originates in a file not assigned to me,** because
`verify-construct-mapping.md` §3 (assigned) is the file whose central argument depends on it.

**Already tried.** Only Stamatatos's secondary characterisation was available. The primary was
never located.

**What a good answer looks like.** The reported correlation or classification-accuracy figure from
Mikros & Argiri (2007), or any later study quantifying how much topic signal survives in
function-word-only feature sets.

---

## E. PRACTITIONER FRAMEWORKS WE COULD NOT OPEN

These are all recorded as `COULD NOT VERIFY` in `07` §1.5–§1.8, with the fetch failure named. They
matter collectively, not individually: our eight convergent voice attributes (`07` §1.9) were
derived from **four** primary sources (NN/g, Mailchimp, Atlassian, Polaris). Adding four more
design systems either corroborates the convergent set or shows it was an artefact of a small sample.

### E1. IBM Carbon / IBM Design Language voice attributes
`https://carbondesignsystem.com/guidelines/content/general/` → **404**;
`.../content/overview/` → fetched but the extractor returned only a truncation notice.
Our note: *"I am deliberately not reporting IBM's voice attributes from memory. If IBM's guide is
needed, retry against the Carbon repo (Carbon is open source) or the IBM Design Language site
directly."*

### E2. Salesforce Lightning Design System voice attributes
`https://www.lightningdesignsystem.com/guidelines/voice-and-tone/` returned only the page title —
JS-driven SPA (`[INFERENCE]`).

### E3. Adobe Spectrum voice-and-tone attributes
`https://spectrum.adobe.com/page/voice-and-tone/` returned only the page title. **Flagged as
especially relevant:** *"Note this is Valentin's own employer's design system, so it may be
obtainable internally — worth doing before the tool ships, since Adobe is the most likely first
user."* Also a **do-not-conflate warning**: principles.design lists "Rational", "Human", "Focused"
as Spectrum **design** principles, **not** voice attributes.

### E4. Intuit content-design voice guidance
All search routes blocked — DuckDuckGo CAPTCHA, Bing returned unrelated Gmail help pages,
Mojeek 403.

**Why E1–E4 matter as a set.** `07` §1.9's convergent attribute list (formality, warmth,
clarity/plainness, humour, enthusiasm, directness/concision, authority, respectfulness) is the
backbone of §7's dimension table, and the inference that **clarity/directness/concision are
"quality" attributes that do not differentiate brands** rests on "nearly every guide wants them" —
a claim about four guides. Four more sources materially changes the confidence on that split.

**What a good answer looks like.** For each: the named voice attributes verbatim, and whether the
page is product-UI voice or marketing brand voice (`07` §1.3 records Atlassian explicitly pointing
staff to *separate internal brand voice guidance for marketing* — so design-system voice ≠ brand
voice, and conflating them is mis-scoping).

---

## F. COMMERCIAL TOOL METHODOLOGY — WHERE WE HAVE ONLY MARKETING CLAIMS OR SNIPPETS

`07` §4 is blunt about the state of this: across seven vendors, **exactly one** published a scoring
formula (Acrolinx, and only via a search snippet), **none** published a dimensional model with
definitions, and **none** published validation evidence.

### F1. Acrolinx — the per-goal score definitions and the score range

**What is unknown.** The overall formula we have is **second-hand**: *"The Acrolinx Score is the
average of all the goal scores rounded to the nearest whole number"* — quoted from a **DuckDuckGo
snippet**, not from the page. Verbatim: *"COULD NOT VERIFY by opening the article — `support.markup.ai`
returns 403 behind Cloudflare ('Just a moment...') to every UA I tried, and the Zendesk API path
returned `RecordNotFound`. The formula above is quoted from a search-engine snippet of that page,
which I regard as reliable-but-second-hand. **The per-goal score definitions and the score range
remain UNKNOWN.**"*

URLs: `https://support.markup.ai/hc/en-us/articles/10210995244178-The-Acrolinx-Score-Explained` and
`https://support.markup.ai/hc/en-us/articles/10210919692562-Scorecard-Essentials`. The 7 goals from
the same snippet set: correctness, clarity, consistency, tone, scannability, words and phrases,
inclusive language. **Also note the domain change:** `support.acrolinx.com` **308-redirects to
`support.markup.ai`** — Acrolinx appears to have rebranded or restructured under "markup.ai", which
is worth knowing before citing any Acrolinx URL in a deliverable.

**Why it matters, two ways.** (1) `12-dossier-reconciliation.md` §3.4 adopted the **two-layer split**
(deterministic rules gate at any length + distributional layer that informs) and its single
strongest supporting observation is that *"Acrolinx and Writer.com use no distributional
psycholinguistic metrics at all. They gate on rule violations."* That claim is currently **inferred
from marketing pages and one snippet.** If it is wrong — if Acrolinx does ship distributional
metrics — the strategic argument for our architecture loses its main external corroboration.
(2) `09-completeness-critique.md` §5.4 records that **no competitor's actual output was ever
inspected**, leaving three questions open that literature cannot close: what the market considers an
acceptable answer; whether there is prior art on the specific outputs we are designing; and whether
competitors report intervals or refusals at all.

**Unverified marketing claims recorded, method not disclosed:** suggestions on "over 87% of your
standards"; "Reach 100% editorial coverage"; **"Acrolinx measures content quality and correlates it
with performance"** (our note: *"the strongest analytical assertion on their site and carries zero
disclosed data source, method, or validation"*); 30% reduction in translation edits (Roche);
15 million brand/style violations at an $80B tech firm; 42% product release acceleration;
$3 million fines avoided.

**What a good answer looks like.** The actual support-article text: how each goal score is computed,
the score range, and whether any check is distributional (rate-based against a corpus) rather than
rule-based. Plus: does the "correlates it with performance" claim have any published basis?

---

### F2. Writer.com — brand-voice dimensions and method, entirely unverified

**What is unknown.** Everything. `07` §4.5 and the summary table at §4.8 list Writer as
**COULD NOT VERIFY / COULD NOT VERIFY / COULD NOT VERIFY**. Fetch record: `https://writer.com/product/`
→ **403**; `https://support.writer.com/` returned only the KB landing page (collection names and
counts, no article text); `https://dev.writer.com/home/introduction` describes an agent platform,
the Palmyra model family, Guardrails and Observability, and **names no style-guide, brand-voice, or
terminology-checking API, lists no endpoints, and mentions no scoring output** — with the honest
caveat that *"the page itself advises using the docs index 'to discover all available pages', so
absence here is not evidence of absence overall."*

**Why it matters.** Same two reasons as F1. Writer is named as the *second* pillar of the
"competitors gate on rules, not distributions" claim that our adopted two-layer architecture leans
on. Our note also flags a positioning question: *"Notable that Writer's current public positioning
is agent-platform, not style-checking — the brand-voice framing may have been de-emphasised. Worth a
re-check before any competitive claim."*

**What a good answer looks like.** Writer's current brand-voice/style-guide feature documentation:
what dimensions (if any) are named, whether anything is scored numerically, and whether any check is
distributional. Also whether the style-checking product still exists as a distinct offering.

---

### F3. Grammarly — is there any scoring underneath the 18 tone labels, and what is the minimum text length?

**What is unknown.** Our notes are precise about the absence: *"'No scoring system is described' — no
numeric scores, percentages, confidence levels, or thresholds anywhere on the page"*; and from the
support article: *"No model, dictionary, rule set, or heuristic is named. **No minimum text length is
stated.** No UI presentation detail (emoji/badge/percentage) is described."* For Brand Tones
specifically: *"The count of brand tones is not disclosed and no individual tone is named on that
page. No conformance score, percentage match, algorithm, or evaluation criteria is disclosed."*

The one real method disclosure we did get — and our notes call it *"the only method disclosure I
found from any vendor about features"* — is that the detector works by *"analyzing your word choice,
phrasing, punctuation, and even capitalization."*

**Why it matters.** Grammarly's design (fixed comprehensible taxonomy, user marks tones in/out) is
the pattern `07` §4.2 recommends *copying in spirit*: *"give the user a fixed, comprehensible
vocabulary and let them mark in/out, rather than asking them to describe their voice in free text.
It is also the cheapest thing for us to build, since our §1.9 convergent attribute list can serve
the same role."* Before we adopt a competitor's interaction model we should know whether it is
backed by anything scored, and whether they publish a length floor — because our product's hardest
commercial constraint is that we **refuse** below 336 words while, per `verify-min-text.md` §5,
*"every competitor will return a number."* That assertion about competitors has never been checked.

**What a good answer looks like.** Any published Grammarly minimum-length behaviour (does the tone
detector refuse on a 5-word input?), the count of Brand Tones, and whether any numeric conformance
score exists in the paid product.

---

### F4. Persado — the "96% correlation with actual campaign performance" claim

**What is unknown.** `07` §4.3: *"The 96% correlation claim is unverifiable — no data source, no
holdout description, no definition of what is being correlated. Record it as a marketing claim."*
Also unknown: *"how the emotional categories were derived or validated,"* and there is *"no full
published list of the taxonomy's dimensions beyond the examples shown."* Several figures on the page
render as **placeholder zeros** ("0%", "+0%"), so only the narrative numbers are legible.

**Why it matters.** Persado is the only vendor whose disclosed approach is **outcome-anchored** —
the language taxonomy validated by conversion lift rather than by resemblance to a style guide —
which `07` §4.3 rates as *"methodologically the strongest position of any vendor here."* If there is
any published or peer-reviewed basis for their scoring, it is the closest thing to prior art for
outcome-validated language measurement, and it would be the strongest available argument that
outcome anchoring beats style-guide anchoring. Note also that Persado's brand-voice check happens
**at generation time** — a generation constraint, not a measurement instrument.

**What a good answer looks like.** Any Persado white paper, patent, conference talk, or peer-reviewed
paper describing the Marketing Knowledge Graph taxonomy or the predictive-scoring validation. A
patent filing would be the most likely disclosure vehicle. Absent that: a clear statement that the
96% figure has no public basis.

---

### F5. Jasper — the word-count minimum for building a brand voice

**What is unknown.** `07` §4.4: *"The page never states how a brand voice gets built. No URL scan,
document/file upload, sample-content ingestion, **word-count minimum**, required number of examples,
or training/fine-tuning step is mentioned."* Our note singles this out: *"For our purposes the
important negative finding is the word-count minimum: **UNKNOWN**. That is precisely the number a
customer will ask us ('how much of our copy do you need?'), and no competitor publishes it."*

**Why it matters.** Direct competitive-positioning input for the number we lead with (336 / 654 /
25,000 words). If any competitor publishes a corpus-size requirement, we can position against it; if
none does, our publishing one is a differentiator — but that framing needs to be true.

**What a good answer looks like.** Any competitor's published minimum corpus size for brand-voice
setup: Jasper, Writer, Frase, Grammarly, or anyone. Docs, onboarding guides, or support articles.

---

### F6. Semrush and Contentsquare — never examined at all

**What is unknown.** `07` §4.7 and Sources item 46: **NOT EXAMINED.** Our note is explicit that its
expectation is a guess: *"Based on the Frase pattern, expect SEO/experience analytics with a
brand-voice generation add-on rather than a voice measurement instrument — **but that is a guess and
should be checked before any competitive-landscape claim.**"*

**Why it matters.** Any competitive-landscape statement in the deliverables is currently incomplete
by our own admission. Low urgency, but cheap to close.

---

### F7. Which brand-voice attributes do BUYERS actually ask to have measured?

**What is unknown.** `14` §4 item 7 and `BRAND_VOICE_CAPABILITIES.md` §5b item 7 record this as a
standing gap: *"Our metric set is derived from what is **measurable**, not from what is **demanded**.
That is a real gap and no amount of literature closes it."*

**Why it matters.** We refuse funny↔serious and respectful↔irreverent (no ground truth), refuse
Aaker's dimensions, refuse Clout/Authentic/Tone. If the attributes buyers most want are exactly the
ones we refuse, the product needs a different sales story — or at minimum a documented answer to
"why don't you measure X?" for the top-requested X. Conversely, if buyers mostly ask for formality,
consistency and rule compliance, our narrow product is well aimed.

**Already tried.** Nothing — this is a market-research question, not a literature question, and the
project had no route to it.

**What a good answer looks like.** Content-strategy or brand-governance survey data (CMI, Contentful,
Acrolinx/Writer commissioned research, Forrester/Gartner analyst notes) naming which voice attributes
teams say they want measured, ideally ranked. Even one credible ranked list changes the metric-set
conversation.

---

## G. SECONDARY / LOWER-PRIORITY UNCLOSED ITEMS FROM THESE TWO FILES

### G1. Geuens, Weijters & De Wulf (2009) — the 12 items, the reliabilities, and their critique of Aaker

**What is unknown.** `07` §2.2 and Sources item 28: *"COULD NOT VERIFY from full text: the exact 12
items, the per-factor reliability figures, the factor→item assignment, or the paper's own critique of
Aaker's BPS."* ScienceDirect **403**; UGent full text marked **"UGent only"**; OpenAlex holds no
abstract and no OA copy. What we do have (from an Academia.edu listing snippet + repository metadata):
5 factors — Activity, Responsibility, Aggressiveness, Simplicity, Emotionality — and 12,789 Belgian
respondents across 193 brands. Working-paper version: Ghent 08-545,
`https://ideas.repec.org/p/rug/rugwps/08-545.html` (never fetched).

**Why it matters — and why it is lower priority.** Our notes' stated reason for caring is narrow and
conditional: *"If we ever want a survey-side criterion to validate text features against, this is the
cheaper instrument to administer (12 items vs 42)."* Our current validation plan uses Pavlick &
Tetreault formality ratings plus a human panel, not a brand-personality scale — and we refuse Aaker
outputs. So this only becomes load-bearing if we run a perception-side validation study.

**Note the honest hedge in our notes, which should be preserved:** the commonly-cited critique that
Aaker's BPS mixes brand-personality with non-personality content *"I saw only gestured at via a
search snippet... I did not open that and am not asserting it."*

**What a good answer looks like.** The 12 items verbatim with factor assignment and per-factor
reliabilities. The RePEc working paper is the obvious free route.

---

### G2. Mälär, Krohmer, Hoyer & Nyffenegger (2011) — which scale, and the per-study effect sizes

**What is unknown.** `07` §2.3 and Sources item 43: *"COULD NOT VERIFY: which brand-personality
scale Mälär et al. used (Aaker vs Geuens vs a reduced set), or the per-study effect sizes. Full text
not reachable."* BORIS Bern repository behind an **Anubis** anti-bot gate; publisher paywalled.
Abstract reconstructed via OpenAlex only. doi:10.1509/jmkg.75.4.35.

**Why it matters.** This is our theoretical support for the **audience-relative** framing —
congruence with the audience predicts emotional attachment, and *"'on brand voice' cannot be defined
purely brand-internally."* `07` §5(d) uses it to argue LSM-to-audience should be a first-class
metric rather than a footnote. If the effect is small, or if it depends on a scale we would not use,
that argument weakens. Lower priority because we do not currently ship an audience-relative metric
at all (see C1 — no LSM in the shipped metric set).

---

### G3. Which LIWC-relevant register/genre norm applies to marketing copy — is there any published register-matched marketing norm?

**What is unknown.** `verify-construct-mapping.md` §8: *"**Any register-matched marketing-copy
norm.** Does not exist publicly; must be built."* Also `verify-construct-mapping.md` §1 confirms by
re-grep that LIWC's 15-corpus Test Kitchen contains **zero marketing, advertising, brand-authored,
or press-release text**, and that the manual gives **no guidance anywhere on applying LIWC to text
with no single author** (grep for `organization|institution|committee|multiple author|collective|
corporate|company` returned only the Receptiviti licence line, the Enron description,
acknowledgements, and bibliography entries).

**Why it matters.** Our register anchors ("more formal than New York Times articles") are the only
interpretable scale we offer, and the nearest available register is journalism. If any published
corpus study reports function-word / punctuation / formality descriptives for advertising or
marketing copy specifically, it becomes an anchor we can name — which is worth more than a
better-fitting model, because naming the reference is our stated honesty mechanism.

**What a good answer looks like.** Any corpus-linguistics study reporting function-word or
formality descriptives on an advertising/marketing/promotional register, with means and SDs. Register
studies from corpus linguistics (Biber-tradition) are the likeliest home.

---

### G4. Is Xu et al.'s Figure 1 / 2 / 4 numeric data recoverable?

**What is unknown.** `verify-construct-mapping.md` §8: *"Xu et al.'s exact Figure 1/2/4 values. Read
visually from bar charts; the paper gives no numeric table for them. Only the ~0.10 / ~0.25 / ~0.25
magnitudes and the significance tests are safe to cite, plus the Figure 3 percentages which are
printed as text."*

**Why it matters.** We quote "R² ≈ 0.10" as the premise ceiling in `14` and the task plan. If the
authors published a supplement, a later journal version, or if anyone has cited exact values, the
number firms up. Low priority — the qualitative finding (weakest of three, p < 0.01) is what
carries the argument and that is printed as text.

**What a good answer looks like.** A supplement, extended version, or a citing paper that reports
exact R² values. Or confirmation that only the bar charts exist.

---

### G5. Pointer papers recorded but never opened

Listed in `07` Sources items 48–52 and §3.9. Recorded here so they are not re-discovered from
scratch. None was read; none should be cited as evidence.

| Item | What our notes say |
|---|---|
| "Consumers' brand personality perceptions in a digital world: a systematic literature review", *IJCS*, doi:10.1111/ijcs.12791 | Snippet only: reviews **107 articles** via the TCCM framework; digital brand personality shapes "consumer engagement, trust, and purchase intentions." **Not opened.** An SLR is the cheapest route to finding whatever A1/A2 studies exist. |
| "Understanding consumer engagement with brand posts on social media", `sciencedirect.com/science/article/pii/S1567422321000405` | Recorded as a pointer only. |
| "Tweeting with the Stars: Automated Text Analysis of the Effect of Celebrity Social Media Communications on Consumer Word of Mouth", *J. Interactive Marketing* (2019), doi:10.1016/j.intmar.2019.03.003 | **OpenAlex shows this one IS open access** (ScienceDirect + SSRN abstract_id=3347460). Our notes call it *"the cheapest available full-text example of automated text analysis in a marketing journal."* Never opened. |
| *The Stylistics of 'You'* (Sorlin, Cambridge 2021), doi:10.1017/9781108966757 | Monograph on second-person address; **stylistics, not marketing**; not opened. `13` §4 item 23 confirms it is a book, closed access. Relevant only if B5's second-person evidence needs deepening. |
| `07` §3.10 — pronoun use in advertising | **NOT FOUND, explicitly.** Crossref queries on second-person "you", we-vs-you, persuasion returned *"nothing on point"*; DuckDuckGo CAPTCHA-blocked several attempts. Our note: *"What I DO have on pronouns is from the LIWC literature, not the advertising literature... That is a real evidence base (status, formality, social focus), but it is not evidence about advertising effectiveness. Do not let the tool blur the two."* Partly superseded by Cruz et al. 2017 (B5) but the general advertising-pronoun literature was never searched with a real search engine. |
| `07` §3.11 — linguistic style and brand equity | **NOT FOUND.** Crossref returned only handbook chapters with no computational content (doi:10.4324/9781032694702-7, doi:10.4337/9781802200874.ch27, doi:10.4337/9781802201963.00012). *"I could not verify that any study links measured linguistic style to measured brand equity. If it exists, I did not find it."* |

---

## H. WHAT I DROPPED, AND WHY

**Dropped: 9 candidate gaps.**

1. **Ireland & Pennebaker's formula as a route to matching LIWC's LSM output numerically.** The
   *categories and arithmetic* survive as C1 because we would reimplement LSM under our own name.
   Any framing of "so we can match LIWC's LSM numbers" is dead by the never-match-LIWC decision.
2. **The four summary variables' reconstruction (Analytic / Clout / Authentic / Tone).** `07` §6.3
   records that *"the four summary variables cannot be reimplemented from the manual"* and that their
   percentile basis is an external norm corpus we do not control;
   `verify-construct-mapping.md` §2 and §7 refuse Authentic and Clout outright.
   **Decided: refused.** Not a gap.
3. **The Clout formula / Kacewicz et al. 2014 access.** `verify-construct-mapping.md` §8 lists it as
   unverified, but §2 and §7 refuse the variable entirely, and the refusal *"rests on the vendor's own
   norms, not on the formula."* Knowing the formula changes nothing. (Note: `14` §4 item 6 keeps a
   *narrower* version alive — a negative confirmation that nobody has published a validated Clout/Authentic
   reimplementation, so we can state the refusal more strongly. That is already on the main brief; I
   am not duplicating it.)
4. **Buying any LIWC / Receptiviti evaluation licence to calibrate against.** Decided against
   (`12` §4.2). Not a gap.
5. **The workbook-vs-Table-3 conflict on Conversations Clout (38.41 vs 61.01) and WPS (21.51 vs 5.77).**
   `verify-construct-mapping.md` §6 marks it *"CONFIRMED unresolved"* — but both disputed numbers
   belong to variables we refuse (Clout) or that its own argument does not need (*"the Movies/TAT
   result carries the argument independently"*). Dropped as no longer decision-relevant.
6. **Aaker BPS 5-point vs 7-point.** Fully resolved: Aaker (1997) p.350 is five-point; Xu et al. used
   a 7-point adaptation; both notes are right about their own source (`verify-construct-mapping.md`
   §6). Closed.
7. **Funny↔serious and respectful↔irreverent operationalisation** (`07` §7.2 rows 4 and 6, and the
   NN/g axes). Refused by design — `BRAND_VOICE_CAPABILITIES.md` line 107: *"No public human-rated
   corpus, no non-circular automatic substitute."* `07` itself recommends not shipping humour. Not a
   gap; a decision.
8. **Aaker brand-personality crosswalk as a product output.** Refused (`BRAND_VOICE_METRICS.md` §3.4).
   The *underlying* question — whether brand copy predicts perceived personality at all — survives as
   A1/A2 because it is about the premise, not about shipping Aaker scores.
9. **Concreteness lexicon licensing (Brysbaert 2014 / Paetzold & Specia 2016) and the Evaluative
   Lexicon 2.0 terms.** Real, blocking, and repeatedly flagged (`07` Sources item 53; `14` §1.2 and
   §4; `BRAND_VOICE_CAPABILITIES.md` §4.7). But these are **already on the main brief** as items 2
   and 4 of the seven questions in `14` §4, and they are licensing questions belonging to another
   agent's focus, not construct-measurement questions. Dropped from *this* catalogue to avoid
   duplicate work — **not** dropped from the project.

---

## I. RANKING FOR THE EXTERNAL RESEARCHER

If they can only do five:

1. **A1** — long-form brand copy vs perception. Gates the product's premise.
2. **C1** — Ireland & Pennebaker's 9 LSM categories + formula. Blocks building a style-similarity
   metric at all.
3. **B6** — Humphreys & Wang full text (or the handbook chapter that reprints its Web Appendix). Our
   validity argument will be judged against it.
4. **F1 + F2 together** — Acrolinx and Writer actual methodology. The two-layer architecture's only
   external corroboration is currently an inference from marketing pages.
5. **B4** — Meire et al. 2022. The only candidate for outcome-anchored evidence on style similarity,
   in B2B, our likely first market.

Cheapest wins (open access, just never fetched): **B7** (Frontiers slang paper), **B8** (ICWSM,
diamond OA + public code), **B5** (Cruz et al., green OA), **G5** row 3 (Tweeting with the Stars,
open access), **B1** via the GfK open version, and **G1** via the RePEc working paper.
