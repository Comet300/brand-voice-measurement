# The One Finding That Cuts Against Us — Humphreys & Wang on New Dictionaries

Extracted and then verified by me directly from page 1288 of
`<PAPERS_DIR>/JCRAutomatedTextAnalysisforConsumerResearch.pdf` (read as an image,
because the two-column layout interleaves under `pdftotext`).

This is recorded separately because it is the only thing in seven retrieved papers that **contradicts a
core project position**, and it comes from the paper we just adopted as our methodology authority.

---

## 1. What they actually say, verbatim

> "These dictionaries have been validated with a large and varied number of text corpora, and because
> operationalization does not change, standard dictionaries enable comparison across research, enhancing
> concurrent validity amongst studies.
>
> **For this reason, if a standard dictionary exists, researchers should use it if at all possible to
> enhance the replicability of their study. If they wish to create a new dictionary for an existing
> construct, researchers should run and compare the new dictionary to any existing dictionary for the
> construct, just as one would with a newly developed scale (Churchill 1979).**"

They also name LIWC first in their list of standard dictionaries, and note: "a dictionary like LIWC
bases affect measurement on underlying psychological scales, which may provide tighter construct
validity."

## 2. Why this is a real tension, stated plainly

Our design does exactly what this paragraph advises against, twice over:

1. We **create new dictionaries for existing constructs.** Our stance categories (certainty, hedging,
   politeness, positive evaluation, urgency) are all constructs for which standard dictionaries exist —
   LIWC has `certitude`, `tentat`, `polite`, `tone_pos`; NRC and LabMT cover affect.
2. We **cannot run the comparison they require.** Their remedy for building a new dictionary is to
   "run and compare the new dictionary to any existing dictionary for the construct." We are barred
   from doing that with LIWC by its EULA, and Receptiviti's terms explicitly prohibit using scores for
   evaluation-time comparison.

So by their standard, our lexicons will have weaker **concurrent validity** than a standard dictionary,
and we cannot perform the mitigation they prescribe. That is not a caveat to bury; it is a known
methodological cost of the licensing position.

## 3. But the tension is narrower than it first appears

Three qualifications, each from the paper itself or from our own verified findings:

**(a) Their advice is conditioned on the standard dictionary being usable.** The sentence is "if a
standard dictionary exists, researchers should use it **if at all possible**". For us it is not
possible — not because we prefer our own, but because the licence forbids it. Their guidance addresses
a researcher choosing between options; we have one option. The advice does not contemplate a legally
unavailable instrument.

**(b) They sanction custom dictionaries explicitly when the standard one does not fit**, verbatim from
the same page: "In some cases, a standard dictionary may not be available to measure the construct, or
semantic analyses may require greater precision to measure culturally or socially specific categories.
For example, Eritimur and Coskuner-Balli (2015) use a custom dictionary…" Brand voice in marketing copy
is a "socially specific" register that LIWC's Test Kitchen does not contain at all — no marketing corpus
among its fifteen ([00-orchestrator-verified.md](00-orchestrator-verified.md) §2). That is the case they
carve out.

**(c) The comparison they prescribe would be uninformative anyway.** Our own verified findings say the
comparator is weak: LIWC's own criterion validity against self-reports is r ≈ .15–.20 by its own manual,
and Hunter & Grant (2025) measured its category coding at precision as low as 49.6% and recall as low as
41.7%. Agreeing with an instrument that agrees with humans at .15–.20 is not evidence of validity. And
per the Pietraszkiewicz extraction, **nobody has ever published the text-level agreement number between
an independently-built dictionary and LIWC** — so there is no benchmark to hit even if we could run it.

## 4. What we do about it — three concrete changes

**1. Substitute their prescribed comparison with one we can actually run.** Their principle is
"compare a new instrument against an established one, as with a newly developed scale (Churchill 1979)."
We cannot use LIWC, but we *can* compare against openly licensed established instruments for the same
constructs — **LabMT (CC BY 3.0) and VADER (MIT)** for valence, and the **Big Two agency/communion
dictionaries** (distributed on OSF) where they overlap our stance categories. That satisfies the spirit
of Churchill's procedure without touching a prohibited resource. **Add this to the validation protocol.**

**2. Record the concurrent-validity cost in the deliverables rather than in a research note.** By
Humphreys & Wang's standard, custom lexicons are weaker on concurrent validity than standard ones, and
we cannot perform their mitigation. Mitigate what we can: publish our word lists, version them, and
report per-category reliability against their gate (Krippendorff's α ≥ 70% per category and averaged, or
hit rate ≥ 80% with false-hit rate < 10%).

**3. Use their sampling numbers where they are more specific than ours.** They give
"Generally sampling **10–20% of the entire corpus** for qualitative dictionary development is
sufficient" and Weber's saturation rule — "one codes **10 entries at a time** until a new set of 10
entries yields no new information." Both are operational and we had neither.

## 5. Honest summary

The paper we adopted as our methodology authority tells us not to do the thing we are doing. The
mitigating arguments are real — the licence makes the standard dictionary unavailable, the paper carves
out socially specific registers, and the prescribed comparison would benchmark against a weak
instrument. But the conclusion should be stated without spin:

> **Our stance lexicons will have weaker concurrent validity than a standard dictionary, by the
> standard of the field's own methodology paper, and we cannot run the comparison it prescribes. We
> accept that cost because the alternative is not available to us, and we offset it by comparing
> against openly licensed instruments instead, publishing our lists, and meeting their reliability
> gate.**

That is a sentence we can defend to a reviewer. "We built our own dictionaries and they're fine" is not.
