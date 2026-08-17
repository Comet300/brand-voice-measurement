# Metadiscourse and Stance — candidate additions to the brand voice instrument

Research date: 2026-08-05. Every licence below was checked by fetching the licence text or the
publisher's licence metadata, not assumed. Every correlation and N_req number below was **computed
by me** on real text (probe scripts: `/tmp/stance_redundancy.py`, `/tmp/stance_redundancy2.py`,
`/tmp/stance_nreq.py`) — none is quoted from a source. Statements taken from sources are marked
STATES; my own reasoning is marked INFERENCE.

---

## 0. Executive summary

The headline result is a licence finding, not a theory finding.

**Hyland's own item lists are not redistributable** (book, Bloomsbury/Continuum; no open appendix
found). That would normally kill the whole family — a taxonomy without an available list is not
implementable, exactly as the brief anticipated. But a **CC BY 4.0 figshare deposit attached to a
PLOS ONE paper (Shen & Tao 2021) republishes a 449-item Hyland-derived stance list**, categorised
into hedges / boosters / attitude markers / self-mentions with sub-categories. That is a clean,
attributable, redistributable route to the substance of Hyland's interactional model.

Second finding: **`pybiber` (MIT) ships Biber's (1988) lexical stance word lists in source** —
downtoners, amplifiers, emphatics, hedges, modal classes, private/public/suasive verbs — plus a
full multi-dimensional-analysis implementation.

Third finding, and the one that disqualifies the most obvious proposal: **self-mention rate
correlates r = 0.985 with the i/we pronoun rate we already ship**. That is the F-score/CDI
situation again (r = 0.984). Self-mention must be rejected on the project's own precedent.

---

## 1. Hyland's metadiscourse model — the taxonomy

### Primary sources (DOIs verified via Crossref)

| Source | DOI | Note |
|---|---|---|
| Hyland & Tse 2004, "Metadiscourse in Academic Writing: A Reappraisal", *Applied Linguistics* 25(2) | `10.1093/applin/25.2.156` | verified via Crossref |
| Hyland 2005, "Stance and engagement: a model of interaction in academic discourse", *Discourse Studies* 7(2) | `10.1177/1461445605050365` | verified |
| Hyland 2005, *Metadiscourse: Exploring Interaction in Writing* (book) | chapters under `10.5040/9781350063617.*` | Bloomsbury; paywalled |
| Hyland 2017, "Metadiscourse: What is it and where is it going?", *J. Pragmatics* | `10.1016/j.pragma.2017.03.007` | OA green; ScienceDirect returned 403 to me |
| Hyland & Jiang 2016, "Change of Attitude? A Diachronic Study of Stance" | `10.1177/0741088316650399` | green OA manuscript at UEA eprints |
| Hyland 1998, "Boosting, hedging and the negotiation of academic knowledge", *Text* | `10.1515/text.1.1998.18.3.349` | verified |

### The taxonomy (as reproduced by Shen & Tao 2021, which STATES it adopts Hyland 2005)

