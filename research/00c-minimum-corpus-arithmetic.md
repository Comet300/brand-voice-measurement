# Minimum Corpus Size: The Arithmetic

Computed by the orchestrator from LIWC's own published norm table
(`norms/liwc22_norms.csv`, see [00-orchestrator-verified.md](00-orchestrator-verified.md)).
This is not an opinion or a rule of thumb — it is arithmetic on the instrument's real base
rates, and it sets a hard product requirement.

## Method

A LIWC category score is the percentage of a text's words that matched that category's
dictionary. Estimating it from N words is a binomial sampling problem, so the standard error
of the estimate is:

    SE = 100 * sqrt(p(1-p) / N)     [percentage points]

where `p` is the category's true rate. I take `p` from LIWC's published pooled `Total` mean.

The important question is not "what is the error" in isolation but "**is the error small
compared to the real differences we are trying to detect**". So I define the signal scale
empirically, from LIWC's own data:

    signal = standard deviation of the 15 published per-corpus means

That is: how much the variable genuinely moves across real, unmistakably different kinds of
text — Tweets versus New York Times versus Novels versus natural Conversations. If a variable
only spans 0.4 percentage points across that entire range, then it cannot carry much
brand-voice signal either, and our measurement error must be far below 0.4 points to say
anything at all.

I then solve for the corpus size at which measurement noise is at most one third of that
signal scale:

    N_req  such that  SE(N) <= signal / 3
    N_req = p(1-p) / (signal/300)^2

The one-third ratio is a judgment call, and a lenient one. It means the error bar is a third
of the entire between-register spread. Anyone wanting to detect *sub*-register differences —
which is exactly what comparing two brands in the same category is — needs more.

## The result

Cumulative count of LIWC-22 variables that clear the bar at each corpus size (111 simple
percentage variables; `WC`, `WPS` and the four summary variables are excluded because they
are not simple percentages):

| Brand corpus size | Variables usable | Share |
|---|---|---|
| 300 words (one landing page) | **2** of 111 | 2% |
| 1,500 words (a few pages) | **35** of 111 | 32% |
| 10,000 words | **82** of 111 | 74% |
| 50,000 words | **108** of 111 | 97% |
| >50,000 words | 111 of 111 | 100% |

**Only two variables — `AllPunc` (N=212) and `Exclam` (N=269) — survive on a single page of
copy.** Everything else needs more text than most brands' entire public-facing website copy
for a single product line.

### What is cheap (usable under ~700 words)

Punctuation and structural variables, and a handful of high-variance function-word
categories. In ascending order of requirement:

`AllPunc` 212, `Exclam` 269, `OtherP` 302, `QMark` 346, `Conversation` 362, `BigWords` 408,
`female` 495, `shehe` 495, `Linguistic` 506, `i` 534, `health` 541, `Period` 543, `food` 652,
`netspeak` 653, `you` 666.

