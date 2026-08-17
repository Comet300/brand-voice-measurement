# What to Add — Measured, Before Any Literature Arrives

Computed by the orchestrator before the expansion research returned, so the literature can be judged
against evidence rather than the reverse. Reproducible: `research/residual_dimensions.py` (run from
`norms/`), `prototype/candidate_features.py`.

**The finding in one line: most obvious additions are re-measurements of formality, and there are
exactly three independent dimensions left in the licence-free feature space.**

---

## 1. The redundancy test — on real register data, not synthetic samples

Any new feature is worth shipping only if it adds a dimension. The existing set has an effective
dimensionality of ~6.75 ([00d](00d-effective-dimensionality.md)), so correlated additions cost
complexity and buy nothing.

I correlated candidate features against the CDI across the **15 published register corpora** (real
data, n=15 — not the four synthetic exemplars, which gave misleadingly high correlations):

| Candidate | r with CDI | Verdict |
|---|---|---|
| `quantity` | −0.030 | **Independent** |
| `adj` (attributive adjectives) | −0.137 | **Independent** |
| `WPS` | +0.145 | **Independent** |
| `Exclam` | −0.210 | **Independent** |
| `AllPunc` | −0.287 | **Independent** |
| `Comma` (embedding proxy) | +0.336 | **Independent** |
| `number` | +0.390 | **Independent** |
| `QMark` | −0.399 | **Independent** |
| `differ` | −0.509 | partly redundant |
| `you` (engagement) | −0.606 | partly redundant |
| `tentat` (hedging) | −0.607 | partly redundant |
| `Dic` (dictionary coverage) | −0.700 | partly redundant |
| `focuspresent` | −0.854 | **REDUNDANT** |
| `certitude` (boosting) | −0.867 | **REDUNDANT** |
| `BigWords` | +0.891 | **REDUNDANT** |
| noun-to-verb ratio | +0.953 | **REDUNDANT** |

### What this kills

**Noun-to-verb ratio (r = 0.953)** is the classic "informational versus involved" proxy and the first
thing anyone proposes. It is formality re-measured. Ship it as a *CDI input* if at all, never as a
reported dimension.

**BigWords (r = 0.891)** — we already ship it, and this says it should be presented as a formality
*indicator*, not an independent axis.

**Hedging and boosting** are only partly independent (`tentat` −0.607, `certitude` −0.867). Formal
registers hedge more and boost less, so a "confidence" dimension largely restates formality. Our
`modal_rate` is already in this space. **Adding more hedge/boost lexicon buys less than it appears.**

### A methodological warning worth carrying

On four synthetic exemplars the same test gave POS entropy r = 0.994, sentence-length CV r = 0.947,
noun-phrase modifiers r = 0.951 — all apparently redundant. On real register data several of those are
independent. **Four hand-written samples are not enough to judge redundancy**, and I nearly rejected
good features on them. Any future feature triage must use the 15-register data or a real brand corpus.

---

## 2. The three dimensions we are actually missing

Residualising all 33 licence-free variables on the CDI and running a PCA on the residuals gives, by
construction, dimensions independent of formality:

| | Share of residual variance |
|---|---|
| Residual PC1 | **34.7%** |
| Residual PC2 | 17.3% |
| Residual PC3 | 13.5% |
| (cumulative first three) | **65.4%** |

### Residual PC1 (34.7%) — "expressive punctuation versus connective prose"

- **Positive:** `conj`, `focuspast`, `det`, `function`, `shehe`, `Dic`, `quantity`
- **Negative:** `AllPunc`, `QMark`, `Exclam`, `you`, `Period`, `number`, `focusfuture`
- High: TAT, stream-of-consciousness, Yelp. Low: **Tweets, Movies, Facebook**

This is **punctuation-driven expressiveness and reader address** against connective, third-person
narrative prose. It maps onto the Nielsen Norman **enthusiastic ↔ matter-of-fact** dimension, which we
have listed as desirable but never operationalised. And it is *cheap*: `AllPunc` (336 words),
`Exclam` (427), `QMark` (550) are our three lowest-threshold features.

**This is the most valuable single addition available to us** — the largest independent dimension,
built from the cheapest features we have, with no licence question.

### Residual PC2 (17.3%) — "narrative versus immediate"

