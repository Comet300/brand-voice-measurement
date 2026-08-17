# Can the LIWC-22 Dictionary Be Estimated or Distilled?

**Research date:** 2026-07-30
**Question:** LIWC-22 is unavailable to us (see [00-orchestrator-verified.md](00-orchestrator-verified.md) §9 and
[verify-licensing.md](verify-licensing.md)). Can we *induce* a substitute lexicon — from published
exemplars, from scored output, from embeddings, or from an LLM — and would that be lawful, technically
viable, and worth doing?

**Conventions**
- `[VERBATIM]` = exact quote from a source I opened in this session.
- `[COMPUTED]` = I derived it myself from a file I downloaded; command shown.
- `[INFERENCE]` = my reasoning, not a source claim.
- **UNKNOWN** = not established by any source I opened. I did not guess.

**Bottom line up front.** Distillation *from LIWC output* is contractually foreclosed and is also the
worst of the available options technically. Independent induction *without touching LIWC* is legally far
cleaner and is the only route worth considering — but the literature shows it converges on a
**small, seed-based, closed-class-anchored** design, not on a 12,000-entry clone. The single most
important number I found is not a success figure but a ceiling figure: **LIWC's own `posemo` correlates
r = 0.21 with human self-rated valence** (Kandala & Hoemann 2025, Table 1). We are not chasing a gold
standard. We are chasing an instrument whose own criterion validity, on spontaneous text, is weak.

> **ORCHESTRATOR CAVEAT on the r = 0.21 headline (added after verification).** I confirmed this
> paper's abstract from arXiv directly. Two qualifications the headline must carry, because
> without them the number is over-generalised:
>
> 1. **It is Belgian-Dutch/Flemish, not English.** LIWC's Dutch dictionary is a translation and is
>    not the LIWC-22 English instrument this project would be compared against. The r = 0.21 is
>    evidence about a *related* instrument in a *different, low-resource* language variant.
> 2. **Its own headline finding is that LLMs UNDERPERFORMED the dictionaries** — verbatim from the
>    abstract: "despite architectural advancements, the Dutch-tuned LLMs underperformed compared to
>    traditional methods, with Pattern showing superior performance." So it is not a paper about
>    dictionaries being weak relative to modern methods; it is a paper about *everything* being
>    weak against an author's own self-rated internal state.
>
> The load-bearing point survives both caveats, and the LIWC-22 manual states it independently for
> English: correlations between LIWC categories and self-reports "typically range from .05 to .40,
> averaging around ~.15 to ~.20" (manual p.14, verified in
> [00-orchestrator-verified.md](00-orchestrator-verified.md)). **Cite the manual for the English
> ceiling; cite Kandala & Hoemann only as corroboration, with the language noted.**

---

## 1. LEGAL: is distilling a lexicon from a proprietary tool's OUTPUT lawful?

I separate four questions that are routinely collapsed. Only the first is settled by documents we hold.

### 1.1 What the documents we already hold plainly say

This is the part that requires no legal judgment. It is on the face of the instruments, and it was
established in [verify-licensing.md](verify-licensing.md) §2 and §6.2 from live retrievals.

**(a) The LIWC-22 EULA forecloses deriving anything from the dictionary.** `[VERBATIM]`:

> "You are not allowed to modify, reverse engineer, decompile, disassemble **or use for any derivative
> works** the LIWC program **or any of the LIWC components** for any purpose."

Two phrases do the work: "any of the LIWC components" (the EULA's own first sentence defines the
dictionaries as part of the program) and "for any purpose" (which removes the academic carve-out).
`[INFERENCE]` On its face this prohibits building our dictionary *out of* LIWC's word lists. It does not
need a copyright theory to bite — it is a promise not to do a thing.

**(b) But the EULA is silent on the output.** From [verify-licensing.md](verify-licensing.md) §2(8), the
verifier searched the full retrieved EULA text: the words "output", "score", "results" and "derivative
scoring" **do not appear**. `[INFERENCE]` So the EULA restricts the program, its components, the purpose
of use, and derivative works — but never claims rights in the numbers. This is a real gap, and it is the
gap a "distil from scores" proposal would try to walk through. It fails anyway, because generating those
scores commercially is prohibited upstream — you cannot lawfully get to the output in the first place.

**(c) Receptiviti's API terms close the output gap explicitly, and they name our exact plan.** This is
the decisive document, because the Receptiviti API is the *only* compliant route to genuine LIWC scores
(§9 of the verified file). `[VERBATIM]` from §3(h):

> "use the API ... to replicate or attempt to replace the user experience or functionality of the API,
> or otherwise deliver a service, or create software ... that are duplicative or a flow-through of the
> services of the API or that remove a person's or entity's (including Your) need for the API,
> including, without limitation, **by extracting and/or reusing heuristics, thresholds or other
> operational learnings from outputs (including Scores) generated through the API**"

And `[VERBATIM]` from §3(c):

> "you may not use the API, the Scores, or any other output of the API to train, fine-tune, supervise,
> reward, evaluate, or otherwise create or improve any Derivative Scoring System, nor to reduce or
> eliminate Your ongoing need to access the API for the generation of such Scores."

And the general prohibition, `[VERBATIM]`:

> "outputs of the API, including but not limited to Scores, may not be used in any manner that results
> in any model, system, process, workflow, policy, or operational decision-making capability being able
> to produce substantially similar classifications, outcomes, or actions ... **where such use reduces
> or eliminates your functional reliance on the API**, regardless of whether such capability is
> achieved through direct training on the outputs, indirect use during evaluation, or any other
> analytical or operational use."

`[INFERENCE]` Read those three together and the answer to the brief's question (a) is unambiguous: **yes,
these terms specifically prohibit deriving a substitute from scores.** "Indirect use during evaluation"
even forecloses the weaker version of the plan — using LIWC scores merely to *check* our own lexicon.
The clause was drafted against exactly this manoeuvre. Note also §3(i) prohibits retaining benchmark
analyses of the API, which reaches internal comparison documents.

**Therefore, the narrow conclusion is documentary, not legal:** any plan whose steps include "obtain LIWC
scores, then build something from them" breaches an express contractual term, on the plain text, whatever
the copyright position turns out to be. There is no version of score-based distillation that survives
this. That disposes of the question the brief actually asks.

### 1.2 Is a word list copyrightable at all? — the *different* question

This matters only for the *other* strategy: independent induction that never touches LIWC. It is worth
getting right, because it is the difference between "we may build our own lexicon freely" and "we may
not".

**Status: the core is verified; the analogous case law is not.** I verified Feist, §102(b) and the EU
Directive myself against primary sources. The taxonomy and clean-room cases named below were **not**
verified — see the ledger at §5.2 before relying on any of them.

**The Feist standard (US).** Feist Publications, Inc. v. Rural Telephone Service Co., 499 U.S. 340
(1991). **I verified this myself** against the opinion text at
`https://www.law.cornell.edu/supremecourt/text/499/340` (fetched, de-tagged and grepped locally). All
quotes below are `[VERBATIM]` from that retrieval.

**(i) Facts are not copyrightable.**
> "The most fundamental axiom of copyright law is that '[n]o author may copyright his ideas or the facts
> he narrates.'" (quoting Harper & Row v. Nation Enterprises, 471 U.S. 539, 556)

> "Since facts do not owe their origin to an act of authorship, they are not original and, thus, are not
> copyrightable."

> "Section 102(b) is universally understood to prohibit any copyright in facts."

**(ii) The originality standard — "a modicum of creativity".**
> "The constitutional requirement necessitates independent creation plus a modicum of creativity."

> "Original, as the term is used in copyright, means only that the work was independently created by the
> author (as opposed to copied from other works), and that it possesses at least some minimal degree of
> creativity."

> "To be sure, the requisite level of creativity is extremely low; even a slight amount will suffice."

And the point that matters most for an *induced* lexicon:
> "Originality does not signify novelty; a work may be original even though it closely resembles other
> works so long as the similarity is fortuitous, not the result of copying. To illustrate, assume that two
> poets, each ignorant of the other, compose identical poems. Neither work is novel, yet both are original
> and, hence, copyrightable."

**(iii) "Sweat of the brow" is rejected.**
> "The 'sweat of the brow' doctrine had numerous flaws, the most glaring being that it extended copyright
> protection in a compilation beyond selection and arrangement—the compiler's original contributions—to
> the facts themselves."

> "'Sweat of the brow' courts thereby eschewed the most fundamental axiom of copyright law—that no one may
> copyright facts or ideas."

> "Without a doubt, the 'sweat of the brow' doctrine flouted basic copyright principles."

**(iv) What is protected in a compilation, and how thin it is.** The statutory test is tripartite —
`[VERBATIM]` "(1) the collection and assembly of pre-existing material, facts, or data; (2) the selection,
coordination, or arrangement of those materials; and (3) the creation, by virtue of the particular
selection, coordination, or arrangement, of an 'original' work of authorship." Then, decisively:

> "This inevitably means that the copyright in a factual compilation is thin. Notwithstanding a valid
> copyright, **a subsequent compiler remains free to use the facts contained in another's publication to
> aid in preparing a competing work, so long as the competing work does not feature the same selection and
> arrangement.**"

> "Even a compilation that is copyrightable receives only limited protection, for the copyright does not
> extend to facts contained in the compilation. § 103(b)."

> "This fact/expression dichotomy severely limits the scope of protection in fact-based works."

And the commentary the Court adopts, `[VERBATIM]`:
> "[N]o matter how much original authorship the work displays, the facts and ideas it exposes are free for
> the taking. . . . [T]he very same facts and ideas may be divorced from the context imposed by the author,
> and restated or reshuffled by second comers, even if the author was the first to discover the facts or to
> propose the ideas." (Ginsburg 1868)

**(v) 17 U.S.C. §102(b), verified at `https://www.law.cornell.edu/uscode/text/17/102`.** The exclusion, as
quoted inside the Feist opinion itself, `[VERBATIM]`:
> "In no case does copyright protection for an original work of authorship extend to any idea, procedure,
> process, system, method of operation, concept, principle, or discovery, regardless of the form in which
> it is described, explained, illustrated, or embodied in such work."

`[INFERENCE]` The passage in (iv) — "a subsequent compiler remains free to use the facts contained in
another's publication ... so long as the competing work does not feature the same selection and
arrangement" — is the most favourable authority in this document, and it maps almost exactly onto our
situation: we would be a subsequent compiler, using facts about English, producing a competing work with
a *different* selection. Note the express condition, though: **not the same selection and arrangement.**
That is the line. Wholesale reproduction of LIWC's category memberships would cross it; independent
induction that happens to overlap would not, per the "two poets" principle in (ii).

`[INFERENCE]` The counter-argument a rights-holder would run: that LIWC's ~100-category scheme with
~12,000 curated assignments reflects far more creative selection than Rural's alphabetical white pages
(which failed because the selection `[VERBATIM]` "could not be more obvious"), so the compilation
copyright, while thin, is real. That is very likely correct. It does not defeat independent induction, but
it does mean *copying* is not an option, and it is why the seeds-from-Table-2 route matters.

`[INFERENCE]` Applied to a lexicon, this cuts both ways and the split matters:
- The *fact* that the English word "afraid" expresses anxiety is not ownable by anyone. Neither is the
  *idea* of an anxiety category.
- LIWC's *particular selection* of ~12,000 entries into ~100 categories is plausibly an original
  selection — it was made by human judges exercising editorial judgment (the manual documents a 2-of-3
  judge protocol; see §3.1). Verbatim wholesale copying of that selection is the risky act.
- Building our own category from our own seeds and our own corpus is the low-risk act, *even if the
  resulting word list substantially overlaps*, because the overlap arises from the shared underlying
  facts of English rather than from copying the selection.