Note what these are: mostly **punctuation and pronouns**. Exclamation marks, question marks,
big words, first-person and second-person pronouns. This is a real and slightly humbling
finding — the cheapest reliable brand-voice signals are the most superficial-looking ones. It
also happens that they are among the most *interpretable* ones ("this brand shouts", "this
brand addresses you directly"), so a thin-corpus product is still possible; it is just a much
narrower product than "118 psycholinguistic metrics".

### What is expensive (needs 5,000+ words)

Most of the psychologically interesting categories — the ones a brand strategist would
actually want:

`affiliation` 6,178, `insight` 6,358, `differ` 8,158, `certitude` 8,353, `discrep` 8,988,
`reward` 10,237, `want` 11,472, `cause` 15,482, `risk` 18,828, `moral` 21,172,
`attention` 26,538.

And three are effectively unmeasurable for any realistic brand corpus:
`lack` (66,128), `memory` (78,157), `fulfill` (84,094). Their between-register spread is only
0.04–0.15 percentage points, so noise swamps signal until the corpus is enormous.

### The trap this exposes

The variables that need the most text are systematically the ones with the *narrowest* real
range. `moral` spans 0.07% to 0.40% across every register from Twitter to Congressional
speeches. If a tool reports "Brand A scores 0.31 on moralization, Brand B scores 0.18" from
two 500-word corpora, both numbers have a 95% confidence interval roughly ±2.0 points wide —
**an interval an order of magnitude wider than the entire range the variable occupies across
all human text**. The comparison is pure noise presented as insight.

This is the single most likely way a brand voice tool built on LIWC becomes a random number
generator with a nice dashboard.

## Relative precision, for intuition

95% confidence interval width as a percentage of the value itself, median within each tier:

| Tier | N=50 | N=100 | N=300 | N=1,000 | N=5,000 | N=25,000 |
|---|---|---|---|---|---|---|
| structural (`BigWords`, `Dic`) | 115% | 81% | 47% | 26% | 11% | **5%** |
| very high base rate (function words) | 135% | 96% | 55% | 30% | 14% | **6%** |
| high (major categories) | 163% | 115% | 67% | 37% | 16% | **7%** |
| mid (subcategories) | 292% | 206% | 119% | 65% | 29% | **13%** |
| low (specific constructs) | 499% | 353% | 204% | 112% | 50% | **22%** |
| very low (rare) | 1430% | 1011% | 584% | 320% | 143% | **64%** |

At 300 words — a generous landing page — the *median* low-base-rate category has a confidence
interval **twice as wide as its own value**. At 100 words, a rare category's interval is ten
times its value.

## Mandatory design consequences

1. **Enforce a per-variable minimum in code, not in documentation.** Each variable carries its
   own `N_req`. Below it, the tool returns an explicit insufficient-data marker, not a number.
   A documented caveat that a rendering layer can ignore is not a safeguard; the type system
   should make the absent value unrepresentable as a score.

2. **The unit of analysis is the brand corpus, not the document.** No single piece of
   marketing copy is long enough for anything but punctuation. Profiles must be built by
   pooling a brand's whole corpus. This is a real constraint on the product concept: "analyse
   this tagline's brand voice" is not answerable, and the tool should say so rather than
   returning 118 numbers.

3. **Scoring a single new piece of copy against a brand profile is a different operation from
   profiling**, and needs a different method. The profile can be rich (large corpus); the
   incoming document can only be compared on the few features its length supports. Comparison
   must be restricted to features that clear `N_req` at the *document's* length, and the
   answer should be an interval, not a point.

4. **Always propagate the interval.** Every reported score needs its binomial confidence
   interval, and every between-brand comparison needs an interval on the *difference*. If
   those intervals overlap, the tool must say the brands are indistinguishable on that
   variable — that is the honest and most common answer for small corpora.

5. **Tier the report by what the corpus can actually support.** Report the cheap, robust
   variables prominently; report expensive ones only when earned; suppress the three
   unmeasurable ones entirely.

6. **Corpus size is the highest-leverage input.** Doubling the corpus buys more than any
   modelling refinement. The tool's first job on ingest is to tell the user how much text they
   have and therefore which questions it can answer — before computing anything.

## Caveats on this analysis, stated honestly

> **SUPERSEDED IN PART — read [verify-min-text.md](verify-min-text.md) §4.**
> The first caveat below was tested empirically by the verification phase and is
> **quantitatively overstated by roughly 2×**. LIWC's Yelp corpus is 1,000 reviews restricted to
> exactly 100 words (mean 99, SD 1.33), which holds document length constant and so gives the
> *directly observed* standard deviation of every variable across independent 100-word texts —
> no modelling assumption at all. Result: over 110 percentage variables, the ratio of observed
> to binomial standard error has median **1.26** (p10 1.05, p90 1.62). So at marketing-copy
> lengths the binomial model is accurate to within about 26%, and the right correction is a
> calibration factor **K = 1.26**, not the ~2.6× that pooled design effects would imply.
> Multiply the `N_req` figures above by roughly 1.6 (= 1.26²) rather than by 7.
>
> The corollary is *harsher*, not softer: the large design effects seen in long-document
> registers (median 6.7 pooled, up to 32 for Tweets) are between-document topic and author
> heterogeneity, which does **not** shrink away when a brand corpus is pooled. Pooling many
> short assets buys less precision than the total word count implies, because
> `SE(brand mean) = s_doc/√(number of documents)`, not `sqrt(p(1-p)/N_total)`. Corpus *breadth*
> matters as much as corpus size.

- The binomial model assumes words are drawn independently. They are not; text is bursty and
  topically clustered, so real standard errors are somewhat larger than these — but see the
  note above: at marketing lengths the measured inflation is only ~1.26×, not the large factor
  I originally assumed. These `N_req` figures are mildly optimistic, not badly so.
- Using between-corpus SD as the signal scale is a proxy. Two brands in the same category
  differ far less than Twitter differs from the New York Times, so the practical requirement
  for brand-versus-brand comparison is **higher** than the table says.
- `p` comes from LIWC's pooled `Total`, which is not marketing copy. A category's rate in
  brand copy may differ; where it is higher, precision improves slightly.
- Excludes the four summary variables, whose composite construction means their sampling
  behaviour is not simple binomial.

All three caveats push the same direction: **these thresholds are floors, not targets.**

## Reproduction

`/tmp/minlen.py` (precision table) and `/tmp/snr.py` (signal-to-noise `N_req` table), run
against `norms/liwc22_norms.csv`. Both should be promoted into the repository so the
thresholds are regenerable rather than hardcoded from a document.
