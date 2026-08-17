# What the Tool Can and Cannot Do

Companion to `BRAND_VOICE_ARCHITECTURE.md` (how it works), `BRAND_VOICE_METRICS.md` (metric
definitions), `BRAND_VOICE_DESIGN.md` (build plan). This document is the honest capability boundary:
what can be scored, what can be measured, what must be refused, and what is out of reach entirely.

Every threshold here is computed from LIWC's openly published norm table, not estimated.
Reproducible: `research/capability_boundary.py`, `research/nreq.py`, `research/cdi_nreq.py`.

---

## 1. The single most important limitation

**Below ~336 words, no distributional metric is reliable. At all.**

| Asset type | Words | Distributional metrics measurable |
|---|---|---|
| Email subject line | ~10 | **0 of 111** |
| Tagline, button label, CTA | 5–15 | **0 of 111** |
| Push notification | ~25 | **0 of 111** |
| Headline + subhead | ~40 | **0 of 111** |
| Product card | ~120 | **0 of 111** |
| Landing page | ~300 | **0 of 111** |
| Long landing page | ~600 | 5 (`AllPunc`, `Exclam`, `QMark`, `OtherP`, `Conversation`) |
| Blog post | ~900 | 12 |
| Ten pages | ~3,000 | 43 |
| Channel corpus | ~10,000 | 71 |
| Brand corpus | ~25,000 | **93** |

Plus the composite formality index (CDI) at **654 words** — cheaper than any of its own eight
inputs, because the multinomial cross terms subtract.

This is arithmetic, not a tuning problem. A 12-word CTA has a quantization floor of 8.3 percentage
points per token: one word moving between categories swings the metric by 8.3 points. No statistical
technique recovers signal that was never sampled.

**Consequence for the product:** the highest-value, highest-volume marketing copy — taglines,
buttons, subject lines, ad headlines, push notifications — **cannot be scored distributionally, ever.**
That is why the architecture has a rules layer, and why the rules layer probably carries most of the
delivered value.

---

## 2. What we can score, by layer

### Layer 1 — Rules and compliance (works at ANY length)

Deterministic, auditable, needs no statistical validation because a banned-word rule is correct by
construction. **This is the only layer that can gate publication**, and the only thing that works on
a button label.

| Capability | How | Gates? |
|---|---|---|
| Banned / required terminology | versioned word lists | **Yes** |
| Sentence-length caps | block-aware segmentation | **Yes** |
| Contraction policy ("we use contractions") | tokenizer-level detection | **Yes** |
| CTA verb patterns (imperative-first) | dependency parse, ROOT is base-form verb | **Yes** |
| Punctuation and capitalisation conventions | token classification | **Yes** |
| Passive-voice prohibition | `nsubjpass`/`auxpass`/`agent` | **Yes** |
| Hedging / modal prohibition | `tag_ == MD` | **Yes** |
| Reading-level ceilings | Flesch-Kincaid etc., **long-form only** | Yes, above the length gate |
| Line-level explanation of every violation | by construction | — |

Ground truth is the customer's own style guide, which is the strongest available basis: it *is* the
requirement rather than a proxy for it.

### Layer 2 — Distributional metrics (aggregates only, never gates)

