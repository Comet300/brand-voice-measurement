# Unclosed licensing / vendor-fact gaps — brief for an external researcher with web search

**Scope of this catalogue.** Mined from, and only from:
- `research/04-liwc-licensing-and-integration.md` (read in full, 1651 lines)
- `research/verify-licensing.md` (read in full, 476 lines)

Cross-checked against `BRAND_VOICE_DESIGN.md`, `BRAND_VOICE_CAPABILITIES.md`, `BRAND_VOICE_METRICS.md`,
`BRAND_VOICE_ARCHITECTURE.md`, `12-dossier-reconciliation.md`, `14-web-verified-additions.md`,
`design-hybrid.md`, `00-orchestrator-verified.md` to remove anything already closed or made moot.

**Filter applied.** The decision not to license anything from Pennebaker Conglomerates (PCI) or
Receptiviti is FINAL. Only two kinds of question survive:
- **(a)** what we need to know in order to state accurately *what we are refusing and why*;
- **(b)** our legal exposure as a **non-licensee** — i.e. someone who has never accepted the EULA
  or the API Terms of Use, and who nonetheless reads a freely-downloadable vendor XLSX, ships a
  `.dic` reader, and names LIWC in product output and documentation.

Everything that only matters if we were buying is dropped. See §3.

**Standing constraint on the researcher.** Do not paraphrase clauses. Every answer must come with the
URL, the retrieval date, and the clause quoted verbatim. Several of our internal disagreements below
exist precisely because one agent quoted a page and another could not reach it.

---

## 1. The gaps, ranked

### G1 — Which LIWC dictionary version does the Receptiviti API actually serve?

**What is unknown.** Whether the commercial API serves the LIWC-22 dictionary/taxonomy at all, or
only LIWC2015. Public documentation points consistently at 2015.

**Evidence we have (all from our own fetches on 2026-07-30).**
- `https://docs.receptiviti.com/api/v2.openapi.yaml` (OpenAPI 3.1.1, `info.version: 2.0.0`, 884 lines):
  `grep -i liwc` returns **only** `liwc15: description: LIWC15 scores` and `liwc_extension`
  (reported at lines 402-407, and the same two keys in the response example at 438-439). No `liwc22`
  key anywhere.
- `https://docs.receptiviti.com/frameworks/proportional-frameworks/liwc`: dictionary described as
  *"approximately 6,400 words, word stems, and select emoticons"*; `cried` said to be in **five**
  categories. The LIWC-22 manual says **over 12,000** entries and `cried` in **10** categories.
  The example response uses LIWC2015-era names (`positive_emotion_words`, `informal_language`,
  `perceptual_processes`, `nonfluencies`) not LIWC-22 names (`emo_pos`, `Conversation`, `Perception`,
  `nonflu`).
- Same page is *aware* of LIWC-22: *"LIWC 2015 classifies language into 94 psychologically-relevant
  categories, and LIWC22 has expanded that number to 102."*

**Already tried and failed.** No API key, so the live endpoint could not be probed. The
contractually-binding "API Documentation" is `https://dashboard.receptiviti.com/docs` per ToU §1(b)/(c)
and is auth-gated — so **every** doc-based finding above rests on non-binding public material. We
cannot prove a negative from docs alone.

**Internal inconsistency to resolve while you are there.** `04-liwc-licensing-and-integration.md` §4.4
and `verify-licensing.md` §6.2(e) both report fetching the OpenAPI YAML and grepping it.
`BRAND_VOICE_DESIGN.md` (~line 62) says the opposite: *"I could not reach the OpenAPI spec, so the
reader's specific `liwc15` field-name claim remains unconfirmed by me."* Two of our three passes
confirm it, one could not reach the file. A single successful fetch settles it.

**What a good answer looks like.** Either (i) the YAML fetched today with the `grep -i liwc` output
pasted, plus any newer spec version, plus a vendor statement (support page, changelog, docs release
note, sales email quoted in a public forum) that names the dictionary version behind the `liwc15` key;
or (ii) an explicit vendor/doc statement that LIWC-22 is served, under which response key, and from
what date.

**Why it matters (decision it changes).** `BRAND_VOICE_DESIGN.md` §2 lists "It may not even serve
LIWC-22" as one of the published reasons for the refusal. If the API does serve LIWC-22, that bullet
has to be struck and the refusal rests on the other grounds only. If it genuinely serves 2015, we can
state it flatly, which strengthens the "LIWC-free by necessity" framing. Either way it is a
claims-accuracy issue in a shipped document, not a build issue.