**This distinction is doing a lot of load-bearing work and it is a question of law, not engineering.** The
proposition "a materially overlapping but independently derived word list does not infringe" is a
*plausible reading of Feist*, not a holding I can point to on lexicons specifically. My researcher found
no case on copyright in dictionaries or word lists (see §5). **Flag for counsel.**

**Taxonomies and classification systems.** The closest analogues to a *category scheme* (as opposed to
the word lists) are the taxonomy cases — American Dental Association v. Delta Dental, Practice
Management v. AMA, ATC Distribution v. Whatever It Takes. **I opened no source for any of these; they are
named as the line counsel should check and nothing more (§5.2).** What I did verify is **17 U.S.C.
§102(b)**, quoted in (v) below, which excludes any "idea, procedure, process, system, method of operation,
concept, principle, or discovery". `[INFERENCE]` A scoring *method* ("percentage of words in category X")
is a system and is therefore outside copyright's subject matter — a strong position resting on verified
statutory text rather than on case law I could not read, and the same basis on which Language Style
Matching is cleanly usable ([verify-licensing.md](verify-licensing.md) §8).

**EU database right.** Directive 96/9/EC. **I verified the articles myself** at
`https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A31996L0009`. `[VERBATIM]` fragments:

- **Art. 1(2), definition.** A database is "a collection of independent works, data or other materials
  arranged in a systematic or methodical way" and "individually accessible by electronic or other means."
  `[INFERENCE]` A `.dic` file plainly qualifies.
- **Art. 3(1), copyright limb.** Protection attaches where databases, "by reason of the selection or
  arrangement of their contents," "constitute the author's own intellectual creation shall be protected as
  such by copyright", and "No other criteria shall be applied". `[INFERENCE]` Note this is the same
  selection-and-arrangement concept as Feist, so the US analysis in (iv) above largely transfers to this
  limb.
- **Art. 7(1), the *sui generis* right.** It arises where there has been "qualitatively and/or
  quantitatively a substantial investment in either the obtaining, verification or presentation of the
  contents", and lets the maker "prevent extraction and/or re-utilization of the whole or of a substantial
  part", "evaluated qualitatively and/or quantitatively".
- **Art. 7(2), "extraction"** = "the permanent or temporary transfer of all or a substantial part of the
  contents of a database to another medium" "by any means or in any form."
- **Art. 7(5), the anti-salami clause.** "The repeated and systematic extraction and/or re-utilization of
  insubstantial parts of the contents of the database" is caught where it involves "acts which conflict
  with a normal exploitation of that database" or that "unreasonably prejudice the legitimate interests of
  the maker of the database shall not be permitted."

`[INFERENCE]` Three consequences. First, Art. 7(1) is a *separate* right from copyright: even if the word
lists failed the originality test, a database right could still subsist. This is the main reason the EU
analysis cannot be waved away by pointing at Feist. Second, Art. 7(5) forecloses the obvious workaround of
harvesting the dictionary in small pieces over time — that is exactly what "repeated and systematic
extraction of insubstantial parts" names. Third, the standard narrowing argument is the CJEU's
creation-versus-obtaining distinction (investment in *creating* data is not protected, only investment in
*obtaining, verifying or presenting* it) — associated with **British Horseracing Board v William Hill
(C-203/02)** and the **Fixtures Marketing** cases. **I did not open those judgments: the
creation/obtaining holding is UNVERIFIED by me and must be confirmed by counsel.** If it holds, a
dictionary whose entries were *generated* by the authors' own judgment looks more like creation than
obtaining, which would weaken a database-right claim — but that is a characterisation argument, not a
settled answer, and note Art. 7(1) expressly includes investment in "verification", which is precisely
what LIWC's three-judge rating rounds were.

Note the project already has an EU exposure problem from a different direction (the Receptiviti Restricted
Areas warranty, [verify-licensing.md](verify-licensing.md) §6.2(d)). **UNKNOWN:** whether the 2024 EU Data
Act amended the Database Directive in any way relevant here — I did not verify this.

### 1.3 Is "clean-room" reimplementation a recognised safe path?

**Partly — and critically, it is a defence to the wrong claim.** This is the most important legal nuance
in this document and the one most likely to be got wrong by an engineer reasoning from folklore.

Clean-room reverse engineering has real standing in US copyright law as applied to software
interoperability (the Sega/Connectix/Google-v-Oracle line — **I opened no source for any of these; see
§5.2**). But:

`[INFERENCE]` **A clean room answers a copyright claim. Our blocker is a contract.** The EULA and the
Receptiviti terms are promises. Fair use is a defence to infringement; it is not a defence to breach of
an agreement you accepted. So "we cleanly reimplemented it" does not answer "you promised not to create
derivative works of any LIWC component". The two claims pass each other in the night.

**The authority on this point — partially verified, and I want to be exact about how far.** The relevant
line is the enforceability-of-licence-terms cases, principally **ProCD, Inc. v. Zeidenberg**. I verified
the *citation* directly against the CourtListener search API: the Seventh Circuit decision is
**86 F.3d 1447 (7th Cir. 1996)**, decided 1996-06-20, reversing the district court at 908 F. Supp. 640
(W.D. Wis. 1996). That much is confirmed.

**I could NOT retrieve the opinion text.** CourtListener's opinion endpoint returned HTTP 401,
law.justia.com and openjurist.org returned HTTP 403, and the FindLaw URL I tried was a 404. A model-fetch
of the CourtListener page returned an unsourced from-memory paraphrase, which I am deliberately **not**
recording as a finding. **So the holding is UNVERIFIED by me.** What ProCD is generally cited for — that a
shrinkwrap licence can be an enforceable contract, and that a breach-of-contract claim is not preempted by
17 U.S.C. §301 because a contract creates rights only against the counterparty rather than against the
world — is the proposition that matters here, but **I did not read it in the opinion and it must be
confirmed by counsel before it appears in any decision document.** Likewise **Bowers v. Baystate
Technologies, 320 F.3d 1317 (Fed. Cir. 2003)**: cited for the enforceability of a contractual
no-reverse-engineering term notwithstanding fair use, but **UNVERIFIED — I opened no source for it.**

`[INFERENCE]` The reason I am willing to rely on the *structure* of the argument even with the citations
unverified is that it does not actually depend on them. §1.1 establishes the prohibition from the plain
text of instruments we hold. Whether or not a court would preempt those terms is a question that only
arises if we accept them — and the recommendation below is that we never do.

**The one configuration where clean-room reasoning genuinely helps us:** where we *never accept the
licence and never touch the artifact*. Independent creation is not a defence one pleads — it is the
absence of the act. `[INFERENCE]` Since we hold no LIWC licence and intend to hold none, we are not
parties to the EULA at all. Our exposure is therefore copyright/database-right on the artifact (§1.2),
not contract. **That is a much better position than a licensee's, and it argues strongly for never
buying a licence.** Purchasing one would convert a weak copyright question into a strong contract
prohibition. This is a genuinely counter-intuitive and decision-relevant point: *acquiring* LIWC would
make our legal position worse, not better.

**What Table 2 of the manual does and does not license.** The manual publishes 4 exemplar words per
category plus entry counts. `[INFERENCE]` Those exemplars are published by the vendor in a document
distributed without a click-through, and 4 words per category is de minimis as a matter of quantity.
Using them as *seed words* is the single most defensible starting point available — it is exactly the
"published exemplars and category definitions" path the brief asks about, it takes only facts and ideas,
and it takes no meaningful part of any selection. This is the strongest legal footing of any technical
route in this document. It is also, independently, what the methods literature says to do (§2.1, §2.3).
**Note carefully what this is not:** it is not permission to reconstruct the *remainder* of each
category and call the result LIWC.

### 1.4 ML/AI-specific precedent on distillation vs terms of service

See §5 for verified findings. The shape of the position, `[INFERENCE]` from what was verified:

- The anti-distillation clauses in major model providers' terms are **contract terms**, and the public
  disputes over them (e.g. the OpenAI/DeepSeek allegations of January 2025) were framed as **breach of
  terms**, not as copyright infringement. That is the same structural point as §1.3: the enforcement
  theory against distillation is contractual.
- There is no verified holding establishing that model or tool *outputs* attract copyright in the hands
  of the tool vendor. The US Copyright Office's human-authorship position points the other way for
  machine-generated material. `[INFERENCE]` This is *why* vendors write express contractual restrictions
  on output use — the property theory is weak, so they use promises instead. Receptiviti's §3(c)/(h) are
  a textbook example, and their existence is evidence that the vendor's lawyers did not think a bare
  property claim would suffice.
- CFAA/scraping authorities (hiQ v. LinkedIn, Van Buren) concern *access*, not copying or contract, and
  do not bear on our question. Do not cite them for this.

### 1.5 What is settled versus what needs counsel

**Settled by documents on their face (no legal opinion required):**
1. Deriving a lexicon *from LIWC's dictionary* breaches the EULA's derivative-works clause — if we are
   ever a licensee.
2. Deriving a substitute *from LIWC scores obtained via Receptiviti* breaches §3(c) and §3(h) expressly,
   including the weak form of merely evaluating against them.
3. Therefore **every score-based or dictionary-based distillation route is closed.** Not a grey area.
4. A scoring *method* is a system and is outside copyright's subject matter (§102(b)).

**Requires counsel (do not let an engineer decide these):**
1. Whether LIWC's selection of entries into categories attracts thin compilation copyright, and whether a
   materially overlapping but independently induced list would infringe it.
2. Whether the EU database right subsists in the LIWC dictionary, and whether our induction constitutes
   extraction of a substantial part.
3. Whether using the manual's published Table 2 exemplars as seeds is unproblematic (I believe it is
   clearly the most defensible route, but "I believe" is the operative phrase).
4. Whether an LLM's terms of service permit using its output to build a lexicon we then ship — this is a
   live constraint on §2.3 and it is *provider-specific*. It must be read against whichever model we use,
   and it is the same class of clause as Receptiviti's.

`[INFERENCE]` Item 4 deserves emphasis because it is the trap in the most attractive technical route. If
we generate a lexicon by prompting a commercial LLM, we may be reproducing the exact structural problem
we are trying to escape — building a product asset out of another vendor's restricted output. Check the
terms *before* generating, not after.

---

## 2. METHODS for lexicon induction without the source dictionary

Six families. For each: what it needs, what it produces, how it fails, and whether it can be made
POS-aware — the last being non-negotiable for us given the measured `ship`→{beach, sailing, ocean}
failure in [00f-empath-fails-on-brand-copy.md](00f-empath-fails-on-brand-copy.md).

### 2.1 Label propagation over embeddings — SentProp (Hamilton et al., EMNLP 2016)

Source: I downloaded the ACL Anthology PDF and extracted it myself
(`aclanthology.org/D16-1057.pdf` → local text; all quotes below are `[VERBATIM]` from my extraction).

**What it is.** `[VERBATIM]` "We combine domain-specific word embeddings with a label propagation
framework to induce accurate domain-specific sentiment lexicons using small sets of seed words,
achieving state-of-the-art performance competitive with approaches that rely on hand-curated resources."

**Inputs.** An unlabelled domain corpus, and **10 seed words per pole**. Table 1 lists them in full; for
Standard English the positive seeds are `[VERBATIM]` "good, lovely, excellent, fortunate, pleasant,
delightful, perfect, loved, love, happy". `[VERBATIM]` "The seed words were manually selected to be
context insensitive (without knowledge of the test lexicons)."

**Algorithm, precisely** (this level of detail matters because the implementation choices dominate the
results):
1. Build a PPMI matrix over co-occurrences: `[VERBATIM]` "smoothed variant of the positive pointwise
   mutual information", with `[VERBATIM]` "contexts of size four on each side and context-distribution
   smoothing with c = 0.75".
