# Biber Multidimensional Analysis (MDA) — expansion research

Research date: 2026-08-05. Notes file for `_expand-biber.md` task.
Everything below is tagged **STATED** (source says it), **VERIFIED** (I checked/ran it),
**INFERRED** (my reasoning), or **UNKNOWN** (could not verify).

Local artefacts saved to `research/_biber_src/`:
- `biber_loadings.csv` — Biber's 7-factor promax loading matrix, 66 features (from pybiber, MIT)
- `MAT_calc_dimensions.pl` — MAT's dimension formulas + 67-feature normative means/SDs (GPL-3.0)

---

## 0. HEADLINE — the one thing that matters

**Dimension 1 ("Involved vs Informational Production") is redundant with our CDI.**
**Dimension 2 ("Narrative vs Non-Narrative") is not, and it is the single best addition available.**

VERIFIED, by me, on the LIWC 117-var x 16-register norm matrix (`research/liwc22_norms.csv`),
n = 15 registers:

| Biber dimension proxy | Pearson r with our CDI | verdict |
|---|---|---|
| **D1** (present + pronouns + negation + adverbs + auxverb − prep − article − BigWords) | **−0.9811** | **REDUNDANT — disqualifying** |
| **D2** (past tense + 3rd-person pronouns) | **+0.0722** | **INDEPENDENT** |
| D4 (persuasion; weak proxy, LIWC lacks the inputs) | −0.6765 | borderline / unresolved |
| D5 (abstract; weak proxy) | +0.6437 | borderline / unresolved |

D1's |r| = 0.98 with the CDI is the **same failure mode that killed the Heylighen-Dewaele F-score**
(r = 0.984, rejected). This is not a coincidence: D1's positive pole is private verbs, contractions,
present tense, 2nd/1st person pronouns, analytic negation, demonstrative pronouns; its negative pole
is nouns, word length, prepositions, TTR, attributive adjectives. The CDI is
`30 + article + prep − ppron − ipron − auxverb − conj − adverb − negate`. **These are the same
variables with the same signs.** INFERRED: D1 and the CDI are two published parameterisations of one
underlying axis, which is why PC1 of the LIWC norm matrix (28.5% variance) already recovers it.

Also VERIFIED: D2 is essentially two variables.
- D2proxy vs `focuspast` alone: r = 0.9280
- D2proxy vs `shehe` alone: r = 0.9199
- `focuspast` vs CDI: r = 0.0920 — orthogonal to formality
- `shehe` vs CDI: r = 0.0435 — orthogonal to formality

INFERRED CONSEQUENCE: **we already ship both inputs to D2** (`focuspast` 1,877 words; `shehe`
786 words). The addition is not a new feature — it is *a published, factor-analytically justified
reason to combine two features we already have into one interpretable reported axis*, plus the
normative anchor to place a brand on it. That is cheap and defensible.

---

## 1. THE FEATURE SET — Biber's 67 features

STATED (pybiber docs): "67 lexicogrammatical and functional features" from Biber (1988).
VERIFIED: I extracted the complete canonical name list from pybiber 0.3.1's source
(`parse_functions.py`), and the complete normative means/SDs from MAT's `calc_dimensions.pl`.
Both are reproduced below. The MAT codes are Biber's own abbreviations.

Column key for computability:
- **spaCy** = computable from POS/tag/morph/dependency alone
- **spaCy+list** = needs a small **closed-class** word list (all of which are published in the
  GPL/MIT source I read — no licensed lexicon)
- **derived** = arithmetic on tokens

### A. Tense and aspect
| # | Feature | MAT | mean | SD | computable |
|---|---|---|---|---|---|
| 1 | past tense | VBD | 4.01 | 3.04 | spaCy (`tag_=VBD`) |
| 2 | perfect aspect | PEAS | 0.86 | 0.52 | spaCy (have + VBN) |
| 3 | present tense | VPRT | 7.77 | 3.43 | spaCy (`VBP/VBZ`) |

### B. Place and time adverbials
| 4 | place adverbials | PLACE | 0.31 | 0.34 | spaCy+list (closed) |
| 5 | time adverbials | TIME | 0.52 | 0.35 | spaCy+list (closed) |

### C. Pronouns and pro-verbs
| 6 | 1st person pronouns | FPP1 | 2.72 | 2.61 | spaCy+list |
| 7 | 2nd person pronouns | SPP2 | 0.99 | 1.38 | spaCy+list |
| 8 | 3rd person pronouns | TPP3 | 2.99 | 2.25 | spaCy+list |
| 9 | pronoun *it* | PIT | 1.03 | 0.71 | spaCy+list |
| 10 | demonstrative pronouns | DEMP | 0.46 | 0.48 | spaCy (dep-disambiguated) |
| 11 | indefinite pronouns | INPR | 0.14 | 0.20 | spaCy+list |
| 12 | pro-verb *do* | PROD | 0.30 | 0.35 | spaCy (dep) |

### D. Questions
| 13 | direct wh-questions | WHQU | 0.02 | 0.06 | spaCy (wh + `?`) |

