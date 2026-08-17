# Web-Verified Additions to the Reading List

Retrieved 2026-08-03 via OpenAlex, Crossref, PubMed and direct PDF extraction. No WebSearch tool
exists in this environment; these were found by querying literature APIs directly, which is
stricter — every item below was resolved to a DOI and its access status checked.

---

## 1. New papers worth adding, verified

### 1.1 Cruz, Leonhardt & Pezzuti (2017), "Second Person Pronouns Enhance Consumer Involvement and Brand Attitude"

*Journal of Interactive Marketing*, doi:10.1016/j.intmar.2017.05.001. **Open access (green).**

Direct experimental evidence that second-person pronoun use raises consumer involvement and brand
attitude. This matters because `second_person_rate` is one of our **cheapest** metrics
(N_req = 1,057 words, `research/nreq_table.md`) and now has a marketing-outcome citation rather
than only a psychology one. Together with Packard, Moore & McFerran (2018) on first-person-singular
and Packard & Berger (2020) on second-person, the **pronoun profile is the best-evidenced feature
bundle in the whole metric set for commercial outcomes.**

### 1.2 Rocklage, Rucker & Nordgren (2018), "The Evaluative Lexicon 2.0"

*Behavior Research Methods* 50(4):1327–1344, doi:10.3758/s13428-017-0975-6, PMID 29052167.
**Open access (bronze).** Kellogg School of Management.

Measures three dimensions of evaluative language: **emotionality, extremity, and valence.** Built
from **9 million online reviews plus 1,500+ human judges**, validated on a separate **5.7 million
reviews**. Benchmarked directly against **LIWC and Warriner et al. (2013)**, and reported as
"comparatively distinct in its ability to measure emotionality", accounting for significantly more
variance in people's evaluations than either comparator.

**Why this is a notable find:** it is a purpose-built alternative to LIWC's affect categories,
validated on *reviews* — commercial evaluative language, far closer to our register than LIWC's
essays and blogs. It targets exactly the gap identified in
[11-dictionary-gap-measured.md](11-dictionary-gap-measured.md) (the ~40 affect/cognition categories
we cannot hand-author cheaply).

**Licensing: UNRESOLVED and blocking.** The paper states the wordlist and norms are available free
at `www.evaluativelexicon.com`, but that domain now **302-redirects to `lexicalsuite.com`, which
returns HTTP 403** to automated fetches. Word count not stated in the abstract. **Action: retrieve
the terms manually before relying on this.** Do not assume "free for research" means usable in a
paid product — that distinction has already caught NRC, Brysbaert and Warriner in this project.

### 1.3 Ordenes, Grewal, Ludwig, de Ruyter, Mahr & Wetzels (2018), "Cutting through Content Clutter"

*Journal of Consumer Research* 45(5):988, doi:10.1093/jcr/ucy032. **Open access (bronze), PDF
directly available.**

Speech-act and image-act analysis of social media brand messages and what drives sharing. Relevant
because it is *brand-authored* text analysed computationally against a behavioural outcome
(sharing) — one of the few papers in the right register with the right unit of analysis. Speech-act
classification is also a plausible future feature that spaCy's dependency parse could support.

### 1.4 Ponizovskiy, Ardağ, Grigoryan et al. (2020), "Personal Values Dictionary"

*European Journal of Personality*, doi:10.1002/per.2294. Open access, materials at
`https://osf.io/vt8nf`.

A worked example of exactly the induction-and-validation workflow this project would follow, with
numbers to calibrate against:

- Built on **525,901,609 words from 182,197 individuals** (Facebook updates, blog posts, essays,
  book chapters)
- Words classified by "a minimum of two expert raters"
- Required texts to have "a minimum of **200 words** used across all" — an independently chosen
  length floor in the same regime as our 336-word gate
- Reported validity: **"small to moderate (rs = .1–.4) but consistent correlations between
  dictionary scores and self-reported scores for 7 out of 10 values"**

