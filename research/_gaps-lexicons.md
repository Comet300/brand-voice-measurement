# Unclosed Gaps: Lexicon Licences, Availability, and Induction Figures

**Compiled:** 2026-08-03
**Source files mined:** `06-oss-lexicon-alternatives.md` (1,876 lines), `10-lexicon-distillation.md` (1,321 lines)
**Cross-checked for closure against:** `11-dictionary-gap-measured.md`, `12-dossier-reconciliation.md`,
`13-verified-citations.md`, `14-web-verified-additions.md`, and the four `BRAND_VOICE_*.md` deliverables.

**Purpose.** This is a hand-off catalogue for an external researcher who has web search. It is not an
attempt to answer anything. Each entry records: what exactly is unknown, why it matters (which decision
it changes), what was already tried and failed, and what a checkable answer looks like.

**Discipline observed throughout.** Where our own notes are vague about *what* was unresolved, this file
says so rather than sharpening the vagueness into false precision. No citation, DOI, price or licence
clause below is invented — every identifier is copied from the source files, and where our notes had no
identifier, the entry says "no URL/DOI recorded in our notes".

---

## 0. Scope note: what was deliberately NOT catalogued

Twenty-five candidate gaps were discarded. See §6 for the itemised list and the reason for each. In
summary they fall into five buckets:

1. **Anything about buying a LIWC or Receptiviti licence** — decided: no licence, ever. Pricing is
   therefore irrelevant.
2. **Anything about the four summary variables** (Analytic/Clout/Authentic/Tone as LIWC names or
   values) — decided: refused. This kills the Kacewicz-Clout-formula question, the Authentic
   "exclusive words" successor question, the Tone percentile question, and the 0–100-vs-1–99 scale
   question, all of which our notes flagged prominently.
3. **Anything about matching LIWC numerically** — decided: never. Removes normalisation-table gaps.
4. **Resources whose only value was a refused construct** — Empath (measured failure, refused in
   `BRAND_VOICE_CAPABILITIES.md` §4.7), NRC Words of Warmth (warmth/competence = refused status
   construct), agency/communion as a shipped metric, humour/insult lexicons (funny↔serious refused),
   moral-foundations dictionaries (topic-adjacent, not in the metric set), SUBTLEX (superseded by
   `wordfreq` Apache-2.0 in `BRAND_VOICE_ARCHITECTURE.md`).
5. **Legal-precedent citations** (ProCD, Bowers, BHB v William Hill, the taxonomy cases, the 2024 EU
   Data Act) — these are the LegalPrecedent agent's remit, not lexicon licensing. One legal question
   is retained here (§4.2) because it is specifically about whether a mirrored lexicon file can ever
   be safely used.

---

## 1. LICENCES WE COULD NOT SETTLE — resources currently named in the shipped metric set

These are the highest-priority items in this file, because in each case a resource whose commercial
terms we could **not** verify has nonetheless been written into `BRAND_VOICE_METRICS.md` §"the
unambiguously safe core" or its adjacent table. If any of these determinations is wrong, the metric set
changes and the build is blocked on that metric.

### 1.1 LabMT — is the CC BY 3.0 claim actually attached to the wordlist data?

- **What is unknown.** `BRAND_VOICE_METRICS.md` lists LabMT (10,222 words) as "**CC BY 3.0** — clean"
  and puts it in the safe core. Our own research base does **not** verify that. The CC BY 3.0
  determination entered the project from the external design dossier, and
  `12-dossier-reconciliation.md` §6 explicitly lists "its lexicon licence determinations" under
  *"Not verified from the dossier (its own figures, plausible, unchecked here)"*.
  `06-oss-lexicon-alternatives.md` §5.12 lists `labmt` (3,934 terms in the lingmatch packaging) among
  resources for which "**licences not verified by me for any of these**". So we have two different
  entry counts (10,222 vs 3,934) and an unverified licence for the single sentiment resource the
  metric set leans on hardest.
- **Why it matters.** LabMT is the primary valence lexicon in the shipped design. If it is not CC BY,
  or if the CC BY grant covers the *paper* rather than the *dataset*, the valence metric loses its
  clean-licence basis and either VADER carries it alone or the metric is cut.
- **Already tried.** No upstream licence page was opened in either assigned file. Dodds et al. 2011,
  *PLoS ONE* 6(12):e26752, DOI 10.1371/journal.pone.0026752 was resolved via Crossref/OpenAlex in
  `13-verified-citations.md` (gold OA, CC-BY) — but note that file's own caveat: that DOI is the
  hedonometrics paper that *introduces* labMT 1.0, and "if they wanted the later
  expanded/multilingual labMT, that is a different publication." The dataset's own terms were never
  retrieved.