2. Truncated SVD, dimension 300, **discarding the singular values**: `[VERBATIM]` "Excluding the singular
   value weights, Σ, has been shown known to dramatically improve embedding quality".
3. Build a k-nearest-neighbour graph by cosine similarity, edge weights `arccos(−cos θ)`.
4. Random-walk label propagation from each seed set: `[VERBATIM]` "A word's polarity score for a seed set
   is proportional to the probability of a random walk from the seed set hitting that word", iterating
   `p(t+1) = βTp(t) + (1−β)s` to convergence.
5. Combine poles: `p̄P(wi) = pP(wi) / (pP(wi) + pN(wi))`, then standardise to zero mean, unit variance.
6. **Bootstrap for confidence** — this is the feature most worth stealing: `[VERBATIM]` "We bootstrap by
   running our propagation over B random equally-sized subsets of the positive and negative seed sets.
   Computing the standard deviation of the bootstrap-sampled polarity scores provides a measure of
   confidence". `[VERBATIM]` "We set B = 50 and used 7 words per random subset (full seed sets are size
   10)".

**Results achieved** (Table 2, `[VERBATIM]` transcription; AUC / ternary F1 / Kendall τ):

| Domain | Method | AUC | Ternary F1 | τ |
|---|---|---|---|---|
| Standard English (GoogleNews emb., vs General Inquirer) | SentProp | 90.6 | 58.6 | 0.44 |
| | Densifier | 93.3 | 62.1 | 0.50 |
| | WordNet (San Vicente et al.) | 89.5 | 58.7 | 0.34 |
| | Majority baseline | – | 24.8 | – |
| Twitter (SemEval-2015 10E) | SentProp | 86.0 | 60.1 | 0.50 |
| | Densifier | 90.1 | 59.4 | 0.57 |
| | Sentiment140 | 86.2 | 57.7 | 0.51 |
| Finance (vs Loughran-McDonald) | SentProp | 91.6 | 63.1 | – |
| | Densifier | 80.2 | 50.3 | – |
| | PMI (Turney & Littman) | 86.1 | 49.8 | – |
| | Velikovich et al. | 81.6 | 51.1 | – |
| Standard English, small corpus (COHA 2000s, ~2×10⁷ tokens) | SentProp | 83.8 | 53.0 | 0.28 |
| | Densifier | 77.4 | 46.6 | 0.19 |
| | PMI | 70.6 | 41.9 | 0.16 |
| | Velikovich et al. | 52.7 | 32.9 | 0.01 |

**Read those numbers carefully, because they are not as good as the abstract implies.** AUC ~0.86–0.92 is
respectable *binary* discrimination. But **ternary F1 is 53–63%** — on a three-way
positive/neutral/negative decision, against a 24–25% majority baseline. And **Kendall τ against
continuous human valence ratings is 0.28–0.50**. `[INFERENCE]` That is the honest headline: seed-based
induction over embeddings sorts words into poles reasonably well and ranks their intensity poorly. Any
product feature that depends on graded intensity from an induced lexicon is resting on τ ≈ 0.3–0.5.

Note also the ternary evaluation is generous to the method: `[VERBATIM]` "we use the class-mass
normalization method ... This method assumes knowledge of the label distribution — i.e., how many
positive/negative vs. neutral words there are". `[INFERENCE]` It is told the answer's shape. We would not
have that at inference time for a novel category.

**Failure modes, from the paper itself:**
- **Embedding choice dominates.** `[VERBATIM]` "using word2vec SGNS vectors (with default settings)
  instead of our SVD-based embeddings led to a >40% performance drop for SentProp across all measures".
  A >40% swing from a hyperparameter is a fragility, not a detail.
- **Seed sensitivity is real but bounded.** From the linked survey work in
  [06-oss-lexicon-alternatives.md](06-oss-lexicon-alternatives.md) §2.3, Empath's analogous permutation
  test gave 0.82–0.88. For SentProp the bootstrap SD is the intended instrument for exposing this.
- **Domain shift is the whole point of the method, and cuts against reusing anyone's lexicon.** The
  paper's own headline empirical finding is that sentiment is community-specific: `[VERBATIM]` "words like
  soft are positive in r/TwoX but negative in r/sports", with community-pair agreement as low as
  τ25% = 0.41. `[INFERENCE]` This is direct evidence for our register problem: a lexicon induced on the
  wrong corpus is not slightly wrong, it can be sign-flipped. It also means marketing copy needs its own
  induction corpus, which we would have to build.
- Scale limit, from the repo (`github.com/williamleif/socialsent`, Apache-2.0): memory scales as the
  square of vocabulary, practical to ~20,000 words; the code is Python 2.7 with a Keras 0.3 pin.
  `[INFERENCE]` Unusable as a dependency; reimplement the algorithm, which is simple enough to do from
  the paper.

**POS-aware?** Not as published — it operates on word strings. `[INFERENCE]` It *can* be made POS-aware
cheaply and this is the single highest-value modification available to us: run the corpus through spaCy
and build the graph over `lemma_POS` types rather than surface strings. `ship_VERB` and `ship_NOUN` then
occupy different graph nodes with different neighbourhoods, and the Empath failure is structurally
prevented rather than patched. This is a real advantage of induction over any downloaded lexicon: **we
control the type inventory.** Cost: sparser co-occurrence counts per type, so a larger corpus is needed.

### 2.2 The Empath method, and exactly why it failed on brand copy

Empath (Fast, Chen & Bernstein, CHI 2016) is the same family as SentProp — seeds plus embedding
expansion — with three consequential differences, all documented in
[06-oss-lexicon-alternatives.md](06-oss-lexicon-alternatives.md) §2 and measured in
[00f-empath-fails-on-brand-copy.md](00f-empath-fails-on-brand-copy.md).

| | SentProp | Empath |
|---|---|---|
| Corpus | domain-matched, chosen per task | **fixed: 1.8 billion words of Wattpad fiction** |
| Expansion | random-walk propagation on a kNN graph | cosine similarity ≥ 0.5, cap 200 words |
| Seeds | 10 per pole, published | `[VERBATIM]` "up to five seed words that best approximated each LIWC category" |
| Confidence | bootstrap SD per word | none |
| Re-derivable? | yes, algorithm published | **no — `create_category()` calls a dead EC2 host** |

**Why it failed on our domain, and why it is a category error rather than a bug.** The measured result
(§00f) is that "ship world-class experiences" scores on `beach, sailing, ocean`; "scale your business
with cloud infrastructure" scores on `weather`; a design mission statement scores on `deception`. The
mechanism is the conjunction of three properties:

1. **Fiction-corpus embeddings.** The paper concedes the risk: `[VERBATIM]` "Empath, like any data-driven
   system, is ultimately at the mercy of its data — garbage in, garbage out". In narrative English the
   nautical sense of *ship* dominates the logistics sense.
2. **No POS tagging, no word-sense disambiguation.** `ship` the verb and `ship` the noun are one string.
3. **Marketing English is unusually dense in concrete-domain verbs repurposed as abstractions** — ship,
   launch, drive, scale, convert, funnel, pitch, channel, onboard, roll out. `[INFERENCE]` Our register
   maximises exposure to exactly the weakness the method has.

`[INFERENCE]` The important lesson for *this* document is that **Empath's r = 0.906 with LIWC did not
transfer, and the paper predicted it would not.** `[VERBATIM]` "we have not tested how well Empath's
categories generalize beyond the core set it shares with LIWC." Its validation corpus was tweets,
StackExchange, movie/hotel reviews and Gutenberg novels — no persuasive commercial copy. So the headline
number was measured on registers that are not ours, and when re-measured on ours it fails visibly. This
is the strongest single piece of evidence in the whole project for the rule: **treat every published
cross-lexicon correlation as domain-specific until re-measured on brand copy.**

It also tells us the failure is *fixable in principle* by the two things Empath lacks: a domain-matched
corpus and POS-awareness. That is an argument for induction done properly, not against induction.

### 2.3 LLM-based lexicon generation

**What it needs.** A category definition, seed exemplars, and a validation harness. Nothing else — no
corpus, no embeddings. This is by far the cheapest route to a *candidate* list and the most dangerous
route to a *shipped* one.

**What the evidence actually supports.** Two findings pull in opposite directions and both are load-bearing.

**Finding 1 — LLMs beat dictionaries at scoring text against human annotations.** Rathje, Mirea,
Sucholutsky, Marjieh, Robertson & Van Bavel, "GPT is an effective tool for multilingual psychological
text analysis", PNAS (2024); I extracted the PsyArXiv preprint (`osf.io/download/sekf5/`). `[VERBATIM]`
from the abstract: "We found that GPT (r = 0.59-0.77) performed much better than English-language
dictionary analysis (r = 0.20-0.30) at detecting sentiment, emotions, offensiveness, and moral
foundations". On the held-out news-headline dataset, `[VERBATIM]` "very high correlations (r = 0.56-0.74)
between GPT-3.5 Turbo and human ratings, and even higher correlations for GPT-4 (r = 0.66-0.75)".
The dictionary comparators were LIWC-2015 sentiment and NRC Emotion Lexicon, **with negation handling**;
their correlations with manual annotation were `[VERBATIM]` "between r = 0.22 and r = 0.30", and
`[VERBATIM]` "Z-tests found that all of the correlations between manual annotations and GPT output were
significantly different from the correlations between manual annotations and dictionary methods (all
ps < 0.001)".

Crucially for us, `[VERBATIM]`: "We found positive correlations ranging from between 0.12-0.38 when
looking at the relationship between dictionary methods and GPT output ... suggesting that analyses using
GPT may potentially lead to very different conclusions than analyses using dictionary methods."

The authors' own caveat is important and honest, `[VERBATIM]`: "some of these dictionary methods, such as
LIWC, were not necessarily designed to detect manually annotated sentiment. For instance, LIWC has been
validated to be a measure that correlates with people's behaviors or self-reports."

**Finding 2 — but LLMs lost to dictionaries on a different criterion, badly, including on coverage.**
Kandala & Hoemann, "LLMs vs. Traditional Sentiment Tools in Psychology: An Evaluation on Belgian-Dutch
Narratives", arXiv:2511.07641 (NeurIPS 2025 workshop); I extracted the PDF. Criterion = the *writer's own*
valence self-rating (−50..+50), ~24,852 texts from 102 participants. `[VERBATIM]` Table 1:

| Model | Coverage (N / %) | Pearson r | Polyserial r |
|---|---|---|---|
| LIWC (posemo) | 24,848 / 99.9% | 0.21 | 0.23 |
| LIWC (negemo) | 24,848 / 99.9% | −0.23 | −0.23 |
| Pattern.nl | 24,848 / 99.9% | 0.31 | 0.31 |
| ChocoLlama-8B-Instruct | 17,378 / 69.9% | 0.35 | 0.40 |
| GEITje-7B-ultra | 9,445 / 38.0% | 0.35 | 0.44 |
| Reynaerde-7B-chat | 446 / 1.8% | 0.18 | 0.24 |

`[VERBATIM]` "despite architectural advancements, the Dutch-tuned LLMs underperformed compared to
traditional methods, with Pattern showing superior performance."

`[INFERENCE]` Reconciling the two: the criterion determines the winner. Against *third-party annotator
labels* of what a text expresses, LLMs win decisively. Against the *author's own internal state*,
everything is weak (r ≈ 0.2–0.44) and the coverage/robustness advantage of a lexicon dominates. The
coverage column is the practical finding — 99.9% versus 1.8–70% — and it is a product argument, not a
research one: a lexicon always returns a number, an LLM silently declines on a long tail of inputs.
For a dashboard that must render for every piece of copy, that asymmetry matters more than 0.1 of r.