### E. Nominal forms
| 14 | nominalizations | NOMZ | 1.99 | 1.44 | spaCy+suffix regex (`-tion/-ment/-ness/-ity`) + 57-item stoplist |
| 15 | gerunds | GER | 0.70 | 0.38 | spaCy+suffix + 57-item stoplist |
| 16 | other nouns | NN | 18.05 | 3.56 | spaCy |

### F. Passives
| 17 | agentless passives | PASS | 0.96 | 0.66 | spaCy (`nsubjpass/auxpass`) — **we already ship this** |
| 18 | *by*-passives | BYPA | 0.08 | 0.13 | spaCy (`agent`) — **we already ship this** |

### G. Stative forms
| 19 | *be* as main verb | BEMA | 2.83 | 0.95 | spaCy |
| 20 | existential *there* | EX | 0.22 | 0.18 | spaCy (`tag_=EX`) |

### H. Subordination — complementation
| 21 | *that* verb complements | THVC | 0.33 | 0.29 | spaCy+verb lists |
| 22 | *that* adjective complements | THAC | 0.03 | 0.06 | spaCy |
| 23 | wh-clauses | WHCL | 0.06 | 0.10 | spaCy |
| 24 | infinitives | TO | 1.49 | 0.56 | spaCy (`xcomp`/`TO`) |

### I. Participial forms
| 25 | present participial clauses | PRESP | 0.10 | 0.17 | spaCy |
| 26 | past participial clauses | PASTP | 0.01 | 0.04 | spaCy |
| 27 | past participial WHIZ deletion | WZPAST | 0.25 | 0.31 | spaCy (reduced relative) |
| 28 | present participial WHIZ deletion | WZPRES | 0.16 | 0.18 | spaCy |

### J. Relatives
| 29 | *that* relatives, subject position | TSUB | 0.04 | 0.08 | spaCy |
| 30 | *that* relatives, object position | TOBJ | 0.08 | 0.11 | spaCy |
| 31 | wh-relatives, subject position | WHSUB | 0.21 | 0.20 | spaCy |
| 32 | wh-relatives, object position | WHOBJ | 0.14 | 0.17 | spaCy |
| 33 | pied piping | PIRE | 0.07 | 0.11 | spaCy (prep + wh) |
| 34 | sentence relatives | SERE | 0.01 | 0.04 | spaCy |

### K. Adverbial subordination
| 35 | causative (*because*) | CAUS | 0.11 | 0.17 | spaCy+list (closed) |
| 36 | concessive (*although/though*) | CONC | 0.05 | 0.08 | spaCy+list (closed) |
| 37 | conditional (*if/unless*) | COND | 0.25 | 0.22 | spaCy+list (closed) |
| 38 | other adverbial subordinators | OSUB | 0.10 | 0.11 | spaCy+list (closed) |

### L. Prepositions, adjectives, adverbs
| 39 | total prepositional phrases | PIN | 11.05 | 2.54 | spaCy — **we ship `prep`** |
| 40 | attributive adjectives | JJ | 6.07 | 1.88 | spaCy (`amod`) |
| 41 | predicative adjectives | PRED | 0.47 | 0.26 | spaCy (`acomp`) |
| 42 | total adverbs | RB | 6.56 | 1.76 | spaCy — **we ship `adverb`** |

### M. Lexical specificity — derived
| 43 | type-token ratio | TTR | 51.10 | 5.20 | derived; **Biber = first 400 words**, MAT enforces 400 |
| 44 | mean word length | AWL | 4.50 | 0.40 | derived — **we ship word-length distributions** |

### N. Lexical classes (all closed lists, all published in the source I read)
| 45 | conjuncts | CONJ | 0.12 | 0.16 | spaCy+list (12 items in pybiber `linking_matchlist`) |
| 46 | downtoners | DWNT | 0.20 | 0.16 | list — **13 items, verbatim from MAT**: almost, barely, hardly, merely, mildly, nearly, only, partially, partly, practically, scarcely, slightly, somewhat |
| 47 | hedges | HDG | 0.06 | 0.13 | list + multiword (maybe, at about, something like, more or less, sort of, kind of) |
| 48 | amplifiers | AMP | 0.27 | 0.26 | list — **16 items, verbatim from MAT**: absolutely, altogether, completely, enormously, entirely, extremely, fully, greatly, highly, intensely, perfectly, strongly, thoroughly, totally, utterly, very |
| 49 | emphatics | EMPH | 0.63 | 0.42 | list + patterns (just, really, most, more; real/so + ADJ; for sure, a lot, such a) |
| 50 | discourse particles | DPAR | 0.12 | 0.23 | spaCy+list |
| 51 | demonstratives | DEMO | 0.99 | 0.42 | spaCy |

### O. Modals — we already ship the aggregate `modal_rate` (`tag_=MD`)
| 52 | possibility modals | POMD | 0.58 | 0.35 | spaCy+list (can, may, might, could) |
| 53 | necessity modals | NEMD | 0.21 | 0.21 | spaCy+list (ought, should, must) |
| 54 | predictive modals | PRMD | 0.56 | 0.42 | spaCy+list (will, would, shall) |

