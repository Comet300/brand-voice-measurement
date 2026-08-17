# Is the Tool Doable Without the LIWC Dictionaries? — Measured

The question assumes the dictionary is the valuable part. Measured against LIWC's own published
data, it is not — at least not for brand voice. This note quantifies the gap before asking whether
it can be filled.

Reproducible: `research/dictionary_gap.py` (run from `norms/`), `prototype/stance_lexicon.py`.

## 1. Partitioning the 117 variables

Which published LIWC-22 variables can be computed with **no curated word list at all** — only
spaCy part-of-speech tags, punctuation, and structural counts?

| Group | Count | What it covers |
|---|---|---|
| **No dictionary needed** | **34** | closed-class POS rates (articles, prepositions, all pronoun classes, auxiliaries, conjunctions, adverbs, verbs, adjectives, quantifiers, determiners, numbers), 7 punctuation variables, `WC`, `WPS`, `BigWords`, `Linguistic`, and the three tense-focus variables from spaCy morphology |
| Requires curated word lists | 83 | everything else |

So a third of the instrument is free. The interesting part is *which* third.

## 2. The free third carries nearly double the signal

Using register η² — the share of a variable's variance explained by which of the fifteen published
registers a text came from, computed exactly from the published means, SDs and n = 1,000. It is the
best available proxy for "carries real, generalisable stylistic signal".

| Group | n | Median η² | Mean η² |
|---|---|---|---|
| **No dictionary** | 34 | **0.411** | 0.377 |
| Requires dictionary | 83 | 0.220 | 0.238 |

**The variables you can compute for free carry roughly twice the register signal of the ones you
would have to buy or build.** And of the twenty highest-signal variables in the entire instrument,
**thirteen need no dictionary**: `WC` (0.636), `BigWords` (0.632), `you` (0.588), `i` (0.563),
`Comma` (0.554), `pronoun` (0.554), `shehe` (0.526), `verb` (0.509), `Linguistic` (0.508),
`auxverb` (0.501), `adverb` (0.500), `ppron` (0.499), `Apostro` (0.485).

This is not a coincidence. It is the same fact that stylometry has relied on for decades and that
[00d](00d-effective-dimensionality.md) recovered independently as PC1: **function words and
orthography are where style lives.** Content words are where *topic* lives.

## 3. Decomposing the 83 — most of the "gap" is not a gap

| Sub-group | Count | Median η² | Is it a loss? |
|---|---|---|---|
| **Topic categories** (`health`, `food`, `money`, `politic`, `work`, `family`, `space`, `motion`, …) | 32 | 0.164 | **No — already refused by design.** These measure what a brand *sells*, not how it speaks. `food` runs 6.07× its grand mean in restaurant reviews. Shipping them would invite exactly the topic/style confound the design rejects. |
| **Spoken-language markers** (`assent`, `nonflu`, `filler`, `netspeak`, `Conversation`, `swear`) | 6 | 0.428 | **Largely no.** High signal, but they discriminate *speech from writing*. Brand copy is written; these will sit near zero across every brand and channel. |
| **Summary variables** (`Analytic`, `Clout`, `Authentic`, `Tone`, `Dic`) | 5 | — | **Mostly no.** `Analytic` is reconstructible ([00e](00e-analytic-reconstruction.md)). `Clout` and `Authentic` are refused on validity grounds, not availability. |
| **Affect and cognition** (`tone_pos`, `emotion`, `polite`, `certitude`, `tentat`, `insight`, `differ`, `prosocial`, `power`, `achieve`, …) | **40** | **0.174** | **Yes — this is the real gap.** |

So the honest framing is not "can we distill 12,000 dictionary entries". It is:

> **Can we build ~40 affect and cognition categories whose median register signal is 0.174?**

That is a far smaller and more tractable problem — and the low median signal means the payoff is
modest even if solved perfectly.

## 4. Empirical test: ~80 hand-authored POS-aware entries

I built five stance categories a brand voice tool actually needs — certainty, hedging,
politeness, positive evaluation, urgency — with **82 entries total**, each carrying an optional
part-of-speech constraint. Code: `prototype/stance_lexicon.py`.