| Metric | Threshold | Tier | Basis |
|---|---|---|---|
| **Formality (CDI)** | 654w | DESCRIBED | Published open-access formula; r = 0.998 with LIWC's `Analytic` at register level |
| Punctuation profile (7 vars) | 336–1,123w | OBSERVED | Direct counts |
| Long-word rate | 648w | OBSERVED | Direct count, tokenization-sensitive |
| Pronoun profile (I / we / you / third) | 786–4,474w | OBSERVED | Closed-class lists |
| Function-word rates (articles, prepositions, auxiliaries, conjunctions, adverbs, negations) | 2,558–6,791w | OBSERVED | POS-derived |
| Passive / imperative / modal / question rate | sentence-level | OBSERVED | Dependency parse |
| Verbless-fragment rate | sentence-level | OBSERVED | Dependency parse |
| Words per sentence | needs block-aware segmentation | OBSERVED | 2–27× error if naive |
| Readability (7 indices) | long-form only | DESCRIBED | Closed-form |
| Lexical diversity (MATTR) | all lengths, descriptive | OBSERVED | Moving window; never raw TTR |
| Valence (LabMT CC BY 3.0, VADER MIT) | VADER works on short text | DESCRIBED | Open lexicons |
| Concreteness (Brysbaert) | **licence permission required** | DESCRIBED | Strongest marketing-outcome evidence of any feature |
| Stance categories (certainty, hedging, politeness, positive evaluation, urgency) | per-category, each needs its own validation | DESCRIBED | Hand-authored, POS-aware, ~30 entries each |

### What we can determine at the corpus level

- **Register placement against public anchors.** "Your product pages read more formally than New
  York Times articles" — from LIWC's published 15-register table, no licence needed.
- **Drift over time.** Centroid movement across brand-months, with control charts. Needs a frozen
  instrument version and a frozen reference corpus, or drift is uninterpretable.
- **Distance from the brand's own centroid**, decomposed so it names which dimension is off.
- **Between-brand differences** — but only at ≥25,000 words per brand per channel, and only on
  style variables, never content ones.

---

## 3. Hard limitations

### 3.1 Cannot measure

