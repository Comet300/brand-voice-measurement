# Effective Dimensionality of the LIWC Variable Set

Computed by the orchestrator via principal component analysis of LIWC's published norm table
(`norms/liwc22_norms.csv`). Matrix: **116 variables × 15 register corpora** (all published
variables except `WC`), each variable z-scored across corpora before decomposition.

This answers the dimension-reduction question empirically rather than by assertion.

## Result 1: the 116 variables are nowhere near 116 independent measurements

| Component | Variance explained | Cumulative |
|---|---|---|
| PC1 | 28.5% | 28.5% |
| PC2 | 14.8% | 43.4% |
| PC3 | 13.4% | 56.8% |
| PC4 | 10.7% | 67.5% |
| PC5 | 7.5% | 74.9% |
| PC6 | 5.9% | 80.8% |
| PC7 | 4.9% | 85.7% |
| PC8 | 3.6% | 89.3% |

Four components explain 67.5% of the variance; six explain 81%. The **participation ratio —
a scale-free measure of effective dimensionality — is 6.75.**

So the honest answer to "how many independent things does LIWC measure across registers" is
**roughly seven, not 116**. The variable list is highly redundant, partly by construction (the
hierarchy means `Affect` literally contains `tone_pos` which contains `emo_pos`), and partly
because real linguistic variation is low-dimensional.

Two consequences:

1. **A dashboard of 118 numbers overstates the information content by more than an order of
   magnitude.** It invites the user to read 118 independent signals where there are about
   seven, which is how spurious "insights" get manufactured.
2. **Multiple-comparison correction across these variables cannot assume independence.**
   Treating 116 correlated variables as 116 tests is wrong in both directions: Bonferroni over
   116 is far too conservative given ~7 effective dimensions, while no correction at all is
   far too permissive. Correction should respect the hierarchy, or operate on the reduced
   components.

A caveat worth stating: 15 corpora is a small basis for a PCA on 116 variables, so the exact
percentages are unstable. The *qualitative* conclusion — effective dimensionality in the
single digits, not the hundreds — is robust to that, because it is visible directly in the
correlation structure and is forced by the category hierarchy.

## Result 2: PC1 is the formality axis, and it recovers a known construct unprompted

**PC1 (28.5%)** loadings:

- Negative pole: `Analytic`, `BigWords`, `prep`, `article`, `reward`, `Drives`, `power`,
  `work`, `Lifestyle`, `achieve`, `risk`, `det`
- Positive pole: `allnone`, `allure`, `negate`, `adverb`, `verb`, `pronoun`, `ppron`,
  `auxverb`, `friend`, `focuspresent`, `acquire`, `feeling`

Where the registers land on it:

| Register | PC1 |
|---|---|
| Applications | −9.15 |
| Speeches | −8.28 |
| NYT | −8.18 |
| Emails | −5.61 |
| TAT | −2.55 |
| Novels | −0.65 |
| Short Stories | −0.43 |
| Yelp | −0.02 |
| Tweets | +1.74 |
| Reddit | +2.66 |
| Blogs | +2.94 |
| Facebook | +5.16 |
| Movies | +5.59 |
| SOC | +8.10 |
| Conversations | +8.68 |

This is textbook **formal/written versus informal/spoken** formality, ordered exactly as one
would predict: admissions essays, Congressional speeches and NYT articles at one end; natural
conversation, stream-of-consciousness and movie dialogue at the other. Articles, prepositions,
determiners and long words define the formal pole; pronouns, auxiliary verbs and adverbs the
informal one.

That the dominant axis of LIWC's own norm data is formality matters for three reasons:

1. It is **strong external validation** that a dictionary-count approach captures real,
   interpretable style. This axis is the best-established finding in register linguistics
   (Biber's dimensions), and it falls straight out of the data.
2. Formal-versus-casual is **one of the four Nielsen Norman Group tone-of-voice dimensions**
   and appears in essentially every practitioner brand voice guide. So the single most
   measurable thing in LIWC coincides with something brand teams already ask about. That is
   the strongest available argument that this tool can work at all.
3. `Analytic` loads most heavily on the negative pole, which tells us what `Analytic` mostly
   *is* — a formality index. Useful, and a reason to be sceptical of reading it as "analytical
   thinking" in brand copy.

**PC2 (14.8%)** separates narrative/perceptual text (`Perception`, `space`, `visual`,
`motion`, `focuspast`, third-person pronouns — Novels +7.37, Short Stories +8.62, TAT +5.26)
from present/future-oriented promotional text (`Tone`, `need`, `tech`, `focusfuture`,
`tone_pos`, `money`, `prosocial`, `work` — Emails −5.48, Conversations −3.73, Tweets −3.32).
The negative pole of PC2 is the closest thing in this data to a *promotional register*, which
is notable given no marketing corpus exists in the Test Kitchen: brand copy would likely sit
low on PC2 and mid-to-low on PC1.

**PC3 (13.4%)** is expressive punctuation and affect (`Exclam`, `AllPunc`, `QMark`,
`netspeak`, `Affect`, `swear`, `polite`) against cognitive-connective density (`conj`,
`cogproc`, `function`, `insight`, `differ`, `Cognition`, `Dic`). This maps onto
enthusiastic-versus-matter-of-fact, another NN/g dimension — and its top loadings are exactly
the punctuation variables that [00c](00c-minimum-corpus-arithmetic.md) found are the *only*
ones measurable on short copy. That coincidence is the design's opening: the cheapest
variables carry a genuine, interpretable axis.

## Design consequences

1. **Report a small number of composite dimensions, not 116 raw variables.** The data supports
   roughly 4–7. Derive them by factor analysis on a register-matched corpus, and name them for
   what they are (formality, expressiveness, narrativity) rather than borrowing LIWC's
   psychological labels.
2. **Anchor on formality first.** It is the largest, best-validated, most interpretable axis,
   it aligns with existing practitioner vocabulary, and it is driven by high-base-rate
   function words — which per [00c](00c-minimum-corpus-arithmetic.md) are among the cheaper
   variables to estimate. Formality is the natural first vertical slice of the product.
3. **Do not correct for multiple comparisons as if variables were independent.** Use the
   hierarchy or the reduced factor space.
4. **Recompute the factor solution on brand copy before trusting it.** This PCA is on LIWC's
   registers, which contain no marketing text. The axes of variation *within* commercial copy
   may differ, and that is an empirical question this analysis cannot settle.
5. **Raw variables remain necessary for explanation.** Composites are what you report; the
   underlying variables are how you justify a score ("formality is low because article and
   preposition rates are well below the reference"). Keep both, and keep the derivation
   auditable.

## Reproduction

`/tmp/` PCA script run against `norms/liwc22_norms.csv` with numpy 2.5.1 in
`.venv`. Promote into the repository alongside the
threshold scripts so the factor solution is regenerable rather than transcribed.
