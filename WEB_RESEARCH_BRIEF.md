# Brief for the Web Researcher

**What this is:** a prioritised list of questions we could not close without web search, mined from
~4,200 lines of internal research notes. Full catalogues in `research/_gaps-*.md` (six files).

**Read this framing first — it changes how you should work.**

1. **A documented ABSENCE is a valid, valuable answer.** "No such study exists" changes what we are
   allowed to claim just as much as finding one does. Please do not pad a null result into a
   maybe. Say "I searched X, Y, Z and found nothing" and we will treat that as a finding.
2. **We need primary sources with numbers.** Effect sizes, sample sizes, exact licence clauses
   quoted verbatim. Not summaries, not secondary citations, not "studies suggest".
3. **Paywalls: just flag them.** If something needs institutional access, say so and stop — Valentin
   will retrieve it. Don't burn time on workarounds. Several items below are known-paywalled and
   marked **[PAYWALLED]**.
4. **Do NOT research these** (settled decisions, asking would waste your time):
   - Anything about buying, pricing, or evaluating a LIWC licence. Decided: we will not license.
   - Anything about matching LIWC numerically. Decided: never claimed.
   - Reverse-engineering `Clout`, `Authentic` or `Tone`. Decided: refused as metrics.
   - Locating leaked LIWC dictionary files. We will not use them under any circumstances.

**Context in three sentences.** We are building a brand voice analysis tool with no LIWC dependency,
because the LIWC-22 EULA forbids products built around it. We ship the Categorical-Dynamic Index
(formality, from an open-access CC-BY paper), closed-class function-word rates, punctuation rates,
spaCy dependency-parse features (passive/imperative/modality), readability, and hand-authored
part-of-speech-aware stance categories. We already have LIWC's openly published norm table (117
variables × 16 register corpora, means and SDs) and use it only as interpretable register anchors.

---

## TIER 1 — Blocks the build

### 1. Does a brand's own long-form copy predict perceived brand voice better than R² ≈ 0.10?

**This is the single most important question. It is the product's premise.**

The one study that ran this experiment is **Xu, Liu, Gou, Akkiraju, Mahmud, Sinha, Hu & Qiao,
"Predicting Perceived Brand Personality with Social Media", ICWSM, doi:10.1609/icwsm.v10i1.14733**
(open access — we have read it). n = 219 brands, 10,950 survey responses. The brand's *own* copy
("Official Announcement" channel) reached **R² ≈ 0.10 and was significantly the weakest of three
signals** (user imagery and employee imagery ≈ 0.25 each, p < 0.01). Critically, their brand channel
was 680,056 tweets averaging **14.0 words** — far below every reliability threshold we computed.

**Find:** any study that (a) measures brand personality or brand voice perception on a validated
scale, (b) independently measures stylometric or dictionary features of that same brand's *long-form*
copy, and (c) reports the correlation. Beyond Xu et al.

**Why it matters:** if long-form copy does no better than R² ≈ 0.10, the distributional half of the
product is measuring something that does not predict perception, and we should ship the rules layer
only.

**Already tried:** three OpenAlex searches on descriptive phrasings; found nothing beyond Xu.
**Good answer looks like:** a citation with R² or r and a sample size, or a clear "no such study
exists."

### 2. Concreteness norms — is commercial use permitted?

**Brysbaert, Warriner & Kuperman, "Concreteness ratings for 40 thousand generally known English word
lemmas", *Behavior Research Methods*, doi:10.3758/s13428-013-0403-5** (note: **2013**, not 2014 as
often cited). **[PAYWALLED — Springer 303s to a login.]**

**Find:** any explicit licence, terms of use, or permission statement attached to the *dataset*
(not the paper). Check the paper's availability statement, the supplementary materials, Brysbaert's
lab page at Ghent, and any OSF deposit. Is written permission required for commercial embedding, and
who grants it?

**Why it matters:** per Packard & Berger (2021, *JCR* 47(5)), concrete language raises satisfaction,
purchase intention *and actual purchase* — this is the single most business-relevant metric we have,
and the only one with a marketing-outcome validation rather than a psychology one. If it cannot be
licensed, we lose our strongest feature.

**Note:** the paper is "bronze" open access — free to read, **no open licence**. Free-to-read and
free-to-embed are different questions; that distinction is the whole issue here.

### 3. LIWC-22's tokenization: what counts as one word?

**Find:** any published statement of LIWC-22's tokenization rules. Specifically: are contractions
("don't") one token or two? Are hyphenated compounds ("state-of-the-art") one word or four? Do URLs,
hashtags, @mentions, numerals and emoji count toward the word denominator?

**Why it matters:** every LIWC variable is a *percentage of total words*, so the denominator
definition determines every number in the published norm table we use as register anchors. We measured
that tokenization choice alone moves `BigWords` by **13.97 percentage points** — two to five
between-register standard deviations. If we cannot match LIWC's denominator convention, our anchors
are systematically offset and we must say so.