- **Positive:** `shehe`, `Comma`, `focuspast`, `Period`, `AllPunc`, `Apostro`, `det`
- **Negative:** `WPS`, `number`, `i`, `adj`, `quantity`, `Dic`, `we`
- High: **Movies, Short Stories, Novels**. Low: Tweets, Emails, SOC

Third-person past-tense narration versus first-person immediate address. This is recognisably
**Biber's Dimension 2, "Narrative versus Non-Narrative Concerns"** — recovered independently from
LIWC's norms, which is a useful convergence. Brand relevance: storytelling copy versus
transactional copy, a distinction brand teams make constantly.

### Residual PC3 (13.5%) — "institutional collective versus personal evaluative"

- **Positive:** `we`, `OtherP`, `number`, `focusfuture`, `function`, `ipron`, `prep`
- **Negative:** `adj`, `Exclam`, `QMark`, `i`, `focuspast`, `adverb`, `Period`
- High: **Emails, Movies, Speeches**. Low: Tweets, Applications, Facebook

First-person-plural, future-oriented, numerate institutional voice against first-person-singular
adjectival evaluation. Directly relevant: "we" versus "I" branding is a real strategic choice.

---

## 3. What follows for the expansion

**Add dimensions, not features.** We already compute nearly every input to all three residual
dimensions. The gap is not measurement, it is **reporting**: we emit ~30 correlated rates where the
data supports about four interpretable axes (formality plus these three). Deriving and reporting those
axes is a bigger improvement than any new feature.

**Priority order, on this evidence:**

1. ~~**Derive the dimensions empirically by factor analysis.**~~ **REJECTED — see §5.3.** This was my
   top recommendation and the expansion research killed it with citations. EFA on our feature set needs
   **>500 documents of ≥2,558 words each per register** (MacCallum et al.'s worst quadrant: low
   communalities, weak overdetermination) = **~1.28 million words per register against our 25,000-word
   budget, a 51× shortfall.** Report the pre-specified dimensions instead, and delete "the reduced
   factor space" as a permitted multiple-comparison correction.
2. **Operationalise expressiveness (residual PC1)** as a reported axis. Largest independent dimension,
   cheapest features, and it fills a named NN/g gap.
3. **Add narrativity (PC2) and collective-voice (PC3)** as second-tier axes.
4. **Only then** consider genuinely new features — and require each to show |r| < 0.5 with the CDI *and*
   with the three residual dimensions on real data before it ships.

**Reject on this evidence:** noun-to-verb ratio, additional hedge/boost lexicons as separate
dimensions, and anything whose main claim is "it correlates with formality."

---

## 4. Caveats, stated honestly

- **n = 15 corpora.** The residual PCA is stable enough to name the dimensions, but the exact variance
  shares are not precise. Re-derive on a real brand corpus before shipping factor scores.
- **None of LIWC's 15 registers is marketing copy** ([00](00-orchestrator-verified.md) §2), so the
  dimensions that dominate *within* commercial copy may differ. This analysis tells us what varies
  across human registers generally, which is the best available proxy, not the answer.
- **`[INFERENCE]`** The interpretive labels are mine, read off the loadings. The loadings are computed;
  the names are judgment.
- Residualising on the CDI assumes formality is the right thing to hold fixed. It is our
  best-evidenced axis, so this is defensible — but it does bake in that choice.

---

## 5. Addendum: two findings from the expansion research, both verified and one corrected

### 5.1 Biber's Dimension 1 is redundant with our CDI — independently confirmed

The Biber reader tested his Dimension 1 ("Involved versus Informational Production") against our CDI
on the same 15-register norm matrix and found **r = −0.9811**. That is the identical failure mode that
disqualified the Heylighen-Dewaele F-score (r = 0.984). The reason is structural: D1's poles are
private verbs, contractions, present tense, first/second-person pronouns and negation against nouns,
word length, prepositions and attributive adjectives — the same variables with the same signs as the
CDI. **D1 and the CDI are two published parameterisations of one axis.** Do not implement D1.

**Dimension 2 ("Narrative versus Non-Narrative") is independent: r = +0.0722 with the CDI.** And it
reduces to two variables we already ship — `focuspast` (r = 0.928 with the D2 proxy) and `shehe`
(r = 0.920), each individually orthogonal to formality (0.092 and 0.044).