**Impact:** changes-claims. **Citation to chase:** `https://docs.receptiviti.com/api/v2.openapi.yaml`
and `https://docs.receptiviti.com/frameworks/proportional-frameworks/liwc`.

---

### G2 — Does a commercial licence for the LIWC-22 desktop binary / dictionary exist at all, at any price, and does it permit embedding or redistribution?

**What is unknown.** Whether Receptiviti sells anything other than API access. We could not establish
that a commercial *desktop/dictionary* licence product exists.

**Evidence we have.**
- `liwc.app/buy`'s "Purchase Commercial License" link goes to `https://www.receptiviti.com/receptiviti`
  marketing (`/liwc`) with a "Start the Conversation" form — no store, no SKU, no price, no terms.
- LIWC-22 EULA: *"Commercial licenses are available and must be purchased separately. The commercial
  licenses for the LIWC program are granted by Receptiviti Inc."* → `sales@receptiviti.com`.
- LIWC-22 manual cover page: *"For all other uses of LIWC (e.g., commercial use, non-profit
  organization use), Receptiviti, Inc. has exclusive distribution rights."*
- `docs.receptiviti.com/faq`: *"LIWC is not available via self-checkout."*

**Already tried and failed.** All published pages opened; no product page found. We did not email
sales (deliberately — and now will not, since we are not licensing).

**What a good answer looks like.** Any *published* artifact showing a commercial LIWC desktop/dictionary
licence as a purchasable product: a price list, a reseller listing, a university or government
procurement record, a partner catalogue entry, an archived pricing page (Wayback), or an explicit vendor
statement that no such product exists and the API is the only commercial route. Ideally with the words
the licence uses about embedding/redistribution.

**Why it matters.** Our documents say the architecture is LIWC-free **"by necessity"**. That phrasing is
only exactly true if no commercial instrument exists that would have permitted embedding. If one does
exist, the honest phrasing is "by choice, because the available terms are unacceptable" — a weaker but
defensible claim. This is the single sentence most likely to be challenged by a reviewer who knows the
vendor.

**Impact:** changes-claims. **Citation to chase:** `https://www.receptiviti.com/liwc`,
`https://www.liwc.app/buy`, Wayback captures of both.

---

### G3 — Is the text of any commercial LIWC licence instrument published anywhere in public records?

**What is unknown.** The actual clause language of any non-API LIWC commercial licence. We have only
the *API* agreement (`receptiviti.com/terms-of-use`), which may be an entirely different instrument
from a dictionary licence.

**Already tried and failed.** Not published on either vendor's site. `verify-licensing.md` §9 item 4
records it plainly: *"The commercial licence text itself. Not published anywhere. Everything in §6 is
the *API* agreement, which may not be the same instrument as a dictionary licence."*

**What a good answer looks like.** A retrievable document — a public-university contract disclosure, a
US state/federal procurement portal record, a FOIA-released agreement, an SEC exhibit, a court filing,
or a vendor T&Cs page for a non-API product — that quotes the terms of a commercial LIWC licence. A
well-supported "no such document is public" is also a useful answer, because it closes the search.

**Why it matters.** Two things. (a) It is the only way to know what we are actually refusing, rather
than inferring it from the API ToU. (b) It would show whether the *dictionary* licence carries the same
"Derivative Scoring System" and no-benchmark clauses as the API ToU, which is the basis of our
"licensing makes the legal position worse, not better" conclusion (`BRAND_VOICE_DESIGN.md` §10.2).

**Impact:** changes-claims. **Citation to chase:** none named; this is a public-records search.

---

### G4 — On what terms, if any, may the openly-published LIWC-22 Test Kitchen norms workbook be used and redistributed?

**What is unknown.** Whether anything governs reuse of
`https://www.liwc.app/static/documents/LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx`
(117 variables × 16 corpora, means + SDs). It downloads with HTTP 200, no auth, no click-through, and
the LIWC-22 manual footnote 3 links it — but we found **no** licence grant.