Result on four brand voices (percentage of words):

| Sample | certainty | hedging | politeness | positive eval | urgency |
|---|---|---|---|---|---|
| DTC urgency/promo | 0.00 | 0.00 | 0.00 | 7.69 | **23.08** |
| enterprise hedged | 0.00 | **21.74** | 0.00 | 0.00 | 0.00 |
| confident technical | **18.18** | 0.00 | 0.00 | 0.00 | 0.00 |
| warm service | 0.00 | 0.00 | **13.79** | 0.00 | 0.00 |

A perfect diagonal. Each voice fires on exactly the category it was written to exhibit, and on no
other. The hits are the right words: `always/Every/guaranteed/completely` for certainty,
`may/could/generally/typically/suggest` for hedging, `Thank/Please/appreciate/sorry` for
politeness.

**And the POS constraint fixes the Empath failure.** Re-running the three cases where Empath
produced `beach`/`sailing`/`ocean`, `weather`, and `deception`:

| Copy | Empath | This lexicon |
|---|---|---|
| "teams **ship** world-class experiences" | `beach`, `sailing`, `ocean`, `vehicle` | **nothing fires** |
| "**Scale** your business with secure **cloud** infrastructure" | `business`, `weather` | **nothing fires** |
| "We believe **great design** should be accessible" | `art`, `divine`, `deception` | `positive_evaluation: great` |

The third is correct rather than spurious — "great" *is* positive evaluation.

**Why this works and Empath does not:** `("guarantee", "VERB")` cannot fire on the noun. Empath is
a flat string lookup over embedding-expanded seeds with no part-of-speech or word-sense
disambiguation, so business verbs with vivid concrete senses (ship, launch, drive, scale, deliver,
convert, funnel, channel) systematically misfire. Marketing English is unusually dense in exactly
those, and POS-awareness is a capability spaCy provides that a flat dictionary structurally cannot.

### But POS-awareness is necessary, not sufficient — measured

I stress-tested the claim on eight adversarial pairs where the *same string* carries a stance sense
and a concrete/business sense. Result: **POS tags separate 5 of 8.**

| Word | Stance sense | Other sense | Separable? |
|---|---|---|---|
| `guarantee` | "We **guarantee** delivery" — VERB | "Read the **guarantee**" — NOUN | **yes** |
| `limited` | "**Limited** stock" — ADJ | "Acme **Limited**" — PROPN | **yes** |
| `fast` | "Ships **fast**" — ADV | "broke his **fast**" — NOUN | **yes** |
| `only` | "**Only** we offer this" — ADV | "The **only** child" — ADJ | **yes** |
| `about` | "**about** twenty pounds" — ADV | "a book **about** design" — ADP | **yes** |
| `last` | "your **last** chance" — ADJ | "trainers **last** for years" — ADJ | **no** |
| `ensure` | "We **ensure** orders ship" — VERB | "**Ensure** is confused with insure" — VERB | **no** |
| `appear` | "Results **appear** to vary" — VERB | "They **appear** on stage" — VERB | **no** |

So it cleanly kills the **Empath failure class** — noun/verb confusion, which is where `ship`,
`cloud` and `scale` live — but it does not resolve same-POS polysemy. Those cases need dependency
context (`appear` + `xcomp` marks the hedging sense), or exclusion.

**The design rule this implies:** admit an entry only if it is POS-separable or monosemous in
commercial register, and **drop ambiguous high-frequency words rather than accept silent false
positives.** For a measurement instrument, a smaller precise lexicon beats a larger noisy one —
recall costs you statistical power, but precision errors corrupt the measurement itself. Each
admitted entry should carry its POS constraint and, where needed, a dependency condition.

## 4b. Could the published exemplars seed an induction? The expansion ratio says no

LIWC's Table 2 publishes exactly **four exemplar words per category** plus the total entry count.
That is the only dictionary content in the public record, so it is the only legitimate seed for any
induction method. Quantifying what that leaves:

