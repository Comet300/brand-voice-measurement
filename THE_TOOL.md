# The Tool — What It Is, What It Measures, How

Written after ~4,300 lines of research, 7 retrieved papers, 3 adversarial verification passes and a
31-item consistency audit. This is the answer to "given everything, what can we actually build?"

Companion documents: `BRAND_VOICE_ARCHITECTURE.md` (mechanics), `BRAND_VOICE_METRICS.md` (metric
definitions and validation), `BRAND_VOICE_DESIGN.md` (build plan), `BRAND_VOICE_CAPABILITIES.md`
(hard limits and reading list).

---

## 1. What it is, in one paragraph

**A style-measurement instrument for brand copy, with a rules engine in front of it.** The rules
engine checks any text of any length against a customer's own style guide and can gate publication.
The measurement layer profiles a *corpus* of a brand's copy on roughly 30 verifiable style features,
places it against public register anchors, tracks drift over time, and reports every number with an
interval and a refusal when the text is too short. It carries no proprietary dependency, and every
claim it makes is tagged as observation, description, or inference.

**What it is not:** a way to score a tagline, a psychological profile of a brand, a trust or
authenticity meter, or a LIWC substitute.

---

## 2. The two layers, and why there are two

The single hardest measured constraint drove this: **below ~336 words, no distributional metric is
reliable.** Not "less reliable" — zero of 111 candidate variables clear their own threshold. That
kills distributional scoring for taglines, buttons, subject lines and ad headlines, which is most
marketing copy by volume.

| | **Layer 1 — Rules** | **Layer 2 — Measurement** |
|---|---|---|
| Works at | **any length, including 3 words** | corpora above per-variable gates |
| Ground truth | the customer's own style guide | the brand's own corpus + public anchors |
| Needs statistical validation? | **No** — a banned-word rule is correct by construction | Yes, per the protocol in §6 |
| **Can gate publication?** | **Yes** | **No — informs only** |
| Determinism | exact | frozen instrument + recorded version |

Layer 1 is unglamorous and probably carries most of the delivered value. The evidence for that is not
ours: **Acrolinx and Writer.com use no distributional psycholinguistic metrics at all.** They gate on
rule violations, because it is the only thing that works on a button label.

---

## 3. What Layer 1 can do (any length)

Deterministic, auditable, line-level explanations. All computable from spaCy's parse plus versioned
word lists.

| Capability | How |
|---|---|
| Banned / required terminology | versioned word lists |
| Sentence-length caps | block-aware segmentation (§5) |
| Contraction policy | tokenizer-level detection |
| CTA verb patterns (imperative-first) | ROOT is `tag_ == VB`, no nominal subject, not `?`-final, no wh-word |
| Passive-voice prohibition | any token with `dep_ ∈ {nsubjpass, auxpass, agent}` |
| Hedging / modal prohibition | `tag_ == MD` |
| Punctuation and capitalisation conventions | token classification |
| Reading-level ceilings | Flesch-Kincaid etc., long-form only |

---

## 4. What Layer 2 can measure — the complete shipping set

**Roughly 30 features, each with its own length gate.** N_req values from `research/nreq_table.md`,
regenerable with `research/nreq.py`.

### 4a. Formality — the primary axis (654 words)

The **Categorical-Dynamic Index**, published verbatim in an open-access CC-BY paper (Pennebaker,
Chung, Frazee, Lavergne & Beaver 2014, *PLoS ONE* 9(12):e115844):

    CDI = 30 + article + preposition − personal pronoun − impersonal pronoun
              − auxiliary verb − conjunction − adverb − negation

Four independent lines of evidence converge on this being the right first axis: the formula is open;
it is **PC1 of LIWC's own norm matrix** (28.5% of variance, ordering fifteen registers exactly as
formality predicts); it reproduces LIWC's published `Analytic` at **r = 0.9979** across those
registers; and formal-versus-casual is one of the four Nielsen Norman Group tone dimensions.

It needs **654 words — cheaper than any of its eight inputs** (2,558–6,791 each), because the
multinomial cross terms subtract when weights have opposite signs. That is a real result, not an
approximation.

### 4b. Emphasis and orthography (336–1,241 words) — the only sub-600-word features

| Feature | N_req |
|---|---|
| `AllPunc` | **336** — the cheapest variable we have |
| `Exclam` | **427** |
| `OtherP` | 479 |
| `QMark` | 550 |
| `BigWords` + word-length distribution | 648 |
| `Period` | 862 |
| `Comma` | 1,123 |
| `Apostro` | 1,241 |

These matter disproportionately, and Grieve's evaluation says they are not merely cheap but *good*:
punctuation-mark profiles rank respectably alone (34% at 40 authors) and the **word + punctuation
profile ranks first of 34 techniques at 63%**.

### 4c. Person and address (786–4,474 words)

`shehe` 786, `i` 847, `you` 1,057, `we` 4,474. Reported as rates only — never relabelled as warmth,
status, communality or confidence.