**Known partial answer:** Receptiviti's FAQ states "10,000" is one word in the API but two in the
desktop version — so the two official products already disagree. We want the fuller rule set.
**Already tried:** the LIWC-22 manual (silent on this), liwc.app help pages.

### 4. The norm table contradicts the manual by a factor of four

Our two sources for the same corpus disagree: **Conversations words-per-sentence is 21.51 in the
published norms workbook but 5.77 in the manual's Table 3.** Both cannot be right.

**Find:** an erratum, corrigendum, revised manual, or any acknowledgement of this discrepancy. Also
check whether a newer manual edition exists.

**Why it matters:** words-per-sentence is a headline metric and an input to the formality index. We
currently do not know which of our two anchor sources to trust for it.

---

## TIER 2 — Changes the design

### 5. The Big Two dictionaries — per-category correlations against LIWC

**Pietraszkiewicz, Formanowicz, Gustafsson Sendén, Boyd, Sikström & Sczesny (2019), "The big two
dictionaries: Capturing agency and communion in natural language", *European Journal of Social
Psychology* 49(5):871–887, doi:10.1002/ejsp.2561.** **[PAYWALLED — Wiley; Lund repository has
metadata only, no PDF.]**

**Find:** the Study 2 per-category correlation table against LIWC categories; whether the
dictionaries are distributed (supplementary materials, OSF) and under what terms; and the Study 4
results, which apply the dictionaries to **advertisements** — our register.

**Why it matters:** this is the closest thing to a validated, published, LIWC-comparable dictionary
built by an independent team — and **Ryan Boyd, LIWC's own developer, is a co-author**, which makes
the LIWC comparison authoritative rather than third-party. Its convergent/discriminant validity
numbers would calibrate what agreement we could realistically expect from our own hand-authored
categories. The advertisement application is the only register-matched validation we have found
anywhere.

### 6. Evaluative Lexicon 2.0 — current licensing

**Rocklage, Rucker & Nordgren (2018), *Behavior Research Methods* 50(4):1327–1344,
doi:10.3758/s13428-017-0975-6** (open access). The paper says the wordlist and norms are free at
`www.evaluativelexicon.com` — but that domain now **302-redirects to `lexicalsuite.com`, which
returns HTTP 403** to automated requests.

**Find:** the current terms. Is it free for commercial use? Registration required? What is the word
count? Is there a successor resource?

**Why it matters:** it measures emotionality, extremity and valence, built from **9 million online
reviews plus 1,500+ human judges** and validated on a separate 5.7 million reviews, benchmarked
directly against LIWC and Warriner. It is the best candidate we have found to fill our affect-category
gap, and it was validated on *reviews* — commercial evaluative language, much closer to our register
than LIWC's essays and blogs.

### 7. Is there a published overdispersion (design effect) factor for word-category rates in text?

We derived **K = 1.26** empirically from LIWC's own data (their Yelp corpus is 1,000 reviews fixed at
exactly 100 words, which holds length constant and gives the observed standard deviation directly).
Every length threshold in the product scales with this number.

**Find:** any published design-effect, overdispersion, or intraclass-correlation estimate for
word-category or function-word rates in text. Also: any published intraclass correlation for
between-document variance *within* one author or organisation.

**Why it matters:** K sets every minimum-corpus threshold we enforce. A published figure would let us
cite rather than assert, and would tell us whether 1.26 generalises beyond restaurant reviews.

### 8. Language Style Matching — the primary formula and category list

**Find:** the canonical LSM formula and the exact list of function-word categories it uses, from a
primary source (Ireland & Pennebaker 2010 is the usual citation). Also any published distribution of
LSM scores on real text — do they compress near the ceiling, and what counts as a meaningful
difference?

**Why it matters:** LSM is the most natural formalisation of "does this copy sound like our brand",
which is the product's core question. We have not been able to state the formula precisely enough to
implement, and without a calibration distribution we could not interpret a score.

### 9. Pavlick & Tetreault (2016) — per-genre inter-rater σ and the length-decay curve

**doi:10.1162/tacl_a_00083**, TACL 4:61–74, **diamond open access** — freely available, and the
dataset is mirrored on HuggingFace as `osyvokon/pavlick-formality-scores` (**CC BY 3.0**; note our
notes said 4.0, which appears wrong).

**Find:** the per-genre inter-rater standard deviations, and whether the paper reports how
rating reliability or model correlation degrades with sentence length.

**Why it matters:** this is our formality validation corpus and it replaces a human panel study. The
σ values give us a published human noise floor to set our drift budget against, and the length-decay
relationship is the only empirical answer to "at what length does formality stop being measurable" —
a question our arithmetic can only bound.