**What validation an LLM-generated lexicon needs.** The most directly applicable protocol I found is
Bunt, Goddard, Reader & Gillespie, "Validating the use of large language models for psychological text
classification", *Frontiers in Social Psychology* 3 (2025), DOI 10.3389/frsps.2025.1460277. It is a
two-stage design, and the discipline is the point:
- Hand-code a gold standard **before any prompt work**, and split it into development and test sets
  *before* touching prompts. They used 500 development / 1,000 test per task, deliberately favouring the
  test set. Stratify to preserve prevalence.
- Stage 1 on the development set only: semantic validity (25–50 items suffice), then exploratory
  predictive validity (confusion matrix, precision, recall, F1; weighted κ for ordinal), then content
  validity by manually inspecting false positives/negatives. Their diagnostic rule is usefully concrete:
  low precision ⇒ prompt too broad, add specificity; low recall ⇒ too narrow, broaden.
- Stage 2: freeze the prompts, run once on the held-out test set, report those as the definitive numbers.
- Temperature 0, one unit per API call so classifications are independent.

Their achieved figures, which double as a realistic expectation: GPT-4o test-set F1 = 0.89–0.91 on two
binary tasks, but only weighted κ = 0.49–0.57 on an ordinal harm-severity task, where the model
`[INFERENCE]`(their characterisation) systematically over-rated severity and rarely used the lowest
category. Human-human reliability on the same tasks was Krippendorff α = 0.66–0.81 and ICC = 0.86.

Two warnings from that paper worth carrying over verbatim in spirit: they prescribe **no numeric
reliability cutoff**, and they caution that high inter-rater reliability can coexist with an invalid
construct because coders can reliably share a misconception. They also warn against tuning the codebook
so closely to model output that the feedback loop destroys the validation.

**Failure modes specific to LLM lexicon generation** `[INFERENCE]`:
- **Fluent plausibility.** The output is a clean, confident list. Nothing in it signals which entries are
  wrong. Compare Empath's `weather` and `deception` — plausible-looking categories with real-looking
  numbers were exactly what made it dangerous.
- **Frequency blindness.** Models will happily emit rare and literary words. Base rate matters enormously
  for a percentage-of-words measure; a category of 200 words that never occur produces a constant zero.
  Kennedy et al. make this point directly (§3.1).
- **Training-data contamination.** LIWC category names and exemplars are all over the literature. Asking
  a model to "list words in the anxiety category" may reproduce memorised LIWC content.
  `[INFERENCE]` **This is a legal risk, not just a scientific one** — it could convert an "independent
  induction" story into an inadvertent reproduction, which is precisely the distinction §1.2 rests on.
  Mitigation: define categories in our own words, never name LIWC, never paste its exemplars beyond the
  published Table 2 seeds, and diff the output against any LIWC content we can see for suspiciously exact
  matches.
- **Version drift.** Rathje et al. measured GPT-3.5→GPT-4 output agreement at r = 0.67–0.79 and
  GPT-4→GPT-4-Turbo at r = 0.76–0.86. A lexicon *generated once and frozen* is immune to this, which is
  an argument for using an LLM to **build an artifact** rather than to **score at runtime**.
- Provider terms of service may prohibit using output to build a competing asset (§1.5 item 4).

**POS-aware?** Yes, trivially and reliably — ask for entries tagged by part of speech and sense, and
reject untagged output. `[INFERENCE]` This is the method's clearest advantage over embedding expansion:
an LLM can be asked for "*ship* as a verb meaning to deliver a product" and will distinguish it, which
is the exact discrimination Empath cannot make. On the specific failure that killed Empath for us, the
LLM route is structurally better placed than the embedding route.

### 2.4 Supervised induction from labelled corpora

**What it needs.** A corpus with document-level labels for the construct, and enough of it. Then fit an
interpretable linear model (L1/L2 logistic regression) over unigram/bigram features and read the
coefficients as word weights.

**What it produces.** A *predictive* rather than *descriptive* word list. Kennedy, Ashokkumar, Boyd &
Dehghani draw this distinction sharply (see §3.1) and it matters for us: `[VERBATIM]` "To build a
predictive dictionary, one would opt for words that are usually used by extraverted individuals (e.g.,
'party,' 'bar,' and 'together')" — words that *predict* the construct without *describing* it.

**Failure modes** `[INFERENCE]`:
- Requires labels we do not have. "Brand voice" has no natural document label. This is the binding
  constraint: there is no supervised target for "is this on-brand" that exists independently of the tool
  we are trying to build. Manufacturing one means annotation (§3.1).
- Coefficients absorb topic, not style. A model trained to separate two brands will learn their product
  nouns, not their voice. Any use of this needs aggressive stop-listing of content words or restriction to
  closed-class features — at which point it is measuring what §4's closed-class design already measures.
- Overfits to the label's provenance; weights are not portable across corpora.
- Interpretability of a coefficient is not validity of a category.

**POS-aware?** Yes — feature-engineer over `lemma_POS` tokens. Cheap and standard.

`[INFERENCE]` Verdict: not a route to a *category lexicon* for us, but the right tool for a *different*
and possibly more valuable job — if we ever get labelled outcome data (click-through, conversion,
engagement), this is how you find which words move it. Park it as a later capability, not a substitute
for LIWC.

### 2.5 Distributional / count-based comparison — PMI and Fightin' Words

Source: Monroe, Colaresi & Quinn, "Fightin' Words: Lexical Feature Selection and Evaluation for
Identifying the Content of Political Conflict", *Political Analysis* 16(4): 372–403 (2008),
DOI 10.1093/pan/mpn018. I downloaded a PDF copy and extracted it; all quotes `[VERBATIM]` from that.

**What it does.** It is not a lexicon-induction method at all — it is a *contrastive feature evaluation*
method. It answers "which words distinguish corpus A from corpus B, reliably?" That is a different and,
`[INFERENCE]` for brand voice, arguably more useful question than "which words belong to category X".

**The method, in the order the paper builds it** (each step fixing the previous step's failure, which is
why it is worth following the whole chain rather than jumping to the formula):
1. Raw frequency difference — dominated by function words.
2. Log-odds-ratio, smoothed by adding a constant "to the zeroes".
3. **Account for variance.** `[VERBATIM]` "we will use as the evaluation measure the z-scores of the
   log-odds-ratios", i.e. `ζ = δ̂ / sqrt(σ²(δ̂))`. This fixes the dominant pathology: `[VERBATIM]` "the
   estimates for infrequently spoken words have higher variance than frequently spoken ones". Words can
   then be selected at a threshold — the paper demonstrates `|ζ| < 1.96` as the greyed-out region.
4. **Informative Dirichlet prior.** Set the prior proportional to expected word frequency in generic
   text: `α_kw = α_k0 · p̂_MLE`. `[VERBATIM]` "we know the *is* used much more often than *nuclear*, and our
   prior can reflect that information." The effect is to shrink estimates toward no-difference in
   proportion to how little evidence there is.

**Achieved effect, as the paper reports it qualitatively** — and note this paper reports no accuracy
metric, because there is no gold standard for "distinguishing word": `[VERBATIM]` "this has a desirable
effect on the function-word problem noted above. For example, the Republican top 20 list has shuffled,
with *the, you, not, of,* and *be* being replaced by the considerably more evocative *aliv, infant,
brutal, brain,* and *necessari*." And `[VERBATIM]` "The prior used in this example has almost no effect on
estimates in topics with much more speech and strong partisan differences ... and overwhelms estimates —
as it should — in topics with very little speech or no partisan differences."

`[INFERENCE]` **This is the method with the best fit to the actual product and the weakest fit to the
stated question.** It cannot build a psychological category. It can do, rigorously and with a
significance threshold, the thing a brand voice tool most needs: "here are the words this brand uses
distinctively versus its category, and here is our confidence that the difference is real rather than
sampling noise." It also directly addresses the register problem from
[00-orchestrator-verified.md](00-orchestrator-verified.md) §2 — it needs no external norms, only a
comparison corpus we assemble. It is cheap, has no licence encumbrance, is fully explainable to a
marketer, and its statistical caveats are published.

**Failure modes:**
- Needs two reasonably sized corpora; small-N topics get correctly but unhelpfully shrunk to nothing.
- The prior is empirical-Bayes and the paper says so, `[VERBATIM]`: "this is technically not a legitimate
  subjective prior because the data are being used twice, nearly all the prior information is coming
  from data that are not used in the analysis."
- The paper notes `[VERBATIM]` "every word in the vocabulary receives nonzero weight, which could lead to
  overfitting if these estimates are used in some subsequent model."
- It measures *distinctiveness*, which is not *voice*. A brand that talks about shoes will show "shoe".
  Topic and style are confounded and must be separated deliberately (POS filtering, or restricting to
  closed-class items).
- `[INFERENCE]` It compares corpora, so it cannot score a single short document in isolation. It is a
  corpus-level instrument. That constrains where it can appear in a product.

**POS-aware?** Yes — count over `lemma_POS` types. And here it is more than a safeguard: computing ζ over
POS-tagged types is what lets us separate "this brand says *ship* (verb)" from "this brand says *ship*
(noun)", and separately to run the whole analysis over *only* closed-class types to get a pure style
signal with topic held out. `[INFERENCE]` That combination — Fightin' Words over closed-class POS types —
is the most defensible novel measurement in this document.

### 2.6 WordNet / FrameNet expansion

Source: Christopher Potts, "Sentiment Symposium Tutorial: Lexicons"
(`sentiment.christopherpotts.net/lexicons.html`; I fetched and de-tagged the HTML myself). Also
referenced by Kennedy et al. as the standard automated shortcut (§3.1).

**What it needs.** Seed sets and WordNet. No corpus at all. That is its appeal and its problem.

**Algorithm.** `[VERBATIM]` "The algorithm begins with n small, hand-crafted seed-sets and then follows
WordNet relations from them, thereby expanding their size. The expanded sets of iteration i are used as
seed-sets for iteration i+1, generally after pruning any pairwise overlap between them." Free parameters,
`[VERBATIM]`: "the seed-sets, the WordNet relations called in SamePolarity and OtherPolarity, the number
of iterations, the decision to remove overlap."

**Achieved result — and this is the finding that matters.** Potts ran it for 20 iterations against the
General Inquirer's Positiv/Negativ/Neither classes and reports, `[VERBATIM]`: the results are
"**decidedly mixed**". For the weighted variant (Blair-Goldensohn et al. 2008) seeded with the *full*
General Inquirer classes, `[VERBATIM]`: "In my informal assessment, the positive and negative scores it
assigns tend to be accurate. The disappointment is that so many of the scores are 0". He also notes the
published rescaling made this worse: `[VERBATIM]` "In my experiments, rescaling resulted in dramatically
fewer non-0 values."

`[INFERENCE]` So: an experienced computational linguist, using the canonical method with generous seeds,
got mixed accuracy and poor coverage. "Decidedly mixed" from Potts is a stronger negative signal than a
bad number from an author with a method to sell.

**Failure modes:**
- **Antonym leakage** is the classic one — synonym and antonym paths are short and near-symmetric in
  WordNet, so polarity flips propagate. The algorithm's `OtherPolarity` relation set exists precisely to
  handle this and is a free parameter, i.e. unsolved.
- **Sense ambiguity.** WordNet is sense-indexed but a *word list* is not, so collapsing senses reintroduces
  the Empath problem. Potts's own cross-lexicon comparison had to hack around this: `[VERBATIM]` "Where a
  lexicon had part-of-speech tags, I removed them and selected the most sentiment-rich sense available".
- **Coverage/drift trade-off.** Few iterations → sparse; many → drift.
- No corpus grounding at all, so no frequency information and no register sensitivity. For marketing
  copy, where the *usual* sense is often not the *literary* sense, this is a serious defect.