**Already tried and failed.** `verify-licensing.md` §7 records: the local copy
(`research/LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx`,
60,349 bytes; `docProps/core.xml` created 2022-01-29, modified 2022-12-15) had its **shared-strings
table (136 strings) searched for `copyright|licen|rights|permission|cite` — zero hits.** So the file
itself asserts nothing.

**What was NOT tried, and should be.** Neither file records checking:
- a site-wide Terms of Use / Legal / copyright-footer page on `liwc.app` (browsewrap that might purport
  to cover `/static/documents/`);
- `liwc.app/robots.txt` or any download-page conditions;
- whether the LIWC-22 manual or the psychometrics-manuals index states reuse conditions for the
  descriptive statistics;
- whether the same statistics appear in a journal article or preprint with an explicit licence
  (which would give us a clean citable source and moot the XLSX entirely).

**What a good answer looks like.** Either a quoted liwc.app terms/copyright statement and its scope, or
a positive finding that no terms page exists; plus a note on whether the numbers exist anywhere under an
explicit open licence. Do **not** offer a legal conclusion — quote the documents.

**Why it matters — this is the only build-blocking item in the catalogue.** The norm table is an input
to essentially every quantitative result in the project (register anchors, minimum-corpus arithmetic,
effective-dimensionality PCA, CDI validation, overdispersion calibration) and a converted derivative
(`norms/liwc22_norms.csv`) exists in-tree. `BRAND_VOICE_DESIGN.md` §2 already flags the split:
*"Use is settled; redistribution is not... do not vendor the file into a public repository or ship it
inside a product without checking."* That check has never been done. The answer decides whether the CSV
can be shipped, must be fetched at install time, or must be replaced.

**Impact:** blocks-build. **Citation to chase:**
`https://www.liwc.app/static/documents/LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx` plus any
`liwc.app` terms/legal page.

---

### G5 — Do PCI or Receptiviti anywhere publicly assert rights over LIWC *output values* and published descriptive statistics?

**What is unknown.** Whether the rights-holders claim anything over the numbers, as opposed to the
software and the word lists.

**Evidence we have.** `verify-licensing.md` §2(8) searched the full retrieved EULA text: the words
**"output", "score", "results", "derivative scoring" are absent entirely.** The LIWC-22 EULA restricts
the program, its components, the purpose of use, and derivative works — and never claims the numbers.
The *Receptiviti* API ToU takes the opposite approach and restricts "Scores" heavily. `04` §2.2(e)
flags the contrast as possibly deliberate but explicitly marks the inference as **not established
fact**, and says it *"should be confirmed with the vendor in writing"* — which, as non-licensees, we
will not do.

**What a good answer looks like.** Any public, non-contractual assertion by PCI or Receptiviti over
LIWC output values or published statistics: a permissions page, a rights/reprints statement, a
copyright notice on the norms document, a statement in any LIWC manual edition, or journal-side
permission language in LIWC papers. A documented absence is equally useful.

**Why it matters.** Two shipped features depend on reusing LIWC-derived *numbers* without touching a
dictionary: the register-anchor comparison ("less formal than every register in the LIWC-22 norm
table", `BRAND_VOICE_METRICS.md` §DESCRIBED) and any citation of published LIWC means for calibration.
If a public assertion exists, the anchor feature needs rewording or a different reference corpus.

**Impact:** changes-claims. **Citation to chase:** none named; search PCI/Receptiviti permissions and
rights pages, and the front matter of each LIWC manual edition.

---

### G6 — Is "LIWC" (or "LIWC-22") a registered trademark, and in which classes/jurisdictions?

**What is unknown.** Registration status. We decline to assert either way.

**Already tried and failed.** `verify-licensing.md` §4: *"my USPTO API attempt returned 404 (endpoint
moved), so I could not check the register. **UNVERIFIED**: whether 'LIWC' is a registered mark."*
Also checked and found nothing: `liwc.app` homepage grepped for `™`/`®` — **zero hits**; the Receptiviti
ToU defines "Company Marks" as *"the Company's proprietary trademarks, trade names, branding, or logos"*
**without enumerating them**. `design-hybrid.md` §19.8 repeats the gap and adds the second half of the
question: whether the phrase *"Timbre is not LIWC"* would be permissible nominative use.

**What a good answer looks like.** USPTO TSDR / EUIPO / WIPO register hits (or clean misses) for
"LIWC", "LIWC-22", "Receptiviti", and possibly "Language Style Matching": serial/registration numbers,
owner of record, Nice classes, status, first-use dates. Plus, if available, any published vendor
trademark-usage guidelines.