Across the 34 affect and cognition categories: **10,049 total entries, 136 published (4 × 34) —
1.4%.** Induction would have to generate **9,913 entries from 136 seeds, a ~72× expansion.**

Nobody validates a 72× lexical expansion into a measurement instrument. That is exactly the regime
where Empath's embedding expansion picked up the nautical sense of "ship".

But the ratio is wildly uneven, and that is the useful part:

| Category | Entries | % published | Tractable by hand? |
|---|---|---|---|
| `memory` | 26 | 15.4% | yes |
| `allnone` | 35 | 11.4% | yes |
| `fulfill` | 49 | 8.2% | yes |
| `need` | 55 | 7.3% | yes |
| `want` | 56 | 7.1% | yes |
| `reward` | 62 | 6.5% | yes |
| `certitude` | 131 | 3.1% | plausibly |
| `polite` | 142 | 2.8% | plausibly |
| `tentat` | 230 | 1.7% | plausibly |
| … | | | |
| `power` | 856 | 0.5% | no |
| `emotion` | 1,030 | 0.4% | no |
| `tone_pos` | 1,020 | 0.4% | no |
| `tone_neg` | 1,530 | 0.3% | no |

**The small categories are exactly the stance dimensions a brand voice tool wants**
(`certitude`, `tentat`, `allnone`, `need`, `want`, `reward`, `polite` — all under ~250 entries and
hand-authorable, which is what §4 demonstrated). **The intractable ones are the broad sentiment
categories** (`tone_pos`, `tone_neg`, `emotion`, `emo_neg`, `power` — thousands of entries each).

And for those broad sentiment categories there is no need to induce anything: **openly licensed
sentiment lexicons already exist** and are far better validated than anything we would induce. The
right move is to use one and name it, not to approximate LIWC's.

So the distillation question resolves into a clean split:
- **Stance/certainty/politeness categories** → hand-author, POS-constrained, validate each. Small
  enough that this is a week of work per category, not a research programme.
- **Broad sentiment** → adopt an existing open lexicon, cite it, do not pretend it is LIWC's.
- **Topic categories** → refuse (already the design position).
- **Nothing** → attempt a 72× embedding expansion from four seeds.

## 5. What this establishes, and what it does not

**Establishes:** the tool is doable without the LIWC dictionary, and the dictionary-free portion is
the higher-signal portion. The genuine gap is ~40 low-signal affect/cognition categories, and a
small hand-authored POS-aware lexicon covers the *useful* part of it with roughly 80 entries per
five categories rather than 12,000 across a hundred.

**Does not establish:**

- **These are exemplars I wrote, tested on samples I wrote to be different.** Circular by
  construction. It demonstrates the mechanism responds, not that it measures brand voice.
- **No human validation.** Nobody has confirmed the categories match perceived stance. The
  protocol in `BRAND_VOICE_METRICS.md` §6 applies in full — nothing here ships as a measurement
  until convergent validity is tested and can fail.
- **Coverage is not breadth.** Eighty entries will miss many true positives. Recall is untested and
  will be much worse than precision, which is the right trade for a measurement instrument but
  needs to be measured, not assumed.
- **Hand-authoring does not scale to 40 categories.** Five took an afternoon. Forty would need
  either induction methods or a decision to ship fewer categories. **Shipping fewer is probably
  correct** given the 0.174 median signal.
- **Nothing here is LIWC-comparable**, by design. Different categories, different names, different
  scale.

## 5b. The independent legal and methods research agrees, and adds three things

A parallel research pass on distillation legality and induction methods
([10-lexicon-distillation.md](10-lexicon-distillation.md), ~1,300 lines) reached the same
conclusion from a different direction. Three findings it added that change the recommendation:

**1. Score-based distillation is closed; independent induction is not.** Receptiviti's terms
prohibit "extracting and/or reusing heuristics, thresholds or other operational learnings from
outputs (including Scores)", bar a "Derivative Scoring System", and reach even indirect use during
evaluation — so under that contract we could not even *validate against* LIWC. But independent
induction is a different question. I verified the Feist quotes myself against the full opinion at
Cornell: compilation copyright "is thin", and "a subsequent compiler remains free to use the facts
contained in another's publication to aid in preparing a competing work, so long as the competing
work does not feature the same selection and arrangement." Facts about English are not ownable.

