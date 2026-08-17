# Brysbaert Concreteness — Licence Question Settled, and a Substitution Route Found

Extracted by me from `<PAPERS_DIR>/Brysbaert-BRM-2013.pdf` with
`pdftotext -layout`. This closes Priority 1 item #3 of `ARTICLES_TO_RETRIEVE.md`, which gates our
highest-value metric.

**Citation:** Brysbaert, M., Warriner, A. B. & Kuperman, V., "Concreteness ratings for 40 thousand
generally known English word lemmas", *Behavior Research Methods*, doi:10.3758/s13428-013-0403-5.

---

## 1. The licence — there is no reuse grant, and the copyright is exclusive

The PDF is an author e-offprint carrying Springer's rights notice, verbatim:

> "Your article is protected by copyright and **all rights are held exclusively by Psychonomic
> Society, Inc.** This e-offprint is for personal use only and shall not be self-archived in
> electronic repositories. If you wish to self-archive your article, please use the accepted
> manuscript version for posting on your own website. You may further deposit the accepted manuscript
> version in any repository, provided it is only made publicly available 12 months after official
> publication or later and provided acknowledgement is given to the original source of publication…"

The paper has a dedicated **"Availability"** section. It reads, in full:

> "The data discussed in the present article are available in an Excel file, provided as
> supplementary materials. The file contains eight columns: 1. The word. 2. Whether it is a single
> word or a two-word expression. 3. The mean concreteness rating. 4. The standard deviation of the
> concreteness ratings. 5. The number of persons indicating they did not know the word. 6. The total
> number of persons who rated the word. 7. Percentage participants who knew the word. 8. The
> SUBTLEX-US frequency count (on a total of 51 million; Brysbaert & New, 2009)."

And the supplementary-material footnote:

> "Electronic supplementary material The online version of this article (doi:10.3758/s13428-013-0403-5)
> contains supplementary material, **which is available to authorized users.**"

### Verdict

**There is no reuse grant of any kind — not in the paper, not in the availability section, not on the
authors' distribution page** (which I verified separately carries no Creative Commons notice; see
[15-web-researcher-verification.md](15-web-researcher-verification.md) §1).

Worse than "unstated": the norms are distributed as **Springer supplementary material "available to
authorized users"**, under a copyright line holding **all rights exclusively** to the Psychonomic
Society. So the data sits behind a publisher's rights reservation, not merely an author's silence.

This is a **harder** position than our previous "terms unstated, seek permission." Two parties may
have a claim — the authors and the publisher — and the publisher's notice is explicitly restrictive.

### Next action

Email **Marc Brysbaert (marc.brysbaert@ugent.be)** requesting written commercial-use permission, and
**ask explicitly whether the authors or the Psychonomic Society control reuse of the supplementary
dataset.** If the answer is the publisher, the request goes to Springer/Psychonomic Society instead,
which is a materially slower path.

**Do not ship concreteness until that is answered in writing.**

---

## 2. The substitution route — r = .92 with the MRC database

This is the useful discovery, and it was not on our radar. The paper reports, verbatim:

> "The high correlation between our ratings and those included in the **MRC database (r = .92)**
> attests to both the reliability and the validity of our ratings."

And in the discussion:

> "The fact that our concreteness ratings are **very similar to the existing norms** (albeit for a
> much larger and more systematically collected stimulus sample) means that other criticisms recently
> raised against the ratings apply to our data set as well."

Also verbatim: "it is clear that our concreteness ratings provide **very much the same information as
the MRC concreteness ratings**, despite the differences in instructions."

### Why this matters

The **MRC Psycholinguistic Database** is the older, smaller, public/academic alternative we had
already listed as a weaker fallback. At r = .92 it is not a *weak* fallback — it is nearly the same
measurement. The authors say so themselves.

The trade is coverage, not validity:

| | Brysbaert 2013 | MRC |
|---|---|---|
| Lemmas with concreteness ratings | ~40,000 | **4,292** (per the paper, "the MRC database (Coltheart, 1981) for 4,292 words") |
| Correlation with each other | — | **r = .92** |
| Licence | No grant; Psychonomic Society holds all rights | Public/academic — **verify independently** |

So the design question changes from "can we license the best concreteness norms" to "**is 4,292
lemmas enough coverage for marketing copy**". That is an empirical question we can answer ourselves
by measuring out-of-vocabulary rates on a real brand corpus — no permission needed.

`[INFERENCE]` My expectation is that coverage will be adequate for function-heavy and common-noun
copy but will miss product names, technical terms and neologisms, which are exactly the words most
likely to be concrete. That would bias a corpus-level concreteness score downward in a
brand-dependent way — so it must be measured, not assumed. If OOV rates are high, a hybrid is
possible: use MRC where available and report coverage alongside the score.

**MRC's own licence still needs verifying** — our notes have it as "public/academic, verify", and it
has not been verified. Add to the retrieval list.

---

## 3. Other extracted specifics

- **Scale**: ratings collected via Amazon Mechanical Turk. The paper defines concrete as
  "experience-based" and abstract as "language-based" — note this is a *broader* instruction than
  visual imageability, deliberately including nonvisual and action-related experience.
- **But the broader instruction had little effect**, verbatim: "the high correlation shows that the
  extra instructions we gave for the inclusion of nonvisual and action-related experiences **did not
  seem to have much impact**." Useful: it means the construct is stable across instruction wording.
- **A caution about the construct itself**, verbatim: concreteness and abstractness "may be not the
  two extremes of a quantitative continuum … but two qualitatively different characteristics. One
  argument for this view is that the distribution of concreteness ratings is **bimodal**, with
  separate peaks for concrete and abstract words." Their Fig. 1 confirms bimodality holds even in the
  40k set.

  **Design consequence:** a *mean* concreteness score over a text averages across a bimodal
  distribution, which is exactly the case where a mean is least informative. We should report the
  **proportion of words above a concreteness threshold**, or the distribution shape, rather than only
  the mean. This is a real methodological point we would have missed.
- **Auditory words score low on concreteness**: "words such as *deafening* and *noisy* got low
  concreteness ratings (1.41 and 1.69) but high auditory strength ratings (5.00 and 4.95). Apparently,
  raters cannot take into account several senses at the same time." So the measure is effectively
  visual/haptic-weighted, not general sensory.
- The supplementary file includes **SUBTLEX-US frequency counts**, so frequency-weighted aggregation
  is possible without a separate frequency resource — if the licence is ever cleared.

---

## 4. Changes to our documents

1. **Concreteness licence: harden from "unstated" to "no grant, publisher holds all rights."** Springer
   supplementary material "available to authorized users", copyright held exclusively by the
   Psychonomic Society.
2. **Add MRC as a genuine alternative, not a weak fallback** — r = .92 with Brysbaert, per Brysbaert's
   own paper. Coverage is 4,292 lemmas versus ~40,000.
3. **Add a task: measure MRC out-of-vocabulary rate on real brand copy.** That decides whether the
   substitution is viable, and needs nobody's permission.
4. **Verify MRC's own licence** — currently unverified in our notes. Add to the retrieval list.
5. **If concreteness ships, report the distribution or a threshold proportion, not just the mean** —
   the ratings are bimodal by the authors' own analysis.
6. **Describe the measure accurately**: it is experience-based concreteness, effectively
   visual/haptic-weighted, and it does not capture auditory concreteness.