- WordNet is static; it has no *ship-as-deliver*, no *onboard-as-verb*, no current marketing usage.
- FrameNet: richer role structure, much smaller coverage. **UNKNOWN** — I did not verify FrameNet's
  coverage or licence in this session; do not assume either.

**POS-aware?** Yes, and it is the one method that is POS- and *sense*-aware natively, since WordNet is
indexed by synset. `[INFERENCE]` That is a genuine strength worth exploiting even if the propagation
itself is weak: WordNet is a good *filter* (does this string have a plausible sense in this POS?) even
where it is a poor *generator*.

### 2.7 Bonus finding: how big does a dictionary need to be? (It is much smaller than 12,000.)

This emerged from Garten, Hoover, Johnson, Boghrati, Iskiwitch & Dehghani, "Dictionaries and
distributions: Combining expert knowledge and large scale textual data content analysis", *Behavior
Research Methods* 50: 344–361 (2018), DOI 10.3758/s13428-017-0875-9. Open access (bronze); I downloaded
the publisher PDF and extracted it. Their method (DDR) represents a dictionary as the *mean embedding* of
its words and scores text by cosine similarity to that centroid.

**Study 1 — 4-word seed sets beat the full LIWC dictionary.** `[VERBATIM]` Table 1, movie-review
sentiment (F1, 10-fold CV):

| Model | Precision | Sensitivity | F1 |
|---|---|---|---|
| Full LIWC dictionary — word count | 0.657 | 0.659 | 0.658 |
| Full LIWC — Wikipedia embeddings | 0.659 | 0.649 | 0.654 |
| Full LIWC — IMDb embeddings | 0.695 | 0.682 | 0.689 |
| Full LIWC — Google News embeddings | 0.715 | 0.699 | 0.707 |
| **Seed LIWC (4 words/pole) — IMDb embeddings** | 0.764 | 0.762 | **0.763** |
| Seed LIWC (4 words/pole) — Google News | 0.745 | 0.723 | 0.734 |

The seed sets were, `[VERBATIM]`, positive: "great", "loved", "amazing", "incredible"; negative: "hated",
"horrible", "crap", "awful". **Four words per pole, applied distributionally, outperformed the full
expanded LIWC positive/negative dictionaries (1,286 and 1,718 words) by F1 0.763 vs 0.658.**

**Study 3 — the optimum is ~30 words, and more is worse.** They sampled 5.1 million dictionary pairs at
26 sizes from 2 to 900 words. `[VERBATIM]`: "Overall performance rises quickly to dictionaries of 30
words, subsequently falling towards the performance of the full dictionaries." Effect sizes were large
across the range (`[VERBATIM]` "the d between samples of size 2 and 100 was 2.950"). They also found
`[VERBATIM]` "the lack of correlation" between a dictionary's internal semantic coherence and its
performance — a negative result worth knowing, since coherence is the obvious thing one would optimise.

Corroborating evidence from an independently validated dictionary in production use: the Gamache et al.
(2015) regulatory-focus dictionary, widely used in strategic-management research on CEO letters, consists
of **27 promotion words and 25 prevention words — 52 words total**. (Verified from a secondary source,
Journal of International Management via ScienceDirect, which states `[VERBATIM]` "a list of 27 promotion
words and 25 prevention words—developed and validated by Gamache et al. (2015)". I did not open the AMJ
original; the count is therefore second-hand but from a peer-reviewed citing article.)

`[INFERENCE]` **This reframes the entire question and is the most important methodological finding in
this document.** The brief asks whether we can approximate a 12,000-entry dictionary. The evidence says
the 12,000 entries are not where the measurement power lives. A 30-word seed set applied
distributionally matched or beat the full dictionary on the only task where both were measured. If that
generalises even partially, then "distil LIWC" is the wrong objective — the right objective is "choose
~30 good seeds per construct, and choose the right corpus." Both of those are things we can do lawfully
and cheaply, and neither requires LIWC.

Two honest caveats. First, this was measured on *sentiment in movie reviews*, a single task in a register
that is not ours; DDR's own Study 2 on moral foundations in tweets gave much lower absolute F1 (0.41–0.50
range) and there the full dictionary beat the seeds with Twitter embeddings. Second, DDR produces a
*similarity score*, not a percentage-of-words count, so it is not a drop-in replacement for a LIWC-style
feature vector — the same structural objection recorded for VADER in
[06-oss-lexicon-alternatives.md](06-oss-lexicon-alternatives.md) §4.3.

---

## 3. VALIDATION: how would we know an induced lexicon is any good, without LIWC?

The framing of the brief's question is right and worth restating: without LIWC we cannot compute
agreement with LIWC — and per §1.1(c) we are contractually barred from doing so even if we bought access.
So agreement-with-LIWC is not merely unavailable, it is **not a legitimate target**. Everything below is
therefore about validating against things that are not LIWC. That is not a downgrade; it is what the
methodology literature says to do anyway.

### 3.1 The authoritative framework: four validities

Source: Kennedy, Ashokkumar, Boyd & Dehghani, "Text Analysis for Psychology: Methods, Principles, and
Practices", Chapter 1 in Dehghani & Boyd (eds.), *Handbook of Language Analysis in Psychology*, Guilford
Press (2022), pp. 3–62. I downloaded the authors' own PDF and extracted it. This is the closest thing to
a canonical source, and notably **Ryan Boyd is a LIWC-22 co-author** — so this is LIWC's own methodology,
published openly, applied to dictionary building in general.

`[VERBATIM]`: "A dictionary, like any other measurement tool, must be validated. Validating either a new
or an existing dictionary involves determining the definitional, predictive, convergent, and
discriminative validity that a given set of words provides."

Their Table 1.1, `[VERBATIM]` transcribed:

| Validity | Description | Example given |
|---|---|---|
| **Definitional** | "Whether dictionary items are face valid in correspondence to the construct, and whether items are similar to each other" | "Do words in a religiosity dictionary have to do with religion or religious concepts? Is each category distinct?" |
| **Predictive** | "Whether the scores generated using the dictionary predict relevant outcomes" | "Do scores ... predict religion-related behaviors such as attending religious services? Correlate with self-reported religiosity?" |
| **Convergent** | "Whether the scores generated using the dictionary correlate with other measures of the same construct" | "Are scores ... associated with manually coded religiosity?" |
| **Discriminant** | "Whether the scores generated using the dictionary are distinct from measures of dissimilar constructs" | "Are scores from a religiosity dictionary associated with a measure of extraversion?" |

Definitional validity has two components, `[VERBATIM]`: the words must be "(1) coherent around some
central concept (e.g., the words 'thirsty' and 'drink' are closer in meaning than 'destroy' and
'kangaroo') and (2) possesses face validity with respect to the target categories (i.e., qualitative
examination by experts). This can be determined by the researchers or crowdsourced from a pool of fluent
speakers of the language in question."

**LIWC's own annotation protocol, disclosed in this chapter** — this is the benchmark to match, and it is
strikingly light: `[VERBATIM]` "In the case of LIWC, each category underwent several rounds of evaluation
by groups of three judges who independently rated whether each candidate word was appropriate for a
particular category. A word was included in, retained in, or excluded from a category only if two of
three judges voted to do so."

`[INFERENCE]` Three judges, majority rule. That is the entire human-validation apparatus behind the
instrument we have been treating as a gold standard. It is a defensible protocol and it is also
completely reproducible by us at modest cost. It is *not* a reason for deference.

**The chapter's warning that most applies to us**, `[VERBATIM]`: "dictionaries perform most effectively
when applied to contexts that are similar to the ones in which they were tested and validated. For these
reasons, prebuilt and validated dictionaries too may need to be validated again from time to time,
especially when being applied to newer contexts." And on drift: `[VERBATIM]` "a dictionary built a decade
ago would misclassify or ignore now popular words such as 'TBH,' 'woke,' or 'extra.'"

**And the cautionary tale, quoted because it is the exact failure mode we measured in Empath**,
`[VERBATIM]`: "a dictionary for 'anger' mistakenly included thousands of instances of the same message
containing the word 'critical,' while this particular instance of the word was used in the sense of
importance rather than emotion. As a result, Back, Küfner, and Egloff (2010) mistakenly inferred that
anger among Americans sharply increased in the hours following the 9/11 attacks, when this was a result of
a dictionary failing to discriminate valid contexts for the target construct."

`[INFERENCE]` A published paper reached a false substantive conclusion about a national tragedy because
one polysemous word was in one category. That is `ship`→`ocean` with a citation count. Discriminant
validity is not a box-ticking exercise; it is the difference between a measurement and an artifact.

### 3.2 Human annotation protocols and inter-rater targets

**Reliability statistic.** Krippendorff's α is the general-case choice — it handles any number of coders,
any measurement level, unequal ratings and missing data, and reduces to Scott's π and Fleiss' κ as
special cases (Hayes & Krippendorff; I downloaded "Answering the Call for a Standard Reliability Measure
for Coding Data" from asc.upenn.edu and extracted it).

**Thresholds.** Verified from https://www.k-alpha.org/methodological-notes, which attributes the bands to
Marzi, Balzano & Marchiori (2024, p. 3), *MethodsX* 12: 102545, and the 0.80 cutoff additionally to
Krippendorff (2019), *Content Analysis: An Introduction to Its Methodology*, 4th ed. `[VERBATIM]`:

| Band | Interpretation |
|---|---|
| α = 1 | "Indicates perfect agreement among raters." |
| α ≥ 0.80 | "generally considered a satisfactory level of agreement, indicating a reliable rating" — "acceptable for drawing triangulated conclusions based on the rated data" |
| α = 0.67–0.79 | "often considered the lower bound for tentative conclusions"; "moderate agreement; thus, outcomes should be interpreted with concern" |
| α < 0.67 | "indicative of poor agreement among raters" — "often deemed unreliable for drawing triangulated conclusions" |
| α = 0 | "Indicates no agreement among raters other than what would be expected by chance." |
| α < 0 | "indicates systematic disagreement among raters" |

So: **target α ≥ 0.80; treat 0.67–0.79 as tentative only; reject below 0.67.** (The widely-cited
"Krippendorff 2004, p. 241" locator for these figures is *not* confirmed by any source I opened — the
k-alpha page gives no page number for Krippendorff and credits p. 3 of Marzi et al. instead. Cite Marzi
et al. (2024) p. 3, or check the book before citing the 2004 page.)

**Report an interval, not a point estimate.** The Hayes & Krippendorff paper (downloaded and extracted)
shows the practice: bootstrap α with B = 10,000 to get a 95% CI, then report `q`, the probability that
true α falls below a required minimum. `[VERBATIM]` "if this research problem demands that reliability
must not be below αmin = 0.800, our reliability data would suggest serious trouble. If the reliability
standard were relaxed to αmin = 0.700, the risk of accepting the data as reliable when they are not is
quite low, q = 0.0125." `[INFERENCE]` Adopt this — a point α near a cutoff is not evidence of clearing it,
and their worked example (α = 0.7598, CI 0.7078–0.8078) is precisely a case that looks adequate and is
not.

**Empirical reference points for what is actually achievable**, from Bunt et al. (2025) — human-human
reliability on three real coding tasks: Krippendorff α = 0.66 (agreement 0.86) on reported speech;
α = 0.81 (agreement 0.95) on conversational repair; ICC = 0.86 on harm severity. `[INFERENCE]` Note the
first task cleared only the *tentative* threshold with two trained coders and a piloted codebook. Planning
for α > 0.8 on a novel subjective construct like "on-brand voice" is optimistic.

**Volume.** Bunt et al. hand-coded 1,500 units per task, split 500 development / 1,000 test, with
second-coder subsamples of 10%–65%. For semantic-validity checking alone, `[INFERENCE]`(their guidance)
25–50 units suffice. They advise larger corpora when the positive class is rare — directly relevant to
us, since most LIWC-style categories are low-base-rate.

**A worked, fully-open example of dictionary validation we can copy.** Miązek et al., "Promotion and
prevention regulatory focus LIWC dictionary. Polish adaptation and validation", *PLoS ONE* (2023),
DOI 10.1371/journal.pone.0288726 — CC-BY, with the word lists published as supplementary files. Their
three-study structure is exactly the template:
- **Study 1, content validity:** 10 domain experts rated every candidate word on two 5-point scales (how
  promotion-related, how prevention-related). `[VERBATIM]` "The ICC for average measures was .97 (95%
  CI = .96–.98, p < .001)". Words scoring below a threshold were **deleted from the dictionary** — a real
  pruning step, not a rubber stamp. Confirmed the intended pattern: promotion-category words rated
  M = 4.19 on promotion vs M = 1.95 on prevention; prevention-category words M = 4.44 vs M = 1.70;
  `[VERBATIM]` "F (1, 9) = 149.912, p < .001, ηp2 = .94".