**Why it matters.** We name LIWC in **product output**, not just internal docs: the DESCRIBED claim
template in `BRAND_VOICE_METRICS.md` §1 is *"This copy is less formal than every register in the
LIWC-22 norm table."* Comparative/nominative use of a registered mark in shipped output is a different
risk posture from mentioning it in a design doc. The answer decides whether that string ships as-is,
ships with an attribution/disclaimer line, or is reworded to drop the name.

**Impact:** changes-claims. **Citation to chase:** USPTO TSDR search for "LIWC"; EUIPO eSearch;
`https://www.liwc.app/` (™/® audit).

---

### G7 — Is there a LIWC-22-era equivalent of the LIWC2015 manual's blanket "any commercial use of the LIWC dictionaries is forbidden" notice, and does `LIWCpermissions@receptiviti.com` still operate?

**What is unknown.** Whether the rights-holders publish that blanket prohibition anywhere in current,
LIWC-22-era material.

**Evidence we have.** `verify-licensing.md` §3 downloaded
`https://s3-us-west-2.amazonaws.com/downloads.liwc.net/LIWC2015_OperatorManual.pdf` (HTTP 200,
575,186 bytes), `pdftotext -layout`, page ~21, verbatim:

> "Important reminder: LIWC dictionaries are for research purposes only and cannot be shared with
> other labs. **Any commercial use of the LIWC dictionaries is forbidden.** If you would like to use
> part or all of any LIWC dictionary, contact LIWCpermissions@receptiviti.com. Note that Receptiviti,
> Inc. oversees all commercial use and licensing of LIWC."

**Caveat we recorded ourselves, and it is the gap.** This is the LIWC**2015** manual, not LIWC-22. The
LIWC-22 Development Manual was grepped for `share|commercial|permission|forbidden|copyright` and
*"contains no equivalent dictionary clause, only the cover-page statement."* So the LIWC-22-specific
prohibition rests on the EULA's "any of its components", not on a dedicated sentence.

**Already tried and failed.** Only the LIWC2015 operator manual was found in the
`downloads.liwc.net` S3 bucket for this purpose; the 2007/2001 operator manuals were not checked for
the same clause, and no current permissions page was located.

**What a good answer looks like.** Either a current (2022+) page or document carrying an equivalent
sentence — a `liwc.app` permissions page, a `receptiviti.com` LIWC-permissions page, the dictionaries
repository notice, or a LIWC-22 operator manual if one exists distinct from the development manual —
or a finding that the 2015 operator manual is the only place it ever appeared. Also: does
`LIWCpermissions@receptiviti.com` still appear anywhere current?

**Why it matters.** This is the most on-point sentence any of our passes found, and our design
documents lean on it (`BRAND_VOICE_CAPABILITIES.md` reading item 27). If it exists only in a 2015
document, we should cite it as evidence of the rights-holder's *position on the class* rather than as
a current, LIWC-22-applicable prohibition — which is exactly how `verify-licensing.md` §3 already
hedges it. A current equivalent would let us drop the hedge.

**Impact:** changes-claims. **Citation to chase:**
`https://s3-us-west-2.amazonaws.com/downloads.liwc.net/LIWC2015_OperatorManual.pdf` p.21; then hunt a
LIWC-22-era equivalent.

---

### G8 — Has PCI or Receptiviti ever actually enforced against a non-licensee?

**What is unknown.** Enforcement history. Not asked anywhere in our notes; it arises directly from a
flag we did record.

**The flag it comes from.** `04` §5.4: *"copies of LIWC `.dic` files circulate on the internet. Their
presence does not confer a licence... I did not seek out, download, or verify any such copy."* We know
copies circulate; we know nothing about whether the rights-holder pursues them.

**Already tried.** Nothing — this question was never posed. Note we also could not reach the GitHub
REST API from this machine at all (metadata calls returned nothing for every repo queried), so any
GitHub-side search was impossible here.

**What a good answer looks like.** Concrete records or a documented absence: entries in
`github/dmca`, Lumen Database notices, PACER/CourtListener dockets naming Pennebaker Conglomerates or
Receptiviti, cease-and-desist letters reported publicly, or takedowns of packages/datasets on PyPI,
CRAN, HuggingFace, Kaggle, OSF. Note explicitly whether the targets were licensees (contract) or
non-licensees (copyright/database right) — the distinction is the whole point.

