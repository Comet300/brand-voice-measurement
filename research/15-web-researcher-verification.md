# Verification of the External Web Researcher's Findings

Source: `<HOME>/Downloads/compass_artifact_wf-3d3d0452-fa0a-524a-a2bd-15158c3a950b_text_markdown.md`,
delivered 2026-08-03 in response to `WEB_RESEARCH_BRIEF.md`.

**Overall: high-quality work with excellent discipline.** It respected the ground rules — stopped on
paywalls, reported documented absences explicitly rather than padding, and disclosed its own budget
exhaustion. It closed four questions cleanly, corrected three of our licence entries, and produced
one finding that would remove a shipped metric. Below: what I verified, what I corrected, and what
changes in our design.

---

## 1. The single most consequential claim — and it is MISATTRIBUTED

### The claim

Tier 1 #2, stated as a hard stop and repeated in the TL;DR and Stage 1 recommendations:

> "The dataset's own distribution page at the authors' lab (Center for Reading Research, Ghent
> University, **crr.ugent.be/archives/1330**) states verbatim: *'This work is licensed under a
> Creative Commons Attribution-NonCommercial-NoDerivs 3.0 Unported License.'* This is attached to the
> DATA (the Excel/txt ratings files and trial-level data), not merely the paper."

Its recommendation: "**Remove Brysbaert concreteness norms from the commercial build.** … The posted
license is CC BY-NC-ND 3.0 — non-commercial AND no-derivatives; unambiguous."

### What I found

I retrieved the archived page directly (`http://web.archive.org/web/20130926114436id_/http://crr.ugent.be:80/archives/1330`,
HTTP 200, 16,579 bytes — the live URL now 404s because the CRR site is "under reconstruction").

**That page contains no Creative Commons statement at all.** Zero hits for `NonCommercial`,
`NoDeriv`, `Creative Commons`, `licensed under`, or `creativecommons` anywhere in the HTML. Its full
text is a short announcement:

> "Concreteness ratings for 40 thousand English lemmas — We have collected concreteness ratings for
> 40 thousand English lemma words with Amazon Mechanical Turk. … Your find the ratings here (Excel
> file) and here (txt file)."

The footer reads only "© 2013 Powered by WordPress."

### But the licence text is real — on a different page

Testing sibling dataset pages, `crr.ugent.be/archives/1003` **does** carry it, verbatim and with the
CC badge image:

> "This work is licensed under a Creative Commons Attribution-NonCommercial-NoDerivs 3.0 Unported
> License (http://creativecommons.org/licenses/by-nc-nd/3.0/deed.en_US)"

That page's title is **"Affective ratings for nearly 14 thousand English words"** — i.e. the
**Warriner, Kuperman & Brysbaert (2013) valence/arousal/dominance norms**, not the concreteness
norms. Another sibling page I checked (`archives/1091`) carries no CC notice either, so the notice was
applied per-dataset rather than site-wide.

### Verdict, and it matters in both directions

| Dataset | Licence status |
|---|---|
| **Warriner VAD** (13,915 lemmas) | **CC BY-NC-ND 3.0 — CONFIRMED.** Non-commercial and no-derivatives. Genuinely unusable in a commercial product without written permission. |
| **Brysbaert concreteness** (40k lemmas) | **NO licence statement found.** Not "confirmed non-commercial" — genuinely *unstated*, which is where our notes already had it. |

So the researcher found a real CC BY-NC-ND 3.0 notice and attached it to the wrong dataset. The
error is understandable — same lab, same year, adjacent page IDs, overlapping author list — but the
consequence is not symmetric:

- **On concreteness, its recommendation is unsupported.** "Remove it from the build, the posted
  licence is unambiguous" is wrong; there is no posted licence. Our position is unchanged: **terms
  unstated, seek written permission from Ghent.** Still a blocker for shipping, but for the original
  reason, not a confirmed prohibition.
- **On Warriner VAD it hardens our position usefully.** We had it as "no explicit grant"; it is now
  **confirmed non-commercial AND no-derivatives**. Move it from "seek permission" to "do not use" —
  NoDerivatives is a harder bar than NonCommercial, because a per-word table extracted from the norms
  is arguably a derivative even with permission for commercial use.

**Practical note:** because the live CRR site is under reconstruction with no licence text anywhere,
and the historical notices lived on individual WordPress post pages now only in the Wayback Machine,
**the only reliable route for either dataset is emailing Marc Brysbaert directly**
(marc.brysbaert@ugent.be). That was already the recommendation; it is now the *only* route.

---

## 2. Findings I accept as closing a question

### 2.1 The premise gap — documented absence, well-supported

Tier 1 #1. Searched Google Scholar, OpenAlex, Semantic Scholar, arXiv, ResearchGate and six
publisher platforms, plus the reference lists of two systematic reviews, and found **no study beyond
Xu et al.** that jointly (a) measures perceived brand personality on a validated scale,
(b) independently extracts stylometric features of that brand's own long-form copy, and (c) reports
a correlation.

It also did the more valuable thing — checked the near misses and said why each fails:

- **Hu et al. (2019)**, *JMIS* 36(3):893–930, doi:10.1080/07421222.2019.1628908 — same team, same
  680,056-tweet dataset. Derivative, not independent replication.
- **Roy et al. (2021)**, *ACM TWEB* 15(2), doi:10.1145/3450445 — ~300K web pages from ~650
  Fortune-1000 firms with LIWC + readability on brand-own copy, but ground truth is tagged *from* the
  text. **Worth reading anyway:** it is the closest thing to our exact feature set on our exact
  register at scale.
- **Pamuksuz, Yun & Humphreys (2021)**, *J. Interactive Marketing*, doi:10.1016/j.intmar.2021.05.001
  — ground truth is human coders (inter-coder 0.89), not a consumer survey.
- **Pitt et al. (2007)** — 922-synonym DICTION dictionaries for Aaker's dimensions, measured from
  text.

It also caught a sampling detail we had wrong: per Pamuksuz et al., Xu's analyzable subset was
**118 brands with sufficient Twitter data** (of 125 originally included); the 219-brand /
10,950-response figures describe the broader survey. Our notes said "n = 219 brands" as though that
were the modelled sample. **Correct our figure.**

**Design consequence, and I agree with its framing:** position the tool as measuring *describable
style features*, not *predicting perception*. The predictive link is weak (R² ≈ 0.10) and rests on a
single study.

### 2.2 LIWC-22 tokenization — partially closed, and the answer is worse than we assumed

Tier 1 #3. Two verbatim primary statements retrieved:

- **Receptiviti API docs**: "the Receptiviti API separates words on hyphens and apostrophes, so for
  example, *he's our go-to guy* is six 'words' counted as *he s our go to guy*… it dissects the text
  into discrete components, such as *it's* becoming *it* and *s*."
- **Desktop LIWC manuals**: "When words start or end with hyphens, they are read by LIWC as part of
  the word. LIWC, for example, lists 'self-esteem' as a meaningful word." And contractions like
  "don't, won't, isn't, I'm, I'll" are single dictionary entries.

So the two official products tokenize **oppositely** on both hyphens and contractions — not merely on
the "10,000" edge case we already knew about. Also: LIWC counts emoticons as words, and counts
numerals like "$300" as a word. URL/@mention/emoji handling remains undocumented.

**This strengthens our position rather than weakening it.** We had said "our numbers are not LIWC
numbers." It now turns out **LIWC's own numbers are not LIWC's numbers** — the desktop app and the
API disagree at the denominator, so "matching LIWC" was never a well-defined target. Our published
register anchors come from the desktop-derived norm table, so the desktop convention (hyphens whole,
contractions single) is the one to document as our reference point.

### 2.3 Language Style Matching — formula obtained

Tier 2 #8. From Ireland & Pennebaker (2010), *JPSP* 99(3):549–571, doi:10.1037/a0020386, verbatim:

    LSM_preps = 1 − (|preps1 − preps2|) / (preps1 + preps2 + .0001)

Composite LSM is the mean of per-category scores. **Nine non-overlapping function-word categories:**
personal pronouns, impersonal pronouns, articles, prepositions, auxiliary verbs, high-frequency
adverbs, conjunctions, negations, quantifiers. Cronbach's α = .75, validated on 1,744 college
students.

**This is directly implementable and every input is a category we already compute.** The `.0001`
prevents division by zero on empty sets. The ceiling-compression question remains open — no published
distribution of real-text LSM scores was found — so we can compute it but cannot yet say what
difference is meaningful. Ship it as OBSERVED, not as an on-brand verdict, until calibrated.

### 2.4 LLM terms permit build-time lexicon authoring

Tier 2 #11, with verbatim quotes from both providers' commercial terms. Anthropic: customer "owns
its Outputs" and Anthropic "assigns to Customer its right, title and interest (if any) in and to
Outputs"; the restriction targets building "a competing product or service, including to train
competing AI models." OpenAI similarly restricts using output "to develop artificial intelligence
models that compete with OpenAI's products."

A static word list is not a competing AI model. **This clears the sleeper legal question and
validates the lexicon-authoring plan.** Keep build-time provenance logs and human review, and never
route provider output through the live scoring path.

### 2.5 Three licence corrections to our manifest — all accepted

| Resource | We had | Correct |
|---|---|---|
| **AFINN** | Apache-2.0 | **ODbL v1.0.** The Apache licence covers the Python *wrapper code*, not the wordlist data. Copyleft database licence — attribution plus keep-open-if-adapted. |
| **SentiWordNet** | CC BY-SA 3.0 or 4.0, unclear | **CC BY-SA 4.0**, commercial use *explicitly allowed* with attribution. But **ShareAlike propagates to a derived per-word table we ship** — a real design constraint, and a decision to make deliberately. |
| **Bing Liu opinion lexicon** | CC BY 4.0 (uncertain) | **Permission-based with attribution, no upstream CC grant.** The CC BY 4.0 was a third-party repackaging annotation, exactly as suspected. NLTK says only "Distributed with permission." |

Plus: **NRC EmoLex/VAD** are research-free but commercially available via "a perpetual commercial
licence for a nominal one-time fee" through the NRC virtual store — cheap and *available*, unlike
LIWC. No published price. Worth pursuing if we want affect categories.

### 2.6 Other clean closures

- **Evaluative Lexicon**: now rebranded "Lexical Suite" and **free for academic use only** — "if you
  are interested in using it for your business or for profit, please get in touch with me" (Matt
  Rocklage). Commercial terms are negotiable, unpriced. It has also gained a **Certainty Lexicon**
  (Rocklage, He, Rucker & Nordgren 2023, *JMR* 60(5):870–88) measuring confidence in an opinion —
  directly relevant to our `certainty` stance category. Note: "will not code a piece of text if it
  does not contain an LS word", i.e. accuracy over coverage.