**That r = .1–.4 range is the most useful number here.** It independently reproduces LIWC's own
stated ceiling (.05–.40, averaging ~.15–.20) for a *modern, purpose-built, expertly-rated*
dictionary validated on half a billion words. It is strong corroboration that this is the ceiling of
the method class, not a LIWC defect — and therefore that our validation targets
(`BRAND_VOICE_METRICS.md` §6) are set at the right level.

**Licensing: CC BY-NonCommercial.** Verified from the article's own footer: *"This is an open access
article under the terms of the Creative Commons Attribution-NonCommercial License."* So the *paper*
is readable but the **dictionary is not usable in a commercial product.** Read it for method, do not
ship it. Add to the "avoid without permission" list.

### 1.5 Nikadon, Suitner, Erseghe et al. (2023), "BERTAgent"

doi:10.31234/osf.io/qw6u3, preprint on PsyArXiv, PDF open.

A transformer-based measure of agency in text, positioned against dictionary approaches. Worth
reading as the counter-position to this project's architecture — it is what the field is moving
toward. But note it is **disqualified from our scoring path** by the no-LLM-in-scoring rule
(`BRAND_VOICE_DESIGN.md`), for the drift reasons in §8c. Useful for offline validation or screening.

### 1.6 Marszałek, Miązek, Roczniewska et al. (2023), Polish regulatory-focus LIWC dictionary

doi:10.1371/journal.pone.0288726. **Open access, PLoS ONE.**

A published adaptation-and-validation of a promotion/prevention LIWC dictionary into another
language. Read this if multi-market ever becomes a requirement — it is the closest thing to a
worked recipe for what building a non-English dictionary actually costs, and it will confirm the
`BRAND_VOICE_CAPABILITIES.md` §3.1 judgment that this is a multi-year undertaking.

---

## 2. My own error, corrected: the Xu et al. paper is REAL and was already sourced

I initially reported that this citation "could not be found" after three OpenAlex searches on
descriptive phrasings, and moved to strike it. **That was my mistake, and it was a bad one — I
nearly discarded the project's single most relevant paper.**

The paper is:

> **Xu, A., Liu, H., Gou, L., Akkiraju, R., Mahmud, J., Sinha, V. S., Hu, Y. & Qiao, M.,
> "Predicting Perceived Brand Personality with Social Media", *Proceedings of the International
> AAAI Conference on Web and Social Media* (ICWSM), doi:10.1609/icwsm.v10i1.14733. Open access.**

Verified by resolving the DOI directly against OpenAlex. And it was **already fully sourced inside
this project**: `research/verify-construct-mapping.md` §0 records the adversarial verifier
downloading the PDF from `ojs.aaai.org` (757,494 bytes), extracting it with `pdftotext -layout`, and
reading Figures 1/3/4 from pages 5–8, quoting verbatim:

> "Post-hoc tests between paired factors showed that R2 values predicted from Official Announcement
> factor were significantly lower than from User Imagery and Employee Imagery factors (p < 0.01)."

`research/09-completeness-critique.md` §1.1 had *already flagged* that the deliverables were
under-crediting this — "the sourcing is fine; the deliverables' hedging is what is wrong, and it is
wrong in the direction of weakening a finding that should be strengthened." I failed to act on that
and then compounded it by concluding the paper did not exist.

**Two lessons worth recording.** First, keyword search on a *description* of a finding is a weak test
for a paper's existence; resolving a DOI or searching the exact title is the reliable one. A
null result from descriptive search is not evidence of absence. Second, the project's own research
base is the first place to look before declaring something unverified — the answer was already in it.

### What the paper actually establishes

- n = 219 brands, 10,950 survey responses; brand-authored channel was 680,056 tweets averaging
  **14.0 words**