- **What a good answer looks like.** The URL of the canonical labMT distribution (hedonometer.org /
  UVM ScholarWorks / the paper's supplementary S1), the exact licence string on the *data file or its
  landing page*, the entry count in that specific artefact, and which labMT version it is (1.0 vs the
  expanded/multilingual release). A quoted licence line beats a summary.

### 1.2 Bing Liu opinion lexicon — is CC BY 4.0 an upstream grant or an NLTK annotation?

- **What is unknown.** `06` §5.12 records the licence as "CC BY 4.0 (per NLTK)" — i.e. the only source
  we opened for it is NLTK's `nltk_data` index, which lists `opinion_lexicon` as "Creative Commons
  Attribution 4.0 International, Copyright (C) 2011 Bing Liu". We never saw a grant from Liu himself.
  Our comparison table nonetheless colours it GREEN.
- **Why it matters.** It is one of only four lexicons in the "GREEN" tier and a named independent
  cross-check for the valence metric. A third-party redistributor's licence annotation is not a grant.
- **Already tried.** https://www.nltk.org/nltk_data/ was read. Liu's own page was not opened.
- **What a good answer looks like.** Liu's own distribution page (UIC) with the licence text as
  published by him, or a documented statement that no explicit grant exists upstream and NLTK's
  annotation is the only record.

### 1.3 SentiWordNet — CC BY-SA 3.0 or 4.0, and does ShareAlike reach a derived per-word table?

- **What is unknown.** Two things. (a) A **version discrepancy**: the data file header says
  "Attribution-ShareAlike 4.0 Unported (CC BY-SA 4.0)"; NLTK's index says "Creative Commons
  Attribution ShareAlike 3.0 Unported". `06` §5.5 resolves this by "trust the file", but that is our
  judgement, not a determination. (b) Whether ShareAlike obligations attach to the artefact we would
  actually ship — SentiWordNet is keyed on WordNet **synset IDs**, so any usable form is a derived,
  word-sense-collapsed table, and `06` §5.5 flags that "CC BY-SA on data can force the derived dataset
  to be BY-SA too."
- **Why it matters.** `BRAND_VOICE_METRICS.md` names "AFINN/SentiWordNet" in the safe core. If
  ShareAlike propagates to our derived lexicon, we would have to publish that lexicon under BY-SA —
  which may or may not be acceptable, but is a product decision nobody has made.
- **Already tried.** https://github.com/aesuli/SentiWordNet opened; `data/SentiWordNet_3.0.0.txt`
  downloaded (117,686 lines, 117,660 synset rows, 29,095 with a non-zero score) and its header read.
  NLTK index read. No CC-version dispute resolution was attempted.
- **What a good answer looks like.** Which licence version the current canonical distribution carries;
  and any authoritative guidance (Creative Commons' own FAQ, or a comparable published precedent) on
  whether a per-word aggregation of BY-SA scores is an adaptation that must itself be BY-SA.

### 1.4 WordNet (Princeton) licence — full text was never retrievable (HTTP 403)

- **What is unknown.** The complete WordNet licence terms. `06` §5.5 records:
  "I could not open wordnet.princeton.edu/license-and-commercial-use (HTTP 403), so the **full**
  WordNet licence text is **UNVERIFIED by me**". We have only NLTK's abbreviated record, which
  *indicates* commercial use is permitted with notice retention.
- **Why it matters.** It gates SentiWordNet entirely (synset-keyed), and gates any WordNet-based
  filtering step. `10` §2.6 also notes WordNet is a good *filter* even where it is a poor generator —
  a use we may want.
- **Already tried.** wordnet.princeton.edu/license-and-commercial-use → HTTP 403.
  https://www.nltk.org/nltk_data/ read as a substitute.
- **What a good answer looks like.** The verbatim current WordNet licence text with its URL, plus
  whether Princeton states anything specific about commercial redistribution of derived data.

### 1.5 AFINN — Apache-2.0 was read off the repo sidebar, not the LICENSE file; release state unknown

- **What is unknown.** `06` §5.4 states the licence as "**Apache-2.0** (stated in the repo sidebar)".
  The LICENSE file itself was not opened. Also: "Releases section empty — no tagged releases; last
  release date **UNKNOWN**."
- **Why it matters.** AFINN is called "the best licence in this entire survey" in `06` and is named in
  the metric set's safe core. GitHub's sidebar label is a heuristic classification, not the grant. A
  low-cost verification.
- **Already tried.** https://github.com/fnielsen/afinn opened; the five data files downloaded and
  counted (`AFINN-en-165.txt` 3,382 entries, −5..+5, etc.). LICENSE contents not read.
- **What a good answer looks like.** The LICENSE file contents (or PyPI licence metadata) confirming
  Apache-2.0, and the current PyPI release/version state.

---

## 2. LICENCES WE COULD NOT SETTLE — resources on the "seek permission" list

These are resources the design wants but cannot use without a written grant. Each entry below is a
question whose answer flips a metric from "described" to "unavailable" or vice versa.

### 2.1 Brysbaert, Warriner & Kuperman (2014) concreteness norms — no explicit data grant

- **What is unknown.** Whether the ~40k-lemma concreteness dataset (37,058 words + 2,896 two-word
  expressions) may be embedded in a commercial product. `06` §5.8: "**Licence: UNKNOWN.** `bronze` OA
  on OpenAlex means free-to-read at the publisher with **no open licence**. The paper text I read
  contains no data licence statement." The only positive signal is indirect: OpenAlex records a 2018
  Data Ark re-release "shared with the authors' permission" — which `06` explicitly says "**is not a
  licence grant I can quote.**"
- **Why it matters.** This is the single highest-value metric in the set per `BRAND_VOICE_METRICS.md`
  (it carries the only *marketing-outcome* validation of any feature, via Packard & Berger 2021,
  *JCR* 47(5):787–806) and it is a dimension LIWC does not have at all. It is currently gated on
  "get written permission".
- **Already tried.** Publisher PDF downloaded from
  https://link.springer.com/content/pdf/10.3758/s13428-013-0403-5.pdf (DOI 10.3758/s13428-013-0403-5).
  `crr.ugent.be/archives/1330` and `crr.ugent.be/programs-data/word-ratings` both probed → HTTP 404.
- **What a good answer looks like.** Either (a) a live canonical download page for these norms with an
  explicit licence statement, or (b) confirmation that no such statement exists anywhere and the only
  route is a direct email to Brysbaert — in which case, the current institutional contact address.
  A copy on OSF/Data Ark with a machine-readable licence field would settle it.
- **Note.** Already listed as item 4 on the brief in `14-web-verified-additions.md` §4. Retained here
  because it originates in an assigned file and because §2.1's framing (dataset licence vs paper OA
  status) is the part that must be answered, not "is the paper free to read".

### 2.2 Warriner, Kuperman & Brysbaert (2013) VAD norms — same grey zone

- **What is unknown.** Same as §2.1: bronze OA, no data licence in the paper. 13,915 lemmas, 9-point
  scales, DOI 10.3758/s13428-012-0314-x (note: `13-verified-citations.md` §8.1 corrected our earlier
  wrong DOI `...0210-4`, which is the AoA paper).
- **Why it matters.** `06` §5.11 calls this "the single most important licence arbitrage in the
  survey" — Warriner is the non-red substitute for NRC-VAD. Its status governs whether valence/arousal
  can be reported as continuous per-word norms at all. (Its *dominance* dimension is **not** wanted:
  that was the Clout proxy, and status scores are refused.)
- **Already tried.** Publisher PDF downloaded
  (https://link.springer.com/content/pdf/10.3758%2Fs13428-012-0314-x.pdf); no licence statement found
  in the text.
- **What a good answer looks like.** Same shape as §2.1. If Brysbaert's group has a single blanket
  reuse statement covering the whole CRR norm family (concreteness, AoA, VAD, SUBTLEX), that one
  document would close §2.1, §2.2 and §2.3 together — finding it is the efficient move.

### 2.3 Kuperman, Stadthagen-Gonzalez & Brysbaert (2012) age-of-acquisition norms

- **What is unknown.** (a) Data licence — same bronze/no-grant position. (b) A small unexplained count
  discrepancy: the paper says 30,121 content words; lingmatch's curated `crr_aoa` reports 31,105 terms.
  `06` §5.9: "UNKNOWN why (possibly includes the erratum additions)." There is an erratum at DOI
  10.3758/s13428-013-0348-8.
- **Why it matters.** AoA is the empirically grounded reading-level metric; `06` §9.5 lists it among
  the places "the open stack GAINS over LIWC-22". It is currently on the avoid-or-seek-permission list.
  The count discrepancy matters only for reproducibility of whichever file we would ship.
- **Already tried.** Publisher PDF downloaded
  (https://link.springer.com/content/pdf/10.3758/s13428-012-0210-4.pdf). Erratum not opened.
- **What a good answer looks like.** As §2.1, plus: which artefact (pre- or post-erratum) the 31,105-row
  version corresponds to.

### 2.4 Loughran-McDonald — commercial licence terms, and the missing per-category counts

- **What is unknown.** Two things. (a) What a commercial licence actually costs and grants. The site's
  entire licence text is two sentences: "The dictionary/sentiment lists are free for use in academic
  research." and "For commercial licenses, please contact us at loughranmcdonald@gmail.com." No terms,
  no price. (b) Per-category word counts are "**UNKNOWN from the page**"; lingmatch's curated copy
  reports 4,159 terms across 9 categories, which `06` §5.2 says "I could not verify that against the
  upstream file."
- **Why it matters.** LM's `strong modal` / `weak modal` categories are, per `06` §5.2, "a direct,
  purpose-built proxy for **hedging vs assertion**" — and hedging/certainty is the *first* stance
  category the design intends to build (`11-dictionary-gap-measured.md` §6). Even if we never ship LM,
  it is the best available external comparator for convergent validity of our hand-authored hedging
  category. Whether we can use it for validation, or only read it, depends on the terms.
- **Already tried.** https://sraf.nd.edu/loughranmcdonald-master-dictionary/ read (site notice "Updated:
  March, 2026"; coverage 1993–2025). The CSV itself was not opened.
- **What a good answer looks like.** Any published commercial-licence terms or fee schedule; failing
  that, a documented statement that terms are bilateral-only. Plus the per-category counts read off
  the current `Loughran-McDonald_MasterDictionary_1993-2025.csv`.

### 2.5 General Inquirer — the licence text is inside an `.edu`-gated download, and the host is dead

- **What is unknown.** The exact text of the licence that ships with the GI download. `06` §5.1: "I
  could not verify the exact text of the 'short license section' — it ships inside the download, which
  requires an .edu email. So the precise licence wording is **UNKNOWN**". What *is* on the record: an
  academic-purposes-only statement and an explicit "request not to distribute the General Inquirer on
  your own". Also unknown: whether any maintained/authoritative host exists now that
  `www.wjh.harvard.edu` no longer resolves.
- **Why it matters.** Downgraded from its original framing. GI's headline value in `06` was as "the
  closest lexical Clout proxy", and Clout is refused — so this is no longer metric-set-critical. What
  survives is narrower but real: GI's **Ovrst (Overstated, 696 words) / Undrst (Understated, 319
  words)** pair maps onto the assertiveness/hedging axis we *are* building, which makes GI a candidate
  external comparator for the same convergent-validity job as §2.4. It stays on the deliverable's
  "avoid or seek permission" list, so its terms are formally unresolved.
- **Already tried.** Read via Wayback (`web.archive.org` is blocked for WebFetch but reachable via
  curl): `http://web.archive.org/web/2019id_/http://www.wjh.harvard.edu/~inquirer/`, plus
  `homecat.htm` and `spreadsheet_guide.htm`. Live host confirmed non-resolving. Contact recorded on
  the page: Roger Hurwitz, rhhu@csail.mit.edu ("put 'Inquirer' as the first word").
- **What a good answer looks like.** The licence section text, quoted, from any accessible copy of the
  distribution; and whether a current maintained host or successor distribution exists. A documented
  "the project is defunct and no licence text is publicly retrievable" is also a usable answer.

### 2.6 MPQA subjectivity lexicon — the GPL grant exists only on a dead website

- **What is unknown.** Whether the GPL grant is authoritative and current. `06` §5.3 found the
  statement "Subjectivity Lexicon **Made available under the terms of GNU General Public License**"
  only on an archived capture of a host that no longer resolves — and separately: "**The README
  contains no licence clause** — I read it in full. The GPL statement exists only on the (now-dead)
  website." Secondary, and legal rather than factual: whether a GPL *data* file can be bundled into a
  proprietary product at all (`06` calls data-vs-program "a contested area of GPL interpretation").
- **Why it matters.** Two constructs hang on this. (a) MPQA's **strongsubj/weaksubj** distinction is
  described in `06` §5.3 as unique — "nothing in LIWC or in any other open resource here separates
  'inherently opinionated' from 'contextually opinionated' vocabulary" — and it maps to the
  factual-vs-evaluative register axis, which is adjacent to our shipped "positive evaluation" stance
  category. (b) The related `mpqa_arguing` lexicon (217 terms, 17 categories: assessments, authority,
  causation, conditionals, contrast, difficulty…) is flagged in `06` §5.12 as covering **argumentation
  structure, which nothing in LIWC covers** and which is directly relevant to persuasive copy. Both
  inherit the same GPL question.
- **Already tried.** Wayback:
  `http://web.archive.org/web/2020id_/https://mpqa.cs.pitt.edu/lexicons/subj_lexicon/` (GPL statement).
  The lexicon file (`subjclueslen1-HLTEMNLP05.tff`, 8,221 entries: strongsubj 5,569 / weaksubj 2,652)
  and README obtained from GitHub and Illinois GitLab mirrors. Live host `mpqa.cs.pitt.edu` confirmed
  non-resolving.
- **What a good answer looks like.** Any current authoritative host (Pitt successor page, an author's
  page, a Zenodo/LDC deposit) that restates the licence; or confirmation that the Wayback capture is
  the only surviving statement. Separately, whether `mpqa_arguing` has its own distinct licence
  statement anywhere — our notes have none for it.

### 2.7 WordNet-Affect — licence unstated, click-through text unpublished, size unknown

- **What is unknown.** Three things, and `06` §5.6 is unusually blunt about all of them. (a) Licence:
  the `wnaffect.html` page has no licence text, only "FBK-irst © 2009. All Rights Reserved."; the
  download page's "WordNet Domains is licensed under a Creative Commons Attribution 3.0 Unported
  License" statement "is scoped to WordNet *Domains*, and no separate licence is listed for the
  WordNet-Affect component." (b) The click-through agreement text "is not shown on the page". (c)
  **Size is UNKNOWN** — no synset or word counts are published anywhere we saw.
- **Why it matters.** `06` §5.6 calls this "conceptually the most interesting resource in this list for
  the problem at hand" because its **mood / trait / attitude** distinction is unique: no other resource
  separates a transient emotion from a stable disposition, "which is arguably exactly what 'brand
  voice' is (a stable trait, not a momentary mood)". It is also the resource whose licence we are least
  able to confirm. If the trait layer turned out to be CC BY 3.0 and non-trivially sized, it would be a
  candidate for the ~40-category affect/cognition gap identified in `11` §3.
- **Already tried.** https://wndomains.fbk.eu/wnaffect.html and https://wndomains.fbk.eu/download.html
  read. The form was not filled in, so the agreement text was never seen. `06` §5.6 recommends "a
  direct email to FBK".
- **What a good answer looks like.** The agreement text behind the form (quoted), an explicit statement
  of whether CC BY 3.0 covers the Affect layer, and a synset/entry count for the Affect extension.

### 2.8 NRC family — what does a commercial licence actually cost and grant?

- **What is unknown.** The NRC EmoLex page says the lexicon "has been commercially licensed to
  companies for a small fee." `06` §3.1: "Fee for a commercial licence: **UNKNOWN** (the page says only
  'a small fee', no figure)." Also unknown: whether a commercial licence lifts clause 5's
  no-redistribution prohibition ("Do not redistribute the data… You may not rent or license the use of
  the lexicon"), which is what would actually matter for a shipped product.
- **Why it matters.** Lower priority than it looks, because the NRC resources whose constructs we most
  wanted are refused on other grounds (Words of Warmth = warmth/competence = a refused status
  construct; NRC-VAD is superseded by Warriner). What remains is EmoLex/EIL as possible fillers for the
  ~40-category affect gap. So this is "would a cheap licence unlock the affect gap?" — a
  changes-metric-set question only if the fee is small *and* redistribution is permitted.
- **Already tried.** All four Mohammad pages read
  (`NRC-Emotion-Lexicon.htm`, `nrc-vad.html`, `AffectIntensity.htm`, `lexicons.html`). The 10-clause
  terms block was transcribed verbatim. No pricing enquiry was made; contact is
  saif.mohammad@nrc-cnrc.gc.ca.
- **What a good answer looks like.** Any published fee schedule or a public statement of commercial
  terms; and specifically whether a commercial licensee may **embed and redistribute** the lexicon
  inside a product, or only use it internally. If only the latter, NRC is out regardless of price and
  this gap closes permanently.

### 2.9 The sleeper: do any LLM provider's current terms permit shipping a lexicon authored with its output?

- **What is unknown.** Whether we may use a commercial LLM to help author our stance-category word
  lists and then ship those lists in a paid product. `10` §1.5 item 4 lists this among the questions
  requiring counsel: "Whether an LLM's terms of service permit using its output to build a lexicon we
  then ship — this is a live constraint on §2.3 and it is *provider-specific*. It must be read against
  whichever model we use, and it is the same class of clause as Receptiviti's." `10` §1.4 records that
  the whole area is `[INFERENCE]` only: "**No source opened.** §1.4 states the structural shape only
  and should be treated as my reasoning, not sourced fact."
- **Why it matters.** `10` §6.1 calls this "the sleeper" and states the risk plainly: it "risks
  recreating the exact vendor-output-restriction problem we are trying to escape". The whole
  hand-authored-stance-category plan in `11` §6 is the design's main content-lexicon route, and LLM
  assistance is the obvious way to make forty categories tractable. If provider terms forbid it, the
  authoring method changes before any work starts. `10` §1.5: "Check the terms *before* generating, not
  after."
- **Already tried.** Nothing. No provider terms page was opened in either assigned file. Note the
  adjacent, separately-flagged hazard in `10` §2.3: **training-data contamination** — "LIWC category
  names and exemplars are all over the literature. Asking a model to 'list words in the anxiety
  category' may reproduce memorised LIWC content… **This is a legal risk, not just a scientific one**".
- **What a good answer looks like.** For each candidate provider, the current terms clause governing
  output ownership and any restriction on using output to build a competing or derivative product or
  dataset, quoted with its section number and the terms' effective date. A comparison table across
  providers would let the authoring route be chosen on terms rather than capability.
- **Caveat on scope.** This straddles lexicon licensing and the LegalPrecedent agent's remit. It is
  recorded here because the *artefact* at risk is a lexicon, and because it is the one item our notes
  label a sleeper.

---

## 3. THE lingmatch OSF CATALOGUE — an index with no licence column

### 3.1 Which of the 59 catalogued dictionaries have upstream terms permitting commercial use?

- **What is unknown.** `06` §6.4(d) enumerated https://osf.io/y6g5b via the OSF API: 38 files, and a
  `dict_info.csv` cataloguing **59 dictionaries** with 14 metadata columns —
  `short, name, description, note, constructor, subject, terms, term_type, weighted, regex_characters,
  categories, ncategories, original_max, osf` — and "**no licence column**". The file "aggregates data
  whose upstream licences differ wildly, including at least one (`inquirer.dic`) whose upstream author
  explicitly asks for no third-party distribution, and several NRC files that are
  non-commercial-only." `06` §5.12 lists ~30 of these with "**licences not verified by me for any of
  these**".
- **Why it matters.** This is the best index of the open-lexicon landscape we found, and it is the
  natural place to look for a clean-licence filler for the ~40 affect/cognition categories that `11`
  §3 identifies as the real gap. But we cannot use it as a shopping list without per-item clearance,
  and several plausible candidates are named with unverified terms: `galc` (274 terms, 38 emotion
  categories — the finest-grained emotion taxonomy found), `emote` (2,197 terms, 10 categories incl.
  valence/arousal/imagery/concreteness), `whissell` Dictionary of Affect in Language (8,748 terms),
  `adict` (12,168 terms, 36 social categories), `depechemood` (114,000), `senticnet` (100,000).
- **Already tried.** OSF API enumeration; `dict_info.csv` (20,546 bytes) downloaded and all 14 columns
  checked. `adicat_function.dic` and `inquirer.dic` downloaded individually. No upstream clearance was
  attempted for any of the 59.
- **What a good answer looks like.** Realistically not all 59. The useful deliverable is: for the
  handful of *affect/cognition* candidates above, the upstream distribution page and the licence string
  found there — with an explicit "no licence statement exists" where that is the finding. A ranked
  shortlist of "clean licence + affect/cognition construct + non-trivial size" is what would change the
  metric set.
- **Secondary, low value.** `06` §3.2 and §10 item 10 flag that lingmatch's `emolex` row appears
  mislabelled: it lists DepecheMood's category names ("afraid, amused, angry, annoyed, dont_care,
  happy, inspired, sad") and 28,480 terms, neither of which matches EmoLex's 14,182 unigrams and 10
  categories. "I could not verify which artefact it holds." This only matters as a reliability signal
  about the catalogue itself.

---

## 4. MIRRORED AND ALLEGEDLY-LEAKED DICTIONARIES

Recorded here because the focus brief asked specifically whether our notes made claims about leaked
material. **They did not make any affirmative claim that leaked LIWC dictionaries exist.** What follows
is exactly what our notes say, and the two questions worth handing over — both of which are *defensive*
(so we can avoid the material), not acquisitive.

### 4.1 Does any public artefact purporting to be a LIWC `.dic` exist — so we can denylist it?

- **What our notes actually say.** `10` §4.3: "My targeted search returned no results, so I have **no
  evidence** either way from this session." `10` §5.2 records it as "**No evidence either way** from my
  searches." The only signal is indirect and explicitly labelled as such: chbrown's `liwc-python`
  README says "please do not open an issue in this repository with the intent of subverting encryption
  implemented by the LIWC developers", from which `10` §4.3 infers only "That sentence exists because
  people ask." Our notes carry a **standing instruction**: "if any artifact purporting to be a LIWC
  `.dic` is encountered, do not download it, do not inspect it, do not diff against it."
- **Why it matters.** Not for acquisition — we will not use leaked material. It matters because
  `10` §1.3 and §6.1 identify **independent creation as the project's single best legal asset**, and
  that asset is destroyed provably (shell history) by ever touching such a file. The build therefore
  needs a *denylist* and a hygiene rule for transitive dependencies: a pip/npm package, HuggingFace
  dataset, or GitHub mirror that silently vendors a LIWC dictionary would contaminate us by accident.
- **Already tried.** Targeted searches via the DuckDuckGo HTML/lite endpoints (WebSearch was
  unavailable) returned nothing. GitHub MCP code searches for LIWC dictionary content were run in `06`
  §"GitHub searches performed" and surfaced only parsers that ship no dictionary.
- **What a good answer looks like.** A yes/no on whether such artefacts are publicly findable, and if
  yes, **identifiers only** (repo/dataset names, package names) so they can be added to a denylist and
  a dependency-audit rule — explicitly **not** links to download, and no inspection of contents. A
  clean "nothing findable" is equally useful and lets us state the position rather than hedge it.

### 4.2 Does a third-party mirror ever carry permission? The `inquirer.dic`-on-OSF case

- **What is unknown.** Whether the copy of the General Inquirer in the lingmatch OSF repository
  (`inquirer.dic`, 263,444 bytes; `06` measured it at 226 categories / 8,623 entries) is distributed
  with any permission from the upstream authors. `06` §5.1: "That copy's redistribution status is
  **unclear and I would not rely on it** — the upstream author explicitly requests no third-party
  distribution, and a third party hosting it on OSF does not create a licence. **Flag this to legal
  before use.** Do not treat 'it's on OSF' as permission." The same shape of question applies to the
  NRC files in that repository, whose upstream terms forbid redistribution outright.
- **Why it matters.** This is the general rule the build needs, not a one-off: *when may we rely on a
  mirror?* Getting it wrong contaminates the independent-creation position in the same way §4.1 does,
  only via a resource that looks respectable. It also determines whether the lingmatch OSF repo can be
  used as a *source* at all, or only as an *index* (our current position is index-only).
- **Already tried.** OSF API enumeration; the file downloaded and counted. No permission enquiry to
  either the GI authors or the lingmatch maintainer.
- **What a good answer looks like.** Any statement by the lingmatch maintainer (Micah Iserman) about
  the provenance/permission status of the redistributed dictionaries — a README, OSF wiki, paper, or
  issue thread. Failing that, confirmation that no such statement exists, which settles the question
  as "index-only, permanently".

---

## 5. INDUCTION-METHOD AND VALIDATION FIGURES WE COULD NOT SOURCE

These are the numbers that calibrate *how well an independently built lexicon can be expected to
perform*. They change what we promise, and one of them changes the target lexicon size.

### 5.1 Pietraszkiewicz et al. (2019) — the per-category correlations against LIWC

- **What is unknown.** The actual numbers. `10` §5.2 marks this "**UNKNOWN.** Closed access;
  BORIS/SONAR/Lund/Lancaster yielded no PDF. **Highest-value gap in the evidence base.**" And `10`
  §4.1: "This is the highest-value gap in my evidence: it is the most direct published measurement of
  'independently built dictionary vs LIWC category' that exists." All we have is the OpenAlex abstract:
  the dictionaries were built "following the Linguistic Inquiry and Word Count (LIWC) method",
  validated by convergence with "conceptually related LIWC categories (Study 2)" and human ratings
  (Study 3), with discriminant validity from "little to no overlap with unrelated LIWC categories".
- **Why it matters.** It is the closest published precedent for exactly what we are doing: hand-author
  a small category set by LIWC's own method, then validate it. Its convergent/discriminant numbers are
  the realistic expectation band for our hand-authored stance categories, and therefore for what
  `BRAND_VOICE_METRICS.md` §6 should set as a pass mark. Note: we want the **method calibration**, not
  the dictionary — agency/communion as a shipped construct is refused (status/warmth).
- **Already tried.** OpenAlex confirms `oa_status: closed`, no OA location, for DOI 10.1002/ejsp.2561
  (*European Journal of Social Psychology* 49(5):871–887, 2019). Repository copies sought and not found
  at BORIS (boris.unibe.ch/id/eprint/132110), SONAR, portal.research.lu.se, lup.lub.lu.se, and
  Lancaster. Note Ryan Boyd (a LIWC-22 author) is a co-author.
- **What a good answer looks like.** The Study 2 correlation table transcribed: which LIWC categories,
  which agency/communion scales, and the r values — plus the discriminant figures. Even the abstract's
  numbers, if the abstract states any, would help. A confirmed "no open copy exists anywhere" is worth
  knowing too, because it converts this from a research task into an interlibrary-loan task.
- **Note.** Already item 3 on the brief in `14` §4 and `BRAND_VOICE_CAPABILITIES.md` §5b. Retained
  because it originates in an assigned file and is the single most-flagged gap in it.

### 5.2 Any per-category open-lexicon-vs-LIWC correlation measured on marketing or advertising copy

- **What is unknown.** Whether such a figure exists at all. `10` §3.5 assembles every cross-lexicon
  agreement figure we could find and every single one is on the wrong register: Empath's r = 0.900 /
  0.906 was measured on "tweets/StackExchange/reviews/novels; 2M words, 4,500 docs" and the paper's own
  Limitations concede "we have not tested how well Empath's categories generalize beyond the core set
  it shares with LIWC." `10` §2.2 and `00f` record that the 0.906 **did not transfer** when we
  re-measured Empath on brand copy.
- **Why it matters.** It sets whether we can quote *any* prior expectation for our own register. If no
  domain-matched figure exists, the honest statement in the deliverables is "no published calibration
  exists for persuasive commercial copy; ours will be the first", which is a materially different claim
  from citing 0.906 with caveats. `10` §2.2 states the resulting rule: "treat every published
  cross-lexicon correlation as domain-specific until re-measured on brand copy."
- **Already tried.** All figures in `10` §3.5 were chased to primary sources where obtainable; arXiv
  API queries on `LIWC` + `large language model` (12 results) and `lexicon induction` + `large language
  model` (4 results, all bilingual lexicon induction, inapplicable); DuckDuckGo lite/HTML queries.
  Nothing domain-matched surfaced.
- **What a good answer looks like.** A citation with the corpus described (advertising copy, product
  pages, brand social, marketing emails) and per-category agreement figures — or a documented absence
  after a proper search of the marketing/consumer-research literature (JCR, JMR, *Journal of
  Advertising*, *Journal of Interactive Marketing*), which is where such a study would live if it
  existed.
- **Note.** Overlaps item 5 on the brief in `14` §4.

### 5.3 VADER's per-domain performance figures from the ICWSM-14 paper, especially NYT editorials

- **What is unknown.** The actual accuracy/F1 numbers behind VADER's own claim that it "works well on
  texts from other domains". `06` §4.3: "**I could not verify the per-domain F1 / correlation figures
  from the paper** — the repo README does not reproduce the paper's Table 4/5 performance numbers, and
  I did not obtain the ICWSM-14 PDF. So: the claim 'works well on other domains' is stated by the
  authors and backed by the existence of an NYT-editorial ground-truth set, but **the exact NYT-domain
  accuracy figure is UNKNOWN to me.**"
- **Why it matters.** VADER is shipped — `BRAND_VOICE_METRICS.md` names it as the short-text valence
  metric precisely because it is rule-based and deterministic. But `06` §4.3 also records two
  wrong-register hazards for marketing copy: VADER's capitalisation-emphasis and exclamation-mark
  amplifiers "will systematically inflate compound scores on ad copy and CTAs (which use caps and
  exclamation marks as *design conventions*, not affect)", and `06` §4.3 recommends disabling them —
  "a deviation from VADER-as-published [that] must be documented as such." The NYT-editorial number is
  the closest published evidence for how VADER behaves on *edited formal prose*, which is the register
  we are in. It changes how strongly we can claim VADER is appropriate, and whether the amplifier
  disabling needs a stronger justification than our own inference.
- **Already tried.** The repo README was read in full and does not reproduce the performance tables.
  `13-verified-citations.md` has since resolved the paper: Hutto & Gilbert (2014), ICWSM 8(1):216–225,
  DOI 10.1609/icwsm.v8i1.14550, **diamond OA on AAAI OJS** — so the PDF should now be directly
  obtainable, which our earlier notes did not know.
- **What a good answer looks like.** Tables 4/5 (or equivalent) transcribed: per-domain
  precision/recall/F1 or correlation for the NYT-editorial set specifically, alongside the tweet set,
  so the size of the register penalty is visible. Also useful: any statement in the paper about how the
  punctuation/capitalisation amplifiers were validated, since that is the part we intend to switch off.

### 5.4 Gamache et al. (2015) — the 27 + 25 = 52 word counts, from the primary source

- **What is unknown.** The exact composition of the regulatory-focus dictionary. `10` §5.2 lists it as
  "Second-hand from a peer-reviewed citing article (J. Int'l Management via ScienceDirect). AMJ
  original not opened; terry.uga.edu slides 403'd." Our only quote is from the citing article: "a list
  of 27 promotion words and 25 prevention words—developed and validated by Gamache et al. (2015)."
- **Why it matters.** This is one of the three legs on which the design's **target lexicon size** rests.
  `11` §6 sets the build target at "~30 entries per category, not hundreds", justified by Garten et al.
  2018 (verified) *plus* "the Gamache et al. (2015) regulatory-focus dictionary, in production use in
  management research, is **52 words total**." If 52 is wrong — if the published dictionary is much
  larger, or if the 27/25 figure refers to seed words rather than the full list — the target changes
  and so does the effort estimate for each stance category.
- **Already tried.** ScienceDirect citing article read. terry.uga.edu AOM-2016 slides → HTTP 403.
  `13-verified-citations.md` has since resolved the primary: *Academy of Management Journal*
  58(4):1261–1282, DOI 10.5465/amj.2013.0377, with a **green submitted version on Figshare (CC-BY)** —
  a lead our earlier notes did not have.
- **What a good answer looks like.** The word counts and, ideally, the word lists from the AMJ paper's
  appendix or the Figshare submitted version. Confirmation that 27/25 are the *full* categories rather
  than seeds.

### 5.5 Krippendorff's α threshold bands — the primary locator was never confirmed

- **What is unknown.** The authoritative source for the ≥0.80 / 0.67–0.79 / <0.67 interpretation bands.
  `10` §3.2 verified the bands from https://www.k-alpha.org/methodological-notes, which attributes them
  to Marzi, Balzano & Marchiori (2024) p. 3, *MethodsX* 12:102545, and the 0.80 cutoff additionally to
  Krippendorff (2019), *Content Analysis*, 4th ed. But: "The widely-cited 'Krippendorff 2004, p. 241'
  locator for these figures is *not* confirmed by any source I opened — the k-alpha page gives no page
  number for Krippendorff and credits p. 3 of Marzi et al. instead." `10` also downloaded Krippendorff's
  "Computing Krippendorff's Alpha-Reliability" and records that it "contains no threshold statement".
- **Why it matters.** These thresholds are the pass/fail gate in the human-validation protocol that
  every hand-authored stance category must clear before it ships (`11` §6: "each gated on passing its
  own human-validation study"). Citing a locator we cannot verify in a document that will be shown to
  clients or counsel is exactly the kind of second-hand precision this project has been disciplined
  about avoiding elsewhere.
- **Already tried.** k-alpha.org read. https://www.statisticshowto.com/krippendorffs-alpha/ → HTTP 403,
  which `10`'s source list explicitly names as "why the α ≥ .800 / ≥ .667 cutoffs remain unverified
  against a primary source". The 2004 book was not accessible.
- **What a good answer looks like.** The page in Krippendorff (2004 or 2019) where the bands actually
  appear, quoted, with the edition and page — or a confirmation that the bands originate with a
  different author and Krippendorff never stated them, in which case we cite Marzi et al. and drop the
  Krippendorff attribution.

### 5.6 Has anyone published a validated, LLM-generated psychological lexicon with per-category agreement?

- **What is unknown.** Whether the specific thing we might do has prior art. `10` §4.2: "No paper I
  found uses an LLM to *generate* a LIWC-like lexicon and then validates it against LIWC per-category.
  The LLM work replaces the *scoring step*, not the *dictionary*. So the specific thing this brief
  contemplates — LLM-generated LIWC-equivalent categories with measured agreement — appears to be
  **unpublished**. We would be first, which means no calibration figure exists and we would have to
  establish one ourselves."
- **Why it matters.** It changes whether the stance-category authoring method can cite prior art for
  its validation protocol and expected agreement, or must present itself as novel. `10` §2.3 also lists
  four failure modes specific to LLM lexicon generation (fluent plausibility, frequency blindness,
  training-data contamination, version drift) — published prior art would tell us which of those
  actually bit in practice, and at what magnitude.
- **Already tried.** arXiv API queries as in §5.2; DuckDuckGo lite queries on LLM psychological
  dictionary validation. `10` §2.3 did find the closest *protocol* (Bunt, Goddard, Reader & Gillespie,
  *Frontiers in Social Psychology* 3, 2025, DOI 10.3389/frsps.2025.1460277) — but that validates LLM
  *classification*, not an LLM-*generated dictionary*.
- **What a good answer looks like.** Any 2024–2026 paper that prompts an LLM for category word lists
  and then reports validation (human agreement, convergent validity, or agreement with an existing
  dictionary) per category. A confirmed absence is a usable finding and lets us say "first" with
  confidence instead of "apparently first".

### 5.7 Young & Soroka (2012) — the r = .753 LIWC/Lexicoder figure, from the primary source

- **What is unknown.** Whether the figure and its framing are as our secondary source reports. `10`
  §4.1: "**Treat .753 as second-hand.**" Our only quote is from Windsor, Cupit & Windsor (2019), *PLoS
  ONE* 14(11):e0224425: "Young and Soroka demonstrate that LIWC has the highest correlation (.753) with
  the Lexicoder Sentiment Dictionary" "compared with eight other automated sentiment analysis programs."
- **Why it matters.** Modest but real. It is the *only* figure we have for how well an independently
  built, validated dictionary agrees with LIWC on a real corpus outside the Empath family — i.e. a
  second data point for the calibration band in §5.1/§5.2. `10` also flags a framing subtlety worth
  confirming: "the direction of that sentence: it is offered as evidence that *LIWC* is well-behaved,
  and the LSD is the reference, not the imitator."
- **Already tried.** Windsor et al. (2019) opened and quoted. Young & Soroka primary is paywalled at
  Taylor & Francis; `snsoroka.com` and sentometrics PDF paths both 404'd.
- **What a good answer looks like.** The primary paper's own statement of the correlation, what it was
  computed over (documents? categories? which categories?), and the LSD entry counts (our notes have
  "2,858 negative / 1,709 positive words plus negation entries", sourced only from quanteda's
  documentation).

### 5.8 FrameNet — coverage and licence, never investigated

- **What is unknown.** Both. `10` §2.6: "FrameNet: richer role structure, much smaller coverage.
  **UNKNOWN** — I did not verify FrameNet's coverage or licence in this session; do not assume either."
  `10` §5.2 repeats it as "**UNKNOWN** — not investigated this session." No URL or DOI is recorded in
  our notes for it.
- **Why it matters.** Low but non-zero. Two possible uses. (a) `10` §2.6 notes WordNet-family resources
  are useful as a *filter* ("does this string have a plausible sense in this POS?") even where they are
  poor generators — which is precisely the admission test `11` §4 defines for hand-authored entries.
  (b) `14` §1.3 flags speech-act classification as a plausible future feature supported by spaCy's
  dependency parse; FrameNet is the standard resource for frame/role structure.
- **Already tried.** Nothing. Explicitly not investigated.
- **What a good answer looks like.** The current FrameNet release, its licence (and whether commercial
  use and redistribution are permitted), lexical-unit count, and whether a maintained
  machine-readable distribution exists.

---

## 6. DROPPED CANDIDATES — 25 items, with the reason for each

| # | Candidate gap (as our notes framed it) | Where | Why dropped |
|---|---|---|---|
| 1 | LIWC-22 / Receptiviti pricing — "UNKNOWN, no figures on any page I opened" | `06` §0, §10.2 | Decided: no LIWC licence. Price is irrelevant, and `10` §6.1 argues acquisition would make the legal position *worse*. |
| 2 | Whether Kacewicz et al. (2014) publishes a Clout formula — "the single most consequential gap in the survey" | `06` §6.3, §10.1 | Summary variable, refused. Also note the deliverable has since recorded the answer's substance (`CAPABILITIES` §4.6: "reports pronoun/status *findings*, no closed-form equation"). |
| 3 | Clout's percentile normalisation / reference corpus | `06` §6.3.1 | Summary variable, refused; and numeric LIWC comparability is refused. |
| 4 | Authentic — the retired "exclusive words" category's modern successor | `06` §6.3 | Summary variable, refused. |
| 5 | Tone — how `posemo − negemo` becomes 1–99, and how LIWC-22's `tone_pos`/`tone_neg` differ from 2004 posemo/negemo | `06` §6.3 | Summary variable, refused. |
| 6 | 0–100 vs 1–99 scale range — "which is authoritative for LIWC-22 is UNKNOWN" | `06` §6.1 | Summary variables, refused. |
| 7 | LIWC-22's minimum word count before summary measures are withheld — "threshold word count is UNKNOWN" | `06` §6.1 | Summary variables, refused; and we measured our own thresholds (336 words minimum, 654 for the CDI). |
| 8 | Whether the LIWC-22 manual repeats the "prior commercial agreements" wording | `06` §10.13 | Bookkeeping about a summary-variable disclaimer; no decision hangs on it. |
| 9 | `liwc-text-analysis` licence — 1072-byte LICENSE file never opened, PyPI declares nothing | `06` §1.2, §10.4 | The bring-your-own-dictionary path is itself prohibited (`BRAND_VOICE_DESIGN.md`: the EULA reaches "any of its components"), so the parser's licence is moot. |
| 10 | Empath's PyPI `license` metadata reads `UNKNOWN` while the repo has MIT `LICENSE.txt` | `06` §2.5 | Empath is refused (`CAPABILITIES` §4.7: "**No.** Nine years unmaintained; measured failures on brand copy"). |
| 11 | Empath's category-generation quality if the dead EC2 backend were revived — "untestable" | `06` §2.6, §10.12 | Empath refused. |
| 12 | Empath's 200-categories-in-paper vs 194-in-file discrepancy | `06` §2.2 | Empath refused; and we measured 194 ourselves, so it is resolved for any purpose we have. |
| 13 | SUBTLEX-US commercial redistribution — "freely available for research purposes", status "UNKNOWN / likely restricted" | `06` §5.10 | Superseded by design: `06` itself recommends generating frequency norms instead, and `BRAND_VOICE_ARCHITECTURE.md` adopts `wordfreq` 3.1.1 (Apache-2.0). |
| 14 | MFD 2.0 / eMFD dictionary data licence — "UNKNOWN"; only the `emfdscore` *code* is GPL-3.0 | `06` §5.7 | Moral-foundation categories are not in the metric set; `CAPABILITIES` §4.7 already lists MFD under avoid. |
| 15 | NRC Words of Warmth licence specifically — "conceptually closest to Clout" | `06` §3.6, §5 table | Warmth/competence/status scores are refused outright. §2.8 retains the *general* NRC commercial-terms question. |
| 16 | NRC-EIL count discrepancy — lingmatch's 5,975 vs the page's "close to 10,000", "UNKNOWN why" | `06` §3.4 | Trivial; NRC is out on terms regardless. |
| 17 | NRC Hashtag lexicon family terms | `06` §3.5 | Our own note: "the **worst** fit of the NRC family for formal marketing copy — wrong register, unbounded scores". |
| 18 | `wwbp_prospection` licence — "plausible open substitute for LIWC's focuspast/present/future triad" | `06` §5.12 | Time orientation is computed from spaCy tense morphology with no lexicon (`11` §1 counts it among the 34 dictionary-free variables). |
| 19 | `humor` (4,997), `insults` (637), `offensive` (1,383), `banbuilder` licences | `06` §5.12 | funny↔serious and respectful↔irreverent are refused (no ground truth). |
| 20 | `personal_values` (1,068 terms, 14 Schwartz categories) licence | `06` §5.12 | Values-signalling is not in the metric set, and the closest modern resource was resolved elsewhere as CC BY-**NC** (`14` §1.4), i.e. unusable. |
| 21 | `agency_communion` (447 terms) licence | `06` §5.12 | Agency/communion ≈ competence/warmth ≈ a refused status construct. §5.1 retains the Pietraszkiewicz *validation figures*, which is a methods question, not a resource question. |
| 22 | GPT/LLM API cost per token — "UNKNOWN from this source" | `06` §7.1, §7.4 | No LLM in the scoring path; not a lexicon question. |
| 23 | GPT cross-version drift and non-determinism magnitudes | `06` §7.1 | Already decided against LLM scoring for exactly these reasons; further figures change nothing. |
| 24 | Whether GPL is acceptable for the bundled `adicat_function` function-word dictionary | `06` §11.1 | Our own note calls it "a nice-to-have, not load-bearing" because the spaCy-only path covers all eight CDI inputs, and `BRAND_VOICE_ARCHITECTURE.md` takes the POS-tag route. The residual GPL-data-bundling question is folded into §2.6, which has a live resource attached. |
| 25 | ProCD v. Zeidenberg holding; Bowers v. Baystate; BHB v. William Hill / Fixtures Marketing; ADA v. Delta Dental and the taxonomy line; Sega/Connectix/Google v. Oracle; Baker v. Selden; 2024 EU Data Act amendments to Directive 96/9/EC | `10` §5.2 | All legal-precedent items, which are the LegalPrecedent agent's remit rather than lexicon licensing. §4.2 retains the one legal question that is specifically about relying on a mirrored lexicon file. |

---

## 7. Quick triage for the external researcher

If time is limited, this is the order that changes the most decisions per unit effort.

**Blocks the build:**
1. §1.1 LabMT data licence (a shipped metric rests on an unverified determination).
2. §4.1 LabMT-unrelated but equally urgent: the leaked/mirrored-dictionary denylist, because a
   contamination event is irreversible.
3. §5.6 / and the LLM-terms question flagged in `10` §1.5 item 4 — whether any provider's current terms
   permit shipping a lexicon authored with model output. This is the "sleeper" our notes call out, and
   it must be answered *before* generating, not after.

**Changes the metric set:**
4. §2.1 concreteness licence (highest-value single metric).
5. §1.3 + §1.4 SentiWordNet/WordNet chain.
6. §1.2 Bing Liu upstream grant.
7. §3.1 the lingmatch shortlist for the affect/cognition gap.
8. §2.6 MPQA + `mpqa_arguing`.

**Changes what we claim:**
9. §5.1 Pietraszkiewicz correlations.
10. §5.2 any domain-matched open-lexicon-vs-LIWC figure.
11. §5.3 VADER's NYT-editorial numbers (now known to be diamond OA — should be easy).
12. §5.4 Gamache's 52 words (now known to have a CC-BY Figshare preprint — should be easy).
13. §5.5 Krippendorff threshold locator.

**Cheap wins, low stakes:** §1.5 AFINN LICENSE file, §2.3 AoA count discrepancy, §5.7 Young & Soroka,
§5.8 FrameNet, §3.1's `emolex` mislabelling.