This **independently reproduces my residual PC2** (§2 above), which I derived before the research
returned: `shehe` + `focuspast` + past-tense narration as the second dimension, high on Movies, Short
Stories and Novels. Two different methods, same answer. That is the strongest evidence in this note.

**So the narrativity axis is not a new feature — it is a published, factor-analytically justified
reason to combine two features we already compute into one interpretable reported axis.**

Also valuable: the reader located **`pybiber` (MIT licence)** carrying Biber's 7-factor promax loading
matrix over 66 features, and MAT's normative means and SDs. Worth checking whether the licence permits
using the loadings as a reporting anchor — that would give us published norms for the dimensions.

### 5.2 Cosine Delta and magnitude — the finding is right, the stated reason was wrong

The distance reader reported that Cosine Delta "is mathematically incapable" of measuring how far
off-brand copy is, with a table showing it near-zero across a 32-fold deviation range.

**I could not replicate that table.** Displacing a profile along a fixed random direction gives a
*monotone* Cosine Delta (0.00072 → 0.380 over 32×, a 528-fold increase). So the demonstration was the
wrong test.

But the underlying claim survives in a precise form. Cosine Delta is **exactly zero for any
multiplicative rescaling of the profile** — verified: `doc = k × brand` gives 0.0000000000 at every
k from 0.25 to 8. The correct statement:

> **Cosine Delta cannot distinguish a brand's voice expressed mildly from the same voice expressed
> strongly** (same pattern, different intensity). It *can* detect deviation in a different direction.

That still matters for us, because "our copy has drifted to a more extreme version of itself" is a real
drift mode and Cosine Delta scores it **0**.

**Design conclusion unchanged, reasoning corrected: report direction and magnitude as a decomposed
pair.** Cosine Delta for direction (it is the best-performing Delta in Evert et al.'s comparison and
robust to feature count); a separate scale term for magnitude. State the reason as invariance to profile
rescaling, not as blindness to all magnitude — a reviewer would catch the overstatement.

Reproduction: `/tmp` scripts in this session; the decisive test is `cos_delta(brand, k*brand) == 0`
for all k.

### 5.3 My top recommendation was wrong — factor analysis is not feasible at our scale

§3 above listed "derive the dimensions empirically by factor analysis" as priority 1. **The expansion
research refuted it, with citations, and I verified the arithmetic.**

The argument, which is sharper than anything I had: our feature set was *deliberately curated for
non-redundancy* — we rejected the F-score at r = 0.984 with the CDI precisely to avoid redundant
indicators. But **a feature set engineered for low intercorrelation is a feature set with low
communalities**, and low communalities are the condition under which factor analysis needs the most
data. Combined with weak overdetermination (several putative dimensions have only 1–2 indicators) and
a p:r ratio of about 30:7, we sit in MacCallum, Widaman, Zhang & Hong's worst quadrant, where they say
good recovery "probably requires very large samples, well over 500."

At >500 documents × ≥2,558 words each (the floor at which closed-class rates are not just noise in the
matrix), that is **~1.28 million words per register**. Our between-brand budget is 25,000 words per
brand per channel — **51× short** (the reader said "two orders of magnitude"; it is nearer 1.7, so
slightly overstated, but the conclusion stands).

**This is the trade-off nobody in the project had stated out loud, and it is worth stating: the same
property that makes our feature set good (independence) makes it unsuitable for factor analysis.**

Two consequences:

1. **Report pre-specified dimensions, not derived ones.** Formality (CDI, published formula) plus the
   residual dimensions in §2 — named and justified from theory and from the 15-register norm data,
   not fitted on a customer's corpus. That is a *weaker* epistemic position than a fitted factor
   solution, and we should say so, but it is the honest one at our N.
2. **A shipped document needs correcting.** `BRAND_VOICE_METRICS.md` §5.2 and the architecture offer
   "or in the reduced factor space" as a permitted multiple-comparison correction. **That option must
   be deleted** — it presupposes a factor solution we are not licensed by our sample size to fit.

Also from the same note, and worth acting on: **Yekutieli's hierarchical FDR does not apply** to our
hypothesis structure; the correct procedure is **Meijer & Goeman's DAG method**
(doi:10.1002/bimj.201300253). My earlier brief named Yekutieli, so that was wrong too.