- **Official Announcement (the brand's own copy) R² ≈ 0.10, significantly lower than User Imagery
  and Employee Imagery (each ≈ 0.25), p < 0.01**
- Per-trait R² 0.18–0.67, average 0.42; `honest` the weakest at R² = 0.18
- Published coefficients linking specific features to traits: sport words → masculine β = 0.38;
  **prepositions → Competence β = 0.16** (the latter is direct support for our formality axis)

**Correctly stated, the risk is sharper than I had it:** the one study that measured this found a
brand's own copy *is* predictive of perceived personality, but is the **weakest** of the three
signals available — and that was measured on 14-word tweets, not long-form web copy. Whether
long-form does better is untested. That is the open question, and it is now precisely framed rather
than vague.

**Also worth noting what the paper does NOT undermine:** it is evidence that brand copy carries
*some* signal (R² ≈ 0.10 is not zero) and it supplies published coefficients for features we already
ship. It is a caution about ceiling, not a refutation of the premise.

---

## 3. Net changes to the reading list

**Add:** Cruz/Leonhardt/Pezzuti 2017 (§1.1) to the marketing-linguistics tier — it strengthens the
pronoun profile, our cheapest well-evidenced feature. Ordenes et al. 2018 (§1.3). Ponizovskiy et al.
2020 (§1.4) as the method exemplar and validity-ceiling corroboration.

**Add with a licensing flag:** Rocklage et al. 2018 Evaluative Lexicon (§1.2) — potentially the best
available substitute for LIWC's affect categories, validated on the right register, but **terms
unresolved.**

**Add to the avoid-without-permission list:** Personal Values Dictionary (CC BY-**NC**).

**Remove:** the Xu et al. 2016 citation.

---

## 4. What to ask a web-search-capable researcher

Ordered by value. Each is phrased so the answer is checkable.

1. **Does any peer-reviewed study test whether a brand's own published copy predicts independently
   measured brand-voice or brand-personality perception?** Report effect sizes and the unit of
   analysis. If the answer is no, say so — a documented absence is the finding, and it means the
   product's premise is untested rather than disproven. *(Highest value: this gates everything.)*
2. **Current licensing terms for the Evaluative Lexicon 2.0** (evaluativelexicon.com →
   lexicalsuite.com, 403 to bots). Is the wordlist free for commercial use, is registration
   required, what is the word count? *(Blocks adoption of the best affect-category candidate.)*
3. **Pietraszkiewicz et al. (2019) agency/communion dictionary — the per-category correlations
   against LIWC.** Flagged in [10-lexicon-distillation.md](10-lexicon-distillation.md) §5.2 as the
   highest-value unclosed gap. Closed access; needs the actual table.
4. **Written licensing status of Brysbaert, Warriner & Kuperman (2014) concreteness norms for
   commercial embedding.** Currently "no explicit grant." This is the single highest-value metric
   per Packard & Berger, so a definitive answer changes the metric set.
5. **Any published per-category correlation between an open lexicon and LIWC on
   marketing/advertising copy specifically** — as opposed to Empath's r≈0.90 on its own corpus. Our
   own measurement found Empath fails on brand copy, so a domain-matched figure would be decisive.
6. **Has anyone published a validated formula, or a reimplementation with reported agreement, for
   LIWC's Clout or Authentic?** We concluded no. A negative confirmation from a broader search would
   let us state the refusal more strongly.
7. **Practitioner-side evidence on which brand-voice attributes buyers actually ask to be
   measured** — content-strategy surveys, Acrolinx/Writer published methodology, analyst reports.
   Our metric set is derived from what is measurable, not from demand.

---

## Sources

- OpenAlex REST API (`api.openalex.org/works`), multiple queries, 2026-08-03
- https://pubmed.ncbi.nlm.nih.gov/29052167 (Evaluative Lexicon 2.0)
- https://journals.sagepub.com/doi/pdf/10.1002/per.2294 (Personal Values Dictionary, extracted with
  `pdftotext -layout`)
- Redirect chain `evaluativelexicon.com` → `lexicalsuite.com` (403), checked with `curl -sIL`