- **Study 2, theoretical/divergent validity (N = 130):** *experimentally manipulated* the construct and
  checked that dictionary scores moved as predicted. `[INFERENCE]` This is the strongest design in the
  set, because it establishes direction of effect rather than mere association.
- **Study 3, criterion validity:** correlated dictionary scores against an established self-report scale.

And the same paper documents how the *original English* dictionary was validated (Gamache et al. 2015):
`[VERBATIM]` "they asked 25 experts (researchers in organizational science with publications on
regulatory focus) to code each word as reflecting either a promotion focus or prevention focus", then
convergent/discriminant checks against self-report and personality measures, then predictive validity
against a real-world outcome (CEO acquisition activity).

`[INFERENCE]` This is the concrete, achievable, LIWC-free validation path. It requires domain experts
(for brand voice: copywriters and brand strategists — we have access to these), an annotation exercise,
and ideally one experimental or outcome-linked study. Nothing in it needs LIWC.

### 3.3 Convergent validity against other open lexicons

Available and licence-clean for us (per [06-oss-lexicon-alternatives.md](06-oss-lexicon-alternatives.md)):
VADER (MIT), AFINN (Apache-2.0), Bing Liu's opinion lexicon (CC BY 4.0), Warriner VAD (grey but not
non-commercial), SentiWordNet (CC BY-SA — ShareAlike caution).

**The essential calibration for interpreting any such agreement figure** comes from Potts's cross-lexicon
disagreement table. `[VERBATIM]` transcribed — cells are (words with *opposite* polarity) / (words in
both lexicons):

| | Opinion Lexicon | Inquirer | SentiWordNet | LIWC |
|---|---|---|---|---|
| **MPQA** | 33/5402 (0.6%) | 49/2867 (2%) | 1127/4214 (27%) | 12/363 (3%) |
| **Opinion Lexicon** | – | 32/2411 (1%) | 1004/3994 (25%) | 9/403 (2%) |
| **Inquirer** | | – | 520/2306 (23%) | 1/204 (0.5%) |
| **SentiWordNet** | | | – | 174/694 (25%) |

`[INFERENCE]` Two things to take from this. First, the hand-built lexicons agree with each other and with
LIWC to within 0.5–3% *outright sign disagreement* — so on the crude question of polarity, convergent
validity among curated resources is high and a new lexicon should be held to that standard. Second, note
the overlap denominators: LIWC shares only **204–403 words** with each of these lexicons. Convergent
validity can only ever be assessed on the intersection, and that intersection is small. A high agreement
figure computed on 300 shared words says nothing about the other 11,700.

Third, SentiWordNet disagrees with everything at ~25%. `[INFERENCE]` That is the signature of an
automatically-derived, sense-collapsed resource — the same class of artifact an unvalidated induction run
would produce. It is a useful negative control: if our induced lexicon disagrees with curated lexicons at
SentiWordNet-like rates, we have built a SentiWordNet.

`[VERBATIM]` Potts's own framing of what to do about disagreement is worth keeping, because it resists the
urge to force a single answer: "The first would be to resolve them in favor of some particular sense. The
second would be to combine the values derived from theses resources, thereby allowing the conflicts to
persist, as a way of capturing the fact that the disagreements arise from genuine sense ambiguities."

### 3.4 Criterion validity against an external outcome

`[INFERENCE]` This is the validation that would actually matter commercially and the one most within
reach, because a brand voice tool sits next to outcome data that psychology researchers do not have:
engagement, click-through, conversion, A/B test results, brand-lift surveys. Kennedy et al.'s predictive
validity and Gamache's CEO-acquisition study are the templates — tie the measure to a behaviour.

Two disciplines are required. First, pre-register the direction of the predicted effect; post-hoc
correlation hunting across ~100 categories will produce significant results by construction. Second,
`[INFERENCE]` note that criterion validity against a business outcome validates the *measure's
usefulness*, not its *identity with LIWC* — which is exactly the right target given §1.1. It also lets us
name our own construct honestly rather than borrowing LIWC's label, which
[verify-licensing.md](verify-licensing.md) §10(8) requires of us anyway.

### 3.5 Published work validating an induced lexicon against LIWC — the calibration figures

This is the brief's key question. Collected figures, best first, with the corpus attached to each because
without it the number is meaningless.

| Study | What was compared | Agreement achieved | Corpus | Source status |
|---|---|---|---|---|
| Young & Soroka (2012), via Windsor et al. (2019) | LIWC vs Lexicoder Sentiment Dictionary | **r = .753** — highest of 9 automated programs compared | political news | secondary; see caveat |
| Fast et al. (CHI 2016) | Empath vs LIWC, 13 categories | **avg r = 0.900 unsupervised, 0.906 crowd-filtered**; range 0.856–0.944 | tweets/StackExchange/reviews/novels; 2M words, 4,500 docs | primary (per [06](06-oss-lexicon-alternatives.md) §2.3) |
| Fast et al. (CHI 2016) | EmoLex vs LIWC (benchmark) | **r = 0.899** over 4 categories | same | primary |
| Fast et al. (CHI 2016) | General Inquirer vs LIWC (benchmark) | **r = 0.876** over 5 categories | same | primary |
| Fast et al., seed-permutation robustness | Empath vs LIWC under permuted seeds | **0.82–0.88** | same | primary |
| Fast et al., wrong-corpus ablation | Empath (Google News embeddings) vs LIWC | **avg 0.84**, but religion 0.78, work 0.69 | same | primary |
| Potts (tutorial) | MPQA / Opinion Lexicon / Inquirer vs LIWC | **0.5–3% outright polarity disagreement** (n = 204–403 shared words) | lexicon intersections | primary |
| Pietraszkiewicz et al. (2019) | Agency & Communion dictionaries vs related LIWC categories | convergent + discriminant validity claimed; **numbers UNKNOWN** | — | paywalled; could not obtain |

**The best achieved figure is r = 0.906** (Empath, crowd-filtered, average over 12–13 emotional and
topical categories). That is the number to quote — and it must be quoted with all four of these
qualifications:

1. **It was measured on the wrong registers.** No marketing or persuasive commercial copy. And when
   Empath was re-measured on brand copy in this project, it failed outright
   ([00f](00f-empath-fails-on-brand-copy.md)). The 0.906 did not transfer.
2. **It covers only 12–13 content categories out of ~100.** Empath has *no* function-word categories at
   all, so 0.906 says nothing about pronouns, articles, prepositions, auxiliaries — which is where the
   LIWC-derived constructs we actually care about live (the CDI/Analytic reconstruction in
   [00e](00e-analytic-reconstruction.md) is built entirely from function words).
3. **It is a correlation of category *rates across documents*, not agreement on category *membership*.**
   Two lexicons can correlate at 0.9 across documents while sharing a minority of their words — Potts's
   204–403 word overlaps show how thin the membership intersection can be. High r is a much weaker claim
   than "we reconstructed the dictionary".
4. **The comparator's own criterion validity is r ≈ 0.21.** Which brings us to the finding that reframes
   the whole exercise.

**The ceiling figure.** Kandala & Hoemann (2025) Table 1: **LIWC posemo correlates r = 0.21 (polyserial
0.23) with writers' own valence self-ratings**, on ~24,850 texts, and negemo r = −0.23. Rathje et al.
(PNAS 2024) independently put dictionary methods (LIWC-2015 + NRC, with negation handling) at
**r = 0.22–0.30 against human annotations** of sentiment and emotion, versus GPT-4 at r = 0.66–0.75 on
the same data.

`[INFERENCE]` This is the most decision-relevant pair of numbers in this document, and it inverts the
question. An induced lexicon that agreed with LIWC at r = 0.906 would be agreeing, to three significant
figures, with an instrument that agrees with human judgment at r ≈ 0.2–0.3. **Chasing agreement with LIWC
optimises for reproducing a weak signal.** The available evidence says the marginal value of higher
LIWC-fidelity is low, and that the value is instead in (a) picking constructs that matter for the
register, (b) validating against something real, and (c) not being wrong in embarrassing, visible ways
(`weather`, `deception`, 9/11-anger).

Caveats on the two headline ceiling figures, stated because they cut against my own conclusion: Rathje et
al. concede `[VERBATIM]` that LIWC "was not necessarily designed to detect manually annotated sentiment"
and is validated instead against "people's behaviors or self-reports" — but Kandala & Hoemann's r = 0.21
*is* against self-reports, which closes that escape route. And both studies measure only
sentiment/emotion categories, not the function-word categories where LIWC is strongest.

---

## 4. PRIOR ART: has anyone actually done this?

### 4.1 Direct attempts at an open LIWC substitute

