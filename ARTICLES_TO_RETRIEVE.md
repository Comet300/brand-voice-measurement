# Articles to Retrieve — RESOLVED 2026-08-05

> **STATUS: CLOSED.** Valentin retrieved 7 of the 9 items to `~/Projects/VOICE_CTX/`. All were
> extracted (`research/_extract-*.md`, ~3,000 lines) and applied. Outcome per item:
>
> | # | Item | Outcome |
> |---|---|---|
> | 1 | Pietraszkiewicz "Big Two" | **Retrieved.** The per-category LIWC *correlation* table I asked for **does not exist** — Study 2 is word-list overlap (Jaccard + LSA cosine), not text-level agreement. Convergent overlap is low (max .28); discriminant exactly 0. Lexicon size corrected: **376 terms** (192 Agency + 184 Communion), not the 447 our notes had. |
> | 2 | Humphreys & Wang | **Retrieved, highest-value item.** Gave us a citable acceptance gate (Krippendorff α ≥ 70% per category and averaged, or hit rate ≥ 80% with false-hit < 10%), sampling rules (10–20% of corpus; Weber's 10-entry saturation), and the ruling that **tf-idf is wrong for function words** — use the prior-informed log-odds ratio. Also the one paper that **contradicts our position**: see `research/20-humphreys-tension.md`. |
> | 3 | Brysbaert concreteness | **Retrieved. Licence confirmed absent from both channels** — no CC statement, no reuse grant; supplementary data gated to "authorized users" under "all rights held exclusively by Psychonomic Society, Inc." **But the paper supplies the escape: r = .92 with MRC.** See `research/18-brysbaert-licence-settled.md`. |
> | 4 | Hunter & Grant per-category table | **Not retrieved.** Still open — the Aston PDF blocks automated fetch. |
> | 5 | Cruz second-person betas | **Retrieved, and it narrows our citation.** Their measure is a **binary presence/absence dummy** (≥1 hit from a 20-term list) on posts averaging 24.39 words — *not* a rate, never length-normalised. Effects are small (d ≈ 0.17–0.34, ≤2.8% of variance). It does **not** license a dose-response claim for our continuous second-person rate. |
> | 6 | Grieve feature ranking | **Retrieved, and it validates our core.** Word + punctuation profile ranks **1st of 34** best-variants across 39 techniques. Grieve prefers it over the numerically-tied character 2-gram because "the word and punctuation mark profile is **not affected by such thematic patterns**" — a direct topic-independence citation. See `research/19-grieve-feature-ranking.md`. |
> | 7 | Berger & Milkman arousal | **Retrieved → DROP THE FEATURE.** Arousal is never scored from text: it is a theory label on four **hand-coded** emotions (3 raters, 5-point scale) plus a lab self-report. Non-automatable. |
> | 8 | Kronrod & Danziger figurative | **Retrieved → DROP THE FEATURE.** Figurativeness is **100% human-rated** in all four studies, holistic 1–6/1–7 intensity, no lexicon or algorithm. |
> | 9 | Meire et al. | **Not retrieved.** Lowest priority, no loss. |
>
> **Still open:** the Hunter & Grant per-category table (#4), the MRC concreteness licence, and an
> email to marc.brysbaert@ugent.be asking *who* controls reuse of the supplementary data — the authors
> or the Psychonomic Society.
>
> Original brief preserved below for reference.

---

## Original brief

Everything reachable without institutional access has now been retrieved and mined. What remains is
this list. It is short on purpose: only items where the *specific number or clause we need* is behind
the paywall, and where getting it would change a decision.

**Format:** each entry says exactly what to extract, so you don't have to read the whole paper. If a
PDF is easier to hand me than a summary, just drop it anywhere and tell me the path — I'll extract the
tables myself with `pdftotext`.

---

## Priority 1 — Changes a shipped metric

### 1. Pietraszkiewicz et al. (2019), "The big two dictionaries"

*European Journal of Social Psychology* 49(5):871–887, **doi:10.1002/ejsp.2561**
Wiley. Lund repository has metadata only, no PDF.

**Extract:**
- **Study 2's per-category correlation table against LIWC categories** — both the convergent
  correlations (agency/communion vs conceptually related LIWC categories) and the discriminant ones
  (vs unrelated categories). These are the numbers we need.
- **Study 4** — the advertisement analysis. What features, what effect sizes.
- Any **data-availability or licence statement**, and whether the OSF deposit (`osf.io/p7fzb`) states
  reuse terms.

**Why:** this is the only validated, published, LIWC-comparable dictionary built by an independent
team — and **Ryan Boyd, LIWC's own developer, is a co-author**, which makes the LIWC comparison
authoritative rather than third-party. Its convergent/discriminant numbers tell us what agreement a
hand-authored category can realistically achieve, which is the calibration our stance lexicon has no
benchmark for. And Study 4 is applied to **advertisements** — the only register-matched validation
found anywhere in this project.

**Already known:** the dictionaries *are* distributed (OSF `osf.io/p7fzb`; a standardized version is
catalogued as 447 terms across 2 categories, `agency_communion.dic`). Only the numbers and the licence
are missing.

### 2. Humphreys & Wang (2018), "Automated Text Analysis for Consumer Research"

*Journal of Consumer Research*, **doi:10.1093/jcr/ucx104**, 2018. Confirmed against Crossref;
**closed access** (also indexed on RePEc, no PDF there).

**Possible easier route:** Humphreys also has a *Handbook of Market Research* chapter, "Automated Text
Analysis" (doi:10.1007/978-3-319-57413-4_26, 2022) — also closed, but a handbook chapter is often a
fuller methodological treatment than the journal article, and your library may have Springer handbook
access even without JCR.

**Extract:**
- The **six-stage dictionary-construction procedure**, in enough detail to follow it.
- The **construct-validity protocol** they recommend — specifically how they say to validate a
  hand-built dictionary.
- Any **sampling or statistical guidance** (minimum corpus sizes, unit of analysis, significance
  handling).

**Why:** this is the methodology touchstone for exactly what we are doing — building our own
dictionary for a consumer-research application. We are currently inventing our validation protocol
from first principles when a peer-reviewed one exists in our own target field. This is the single
highest-value methodology retrieval on the list.

### 3. Brysbaert, Warriner & Kuperman (2013) concreteness — the licence, not the paper

**doi:10.3758/s13428-013-0403-5**, *Behavior Research Methods*. Paper is free to read (bronze), so you
may not need access at all — but the *data* licence is the question.

**Extract:** any licence, terms-of-use, or permission statement attached to the **ratings files**
(not the article). Check the article's availability statement, the supplementary materials, and any
OSF deposit.

**Why:** concreteness is our highest-value single metric (Packard & Berger 2021 link it to actual
purchase). Its status is currently **genuinely unstated** — I verified the archived Ghent distribution
page carries no Creative Commons notice at all, contrary to an external report. See
`research/15-web-researcher-verification.md` §1.

**Realistic expectation:** you probably won't find a licence, because there isn't one posted. In that
case the answer is **email Marc Brysbaert (marc.brysbaert@ugent.be)** and ask directly for commercial-use
permission. The live CRR site is under reconstruction, so email is the only route. That request is
worth sending regardless of what the paper says.

---

## Priority 2 — Sharpens a claim or closes a stated gap

### 4. Hunter & Grant (2025) — the per-category precision/recall table

*Applied Corpus Linguistics* 5(1):100118, **doi:10.1016/j.acorp.2025.100118**. **Open access** — but
the Aston repository blocks automated fetching. Manual download from
`publications.aston.ac.uk/id/eprint/47080`.

**Extract:** the tables "List of analyzed LIWC categories" and "Precision, recall, and F-score" —
specifically **which categories** hit the 49.6% precision / 41.7% recall floors.

**Why:** we cite the headline figures as evidence that LIWC's own item-level coding is unreliable. If
the worst categories are content categories (which we already refuse) the finding is weaker for us; if
they include function-word or affect categories, it is stronger. Right now we're citing a number
without knowing what it applies to.

**Caveats already noted:** small study — 8 users, 266–405 words each, from a white-nationalist forum.
The LIWC developer published a rejoinder (pancakes.wtf, Jan 2025) arguing LIWC deliberately trades
recall for precision. Worth reading alongside.

### 5. Cruz, Leonhardt & Pezzuti (2017) — the betas

*Journal of Interactive Marketing* 39:104–116, **doi:10.1016/j.intmar.2017.05.001**

**Extract:** the effect sizes for second-person pronoun presence on involvement and brand attitude,
and the collectivism moderation.

**Why:** `second_person_rate` is one of our cheapest metrics (N_req = 1,057 words) and this is its
main marketing-outcome citation. We currently cite the thesis without the magnitude.

**Shortcut:** a free preprint reportedly exists at
`isiarticles.com/bundles/Article/pre/pdf/84763.pdf` — try that before using your access.

### 6. Grieve (2007), "Quantitative Authorship Attribution: An Evaluation of Techniques"

*Literary and Linguistic Computing* 22(3), **doi:10.1093/llc/fqm020**

**Extract:** which of the 39 measurement types performed best, and the relative accuracies.

**Why:** it is the standard evaluation of stylometric feature sets. Our feature choice (function words,
punctuation, POS rates) is justified by general argument rather than by this comparison. If punctuation
or function-word frequencies rank at the top, that is a direct citation for our design; if they don't,
we should know.

---

## Priority 3 — Nice to have, don't spend much on these

### 7. Berger & Milkman (2012), "What Makes Online Content Viral?"

*Journal of Marketing Research* 49(2):192–205

**Extract:** how **arousal** was operationalised — which lexicon or coding scheme, and the effect sizes.

**Why:** frequently cited in this space; we would only use it if the operationalisation is something we
could compute. Low priority because arousal is not currently in our metric set.

### 8. Kronrod & Danziger (2013), "'Wii will rock you!'"

*Journal of Consumer Research* 40(4)

**Extract:** how figurative language was **detected computationally** (if at all — it may be
hand-coded, which would make it useless to us).

**Why:** figurative-language detection would be a differentiating feature. Likely hand-coded, in which
case the answer is "not automatable" and we drop it. Cheap to check, low expected value.

### 9. Meire, Coussement, De Caigny & Hoornaert (2022)

**Extract:** whatever the paper actually is — our note is thin. Confirm the title and whether it is
relevant to brand-authored text at all.

---

## Do NOT bother retrieving

- **Kacewicz et al. (2014)** on `Clout` and **Newman et al. (2003)** on `Authentic` — we refuse both
  metrics on validity grounds, so the formulas are moot even if disclosed.
- Anything about LIWC licensing or pricing — decision is final, we are not licensing.
- **Pavlick & Tetreault (2016)** — **done.** I retrieved it from ACL Anthology and extracted the
  numbers; see `research/16-pavlick-extracted.md`. It closed the licence question (paper is CC BY 4.0,
  printed on page 1), gave the inter-annotator agreement table, and produced a finding that changed two
  of our decisions.

---

## Already closed without your access, for reference

| Question | Outcome |
|---|---|
| The premise gap (does brand copy predict perception) | Documented absence — no study beyond Xu et al. |
| LIWC-22 tokenization | Partially closed; **the API and desktop app contradict each other** |
| Language Style Matching formula | Obtained from Ireland & Pennebaker 2010; implementable |
| LLM terms for lexicon authoring | Permitted, verbatim from both providers |
| AFINN / SentiWordNet / Bing Liu / NRC licences | Resolved and corrected |
| Evaluative Lexicon terms | Free academic only; commercial by negotiation |
| MATTR / MTLD thresholds | Sourced (Zenker & Kyle 2021) |
| spaCy version and model accuracies | Resolved |
| LIWC category counts (94 / 102 / 117) | Reconciled — they count different things |
| Pavlick licence and agreement figures | Retrieved and extracted myself |