### P. Specialised verb classes — closed lists, VERIFIED verbatim in MAT/pybiber
| 55 | public verbs | PUBV | 0.77 | 0.54 | list (~44 lemmas: say, announce, claim, explain, report…) |
| 56 | private verbs | PRIV | 1.80 | 1.04 | list (~85 lemmas: think, know, believe, feel, find…) |
| 57 | suasive verbs | SUAV | 0.29 | 0.31 | list (~40 lemmas: ask, command, demand, propose, recommend, require, urge…) |
| 58 | *seem/appear* | SMP | 0.08 | 0.10 | list (2 lemmas) |

VERIFIED: pybiber's whole lexical dependency is `WORDLISTS` = 5 lists totalling
**4 + 12 + 156 + 57 + 57 items**. There is no licensed lexicon anywhere in the feature set.

### Q. Reduced / dispreferred forms
| 59 | contractions | CONT | 1.35 | 1.86 | tokenizer — **we already detect these (Layer 1)** |
| 60 | *that* deletion | THATD | 0.31 | 0.41 | spaCy+verb lists |
| 61 | stranded prepositions | STPR | 0.20 | 0.27 | spaCy |
| 62 | split infinitives | SPIN | 0.00 | 1e-5 | spaCy — **effectively zero in Biber's corpus; MAT excludes it** |
| 63 | split auxiliaries | SPAU | 0.55 | 0.25 | spaCy |

### R. Coordination
| 64 | phrasal coordination | PHC | 0.34 | 0.27 | spaCy (`conj` between same POS) |
| 65 | independent clause coordination | ANDC | 0.45 | 0.48 | spaCy |

### S. Negation
| 66 | synthetic negation | SYNE | 0.17 | 0.16 | spaCy+list (no, neither, nor) |
| 67 | analytic negation | XX0 | 0.85 | 0.61 | spaCy (`not/n't`) — **we ship `negate`** |

**IMPORTANT UNIT NOTE (VERIFIED).** MAT's normative means are **per 100 words** (NN = 18.05,
PIN = 11.05, VPRT = 7.77 are only interpretable per 100). pybiber normalises **per 1,000 tokens**.
These two are a factor of 10 apart and TTR/AWL are excluded from normalisation in both. **Mixing
MAT's norms with pybiber's counts without rescaling would corrupt every z-score.** This is a real
integration trap.

**Feature-set overlap with what we ship (INFERRED):** of the 67, we already compute or trivially
can — passives (17, 18), prepositions (39), adverbs (42), analytic negation (67), word length (44),
contractions (59), modals as an aggregate (52-54), 1st/2nd/3rd person pronouns (6-8), *it* (9),
present/past tense (1, 3), attributive/predicative adjectives (40, 41), nouns (16), TTR-family (43).
That is roughly **20 of 67 already in hand.** The genuinely new material is the
subordination/complementation/relative-clause block (21-38), the stance lexical classes (45-50) and
the specialised verb classes (55-58).

---

## 2. THE DIMENSIONS — the published factor solution

STATED / VERIFIED. `biber_loadings.csv` shipped inside pybiber 0.3.1 (MIT) is a **7-factor promax
loading matrix over 66 features**. Salient loadings at the conventional |L| >= 0.35 threshold,
printed by me from the file:

### Dimension 1 — "Involved versus Informational Production" (24 pos, 8 neg)
POSITIVE: private verbs +0.962, *that*-deletion +0.909, contractions +0.902, present tense +0.864,
2nd person pronouns +0.860, pro-verb *do* +0.821, analytic negation +0.778, demonstrative
pronouns +0.756, 1st person pronouns +0.744, emphatics +0.739, *be* as main verb +0.713,
pronoun *it* +0.706, discourse particles +0.663, *because* +0.661, indefinite pronouns +0.618,
hedges +0.582, amplifiers +0.563, sentence relatives +0.550, wh-questions +0.523, possibility
modals +0.501, clausal coordination +0.476, wh-clauses +0.467, stranded prepositions +0.426,
adverbs +0.416
NEGATIVE: other nouns −0.799, mean word length −0.575, prepositions −0.540, type-token −0.537,
attributive adjectives −0.474, place adverbials −0.417, agentless passives −0.388, past participial
WHIZ −0.382

### Dimension 2 — "Narrative versus Non-Narrative Concerns" (6 pos, 2 neg)
POSITIVE: past tense +0.895, 3rd person pronouns +0.727, perfect aspect +0.480, public
verbs +0.431, synthetic negation +0.402, present participial clauses +0.392
NEGATIVE: present tense −0.467, attributive adjectives −0.412