**Empath** is the only serious, widely-adopted attempt, and it is the load-bearing prior art. Its own
authors framed it explicitly against LIWC (`[VERBATIM]` "We selected up to five seed words that best
approximated each LIWC category"), achieved avg r = 0.906 on 13 categories, published under MIT with the
lexicon data in-repo — and it is unmaintained since 2016/2017, its category-generation backend is a dead
EC2 host, and it fails visibly on our register. Full detail in
[06-oss-lexicon-alternatives.md](06-oss-lexicon-alternatives.md) §2 and
[00f-empath-fails-on-brand-copy.md](00f-empath-fails-on-brand-copy.md).

`[INFERENCE]` The single most useful thing about Empath as prior art is not its success figure but its
trajectory: the strongest published attempt to clone LIWC's categories was abandoned within a year of
publication, and its headline validation did not survive contact with a new domain. That is the base rate
for this class of project.

**Nobody appears to have published a full LIWC reimplementation.** Across the searches run in this
session and the survey in [06](06-oss-lexicon-alternatives.md), I found no paper or repository claiming
to reproduce LIWC's ~100 categories with reported per-category agreement. The `liwc` and
`liwc-text-analysis` PyPI packages, `psyLex`, `liwc-analysis` and `py_liwc` are all **parsers that ship no
dictionary** ([06](06-oss-lexicon-alternatives.md) §1) — they are the bring-your-own-dictionary escape
hatch, not substitutes. `[INFERENCE]` The absence is itself evidence: this is an obvious thing to attempt,
the tooling is trivial, and in ~25 years no one has published a validated clone. Either it is harder than
it looks, or the people equipped to do it concluded it was not worth doing, or the licence deterred them.

**The closest real precedents are single-construct dictionaries built by LIWC's own method and validated
against LIWC categories** — not clones, but proof the method is reproducible:
- **Pietraszkiewicz et al. (2019)**, "The big two dictionaries: Capturing agency and communion in natural
  language", *European Journal of Social Psychology* 49(5): 871–887, DOI 10.1002/ejsp.2561. Built
  `[VERBATIM]`(from the OpenAlex abstract) "following the Linguistic Inquiry and Word Count (LIWC)
  method", validated by convergence with "conceptually related LIWC categories (Study 2)" and human
  ratings (Study 3), with discriminant validity from "little to no overlap with unrelated LIWC
  categories". Note Ryan Boyd (a LIWC-22 author) is a co-author. **The actual correlation values are
  UNKNOWN to me — the paper is closed access (OpenAlex: `oa_status: closed`, no OA location) and I could
  not obtain a copy from BORIS, SONAR, Lund or Lancaster repositories.** This is the highest-value gap in
  my evidence: it is the most direct published measurement of "independently built dictionary vs LIWC
  category" that exists.
- **Gamache et al. (2015)** regulatory-focus dictionary: **52 words** (27 promotion, 25 prevention),
  content-validated by 25 domain experts, then convergent/discriminant/predictive validation. In active
  use across strategic-management research. `[INFERENCE]` The most encouraging precedent in this
  document — a 52-word dictionary, validated properly, carried a research literature. Size is not the
  moat.
- **Miązek et al. (2023)**, PLoS ONE, DOI 10.1371/journal.pone.0288726 — the Polish adaptation, fully
  open with published word lists and ICC = .97 expert agreement (§3.2). `[INFERENCE]` This is the best
  available copy-able template, precisely because it is CC-BY and shows every step.
- **Young & Soroka (2012)** Lexicoder Sentiment Dictionary — 2,858 negative / 1,709 positive words plus
  negation entries (per quanteda's documentation), validated against human-coded news and compared against
  nine other dictionaries. Reported as having **r = .753** with LIWC. **Sourcing caveat:** I have this
  figure only from Windsor, Cupit & Windsor (2019), *PLoS ONE* 14(11): e0224425, which states
  `[VERBATIM]` "Young and Soroka demonstrate that LIWC has the highest correlation (.753) with the
  Lexicoder Sentiment Dictionary" "compared with eight other automated sentiment analysis programs". I
  could not obtain the Young & Soroka primary text (paywalled at Taylor & Francis; the snsoroka.com and
  sentometrics PDF paths 404'd). **Treat .753 as second-hand.** Note also the direction of that sentence:
  it is offered as evidence that *LIWC* is well-behaved, and the LSD is the reference, not the imitator.

### 4.2 The LLM-vs-dictionary literature (the live research frontier)

This is where the field has actually gone instead of building open LIWC clones — a signal in itself.
Verified figures are in §2.3 and §3.5; in summary:
- **Rathje et al., PNAS 2024** — GPT r = 0.59–0.77 vs dictionary r = 0.20–0.30 against human annotations,
  across 12 languages; GPT-vs-dictionary agreement only r = 0.12–0.38.
- **Kandala & Hoemann, arXiv:2511.07641 (NeurIPS 2025 workshop)** — the counterexample: against writers'
  self-ratings, LIWC posemo r = 0.21, Pattern.nl r = 0.31, best LLM r = 0.35 but at 38–70% coverage
  versus 99.9%.
- **Bunt et al., Frontiers in Social Psychology 2025** — the validation protocol (§2.3), with GPT-4o
  F1 = 0.89–0.91 on binary tasks but weighted κ = 0.49–0.57 on an ordinal task.
- **Sajadi, Damevski & Chatterjee, arXiv:2503.05992** — the systematic review already in our corpus;
  reports that **26 of 43** software-engineering papers using LIWC did not formally evaluate it, and
  identifies domain-polysemous misassignment (threat T-2) as the central criticism. `[INFERENCE]` The
  field's own literature says most LIWC users never validated it in their domain. That is the practice we
  should not copy.

`[INFERENCE]` No paper I found uses an LLM to *generate* a LIWC-like lexicon and then validates it
against LIWC per-category. The LLM work replaces the *scoring step*, not the *dictionary*. So the
specific thing this brief contemplates — LLM-generated LIWC-equivalent categories with measured
agreement — appears to be **unpublished**. We would be first, which means no calibration figure exists
and we would have to establish one ourselves.

### 4.3 GitHub and leaked-dictionary risk

From [06](06-oss-lexicon-alternatives.md) and this session: `Ejhfast/empath-client` (MIT, lexicon
in-repo, dead since 2017); `williamleif/socialsent` (Apache-2.0, Python 2.7, unmaintained);
`miserman/lingmatch` (R, a curated catalogue of ~60 lexicons with a `dict_info.csv` of sizes — the single
most useful inventory found, though [06](06-oss-lexicon-alternatives.md) §5.1 flags that its OSF copy of
the General Inquirer has **unclear redistribution status** and should not be relied on);
`medianeuroscience/emfd` (GPL-3.0 code, dictionary data licence unresolved).

**Leaked LIWC dictionaries.** My targeted search returned no results, so I have **no evidence** either
way from this session. But the strongest available signal is indirect and it is emphatic: chbrown's
`liwc-python` README says `[VERBATIM]` "please do not open an issue in this repository with the intent of
subverting encryption implemented by the LIWC developers"
([06](06-oss-lexicon-alternatives.md) §1.1). `[INFERENCE]` That sentence exists because people ask. The
dictionary is encrypted in the shipped product and there is standing demand to break it. **Standing
instruction: if any artifact purporting to be a LIWC `.dic` is encountered, do not download it, do not
inspect it, do not diff against it.** Touching it would destroy the independent-creation position that
§1.3 identifies as our single best legal asset, and would do so irreversibly and provably (it would be in
the shell history).

---

## 5. Verification ledger

Two dedicated sub-agents (legal precedent; prior-art sweep) were dispatched and had not returned by the
time this document was finalised. **Nothing from them is recorded here.** Everything in §1–§4 is either
my own retrieval or an explicitly-flagged gap. This section is the audit trail, so that a reader can see
exactly how much weight each claim carries.

### 5.1 Verified by me against primary sources

| Claim | Source I opened |
|---|---|
| Feist holding: facts uncopyrightable, "modicum of creativity", sweat-of-brow rejected, compilation copyright is "thin", subsequent compiler free to use the facts | law.cornell.edu/supremecourt/text/499/340 (fetched, de-tagged, grepped) |
| 17 U.S.C. §102(b) exclusion of ideas, procedures, systems, methods of operation | law.cornell.edu/uscode/text/17/102, and quoted within Feist |
| EU Database Directive Arts. 1(2), 3(1), 7(1), 7(2), 7(5) | eur-lex.europa.eu, CELEX 31996L0009 |
| ProCD v. Zeidenberg **citation only** (86 F.3d 1447, 7th Cir., 1996-06-20; below: 908 F. Supp. 640) | CourtListener search API |
| SentProp algorithm, seeds, Table 2 results, ablations, limitations | aclanthology.org/D16-1057.pdf, extracted locally |
| DDR Study 1 Table 1 and Study 3 (~30-word optimum) | link.springer.com PDF, DOI 10.3758/s13428-017-0875-9, extracted locally |
| Fightin' Words method chain (ζ z-scores, informative Dirichlet prior) | languagelog.ldc.upenn.edu/myl/Monroe.pdf, extracted locally |
| Rathje et al. GPT r=0.59–0.77 vs dictionary r=0.20–0.30; GPT-vs-dictionary r=0.12–0.38 | osf.io/download/sekf5/ (PsyArXiv preprint), extracted locally |
| Kandala & Hoemann Table 1 (LIWC posemo r=0.21; coverage 99.9% vs 1.8–70%) | arxiv.org/pdf/2511.07641, extracted locally |
| Kennedy/Ashokkumar/Boyd/Dehghani four-validity framework; LIWC's 2-of-3-judge protocol; the 9/11 "critical" cautionary case | media.mola-lab.org PDF of Handbook ch. 1, extracted locally |
| Bunt et al. two-stage validation protocol and all F1/κ/α figures | frontiersin.org, DOI 10.3389/frsps.2025.1460277 |
| Miązek et al. ICC = .97 expert agreement, three-study design; Gamache 25-expert validation | PLoS ONE printable PDF, DOI 10.1371/journal.pone.0288726, extracted locally |
| Krippendorff α interpretation bands (≥0.80 / 0.67–0.79 / <0.67) | k-alpha.org/methodological-notes, citing Marzi et al. (2024) p. 3 |
| Bootstrap-q practice for α confidence intervals | asc.upenn.edu Hayes & Krippendorff PDF, extracted locally |
| Potts cross-lexicon disagreement table; WordNet propagation "decidedly mixed" | sentiment.christopherpotts.net/lexicons.html, de-tagged locally |
| Pietraszkiewicz et al. (2019) is closed-access with no OA location | api.openalex.org for DOI 10.1002/ejsp.2561 |
| SocialSent is Apache-2.0, Python 2.7, unmaintained, ~20k vocab limit | github.com/williamleif/socialsent |

### 5.2 Named but UNVERIFIED — do not rely on these

| Item | Status |
|---|---|
| ProCD v. Zeidenberg **holding** (shrinkwrap enforceable; §301 non-preemption reasoning) | Citation confirmed, **text never retrieved** — 401/403/404 across CourtListener API, Justia, OpenJurist, FindLaw. A model-fetch returned a from-memory paraphrase which I refused to record. |
| Bowers v. Baystate Technologies, 320 F.3d 1317 (Fed. Cir. 2003) | **No source opened.** Cited only as the proposition counsel should check. |
| BHB v. William Hill (C-203/02), Fixtures Marketing — the creation-vs-obtaining narrowing | **No judgment opened.** |
| ADA v. Delta Dental; Practice Management v. AMA; ATC Distribution v. Whatever It Takes (taxonomy cases) | **No source opened.** Named in §1.2 as the analogous line to check, nothing more. |
| Sega v. Accolade; Sony v. Connectix; Google v. Oracle | **No source opened.** The clean-room/interoperability line is described structurally, not on authority. |
| Any case on copyright in a dictionary or word list specifically | **None found.** I searched and found nothing. Treat the analogy from Feist as untested in this subject matter. |
| Baker v. Selden, 101 U.S. 99 (1879) | **No source opened.** |
| Provider anti-distillation ToS clauses; OpenAI/DeepSeek allegations; US Copyright Office AI-authorship guidance | **No source opened.** §1.4 states the structural shape only and should be treated as my reasoning, not sourced fact. |
| hiQ v. LinkedIn; Van Buren v. United States | **No source opened.** Flagged in §1.4 only to warn they are *not* applicable. |
| Young & Soroka (2012) r = .753 with LIWC | **Second-hand** via Windsor et al. (2019) PLoS ONE, which I did open. Primary paywalled; snsoroka.com and sentometrics PDF paths 404'd. |
| Pietraszkiewicz et al. (2019) per-category correlations vs LIWC | **UNKNOWN.** Closed access; BORIS/SONAR/Lund/Lancaster yielded no PDF. **Highest-value gap in the evidence base.** |
| Gamache et al. (2015) 27+25 = 52 word counts | Second-hand from a peer-reviewed citing article (J. Int'l Management via ScienceDirect). AMJ original not opened; terry.uga.edu slides 403'd. |
| "Krippendorff 2004, p. 241" as the locator for the .800/.667 cutoffs | **Not confirmed.** k-alpha.org attributes the bands to Marzi et al. (2024) p. 3 and gives no page for Krippendorff. |
| FrameNet coverage and licence | **UNKNOWN** — not investigated this session. |
| 2024 EU Data Act amendments to the Database Directive | **UNKNOWN** — not investigated. |
| Existence of leaked LIWC `.dic` files in public repos | **No evidence either way** from my searches. See §4.3 for the standing instruction regardless. |

`[INFERENCE]` The pattern in §5.2 is worth naming: **every unverified item is a legal citation, and every
verified item is a technical or methodological one.** The technical verdict in §6.2/§6.3 rests on sources I
read. The legal verdict in §6.1 rests on (a) documents we already hold, verified in prior project notes,
plus (b) Feist, §102(b) and Directive 96/9/EC, which I verified here — and *not* on any of the missing
cases. That is why the recommendation is stable despite the gaps. But the three counsel questions in §1.5
remain genuinely open and no amount of further web research will close them.

---

## 6. Verdict

### 6.1 Legal

**Score-based distillation: closed, on the plain text of the documents.** Receptiviti §3(c) and §3(h)
prohibit extracting heuristics or thresholds from Scores, prohibit creating a "Derivative Scoring System",
and reach even "indirect use during evaluation". The EULA independently prohibits derivative works of
"any of the LIWC components ... for any purpose". No legal opinion is needed to reach this.

**Independent induction that never touches LIWC: substantially cleaner, and the *only* route worth
counsel's time.** Under Feist, facts about English and the idea of a category are not ownable; what is
plausibly protected is LIWC's particular selection, and thinly. Using the manual's published Table 2
exemplars as seeds is the most defensible starting point available.

**The counter-intuitive operational conclusion: do not buy a LIWC licence.** As non-licensees our
exposure is a weak copyright/database question about an artifact. As licensees it would become a strong
contract prohibition we had affirmatively accepted. Acquisition makes the legal position worse.

**Clean-room reasoning is being asked to do work it cannot do.** It answers copyright claims, not breach
of contract. Our blocker is contractual. What actually protects us is *never being a party* — which is
independent creation, not a clean room.

**Three items require counsel and must not be settled by engineers:** thin compilation copyright in the
selection; EU database right and "extraction of a substantial part"; and — the sleeper — whether our
chosen LLM's terms permit using its output to build a shipped lexicon. That last one risks recreating the
exact vendor-output-restriction problem we are trying to escape.

### 6.2 Technically viable?

**As a LIWC clone: no, and the objective is wrong.** The best published agreement anyone has achieved is
r = 0.906 (Empath, 13 of ~100 categories, registers that are not ours), and that number did not survive
re-measurement on brand copy in this very project. Nobody has published a full reimplementation in ~25
years despite trivial tooling — a meaningful absence.

**As a small, seeded, POS-aware, domain-matched instrument: yes, and the evidence is encouraging.** Three
independent findings converge:
- Garten et al. (2018): a **4-word** seed set applied distributionally beat the full expanded LIWC
  positive/negative dictionaries (F1 0.763 vs 0.658), and performance peaks at **~30 words** then
  *declines*.
- Gamache et al. (2015): a **52-word** dictionary, properly validated, has carried a research literature.
- Hamilton et al. (2016): 10 seeds per pole plus a domain corpus reaches AUC ~0.86–0.92 — though only
  ternary F1 0.53–0.63 and Kendall τ 0.28–0.50, so *graded intensity from an induced lexicon is weak* and
  should not be a product promise.

The mandatory design constraint is POS-awareness. The `ship`→{beach, sailing, ocean} failure is
structural, not incidental, and Kennedy et al.'s 9/11-anger case shows the same mechanism producing a
false published finding. Both the LLM route and POS-typed embedding induction can prevent it; a plain
downloaded word list cannot.

### 6.3 Worth doing, versus shipping only closed-class categories?

**Ship closed-class first. It is not the timid option; it is the better-founded one.** Closed-class
categories are finite, enumerable, verifiable by inspection, immune to polysemy, and — per Kennedy et
al. — the case where `[VERBATIM]` "listing them all is a relatively straightforward task". The one LIWC
summary variable that is reconstructible from open sources (Analytic/CDI,
[00e](00e-analytic-reconstruction.md), r = 0.998 at corpus level) is built *entirely* from closed-class
categories. That is a complete, defensible product core with no induction risk at all.

**Then add induced content categories selectively, and only where validated.** Not ~100 categories —
a handful chosen for the register, each with ~30 seeds, each validated on the Miązek/Gamache template
(expert content validity → ICC; convergent vs open lexicons on the intersection; criterion validity
against a real outcome). Sanity-check every candidate against the five brand-copy cases from
[00f](00f-empath-fails-on-brand-copy.md) as a standing gate.

**Do not target LIWC agreement at all** — it is contractually barred as an evaluation target (§1.1) and
it is optimising toward a weak signal. **LIWC's own posemo correlates r = 0.21 with what writers say they
felt.** The published cross-lexicon agreement figures (0.876–0.906) are agreements *between instruments*,
computed on word-overlaps as thin as 204–403 words, not evidence of validity. Validate against humans and
outcomes instead, name our own constructs, and never reuse LIWC's variable names
([verify-licensing.md](verify-licensing.md) §10(8)).

**Where the differentiated value actually is** `[INFERENCE]`: Fightin' Words (Monroe et al. 2008)
computed over POS-tagged closed-class types, against a competitor corpus we assemble. It needs no
licence, no external norms — which sidesteps the register-mismatch problem in
[00-orchestrator-verified.md](00-orchestrator-verified.md) §2 — carries a published significance
threshold, and answers the question a marketer actually asks. Combined with concreteness and
age-of-acquisition norms, where the open stack is **strictly better than LIWC** rather than a substitute
([06](06-oss-lexicon-alternatives.md) §5.8–5.9), that is a product that does not need LIWC and does not
pretend to be it.

---

## Sources

Every URL below was opened by me in this session unless explicitly marked otherwise. Local files under
`research/_distill_src/` are PDFs I downloaded and text-extracted with `pdftotext -layout`.

**Primary papers obtained and extracted**
- https://aclanthology.org/D16-1057/ — landing page, Hamilton, Clark, Leskovec & Jurafsky (EMNLP 2016)
- https://aclanthology.org/D16-1057.pdf — SentProp full text (extracted locally)
- https://link.springer.com/content/pdf/10.3758/s13428-017-0875-9.pdf — Garten et al. (2018) DDR, *Behavior Research Methods* 50:344–361
- https://languagelog.ldc.upenn.edu/myl/Monroe.pdf — Monroe, Colaresi & Quinn (2008) "Fightin' Words", *Political Analysis* 16(4):372–403
- https://osf.io/download/sekf5/ — Rathje et al., PsyArXiv preprint of the PNAS paper (DOI 10.31234/osf.io/sekf5)
- https://arxiv.org/pdf/2511.07641 — Kandala & Hoemann (2025), LLMs vs traditional sentiment tools
- https://arxiv.org/abs/2511.07641 — abstract page for the same
- https://media.mola-lab.org/file/1702402975088-TextAnalysisforPsychology.pdf — Kennedy, Ashokkumar, Boyd & Dehghani (2022), Handbook ch. 1
- https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0288726&type=printable — Miązek et al. (2023), RF LIWC Polish validation
- https://www.asc.upenn.edu/sites/default/files/2021-03/Answering%20the%20Call%20for%20a%20Standard%20Reliability%20Measure%20for%20Coding%20Data.pdf — Hayes & Krippendorff
- https://www.asc.upenn.edu/sites/default/files/2021-03/Computing%20Krippendorff's%20Alpha-Reliability.pdf — Krippendorff (downloaded; contains no threshold statement)
- https://www.k-alpha.org/methodological-notes — Krippendorff's α interpretation bands, citing Marzi, Balzano & Marchiori (2024) p. 3, *MethodsX* 12:102545, and Krippendorff (2019) 4th ed.

**Pages read (HTML)**
- https://www.frontiersin.org/journals/social-psychology/articles/10.3389/frsps.2025.1460277/full — Bunt, Goddard, Reader & Gillespie (2025)
- https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0224425 — Windsor, Cupit & Windsor (2019); source of the second-hand .753 figure
- http://sentiment.christopherpotts.net/lexicons.html — Potts, Sentiment Symposium Tutorial: Lexicons (fetched with `curl -k`, de-tagged locally)
- https://github.com/williamleif/socialsent — SocialSent repo (Apache-2.0)
- https://www.cambridge.org/core/journals/political-analysis/article/abs/fightin-words-.../81B3703230D21620B81EB6E2266C7A66 — Fightin' Words metadata

**Legal primary sources**
- https://www.law.cornell.edu/supremecourt/text/499/340 — Feist Publications, Inc. v. Rural Telephone Service Co., 499 U.S. 340 (1991), full opinion (fetched, de-tagged and grepped locally)
- https://www.law.cornell.edu/uscode/text/17/102 — 17 U.S.C. §102, including §102(b)
- https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A31996L0009 — Directive 96/9/EC, Arts. 1(2), 3(1), 7(1), 7(2), 7(5)
- https://www.courtlistener.com/api/rest/v4/search/?q=%22ProCD%22%20Zeidenberg&type=o — citation verification only for ProCD, Inc. v. Zeidenberg, 86 F.3d 1447 (7th Cir. 1996)

**APIs queried**
- https://api.openalex.org/works?search=Dictionaries%20and%20distributions... — Garten et al. metadata
- https://api.openalex.org/works/https://doi.org/10.1002/ejsp.2561 — Pietraszkiewicz et al. (2019) metadata; confirmed `oa_status: closed`
- http://export.arxiv.org/api/query?search_query=all:%22lexicon+induction%22+AND+all:%22large+language+model%22 — 4 results, all bilingual lexicon induction (not applicable)
- http://export.arxiv.org/api/query?search_query=all:%22LIWC%22+AND+all:%22large+language+model%22 — 12 results

**Search engines used (result listings only)**
- https://lite.duckduckgo.com/lite/?q=... — queries on: LLM psychological dictionary validation; Krippendorff alpha thresholds; WordNet propagation; Lexicoder/Young & Soroka; Pietraszkiewicz agency-communion; DDR; Gamache regulatory focus; Boyd text analysis methods; Empath criticism; log-odds informative Dirichlet prior; LIWC leaked dictionaries (no results)
- https://html.duckduckgo.com/html/?q=... — "open alternative to LIWC" (no results); LLM/GPT-4 dictionary validation

**Fetch failures, recorded for completeness**
- https://www.pnas.org/doi/10.1073/pnas.2308950121 and `/pdf/` — HTTP 403 (used the PsyArXiv preprint instead)
- https://europepmc.org/article/MED/39133853 — returned site chrome only
- https://www.statisticshowto.com/krippendorffs-alpha/ — HTTP 403; **this is why the α ≥ .800 / ≥ .667 cutoffs remain unverified against a primary source**
- https://pmc.ncbi.nlm.nih.gov/... — blocked by network policy
- BORIS (boris.unibe.ch/id/eprint/132110), portal.research.lu.se, lup.lub.lu.se — no accessible PDF for Pietraszkiewicz et al. (2019)
- https://www.semanticscholar.org/paper/Affective-News.../fa26c8c... — empty response
- https://www.terry.uga.edu/wp-content/uploads/Gamache-Presentation-AOM-2016.pdf — HTTP 403
- api.semanticscholar.org graph search — HTTP 429 on two attempts
- https://supreme.justia.com/cases/federal/us/499/340/ — HTTP 403 (used Cornell for Feist instead)
- ProCD opinion text: courtlistener.com/api/rest/v4/opinions/ (401), law.justia.com (403), openjurist.org (403), caselaw.findlaw.com (404) — **holding therefore unverified**

**Project files relied upon (established facts, not re-verified here)**
- [00-orchestrator-verified.md](00-orchestrator-verified.md) §2, §3, §9
- [verify-licensing.md](verify-licensing.md) §2, §6.2, §8, §10
- [00f-empath-fails-on-brand-copy.md](00f-empath-fails-on-brand-copy.md)
- [06-oss-lexicon-alternatives.md](06-oss-lexicon-alternatives.md) §1, §2, §4, §5
- [00e-analytic-reconstruction.md](00e-analytic-reconstruction.md)