**2. Do not buy a LIWC licence — acquisition makes the legal position worse.** This is
counter-intuitive and worth stating plainly. As non-licensees, the exposure is a weak
copyright/database question about an artifact we never touched. As licensees it becomes a strong
*contract* prohibition we affirmatively accepted. Related: clean-room reasoning answers copyright
claims, not breach of contract, so it does not help here — what protects the project is never being
a party. (Three questions genuinely need counsel, including the sleeper: whether the terms of any
LLM used to help author a lexicon permit shipping the result. That would recreate the exact
vendor-output-restriction problem we are escaping.)

**3. Small seed sets can beat full dictionaries — the strongest methodological finding.** Garten et
al. (2018, *Behavior Research Methods*, open access) represent a dictionary as the mean embedding of
its words. On movie-review sentiment, a **4-word seed set per pole** scored F1 **0.763** against the
**full LIWC positive/negative dictionaries' 0.658** — 8 words outperforming ~3,000. Their Study 3
sampled 5.1 million dictionary pairs across sizes 2–900 and found performance "rises quickly to
dictionaries of 30 words, subsequently falling towards the performance of the full dictionaries."
Corroborating: the Gamache et al. (2015) regulatory-focus dictionary, in production use in
management research, is **52 words total**.

Caveats that matter: measured on sentiment in movie reviews, a register that is not ours; their
Study 2 on moral foundations in tweets gave much weaker F1 (0.41–0.50) and there the full dictionary
won; and the method produces a *similarity score*, not a percentage-of-words rate, so it is not a
drop-in replacement for a LIWC-style feature vector.

**Best published agreement anyone has achieved with LIWC: r = 0.906** (Empath crowd-filtered, Fast
et al. CHI 2016, Table 3) — but averaged over only 12–13 of ~100 categories, on registers that are
not ours, as a rate-correlation rather than membership agreement, and by a tool that already failed
on brand copy here ([00f](00f-empath-fails-on-brand-copy.md)).

**And the number that reframes the target:** LIWC's own manual (p.14) reports correlations between
its categories and self-reports of ".05 to .40, averaging around ~.15 to ~.20". Chasing LIWC
fidelity optimises for reproducing a weak signal. This is the strongest argument for validating
against human judgment of *brand voice* instead of against LIWC.

## 6. Recommendation

Build the ~35 dictionary-free variables plus the reconstructed formality index first — that is the
high-signal, zero-licence-risk, already-prototyped core. Then add **stance categories one at a
time, each gated on passing its own human-validation study**, in descending order of expected
usefulness: hedging/certainty (directly named in brand guidelines), politeness, positive
evaluation, urgency.

**Target ~30 entries per category, not hundreds.** Garten et al.'s size-sweep found performance
peaks around 30 words and *declines* toward the full dictionary's level beyond that, and their
4-word seed sets beat 3,000-word dictionaries outright. My own 82-entry / 5-category test is already
in the right regime. This makes the whole thing an afternoon per category rather than a research
programme — and it means "we have fewer entries than LIWC" is not a weakness to apologise for.

**Do not acquire a LIWC licence.** It converts a weak copyright question into an accepted contract
prohibition, and it is not needed: the norms are published, the formality formula is open, and the
categories we want are ones we author ourselves.

**Validate against human judgment of brand voice, never against LIWC.** Two reasons now, not one:
the Receptiviti terms would forbid even using LIWC as an evaluation comparator, and LIWC's own
criterion validity (~.15–.20 against self-reports, by its own manual) means agreement with LIWC is
not evidence of measuring anything real.

Do not attempt to reproduce LIWC's category list. Its structure was designed for inferring
individual psychology from spontaneous self-referential writing, and two thirds of it is either
topic measurement or speech markers. A brand voice instrument wants a different, much shorter
list — and it can build that list itself.

The distillation question, in other words, mostly dissolves: **there is far less worth distilling
than the 12,000-entry figure suggests.**