### Dimension 3 — "Situation-Dependent versus Elaborated Reference" (5 pos, 3 neg)
POSITIVE: wh-relatives object +0.627, pied piping +0.606, wh-relatives subject +0.453,
nominalizations +0.357, phrasal coordination +0.355
NEGATIVE: time adverbials −0.604, place adverbials −0.492, adverbs −0.458
(Biber's label for the positive pole is elaborated/explicit reference; the negative pole is
situation-dependent. **UNKNOWN**: exact wording of Biber's own label — I did not access the book.)

### Dimension 4 — "Overt Expression of Persuasion" (7 pos, 0 neg)
POSITIVE: infinitives +0.760, predictive modals +0.535, suasive verbs +0.486, conditional
*if* +0.466, necessity modals +0.458, split auxiliaries +0.437, possibility modals +0.367
NEGATIVE: none at threshold

### Dimension 5 — "Abstract versus Non-Abstract Information" (6 pos, 0 neg)
POSITIVE: conjuncts +0.481, agentless passives +0.430, past participial clauses +0.415,
*by*-passives +0.413, past participial WHIZ +0.395, other adverbial subordinators +0.388
NEGATIVE: none at threshold

### Dimension 6 — "On-Line Informational Elaboration" (4 pos, 0 neg)
POSITIVE: *that* verb complements +0.558, demonstratives +0.478, *that* relatives object +0.457,
*that* adjective complements +0.360
NEGATIVE: none at threshold

### Factor 7 — **no features load at |L| >= 0.35**
VERIFIED by me. This corroborates the standard account that Biber extracted 7 factors but
interpreted **6** dimensions. It also means anyone reporting a "Dimension 7" from this matrix at
the conventional threshold is reporting a vector of zeros.

**CROSS-VALIDATION — the strongest evidence in this whole file (VERIFIED by me).**
I reconciled two artefacts produced independently (Nini's GPL Perl vs Brown's MIT CSV):

Three explicit rules exactly reproduce **all six** of MAT's hard-coded dimension formulas from the
loading matrix, with zero discrepancies in all 12 positive/negative feature sets:
1. keep a feature only if |loading| >= **0.35**;
2. assign each feature to **exactly one** dimension — the one where |loading| is largest across
   factors 1-6 (this is what makes the sets disjoint);
3. drop features whose **Biber normative mean < 0.10 per 100 words** (the rare-feature cut).

Empirically the cut is tight: lowest-frequency *kept* feature = OSUB/PRESP at 0.10; highest
*excluded* = TOBJ/BYPA at 0.08. NOTE: MAT's own inline comment says "features with mean higher
than 1" — **that comment is wrong about its own code**; I tested it and it fails on 6/6 dimensions.
The real cut is 0.10. Worth knowing before trusting MAT's comments.

INFERRED: two independent implementations agreeing exactly under three simple rules is good evidence
the loading matrix in `biber_loadings.csv` faithfully reproduces Biber's published Appendix, even
though I could not open the 1988 book itself.

---

## 3. HOW DIMENSION SCORES ARE COMPUTED

**The task premise is wrong on one point, and it matters.** The brief said Biber "standardises
features then sums the loading-weighted z-scores." VERIFIED: the loadings are **NOT used as
weights**. They are used only to *select* which features enter, and with which sign. The summation
is **unit-weighted**.

VERIFIED from `mda.biber` 1.0.1 (CRAN, MIT + file LICENSE), `R/mda_functions.R`:
```r
m_z <- data.frame(scale(m_trim, center = TRUE, scale = TRUE))
fa1 <- stats::factanal(m_trim, factors = n_factors, rotation = "promax")
pos <- row.names(f_loadings)[f_loadings[, i] >=  threshold]
neg <- row.names(f_loadings)[f_loadings[, i] <= -threshold]
dim_score <- rowSums(m_z[pos]) - rowSums(m_z[neg])
```
Defaults: `cor_min = .20`, `threshold = .35`, rotation `promax`.
Its own docs STATE the two screening steps: drop variables with no |r| >= `cor_min` against any
other variable; then "factor scores are based only on variables whose loadings are greater
(in absolute value) than the `threshold`."

VERIFIED identically in pybiber's `biber_analyzer.mda_biber()`: z-score each feature
(`_safe_standardize`, ddof=1), then `pos_sum - neg_sum` over threshold-selected features.
Comment in source: "Thresholded sum/difference per Biber MDA convention."

VERIFIED identically in MAT `calc_dimensions.pl`: z-scores computed against **Biber's own published
means and SDs** (not the sample's), then unit-weighted sums, e.g. D2 verbatim:
```perl
$dimension{"2"} = VBD_z + TPP3_z + PEAS_z + PUBV_z + SYNE_z + PRESP_z;
```

**THE EXACT PROCEDURE (formula), reconciling all three implementations:**
```
For feature j in document d:
  rate[j,d] = count[j,d] / tokens[d] * 100        # per 100 words, to match Biber's norms
  z[j,d]    = (rate[j,d] - mu[j]) / sigma[j]      # mu, sigma from the norm table
Dimension_k(d) = SUM_{j in Pos_k} z[j,d]  -  SUM_{j in Neg_k} z[j,d]
```
where `Pos_k`/`Neg_k` come from the loading matrix at |L| >= 0.35 (one dimension per feature).
TTR and mean word length are **not** rate-normalised; TTR is over a fixed 400-token window.

**Two normalisation regimes — this is a genuine fork in the road, and a trap:**
- **MAT / "projection"**: z-score against **Biber's 1988 published mu and sigma**. Absolute,
  corpus-independent, comparable across studies, works on **one document**. This is what makes the
  "closest text type" claim possible.
- **mda.biber / pybiber `mda()`**: z-score against **your own sample's** mean and SD, and refit the
  factor analysis. Scores are then **relative to your corpus only** and are **not** comparable to
  Biber's published register means or to another brand scored in a different batch.

INFERRED, and important for us: only the **projection** regime (fixed published mu/sigma) is
compatible with our frozen-instrument determinism requirement. Sample-standardised scores change
when the corpus changes, which would silently break version-to-version comparability — exactly the
failure mode our instrument-hash discipline exists to prevent.

Also VERIFIED: MAT has an optional z-score clamp to +/-5, off by default:
`if ($zscore > 5) { $zscore = 5 } if ($zscore < -5) { $zscore = -5 }`. INFERRED: this exists
because short or unusual texts produce absurd z-scores — an independent hint that the method is
length-fragile.

**Are the loadings published in implementable form? YES.** `biber_loadings.csv`, 66 features x 7
factors, three decimal places, shipped inside an MIT-licensed package. Saved to
`research/_biber_src/biber_loadings.csv`.

### Biber's 8 text types (VERIFIED, from MAT, attributed to Biber 1989 doi:10.1515/ling.1989.27.1.3)
Nearest-centroid classification by Euclidean distance in D1-D5 space. Centroids as hard-coded:
| Text type | D1 | D2 | D3 | D4 | D5 |
|---|---|---|---|---|---|
| Intimate interpersonal interaction | 45 | −1 | −6 | 1 | −4 |
| Informational interaction | 30 | −1 | −4 | 1 | −3 |
| Scientific exposition | −15 | −2.5 | 4 | −2 | 9 |
| Learned exposition | −20 | −2 | 5 | −3 | 2 |
| Imaginative narrative | 5 | 7 | −4 | 1 | −2 |
| General narrative exposition | −10 | 2 | 0 | −1 | 0 |
| Situated reportage | 0 | −3 | −13 | −4.5 | −3 |
| Involved persuasion | 5 | −2 | 2 | 4 | −1 |

INFERRED: these are visibly **rounded to integers/halves** — they are read off Biber's published
plots, not exact centroids. Treat as coarse. Also note the distance is **unweighted Euclidean over
dimensions with wildly different variances** (D1 spans ~65 units, D2 ~10), so D1 dominates the
classification almost entirely. That is a real methodological weakness of the text-type feature, and
a reason not to ship it.

---

## 4. TEXT LENGTH

- **VERIFIED (Crossref)**: Biber (1990), "Methodological Issues Regarding Corpus-based Analyses of
  Linguistic Variation", *Literary and Linguistic Computing* 5(4):257-269,
  doi:10.1093/llc/5.4.257 — this is the primary text-length authority. Its abstract STATES it asks
  "how long texts should be in order to reliably represent the distribution of linguistic features"
  and compares LOB / London-Lund sub-samples against the full corpora, concluding "existing corpora
  are adequate for many analyses of linguistic variation."
- **UNKNOWN**: the specific numbers. The article is paywalled PDF-only; I could not verify the
  commonly-repeated "1,000 words" / "ten texts per category" figures. **Do not cite figures from
  this paper that we have not read.** The brief asked me to verify "1,000+ words" — I could not.
- **VERIFIED, indirect but hard**: Biber's TTR feature is defined over the **first 400 words**.
  MAT enforces this and *refuses* otherwise — `if ($tokens_for_ttr == 400) {...} else { zscore = 0 }`.
  So MAT silently sets TTR's z-score to 0 for any text under 400 tokens. INFERRED: **400 words is a
  hard floor below which MAT's D1 is systematically biased**, because TTR is a D1 *negative* feature
  and zeroing it inflates D1 toward "involved". This is a silent-corruption bug for short texts,
  not a refusal. MFTE's docs STATE the TTR window "should be less than the shortest text in the
  corpus."
- **UNKNOWN**: any published minimum-length guidance in pybiber, mda.biber or MFTE. I checked all
  three; none states one.
- **INFERRED realistic minimum for us**: Biber's rare features are the binding constraint, not his
  common ones. With normative means as low as 0.10 per 100 words (OSUB, PRESP), the expected count
  in 1,000 words is **1**. A dimension built from six such features is dominated by Poisson noise at
  any length we would plausibly have per asset. Our own measured floor of ~336 words for the
  *cheapest* feature we ship, plus a 400-token TTR floor, plus rare-feature Poisson noise, puts
  **honest per-document MDA scoring at 1,000+ words, and stable D3/D4/D5/D6 estimation far above
  that** — realistically only at corpus level (our 25,000-words-per-brand-per-channel budget).

---

## 5. SUBSEQUENT WORK — is there an MDA of ADVERTISING / MARKETING / PROMOTIONAL register?

**Answer: NO, not that I can find. This is a documented absence.** VERIFIED by search:
- OpenAlex `title.search` for MDA + register: 28 hits, none advertising/marketing/promotional.
- OpenAlex title+abstract for MDA + advertising/promotional/marketing: 1,577 hits, all off-target
  (the matches are medicine, poverty economics, EAP writing, world Englishes, TV/movies).
- Crossref bibliographic queries on advertising+register+Biber, promotional discourse dimensions,
  and Biber+promotional+web+corporate: no MDA of advertising in any of them.

**The two nearest register-matched things that DO exist:**
1. **Biber & Egbert (2018), *Register Variation Online*, Cambridge, doi:10.1017/9781316388228**
   (VERIFIED via Crossref; 228 citations). VERIFIED chapter list includes:
   - `.004` "Overall Patterns of Register Variation on the Searchable Web: A Multidimensional
     Analysis", pp. 44-72 — an MDA fitted **on web text**, i.e. a *re-derived* factor solution for
     the web rather than Biber 1988's.
   - `.006` **"Opinion, Advice, and Persuasion Registers", pp. 106-134** — the closest published
     register match to marketing copy that exists in this literature.
   - `.010` "Appendix A: Linguistic Features Included in the Multidimensional Analysis", pp. 217-218
   - `.012` "Appendix C: Descriptive Statistics for the Key Feature Analyses", pp. 221-242 — 22 pages
     of descriptive statistics. **This is very likely the single most valuable un-retrieved item in
     this whole research task**, because it is the register-matched normative anchor we have been
     unable to find anywhere else (`_gaps-brandtheory.md` G3 asks for exactly this).
   - **UNKNOWN**: the actual contents. Paywalled; I could not open it. Cambridge book, no OA copy.
2. **Ortolani (2024), "The Language of Fashion from a Multidimensional Perspective"**, in *Digital
   Humanities Looking at the World*, pp. 75-85, doi:10.1007/978-3-031-48941-9_6 (VERIFIED via
   Crossref). Nearest thing to a *commercial* register MDA. **UNKNOWN**: contents, corpus, whether
   it re-derives dimensions or projects onto Biber's. Not OA.

Other adjacent register MDAs found (all VERIFIED to exist via DOI, contents unread): pop lyrics
(doi:10.3366/cor.2021.0219), Pakistani/US blogs and columns (doi:10.1075/eww.00020.sha),
school EFL textbooks (doi:10.1075/rs.20009.lef), TV/off-screen registers
(doi:10.3366/cor.2017.0110), South Asian online Englishes (doi:10.1017/s1360674324000017).

INFERRED: the absence is itself a finding worth reporting. It means (a) nobody has published the
register anchor we want, and (b) if we projected a brand corpus onto Biber's dimensions we would be
comparing marketing copy against 1961 British/American speech and writing — a register gap large
enough that the "closest text type" label would be close to meaningless. Biber & Egbert's web
solution is the right anchor, and we do not have it.

---

## 6. TOOLING — licences all VERIFIED by fetching the actual LICENSE files

| Tool | Lang | Licence | VERIFIED how | Verdict for us |
|---|---|---|---|---|
| **MAT** (Nini) `andreanini/multidimensionalanalysistagger` v1.3.3 | Perl + Stanford Tagger (Java) | **GPL-3.0** | fetched `LICENSE`, 674 lines, verbatim FSF GPLv3 text | **BLOCKED for linking**. Windows-only, needs Java. Useful as a *reference implementation to read*, not to ship. |
| **MFTE** (Le Foll) `elenlefoll/MultiFeatureTaggerEnglish` v3.0 | Perl + Stanford Tagger | **GPL-3.0** | README STATES GPL-3.0; derived from MAT | **BLOCKED for linking.** 70+ features, does NOT compute dimensions. |
| **pybiber** (D. Brown) 0.3.1 | **Python, spaCy-native** | **MIT** | fetched repo `LICENSE`; MIT header + copyright "2025 David Brown" | **CLEANEST OPTION.** All 67 features, `mda_biber()` projection, ships the loading matrix. |
| **mda.biber** (Brown & Reinhart) 1.0.1 | R | **MIT + file LICENSE** | downloaded CRAN tarball; `LICENSE` = "YEAR: 2024 / COPYRIGHT HOLDER: David West Brown" | Clean. R, so not our stack; **valuable as the canonical spec of the scoring procedure**. |
| **pseudobibeR** 1.2 | R (quanteda, udpipe optional) | **MIT + file LICENSE** | CRAN page STATES it | Clean. R. Implements Biber (1985) features. |
| **BiberPlus** (Jurgens) 0.4.0 | Python, spaCy | **MIT** | fetched repo `LICENSE`, 21 lines, MIT, "2023 David Jurgens" | Clean alternative. |
| **Biberpy** | Python | **UNKNOWN** | named in Blombach et al.; I did not verify | do not use until checked |

**LICENCE HYGIENE FLAG (VERIFIED, worth recording).** pybiber's `LICENSE` file is **malformed**:
162 lines that begin with a correct MIT block and then contain **fragments of the Apache-2.0 text**
(3 occurrences of "Apache"), including Apache clauses 2-9 and the "How to apply the Apache License"
appendix. PyPI's metadata reproduces the same mixed blob. The `pyproject`-declared licence and the
README both say MIT, and the Apache fragments are boilerplate with no copyright holder attached, so
MIT is almost certainly the intent. **INFERRED: this is sloppiness, not dual-licensing** — but it is
exactly the kind of ambiguity that fails a legal review. If we depend on pybiber we should (a) pin
the version, (b) archive the LICENSE we relied on, and (c) file an upstream issue asking them to fix
it. I am not a lawyer; flag to LegalPrecedent.

Corroborating tool survey: **Blombach, Gracheva, Steinfels & Mahlberg (2026)**,
doi:10.21203/rs.3.rs-9163857/v1, CC BY 4.0 preprint (under review) — see §7.

---

## 7. CRITIQUE — known limitations of MDA

### 7.1 Tool-dependence — the strongest published critique, and it is recent
**Blombach, Gracheva, Steinfels & Mahlberg (2026)**, "'Just do register analysis', they said.
'It'll be easy', they said: Evaluating the impact of lexico-grammatical tagging systems on
multidimensional analysis", doi:10.21203/rs.3.rs-9163857/v1, **CC BY 4.0**.
STATED in the abstract (VERIFIED, retrieved):
- "the Biber Tagger — the most commonly used tool — **is not publicly available**"
- they compare **five** open systems (MAT, pseudobibeR, pybiber, BiberPlus, Biberpy) by replicating
  a 19th-century fiction dialogue-vs-narration study
- "All systems succeed in replicating previously observed register differences. However, **resulting
  dimension scores can still vary substantially**."
- "Feature-level analyses reveal that these differences are often driven by **a small number of
  inconsistently operationalised features**."
- "the choice of NLP pipeline or language model has merely a **small** effect"
- "We conclude that **MDA results are not fully tool-independent**"
- **UNKNOWN**: the actual magnitudes. Research Square returned HTTP 403 on the PDF; I have the
  abstract only. Getting this PDF is a high-value follow-up.

INFERRED: this maps *exactly* onto our own measured finding that tokenization moved `BigWords` by
13.97 points. Same disease, independently diagnosed in the register literature. It is also a direct
argument for our frozen-instrument discipline — and a warning that any Biber dimension we report is
only comparable to numbers produced by the same tagger version.

### 7.2 The feature operationalisations are visibly fragile
VERIFIED by reading MAT's tagger source. The features are matched by **surface regex over
POS-tagged strings with fixed +/-1..6 token windows**, e.g. *that*-deletion is detected by
`$word[$j-6] =~ public|private|suasive && $word[$j-5] =~ _PIN && ...`. Nominalizations are
**suffix matching** (`-tion|-ment|-ness|-ity`) plus a 57-word stoplist; gerunds are `ing_NN` plus a
character-length test (`\w{10,}`). INFERRED: this is brittle on marketing copy specifically —
verbless headlines, block-structured CTAs and title-case fragments break both the window
assumptions and the POS tagger. Our block-segmentation finding (a five-block hero section parsing
as 1 sentence instead of 5) means these windowed patterns would silently span unrelated copy blocks.

### 7.3 Rare features make most dimensions noise-dominated at realistic lengths
VERIFIED from the norm table: of the features in Biber's dimensions, D3, D5 and D6 are built almost
entirely from features with normative means **below 0.5 per 100 words** — TOBJ 0.08, WHOBJ 0.14,
PIRE 0.07, PASTP 0.01, BYPA 0.08, THAC 0.03, OSUB 0.10, CONJ 0.12. INFERRED: at 1,000 words the
expected count for several is **0 or 1**. D6's entire positive pole (THVC 0.33, DEMO 0.99,
TOBJ 0.08, THAC 0.03) has a combined expected count around 14 per 1,000 words spread over four
features. Dimensions 3-6 are corpus-level instruments, full stop.

### 7.4 Unit weighting discards information
INFERRED (this is my own criticism, not from a source): the procedure computes a factor solution and
then **throws the loadings away**, keeping only sign and a 0.35 cutoff. A feature loading 0.962
(private verbs) counts exactly as much as one loading 0.357 (nominalizations). Biber's own
justification for this is UNKNOWN to me — the usual argument is interpretability and robustness to
sampling error in the loadings, which is defensible, but it does mean dimension scores are not
optimal linear projections and the 0.35 threshold is arbitrary. mda.biber exposes it as a tunable
parameter with no guidance, which rather makes the point.

### 7.5 Transportability to new registers
STATED (mda.biber docs) that MDA is factor analysis with two ad-hoc screening steps. INFERRED: the
1988 solution was derived from LOB + London-Lund — **1960s-70s British/American speech and published
writing**. Marketing web copy is outside that space on every axis that matters (block structure,
verbless fragments, imperatives, no narrative). Biber & Egbert re-derived a *different* factor
solution for web registers rather than reusing 1988's, which is itself evidence from the framework's
own author that the 1988 dimensions do not transport to the web. INFERRED: projecting brand copy
onto 1988 dimensions is defensible only as a *descriptive placement against historical anchors*, not
as a claim about marketing register.

### 7.6 Text-type classification is dominated by D1
VERIFIED (my analysis, §3): unweighted Euclidean distance over dimensions whose scales differ by
~6x means D1 determines the assigned text type almost by itself. Do not ship the text-type label.

### 7.7 Circularity / factor-solution objections
**UNKNOWN.** I could not retrieve substantive published critiques of the factor solution itself
(number of factors, rotation choice, sample adequacy for 67 variables). Searches on
reliability/replication/stability of register factor solutions returned nothing on target. There is
a chapter "The Envelope of Variation in Multidimensional Register and Genre Analyses"
(Grieve-Smith 2007, doi:10.1163/9789401203845_003) that sounds directly relevant but which I did
not retrieve. Marked as a gap, not as an absence.

---

## 8. WHAT I RECOMMEND, AND WHAT I REJECT

### Ship now
**Biber Dimension 2 (Narrative vs Non-Narrative), computed from features we already have.**
`D2 = z(past_tense) + z(third_person_pronouns) + z(perfect_aspect) + z(public_verbs)
      + z(synthetic_negation) + z(present_participial) − z(present_tense) − z(attributive_adj)`
Minimum viable version from shipped features only: `z(focuspast) + z(shehe)`, which VERIFIED
correlates r = 0.93 / 0.92 with the fuller proxy and r ~= 0.07 with the CDI. Length gate is the max
of its inputs: **1,877 words** (`focuspast`). This is the honest win: an independent, published,
factor-analytically derived axis, orthogonal to formality, at zero new lexicon cost.

Marketing-relevance argument (INFERRED): brand copy that tells stories — founder narratives, case
studies, customer testimonials — is high-D2; spec sheets, product pages and CTAs are low-D2.
"Does this brand narrate or assert?" is a question brand teams actually ask, and it is one we
currently cannot answer at all.

### Ship after validation
**Dimension 4 (Overt Persuasion)** — the most register-appropriate dimension in the whole framework
for marketing copy, and the one whose features we mostly lack. It needs suasive verbs (~40 lemmas),
the three modal sub-classes, conditional *if*, infinitives, split auxiliaries. All closed lists,
all published in GPL/MIT source. **But** the lists come from GPL-3.0 MAT and MIT pybiber — the
*lists themselves* originate in Biber's 1988 book appendix, so their copyright status as data is
**UNKNOWN and must be settled** before we transcribe them. Also: our CDI-correlation test for D4 was
only −0.68 on a weak proxy because LIWC lacks the inputs; the real independence test cannot be run
until the features exist. Note our shipped `modal_rate` collapses exactly the possibility/necessity/
predictive distinction D4 needs, so this also refines something we already ship.

### Reject
- **Dimension 1.** r = −0.98 with our CDI. Disqualifying by the standard we already applied to the
  F-score. Reporting both would be reporting one number twice.
- **The 8 text types / "closest text type".** Rounded centroids, D1-dominated unweighted distance,
  and a 1961 register space that excludes marketing copy.
- **Adopting MAT or MFTE as a dependency.** GPL-3.0, VERIFIED.
- **Sample-standardised MDA (`mda()` / `mda_loadings()`).** Refits the factor solution on our data,
  so scores are not stable across corpus versions — incompatible with a frozen instrument.
- **Dimensions 3, 5, 6 at document level.** Rare-feature Poisson noise; corpus-level at best.

### Better math worth stealing from this literature
1. **The projection pattern**: fixed published mu/sigma, unit-weighted signed sums of z-scores. It is
   deterministic, auditable, needs no refitting, and works on one document — everything our
   instrument requires. Our CDI is already this shape; MDA generalises it to a family of axes.
2. **Report a small number of interpretable axes rather than 30 rates.** Given our measured effective
   dimensionality of ~6.75, a 2-4 axis report (formality, narrativity, persuasion, plus our
   parse-based stance features) is closer to the true dimensionality of the data than a 30-number
   table.
3. **The `cor_min` screen**: drop any variable with no |r| >= 0.20 against any other variable before
   combining. A principled, cheap way to identify features carrying no shared variance.
4. **The z-clamp at +/-5** as an explicit outlier policy, made visible rather than silent — though
   for us a refusal is better than a clamp.

---

## 9. Open items / high-value follow-ups
1. **Biber & Egbert (2018) Appendix C** (doi:10.1017/9781316388228.012, pp. 221-242) — 22 pages of
   web-register descriptive statistics, incl. persuasion registers. Best candidate anywhere for the
   register-matched anchor `_gaps-brandtheory.md` G3 has been asking for. Paywalled.
2. **Blombach et al. (2026) full PDF** — CC BY 4.0 but 403 from Research Square. Quantifies
   between-tagger dimension-score variation. Directly relevant to our instrument-freezing argument.
3. **Biber (1990) doi:10.1093/llc/5.4.257** — settles text length. Paywalled PDF-only.
4. **Copyright status of Biber's 1988 word lists as data** — needed before transcribing the
   suasive/public/private verb lists for D4.
5. **Ortolani (2024) fashion MDA** doi:10.1007/978-3-031-48941-9_6 — nearest commercial-register MDA.
6. **Grieve-Smith (2007)** doi:10.1163/9789401203845_003 "The Envelope of Variation in
   Multidimensional Register and Genre Analyses" — possible factor-solution critique, unretrieved.