**Interactional** (writer's stance toward claim and reader):
- **HEDGES** — withhold full commitment (*might, possible, could, approximately*)
- **BOOSTERS** — assert certainty (*clearly, demonstrate, obvious*)
- **ATTITUDE MARKERS** — affective assessment (attitude verbs, sentence adverbs, adjectives)
- **SELF-MENTIONS** — first-person pronouns/possessives, plus nouns like *the author*
- **ENGAGEMENT MARKERS** — reader pronouns, directives, questions, shared knowledge, asides

**Interactive** (guide the reader through the text): transitions, frame markers, endophoric
markers, evidentials, code glosses.

INFERENCE: for brand copy the *interactive* half is largely inapplicable. Endophoric markers ("see
Figure 3") and frame markers ("in this section") presuppose a long structured document. Brand copy
is short and unsectioned. I did not pursue the interactive categories further, except transitions,
which overlap our shipped `conj` rate.

### Sub-category structure and item counts

Recovered directly from the CC BY workbook (my extraction, `/tmp/hyland_stance.json`):

| Macro-category | Items | Sub-categories (counts as I parsed them) |
|---|---|---|
| Hedges | 155 | modal verbs 13, epistemic lexical verbs 65, adv/adj/nouns 31, approximators 18+16, other phrases 10 |
| Boosters | 216 | modal verbs 3, epistemic lexical verbs 44, adv/adj of certainty 156, attributors 7, other phrases 5 |
| Attitude markers | 66 | deontic verbs 4, attitudinal adverbs 26, attitude adjectives 31, cognitive verbs 5 |
| Self-mentions | 15 | first-person pronouns 8, nouns/phrases 7 |

Total 452 as I bucket them; the paper STATES 450 items (154 hedges, 215 boosters, 66 attitude
markers, 15 self-mentions). The small discrepancy is my header/item parsing, not a data problem.

Cross-category duplicates I measured: *essentially* (hedge+booster), *expected* (hedge+attitude),
*must / remarkable / remarkably* (booster+attitude). INFERENCE: these must be resolved by a
documented precedence rule or the categories will not sum sensibly.

---

## 2. THE WORD LISTS — the crux, resolved

### Hyland's own lists: NOT redistributable

- The lists live in the 2005 Bloomsbury book and in journal appendices. Bloomsbury chapters are
  paywalled (`10.5040/9781350063617.*`).
- GitHub repository search for open Hyland metadiscourse word lists returned **zero** results
  across three query formulations.
- Hyland 2017 (J. Pragmatics) is green OA but ScienceDirect returned HTTP 403 to me, so I could
  **not** verify whether it contains an item appendix. Marked UNVERIFIED.
- VERDICT: do not plan on Hyland's published lists.

### Route A — Shen & Tao 2021 figshare deposit: CC BY 4.0, VERIFIED CLEAN

- Paper: Shen & Tao 2021, "Stance markers in English medical research articles and newspaper
  opinion articles: A comparative corpus-based study", *PLOS ONE* 16(3): e0247981.
  DOI `10.1371/journal.pone.0247981`.
- Article licence, from the article page: CC BY 4.0, "© 2021 Shen, Tao", permitting "unrestricted
  use, distribution, and reproduction in any medium" with attribution.
- Data deposit: figshare `10.6084/m9.figshare.13720711.v2`, titled "Research on stance expressions
  in different genres". **Licence field returned by the figshare API: `{"value": 1, "name": "CC BY
  4.0", "url": "https://creativecommons.org/licenses/by/4.0/"}`.** This is the authoritative
  machine-readable licence, and I checked it rather than inferring from the article.
- File: `lists of stance markers.xlsx` (35 KB). I downloaded it and extracted 449 items with their
  macro- and sub-category assignments plus per-register frequencies.
- The paper STATES the list was compiled from **Hyland, Biber, Holmes and Peacock**, and that
  matches were "manually verified" with inter-rater Cohen's kappa "over 0.8".

CAVEAT I must flag honestly: the *items themselves* are ordinary English words, and a list of words
is thin on originality, but the *categorised compilation* is the authors' work and is what carries
the CC BY. Attribution to Shen & Tao 2021 (and onward citation of Hyland 2005) is required. I did
**not** find any statement that Hyland or Bloomsbury licensed the underlying list to these authors;
CC BY here is the compilers' grant over their own compilation. UNKNOWN whether Bloomsbury would
regard the derived compilation as infringing. INFERENCE: risk is low but non-zero — worth a note to
LegalPrecedent rather than a silent adoption.

### Route B — `pybiber`: MIT, VERIFIED CLEAN

- `pybiber` 0.3.1, PyPI. LICENSE file in repo reads "MIT License / Copyright (c) 2025 David Brown".
  PyPI classifier "License :: OSI Approved :: MIT License". (The PyPI `license` metadata field
  awkwardly concatenates MIT text with Apache-2.0 boilerplate — the repo LICENSE file is
  unambiguously MIT, and that governs.)
- Summary: "Extract Biber features from a document parsed and annotated by spaCy." Depends on
  spaCy ≥3.7 and polars ≥1.17.
- Ships `pybiber/biber_dict.py` with 31 pattern-based feature definitions **including the lexical
  stance classes**, transcribed verbatim by me:
  - `f_46_downtoners` (13): almost, barely, hardly, merely, mildly, nearly, only, partially,
    partly, practically, scarcely, slightly, somewhat
  - `f_47_hedges` (6): maybe, at about, something like, more or less, sort of, kind of
  - `f_48_amplifiers` (18): absolutely, altogether, completely, definitely, drastically,
    enormously, entirely, extremely, fully, greatly, highly, intensely, perfectly, strongly,
    thoroughly, totally, utterly, very
  - `f_49_emphatics` (13): just, really, most, more, a lot, for sure, such a, real+ADJ, so+ADJ,
    do/does/doing/did + VERB
  - `f_52_modal_possibility` (5) can/ca/may/might/could; `f_53_modal_necessity` (3)
    ought/should/must; `f_54_modal_predictive` (7) will/would/shall/'d/'ll/wo/sha
  - `f_55_verb_public` (213), `f_56_verb_private` (282), `f_57_verb_suasive` (144),
    `f_58_verb_seem` (8)
  - `f_50_discourse_particles` (4), `f_59_contractions`, `f_66/67` negation
- Feature descriptions on the docs site are terse but match Biber's conventional definitions
  (e.g. private verbs "assume, believe, doubt, know"). The docs page cites **no source** for the
  word lists; the package README/source likewise carries no per-list attribution beyond the
  overall Biber (1988) framing. Biber 1988 itself is `10.1017/cbo9780511621024` (CUP, paywalled).
  INFERENCE: the lists are Biber's, redistributed under MIT by the package author. Same
  compilation-provenance caveat as Route A.

### Route C — ConvoKit: MIT, VERIFIED CLEAN, but note the provenance chain

- ConvoKit LICENSE: MIT, "Copyright (C) 2017-2024 The ConvoKit Developers."
- `convokit/politeness_collections/politeness_api/` reimplements Danescu-Niculescu-Mizil et al.
  2013 (ACL P13-1025). That **paper** is CC BY-NC-SA 3.0 (ACL pre-2016), which is NC and therefore
  blocked for us as a *text* — but the ConvoKit *code* is MIT.
- That module contains `hedges = [...]`, a **99-item list**, which the 2013 paper explicitly
  describes as "the hedge list created by Hyland (2005)". So a Hyland-derived hedge list is
  already circulating under MIT. I extracted it in full.
- It also depends on the Liu et al. opinion lexicon (`liu-positive-words.txt` 2,006 items,
  `liu-negative-words.txt` 4,783 items) whose own licence I did **not** verify — UNKNOWN, treat as
  blocked until checked.
- **`politeness_local`** (Fu et al. 2020, EMNLP, DOI `10.18653/v1/2020.emnlp-main.416`) is the
  better sub-module for us: it is purely marker/lexicon driven, ships its own JSON lexicons, and
  **does not import the Liu lexicon at all** (I grepped: no hits). 18 markers incl. Hedges (56
  items), Indicative, Subjunctive, For.Me, For.You, Reassurance, By.The.Way, Actually, Apology,
  Filler, Gratitude, Greeting, Swearing, Please, Please.Start, Conj.Start, Affirmation.

---

## 3. Published validation, reliability, discriminating power

### Shen & Tao 2021 (STATES; CC BY so quotable)

Rates per 1,000 words, newspaper opinion columns (OC, 189,270 tokens) vs medical research articles
(RA, 187,043 tokens):

| Category | OC | RA | χ² | p |
|---|---|---|---|---|
| Hedges | 20.25 | 13.53 | 255.56 | <0.0001 |
| Boosters | 17.28 | 9.9 | 408.76 | <0.0001 |
| Attitude markers | 6.34 | 2.2 | 376.59 | <0.0001 |
| Self-mentions | 12.54 | 8.0 | 187.59 | <0.0001 |

All four discriminate the two registers at p<0.0001, direction OC > RA. Sub-categories that did
**not** discriminate: epistemic possibility adv/adj/nouns (χ²=1.963, p=0.16), attributors
(χ²=0.810, p=0.37), attitude adjectives (χ²=0.180, p=0.67). Inter-rater Cohen's kappa "over 0.8"
for manual verification of matches.

INFERENCE and a caution: this is a *two-register* contrast on academic vs journalistic prose, not
brand copy. χ² on ~190k-token corpora will reach p<0.0001 for trivially small effects, so the
p-values are near-meaningless as evidence of practical discriminating power. The *effect sizes*
(hedges 20.25 vs 13.53 = 1.5×; attitude markers 6.34 vs 2.2 = 2.9×) are the informative part.

### Danescu-Niculescu-Mizil et al. 2013 (STATES)

- Politeness strategy table (Table 3) gives per-strategy mean human politeness score and top-quartile
  membership. Verified verbatim from the PDF: Gratitude 0.87\*\*\* / 78%, Deference 0.78\*\*\* / 70%,
  Greeting 0.43\*\*\* / 45%, Positive lexicon 0.12\*\*\*, Negative lexicon −0.13\*\*\*,
  Hedges 0.14\*\*\*, Factuality −0.38\*\*\*.
- Reliability: they did **not** report kappa or Krippendorff's alpha (I grepped for both). They
  report "mean pairwise correlation" per batch of 13 documents annotated by the same 5 users, and
  show it differs from randomised scores at p<0.0001 (Wilcoxon signed rank). Agreement is much
  higher in the top and bottom quartiles than the middle — they say middle-quartile scores are
  "less reliable".
- Classifier "achieves close to human performance". Exact accuracy figures not extracted — mark
  UNVERIFIED (I confirmed the claim's wording, not the number).
- Markers are extracted by "regular expression matching on the dependency parse" — i.e.
  deterministic and spaCy-compatible. Good for us.

### Read & Carroll 2010 — the honest answer on Appraisal

- "Annotating expressions of Appraisal in English", *Language Resources and Evaluation*,
  DOI `10.1007/s10579-010-9135-7`. Earlier version: `10.3115/1642059.1642074` (2007).
- The abstract STATES the work "presents a methodology for annotating Appraisal", "discusses an
  inter-annotator agreement study", and "considers instances of systematic disagreement that
  indicate areas in which Appraisal may be refined or clarified", concluding: "**Although the
  annotation task is difficult**, there are many instances where the annotators agree; these are
  used to create a gold-standard corpus."
- I could not retrieve the actual kappa values (Springer PDF redirects to an auth endpoint).
  Marked UNVERIFIED.

---

## 4. Biber's stance work, and is it distinguishable from Hyland's?

Sources verified: Biber 2006 "Stance in spoken and written university registers", *JEAP*,
`10.1016/j.jeap.2006.05.001`; Biber 2006 *University Language* `10.1075/scl.23` with ch.5 "The
expression of stance in university registers" `10.1075/scl.23.05cha`; Biber & Finegan 1989 "Styles
of stance in English: Lexical and grammatical marking of evidentiality and affect", *Text*,
`10.1515/text.1.1989.9.1.93`; Biber & Finegan 1988 "Adverbial stance types in English", *Discourse
Processes*, `10.1080/01638538809544689`; Conrad & Biber 2000 "Adverbial Marking of Stance in Speech
and Writing" `10.1093/oso/9780198238546.003.0004`.

**How they differ (INFERENCE, from comparing the operationalisations):**

- Biber operationalises stance **grammatically as well as lexically**: stance adverbials, plus
  *that*-clause and *to*-clause complements controlled by verb/adjective/noun classes
  ("it is possible that…", "we believe that…"). The controlling-frame apparatus is structural and
  needs a parse.
- Hyland operationalises stance **lexically by rhetorical function**, and adds ENGAGEMENT, which
  Biber does not have as a category.
- The two are therefore **not** redundant in principle: Biber's *that*-clause frames are
  syntactic and have no Hyland counterpart; Hyland's engagement has no Biber counterpart.
- Empirically (my measurement, §5): Biber's lexical classes correlate weakly with the
  Hyland-derived categories (|r| ≤ 0.29), so the two lists genuinely capture different items.
- Shen & Tao 2021 STATES it "primarily adopts the stance framework by Hyland" and cites Biber only
  for the concept and corpus design — i.e. practitioners treat them as alternatives, not the same
  thing.

`pybiber` implements the *that*-clause features already: `f_21_that_verb_comp`,
`f_22_that_adj_comp`, `f_29_that_subj`, `f_30_that_obj`, `f_60_that_deletion`.

---

## 5. Appraisal Theory — honest verdict: NOT usable

Martin & White, *The Language of Evaluation* (ATTITUDE / ENGAGEMENT / GRADUATION).

Evidence that it is a manual coding framework:
- Read & Carroll 2010 built a **hand-annotated gold-standard corpus** and reported the annotation
  task as "difficult" with systematic disagreements traced to under-specification in the theory
  itself (STATES).
- Taboada et al. 2016, "Evaluative Language Beyond Bags of Words", *Computational Linguistics*
  42(4), `10.1162/coli_a_00278` — I could not fetch (MIT Press 403). UNVERIFIED.
- The 2024 LAW workshop paper "Using ChatGPT for Annotation of Attitude within the Appraisal
  Theory" (`10.18653/v1/2024.law-1.11`) is itself evidence that the automation route people are
  now taking is **an LLM** — which our constraint 6 forbids in the scoring path.

**VERDICT: REJECT.** Appraisal has no closed-class item list, its distinctions (e.g. affect vs
judgement vs appreciation) are context-dependent in ways a lexicon cannot resolve, published
attempts rely on trained human coders, and the current automation path is LLM-based. It cannot be
made deterministic. Its *vocabulary* is useful for naming things in a report; its coding scheme is
not shippable.

---

## 6. Engagement markers — what would they add beyond our shipped three?

We ship second-person rate, imperative rate, question rate. Hyland's five engagement devices are
reader pronouns, directives, questions, appeals to shared knowledge, personal asides. So three of
five are already covered. I measured the other two.

My measurements on 177 chunks of 400 words:

| Candidate | r vs `you` | r vs imperative | r vs question | mean % | zero-rate |
|---|---|---|---|---|---|
| shared-knowledge appeals | −0.004 | 0.004 | −0.015 | 0.039 | **86.4%** |
| personal asides (parenthetical/dash) | −0.093 | 0.050 | −0.046 | 1.089 | 13.6% |

- **Shared knowledge is statistically independent** of all three shipped features (|r| < 0.02) —
  but it fires in only 13.6% of 400-word chunks. At that base rate it is a zero-inflated variable
  and not usable as a per-text rate. It could only work aggregated at ~25k words.
- **Personal asides are independent AND densely observed** (mean 1.09%, only 13.6% zeros). This is
  the one genuinely new engagement measure worth shipping.
- Note my aside operationalisation is *punctuation-structural* (parenthetical spans and em-dash
  interruptions of ≥10 chars), which is why it is independent of the pronoun/mood features. It is
  NOT the same as our shipped raw parenthesis/dash *rate*: it requires a bounded span of
  substantive length, so it counts interruptive commentary rather than punctuation marks.
  INFERENCE: must still be checked against our shipped `Parenth`/`Dash` rates before shipping —
  I did not have those to hand. Flagged as the one open redundancy check.

**Directives deserve a refinement.** Hyland's directives are broader than bare imperatives: they
include obligation modals + reader ("you must", "you should", "it is necessary to", "note that",
"consider"). Our `imperative rate` catches only the bare-VB-no-nsubj pattern. INFERENCE: an
"obligation directed at reader" feature (deontic modal whose subject is 2nd person, or an
obligation-noun frame) is computable from the dependency parse and is not the same variable.

---

## 7. Hedging and boosting beyond `tag_ == MD`

We currently detect only `tag_ == MD`. This is the largest single gap I found.

**How much is new?** I measured the modal overlap of the 449-item CC BY list:

| Category | items | items that are modals | non-modal share |
|---|---|---|---|
| Hedges | 155 | 11 | **93%** |
| Boosters | 216 | 3 | **99%** |
| Attitude | 66 | 3 | 95% |

So `tag_ == MD` sees at most 7% of the hedge inventory. The device families it misses:

**Hedging beyond modals** — all computable from spaCy + closed lists:
1. **Approximators**: *approximately, roughly, around, about, some, several, a number of*
   (18+16 items in the CC BY list). Needs a POS/dep guard: *about* is a preposition in "a book
   about design" but an approximator in "about twenty pounds" — the project's own
   `stance_lexicon.py` already flags this exact ambiguity.
2. **Epistemic adverbs/adjectives/nouns**: *perhaps, possibly, probably, likely, apparently,
   presumably, plausible, uncertain, unclear, doubtful* (31 items).
3. **Evidential/epistemic lexical verbs**: *seem, appear, suggest, indicate, tend to, assume,
   estimate, postulate, infer, suspect* (65 items) — the single largest sub-category. Requires a
   VERB POS constraint (*doubt* the noun vs *doubt* the verb).
4. **Hedging phrases**: *in general, in most cases, to my knowledge, on the whole, sort of,
   kind of, more or less* — multiword, need n-gram matching with longest-match-first.

**Boosting beyond modals**:
5. **Adverbs/adjectives of certainty**: *clearly, obviously, evidently, undoubtedly, certainly,
   definitely, demonstrably* — 156 items, the largest single sub-list.
6. **Factive/demonstrative verbs**: *demonstrate, establish, prove, show, find* (44 items).
7. **Amplifiers/emphatics** (Biber, MIT): *absolutely, completely, extremely, totally, utterly,
   very* (18) and *just, really, a lot, for sure, so+ADJ, do+VERB* (13).
8. **Downtoners** (Biber, MIT): *barely, hardly, merely, slightly, somewhat, partially* (13).

All eight are closed-class lists matchable on lemma + POS from spaCy. **No licensed lexicon is
required.** Two licence-clean sources (CC BY 4.0 workbook; MIT pybiber) cover all of them.

---

## 8. Measured redundancy against what we already ship

The decisive table. 177 chunks × 400 words from the project's own PDF-extracted corpora. CDI
computed with the project's 8-term unit-weighted form.

| Candidate | r vs CDI | r vs modal(MD) | r vs mean sent len | verdict |
|---|---|---|---|---|
| Hedge rate | −0.436 | 0.586 | 0.135 | independent enough |
| Booster rate | −0.317 | 0.301 | 0.224 | independent |
| Attitude marker rate | −0.198 | 0.454 | −0.037 | independent |
| **Self-mention rate** | −0.259 | 0.144 | 0.151 | **see below** |
| Certainty contrast (boost−hedge) | 0.217 | −0.370 | 0.011 | best of the family |
| Downtoner (Biber) | — | — | — | r 0.13 vs hedge |
| Amplifier (Biber) | — | — | — | r 0.27 vs booster |
| Emphatic (Biber) | — | — | — | r 0.29 vs hedge |

**Self-mention is disqualified.** Directly against our shipped i/we pronoun rate:
**r = 0.985** (means 1.226 vs 1.150). This is the Heylighen-Dewaele F-score situation (r = 0.984
with CDI) and must be rejected on the same precedent. Hyland's self-mention adds only 7 noun
phrases ("the author", "the researchers") on top of 8 pronouns we already count.

**Inter-stance independence** (are these four one dimension or several?):
hedge–booster 0.251, hedge–attitude 0.181, hedge–self 0.124, booster–attitude 0.157,
booster–self 0.376, attitude–self 0.031. All well below 0.8 — INFERENCE: hedges, boosters and
attitude markers are three *distinct* dimensions, not one "stance" factor. This is the strongest
argument for adding them under constraint 3.

Notably **none** of them correlates strongly with CDI (max |r| = 0.44). Stance is not formality.
That is the key defensive result: it survives the test that killed the F-score.

---

## 9. Minimum text length

Applying the project's own criterion, `N_req = K² p(1−p) / (signal/300)²` with K = 1.26.

Using between-register signal from Shen & Tao (two registers, so I used |diff|/2 as a conservative
stand-in for a spread; also showing the |diff| variant). **This construction is mine, not the
paper's.**

| Feature | base % | signal % | N_req (diff/2) | N_req (diff) |
|---|---|---|---|---|
| Hedge | 1.689 | 0.336 | 20,982 | 5,245 |
| Booster | 1.359 | 0.369 | 14,077 | 3,519 |
| Attitude | 0.427 | 0.207 | 14,177 | 3,544 |
| Self-mention | 1.027 | 0.227 | 28,212 | 7,053 |

Using the within-corpus sd I measured on 400-word chunks (a lower bound on cross-register signal,
so these are optimistic):

| Feature | base % | sd % | N_req |
|---|---|---|---|
| **Certainty contrast (boost−hedge)** | 0.476 | 1.021 | **649** |
| Attitude | 0.319 | 0.493 | 1,869 |
| Hedge | 1.495 | 0.973 | 2,223 |
| Booster | 1.019 | 0.639 | 3,529 |
| Amplifier (Biber) | 0.159 | 0.220 | 4,686 |
| Downtoner (Biber) | 0.144 | 0.200 | 5,136 |
| Emphatic (Biber) | 0.430 | 0.310 | 6,366 |

The **certainty contrast is dramatically the cheapest at ~649 words** — the same phenomenon the
project already documented for the CDI (654 words, cheaper than its own inputs), because the
difference of two correlated rates has cross-terms that subtract.

Direct split-half reliability of hedge rate (my measurement, 60 resamples per size,
Spearman-Brown corrected):

| words | r halves | Spearman-Brown |
|---|---|---|
| 100 | 0.343 | 0.511 |
| 200 | 0.473 | 0.642 |
| 336 | 0.355 | 0.524 |
| 500 | 0.586 | 0.739 |
| 1000 | 0.534 | 0.696 |
| 2000 | 0.536 | 0.698 |

INFERENCE: reliability plateaus around 0.70 by ~500 words and does **not** keep climbing. It never
reaches the 0.8 usually wanted for a reported measure. Practical read: hedge rate is reportable per
*brand corpus* (≥5,000 words), reportable with caution at 500–1,000, and must not be reported for
a single short asset. The non-monotonicity at 336 is resampling noise across heterogeneous
documents, not a real dip.

Zero-rates at 400 words: hedge 4.5%, booster 4.0%, self-mention 14.1%, **attitude 44.6%**. Attitude
markers are nearly half zero at 400 words — genuinely sparse, aggregate-only.

---

## 10. Better math — what pybiber offers for combining and reporting

`pybiber`'s `BiberAnalyzer` (MIT) is a complete multi-dimensional analysis implementation, and it is
relevant to the project's constraint-3 problem (effective dimensionality ~6.75). Source-verified
functions: `_ml_factor_loadings_from_corr` (maximum-likelihood factor extraction via BFGS with
bounded ψ), `_varimax`, `_promax_r`, `_principal_loadings`, `_get_eigenvalues`, `_sort_loadings`,
`_svd_flip` (deterministic sign convention — important for our determinism constraint),
`_anova_one_way`, `_betai`/`_f_sf` (F-distribution tail without scipy), `mda()`, `mda_biber()`,
`mdaviz_screeplot`, `mdaviz_groupmeans`, `pcaviz_contrib`.

INFERENCE — why this matters beyond the features: Biber's MDA is the canonical, pre-existing answer
to "I have ~40 correlated linguistic rates and want a small number of interpretable dimensions".
It is a *defensible published method* for exactly the reduction the project needs, with a
deterministic implementation available under MIT. `_svd_flip` matters because unconstrained
eigen-decompositions have arbitrary sign, which would break a frozen instrument's
version-to-version comparability.

Caveats: MDA requires a corpus of documents (factor analysis on one text is meaningless), so this
is a *build-time / cross-brand* tool, not a per-asset scorer. Adds a `polars` dependency.

---

## 11. Rejected candidates and why

- **Self-mention rate** — r = 0.985 with shipped i/we pronoun rate. Fatal, same precedent as
  F-score.
- **Appraisal Theory (ATTITUDE/GRADUATION/ENGAGEMENT)** — manual coding framework; no closed-class
  list; current automation is LLM-based (forbidden by constraint 6).
- **Hyland's published item lists** — not redistributable; no open version found.
- **ConvoKit `politeness_api` full strategy set** — depends on the Liu opinion lexicon whose
  licence I did not verify (UNKNOWN), and duplicates our VADER/LabMT valence. Use
  `politeness_local` instead, which has no Liu dependency.
- **Interactive metadiscourse (frame/endophoric markers)** — presuppose long sectioned documents;
  inapplicable to brand copy. Transitions overlap our shipped `conj` rate.
- **Shared-knowledge appeals as a per-text rate** — 86.4% zeros at 400 words. Independent but
  unusable except in aggregate.
- **Biber's `f_47_hedges` alone** — only 6 items, all spoken-register ("sort of", "kind of").
  Near-zero in written brand copy. Use the CC BY hedge list instead.
- **A single composite "stance" score** — my inter-correlations (≤0.38) show hedges, boosters and
  attitude are distinct dimensions. Collapsing them destroys information.

---

## 12. Open / unverified items

1. Hyland 2017 (`10.1016/j.pragma.2017.03.007`) — green OA, but ScienceDirect 403'd me. Whether it
   contains a redistributable item appendix is UNVERIFIED.
2. Taboada et al. 2016 (`10.1162/coli_a_00278`) — MIT Press 403. Its verdict on automating
   Appraisal is UNVERIFIED (though the 2024 LLM-annotation paper is strong indirect evidence).
3. Read & Carroll 2010 exact kappa values — Springer auth redirect. UNVERIFIED.
4. Danescu et al. 2013 classifier accuracy number — confirmed as "close to human performance" in
   wording; the numeric value is UNVERIFIED.
5. Liu et al. opinion lexicon licence — UNKNOWN. Avoid.
6. Whether Bloomsbury would regard the Shen & Tao compilation as a derivative of Hyland's list —
   UNKNOWN. Legal question, not a research question. Recommend routing to LegalPrecedent.
7. Personal-aside rate vs our shipped parenthesis/dash punctuation rates — I did not have the
   shipped values to correlate against. This is the one outstanding redundancy check.
8. All my correlations come from academic/technical PDF prose (the only corpus available locally),
   **not brand copy**. Brand copy has different base rates. The r values should be re-measured on
   real brand text before shipping. Directionally I expect stance–CDI independence to hold, but
   this is INFERENCE.

---

## 13. Artefacts produced

All under `research/_stance_artifacts/`:

- `hyland_stance.json` — 449-item categorised stance lexicon extracted from the CC BY 4.0
  figshare workbook. Attribution required: Shen & Tao 2021, PLOS ONE, CC BY 4.0.
- `stance_markers.xlsx` — the source workbook as downloaded from figshare.
- `stance_redundancy.py` — CDI/modal/sentence-length redundancy + split-half reliability.
- `stance_redundancy2.py` — self-mention, engagement, and Biber-vs-Hyland probes.
- `stance_nreq.py` — N_req under the project's own criterion.

Licence double-verified 2026-08-05 from two independent machine-readable sources:
figshare API returns `CC BY 4.0 | https://creativecommons.org/licenses/by/4.0/`; Crossref returns
`http://creativecommons.org/licenses/by/4.0/`, version-of-record, start 2021-03-08.