- **Big Two dictionaries ARE distributed**: OSF at `https://osf.io/p7fzb/`, and a standardized
  version catalogued as **447 terms across 2 categories** (agency, communion) as
  `agency_communion.dic`. The Study 2 LIWC-correlation table stays paywalled. OSF reuse licence
  unconfirmed — check before embedding.
- **spaCy**: no 4.x exists; `en_core_web_sm-3.8.0` published accuracies are TOKEN_ACC 99.86,
  TAG_ACC 97.29, SENTS_F 90.68, DEP_UAS 91.77, DEP_LAS 89.92, ENTS_F 84.33. Our 3.8.14 pin is current.
- **LIWC sentence delimiting**: "based on the number of times that end-of-sentence markers are
  detected. These include all periods (.), question marks, and exclamation points" — with abbreviations
  like "Dr." miscounted as sentence ends unless periods are removed. **This confirms LIWC's WPS is
  naive**, which explains why our block-aware segmentation diverges from its norms and means our
  approach is *better*, not merely different. Worth stating explicitly.
- **Category counts reconciled**: 94 = LIWC2015 dictionary categories; 102 = LIWC-22 dictionary
  categories; **117 = full norm-table output width** (adds summary variables, WC/WPS, punctuation).
  All three are internally consistent and count different things. Our 117 stands for the norm table.
- **Lexical diversity thresholds** (Zenker & Kyle 2021, *Assessing Writing*): MATTR "maintains a high
  degree of stability across all text lengths"; plain TTR "not stable for any text length"; MTLD needs
  ≥100 tokens (Koizumi 2012); Bestgen (2023) recommends **MATTR window 50**. **Adopt: MATTR at window
  50, MTLD gated at ≥100 tokens, TTR never.**