The pronoun profile has the best marketing-outcome evidence of any feature bundle we ship (Packard,
Moore & McFerran 2018; Packard & Berger 2020; Cruz, Leonhardt & Pezzuti 2017) — **though Cruz's
measure is a binary presence/absence dummy on 24-word posts, so it supports direction, not
dose-response.**

### 4d. Function-word rates (2,558–7,564 words)

`auxverb` 2,558, `adverb` 2,611, `article` 3,210, `prep` 4,732, `negate` 4,702, `conj` 6,791.
Also tense focus: `focuspast` 1,877, `focuspresent` 2,108, `focusfuture` 7,564.

### 4e. Stance and structure — from the dependency parse, no length gate

Things **no dictionary can compute**, and what brand guidelines actually talk about:

| Feature | Rule | Reliability |
|---|---|---|
| `passive_rate` | `dep_ ∈ {nsubjpass, auxpass, agent}`, over finite-verb sentences only | **Robust** — caught canonical, *get*-, adjectival and reduced-relative passives |
| `modal_rate` | `tag_ == MD` | **Robust** |
| `imperative_rate` | ROOT `VB`, no subject, not `?`-final, no wh-word | Good after the `"Why wait?"` fix |
| `question_rate` | sentence ends `?` | Trivial |
| `verbless_rate` | no `VERB`/`AUX` — **and a denominator rule**: verbless headlines can be neither active nor passive | Robust |

Measured separation on purpose-built samples: 0% vs **100%** passive, 0% vs **80%** imperative,
0% vs **20%** modal.

### 4f. Lexicon and distribution measures

| Feature | Detail | Licence |
|---|---|---|
| **Language Style Matching** | `1 − |cat1−cat2|/(cat1+cat2+.0001)`, mean over Ireland & Pennebaker's 9 function-word categories — **all of which we already compute** | Formula published, free |
| **Concreteness** | **MRC (4,292 lemmas)**. Report a threshold proportion or the distribution, **never the mean** — bimodal by the authors' own analysis | MRC unverified; Brysbaert 40k **blocked**, r = .92 with MRC |
| **Valence** | LabMT long-form; **VADER** short copy (rule-based, deterministic) | CC BY 3.0 / MIT — clean |
| **MATTR** | window **50**; MTLD ≥100 tokens; **never raw TTR** | Permissive |
| **Readability** | 7 indices, long-form only | Free |
| Word- and sentence-length **distributions** | binned, alongside the means | Free |

**Why distributions, not just means:** Grieve's Table 9 ranks average word length 7% and average
sentence length 6% — the *worst* features of 34 — while their binned profiles reach 18% and 12%.

---

## 5. How it works — the four mechanics that matter

Everything else is plumbing. These four are where the measurement is won or lost.

**1. Ingestion is part of the instrument.** Marketing copy has no reliable terminal punctuation.
A four-line CTA stack reads as 2 sentences to the parser instead of 4; a five-block hero section as
**1 instead of 5** — a 27× words-per-sentence error, and WPS feeds the formality index. Fixed by a
custom spaCy component that forces sentence boundaries at HTML block offsets, verified 4/4 in
`prototype/block_segmentation.py`. Block structure and terminal punctuation must **compose**.

**2. Tokenization is a measurement choice, not a detail.** It moves `BigWords` by **13.97 percentage
points** on real brand copy — two to five between-register standard deviations, far more than any real
brand difference. So the tokenizer, model version and HTML rules are frozen, hashed and recorded in
every profile; two profiles under different instrument versions are **not comparable**, and the
comparison code refuses rather than silently proceeding.

**3. Uncertainty is a type, not a footnote.** Every metric returns `Estimate | Insufficient`. Below a
variable's gate the return value *is not a number*, so no rendering layer can display one. Errors
propagate properly: the CDI's uncertainty is **multinomial**, not binomial, calibrated by
**K = 1.26** — measured from LIWC's own Yelp corpus (1,000 reviews fixed at exactly 100 words, which
holds length constant).

**4. Baselines dominate the signal.** Register choice moves the typical variable by a median of
**2.82 z** with the text held constant. Two tiers: LIWC's **openly published** norm table (117
variables × 16 registers) as interpretable anchors — "your product pages read more formally than New
York Times articles" — and a reference corpus we build ourselves, because **no LIWC corpus is
marketing copy.**

---

## 6. How we know it works — the validation protocol

Now taken from **Humphreys & Wang (2018)**, *JCR*, the field's own methodology paper, rather than
invented by us.