| Cannot do | Why |
|---|---|
| Score a tagline, button, or subject line distributionally | 0 of 111 metrics clear threshold below 336 words |
| Report `Analytic`, `Clout`, `Authentic`, `Tone` | Vendor-declared non-transparent; three have no published formula |
| Any honesty, trust, or authenticity score | `Authentic` is tautological on prepared copy (its floor *is* scripted registers) and derives from a deception classifier at r ≈ 0.22 |
| Any status, power, confidence, or leadership score | `Clout` has no published formula, and on LIWC's own norms ranks movie dialogue (77.7) and invented TAT stories (77.4) **above** Congressional speeches (55.1) |
| Funny ↔ serious, respectful ↔ irreverent | No public human-rated corpus, no non-circular automatic substitute. Two of the four NN/g dimensions are simply unavailable |
| Brand personality (Aaker's five dimensions) | A *perception* scale, not a linguistic one; no validated crosswalk from text features |
| Topic/content categories (`health`, `money`, `work`, `food`) | These measure what a brand **sells**, not how it speaks — `food` runs 6.07× its grand mean in restaurant reviews |
| `lack`, `memory`, `fulfill` | Need >50,000 words to resolve against real register variation |
| Non-English | Machine translation normalises exactly the function-word style being measured, so it is specifically wrong here. Native dictionaries are a multi-year project with judging panels — **this is the gap that would genuinely stop a multi-market launch** |
| Numeric comparability with published LIWC results | Tokenization alone moves `BigWords` by 13.97pp against a between-register SD of 2.5–6.7 |

### 3.2 Can measure but must not gate

Distributional metrics on a single asset. Even above the length gate, a per-document score has an
interval wide enough that gating on it would flip decisions on noise. Aggregate, then inform.

### 3.3 Precision limits

| Corpus | Median 95% CI width as % of the value (low-base-rate categories) |
|---|---|
| 100 words | 353% |
| 300 words | 204% |
| 1,000 words | 112% |
| 5,000 words | 50% |
| 25,000 words | 22% |

At 300 words the typical low-frequency category has a confidence interval **twice as wide as its own
value**. Reporting it as a number would be fiction.

### 3.4 The instrument is part of the measurement

- Tokenization choice moves `BigWords` by ~14 percentage points — two to five between-register
  standard deviations.
- The parser mis-segments headline stacks by 2× and hero sections by **27×**, and words-per-sentence
  feeds the formality index. Fixed by a custom component; the fix must be in place.
- **Drift is a bias term, not variance.** A tagger update shifts every document in the same
  direction, so pooling more documents makes it *worse*, not better. Version pinning detects change;
  it does not neutralise it.
- A rolling reference corpus is plausibly a larger drift source than every technical cause combined,
  and is entirely self-inflicted. Freeze it.

### 3.5 Validity ceiling

LIWC's own manual reports correlations between its categories and self-reports of **.05 to .40,
averaging ~.15 to ~.20**, and judge ratings at .15–.30. That is the realistic ceiling for this class
of instrument. A result inside that band is a **success**, not a disappointment — and any claim of
much higher accuracy should be treated as a bug.

**And one methodological cost we accept knowingly.** Humphreys & Wang (2018), the field's own
methodology paper for automated text analysis in consumer research, states (p.1288, verbatim): "if a
standard dictionary exists, researchers should use it **if at all possible**… If they wish to create a
new dictionary for an existing construct, researchers should **run and compare the new dictionary to
any existing dictionary** for the construct." We do the opposite, and we cannot run their prescribed
comparison — the LIWC EULA and Receptiviti's terms both bar it. So **our stance lexicons will have
weaker concurrent validity than a standard dictionary, by the standard of the field's own methodology
paper.** Mitigations: their advice is conditioned on "if at all possible"; the same page explicitly
carves out custom dictionaries for "culturally or socially specific categories"; we substitute
comparison against *openly licensed* instruments (LabMT, VADER, the Big Two OSF dictionaries); and we
publish and version our lists. Full reasoning in `research/20-humphreys-tension.md`.

There is also **no published evidence** that LIWC's summary variables predict brand-perception
outcomes. They were validated for academic success, social hierarchy, and deception. The features
with actual marketing-outcome evidence are **concreteness and pronouns**, neither of which is a LIWC
summary variable.

### 3.6 The premise itself is untested — and this is the biggest limitation of all

**Xu, Liu, Gou, Akkiraju, Mahmud, Sinha, Hu & Qiao, "Predicting Perceived Brand Personality with
Social Media", ICWSM, doi:10.1609/icwsm.v10i1.14733** (open access) is the one study that measured
this, and it was read in full during this project (`research/verify-construct-mapping.md` §0).

n = 219 brands surveyed / 10,950 responses, but only **118 brands had sufficient Twitter data** to model (per Pamuksuz et al. 2021). **The brand's own copy ("Official Announcement") reached
R² ≈ 0.10 and was significantly the WEAKEST of three signals** — User Imagery and Employee Imagery
each reached ≈ 0.25, p < 0.01. Per-trait R² ranged 0.18–0.67 (average 0.42), with `honest` weakest at
0.18.

Read this precisely, because it cuts both ways:

- **It is not a refutation.** R² ≈ 0.10 is not zero — a brand's own copy does carry signal. The paper
  also supplies published coefficients for features we already ship, notably **prepositions →
  Competence β = 0.16**, which is direct support for the formality axis.
- **It is a ceiling warning.** What a brand says about itself predicts perceived personality less
  well than what its users and employees say. A tool reading only brand-authored copy is working with
  the weakest of the three available signals.
- **The register is not ours.** Their brand channel was 680,056 tweets averaging **14.0 words** —
  below every threshold in §1. Whether long-form web copy does better is **untested**.

**So the open question, precisely framed:** does a brand's own long-form copy predict perceived voice
better than the R² ≈ 0.10 that 14-word tweets achieved? Cheap to test, and it gates the product. Do
it before Phase 1.

### 3.7 LIWC's own item-level coding is unreliable

Worth stating as a limitation of the whole method class, not just of our implementation. Hunter &
Grant (2025, *Applied Corpus Linguistics*, open access) manually checked LIWC-22's automated codings
and found, verbatim: *"the LIWC coding cannot be relied upon – **precision falls to as low as 49.6%
and recall as low as 41.7%** for some categories."*

That is dictionary coding being noisy **before any text-length effect is considered**. It compounds
with the ~.15–.20 criterion-validity ceiling in §3.5. Neither is a reason not to build — but both
are reasons to report intervals, refuse below thresholds, and validate against human judgment of
brand voice rather than against LIWC.

---

## 4. Reading list for end-to-end build

Grouped by what each is needed *for*. **Every citation below was resolved against Crossref,
OpenAlex, arXiv or PubMed** — 36 of 37 works confirmed, with open-access status checked. Full
bibliographic detail in [`research/13-verified-citations.md`](research/13-verified-citations.md);
web-found additions in [`research/14-web-verified-additions.md`](research/14-web-verified-additions.md).

**Two citation errors were found and corrected in the process — both worth knowing about:**

1. **A silent wrong-DOI error.** `10.3758/s13428-012-0210-4` had been used for the Warriner
   valence/arousal/dominance norms. It resolves cleanly — but to **Kuperman et al. (2012),
   "Age-of-acquisition ratings for 30,000 English words"**, a different norm set measuring a
   different construct. The correct Warriner DOI is **`10.3758/s13428-012-0314-x`** and the year is
   **2013**. Verified both against Crossref. This is the dangerous class of error: nothing throws,
   so nothing warns you.
2. **A non-existent paper.** The external dossier cited "Struthers et al. (2025), *Forensic Science
   International: Digital Investigation*" for LIWC precision/recall. **No such paper exists**
   (Crossref returns zero results). The **numbers are real** — precision as low as 49.6%, recall as
   low as 41.7%, verbatim — but the source is **Hunter, M. & Grant, T. (2025), "Is LIWC reliable,
   efficient, and effective for the analysis of large online datasets in forensic and security
   contexts?", *Applied Corpus Linguistics* 5(1):100118**, doi:10.1016/j.acorp.2025.100118, open
   access. Right institution and year, wrong authors and journal.

**Open access: 18 of 36 freely obtainable.** Note that three key norm sets (concreteness, VAD, DDR)
are *bronze* — free to read but with **no open licence**, so the dataset licence is a separate
question from the paper's access status. That distinction is what catches teams out.

### 4.1 Must read — the formulas you will implement

| # | Work | Why | Access |
|---|---|---|---|
| 1 | **Pennebaker, Chung, Frazee, Lavergne & Beaver (2014). "When Small Words Foretell Academic Success." *PLoS ONE* 9(12):e115844** | **The single most important paper.** Contains the only published LIWC summary-variable formula (the CDI), verbatim, with unit weights. Implement the 8-term, `+30`, raw-percentage form | **Open, CC-BY** |
| 2 | **Boyd, Ashokkumar, Seraj & Pennebaker (2022). *The Development and Psychometric Properties of LIWC-22*** | Category hierarchy, KR-20 reliabilities, Test Kitchen corpus composition, and the admission that the summary variables are non-transparent. Also links the open norm table | Free PDF |
| 3 | **Tausczik & Pennebaker (2010). "The Psychological Meaning of Words." *J. Language and Social Psychology* 29(1)** | What each dimension family actually means empirically, and Language Style Matching. The transfer-risk reasoning for brand copy starts here | Widely available |
| 4 | **Heylighen & Dewaele (2002). "Variation in the Contextuality of Language." *Foundations of Science* 7(3)** | The F-score. **Read it, don't ship it** — I measured r = 0.984 with the CDI, so it double-counts. Useful as an independent convergent-validity check | — |

### 4.2 Must read — reliability and short text

| # | Work | Why |
|---|---|---|
| 5 | **Garten, Hoover, Johnson, Boghrati, Iskiwitch & Dehghani (2018). "Dictionaries and distributions." *Behavior Research Methods* 50:344–361** | **The finding that reframes lexicon design.** A 4-word seed set beat the full LIWC positive/negative dictionaries (F1 0.763 vs 0.658); performance peaks at ~30 words then *declines*. Open access |
| 6 | **McCarthy & Jarvis (2010). "MTLD, vocd-D, and HD-D." *Behavior Research Methods* 42(2):381–392** | Why raw type-token ratio is unusable across lengths, and what to use instead |
| 7 | **Covington & McFall (2010). MATTR** | The moving-window diversity measure that works below the length gate |
| 8 | **Monroe, Colaresi & Quinn (2008). "Fightin' Words." *Political Analysis* 16(4)** | Log-odds with informative Dirichlet priors — the right way to compare word usage between two corpora. Directly applicable to brand-vs-competitor |
| 8b | **Hunter & Grant (2025). "Is LIWC reliable, efficient, and effective...?" *Applied Corpus Linguistics* 5(1):100118** | **Independent 2025 evaluation of LIWC-22 itself:** precision as low as **49.6%**, recall as low as **41.7%** on some categories, before any length effect. Strong evidence that agreement with LIWC is not a target worth optimising for. Open access |

### 4.3 Must read — validation

| # | Work | Why |
|---|---|---|
| 9 | **Pavlick & Tetreault (2016). "An Empirical Analysis of Formality in Online Communication." *TACL* 4:61–74** | **Your validation corpus.** Sentence-level formality, mean of 5 human judges, four genres; paper CC BY 4.0, HuggingFace mirror declares CC BY 3.0. Lets you correlate against humans *and* measure length decay. Replaces a panel study |
| 10 | **Boyd & Schwartz (2021). "Natural Language Analysis and the Psychology of Verbal Behavior"** | The four-validities framework for this specific method class |
| 11 | **Rathje et al. (2024). *PNAS* 121** | Dictionary methods at r = 0.22–0.30 vs GPT-4 at 0.66–0.75 against human labels — calibrates what "good" means |
| 12 | **Sajadi, Damevski & Chatterjee (2025). "Psycholinguistic Analyses in Software Engineering Text." arXiv:2503.05992** | A systematic review of a field that applied LIWC outside its validation base — exactly our situation. Read its critique sections; note its "Threats to Validity" section is about the review process, not the method |

### 4.4 Must read — the target construct

| # | Work | Why |
|---|---|---|
| 13 | **Packard & Berger (2021). "How Concrete Language Shapes Customer Satisfaction." *JCR* 47(5):787–806** | **The strongest marketing-outcome evidence for any linguistic feature.** Concrete language raised satisfaction, purchase intention and actual purchase. This is why concreteness is worth licensing |
| 14 | **Packard, Moore & McFerran (2018). "(I'm) Happy to Help (You)." *JMR* 55(4)** | First-person-singular effects on satisfaction — validates the pronoun profile in a marketing context |
| 15 | **Packard & Berger (2020). "Thinking of You." *Psychological Science* 31(4)** | Second-person pronoun effects |
| 15b | **Cruz, Leonhardt & Pezzuti (2017). "Second Person Pronouns Enhance Consumer Involvement and Brand Attitude." *J. Interactive Marketing* 39:104–116** | **Retrieved and read — the citation is narrower than we assumed.** Their field measure is a **binary presence/absence dummy** (≥1 hit from a printed 20-term list) on individual Facebook posts averaging **24.39 words** — never a rate, never length-normalised. Effects are small: d ≈ 0.17–0.34, ≤2.8% of variance, and moderated by collectivism (the effect holds for *lower*-collectivism consumers). **So it supports "second-person presence matters" but licenses NO dose-response claim for our continuous rate.** Cite it for direction, not magnitude. |
| 15c | **Ordenes, Grewal, Ludwig, de Ruyter, Mahr & Wetzels (2018). "Cutting through Content Clutter." *JCR* 45(5)** | Speech-act analysis of *brand-authored* social copy against a behavioural outcome (sharing) — one of very few papers in the right register with the right unit of analysis. Open access |
| 15d | **Rocklage, Rucker & Nordgren (2018). "The Evaluative Lexicon 2.0." *Behavior Research Methods* 50(4):1327–1344** | Measures **emotionality, extremity, valence**, built from **9M reviews + 1,500 judges**, validated on **5.7M more**, benchmarked directly against LIWC and Warriner. **The best available candidate to fill our affect-category gap, and validated on reviews — commercial evaluative language, far closer to our register than LIWC's essays.** Licensing unresolved (see §4.7) |
| 16 | **Moran (2016), Nielsen Norman Group, "The Impact of Tone of Voice on Users' Brand Perception"** | The four bipolar tone dimensions. The most operationalisable practitioner framework — and it tells you which two dimensions to cut |
| 17 | **Aaker (1997). "Dimensions of Brand Personality." *JMR* 34(3)** | Read to understand why it is **not** directly computable — it is a perception scale |

### 4.5 Must read — topic vs style

| # | Work | Why |
|---|---|---|
| 18 | **Koppel, Schler & Argamon**, on authorship attribution | Why function words are the classic stylometric feature set: they are topic-independent. The theoretical basis for restricting voice metrics to style variables |
| 19 | **Sapkota et al. (2014). "Cross-Topic Authorship Attribution." COLING** | How to test that you are measuring style rather than topic — the basis for the cross-genre holdout |
| 20 | **Burrows's Delta** literature | The standard distance measure on function-word profiles |

### 4.6 Read for the summary variables you will NOT implement

Needed to justify the refusals defensibly, not to build:

| # | Work | Verdict it supports |
|---|---|---|
| 21 | Kacewicz, Pennebaker, Davis, Jeon & Graesser (2014). *JLSP* 33(2) | `Clout`'s basis — reports pronoun/status *findings*, **no closed-form equation**. Paywalled |
| 22 | Newman, Pennebaker, Berry & Richards (2003). "Lying Words." *PSPB* 29(5) | `Authentic`'s basis — a deception classifier whose published betas reproduce official `Authentic` at r ≈ 0.22, and whose largest term refers to a category LIWC **retired in 2015** |
| 23 | Cohn, Mehl & Pennebaker (2004). *Psychological Science* 15(10) | `Tone`'s basis — no published composite |

### 4.7 Lexicons and resources (read the licence, not just the paper)

| Resource | Licence | Use? |
|---|---|---|
| **LabMT** (Dodds et al. 2011, *PLoS ONE* 6(12):e26752) | **CC BY 3.0** | **Yes**, with attribution |
| **VADER** (Hutto & Gilbert 2014, ICWSM) | **MIT** | **Yes** — rule-based, fully deterministic, short-text tuned |
| **Brysbaert, Warriner & Kuperman (2013)** concreteness, 40k lemmas (`10.3758/s13428-013-0403-5`) | **NO GRANT, and the publisher reserves rights.** I read the paper: the norms ship as Springer supplementary material "**available to authorized users**", under a notice stating "**all rights are held exclusively by Psychonomic Society, Inc.**" No reuse term anywhere in the paper, its Availability section, or the authors' distribution page. See `research/18-brysbaert-licence-settled.md`. | **Blocked.** Email marc.brysbaert@ugent.be *and ask who controls reuse* — authors or the Psychonomic Society. If the publisher, it is a slow path. **Meanwhile use MRC (next row), which the paper itself reports at r = .92.** |
| **MRC Psycholinguistic Database** concreteness, **4,292** lemmas | Public/academic — **still unverified by us** | **The real alternative, not a weak fallback.** Brysbaert's own paper reports **r = .92** with MRC and says its ratings "provide very much the same information". The trade is coverage (4,292 vs ~40,000), which we can measure ourselves on real brand copy — no permission needed. |
| **Warriner, Kuperman & Brysbaert (2013)** valence/arousal/dominance, 13,915 lemmas (`10.3758/s13428-012-0314-x` — **not** `...0210-4`) | **CC BY-NC-ND 3.0 — CONFIRMED** (verified on the archived Ghent page for "Affective ratings for nearly 14 thousand English words") | **DO NOT USE.** NonCommercial *and* NoDerivatives — a shipped per-word table is arguably a derivative even with commercial permission |
| **Evaluative Lexicon 2.0** → now the **"Lexical Suite"** (lexicalsuite.com) | **RESOLVED: "free for academic use, but if you are interested in using it for your business or for profit, please get in touch with me"** | **Commercial use requires negotiated terms** with Matt Rocklage (m.rocklage@northeastern.edu). Unpriced. Registration required even for academic download. Now bundles a **Certainty Lexicon** (Rocklage, He, Rucker & Nordgren 2023, *JMR* 60(5):870-88) measuring confidence in an opinion — directly relevant to our `certainty` stance category. Caveat: "will not code a piece of text if it does not contain an LS word" |
| **Personal Values Dictionary** (Ponizovskiy et al. 2020, `10.1002/per.2294`) | **CC BY-NonCommercial** (verified from the article footer) | **No** for a paid product. Read for method: built on 525,901,609 words, ≥2 expert raters per word, ≥200-word text floor, and reported validity of **r = .1–.4** — independent corroboration of the method class's ceiling |
| **Empath** (Fast, Chen & Bernstein 2016, arXiv:1602.06979) | MIT in repo, `UNKNOWN` on PyPI | **No.** Nine years unmaintained; measured failures on brand copy (`ship`→`ocean`, `cloud`→`weather`) |
| **NRC EmoLex / VAD** | Research-free; **commercial available via "a perpetual commercial licence for a nominal one-time fee"** through the NRC virtual store (no published price) | **Viable** — cheap and actually *available*, unlike LIWC. Contact NRC if we want affect categories |
| **AFINN** | **ODbL v1.0** — not Apache-2.0, which covers only the Python wrapper *code* | Yes, but copyleft: attribution + keep-open-if-adapted |
| **SentiWordNet** | **CC BY-SA 4.0**; commercial use *explicitly allowed* with attribution | Yes — but **ShareAlike propagates to any derived per-word table we ship.** Decide deliberately or drop it |
| **Bing Liu opinion lexicon** | **Permission-based with attribution, no upstream CC grant.** NLTK says only "Distributed with permission"; the CC BY 4.0 seen in the wild is third-party repackaging | Grey — attribution at minimum |
| Kuperman AoA, Moral Foundations Dictionary, General Inquirer, MPQA, WordNet | No explicit grant retrievable | Avoid or seek permission |
| **LIWC-22 norm table** (117 vars × 16 registers) | Published openly on liwc.app | **Yes as input.** Do not redistribute |

**The unambiguously safe core:** LabMT (CC BY 3.0) + VADER (MIT) + our own function-word lists.
SentiWordNet is usable commercially but drags ShareAlike onto anything derived from it. Full
verification trail in `research/15-web-researcher-verification.md`.

### 4.8 Legal (read, then get counsel)

| # | Work | Why |
|---|---|---|
| 24 | ***Feist Publications v. Rural Telephone Service*, 499 U.S. 340 (1991)** | Compilation copyright "is thin"; a later compiler "remains free to use the facts" absent the same selection and arrangement. Verified verbatim |
| 25 | **17 U.S.C. §102(b)** | Ideas, procedures and methods of operation are unprotectable |
| 26 | **EU Directive 96/9/EC**, Arts 1(2), 3(1), 7(1), 7(2), 7(5) | The sui generis database right survives even where originality fails; Art 7(5) forecloses piecemeal harvesting |
| 27 | **LIWC-22 EULA** (liwc.app/help/eula) and **Receptiviti Terms** | The operative prohibitions. §3(c)/§3(h) block score-based distillation and even evaluation-time comparison |

**Standing conclusion: do not buy a LIWC licence.** As non-licensees the exposure is a weak
copyright question about an artifact never touched; as licensees it becomes a strong contract
prohibition affirmatively accepted. Clean-room reasoning does not help — it answers copyright, not
breach of contract.

### 4.9 Tooling docs

spaCy usage and API (pipeline, dependency labels, `Doc.set_extension`, custom components,
`is_sent_start`); `textdescriptives` 2.8.4 (Apache-2.0, verified working with spaCy 3.8.14).

---

## 5. Reading order for a build

1. **Pennebaker et al. 2014** — the formula you implement (#1)
2. **LIWC-22 manual** — the variable landscape and the norm table (#2)
3. **Garten et al. 2018** — before authoring any lexicon; it will change your target size (#5)
4. **Pavlick & Tetreault 2016** — set up validation before building features (#9)
5. **Packard & Berger 2021** — what the market actually cares about (#13)
6. **Feist + the EULA** — before writing a line of dictionary code (#24, #27)
7. Everything else as the relevant phase arrives.

---

## 5b. What to ask a web-search-capable researcher

Seven questions I could not close with the tools available here (no WebSearch; literature APIs and
direct fetches only). Ordered by value, each phrased so the answer is checkable. Full versions in
[`research/14-web-verified-additions.md`](research/14-web-verified-additions.md) §4.

1. **Does any peer-reviewed study test whether a brand's own published copy predicts independently
   measured brand-voice or brand-personality perception?** Report effect sizes and unit of analysis.
   *A documented absence is a valid finding* — it would mean the premise is untested rather than
   disproven. **(Gates everything. Ask this first.)**
2. **Current licensing terms for the Evaluative Lexicon 2.0.** evaluativelexicon.com now redirects
   to lexicalsuite.com, which 403s. Free for commercial use? Registration? Word count?
   *(Blocks the best affect-category candidate.)*
3. **Pietraszkiewicz et al. (2019) agency/communion dictionary — the per-category correlations
   against LIWC.** Closed access; flagged as the highest-value unclosed gap in
   `research/10-lexicon-distillation.md` §5.2.
4. **Written licensing status of the Brysbaert (2014) concreteness norms for commercial embedding.**
   Currently "no explicit grant", and it is the single highest-value metric per Packard & Berger.
5. **Any published per-category correlation between an open lexicon and LIWC on marketing or
   advertising copy specifically** — as opposed to Empath's r ≈ 0.90 on its own corpus, which we
   measured as not transferring.
6. **Has anyone published a validated formula, or a reimplementation with reported agreement, for
   LIWC's Clout or Authentic?** We concluded no; a negative confirmation from a broader search would
   let us state the refusal more strongly.
7. **Practitioner-side evidence on which brand-voice attributes buyers actually ask to have
   measured** — content-strategy surveys, Acrolinx/Writer published methodology, analyst reports.
   Our metric set is derived from what is *measurable*, not from what is *demanded*. That is a real
   gap and no amount of literature closes it.

## 6. Honest summary

**What this tool is good at:** describing the measurable style of a *corpus* of brand copy, placing
it against public register anchors, tracking its drift over time with defensible uncertainty, and
enforcing style-guide rules at any length with line-level explanations.

**The framing this forces, and we should adopt it deliberately.** The tool measures *describable
style features*; it does not *predict perception*. External research confirmed by documented absence
that **no study beyond Xu et al. has ever tested the link** between a brand's own copy and
independently surveyed brand-voice perception — searched across Google Scholar, OpenAlex, Semantic
Scholar, arXiv and six publisher platforms, plus the reference lists of two systematic reviews. The
sole data point found R² ≈ 0.10 for brand-authored copy, on 14-word tweets.

So the honest claim is: *"the one study that tested this found brand copy alone weakly predicts
perceived personality."* The predictive link is under-studied rather than settled — which is a
defensible thing to say, and considerably better than implying a link nobody has demonstrated.

**What it is not:** a way to score a tagline, a psychological profile of a brand, a trust or
authenticity meter, or a substitute for LIWC.

The defensible commercial position is **auditability where it is required** — regulated copy in
finance, pharma and insurance, where an approval decision must be justified to a compliance officer
and "the model said so" is not acceptable. That is narrower than "brand voice tool", and it is what
this architecture is actually good at.