**Why it matters.** Our entire posture is "as non-licensees the exposure is a weak copyright/database
question about an artifact we never touched" (`BRAND_VOICE_DESIGN.md` §10.2,
`BRAND_VOICE_CAPABILITIES.md` §4.8). That is a legal-theory argument with **zero empirical content**
right now. An enforcement history — or a clean absence over ~20 years of circulating copies — is the
single cheapest piece of evidence for or against the risk assessment we have already written down.

**Impact:** changes-claims. **Citation to chase:** `github/dmca` repository; Lumen Database;
CourtListener — search "Pennebaker Conglomerates", "Receptiviti", "LIWC".

---

### G9 — What is the currently-effective Receptiviti Terms of Use, and does it still read as we quote it?

**What is unknown.** (i) Whether the April 13, 2026 terms are still current as of the researcher's
retrieval date; (ii) whether §3(c), §3(h), §3(i), the "General prohibition" and "Permitted
Conditioning Use" paragraphs read exactly as we transcribed them; (iii) whether the superseded
2021-09-01 terms were actually read — **our two files contradict each other on this.**

**The internal contradiction, stated precisely.**
- `04-liwc-licensing-and-integration.md` §4.6: *"**I did not open the 2021 version; its contents are
  UNKNOWN.**"* and §11 item 8 lists "whether the 2021-09-01 Terms differ materially" as an open
  question.
- `verify-licensing.md` §6.2(b): *"Note this clause is **not new**: it is verbatim identical in the
  2021-09-01 terms, which I retrieved and diffed."* and §6 opening: *"I retrieved... and also the
  superseded 2021-09-01 version for comparison."*

One of these is wrong. We cannot tell which from the files alone.

**Already tried.** `https://www.receptiviti.com/terms-of-use` was fetched (reported as 750 KB HTML →
161 lines of text) on 2026-07-30. `https://www.receptiviti.com/terms-of-use-2021-09-01` was fetched by
one pass and not by the other.

**What a good answer looks like.** Fresh retrieval of both URLs with dates, the effective-date line
quoted, and the five clause texts we rely on quoted verbatim so we can diff against our transcription.
Wayback captures if a page has moved.

**Why it matters.** `BRAND_VOICE_CAPABILITIES.md` reading item 27 states as fact that
*"§3(c)/§3(h) block score-based distillation and even evaluation-time comparison"*, and that single
claim is load-bearing for the "do not license, ever" decision *and* for refusing the LIWC-fidelity
study. If the quoted clause numbering or wording is off, or the terms have been revised again since
April 2026, a published rationale is resting on a mis-cited clause. This is about the accuracy of what
we say about a contract we will never sign — cheap to verify, embarrassing to get wrong.

**Impact:** changes-claims. **Citation to chase:** `https://www.receptiviti.com/terms-of-use` and
`https://www.receptiviti.com/terms-of-use-2021-09-01`.

---

### G10 — Who actually owns the LIWC dictionaries, and what is the public evidence of the PCI ↔ Receptiviti ↔ UT Austin rights chain?

**What is unknown.** The ownership and exclusive-licence structure, in public evidence rather than
vendor prose.

**Evidence we have.**
- LIWC-22 manual cover page: *"The LIWC-22 program is owned and distributed by Pennebaker
  Conglomerates and is intended for academic, university-based research purposes only. For all other
  uses of LIWC (e.g., commercial use, non-profit organization use), Receptiviti, Inc. has exclusive
  distribution rights."* Authors' affiliation on the same page: The University of Texas at Austin.
- EULA counterparty is *"Pennebaker Conglomerates, Inc. (PCI)"*.
- `receptiviti.com/liwc`: *"Receptiviti operates as the commercial arm of LIWC (the academic
  offering)"*, with Pennebaker as co-founder.
- LIWC2015 manual, on the summary variables: *"**Due to prior commercial agreements**, the precise
  algorithms are not available."* — implying an agreement predating Receptiviti.
- FAQ: *"Non-academic rights are held by Receptiviti, Inc."*

**Already tried and failed.** Nothing beyond vendor self-description was located. No corporate filings,
no university tech-transfer record, no copyright registration was searched.