### 10. Open lexicon licences we could not settle

For each, find the **upstream** grant — the licence the original author attached, not what a
redistributor or a package sidebar says:

| Resource | What is unresolved |
|---|---|
| **LabMT** (Dodds et al. 2011) | Is CC BY 3.0 attached to the *wordlist data* or only to the paper? |
| **Bing Liu opinion lexicon** | Is the CC BY 4.0 an upstream grant or an NLTK packaging annotation? |
| **SentiWordNet** | CC BY-SA 3.0 or 4.0 — and does ShareAlike reach a derived per-word table we ship? |
| **AFINN** | Apache-2.0 was read off a repo sidebar, not a LICENSE file |
| **WordNet** (Princeton) | Licence full text was never retrievable (403) |
| **MPQA subjectivity** | The GPL grant exists only on a dead website |
| **General Inquirer** | Licence text sits behind an `.edu`-gated download; host appears dead |
| **NRC family** (EmoLex, VAD) | What does a commercial licence actually cost and grant? |

**Why it matters:** these are the candidate substitutes for LIWC's affect categories. "Free for
research" is not "free for a paid product", and that distinction has already disqualified several
resources here.

### 11. The sleeper legal question: LLM terms and authored lexicons

**Find:** do the current terms of service of major LLM providers permit using model output to build a
lexicon that ships inside a commercial product?

**Why it matters:** we plan to use an LLM at *build time* to help author stance-category word lists
(never in the scoring path). If provider terms restrict commercial use of derived artifacts, we would
have recreated the exact vendor-output-restriction problem we are escaping by not licensing LIWC.
This is the one legal question that could invalidate our lexicon-authoring plan.

### 12. Effect sizes we relayed but could not verify

Each of these appears in our notes as a claimed empirical link between a linguistic feature and a
marketing outcome, without a verified effect size. **[Several are PAYWALLED.]**

- **Cruz, Leonhardt & Pezzuti (2017)**, doi:10.1016/j.intmar.2017.05.001 — second-person pronouns and
  brand attitude. *Directly relevant: second-person rate is one of our cheapest metrics.*
- **Humphreys & Wang (2018)**, *JCR* — the six-stage dictionary-construction procedure and the
  construct-validity protocol. **This is a methodology touchstone; we want the actual protocol.**
- **Berger & Milkman (2012)** — how arousal was operationalised, and with which lexicon.
- **Kronrod & Danziger (2013)** — how figurative language was detected computationally.
- **Meire, Coussement, De Caigny & Hoornaert (2022)** — whole paper.
- **Grieve (2007)**, doi:10.1093/llc/fqm020 — which of the 39 measurement types actually performed
  best for authorship attribution.

**Why it matters:** each either supports or removes a metric from our set, and we currently cite
several of them on trust.

---

## TIER 3 — Worth knowing

13. **Is there a spaCy 4.x**, and what is Explosion's stated maintenance commitment for 3.8.x? (We
    pin 3.8.14.) Also: published POS/morphology/lemma accuracies for `en_core_web_sm` 3.8.0, and what
    accuracy cost comes from modifying the infix rule to keep hyphenated compounds whole.
14. **Hunter & Grant (2025)**, doi:10.1016/j.acorp.2025.100118 (open access) — *which* categories hit
    49.6% precision and 41.7% recall? We have the headline figures but not the per-category detail.
15. **Does LIWC-22 match Unicode emoji**, and do emoji count toward the word denominator?
16. **How does LIWC-22 delimit sentences?** Needed to interpret its words-per-sentence norms.
17. **Category counts**: is 117 authoritative? Where do the commonly cited "94" and "102" come from?
18. **Is there a LIWC version newer than LIWC-22**, with a newer published norm table?
19. **`allure`** is LIWC's only advertising-derived category. Is its source citation real, and has
    anyone validated it? *(Potentially interesting given our register.)*
20. **Krippendorff's α** — is ≥ 0.80 the right gate for our design, and is α even the right
    coefficient for continuous ratings by varying rater sets?
21. **Published minimum-length guidance for MATTR, MTLD and readability indices**, and the right
    window size for MATTR.
22. **Practitioner demand evidence**: which brand-voice attributes do buyers actually ask to have
    measured? Content-strategy surveys, published Acrolinx or Writer methodology, analyst reports.
    *Our metric set is derived from what is measurable, not from what is demanded — that is a real
    gap and no amount of literature closes it.*
23. **Is "LIWC" a registered trademark**, in which classes and jurisdictions? (We never use the name
    in output, but marketing copy should be checked.)

---

## What we already know — please don't re-research

- **The Categorical-Dynamic Index formula.** Published verbatim in Pennebaker, Chung, Frazee,
  Lavergne & Beaver (2014), *PLoS ONE* 9(12):e115844, open access CC-BY. Eight terms, unit weights,
  `+30` added to raw word percentages, and the paper reports r = .98 between the additive and
  factor-score forms. Verified from the live article.