| Study | Gate |
|---|---|
| **Null test** (run first) | Two random halves of one corpus must show **zero** differences under a declared FDR correction. A tool that finds differences between a corpus and itself is a noise generator. |
| **Stance-category acceptance** | **Krippendorff's α ≥ 0.70 per category and averaged**, or **hit rate ≥ 80% with false-hit rate < 10%**. Weber's saturation: code 10 entries at a time until 10 more yield nothing new. Sample 10–20% of the corpus. |
| **Convergent validity** | Against Pavlick & Tetreault's human formality ratings, **genre-matched**: ≥0.60 of their Table 6 classifier figure (0.70 Answers / 0.66 Blogs / 0.75 Email / **0.48 News**). |
| **Discriminant** | Same-industry pairs **plus a cross-genre holdout** — fit on product pages, test on release notes. Style transfers across topics; topic vocabulary does not. |
| **Predictive** | 20% hold-out, beating a no-information baseline, consistent across iterations. |
| **Inter-rater** | **α ≥ 0.80** for anything used as ground truth. |

**Realistic ceiling, stated up front:** dictionary measures correlate ~.15–.20 with self-reports by
LIWC's own manual, and the Personal Values Dictionary — built on 525 million words with expert raters
— reports r = .1–.4. A result in that band is a **success**, not a disappointment.

---

## 7. What it cannot do

| Cannot | Why |
|---|---|
| Score a tagline, button or subject line distributionally | 0 of 111 metrics clear threshold below 336 words |
| Report `Analytic`, `Clout`, `Authentic`, `Tone` | Vendor-declared non-transparent; three have no published formula |
| Any honesty, trust or authenticity score | `Authentic` is tautological on prepared copy and derives from a deception classifier at r ≈ 0.22 |
| Any status, power or leadership score | `Clout` ranks movie dialogue (77.7) **above** Congressional speeches (55.1) on LIWC's own norms |
| Funny ↔ serious, respectful ↔ irreverent | No public human-rated corpus. Two of four NN/g dimensions are unavailable |
| Brand personality (Aaker) | A perception scale, not a linguistic one |
| Topic categories (`health`, `money`, `work`) | Measure what a brand *sells*, not how it speaks — `food` runs 6.07× in restaurant reviews |
| Arousal, figurative language | **Checked the papers: both are 100% hand-coded.** Not automatable as executed |
| Neural emotion classification | **Measured r = +0.982 with our CDI** — redundant, same magnitude that killed the F-score. And GoEmotions is Reddit-trained: it returns `neutral` for 3 of 4 brand samples, a construct mismatch |
| Embedding "distance from brand centroid" | **Measured: embeddings cluster by TOPIC (0.368) over STYLE (0.232)** on a 2×2 topic×style design. It would score a competitor writing about the same products as on-brand. Reintroduces the confound we exclude topic categories to avoid |
| A transformer formality score | `s-nlp/roberta-base-formality-ranker` is **`cc-by-nc-sa-4.0`** — non-commercial and ShareAlike. Licence-blocked before accuracy is even discussed |
| Non-English | MT normalises exactly the function-word style being measured |
| Compare with published LIWC numbers | **LIWC is not self-consistent** — its API splits on hyphens and apostrophes, its desktop app does not |
| Gate on a distributional score | Even above the gate, single-asset intervals are too wide |

---

## 8. The two honest costs

**1. Weaker concurrent validity, by the field's own standard.** Humphreys & Wang: "if a standard
dictionary exists, researchers should use it if at all possible… researchers should run and compare
the new dictionary to any existing dictionary." We do the opposite and **cannot** run their
comparison — the LIWC EULA and Receptiviti's terms both bar it. Mitigated (their advice is conditioned
on "if at all possible"; they carve out socially specific registers; we substitute openly licensed
comparators and publish our lists) but not eliminated.

**2. The premise is untested on long-form copy.** Xu et al. (ICWSM) is the only study that measured
whether brand copy predicts perceived brand personality: **R² ≈ 0.10, the weakest of three signals**,
on 14-word tweets. Whether long-form does better is unknown, and an exhaustive search found no second
study. **R² ≈ 0.10 is not zero**, so this is a ceiling warning rather than a refutation — but it is why
the tool is framed as measuring *describable style*, not predicting perception.

---

## 9. Where to start

1. **Test the premise.** Rate N brands' long-form copy, correlate against perception ratings. Cheap,
   decisive, and it gates everything.
2. **Build Layer 1.** Ships value immediately, needs no statistics, works at every length.
3. **Phase 1b: measure MRC out-of-vocabulary rate** on real brand copy. Decides concreteness without
   anyone's permission.
4. **Formality plus stance features** — already prototyped and working
   (`prototype/formality_probe.py`).
5. **Then the null test**, before any comparison feature ships.

**Kill criteria:** the premise fails (ρ < 0.30); formality misses its genre-matched bar; the null test
finds differences between a corpus and itself; or real same-category competitors are indistinguishable
even at 25,000 words each.

---

## 10. The honest positioning

Not "a brand voice tool." **Explainable, auditable, version-stable style measurement with confidence
intervals and refusals**, sold where auditability is *required* — regulated copy in finance, pharma
and insurance, where an approval decision must be justified to a compliance officer and "the model
said so" is not acceptable.

That is narrower than the obvious pitch, and it is what this architecture is actually good at.