**What a good answer looks like.** US Copyright Office registration records for any LIWC dictionary or
manual (owner of record, registration number, date); Texas/Delaware corporate registrations for
Pennebaker Conglomerates, Inc.; any UT Austin Office of Technology Commercialization disclosure or
licence record; any Receptiviti filing or press release describing the licence. A documented absence is
useful too.

**Why it matters.** As non-licensees, the only realistic claim against us would be copyright or (in the
EU) the sui generis database right — and both turn on *who owns what*. Knowing whether a registration
exists, and in whose name, is what turns `BRAND_VOICE_CAPABILITIES.md` §4.8's abstract Feist / 96/9/EC
reasoning into an assessment of an actual adversary. Lower priority than G8 because it changes framing
rather than any decision we are about to take.

**Impact:** nice-to-have. **Citation to chase:** US Copyright Office public catalogue; Texas SOS /
Delaware corporate registry; UT Austin OTC.

---

### G11 — Is the `.dicx` format publicly specified anywhere, and does shipping a `.dic`/`.dicx` reader create exposure for a non-licensee?

**What is unknown.** Whether `.dicx` has any published schema or documented converter; and whether
implementing a reader for these formats, as a party who never accepted the EULA, raises anything.

**Evidence we have.**
- `.dic` **is** fully and publicly specified: the LIWC2001 manual (local corpus
  `Linguistic_inquiry_and_word_count_LIWC.txt` lines 176-215) gives a complete, implementable spec
  (`%`-delimited category header, `number<tab>name`, up to 99 categories, `word<tab>cat<tab>cat` body).
  Independently reimplemented in the MIT-licensed `liwc` PyPI package (0.5.0), which ships code only:
  *"The LIWC lexicon is proprietary, so it is not included in this repository."*
- `.dicx` is **not** formally documented in any source we opened. `04` §5.2 records the inference —
  the `x` suffix and the Workbench's word×category grid *suggest* a delimited/tabular format — and
  explicitly marks it as unverified.
- `04` §5.2 also flags the trap: the EULA prohibits *"modifying, reverse engineer, decompile,
  disassemble or use for any derivative works"*, so *determining the format empirically from a shipped
  file would itself be a licensing question* — for a licensee.

**Already tried and failed.** No published `.dicx` schema found; no converter documentation found. We
have no installed copy of LIWC-22 and will not obtain one.

**What a good answer looks like.** Any public specification, format note, third-party parser, or
academic-supplement description of `.dicx`; and separately, whether the EULA's reverse-engineering
clause has ever been asserted against a non-licensee implementing a reader (this overlaps G8 — treat
as a sub-search of it).

**Why it matters.** We ship a `.dic` parser for legacy non-LIWC dictionaries, with a refusal gate that
blocks known LIWC file signatures. `design-hybrid.md` §20.7 already asks whether that parser should
exist at all. If there is no public `.dicx` spec, we should not claim `.dicx` support; if the
reader itself carries any exposure, the whole module and its refusal gate can be deleted, which
simplifies the build. Lowest priority here because nothing depends on it and the safe default
(support `.dic` only, per the published 2001 spec) is already what we do.

**Impact:** nice-to-have. **Citation to chase:** `https://www.liwc.app/help/workbench`;
`https://pypi.org/pypi/liwc/json`.

---

## 2. Cross-file contradictions found while cataloguing (flagged, not gaps)

1. **The 2021-09-01 Receptiviti ToU.** `04` §4.6 says it was not opened and its contents are UNKNOWN;
   `verify-licensing.md` §6.2(b) says it was retrieved and diffed and that §3(i) is verbatim identical.
   Folded into G9.
2. **The OpenAPI spec.** `04` §4.4 and `verify-licensing.md` §6.2(e) both report fetching and grepping
   `v2.openapi.yaml`; `BRAND_VOICE_DESIGN.md` says the spec could not be reached and calls the `liwc15`
   finding "unconfirmed by me". Folded into G1.

Neither is a research gap for the external researcher per se, but both mean a shipped document
under-states evidence we appear to have. Worth a pass by whoever owns the deliverables.

---

## 3. Dropped candidates (29) and why

**Dropped because they only matter if we were buying (rule: the no-licence decision is final).**
1. USD list prices for the four academic SKUs (FastSpring ignored `?currency=USD` / `?country=US`;
   only EUR/RO VAT-inclusive prices obtained). The prices we refuse are known in EUR — sufficient.