- **LIWC's norm table is published openly** — 117 variables × 16 register corpora with means and SDs,
  linked from the manual's page 15, no paywall. We have it.
- **The four summary variables are vendor-declared non-transparent.** Only `Analytic` has a published
  formula (the CDI above). `Clout`, `Authentic` and `Tone` do not, and we refuse all four as names.
- **The EULA and Receptiviti terms.** Retrieved and quoted. Decision is final: no licence.
- **Feist v. Rural Telephone** — compilation copyright "is thin"; a later compiler "remains free to
  use the facts" absent the same selection and arrangement. Verified against the full opinion.
- **Empath fails on brand copy.** We installed and tested it: "ship world-class experiences" scores
  as `beach`/`sailing`/`ocean`, "cloud infrastructure" as `weather`, "great design" as `deception`.
  Nine years unmaintained. Do not suggest it.
- **Garten et al. (2018)**, doi:10.3758/s13428-017-0875-9, open access — a 4-word seed set beat the
  full LIWC positive/negative dictionaries (F1 0.763 vs 0.658); performance peaks around 30 words then
  declines. We have this and it shapes our lexicon design.

**Two citation corrections we already made, so you see the right versions:**
- The Warriner valence/arousal/dominance norms are **doi:10.3758/s13428-012-0314-x (2013)**. The DOI
  `10.3758/s13428-012-0210-4` is often mis-cited for them but resolves to Kuperman et al.'s
  *age-of-acquisition* norms — a different construct. Verified against Crossref.
- LIWC precision/recall figures (49.6% / 41.7%) are from **Hunter & Grant (2025), *Applied Corpus
  Linguistics* 5(1):100118, doi:10.1016/j.acorp.2025.100118**, open access. A widely circulated
  attribution to "Struthers et al. 2025, Forensic Science International" refers to a paper that does
  not exist (Crossref returns zero results).
- Brysbaert concreteness is **2013**, not 2014, despite the common citation.

---

## Condensed version — paste this into a chat

> I need help closing research gaps for a brand voice analysis tool. Ground rules: a documented
> absence ("no such study exists") is a valuable answer, please don't pad. I need primary sources
> with actual numbers — effect sizes, sample sizes, licence clauses quoted verbatim. If something is
> paywalled, just flag it and move on. Please do NOT research LIWC licence pricing, ways to match
> LIWC numerically, or leaked dictionary files.
>
> **Highest priority:**
>
> 1. Does any study measure brand-voice or brand-personality *perception* on a validated scale,
>    independently measure stylometric features of that brand's *long-form* copy, and report the
>    correlation? The only one I know is Xu et al., ICWSM, doi:10.1609/icwsm.v10i1.14733, which found
>    R² ≈ 0.10 for brand-authored copy — but on 14-word tweets. Anything on long-form?
> 2. Brysbaert, Warriner & Kuperman concreteness norms (doi:10.3758/s13428-013-0403-5, 2013): is
>    there any explicit licence or terms-of-use for the *dataset*, and is commercial embedding
>    permitted? Check the paper, supplementary materials, the Ghent lab page, and OSF.
> 3. LIWC-22 tokenization: any published statement of what counts as one "word" in its denominator —
>    contractions, hyphenated compounds, URLs, emoji, numerals?
> 4. Pietraszkiewicz et al. 2019, "The big two dictionaries", doi:10.1002/ejsp.2561 (paywalled): the
>    Study 2 per-category correlations against LIWC, whether the dictionaries are distributed and
>    under what terms, and the Study 4 results on advertisements.
> 5. Evaluative Lexicon 2.0 (Rocklage et al. 2018, doi:10.3758/s13428-017-0975-6): current licensing
>    terms. evaluativelexicon.com now redirects to lexicalsuite.com and 403s. Free for commercial
>    use? Word count?
> 6. Any published overdispersion / design-effect factor for word-category rates in text, or an
>    intraclass correlation for between-document variance within one author?
> 7. Language Style Matching: the exact formula and the function-word category list it uses, from a
>    primary source — plus any published distribution of LSM scores on real text.
> 8. Do current LLM provider terms of service permit using model output to build a word list that
>    ships inside a commercial product?
> 9. Upstream licence grants (not repackager annotations) for: LabMT, Bing Liu opinion lexicon,
>    SentiWordNet, AFINN, WordNet, MPQA, General Inquirer, NRC EmoLex/VAD. Which permit commercial
>    use?
> 10. Verified effect sizes for: Cruz, Leonhardt & Pezzuti 2017 (doi:10.1016/j.intmar.2017.05.001,
>     second-person pronouns → brand attitude) and Humphreys & Wang 2018 in JCR (their six-stage
>     dictionary-construction and construct-validity protocol).