- **Hunter & Grant**: headline confirmed verbatim; the per-category table needs a manual PDF download
  (Aston repo blocks bots). Study basis is small — **8 users, 266–405 words each**, from a
  white-nationalist forum. Worth noting the developer's rejoinder (pancakes.wtf, Jan 2025) argues LIWC
  deliberately trades recall for precision. Both facts temper how hard we lean on the 49.6%/41.7%
  figures.

---

## 3. Where it corrected us, and where it introduced a new uncertainty

**Pavlick licence — genuinely unresolved, and my own earlier note was also wrong.** The researcher
reports a cross-host discrepancy: transacl.org states CC BY 4.0, while the MIT Press hosted version
carries CC BY-NC-ND 4.0. And it flags that the HuggingFace mirror frames reuse via **dual citation**
(Pavlick & Tetreault *plus* Lahiri's SQUINKY corpus, since the news/blog data is redistributed) rather
than a clean CC tag — so my "CC BY 3.0, verified from the HF API" note reflects a metadata field, not
a settled grant.

**Correct position:** the licence governing the *redistributed dataset* is unresolved across three
hosts. For our use — internal measurement, never redistribution, never training a shipped model —
this is low risk, but it must not be described as settled. **Do not redistribute the dataset. Cite
both papers.**

---

## 4. Net changes to the design

**Immediate:**
1. **Warriner VAD → do not use.** Confirmed CC BY-NC-ND 3.0. NoDerivatives makes a shipped per-word
   table problematic even with commercial permission.
2. **Brysbaert concreteness → unchanged status, corrected reasoning.** No licence is posted; terms are
   unstated, not prohibitive. Email Ghent. Still blocked for shipping.
3. **AFINN → ODbL v1.0. SentiWordNet → CC BY-SA 4.0 with propagating ShareAlike. Bing Liu →
   permission-based, no CC.** Update the licence manifest.
4. **LSM → implement.** Formula and category list in hand; all nine inputs already computed. Report
   as OBSERVED pending a calibration distribution.
5. **MATTR at window 50; MTLD ≥100 tokens; never TTR.**
6. **Correct Xu's sample:** 118 brands with analyzable Twitter data, not 219.
7. **LLM-assisted lexicon authoring → cleared.** Proceed with provenance logging.

**Framing:** adopt the researcher's recommendation to present the tool as measuring describable style
features rather than predicting perception. Also add the finding that **the two official LIWC products
disagree on tokenization** — it retires "match LIWC" as a coherent goal, from the vendor's own docs.

**Still open:** a published overdispersion constant (its budget ran out before the corpus-linguistics
burstiness literature — Church & Gale, Katz's k-mixture — which is the right place to look); the
Pietraszkiewicz Study 2 table; per-category Hunter & Grant detail; practitioner demand evidence;
LIWC trademark status.

---

## 5. Assessment of the researcher's work

Genuinely good, and it followed the brief. It reported documented absences without padding, stopped on
paywalls as instructed, disclosed exactly where its budget ran out, and distinguished "not found this
session" from "confirmed negative" — a distinction most researchers blur.

The one substantive error is instructive: **it found a real licence and attached it to the wrong
dataset.** Same lab, same year, adjacent page IDs, overlapping authors. And it stated the conclusion
with maximum confidence — "unambiguous", a TL;DR hard stop, a Stage 1 recommendation to remove the
metric. Had we acted on it without checking, we would have dropped our highest-value feature for a
reason that does not exist, while continuing to use the dataset that *is* actually restricted.

**The general lesson, worth carrying:** a citation that resolves is not a citation that supports the
claim. This is the second instance in this project of the same failure mode — earlier,
`10.3758/s13428-012-0210-4` resolved cleanly but to a different paper than the one it was cited for.
Both times the error was silent, and both times the fix was to fetch the actual source and read it.

## Sources checked by me

- `http://web.archive.org/web/20130926114436id_/http://crr.ugent.be:80/archives/1330` — the
  concreteness page. HTTP 200. No CC statement.
- `http://web.archive.org/web/20130321060943id_/http://crr.ugent.be:80/archives/1003` — the affective
  (VAD) page. CC BY-NC-ND 3.0 present, with badge.
- `crr.ugent.be/archives/1091` — no CC statement (shows the notice was per-dataset, not site-wide).
- `https://crr.ugent.be/` live — under reconstruction, no licence text, points to the Wayback archive.
- Wayback CDX API for `crr.ugent.be*` to enumerate archived dataset pages.