2. Site / network / concurrent-user academic licence pricing (FAQ says it exists, no price published).
3. Whether a DPA or addendum modifies the Receptiviti "Restricted Areas" (California / EU / EEA)
   representation and warranty.
4. Where the "Derivative Scoring System" boundary falls for brand-specific thresholds.
5. Whether custom norming is available for LIWC (proportional) measures or only for normed frameworks
   (`/frameworks/normed-frameworks` and `/frameworks/proportional-frameworks` both 404'd).
6. The numeric v2 rate limit (v1 documented 10 req/s; v2 docs omit it).
7. Whether the v2 request field is `text` (OpenAPI `sample` schema) or `content` (every code example).
8. Container-API pricing and terms ("contact us").
9. The 65 ms latency claim.
10. The "200+ dimensions" / "12 frameworks" counts.
11. Receptiviti Python and R package names, versions, licences (repos not opened).
12. The binding auth-gated API Documentation at `dashboard.receptiviti.com/docs` as a standalone item
    (retained only as context inside G1).
13. Exact LIWC-inclusive monthly price mapping ($1,000 Core framework × 250k/1M/10M tiers) and the
    per-word overage rate in the Plan Terms.
14. Whether grandfathering onto the 2021 terms is negotiable.
15. Whether academic-licensed *validation* use counts as commercial (Option A's condition).

**Dropped because they concern a refused path or a refused output (rules: never match LIWC
numerically; the four summary variables are refused).**
16. Which `--mode` strings `LIWC-22-cli` accepts (only `wc` documented).
17. Whether LSM and Narrative Arc are CLI-accessible at all.
18. Whether the Case Studies and Prepare Transcripts modules still ship.
19. The current LIWC-22 application build number.
20. Whether `LIWC-22-license-server` exposes an undocumented HTTP analysis endpoint.
21. Anything further about obtaining or confirming the Analytic / Clout / Authentic / Tone algorithms
    or the Test Kitchen percentile transform.

**Dropped because closed elsewhere in the project, or the design moved past them.**
22. Empath's licence and maintenance status — settled and moot: MIT in repo, `UNKNOWN` on PyPI, and
    `research/00f-empath-fails-on-brand-copy.md` plus `BRAND_VOICE_CAPABILITIES.md` §4.7 reject it on
    measured failures (`ship`→`ocean`, `cloud`→`weather`), so its licence no longer decides anything.
23. `vaderSentiment` repo-side licence confirmation — MIT per PyPI, and VADER is not in the shipped
    metric set.
24. Licence / stars / last-commit of `ryanboyd/liwc-22-cli-python` and `-r` — we never shell to the CLI.
25. The `liwc-22-demo-data.zip` licence — unused.
26. HuggingFace `author=Receptiviti` returning 0 models — answered, nothing openly licensed exists.
27. NRC EmoLex's "small fee" commercial licence price — EmoLex is refused outright in
    `BRAND_VOICE_CAPABILITIES.md` §4.7; the price changes nothing.

**Dropped as out of this agent's focus (they are vendor-adjacent but not licensing).**
28. The vendor's own inconsistent study counts (20,000 on liwc.app / 25,000 in docs / 34,000 in
    marketing) and the trial-definition conflict (10 days in the FAQ vs "earlier of 10 days or 100,000
    words" in ToU §6(a)) — recorded as vendor-credibility oddities; no decision rides on them.
29. The workbook-vs-manual norm conflicts (Conversations WPS 21.51 vs 5.77; `polite` 0.386 computed vs
    0.47 in the Total column) — empirical-validation, not licensing; belongs to whoever owns the norms
    questions.

---

## 4. What NOT to ask the researcher

- Do not ask them to contact `sales@receptiviti.com`, request a quote, start a trial, or sign up for
  anything. Initiating a vendor relationship is precisely what the project's posture avoids: our own
  reasoning is that *"what protects the project is never being a party"*
  (`BRAND_VOICE_DESIGN.md` §10.2).
- Do not ask them to obtain, download, or inspect any LIWC dictionary file, including copies
  circulating on the internet. `04` §5.4 already declined to do this and the refusal should hold.
- Do not ask for a legal opinion. Ask for documents, quoted verbatim, with URLs and dates.
