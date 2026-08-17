# LIWC-22 as a Measurement Instrument — Definitive Internal Reference

**Purpose.** Reference for a team building a brand voice analysis tool on top of LIWC-derived metrics.
**Primary source.** Boyd, R. L., Ashokkumar, A., Seraj, S., & Pennebaker, J. W. (2022). *The development and psychometric properties of LIWC-22*. Austin, TX: University of Texas at Austin. 48 pp, "Last Updated: 2022-02-16".
Local plain text: `extracted/LIWC-22Manual-DevelopmentandPsychometrics.txt` (2095 lines).
Local PDF: `LIWC-22Manual-DevelopmentandPsychometrics.pdf`.
All line numbers below refer to the extracted .txt; all page numbers to the manual's own printed page numbers (PDF page index = printed page + 1).

**Verification method.** Every table was cross-checked two ways: (a) the `pdftotext -layout` text, and (b) direct PyMuPDF span extraction with x/y coordinates from the PDF, so that column alignment and — critically for Table 2 — leading-whitespace indentation could be read exactly rather than inferred. Where the two disagreed, the PDF spans won. I also rendered PDF pages 12-13 as images and read them visually.

> **Notation used throughout:** `[MANUAL]` = the source says this literally. `[INFERENCE]` = my derivation, not in the source. `UNKNOWN` = I looked and the source does not state it.

---

## 0. TL;DR for tool builders (the five things that constrain design)

1. **117 output variables** in the shipped default output (verified against the official norms workbook, which has exactly 117 variable rows). Table 2 in the manual lists only 110 of them — it omits the 7 punctuation variables. See §1.4.
2. **The four summary variables (Analytic, Clout, Authentic, Tone) are explicitly declared non-transparent and their weights are NOT disclosed** — not in the manual, not on liwc.app. They cannot be exactly reimplemented. Only Analytic has a published reconstructible formula (the CDI, from Pennebaker et al. 2014) and even that is the *paper's* formula, not necessarily LIWC-22's. See §2.
3. **Marketing / advertising / brand copy is NOT in the Test Kitchen Corpus.** The closest registers are Yelp restaurant reviews (consumer-authored, not brand-authored) and NYT articles. Table 3's norms therefore have **no brand-voice baseline**. The one advertising-derived construct is the `allure` category (§5.4).
4. **13 categories have KR-20 < 0.75** and must not be reported as precise. Full list in §7.3.
5. **The manual's own validity ceiling: r ≈ .05–.40, averaging ~.15–.20** against self-reports. Any tool claiming precision beyond that is overclaiming. See §8.

---

## 1. COMPLETE VARIABLE INVENTORY

### 1.1 The hierarchy, decoded from Table 2's indentation

I extracted the raw leading whitespace of each Category cell from the PDF. Indent depths in Table 2 page 11 are 0 / 4 / 8 / 12 / 16 spaces; on page 12 they are 0 / 4 / 8. Depth maps directly to tree level. Three anomalies to flag:

- **Drives' children are typographically NOT indented in the PDF** (`Affiliation`, `Achievement`, `Power` all sit at indent 0, same as `Drives`). But the rendered PDF image *does* show them visually indented, and the manual prose (line 469-472, and Table 3 confirms the sibling pattern) treats them as children of Drives. Table 3's version of the same rows also shows them one level in. **I treat them as children of Drives** — this is `[INFERENCE]` from context, contradicting the raw PDF indentation of Table 2.
- **`Personal pronouns` (ppron) is over-indented** to 12 spaces where its logical parent `pronoun` is at 4 and its sibling `ipron` is at 8. Table 3 indentation (`  pronoun` / `    ppron` / `  ipron`) confirms ppron and ipron are BOTH children of pronoun. `[INFERENCE]` — Table 2's 12-space indent on ppron is a typo.
- **`States` and `Motives` and `Time orientation` are bare section headers with no abbreviation, no word count, no reliability figures.** They are *not* output variables. Their children (need/want/acquire/lack/fulfill/fatigue; reward/risk/curiosity/allure; time/focuspast/focuspresent/focusfuture) are top-level output variables with no parent roll-up. Same for `Summary Variables`, `Psychological Processes`, `Expanded Dictionary`.

Canonical tree (children indented; `—` = section header, not a variable):

```
— Summary Variables
   WC
   Analytic, Clout, Authentic, Tone, WPS, BigWords, Dic     (siblings, flat)

Linguistic  (parent of everything below in this block)
   function
      pronoun
         ppron
            i, we, you, shehe, they
         ipron
      det
         article, number
      prep
      auxverb
      adverb
      conj
      negate
   verb
   adj
   quantity

— Psychological Processes
Drives
   affiliation, achieve, power
Cognition
   allnone
   cogproc
      insight, cause, discrep, tentat, certitude, differ
   memory
Affect
   tone_pos
   tone_neg
   emotion
      emo_pos
      emo_neg
         emo_anx, emo_anger, emo_sad
   swear
Social
   socbehav
      prosocial, polite, conflict, moral, comm
   socrefs
      family, friend, female, male

— Expanded Dictionary
Culture
   politic, ethnicity, tech
Lifestyle
   leisure, home, work, money, relig
Physical
   health
      illness, wellness, mental
   substances, sexual, food, death
— States
   need, want, acquire, lack, fulfill, fatigue
— Motives
   reward, risk, curiosity, allure
Perception
   attention, motion, space, visual, auditory, feeling
— Time orientation
   time, focuspast, focuspresent, focusfuture
Conversation
   netspeak, assent, nonflu, filler

(punctuation — present in output + Tables 3 & 4, ABSENT from Table 2)
AllPunc
   Period, Comma, QMark, Exclam, Apostro, OtherP
```

**Important structural note on `verb`, `adj`, `quantity`:** in Table 2 they are indented 4 spaces, i.e. children of `Linguistic` but siblings of `function`, NOT children of `function`. Table 3 confirms: `function`/`verb`/`adjective`/`quantity` all at indent 0 with `pronoun` etc. indented under `function`. `[MANUAL]`, verified by span coordinates.

**On `Physical` vs `substances`:** Table 2 page 12 puts `substances` at indent 4 (child of Physical, sibling of health). But Table 3 puts `substances` at indent 6, nested with illness/wellness/mental under `health`. **The two tables disagree.** I treat Table 2 (the definitional table) as authoritative: `substances` is a child of `Physical`. Flagged as a genuine source inconsistency.

### 1.2 Table 2 — full transcription

Hierarchy is encoded by leading `··` markers (each `··` = one level). Alpha = raw unstandardized Cronbach's α; KR-20 = Kuder–Richardson Formula 20. Both from the full 15,000-text Test Kitchen corpus.

| Category | Abbrev. | Description / most-frequent exemplars | Words/Entries | α | KR-20 |
|---|---|---|---|---|---|
| **Summary Variables** *(section header)* | | | | | |
| Word count | WC | Total word count | — | — | — |
| ··Analytical thinking | Analytic | Metric of logical, formal thinking | - | - | - |
| ··Clout | Clout | Language of leadership, status | - | - | - |
| ··Authentic | Authentic | Perceived honesty, genuineness | - | - | - |
| ··Emotional tone | Tone | Degree or positive (negative) tone | - | - | - |
| ··Words per sentence | WPS | Average words per sentence | - | - | - |
| ··Big words | BigWords | Percent words 7 letters or longer | - | - | - |
| ··Dictionary words | Dic | Percent words captured by LIWC | - | - | - |
| **Linguistic Dimensions** | Linguistic | *(no exemplars given)* | 4933 | 0.36 | 1.00 |
| Total function words | function | the, to, and, I | 499/1443 | 0.28 | 0.99 |
| ··Total pronouns | pronoun | I, you, that, it | 74/286 | 0.43 | 0.97 |
| ····Personal pronouns | ppron | I, you, my, me | 42/221 | 0.24 | 0.95 |
| ······1st person singular | i | I, me, my, myself | 6/74 | 0.49 | 0.85 |
| ······1st person plural | we | we, our, us, lets | 7/17 | 0.43 | 0.78 |
| ······2nd person | you | you, your, u, yourself | 14/59 | 0.37 | 0.82 |
| ······3rd person singular | shehe | he, she, her, his | 8/30 | 0.58 | 0.83 |
| ······3rd person plural | they | they, their, them, themsel* | 7/20 | 0.36 | **0.69** |
| ····Impersonal pronouns | ipron | that, it, this, what | 32/68 | 0.43 | 0.91 |
| ··Determiners | det | the, at, that, my | 97/293 | **-0.19** | 0.95 |
| ····Articles | article | a, an, the, alot | 3/103 | 0.12 | **0.61** |
| ····Numbers | number | one, two, first, once | 44/61 | 0.57 | 0.87 |
| ··Prepositions | prep | to, of, in, for | 83/302 | 0.16 | 0.95 |
| ··Auxiliary verbs | auxverb | is, was, be, have | 25/282 | 0.44 | 0.97 |
| ··Adverbs | adverb | so, just, about, there | 159/514 | 0.63 | 0.97 |
| ··Conjunctions | conj | and, but, so, as | 49/65 | 0.11 | 0.89 |
| ··Negations | negate | not, no, never, nothing | 8/247 | 0.49 | 0.92 |
| Common verbs | verb | is, was, be, have | 1560 | 0.60 | 0.99 |
| Common adjectives | adj | more, very, other, new | 1507 | 0.26 | 0.99 |
| Quantities | quantity | all, one, more, some | 422 | 0.45 | 0.96 |
| **Psychological Processes** *(section header)* | | | | | |
| Drives | Drives | we, our, work, us | 1477 | 0.58 | 0.98 |
| ··Affiliation | affiliation | we, our, us, help | 384 | 0.43 | 0.94 |
| ··Achievement | achieve | work, better, best, working | 277 | 0.53 | 0.92 |
| ··Power | power | own, order, allow, power | 856 | 0.67 | 0.96 |
| Cognition | Cognition | is, was, but, are | 1403 | 0.68 | 0.99 |
| ··All-or-none | allnone | all, no, never, always | 35 | 0.37 | 0.88 |
| ··Cognitive processes | cogproc | but, not, if, or, know | 1365 | 0.67 | 0.99 |
| ····Insight | insight | know, how, think, feel | 383 | 0.43 | 0.96 |
| ····Causation | cause | how, because, make, why | 169 | 0.21 | 0.90 |
| ····Discrepancy | discrep | would, can, want, could | 108 | 0.29 | 0.91 |
| ····Tentative | tentat | if, or, any, something | 230 | 0.52 | 0.94 |
| ····Certitude | certitude | really, actually, of course, real | 131 | 0.22 | 0.88 |
| ····Differentiation | differ | but, not, if, or | 325 | 0.38 | 0.94 |
| ··Memory | memory | remember, forget, remind, forgot | 26 | 0.23 | **0.64** |
| Affect | Affect | good, well, new, love | 2999 | 0.64 | 0.99 |
| ··Positive tone | tone_pos | good, well, new, love | 1020 | 0.61 | 0.98 |
| ··Negative tone | tone_neg | bad, wrong, too much, hate | 1530 | 0.62 | 0.98 |
| ··Emotion | emotion | good, love, happy, hope | 1030 | 0.61 | 0.97 |
| ····Positive emotion | emo_pos | good, love, happy, hope | 337 | 0.52 | 0.93 |
| ····Negative emotion | emo_neg | bad, hate, hurt, tired | 618 | 0.52 | 0.95 |
| ······Anxiety | emo_anx | worry, fear, afraid, nervous | 120 | 0.37 | 0.80 |
| ······Anger | emo_anger | hate, mad, angry, frustr* | 181 | 0.30 | 0.82 |
| ······Sadness | emo_sad | :(, sad, disappoint*, cry | 134 | 0.25 | 0.80 |
| ··Swear words | swear | shit, fuckin*, fuck, damn | 462 | 0.79 | 0.93 |
| Social processes | Social | you, we, he, she | 2760 | 0.43 | 0.99 |
| ··Social behavior | socbehav | said, love, say, care | 1632 | 0.49 | 0.98 |
| ····Prosocial behavior | prosocial | care, help, thank, please | 242 | 0.49 | 0.89 |
| ····Politeness | polite | thank, please, thanks, good morning | 142 | 0.58 | 0.87 |
| ····Interpersonal conflict | conflict | fight, kill, killed, attack | 305 | 0.43 | 0.88 |
| ····Moralization | moral | wrong, honor*, deserv*, judge | 356 | 0.37 | 0.90 |
| ····Communication | comm | said, say, tell, thank* | 350 | 0.42 | 0.95 |
| ··Social referents | socrefs | you, we, he, she | 1232 | 0.35 | 0.97 |
| ····Family | family | parent*, mother*, father*, baby | 194 | 0.48 | 0.89 |
| ····Friends | friend | friend*, boyfriend*, girlfriend*, dude | 102 | 0.27 | 0.75 |
| ····Female references | female | she, her, girl, woman | 254 | 0.56 | 0.89 |
| ····Male references | male | he, his, him, man | 230 | 0.62 | 0.91 |
| **Expanded Dictionary** *(section header)* | | | | | |
| Culture | Culture | car, united states, govern*, phone | 772 | 0.67 | 0.92 |
| ··Politics | politic | united states, govern*, congress*, senat* | 339 | 0.75 | 0.91 |
| ··Ethnicity | ethnicity | american, french, chinese, indian | 239 | 0.39 | 0.79 |
| ··Technology | tech | car, phone, comput*, email* | 202 | 0.41 | 0.82 |
| Lifestyle | lifestyle | work, home, school, working | 1437 | 0.67 | 0.97 |
| ··Leisure | leisure | game*, fun, play, party* | 295 | 0.57 | 0.91 |
| ··Home | home | home, house, room, bed | 122 | 0.35 | 0.83 |
| ··Work | work | work, school, working, class | 547 | 0.74 | 0.95 |
| ··Money | money | business*, pay*, price*, market* | 281 | 0.69 | 0.91 |
| ··Religion | relig | god, hell, christmas*, church | 241 | 0.60 | 0.90 |
| Physical | physical | medic*, food*, patients, eye* | 1993 | 0.74 | 0.98 |
| ··Health | health | medic*, patients, physician*, health | 715 | 0.79 | 0.92 |
| ····Illness | illness | hospital*, cancer*, sick, pain | 259 | 0.52 | 0.79 |
| ····Wellness | wellness | healthy, gym*, supported, diet | 118 | 0.31 | **0.57** |
| ····Mental health | mental | mental health, depressed, suicid*, trauma* | 126 | 0.40 | **0.63** |
| ··Substances | substances | beer*, wine, drunk, cigar* | 154 | 0.31 | **0.72** |
| ··Sexual | sexual | sex, gay, pregnan*, dick | 357 | 0.53 | 0.86 |
| ··Food | food | food*, drink*, eat, dinner* | 379 | 0.76 | 0.93 |
| ··Death | death | death*, dead, die, kill | 109 | 0.46 | 0.83 |
| **States** *(section header)* | | | | | |
| ··Need | need | have to, need, had to, must | 55 | 0.11 | 0.76 |
| ··Want | want | want, hope, wanted, wish | 56 | 0.19 | 0.76 |
| ··Acquire | acquire | get, got, take, getting | 74 | 0.15 | 0.85 |
| ··Lack | lack | don't have, didn't have, *less, hungry | 89 | **0.03** | **0.65** |
| ··Fulfilled | fulfill | enough, full, complete, extra | 49 | **0.04** | **0.68** |
| ··Fatigue | fatigue | tired, bored, don't care, boring | 66 | 0.27 | **0.63** |
| **Motives** *(section header)* | | | | | |
| ··Reward | reward | opportun*, win, gain*, benefit* | 62 | 0.37 | **0.74** |
| ··Risk | risk | secur*, protect*, pain, risk* | 128 | 0.28 | 0.86 |
| ··Curiosity | curiosity | scien*, look* for, research*, wonder | 76 | 0.26 | 0.79 |
| ··Allure | allure | have, like, out, know | 105 | 0.68 | 0.98 |
| Perception | Perception | in, out, up, there | 1834 | 0.59 | 0.99 |
| ··Attention | attention | look, look* for, watch, check | 130 | 0.16 | 0.86 |
| ··Motion | motion | go, come, went, came | 485 | 0.42 | 0.97 |
| ··Space | space | in, out, up, there | 617 | 0.41 | 0.98 |
| ··Visual | visual | see, look, eye*, saw | 226 | 0.49 | 0.94 |
| ··Auditory | auditory | sound*, heard, hear, music | 255 | 0.49 | 0.91 |
| ··Feeling | feeling | feel, hard, cool, felt | 157 | 0.32 | 0.90 |
| **Time orientation** *(section header)* | | | | | |
| ··Time | time | when, now, then, day | 464 | 0.50 | 0.97 |
| ··Past focus | focuspast | was, had, were, been | 699 | 0.71 | 0.98 |
| ··Present focus | focuspresent | is, are, I'm, can | 373 | 0.60 | 0.96 |
| ··Future focus | focusfuture | will, going to, have to, may | 138 | 0.32 | 0.92 |
| Conversational | Conversation | yeah, oh, yes, okay | 500 | 0.73 | 0.96 |
| ··Netspeak | netspeak | :), u, lol, haha* | 439 | 0.73 | 0.96 |
| ··Assent | assent | yeah, yes, okay, ok | 50 | 0.41 | **0.72** |
| ··Nonfluencies | nonflu | oh, um, uh, i i | 21 | 0.49 | **0.74** |
| ··Fillers | filler | rr*, wow, sooo*, youknow | 24 | 0.23 | **0.61** |

Table 2 footnote, verbatim (manual p.12, txt lines 569-573):

> "*Notes: "Words/Entries in category" refers to the number of different words and/or entries that make up the variable category. For function words, two numbers are included: number of different key words in the category and the total number of entries. For example, there are only about 8 primary negation words (e.g., wasn't, isn't) which are parts of 247 different entries (e.g., "wasn't happy"). All alphas were computed on a sample of 15,000 texts from the Test Kitchen corpus (see Table 1). For the purpose of "translating" LIWC category internal consistencies with relation to what one might expect to see in other assessment methods, such as self-report questionnaires, we recommend that readers focus primarily on the Kuder–Richardson Formula 20 (KR-20) values."

### 1.3 The `X/Y` word-count notation

For 15 function-word rows the count is `keywords/entries` (e.g. `negate` = `8/247`). The 8 are the base negation words; the 247 are the total dictionary entries those 8 participate in, including **multi-word entries** like `"wasn't happy"`. This is the single most important mechanical fact in the whole manual for a reimplementation: **the LIWC-22 dictionary contains multi-word phrase entries, and negation is handled by enumerating negated phrases as dictionary entries, not by any parser-level negation-scope rule.** See §9.

Rows using `X/Y`: function 499/1443, pronoun 74/286, ppron 42/221, i 6/74, we 7/17, you 14/59, shehe 8/30, they 7/20, ipron 32/68, det 97/293, article 3/103, number 44/61, prep 83/302, auxverb 25/282, adverb 159/514, conj 49/65, negate 8/247. (17 rows.) All other rows have a single number.

### 1.4 EXACT TOTAL COUNT OF VARIABLES

**Answer: 117 output variables in the default LIWC-22 output.**

How I arrived at it:
1. Table 2 has **110 rows that carry an abbreviation** (i.e. are actual variables). Programmatic count from the PDF spans, minus the 6 pure section headers (Summary Variables, Psychological Processes, Expanded Dictionary, States, Motives, Time orientation) and minus repeated table-header/caption rows.
2. Table 2 **omits the 7 punctuation variables** (`AllPunc`, `Period`, `Comma`, `QMark`, `Exclam`, `Apostro`, `OtherP`) even though they appear in Table 3 (manual p.16, txt 774-780) and Table 4 (p.23, txt 1123-1129). 110 + 7 = **117**.
3. **Independent confirmation:** the official companion norms workbook that the manual's own footnote 3 (txt 641-643) points to —
   `https://www.liwc.app/static/documents/LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx`
   (downloaded 2026-07-30, dated "2022-12-14", saved locally at `research/LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx`) — contains **exactly 117 variable rows**, in this order: WC, Analytic, Clout, Authentic, Tone, WPS, BigWords, Dic, Linguistic, function, pronoun, ppron, i, we, you, shehe, they, ipron, det, article, number, prep, auxverb, adverb, conj, negate, verb, adj, quantity, Drives, affiliation, achieve, power, Cognition, allnone, cogproc, insight, cause, discrep, tentat, certitude, differ, memory, Affect, tone_pos, tone_neg, emotion, emo_pos, emo_neg, emo_anx, emo_anger, emo_sad, swear, Social, socbehav, prosocial, polite, conflict, moral, comm, socrefs, family, friend, female, male, Culture, politic, ethnicity, tech, Lifestyle, leisure, home, work, money, relig, Physical, health, illness, wellness, mental, substances, sexual, food, death, need, want, acquire, lack, fulfill, fatigue, reward, risk, curiosity, allure, Perception, attention, motion, space, visual, auditory, feeling, time, focuspast, focuspresent, focusfuture, Conversation, netspeak, assent, nonflu, filler, AllPunc, Period, Comma, QMark, Exclam, Apostro, OtherP.
4. Table 3 (p.15-16) and Table 4 (p.22-23) also each list **117** variables. Three independent counts agree.

**Caveats on the count:**
- 117 counts `WC` as a variable. If you exclude WC (a raw count, not a score), it's 116.
- Of the 117, **113 are directly computable** (WC, WPS, BigWords, Dic, and 109 percentage-of-words categories). **4 are not** (Analytic, Clout, Authentic, Tone). See §2.
- The manual never states a total anywhere. **The number 117 is my count, not a quoted figure.** `[INFERENCE]`, but triple-verified.
- LIWC-22 the *application* also ships the LIWC2001, LIWC2007 and LIWC2015 dictionaries (txt 980-983), which produce different variable sets. And the Dictionary Workbench lets users define arbitrary categories. So "117" is specific to the default LIWC-22 dictionary.
- Note 6 categories in Table 2 have capitalized abbreviations that differ in case from the workbook (`physical` in Table 2 vs `Physical` in the workbook; `lifestyle` vs `Lifestyle`). **Case of column headers is not stable across the manual's own tables** — do not key on case.

### 1.5 Dictionary size

`[MANUAL]` txt 203-204, p.5: *"The internal dictionary is composed of over 12,000 words, word stems, phrases, and select emoticons."* The Linguistic parent row in Table 2 reports 4933 entries — that is the Linguistic branch only, not the whole dictionary.

---

## 2. THE FOUR SUMMARY VARIABLES — CAN THEY BE REIMPLEMENTED?

### 2.1 The decisive passage (verbatim)

Manual p.7, Step 7 of dictionary development, txt lines 304-311:

> "**Step 7. Addition of Summary Variables.** In addition to standard LIWC dimensions based on percentage of total words, four summary variables were calculated: analytical thinking (Pennebaker et al., 2014), clout (Kacewicz et al., 2014), authenticity (M. L. Newman et al., 2003), and emotional tone (Cohn et al., 2004). Each summary variable builds upon previously-published research from our lab; measures are calculated, then converted to percentiles based on standardized scores from large comparison corpora. **The summary variables are the only non-transparent dimensions in the LIWC-22 output.** The summary measures have been adjusted against new norms but are conceptually consistent with the scores calculated in LIWC2015."

Manual p.16, Table 3 Notes, txt line 784:

> "The Summary Variables from Analytic Thinking to Emotional Tone are standardized composite variables transformed to a scale from 1 to 100."

### 2.2 VERDICT: NO. The manual does NOT disclose coefficients or weights.

- Searching the entire manual for `coefficient` returns only two hits, both about reliability coefficients (txt 398, 410) — neither about summary-variable weights.
- Searching for `weight` returns **zero hits**.
- Searching for `z-score` / `z score` returns **zero hits**.
- `percentile` appears exactly once (txt 308), in the passage above.
- `standardiz` appears 3 times (txt 309, 423, 784) — none give a formula.
- **There is no equation anywhere in the 48-page manual.**

What the manual DOES tell you about the computation, exhaustively:
1. Each is a **composite** of other LIWC variables (implied by "standard LIWC dimensions" + "composite variables").
2. Raw composite → **standardized score** → **percentile**, against "large comparison corpora."
3. Final output is on a **1 to 100** scale (Table 3 note). Note: liwc.app's help page says "ranging from 1 to 99" — a minor inconsistency between the manual and the website.
4. Each derives from one named prior paper.
5. Nothing else. No inputs, no signs, no weights, no reference distribution parameters.

`UNKNOWN`: the exact composite formula; which categories enter each; the signs; the reference corpus used for standardization; whether standardization is z-then-normal-CDF or empirical-percentile; what happens with short texts.

### 2.3 Corroboration from a third-party systematic review

Sajadi, Damevski & Chatterjee (2025), *Psycholinguistic Analyses in Software Engineering Text: A Systematic Literature Review*, arXiv:2503.05992v2 — local text at `extracted/2503.05992v2.txt`, lines 233-236:

> "The Summary Variables stand as the only non-transparent dimensions within the LIWC program, as the precise calculations leading to the values assigned to these categories remain unknown."

Independent researchers reading the same manual reached the same conclusion.

### 2.4 The vendor's own website confirms proprietariness

`https://www.liwc.app/help/liwc` (fetched 2026-07-30), verbatim quote returned:

> "Although the algorithms are proprietary, you can compute them by going to the research articles on which they are based."

Also from that page: *"The numbers are standardized scores that have been converted to percentiles (based on the area under a normal curve)"*, with a stated range of *"ranging from 1 to 99."* And, notably: **Analytic Thinking cannot be produced from user-supplied dictionaries because its computation "relies on LIWC-22's internal dictionaries."** And: short/sparse texts may yield **no score at all** — LIWC-22 treats these as missing "rather than providing an inaccurate score that is essentially meaningless." That page also identifies Analytic Thinking historically as the **Categorical-Dynamic Index (CDI)**, "a factor-analytically derived dimension based on several categories of function words."

### 2.5 Per-variable detail

#### Analytic (Analytical thinking)
- **Construct claimed:** "Metric of logical, formal thinking" (Table 2). High = formal, logical, hierarchical thinking; low = narrative, informal, here-and-now.
- **Origin paper:** Pennebaker, J. W., Chung, C. K., Frazee, J., Lavergne, G. M., & Beaver, D. I. (2014). *When small words foretell academic success: The case of college admissions essays.* PLOS ONE, 9(12), e115844. https://doi.org/10.1371/journal.pone.0115844 (manual References, txt 1411-1413).
- **Reconstructible?** Partially — this is the ONLY one of the four with a published closed-form formula. From the source paper (fetched from https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0115844), verbatim:
  > "CDI = 30 + article + preposition - personal pronoun - impersonal pronoun – auxiliary verb – conjunction – adverb – negation."

  Positive: articles, prepositions. Negative: ppron, ipron, auxverb, conj, adverb, negate. Constant 30, added "so that the resultant score was typically positive." Inputs are per-text percentages of total words. The paper's PCA gave one factor explaining 35.1% of variance; the additive index correlates r = .98 with the factor-score version; the 8-item index had unstandardized α = .71.
- **BUT:** the CDI is the *paper's* unit-weighted index in raw units. LIWC-22's `Analytic` is a *percentile on 1-100*. The mapping from CDI to percentile is UNKNOWN, and LIWC-22 may not even use the unit weights (the paper also had a factor-score version). Reimplementing CDI gives you a *correlate* of Analytic, not Analytic.
- Table 4 reports LIWC-22 Analytic vs LIWC2015 Analytic r = 0.99 — so the construct was essentially unchanged 2015→22, only re-normed (LIWC2015 mean 59.5 → LIWC-22 mean 49.6).

#### Clout
- **Construct claimed:** "Language of leadership, status" (Table 2).
- **Origin paper:** Kacewicz, E., Pennebaker, J. W., Davis, M., Jeon, M., & Graesser, A. C. (2014). *Pronoun use reflects standings in social hierarchies.* Journal of Language and Social Psychology, 33(2), 125–143. https://doi.org/10.1177/0261927X13502654 (txt 1342-1344).
- **Reconstructible?** No. I attempted to fetch the paper (Sage landing page returned no article text — paywalled). **I could not verify any formula from the primary source.** The literature consensus (not verified by me against a primary source) is that Clout rises with `we` and `you` and falls with `i` and `swear`/`negate`, but I will not state weights I have not seen. `UNKNOWN`.
- Table 4: LIWC-22 vs LIWC2015 r = 0.95. Mean shifted substantially: 62.5 → 49.6, SD 22.1 → 28.4. **Any threshold calibrated on LIWC2015 Clout is off by ~13 points in LIWC-22.**

#### Authentic (Authenticity)
- **Construct claimed:** "Perceived honesty, genuineness" (Table 2).
- **Origin paper:** Newman, M. L., Pennebaker, J. W., Berry, D. S., & Richards, J. M. (2003). *Lying words: Predicting deception from linguistic styles.* Personality and Social Psychology Bulletin, 29(5), 665–675. https://doi.org/10.1177/0146167203029005010 (txt 1395-1397).
- **Reconstructible?** No. The source paper reports a discriminant/logistic deception classifier, not a named published index that maps onto LIWC's Authentic. `UNKNOWN`.
- Table 4: r = 0.94. Mean 42.7 → 50.0.
- **Naming caution for a brand tool:** the construct is *perceived* honesty derived from a **deception-detection** study. It does not measure whether a brand is honest. Presenting it as an honesty score is a misrepresentation of the instrument.

#### Tone (Emotional tone)
- **Construct claimed:** "Degree or positive (negative) tone" (Table 2 — note the manual's own typo, "or" for "of"). Website: "the higher the number, the more positive the tone... Numbers below 50 suggest a more negative emotional tone."
- **Origin paper:** Cohn, M. A., Mehl, M. R., & Pennebaker, J. W. (2004). *Linguistic markers of psychological change surrounding September 11, 2001.* Psychological Science, 15(10), 687–693. https://doi.org/10.1111/j.0956-7976.2004.00741.x (txt 1289-1291).
- **Reconstructible?** No. `UNKNOWN`. It is a single bipolar composite of positive and negative tone; the exact combination and standardization are undisclosed.
- Table 4: r = 0.84 — **the LOWEST old/new correlation of the four summary variables.** Mean 55.9 → 48.2. This is a direct consequence of the tone_pos/tone_neg dictionaries being reconceptualized from "emotion" to "sentiment" (see §6).

### 2.6 Design implications `[INFERENCE]`

1. **You cannot compute Analytic/Clout/Authentic/Tone yourself.** If the tool must report them, it must call licensed LIWC-22 (desktop GUI, its CLI, or Receptiviti's commercial offering).
2. **Licensing gate:** the manual's own cover page (txt 16-18) — *"The LIWC-22 program is owned and distributed by Pennebaker Conglomerates and is intended for academic, university-based research purposes only. For all other uses of LIWC (e.g., commercial use, non-profit organization use), Receptiviti, Inc. has exclusive distribution rights."* A commercial brand-voice product needs a Receptiviti license, not a LIWC-22 academic license. Pricing: `UNKNOWN` (not in any source I opened).
3. If you build your own metrics, build them on the **113 transparent variables** and give them your own names. Do not label a home-grown composite "Clout" or "Tone" — it will not match LIWC's and the divergence will be invisible to users.
4. Percentile-scaled variables are **not linear in the underlying construct** and are **not comparable across corpora with different reference distributions**. Averaging percentiles across documents is statistically wrong. `[INFERENCE]`

---

## 3. WPS, BigWords, Dic — EXACT DEFINITIONS

All three from Table 2 (manual p.11) plus the Table 3 Notes (p.16, txt 784-786).

| Var | Table 2 description (verbatim) | Table 3 Notes gloss (verbatim) |
|---|---|---|
| `WPS` | "Average words per sentence" | (listed as exempt from percentage scaling) |
| `BigWords` | "Percent words 7 letters or longer" | "Big words refer to the percentage of total words that are 7 letters or longer." |
| `Dic` | "Percent words captured by LIWC" | "Dictionary words refer to the percentage of words that were counted by LIWC within each text." |

Additional facts:
- **WPS.** A mean over sentences. `UNKNOWN`: the sentence-boundary algorithm. The manual never states how sentences are delimited in LIWC-22. (The LIWC2001 manual does discuss it — abbreviations like "N.Y." absorb the final period rather than ending a sentence — but LIWC-22 "completely rebuilt the text processing engine" (txt 222) so 2001 behaviour cannot be assumed to carry over.) **This matters enormously for brand copy**, which is full of fragments, headlines, and bullet lists. Note Table 3 Twitter WPS = 30.79 with SD = 100.62 — an SD 3.3× the mean, i.e. WPS is wildly unstable on texts without conventional sentence punctuation. Treat WPS as unreliable for marketing copy. `[INFERENCE]` from the reported SD.
- **BigWords.** ≥7 letters. Replaces LIWC2015's `Sixltr` (>6 letters) — Table 4 shows Big words r = 1.00 with the 2015 equivalent and identical means (17.2/6.7 both versions), so the two are operationally the same measure despite the rename. `UNKNOWN`: whether hyphenated compounds, numerals, or emoji count toward "letters."
- **Dic.** Manual p.14, txt 617-619, verbatim: *"Across analyses of various types of verbal behavior (speech, social media posts, personal writing, formal writing, etc.) the LIWC-22 dictionary captures, on average, between 80% and 90% of all words people use."* This is the answer to "what percentage of words does the dictionary capture." Table 3 puts Dic at 93.60 (Conversations) down to 80.34 (NYT); the full norms workbook spans 94.50 (SOC) to 80.34 (NYT), overall total 88.04.
- `Dic` was also used as an **inclusion filter** for the Test Kitchen Corpus: files needed "a minimum LIWC 'Dic' score of 65 (meaning that at least 65% of the words in the file were captured by all LIWC2015 dictionaries" (txt 1544-1546). **The norms are therefore conditioned on Dic ≥ 65** — a selection effect. `[INFERENCE]` on the consequence; the filter itself is `[MANUAL]`.

---

## 4. TABLE 3 — THE NORMS (highest-accuracy transcription)

### 4.1 What the corpora are and their register

Table 3 gives only 5 columns, not all 15 corpora. Notes verbatim (p.16, txt 782-783):

> "The corpora include aggregated Twitter posts (Twitter), natural conversations (Conv), blog entries (Blogs), New York Times articles NYT), and the 11 remaining Test Kitchen corpora (Other). The Twitter and Blog samples reflect up to 10,000 words selected from 1,000 different individuals' Twitter or blogging histories."

Register, per the manual's own framing (p.14, txt 626-628): *"highlighting distinctions between different 'types' of language data, ranging from highly informal (e.g., social media posts, conversations) to highly formal (e.g., newspaper articles)."*

| Column | N | Corpus | Register | Notes |
|---|---|---|---|---|
| Twitter | 1,000 | aggregated tweets, per-individual timelines | **Highly informal**, written, public, broadcast-to-followers | up to 10,000 words per person; hashtags/URLs/usernames removed |
| Conv | 1,000 | natural conversations (EAR recordings, speed dating, get-to-know-you, group tasks, public-space mics) | **Highly informal**, SPOKEN, transcribed, dyadic/small-group | mostly college students 18-30 |
| Blogs | 1,000 | blogger.com personal blogs, 1999-2004 | **Informal**, written, personal, public | full blog histories aggregated per person |
| NYT | 1,000 | New York Times articles 1989-2017 | **Highly formal**, written, edited, professional/journalistic | editorials, features, opinion, news, letters |
| Others | 11,000 | the other 11 Test Kitchen corpora pooled | **Mixed** — pooling formal (Speeches, Novels, Applications) with informal (Reddit, Facebook, Yelp, SOC, TAT, Emails, Movies, Short Stories) | **This column is a mixture and is NOT a usable register baseline.** `[INFERENCE]` |

**Critical:** none of these five is marketing/brand copy. **For brand-voice work the "Others" column is the least useful of the five** because it averages Congressional speeches with Yelp reviews. Use the full 15-corpus workbook (§4.4) instead, which breaks out all 15 separately.

### 4.2 Table 3, part 1 (manual p.15) — mean (SD)

Every cell below was read from PDF spans with x-coordinate column assignment and cross-checked against the layout text. Hierarchy shown with `··`.

| Category | Twitter mean | Twitter SD | Conv mean | Conv SD | Blogs mean | Blogs SD | NYT mean | NYT SD | Others mean | Others SD |
|---|---|---|---|---|---|---|---|---|---|---|
| **Texts (N)** | 1,000 | | 1,000 | | 1,000 | | 1,000 | | 11,000 | |
| **Summary Variables** | | | | | | | | | | |
| Word count | 4442.1 | 2858.2 | 613.7 | 495.2 | 2144.4 | 1919.6 | 744.1 | 493.6 | 2101.1 | 2511.7 |
| Analytic | 42.86 | 27.48 | 11.03 | 9.27 | 38.70 | 23.20 | 87.62 | 12.41 | 51.27 | 28.08 |
| Clout | 49.10 | 28.36 | 61.01 | 21.01 | 29.99 | 23.45 | 53.90 | 17.59 | 49.99 | 29.27 |
| Authentic | 52.33 | 25.58 | 55.20 | 22.44 | 68.08 | 23.50 | 28.90 | 19.61 | 49.52 | 28.39 |
| Tone | 68.00 | 26.36 | 63.88 | 24.51 | 44.99 | 20.48 | 37.08 | 22.30 | 46.24 | 25.95 |
| Words/sentence | 30.79 | 100.62 | 5.77 | 2.20 | 14.27 | 6.03 | 19.88 | 6.21 | 17.01 | 26.22 |
| Big words | 15.98 | 5.63 | 11.34 | 2.80 | 14.19 | 4.21 | 24.77 | 4.54 | 17.48 | 6.70 |
| Dictionary words | 83.53 | 7.54 | 93.60 | 2.55 | 88.30 | 6.36 | 80.34 | 5.61 | 88.50 | 4.98 |
| Linguistic variables | 63.69 | 9.59 | 79.10 | 4.28 | 71.51 | 7.28 | 58.79 | 6.41 | 70.10 | 7.13 |
| function | 47.45 | 8.39 | 58.68 | 4.16 | 56.62 | 6.52 | 46.75 | 5.33 | 55.46 | 6.45 |
| ··pronoun | 15.38 | 5.17 | 17.54 | 2.77 | 16.28 | 4.03 | 7.65 | 3.20 | 15.02 | 4.80 |
| ····ppron | 11.10 | 4.16 | 9.77 | 2.39 | 11.04 | 3.35 | 4.15 | 2.65 | 10.29 | 3.93 |
| ······i | 5.49 | 3.57 | 3.02 | 1.53 | 6.27 | 2.98 | 0.67 | 1.22 | 4.42 | 3.41 |
| ······we | 0.97 | 1.02 | 0.84 | 0.84 | 0.91 | 0.83 | 0.38 | 0.57 | 0.91 | 1.23 |
| ······you | 3.06 | 1.62 | 4.24 | 1.70 | 1.34 | 1.32 | 0.36 | 0.64 | 1.49 | 1.82 |
| ······shehe | 0.84 | 0.71 | 0.76 | 1.04 | 1.56 | 1.47 | 1.64 | 1.62 | 2.28 | 2.79 |
| ······they | 0.54 | 0.39 | 0.79 | 0.69 | 0.71 | 0.58 | 0.70 | 0.61 | 0.96 | 1.12 |
| ··ipron | 4.29 | 1.58 | 7.77 | 1.87 | 5.24 | 1.56 | 3.50 | 1.46 | 4.73 | 1.90 |
| ··determiners | 11.51 | 2.63 | 10.80 | 2.20 | 13.83 | 2.37 | 15.53 | 2.12 | 14.79 | 2.76 |
| ····article | 4.62 | 1.73 | 2.80 | 1.19 | 6.06 | 1.89 | 9.26 | 1.83 | 7.11 | 2.32 |
| ····number | 2.49 | 2.00 | 2.27 | 2.64 | 2.03 | 1.72 | 3.24 | 2.91 | 2.01 | 2.63 |
| ··preposition | 10.78 | 2.87 | 11.91 | 2.31 | 12.84 | 2.04 | 14.63 | 1.80 | 13.41 | 2.65 |
| ··auxiliar verb | 7.97 | 2.51 | 13.14 | 2.05 | 8.99 | 1.92 | 5.72 | 1.78 | 8.59 | 2.75 |
| ··adverb | 5.10 | 1.83 | 8.97 | 2.16 | 6.34 | 1.68 | 3.23 | 1.44 | 5.08 | 2.17 |
| ··conjunction | 4.24 | 1.44 | 7.02 | 2.00 | 6.74 | 1.46 | 5.45 | 1.34 | 6.30 | 1.85 |
| ··negations | 1.92 | 1.02 | 2.50 | 1.22 | 1.80 | 0.79 | 0.77 | 0.55 | 1.59 | 1.06 |
| verb | 16.33 | 3.80 | 22.48 | 3.13 | 17.78 | 3.17 | 11.51 | 2.96 | 17.00 | 4.18 |
| adjective | 6.48 | 2.11 | 6.71 | 1.83 | 5.95 | 1.15 | 5.93 | 1.61 | 5.93 | 1.74 |
| quantity | 3.44 | 1.13 | 4.16 | 1.50 | 4.28 | 1.14 | 4.59 | 2.11 | 4.01 | 1.73 |
| Drives | 4.74 | 2.32 | 2.96 | 1.62 | 3.81 | 1.55 | 5.41 | 2.63 | 4.48 | 2.35 |
| ··affiliation | 2.31 | 1.47 | 1.53 | 1.08 | 1.93 | 1.12 | 1.41 | 1.05 | 2.00 | 1.51 |
| ··achieve | 1.29 | 1.19 | 0.97 | 0.71 | 1.00 | 0.55 | 1.34 | 1.02 | 1.27 | 1.07 |
| ··power | 1.22 | 1.15 | 0.50 | 0.63 | 0.93 | 0.82 | 2.85 | 2.30 | 1.27 | 1.22 |
| Cognition | 10.25 | 3.24 | 15.46 | 3.21 | 12.84 | 3.11 | 8.63 | 3.15 | 11.89 | 3.56 |
| ··allnone | 1.62 | 0.83 | 1.97 | 1.10 | 1.45 | 0.68 | 0.58 | 0.51 | 1.32 | 0.88 |
| ··cogproc | 8.57 | 2.84 | 13.36 | 3.12 | 11.30 | 2.84 | 7.95 | 2.96 | 10.49 | 3.32 |
| ····insight | 1.85 | 0.84 | 3.30 | 1.36 | 2.55 | 1.03 | 1.54 | 0.99 | 2.40 | 1.19 |
| ····cause | 1.18 | 0.60 | 1.54 | 0.79 | 1.37 | 0.56 | 1.26 | 0.73 | 1.38 | 0.81 |
| ····discrep | 1.81 | 0.79 | 1.82 | 0.96 | 1.83 | 0.71 | 0.94 | 0.68 | 1.77 | 0.97 |
| ····tentat | 1.51 | 0.69 | 3.25 | 1.44 | 2.43 | 0.94 | 1.43 | 0.92 | 2.07 | 1.32 |
| ····certitude | 0.59 | 0.41 | 1.23 | 0.81 | 0.73 | 0.42 | 0.30 | 0.36 | 0.60 | 0.59 |
| ····differ | 2.46 | 1.05 | 3.93 | 1.25 | 3.48 | 0.99 | 2.81 | 1.20 | 3.13 | 1.39 |
| ··memory | 0.12 | 0.12 | 0.08 | 0.18 | 0.11 | 0.14 | 0.04 | 0.12 | 0.09 | 0.17 |
| Affect | 8.96 | 4.48 | 5.50 | 2.23 | 5.54 | 1.64 | 3.79 | 1.67 | 5.13 | 2.25 |
| ··tone_pos | 6.05 | 4.52 | 4.18 | 2.05 | 3.39 | 1.16 | 2.33 | 1.25 | 3.32 | 1.84 |
| ··tone_neg | 1.85 | 1.07 | 1.01 | 0.81 | 1.76 | 0.93 | 1.38 | 1.25 | 1.55 | 1.10 |
| ··emotion | 3.02 | 2.13 | 2.06 | 1.52 | 2.12 | 1.08 | 0.80 | 0.68 | 1.82 | 1.43 |
| ····emo_pos | 2.03 | 1.96 | 1.44 | 1.34 | 1.17 | 0.71 | 0.35 | 0.42 | 1.03 | 1.07 |
| ····emo_neg | 0.76 | 0.56 | 0.44 | 0.46 | 0.81 | 0.59 | 0.38 | 0.44 | 0.67 | 0.65 |
| ······emo_anx | 0.10 | 0.11 | 0.06 | 0.14 | 0.14 | 0.19 | 0.08 | 0.15 | 0.14 | 0.22 |
| ······emo_anger | 0.18 | 0.20 | 0.09 | 0.20 | 0.18 | 0.26 | 0.11 | 0.24 | 0.13 | 0.23 |
| ······emo_sad | 0.17 | 0.23 | 0.05 | 0.15 | 0.15 | 0.23 | 0.06 | 0.15 | 0.13 | 0.26 |
| ··swear | 1.08 | 1.42 | 0.18 | 0.44 | 0.33 | 0.53 | 0.02 | 0.09 | 0.20 | 0.46 |
| Social processes | 13.76 | 4.83 | 11.45 | 2.97 | 10.50 | 3.27 | 10.09 | 3.69 | 12.32 | 4.21 |
| ··socbehav | 5.15 | 3.99 | 2.88 | 1.31 | 3.48 | 1.21 | 3.90 | 1.93 | 3.88 | 1.71 |
| ····prosocial | 1.17 | 0.97 | 0.40 | 0.47 | 0.44 | 0.35 | 0.54 | 0.54 | 0.78 | 0.84 |
| ····polite | 1.17 | 3.74 | 0.31 | 0.37 | 0.21 | 0.24 | 0.08 | 0.22 | 0.36 | 0.52 |
| ····conflict | 0.27 | 0.25 | 0.10 | 0.19 | 0.23 | 0.26 | 0.41 | 0.67 | 0.22 | 0.32 |
| ····moralization | 0.40 | 0.40 | 0.14 | 0.25 | 0.28 | 0.26 | 0.30 | 0.47 | 0.25 | 0.33 |
| ····communication | 1.78 | 0.97 | 1.48 | 0.94 | 1.58 | 0.75 | 1.81 | 1.18 | 1.57 | 1.14 |
| ··social referents | 8.51 | 2.66 | 8.43 | 2.35 | 6.82 | 2.50 | 5.95 | 2.75 | 8.33 | 3.70 |
| ····family | 0.52 | 0.87 | 0.21 | 0.39 | 0.43 | 0.51 | 0.33 | 0.72 | 0.43 | 0.62 |
| ····friend | 0.30 | 0.29 | 0.20 | 0.34 | 0.20 | 0.26 | 0.06 | 0.16 | 0.16 | 0.30 |
| ····female | 0.79 | 0.63 | 0.55 | 0.81 | 0.92 | 1.10 | 0.71 | 1.28 | 1.56 | 2.44 |
| ····male | 1.23 | 0.96 | 0.72 | 0.85 | 1.38 | 1.28 | 1.48 | 1.54 | 1.58 | 1.84 |

### 4.3 Table 3, part 2 (manual p.16) — mean (SD)

| Category | Twitter mean | Twitter SD | Conv mean | Conv SD | Blogs mean | Blogs SD | NYT mean | NYT SD | Others mean | Others SD |
|---|---|---|---|---|---|---|---|---|---|---|
| **Expanded Dictionary** | | | | | | | | | | |
| Culture | 0.89 | 1.25 | 0.54 | 0.65 | 0.93 | 1.00 | 2.18 | 2.24 | 0.74 | 1.16 |
| ··politic | 0.42 | 0.92 | 0.10 | 0.24 | 0.29 | 0.72 | 1.29 | 1.90 | 0.35 | 0.94 |
| ··ethnicity | 0.16 | 0.32 | 0.16 | 0.38 | 0.13 | 0.28 | 0.43 | 0.70 | 0.12 | 0.33 |
| ··technology | 0.32 | 0.69 | 0.29 | 0.44 | 0.52 | 0.57 | 0.46 | 0.91 | 0.27 | 0.52 |
| Lifestyle | 3.88 | 2.60 | 4.34 | 2.29 | 3.37 | 1.71 | 5.94 | 3.16 | 4.25 | 2.72 |
| ··leisure | 0.98 | 0.78 | 0.82 | 0.95 | 0.81 | 0.67 | 1.07 | 1.41 | 0.54 | 0.73 |
| ··home | 0.26 | 0.43 | 0.28 | 0.44 | 0.38 | 0.39 | 0.33 | 0.57 | 0.41 | 0.53 |
| ··work | 1.70 | 2.30 | 2.85 | 1.97 | 1.48 | 1.27 | 3.39 | 2.45 | 2.55 | 2.44 |
| ··money | 0.54 | 0.74 | 0.40 | 0.49 | 0.47 | 0.63 | 1.36 | 2.01 | 0.73 | 1.27 |
| ··religion | 0.53 | 1.16 | 0.11 | 0.24 | 0.34 | 0.65 | 0.23 | 0.65 | 0.20 | 0.42 |
| Physical | 2.17 | 1.23 | 1.01 | 1.05 | 1.93 | 1.21 | 1.58 | 2.03 | 2.67 | 2.34 |
| ··health | 0.45 | 0.58 | 0.21 | 0.40 | 0.40 | 0.45 | 0.51 | 1.23 | 0.85 | 1.50 |
| ····illness | 0.12 | 0.21 | 0.05 | 0.17 | 0.12 | 0.17 | 0.16 | 0.58 | 0.23 | 0.47 |
| ····wellness | 0.05 | 0.10 | 0.02 | 0.10 | 0.04 | 0.17 | 0.04 | 0.18 | 0.05 | 0.18 |
| ····mental | 0.04 | 0.08 | 0.01 | 0.07 | 0.04 | 0.09 | 0.03 | 0.14 | 0.04 | 0.14 |
| ····substances | 0.08 | 0.23 | 0.03 | 0.12 | 0.06 | 0.18 | 0.05 | 0.29 | 0.06 | 0.22 |
| ··sexual | 0.13 | 0.23 | 0.04 | 0.20 | 0.11 | 0.29 | 0.08 | 0.29 | 0.08 | 0.25 |
| ··food | 0.61 | 0.68 | 0.33 | 0.67 | 0.47 | 0.67 | 0.42 | 1.28 | 0.74 | 1.73 |
| ··death | 0.17 | 0.26 | 0.04 | 0.14 | 0.11 | 0.17 | 0.18 | 0.43 | 0.15 | 0.28 |
| **States** | | | | | | | | | | |
| need | 0.48 | 0.32 | 0.53 | 0.60 | 0.52 | 0.36 | 0.27 | 0.35 | 0.52 | 0.55 |
| want | 0.49 | 0.39 | 0.48 | 0.45 | 0.45 | 0.35 | 0.14 | 0.20 | 0.39 | 0.41 |
| acquire | 0.87 | 0.49 | 0.96 | 0.62 | 0.92 | 0.45 | 0.52 | 0.43 | 0.84 | 0.62 |
| lack | 0.08 | 0.11 | 0.14 | 0.30 | 0.14 | 0.17 | 0.08 | 0.18 | 0.14 | 0.29 |
| fulfill | 0.11 | 0.29 | 0.07 | 0.15 | 0.14 | 0.14 | 0.12 | 0.18 | 0.16 | 0.24 |
| fatigue | 0.08 | 0.12 | 0.07 | 0.16 | 0.13 | 0.18 | 0.01 | 0.05 | 0.07 | 0.21 |
| **Motives** | | | | | | | | | | |
| reward | 0.26 | 0.54 | 0.05 | 0.13 | 0.11 | 0.16 | 0.34 | 0.57 | 0.18 | 0.31 |
| risk | 0.22 | 0.25 | 0.10 | 0.20 | 0.20 | 0.20 | 0.33 | 0.44 | 0.25 | 0.35 |
| curiosity | 0.26 | 0.32 | 0.44 | 0.46 | 0.34 | 0.27 | 0.29 | 0.41 | 0.38 | 0.51 |
| allure | 8.54 | 2.25 | 11.59 | 2.91 | 7.61 | 1.90 | 3.58 | 1.50 | 6.66 | 2.75 |
| Perception | 8.30 | 2.32 | 9.01 | 2.45 | 9.20 | 2.13 | 8.96 | 2.41 | 9.47 | 3.00 |
| ··attention | 0.57 | 0.59 | 0.32 | 0.40 | 0.41 | 0.27 | 0.37 | 0.39 | 0.50 | 0.48 |
| ··motion | 1.53 | 0.73 | 1.65 | 0.92 | 1.80 | 0.78 | 1.33 | 0.84 | 1.72 | 0.98 |
| ··space | 4.95 | 1.89 | 6.09 | 2.10 | 5.74 | 1.46 | 6.34 | 1.89 | 6.07 | 1.99 |
| ··visual | 1.14 | 0.64 | 0.74 | 0.68 | 0.96 | 0.54 | 0.77 | 0.72 | 1.01 | 0.81 |
| ··auditory | 0.36 | 0.51 | 0.30 | 0.45 | 0.33 | 0.33 | 0.22 | 0.52 | 0.31 | 0.41 |
| ··feeling | 0.44 | 0.31 | 0.60 | 0.58 | 0.54 | 0.43 | 0.23 | 0.32 | 0.46 | 0.49 |
| **Time orientation** | | | | | | | | | | |
| time | 4.96 | 3.68 | 3.65 | 1.42 | 4.97 | 1.42 | 4.38 | 1.59 | 4.36 | 1.77 |
| focuspast | 2.79 | 1.47 | 4.14 | 1.83 | 4.41 | 1.96 | 4.76 | 2.29 | 4.99 | 3.06 |
| focuspresent | 5.35 | 1.79 | 7.66 | 1.94 | 5.06 | 1.60 | 2.98 | 1.49 | 4.45 | 2.55 |
| focusfuture | 1.53 | 0.69 | 1.89 | 1.19 | 1.77 | 0.86 | 0.93 | 0.74 | 1.51 | 1.09 |
| Conversation | 3.07 | 2.29 | 6.40 | 3.39 | 1.25 | 1.65 | 0.11 | 0.23 | 0.81 | 1.47 |
| ··netspeak | 2.48 | 2.08 | 1.22 | 2.22 | 0.89 | 1.46 | 0.09 | 0.20 | 0.51 | 1.24 |
| ··assent | 0.40 | 0.46 | 3.21 | 2.06 | 0.24 | 0.30 | 0.03 | 0.09 | 0.19 | 0.33 |
| ··nonfluencies | 0.20 | 0.32 | 1.60 | 1.30 | 0.16 | 0.22 | 0.01 | 0.04 | 0.12 | 0.28 |
| ··filler words | 0.13 | 0.18 | 0.61 | 1.11 | 0.05 | 0.11 | 0.00 | 0.01 | 0.03 | 0.12 |
| All punctuation | 19.07 | 10.97 | 35.81 | 10.94 | 22.72 | 10.16 | 15.67 | 3.96 | 20.99 | 18.18 |
| ··Periods | 5.73 | 5.04 | 18.57 | 6.20 | 10.11 | 7.93 | 5.97 | 1.87 | 8.08 | 7.03 |
| ··Comma | 1.89 | 1.51 | 6.02 | 4.10 | 4.14 | 2.06 | 6.70 | 1.79 | 3.84 | 2.87 |
| ··Question Mark | 1.16 | 0.96 | 3.02 | 1.70 | 0.56 | 0.66 | 0.17 | 0.51 | 1.20 | 11.32 |
| ··Exclamation points | 3.22 | 4.63 | 0.51 | 1.64 | 1.06 | 1.75 | 0.03 | 0.11 | 1.12 | 3.50 |
| ··Apostrophes | 1.45 | 1.91 | 4.48 | 2.60 | 2.77 | 1.85 | 0.00 | 0.04 | 2.09 | 2.06 |
| ··Other punctuation | 5.63 | 7.10 | 3.20 | 3.55 | 4.09 | 4.16 | 2.80 | 2.24 | 4.66 | 6.87 |

Table 3 Notes, remaining text verbatim (txt 784-786):
> "The Summary Variables from Analytic Thinking to Emotional Tone are standardized composite variables transformed to a scale from 1 to 100. Big words refer to the percentage of total words that are 7 letters or longer. Dictionary words refer to the percentage of words that were counted by LIWC within each text. All categories listed under 'Select LIWC variables' are based on the percentage of total words."

(Note: "Select LIWC variables" is a stale heading — no such heading appears in Table 3 as printed. Minor manual defect.)

### 4.4 Anomalies and traps in Table 3 — read this before using the norms

1. **Twitter WPS SD = 100.62 vs mean 30.79.** SD > 3× mean. WPS is not usable on tweet-like text.
2. **Others QMark SD = 11.32 vs mean 1.20.** SD ~9.4× mean. Almost certainly driven by a small number of outlier files. Do not use.
3. **NYT Apostro mean = 0.00, SD = 0.04.** The NYT corpus apparently had apostrophes stripped or uses typographic apostrophes the tokenizer didn't count. Any measure using Apostro is corpus-artifact-contaminated.
4. **Twitter polite SD = 3.74 vs mean 1.17** — heavy right skew.
5. **`Perception` LIWC-22 mean 9.3 vs LIWC2015 mean 2.5 (Table 4, r = 0.53).** The category was massively expanded; the name is the same but the measure is not.
6. **Percentage-of-total-words means do NOT sum to their parent** in every case, because a single word can count into multiple categories at the same level (see §9.5). Do not treat parent = sum of children.
7. **These norms are conditioned on the corpus selection filters** (English, ≥100 words, LIWC2015 Dic ≥ 65, bot-filtered, ≤10,000 words). `[MANUAL]` txt 1543-1548.
8. Table 3's "Others" mean for WC is 2101.1 whereas Table 1's overall mean is 2070 and Table 4's WC mean is 2070.5. These are different aggregates (11 corpora vs 15) — not an error, but do not mix them.

### 4.5 The much better norms source (all 15 corpora, full precision)

The manual's footnote 3 (p.14, txt 641-643) points to:
`https://www.liwc.app/static/documents/LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx`

I downloaded it (2026-07-30, HTTP 200, 60,349 bytes, workbook internal date "2022-12-14") and saved a copy to `research/LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx`. It contains 117 variable rows × 16 column-pairs (mean + SD) for: **Applications, Blogs, Conversations, Emails, Facebook, Movies, Novels, NYT, Reddit, Short Stories, SOC, Speeches, TAT, Tweets, Yelp, Total** — i.e. all 15 corpora broken out plus a Total, at full floating-point precision.

**Recommendation: use this workbook, not Table 3.** Table 3's "Others" column is a useless mixture; the workbook gives you per-register baselines. Selected values (mean) to illustrate the range Table 3 hides:

| Var | Applications | Conversations | Movies | Novels | NYT | Speeches | Tweets | Yelp | Total |
|---|---|---|---|---|---|---|---|---|---|
| Analytic | 81.78 | 9.46 | 16.89 | 56.15 | 87.62 | 75.93 | 42.86 | 44.67 | 49.52 |
| Clout | 33.95 | 38.41 | 77.73 | 66.23 | 53.90 | 55.10 | 49.10 | 40.68 | 48.43 |
| Authentic | 55.84 | 69.56 | 58.51 | 32.02 | 28.90 | 29.97 | 52.33 | 60.97 | 50.91 |
| Tone | 72.34 | 58.63 | 44.76 | 31.41 | 37.08 | 47.63 | 68.00 | 57.58 | 47.81 |
| WPS | 21.80 | 21.51 | 7.71 | 17.25 | 19.88 | 20.72 | 30.79 | 14.29 | 18.24 |
| BigWords | 29.83 | 9.76 | 11.07 | 16.31 | 24.77 | 24.26 | 15.98 | 14.34 | 17.13 |
| Dic | 87.70 | 93.52 | 89.31 | 86.85 | 80.34 | 87.13 | 83.53 | 90.72 | 88.04 |
| allure | 4.12 | 10.15 | 10.28 | 5.17 | 3.58 | 4.94 | 8.54 | 7.80 | 6.86 |

**Note two discrepancies between the workbook and Table 3** (`[MANUAL]` on both, unexplained):
- Conversations: workbook Analytic mean = 9.46 and Clout = 38.41; Table 3's "Conv" column says 11.03 and 61.01. Workbook WC for Conversations = 586.4 vs Table 3's 613.7, and Table 1's 614.
- Conversations WPS: workbook 21.51 vs Table 3's 5.77. That is a factor-of-4 discrepancy on the same corpus and cannot both be right.
**I could not determine which is correct.** The workbook is dated 2022-12-14, later than the manual (2022-02-16), so it may be a correction — but that is speculation. **Flag: if WPS or Conv-column norms are load-bearing in the product, this must be resolved before shipping.** Prefer the workbook (later date, full precision, all 15 corpora) but state the uncertainty.

---

## 5. TABLE 1 / APPENDIX A — THE TEST KITCHEN CORPUS

### 5.1 Overall parameters `[MANUAL]` (p.8, txt 345-360; Appendix A p.32, txt 1491-1492)

- **15 corpora × 1,000 texts = 15,000 texts**, **>31 million words** total, overall mean 2,070 words/text (SD 2,466).
- Each text 100–10,000 words. Texts >10,000 words were trimmed to 10,000 contiguous words from a random start (exact procedure at txt 1549-1555).
- Random selection from much larger populations.
- **Eligibility filters:** ≥100 words, English, **LIWC "Dic" score ≥ 65 under LIWC2015 dictionaries**, bot-filtered (Reddit, Twitter), automated informational emails removed.
- Cleaning: email addresses, URLs, >5 repeated letters/punctuation, HTML/tags removed. <0.1% of files ended below 95 words.
- **Not publicly available.** txt 358-360: *"Due to the nature of several of the data sources, the Test Kitchen corpus is not readily available for research use and cannot be made publicly available."* Appendix A adds that randomized bag-of-words versions may in special cases be released to bona fide university researchers, at the sole discretion of the first and last authors.
- For most corpora, one text = one person (aggregating multiple posts/emails/tweets from that person).

### 5.2 Table 1 (p.9) + Table A1 (p.33) merged

| Corpus | Description (verbatim) | Word Count M (SD) | Test Kitchen N | Years Written | Population N |
|---|---|---|---|---|---|
| Applications | Technical college admissions essays | 1506 (501) | 1,000 | 2018-2019 | 2500 |
| Blogs | Personal blogs from blogger.com / "Individual blogs from blogger.com" | 2144 (1920) | 1,000 | 1999-2004 | 37,296 |
| Conversations | Natural conversations | 614 (495) | 1,000 | 1996-2019 | 4,000 |
| Enron Emails | Internal emails from Enron | 316 (376) | 1,000 | 1995-2001 | 5,367 |
| Facebook | Facebook posts / "Facebook user timelines from mypersonality.com" | 2195 (2034) | 1,000 | 2004-2012 | 141,000 |
| Movies | Transcribed movie dialogue | 6633 (2459) | 1,000 | 1912-2014 | 19,970 |
| Novels | Novels from Project Gutenberg | 5703 (189) | 1,000 | 1789-1970 | 2,523 |
| NYT | New York Times articles | 744 (494) | 1,000 | 1989-2017 | 18,312 |
| Reddit | Individuals' Reddit comments | 1751 (1945) | 1,000 | 2019-2020 | 50,000 |
| Short Stories | Short stories | 2977 (2211) | 1,000 | 1819-2016 | 2092 |
| SOC | Stream of consciousness essays | 656 (256) | 1,000 | 2015-2016 | 1574 |
| Speeches | U.S. Congressional speeches | 950 (1241) | 1,000 | 1994-2016 | 357,080 |
| TAT | Thematic Apperception Test, online website | 326 (63) | 1,000 | 2011-2019 | 14,000 |
| Tweets | Collected tweets from individual accounts | 4442 (2858) | 1,000 | 2016-2020 | > 1.5 million |
| Yelp | Restaurant reviews posted to Yelp / "Published Yelp reviews" | 99 (1) | 1,000 | 2010-2019 | 1,048,366 |
| **Overall mean** | | **2070 (2466)** | 15,000 | 1789-2020 | |

Table 1 note verbatim (txt 386-388): *"Each corpus is composed of 1,000 texts, each originally between approximately 100 to 10,000 words. After data collection, some texts became slightly smaller or larger because of data cleaning procedures."*
Table A1 note verbatim (txt 1527-1529): *"The Test Kitchen corpus files were randomly selected from a larger population of writing samples, labeled 'Population N'. The 'Years written' column refers to the range of years that the texts in the population sample were written."*

**Note the Yelp anomaly:** Yelp texts were restricted to **exactly 100 words** ("we limited the 1,000 entries to reviews that were exactly 100 words. Note that, with cleaning, the mean number of words dropped to 99", txt 1668-1670). SD = 1. So Yelp contributes zero length variance and is the shortest corpus by 3×. Any Yelp-derived norm is a norm for exactly-100-word reviews.

### 5.3 Register / modality classification `[INFERENCE]` from Appendix A descriptions

| Corpus | Modality | Formality | Audience | Authored by |
|---|---|---|---|---|
| Applications | Written | Formal | Institutional gatekeeper (1) | Individual (grad applicants, health-practitioner masters programs) |
| Blogs | Written | Informal | Public/broad | Individual (ages 13-88, M=22.4, ~half female) |
| Conversations | **Spoken** | Highly informal | Dyadic/small group | Individual (mostly college students 18-30) |
| Enron Emails | Written | Semi-formal, workplace | Named colleagues | Individual (Enron senior mgmt, 1995-2001) |
| Facebook | Written | Informal | Friend network | Individual |
| Movies | **Spoken (scripted)** | Informal-performed | Mass audience | **Professional writers** — but performing character speech |
| Novels | Written | Formal-literary | Mass audience | **Professional writers** (median pub. 1886) |
| NYT | Written | Highly formal | Mass audience | **Professional journalists, edited** |
| Reddit | Written | Informal | Public/anon community | Individual (r/askreddit; est. 63% male, median age ~29) |
| Short Stories | Written | Semi-formal literary | Public | Mixed pro/self-published (majority self-published online post-1995) |
| SOC | Written | Highly informal | None (private task) | Individual (M age 18.8, 60.7% female) |
| Speeches | **Spoken (scripted)** | Highly formal | Mass/institutional | **Professionals + speechwriters** (2,035 members of Congress) |
| TAT | Written | Informal narrative | None (test task) | Individual (single TAT drawing: two people in a laboratory) |
| Tweets | Written | Highly informal | Public/broadcast | Individual (English-filtered, random global users, up to ~3,200 tweets each) |
| Yelp | Written | Informal-evaluative | Public/consumers | Individual consumers |

### 5.4 UNDER-REPRESENTED REGISTERS — and the brand-copy answer

**The manual states its own biases explicitly.** p.34, txt 1539-1542, verbatim:

> "The final set over-represents texts written in the 21st century (13 of the 15 corpora), recent social media platforms (5 sets), authors under the age of 30 (likely the majority of cases in 7 sets), and the language of college students (3). For most data sets, age, sex, ethnicity, and education were not available and/or linked to the Test Kitchen files."

**IS MARKETING / ADVERTISING / BRAND COPY REPRESENTED? NO.**

Evidence:
- Grepping the full manual for `advertis` returns 3 hits: the `allure` category description (txt 962-964), the Kannan & Tyagi reference (txt 1347), and a personal-ads study in Further Reading (txt 1867). **None** is a corpus.
- `marketing` → 1 hit, a journal name in the references. `brand` → 1 hit, a person's surname ("Brandler"). `press release` → **0 hits**. `commercial` → 2 hits, both about licensing.
- No corpus in Table 1 or Table A1 is advertising, marketing copy, product description, website copy, brand social account, packaging, or corporate communication of any kind.

Registers structurally absent or badly under-represented, ranked by relevance to brand voice `[INFERENCE]`:

1. **Advertising / marketing / brand-authored copy — entirely absent.** This is the single biggest gap for the intended use.
2. **Organizational / institutional first-person voice — near-absent.** The only organizational text is Enron's internal email (private, workplace, 1995-2001, one scandal-collapsed energy company) and Congressional speeches (political, not commercial). No brand speaking *as* a brand to customers.
3. **Product / e-commerce copy — absent.**
4. **Technical / instructional / documentation / support content — absent.**
5. **Academic, legal, medical writing — absent.**
6. **Corporate reports, investor communication — absent** (a CSR-reports paper appears only in Further Reading, txt 1773).
7. **Non-US English varieties — under-represented.** All 15 sets are US-centric except Tweets (global, English-filtered) and Movies (includes translated international films).
8. **Non-college-educated adult writers, older writers — under-represented** (manual says so itself).
9. **2020s language — absent.** Latest corpus year is 2020; most are older. Blogs are 1999-2004, Novels pre-1970, Enron pre-2002. **The norms are pre-2021 language.** For a 2026 brand-voice tool this is 5+ years stale on fast-moving registers (social, netspeak, emoji).
10. **Long-form marketing/editorial hybrids (content marketing) — absent.**

**The nearest available proxies for brand-voice work**, in descending order of usefulness `[INFERENCE]`:
- **Yelp** (consumer voice about products/service, evaluative, promotional register — but *consumer*-authored, not brand-authored, and locked to exactly 100 words)
- **NYT** (professional, edited, formal — the best available proxy for "professionally written brand editorial")
- **Applications** (persuasive, self-presentational, written to impress a gatekeeper — arguably the closest register to "we are great, choose us")
- **Tweets** (brand social accounts do live in this register, though the corpus is individual accounts)

**The one advertising-derived construct.** `allure` — Table 2 lists 105 entries, α = 0.68, KR-20 = 0.98. Manual p.20, txt 962-964, verbatim:
> "Allure is a dimension derived from the world of advertising (Kannan & Tyagi, 2013) made up of words commonly used in successful ads and persuasive communications."
Reference: Kannan, R., & Tyagi, S. (2013). *Use of language in advertisements.* English for Specific Purposes World, 37(13), 1–10.
`allure` is brand-new in LIWC-22 (Table 4 gives it no LIWC2015 counterpart and no old/new correlation), it has **no prior literature under LIWC**, and its exemplars are `have, like, out, know` — high-frequency function-ish words, meaning it will have a high base rate (Table 3: 3.58 in NYT to 11.59 in Conversations) and will co-vary heavily with function-word style rather than with anything ad-specific. **Treat `allure` as promising-but-unvalidated. Its one supporting citation is a 10-page article in a minor ESP journal.** `[INFERENCE]` on the assessment; the citation is `[MANUAL]`.

---

## 6. TABLE 4 — LIWC2015 → LIWC-22 DIFFERENCES AND CORRELATIONS

### 6.1 How to read it (manual's own instruction)

p.21, txt 992-994, verbatim:
> "To get a sense of how much a dictionary has changed from the LIWC2015 to the LIWC-22 versions, look at the 'LIWC-22/2015 Correlation' column. The lower the correlation, the more change across the two versions."

p.23 Notes, first line verbatim: *"Analyses are based on the full Test Kitchen Corpus of 15,000 files."*
p.21, txt 989-990: *"These analyses are based on the corpora detailed in Tables 2 and 3. All numbers presented in Table 4 are the average results from all 15 Test Kitchen corpora."*

Blank cells in the LIWC2015 columns = **no LIWC2015 equivalent exists** (the variable is new in LIWC-22). Blank correlation = not computable.

### 6.2 Full Table 4 transcription

Variable names as printed; `X (Y)` means "LIWC-22 name (LIWC2015 name)". Superscripts a/b/c/d refer to the footnotes in §6.3.

| Variable | LIWC-22 Mean | LIWC-22 SD | LIWC2015 Mean | LIWC2015 SD | r (22 vs 2015) |
|---|---|---|---|---|---|
| WC | 2070.5 | 2466.4 | 2070.1 | 2466.1 | 1.00 |
| Analytic | 49.6 | 29.8 | 59.5 | 28.0 | 0.99 |
| Clout | 49.6 | 28.4 | 62.5 | 22.1 | 0.95 |
| Authentic | 50.0 | 28.0 | 42.7 | 26.9 | 0.94 |
| Tone | 48.2 | 26.4 | 55.9 | 28.3 | **0.84** |
| Words/sentence | 17.2 | 34.7 | 17.2 | 34.7 | 1.00 |
| Big words | 17.2 | 6.7 | 17.2 | 6.7 | 1.00 |
| Dictionary words | 88.0 | 5.9 | 86.6 | 6.2 | 0.96 |
| Linguistic | 69.6 | 8.2 | — | — | — (NEW) |
| function | 54.6 | 7.1 | 51.8 | 6.8 | 0.90 |
| pronoun | 14.8 | 5.0 | 14.9 | 5.0 | 1.00 |
| ppron | 9.9 | 4.1 | 9.7 | 4.0 | 1.00 |
| i | 4.3 | 3.4 | 4.2 | 3.4 | 1.00 |
| we | 0.9 | 1.1 | 0.9 | 1.1 | 1.00 |
| you | 1.7 | 1.9 | 1.7 | 1.9 | 1.00 |
| shehe | 2.0 | 2.5 | 2.0 | 2.5 | 1.00 |
| they | 0.9 | 1.0 | 0.9 | 1.0 | 1.00 |
| ipron | 4.9 | 2.0 | 5.2 | 2.0 | 0.98 |
| det | 14.3 | 2.9 | — | — | — (NEW) |
| article | 6.7 | 2.6 | 6.7 | 2.6 | 1.00 |
| number | 2.1 | 2.6 | 2.2 | 2.6 | 1.00 |
| prep | 13.2 | 2.7 | 13.1 | 2.7 | 1.00 |
| auxverb | 8.7 | 2.9 | 8.6 | 2.8 | 0.99 |
| adverb | 5.3 | 2.4 | 4.9 | 2.3 | 0.97 |
| conj | 6.2 | 1.9 | 6.0 | 1.8 | 0.97 |
| negate | 1.6 | 1.1 | 1.7 | 1.1 | 0.99 |
| verb | 17.0 | 4.4 | 16.4 | 4.4 | 0.99 |
| adj | 6.0 | 1.7 | 4.5 | 1.5 | **0.74** |
| quantity | 4.0 | 1.7 | 2.0 | 0.9 | **0.56** |
| Drives | 4.4 | 2.3 | 7.5 | 2.5 | **0.79** |
| affiliation | 1.9 | 1.4 | 2.2 | 1.5 | 0.90 |
| achieve | 1.2 | 1.0 | 1.5 | 1.1 | 0.90 |
| power | 1.3 | 1.3 | 2.5 | 1.4 | **0.71** |
| Cognition | 22.2 | 4.9 | — | — | — (NEW) |
| allnone | 1.3 | 0.9 | — | — | **0.65** ᵃ |
| cogproc | 10.4 | 3.4 | 10.7 | 3.5 | 0.95 |
| insight | 2.4 | 1.2 | 2.2 | 1.1 | 0.91 |
| cause | 1.4 | 0.8 | 1.5 | 0.8 | 0.91 |
| discrep | 1.7 | 1.0 | 1.6 | 0.9 | 0.82 |
| tentat | 2.1 | 1.3 | 2.4 | 1.4 | 0.93 |
| certitude (certainty) | 0.6 | 0.6 | 1.5 | 0.8 | **0.33** ᵃ |
| differ | 3.1 | 1.4 | 2.9 | 1.4 | 0.91 |
| memory | 0.1 | 0.2 | — | — | — (NEW) |
| Affect | 5.4 | 2.6 | 5.6 | 2.4 | 0.87 |
| tone_pos (posemo) | 3.5 | 2.2 | 3.7 | 2.1 | 0.86 |
| tone_neg (negemo) | 1.5 | 1.1 | 1.8 | 1.2 | 0.84 |
| emotion | 1.9 | 1.5 | — | — | **0.75** ᵇ |
| emo_pos | 1.1 | 1.2 | — | — | **0.74** ᵇ |
| emo_neg | 0.7 | 0.6 | — | — | **0.68** ᵇ |
| emo_anx (anx) | 0.1 | 0.2 | 0.3 | 0.3 | **0.69** ᵇ |
| emo_anger (anger) | 0.1 | 0.2 | 0.6 | 0.7 | **0.51** ᵇ |
| emo_sad (sad) | 0.1 | 0.2 | 0.4 | 0.4 | **0.48** ᵇ |
| swear | 0.3 | 0.6 | 0.3 | 0.6 | 0.98 |
| Social | 12.1 | 4.2 | 10.2 | 3.9 | 0.89 ᶜ |
| socbehav | 3.9 | 2.0 | — | — | — (NEW) |
| prosocial | 0.7 | 0.8 | — | — | — (NEW) |
| polite | 0.4 | 1.1 | — | — | — (NEW) |
| conflict | 0.2 | 0.3 | — | — | — (NEW) |
| moral | 0.3 | 0.3 | — | — | — (NEW) |
| comm | 1.6 | 1.1 | — | — | — (NEW) |
| socrefs | 8.1 | 3.5 | — | — | 0.91 ᶜ |
| family | 0.4 | 0.6 | 0.5 | 0.7 | 0.93 |
| friend | 0.2 | 0.3 | 0.4 | 0.4 | **0.67** |
| female | 1.3 | 2.2 | 1.3 | 2.2 | 1.00 |
| male | 1.5 | 1.7 | 1.5 | 1.7 | 0.99 |
| Culture | 0.8 | 1.3 | — | — | — (NEW) |
| politic | 0.4 | 1.0 | — | — | — (NEW) |
| ethnicity | 0.1 | 0.4 | — | — | — (NEW) |
| tech | 0.3 | 0.6 | — | — | — (NEW) |
| lifestyle | 4.3 | 2.7 | — | — | — (NEW) |
| leisure | 0.6 | 0.8 | 1.2 | 1.1 | 0.84 |
| home | 0.4 | 0.5 | 0.5 | 0.6 | 0.89 |
| work | 2.5 | 2.4 | 3.1 | 2.7 | 0.95 |
| money | 0.7 | 1.3 | 0.8 | 1.3 | 0.97 |
| relig | 0.2 | 0.5 | 0.3 | 0.6 | 0.97 |
| Physical (bio) | 2.4 | 2.2 | 2.4 | 1.9 | 0.92 |
| health | 0.7 | 1.4 | 0.8 | 1.2 | 0.94 ᵈ |
| illness | 0.2 | 0.4 | — | — | **0.69** ᵈ |
| wellness | 0.0 | 0.2 | — | — | — (NEW) |
| mental | 0.0 | 0.1 | — | — | — (NEW) |
| substances | 0.1 | 0.2 | — | — | — (NEW) |
| sexual | 0.1 | 0.3 | 0.2 | 0.3 | **0.76** |
| food (ingest) | 0.7 | 1.6 | 0.7 | 1.3 | 0.95 |
| death | 0.1 | 0.3 | 0.2 | 0.3 | 0.91 |
| need | 0.5 | 0.5 | — | — | — (NEW) |
| want | 0.4 | 0.4 | — | — | — (NEW) |
| acquire | 0.8 | 0.6 | — | — | — (NEW) |
| lack | 0.1 | 0.3 | — | — | — (NEW) |
| fulfill | 0.1 | 0.2 | — | — | — (NEW) |
| fatigue | 0.1 | 0.2 | — | — | — (NEW) |
| reward | 0.2 | 0.3 | 1.5 | 1.0 | **0.29** |
| risk | 0.2 | 0.3 | 0.5 | 0.5 | **0.63** |
| curiosity | 0.4 | 0.5 | — | — | — (NEW) |
| allure | 7.0 | 3.1 | — | — | — (NEW) |
| Perception | 9.3 | 2.9 | 2.5 | 1.4 | **0.53** |
| attention | 0.5 | 0.5 | — | — | — (NEW) |
| motion | 1.7 | 0.9 | 2.1 | 1.0 | **0.79** |
| space | 6.0 | 2.0 | 6.8 | 2.1 | **0.78** |
| visual (see) | 1.0 | 0.8 | 1.0 | 0.8 | 0.88 |
| auditory (hear) | 0.3 | 0.4 | 0.7 | 0.7 | **0.65** |
| feeling (feel) | 0.5 | 0.5 | 0.6 | 0.5 | 0.86 |
| time | 4.4 | 1.9 | 5.2 | 2.0 | 0.90 |
| focuspast | 4.7 | 2.9 | 4.4 | 2.7 | 0.98 |
| focuspresent | 4.7 | 2.5 | 10.1 | 4.4 | 0.89 |
| focusfuture | 1.5 | 1.1 | 1.4 | 0.9 | 0.86 |
| Conversation | 1.3 | 2.3 | — | — | — (NEW) |
| netspeak | 0.7 | 1.5 | 0.6 | 1.3 | 0.95 |
| assent | 0.4 | 1.0 | 0.5 | 1.1 | 0.98 |
| nonflu | 0.2 | 0.6 | 0.4 | 0.7 | 0.92 |
| filler | 0.1 | 0.3 | 0.1 | 0.3 | 0.88 |
| AllPunc | 21.6 | 16.8 | 21.7 | 16.9 | 1.00 |
| Period | 8.6 | 7.3 | 8.6 | 7.3 | 1.00 |
| Comma | 4.1 | 3.0 | 4.1 | 3.0 | 1.00 |
| QMark | 1.2 | 9.7 | 1.2 | 9.7 | 1.00 |
| Exclam | 1.1 | 3.3 | 1.1 | 3.4 | 1.00 |
| Apostro | 2.1 | 2.2 | 2.1 | 2.2 | 1.00 |
| OtherP | 4.5 | 6.4 | 4.5 | 6.4 | 1.00 |

### 6.3 Table 4 footnotes, verbatim (manual p.23, txt 1131-1148)

> "Notes: Analyses are based on the full Test Kitchen Corpus of 15,000 files. Because several significant changes were made in the LIWC-22 dictionaries, the following notes help explain the apparent discrepancies in the means and/or correlations between the same variables.
>
> ᵃ The LIWC2015 variable "certainty" proved to be measuring two overlapping constructs, all-or-none thinking (or "allnone") and a form of grandiose talking, which we now call "certitude". Correlations with LIWC-22 allnone and certitude variables are both correlated with the 2015 variable of certainty.
>
> ᵇ Whereas earlier versions of LIWC labeled all affect dictionaries as "affect" or "emotion" dimensions, LIWC-22 makes a finer distinction between broad sentiment and more targeted emotions. For LIWC-22, the variables "affect", "tone_pos," and "tone_neg" correspond to the LIWC2015 affect, posemo, and negemo dimensions (which we now consider sentiments). The new dimensions of "emotion," "emo_pos," "emo_neg," "emo_anx," "emo_anger," and "emo_sad" are based on specific emotion words. Note that the old anxiety, anger, and sadness dimensions were sentiment-based and no longer exist. However, the correlations with the current emotion versions suggest that the emotion dimensions still overlap with previous sentiments.
>
> ᶜ The LIWC-22 social dimensions are greatly expanded. In theory, the overarching "social" dimension is quite similar to the LIWC2015 "social" category. In many ways, however, the old social dimension was based primarily on social referents, as is apparent in the table. Note that both LIWC-22 "social" and "social referents" are correlated with LIWC2015 "social."
>
> ᵈ The LIWC2015 "health" dimension included both health and illness words. These dimensions have been broken into separate categories in LIWC-22. Correlations for "health" and "illness" are both correlated with LIWC2015 "health.""

### 6.4 SPLIT / MERGED / RENAMED / DROPPED — the taxonomy of change

**SPLIT (one 2015 category → two+ LIWC-22 categories):**
- `certainty` (2015) → `allnone` (r=.65) + `certitude` (r=.33). Footnote a. Explicitly motivated by Al-Mosaiwi & Johnstone (2018) on absolutist language and depression.
- `health` (2015) → `health` (r=.94) + `illness` (r=.69). Footnote d. Also spawned `wellness`, `mental`, `substances` (all new, no 2015 counterpart).
- `social` (2015) → `Social` (r=.89) + `socrefs` (r=.91), with `socbehav` and its 5 children entirely new. Footnote c.
- The affect family: `affect`/`posemo`/`negemo` retained as **sentiment** (`Affect`/`tone_pos`/`tone_neg`), and a **separate new emotion family** (`emotion`/`emo_pos`/`emo_neg`/`emo_anx`/`emo_anger`/`emo_sad`) created for "true emotion labels." Footnote b.

**RENAMED (same slot, new name):**
- `posemo` → `tone_pos`; `negemo` → `tone_neg`; `anx` → `emo_anx`; `anger` → `emo_anger`; `sad` → `emo_sad`; `certainty` → `certitude`; `bio` → `Physical`; `ingest` → `food`; `see` → `visual`; `hear` → `auditory`; `feel` → `feeling`; `Sixltr` → `BigWords`.
- **The renames are NOT pure renames for the affect family.** `emo_anger` is not the old `anger` renamed — it's a new narrower dictionary that merely correlates .51 with the old one. Treating the rename as cosmetic is the single easiest way to misread the literature.

**RE-CONCEPTUALIZED / SUBSTANTIALLY REBUILT (same name, different measure):**
- `Perception` — r = .53, mean 2.5 → 9.3. Massively expanded (now the parent of attention/motion/space/visual/auditory/feeling).
- `reward` — r = .29, mean 1.5 → 0.2. **This is the lowest correlation in the whole table.** Essentially a different variable.
- `quantity` — r = .56, mean 2.0 → 4.0.
- `risk` — r = .63.
- `auditory` — r = .65.
- `friend` — r = .67.
- `power` — r = .71.
- `adj` — r = .74, mean 4.5 → 6.0.
- `sexual` — r = .76.
- `space` — r = .78, `motion` — r = .79, `Drives` — r = .79.
- `swear` — r = .98 BUT structurally relocated: it is no longer a child of negative tone/emotion; it now hangs directly off `Affect`. Same numbers, different meaning in the hierarchy. `[MANUAL]` txt 862-867.

**NEW in LIWC-22 (no 2015 counterpart, no transferable literature):**
`Linguistic`, `det`, `Cognition`, `memory`, `socbehav`, `prosocial`, `polite`, `conflict`, `moral`, `comm`, `Culture`, `politic`, `ethnicity`, `tech`, `lifestyle`, `wellness`, `mental`, `substances`, `need`, `want`, `acquire`, `lack`, `fulfill`, `fatigue`, `curiosity`, `allure`, `attention`, `Conversation`. (28 variables — `[INFERENCE]`, my count of blank-2015-column rows.)

**DROPPED entirely from LIWC-22** — manual p.21, txt 968-978, verbatim:
> "We have removed a small number of variables due to their consistently low base rates, low internal reliability, or their infrequent use by researchers. These include:
> ● Comparison words (greater, best, after)
> ● Interrogatives (who, what, where)
> ● Relativity (sum of time, space, motion words)
> ● Certain low base-rate punctuation (colons, semicolons, dashes, quotation marks, parentheses)"

Also gone by implication of footnote b: *"the old anxiety, anger, and sadness dimensions were sentiment-based and no longer exist."* Also gone: `inhib` (inhibition), `posfeel`, `optim`, `Unique` (type/token ratio), `Sixltr` — these appear in the LIWC2001 variable table but not in LIWC-22. `[INFERENCE]` for the 2001-era ones; the manual doesn't enumerate LIWC2007/2015 removals beyond the four bullets.

**Also note:** LIWC-22 ships the LIWC2001, LIWC2007 and LIWC2015 dictionaries so old analyses can be reproduced (txt 980-983). If back-compatibility matters, run both dictionaries rather than trusting the correlation table.

### 6.5 WHERE PRIOR LITERATURE DOES NOT TRANSFER

Ranked worst-first. Rule of thumb `[INFERENCE]`: r < 0.80 means shared variance < 64% — a published effect on the 2015 variable does not license a claim about the LIWC-22 variable.

| Variable | r | Shared variance | Verdict |
|---|---|---|---|
| `reward` | 0.29 | 8% | **Do not transfer anything.** Different construct. |
| `certitude` (was certainty) | 0.33 | 11% | Do not transfer. |
| `emo_sad` (was sad) | 0.48 | 23% | Do not transfer. |
| `emo_anger` (was anger) | 0.51 | 26% | Do not transfer. All the classic LIWC "anger" literature is about a *sentiment* dictionary. |
| `Perception` | 0.53 | 28% | Do not transfer. |
| `quantity` | 0.56 | 31% | Do not transfer. |
| `risk` | 0.63 | 40% | Do not transfer. |
| `auditory` (was hear) | 0.65 | 42% | Do not transfer. |
| `allnone` (from certainty) | 0.65 | 42% | New construct; only Al-Mosaiwi & Johnstone (2018) applies. |
| `friend` | 0.67 | 45% | Weak transfer at best. |
| `emo_neg` | 0.68 | 46% | Weak. |
| `emo_anx` (was anx) | 0.69 | 48% | Weak. |
| `illness` | 0.69 | 48% | New split; weak. |
| `power` | 0.71 | 50% | Weak. |
| `adj` | 0.74 | 55% | Weak. |
| `emo_pos` | 0.74 | 55% | Weak. |
| `emotion` | 0.75 | 56% | Weak. |
| `sexual` | 0.76 | 58% | Borderline. |
| `space` | 0.78 | 61% | Borderline. |
| `motion` / `Drives` | 0.79 | 62% | Borderline. |
| **`Tone` (summary)** | **0.84** | **71%** | **Borderline — and this is a headline variable.** A brand-voice product that reports "Tone" and cites pre-2022 LIWC tone research is on thin ice. |
| `tone_neg`, `discrep`, `leisure` | 0.82-0.84 | 67-71% | Acceptable with a caveat. |
| Everything ≥ 0.86 | | ≥74% | Transfer is defensible. |

Fully safe (r ≥ 0.95): all pronoun categories, article, number, prep, auxverb, negate, verb, WC, WPS, BigWords, all punctuation, cogproc, work, money, relig, food, swear, netspeak, assent, Analytic, Clout, focuspast, and about 20 more.

---

## 7. PSYCHOMETRICS — CRONBACH'S α vs KR-20

### 7.1 The argument, verbatim (manual p.10, txt 393-428)

> "Assessing the reliability and validity of text analysis programs is a tricky business. One might reasonably assume that it is psychometrically acceptable to calculate the internal consistency of a LIWC category in the same way as one might do with a self-report questionnaire; this assumption would be wrong."

> "A similar strategy can be used with words. But be warned: the psychometrics of natural language are not as straight-forward as with questionnaires. The reason becomes deceptively obvious to those who dedicate their lives to the study of verbal behavior. **Once you say something, you generally do not need to say it again in the same social media post, essay, or conversation.** The nature of discourse, then, is we usually say something and then move on to the next thought or topic. **Repeating the same idea over and over again is not the rule in verbal behavior, but the exception.** Yet, this repeated, concurrent sampling of a construct is the foundation of self-report questionnaire design. **It is important, then, to understand that acceptable boundaries for natural language reliability coefficients are lower than those commonly seen elsewhere in psychological tests.** Put simply: behavior — particularly verbal behavior — has very different psychometric properties than more 'broad strokes' assessments of human psychology commonly used elsewhere."

> "The LIWC-22 Anger scale, for example, is made up of 181 anger-related words, word stems, and phrases. In theory, the more that people use one type of anger word in a given text, the more they should use other anger words in the same text. To test this idea, we can determine the degree to which people use each of the 181 anger words across a select group of text files and then calculate the intercorrelations of the word use. **In order to calculate these statistics, each dictionary word was measured as a percentage of total words per text (Cronbach's α) or, alternatively, in a binary 'present versus absent' manner (Kuder–Richardson Formula 20; Kuder & Richardson, 1937). The scores were then entered as an 'item' in a standard internal consistency calculation**, providing internal consistency metrics across all corpora."

> "Both Kuder–Richardson Formula 20 and the raw, unstandardized Cronbach's α metric are presented in Table 2; both metrics were derived from the entire Test Kitchen corpus. **Importantly, the traditional Cronbach's α method, calculated from relative word frequencies, tends to sorely underestimate reliability in language categories due the highly variable base rates of word usage within any given category. The Kuder–Richardson Formula 20 should generally be considered to be a more 'true' approximation of each category's true internal consistency.**"

Plus Table 2's footnote recommendation: *"we recommend that readers focus primarily on the Kuder–Richardson Formula 20 (KR-20) values."*

### 7.2 What this actually means, and where I disagree

`[MANUAL]` positions: (1) the "item" is an individual dictionary word, not a questionnaire item; (2) α uses each word's percentage-of-total-words; KR-20 uses binary present/absent per word; (3) α under-estimates because base rates within a category vary enormously (`the` vs `alot` in `article`); (4) prefer KR-20.

`[INFERENCE]` — two cautions the manual does not raise, and a builder must:
1. **KR-20 on presence/absence is inflated by text length.** With ~2,000-word texts and a 181-word anger dictionary, most words are "present" at least once in long texts and absent in short ones, so the binary items co-vary via *document length*, not via the construct. That is exactly why KR-20 ≥ 0.95 for huge categories (`Linguistic` = 1.00, α = 0.36) — a KR-20 of 1.00 on a 4,933-entry category is a length artifact, not evidence of a coherent construct. **KR-20 and α bracket the truth; neither is it.** The manual asserts KR-20 is "more true" without demonstrating it.
2. **Neither statistic is a reliability estimate for the score you actually report.** Both are internal consistency of the word set. The quantity that matters for a brand-voice tool is **test-retest / split-half reliability of a category score across two comparable documents from the same brand.** The manual reports **no such figure for any category.** `UNKNOWN` — and this is the most important missing psychometric.

Two red flags visible in Table 2 that the manual never comments on:
- **`det` has α = -0.19** — a negative alpha, which is mathematically only possible with negative average inter-item covariance. Its component words *anti*-correlate. Yet KR-20 = 0.95. Extreme divergence.
- **`Linguistic`: α = 0.36, KR-20 = 1.00.** A 0.64 gap. Also `lack` (0.03 / 0.65) and `fulfill` (0.04 / 0.68) — α near zero.

### 7.3 EVERY CATEGORY WITH KR-20 BELOW 0.75 (the "do not report as precise" list)

13 categories. Extracted programmatically from Table 2 and hand-verified against the rendered PDF pages.

| # | Category | Abbrev | KR-20 | α | Entries | Why it's fragile |
|---|---|---|---|---|---|---|
| 1 | Wellness | `wellness` | **0.57** | 0.31 | 118 | Lowest KR-20 in LIWC-22. Very low base rate (Table 3: 0.02-0.05%). |
| 2 | Articles | `article` | **0.61** | 0.12 | 3/103 | Only 3 keywords (a/an/the) — KR-20 is structurally low with 3 items. **But this variable is otherwise rock-solid**: r=1.00 with 2015, huge base rate (2.8-9.3%), and it's a CDI input. **Low KR-20 here is an artifact of item count, not unreliability.** `[INFERENCE]` |
| 3 | Fillers | `filler` | **0.61** | 0.23 | 24 | 24 entries, base rate 0.00-0.61%. Near-zero in formal text (NYT mean 0.00, SD 0.01). |
| 4 | Mental health | `mental` | **0.63** | 0.40 | 126 | Base rate 0.01-0.04%. NEW in LIWC-22, no prior literature. |
| 5 | Fatigue | `fatigue` | **0.63** | 0.27 | 66 | Base rate 0.01-0.13%. NEW. |
| 6 | Memory | `memory` | **0.64** | 0.23 | 26 | Smallest-but-one dictionary (26 entries). Base rate 0.04-0.12%. NEW. |
| 7 | Lack | `lack` | **0.65** | **0.03** | 89 | α ≈ 0. Base rate 0.08-0.14%. NEW. |
| 8 | Fulfilled | `fulfill` | **0.68** | **0.04** | 49 | α ≈ 0. Base rate 0.07-0.16%. NEW. |
| 9 | 3rd person plural | `they` | **0.69** | 0.36 | 7/20 | Only 7 keywords. Base rate 0.54-0.96%. r=1.00 with 2015; low KR-20 is again largely item-count. `[INFERENCE]` |
| 10 | Substances | `substances` | **0.72** | 0.31 | 154 | Base rate 0.03-0.08%. NEW. |
| 11 | Assent | `assent` | **0.72** | 0.41 | 50 | Base rate 0.03% (NYT) to 3.21% (Conv) — a 100× register swing. |
| 12 | Reward | `reward` | **0.74** | 0.37 | 62 | Base rate 0.05-0.34%. **AND r=0.29 with LIWC2015** — the worst double-whammy in LIWC-22: unreliable AND non-transferable. |
| 13 | Nonfluencies | `nonflu` | **0.74** | 0.49 | 21 | Smallest dictionary (21 entries). Base rate 0.01% (NYT) to 1.60% (Conv). |

**Immediately above the line (0.75–0.80), treat with the same caution** `[INFERENCE]`:
`friend` 0.75 · `need` 0.76 · `want` 0.76 · `we` 0.78 · `ethnicity` 0.79 · `illness` 0.79 · `curiosity` 0.79 · `emo_anx` 0.80 · `emo_sad` 0.80.

**Cross-cutting pattern `[INFERENCE]`:** 8 of the 13 sub-0.75 categories are **brand new in LIWC-22** (`wellness`, `mental`, `fatigue`, `memory`, `lack`, `fulfill`, `substances`, plus `reward` which is effectively new). They are simultaneously the least reliable and the least studied. **The whole `States` block (need/want/acquire/lack/fulfill/fatigue) is the weakest region of the dictionary**: 4 of 6 are ≤0.76 KR-20, and α runs 0.03-0.27. Do not build a brand-voice feature on `States`.

**Also worth flagging** — categories with respectable KR-20 but α so low that the word set is internally incoherent by the classical measure: `det` (-0.19), `lack` (0.03), `fulfill` (0.04), `conj` (0.11), `need` (0.11), `article` (0.12), `acquire` (0.15), `prep` (0.16), `attention` (0.16), `want` (0.19), `cause` (0.21), `certitude` (0.22).

---

## 8. VALIDITY — WHAT THE MANUAL ITSELF CLAIMS

### 8.1 The effect-size passage, verbatim (manual p.13, txt 587-599)

> "It is beyond the scope of this manual to attempt to summarize the outstanding number of studies conducted at the intersection of text analysis and psychosocial processes since 1992. Using the search query 'LIWC text analysis' on Google Scholar, over 2,400 studies and/or papers are retrieved from the year 2021 alone. **In the dozens of studies from our own labs, correlations between LIWC affect or emotion categories from texts people write and their self-reports of the relevant affective feelings typically range from .05 to .40, averaging around ~.15 to ~.20. The correlations between judges' ratings of people's writing samples and the LIWC scores of the authors' writing samples are typically a bit higher, in the .15 to .30 range (a range similar to the correlation between people's self-reported and judges' ratings). We find slightly higher correlations among self-reports, judges' ratings, and LIWC for cognitive and social processes.** Note that **the correlations are highly dependent on the context** and what the instructions or topics of the writing samples (for general reviews, see: Boyd & Schwartz, 2021; Pennebaker, 2011; Tausczik & Pennebaker, 2010)."

**The numbers, extracted:**

| Comparison | Range | Typical |
|---|---|---|
| LIWC affect/emotion categories ↔ self-reported affect | **.05 to .40** | **~.15 to ~.20** |
| LIWC scores ↔ judges' ratings of the same writing | **.15 to .30** | (not stated) |
| Self-reports ↔ judges' ratings (the human-human benchmark) | "a range similar to" .15-.30 | — |
| Cognitive & social processes | "slightly higher" than the above | (not quantified) |

`[INFERENCE]` on interpretation: r = .15-.20 is ~2-4% of variance. **LIWC-derived affect scores explain single-digit percentages of variance in what people say they feel.** The human-judge benchmark being the *same* .15-.30 is the manual's defense: LIWC agrees with judges about as well as judges agree with self-reports. That is a fair defense of LIWC as a research instrument and a fatal objection to any product UI that presents a single document's LIWC score as a precise reading of anything.

### 8.2 Face validity claim (p.13, txt 577-586)

> "Establishing the validity of the various LIWC dimensions is an outstandingly large and difficult topic. **Almost by definition, the various LIWC content categories are face valid.** The more challenging question concerns how inter- and intra-personal psychological processes are reflected in language use. For example, do people who use a high rate of 'affiliation' words actually feel a high need for affiliation? Are they already well-connected with other people, or are they experiencing a high need due to a lack of meaningful social connections? What are the interpersonal effects of a person's high (versus low) use of affiliation words? Does the use of affiliation language correlate with or predict other objective measures of social connection, interpersonal needs, and spatiotemporal proximity to people who make for good affiliative prospects?"

The authors raise these questions and **do not answer them.** This is an explicit admission that the *interpretation* of a high category score is undetermined — a high `affiliation` score could mean connected OR lonely. **Directly applicable to brand voice:** a high `prosocial` score does not tell you whether the brand is caring or is performing caring.

### 8.3 The context-dependence caveats

Three separate places:

1. **p.13, txt 597-599:** *"Note that the correlations are highly dependent on the context and what the instructions or topics of the writing samples..."*
2. **p.14, txt 619-625, verbatim:** *"However, the ways in which context influences the words that people use — and the properties of those words — are many (van Dijk, 1999, 2009). **The base rate of word use varies considerably depending on what people are talking about and the context of their communication.** While it may be appropriate to use high rates of words about sex and death in your therapist's office, a tactful conversationalist may be less inclined to use the same words at high frequency while delivering a toast at their deeply religious grandmother's 105th birthday party."*
3. **p.14, txt 632-636, verbatim:** *"Importantly, Table 3 provides a glimpse into the ways in which word use shifts as a function context. Transcribed daily conversations, for example, typically have much shorter and common words, more positive emotion words, and far more I-words (e.g., I. me, my) than New York Times articles. **In fact, every corpus in Table 3 has its own unique linguistic fingerprint.** This is particularly apparent when looking at the four summary variables and function word categories."*
4. **p.13, txt 600-612, the strongest epistemic caveat, verbatim:** *"While the various dimensions of LIWC have been extensively validated over the years, across thousands of studies, and by hundreds of independent research labs, it is critical to appreciate the fact that human psychology is (perhaps ironically) complex beyond words. For scholars both within and outside of the psychological sciences, we emphasize the importance of approaching language data with an understanding that verbal behavior — and thus, LIWC measures derived from such behavior — are best suited to capturing some aspects of human psychology better than others. **One should not necessarily expect self-report questionnaires and LIWC scores of the same constructs to correlate strongly or, in some cases, even at all.** Indeed, different approaches to measuring a construct are often not correlated, but still validly reflect different (but equally valid) aspects of human psychology (Ganellen, 2007; Mauss & Robinson, 2009). In other cases, different approaches to measurement of the same construct often are tapping into truly different constructs altogether, as is often the case for self-reports versus more objective behavioral measures (Boyd, Pasca, et al., 2020; Boyd & Pennebaker, 2017)."*

**Design consequence `[INFERENCE]`:** "every corpus has its own unique linguistic fingerprint" is a warning that **register dominates.** A comparison of brand A's blog to brand B's tweets measures the medium, not the voice. Any brand-voice tool must **compare within register** and needs a register-matched baseline — which, as established in §5.4, does not exist in LIWC's norms for brand copy. This is the central methodological problem for the product.

### 8.4 The Contextualizer instruction (p.4, txt 175-186)

The manual devotes a module to this, and the framing is a direct instruction to tool builders:

> "When trying to understand what words can tell us about people, context is crucial (Boyd & Schwartz, 2021). Often, we might have a sense that certain types of words are being used a certain way, or that they reflect a particular type of psychosocial process. However, **it is important — crucial, even — that we critically examine our assumptions about word use.** Often, the best way to do this is to look at how words are being used in their broader context; this approach is often referred to as 'keywords in context.'"

`[INFERENCE]`: any category score surfaced in a product UI should be drillable to the actual matched tokens in context. The vendor's own manual says assumption-checking is crucial; a black-box score bar violates that.

---

## 9. DICTIONARY MECHANICS

### 9.1 Wildcards / stems `[MANUAL]` p.5, txt 211-215

> "Note too that word stems can be captured by the LIWC-22 system. For example, the dictionary includes the stem `hungr*` which allows for any target word that matches the first five letters to be counted as 'food' word (including hungry, hungrier, hungriest). **The asterisk, then, denotes the acceptance of all letters, hyphens, or numbers following its appearance.**"

- Wildcard is a **trailing asterisk** = "any sequence of letters, hyphens, or numbers may follow."
- The manual also shows a **leading** asterisk in the `lack` exemplars: `*less`. So prefix wildcards exist too. The manual never documents leading-wildcard semantics. `[INFERENCE]` — presumably "any characters before."
- **Over-matching is real and undocumented.** `hungr*` also matches nothing harmful, but Table 2's own exemplars include `look* for` (a wildcarded multi-word), `themsel*`, `frustr*`, `haha*`, `sooo*`, `rr*`. `rr*` in `filler` will match any word starting "rr". `UNKNOWN`: whether LIWC applies longest-match, and how a target word matching both a stem and a full-word entry is resolved.
- `UNKNOWN`: minimum stem length; whether asterisks may appear mid-word.

### 9.2 Multi-word entries / phrases `[MANUAL]`

- p.5, txt 203-204: dictionary contains "words, word stems, **phrases**, and select emoticons."
- p.5, txt 222-224: *"For LIWC-22, we have completely rebuilt the text processing engine, including the flexibility of LIWC-formatted dictionaries. **Dictionaries can now accommodate numbers, punctuation, short phrases, and even regular expressions.**"*
- Table 2 footnote (the key evidence): *"there are only about 8 primary negation words (e.g., wasn't, isn't) which are parts of **247 different entries (e.g., "wasn't happy")**."*
- Multi-word exemplars visible in Table 2: `too much` (tone_neg), `of course` (certitude), `good morning` (polite), `mental health` (mental), `have to` / `had to` (need), `don't have` / `didn't have` (lack), `don't care` (fatigue), `look* for` (curiosity, attention), `going to` / `have to` (focusfuture), `united states` (Culture, politic), `i i` (nonflu), `youknow` (filler).
- **The `n/m` counts in Table 2 quantify the phrase machinery.** `function` = 499 keywords / **1443 entries**, i.e. ~944 of the function-word entries are multi-word or inflected constructions. `auxverb` = 25/282 — 11× expansion. `negate` = 8/247 — 31× expansion.
- `UNKNOWN`: maximum phrase length; whether phrase matching is greedy; whether a matched phrase consumes its tokens so they can't also match single-word entries (**this is the single most consequential undocumented behaviour for reimplementation** — it determines whether percentages can exceed 100%).
- `UNKNOWN`: regex syntax and whether the default dictionary actually uses regexes.

### 9.3 Negation handling — the important finding

**LIWC-22 handles negation by ENUMERATION, not by parsing.** There is no negation-scope algorithm. "wasn't happy" is a literal dictionary entry that maps to whatever categories the authors assigned it. `[INFERENCE]` from the footnote, but a strong inference: the footnote's whole point is explaining why 8 negation keywords produce 247 entries.

Consequences `[INFERENCE]`:
- Negation is handled **only for the specific negated phrases someone thought to enter.** "not happy" may be covered; "not particularly happy," "hardly happy," "far from happy" almost certainly are not.
- Distance-based or syntactic negation ("I wouldn't say I'm happy") is **not** handled.
- **For brand copy this matters**: marketing language is full of constructions like "no compromises," "never settle," "not just another X" — where the positive-sounding head word may be counted at face value while the negation is missed unless that exact bigram is in the dictionary. **This is a systematic bias toward over-scoring positive sentiment in marketing copy.**
- The 2001 manual had an explicit **conditional-category** mechanism (`(01 23)12/69` = "if the preceding word is category 01 or 23, assign 12, else 69"; `<of>20/12` = "if followed by 'of', assign 20, else 12"). Whether LIWC-22's `.dicx` format retains conditional entries is `UNKNOWN` — the LIWC-22 manual never mentions conditionals, only "regular expressions."

### 9.4 Emoji, emoticons, netspeak, punctuation, numbers `[MANUAL]` p.5, txt 222-228

> "These additions allow the user to read 'netspeak' language that is common in Twitter and Facebook posts, as well as SMS (short messaging service, a.k.a. 'text messaging') and SMS-like modes of communication (e.g., Snapchat, instant messaging). **For example, 'b4' is coded as a preposition and ':)' is coded as a positive tone word.**"

- **Emoticons** (ASCII, e.g. `:)`, `:(`) are dictionary entries. `:(` is a listed exemplar of `emo_sad` in Table 2, and `:)` of `netspeak`. Dictionary is "over 12,000 words, word stems, phrases, and **select emoticons**."
- **Emoji** (Unicode pictographs) — **the manual never uses the word "emoji" once.** Only "emoticons." **`UNKNOWN` whether Unicode emoji are matched at all.** For a 2026 brand-voice tool analysing social copy this is a material gap; brand social content is emoji-dense. **Must be tested empirically before relying on it.**
- **Netspeak** is a first-class category (`netspeak`, 439 entries, exemplars `:), u, lol, haha*`), plus `assent`, `nonflu`, `filler` under `Conversation`.
- **Punctuation** is counted: 7 punctuation variables (`AllPunc`, `Period`, `Comma`, `QMark`, `Exclam`, `Apostro`, `OtherP`). Present in output/Tables 3 & 4 but **absent from Table 2** (so no reliability stats and no descriptions). Low-base-rate punctuation (colons, semicolons, dashes, quotes, parens) was **dropped** in LIWC-22 — presumably folded into `OtherP`, though the manual doesn't say. `UNKNOWN`.
- **Numbers**: dictionaries "can now accommodate numbers"; `number` category has 44/61 entries with exemplars `one, two, first, once`. `UNKNOWN` whether numerals (`12`, `2026`) count as words toward WC or into `number`. The 2001 manual had an explicit user setting for this ("Ignore them" / "List them separately" / "Add to LIWC category") — LIWC-22's behaviour is undocumented.
- **Case sensitivity: `UNKNOWN`.** Grepping the manual for `case sensit`, `lowercase`, `case-` returns nothing relevant. Dictionary entries are printed in lowercase throughout Table 2 including `I` → the `i` category lists exemplars "I, me, my, myself" with a capital I, so matching is almost certainly case-insensitive. `[INFERENCE]`, not stated. **Consequence for brand copy: ALL-CAPS headlines and Title Case are extremely common in marketing; if matching were case-sensitive it would silently fail. Must verify empirically.**
- `UNKNOWN`: tokenization rules — hyphenated compounds, contractions (are "don't" one token or two?), URLs, hashtags, @mentions. Note the corpus prep *stripped* URLs, hashtags and @mentions before analysis (txt 1556-1558, 1665), which means **the norms were computed on text with those removed** — so a brand-voice tool must strip them too, or its scores are not comparable to Table 3. `[INFERENCE]`, important.

### 9.5 One word → many categories `[MANUAL]` p.5, txt 203-215

> "Each dictionary entry is part of one or more categories, or subdictionaries, designed to assess various psychosocial constructs. For example, **the word `cried` is part of 10-word categories: affect, tone_pos, emotion, emo_neg, emo_sad, verbs, focuspast, communication, linguistic, and cognition. Hence, if the word `cried` is found in the target text, each of these 10 subdictionary scale scores will be incremented.** Most, but not all, of the LIWC-22 categories are arranged hierarchically. All sadness words, by definition, belong to the broader 'emo_neg', 'emotion', 'tone_neg', as well as the overall 'affect' category."

**Note the manual contradicts itself in this very paragraph.** `cried` is listed as belonging to **`tone_pos`** in the enumeration, then the next sentence says all sadness words belong to `tone_neg`. `tone_pos` for "cried" is almost certainly a typo for `tone_neg`. `[INFERENCE]` — but it means the manual's flagship worked example is wrong as printed. Flag this if anyone cites it.

Consequences:
- Percentages **do not sum to 100** across categories, and parent ≠ sum of children in general.
- Categories are heavily **collinear by construction**. `[INFERENCE]`: any multivariate model over LIWC variables (regression, clustering, distance metrics) will suffer severe multicollinearity. Do not feed all 117 into a linear model.
- Hierarchical roll-up is "most, but not all" — so you cannot assume a clean tree everywhere. `[MANUAL]`.
- The word `cried` counts into `communication` — a non-obvious cross-categorization. Cross-category assignment was done by the four authors "in randomly-assigned teams of two" (txt 286-288); it is a judgement call, not a rule.

### 9.6 Percentage of words captured

`[MANUAL]` p.14, txt 617-619: **"between 80% and 90% of all words people use."** Per-corpus `Dic` in Table 3 ranges 80.34 (NYT) to 93.60 (Conv); the full workbook ranges 80.34 (NYT) to 94.50 (SOC), Total = 88.04. LIWC2001 by comparison captured "on average, 80 percent" (2001 manual). So coverage improved ~8 points across 20 years.

`[INFERENCE]` for brand copy: expect **lower** Dic than the norms, because brand copy is dense in proper nouns, product names, and trademarks — none of which are in the dictionary. A low Dic on brand copy is a *composition* signal, not a language-quality signal, and it mechanically deflates every percentage-based category. **Consider reporting category scores as % of dictionary-captured words as well as % of total words.**

### 9.7 The core computation `[MANUAL]` p.3, txt 113-121

> "During operation, the LIWC-22 processing module accesses each text in your dataset, compares the language within each text against the LIWC-22 dictionary. Like all previous versions of LIWC, **the LIWC-22 text processing module works by counting all of the words in a target text, then calculating the percentage of total words that are represented in each of the LIWC subdictionaries.** After processing each text sample, the LIWC processing module writes the output to a data table that can be exported in several formats of your choosing, including spreadsheets (e.g., CSV for MS Excel), a newline-delimited JSON, and so on. As described in more detail below, the LIWC output includes the file name, total word count, and the percentage of words that were captured in the text for each language dimension."

Denominator = **total words in the text** (not dictionary-captured words).

---

## 10. CUSTOM DICTIONARIES, OTHER LANGUAGES, COMPANION MODULES

### 10.1 Custom dictionaries — Dictionary Workbench `[MANUAL]` p.3, txt 129-137

> "Historically, creating custom dictionaries was a tedious, esoteric process that only a conscientious programmer could love. **The dictionary workbench makes it possible for users to build a dictionary using a simple point-and-click interface, accompanied by a built-in error-checking tool. When completed, users can evaluate the psychometric properties of their dictionary — namely, Cronbach's α — on a dataset of their choosing.** Note that the underlying format of the LIWC-22 dictionary is considerably more flexible and dynamic than past versions of LIWC. Nevertheless, older LIWC-formatted dictionary files can be imported and seamlessly converted into the new dictionary format."

Footnote 1 (txt 154-156): *"Note that the older LIWC dictionary format (.dic) can be converted into the newer format (.dicx) but the new cannot be converted into the old format."*

Key facts for a brand-voice tool:
- Custom dictionaries are a **first-class supported feature**. A brand-specific lexicon (brand pillars, product vocabulary, forbidden words) is exactly what the Workbench is for. **This is the most promising extension point.** `[INFERENCE]`
- The Workbench computes **only Cronbach's α**, not KR-20 — even though the manual argues α "sorely underestimates." So the built-in psychometric check on your custom dictionary uses the metric the authors themselves distrust. `[INFERENCE]` on the irony; both facts are `[MANUAL]`.
- Formats: `.dic` (old) → `.dicx` (new), one-way.
- **From liwc.app help: `Analytic` cannot be computed from a user-supplied dictionary** — it "relies on LIWC-22's internal dictionaries." So custom-dictionary runs lose at least one summary variable. `UNKNOWN` whether Clout/Authentic/Tone are similarly unavailable.
- `UNKNOWN`: the `.dicx` file format spec. Not in the manual. Would need the software or vendor docs.

### 10.2 Other languages `[MANUAL]` p.24, txt 1154-1191

14 translations exist, each with a citation: Brazilian Portuguese, Chinese, Dutch, French, German, Italian, Japanese, Norwegian, Romanian, Russian, Serbian, Spanish, Turkish, Ukrainian. Repository: `https://www.liwc.app/dictionaries` (academic users).

> "To date, these translations have relied primarily on the LIWC2001, LIWC2007, or LIWC2015 dictionaries."

**No LIWC-22 translation existed as of 2022-02-16.** So multilingual brand-voice work using a translated dictionary is working against a 2015-or-older category set — and per §6.5, many of those categories don't map to LIWC-22.

The warning, verbatim (txt 1175-1186):
> "**WARNING: Translating LIWC into another language sounds deceptively simple. It's not.** We can provide multiple emails from people who have tried and ultimately gave up after years of effort. **Orchestrating a scientific, psychologically, and culturally valid translation of the LIWC dictionary often requires a team of full-time researchers working exclusively for a year or more on the translation process.** The translation of LIWC is not for the faint of heart.
> We and others have begun to encourage a much simpler approach: machine translation. **Rather than translating the dictionary, we strongly recommend translating your text samples into English and then running the English LIWC on them.** We know, we know, Google Translate doesn't do a perfect job. However, LIWC is heavily based on the analysis of common function, emotion, and other everyday words which all translate with great reliability. In general, automated translations of text data provide results that are quite trustworthy (Barbosa et al., 2021; Meier et al., 2021; Windsor et al., 2019)."

**Vendor-endorsed multilingual strategy: machine-translate the text to English, then run English LIWC.** `[INFERENCE]`: for brand voice this is risky in a specific way — MT normalizes style. Translating brand copy to English and measuring its "voice" measures the translator's register as much as the brand's. The vendor's own justification is that *function and emotion words* translate reliably, which is precisely the class MT most aggressively normalizes. Use with a documented caveat.

### 10.3 Companion processing modules `[MANUAL]` pp.3-4, txt 123-198

Eight modules beyond the core LIWC Analysis:

| Module | What it does (per manual) | Brand-voice relevance `[INFERENCE]` |
|---|---|---|
| **Dictionary workbench** | Point-and-click custom dictionary building, error checking, Cronbach's α evaluation on your own dataset | **Highest. The extension point for brand-specific lexicons.** |
| **Word frequencies and word clouds** | Word frequency table + saveable word-cloud image | Useful for auditing what's actually driving a score |
| **Topic modeling (MEM)** | Meaning Extraction Method (Chung & Pennebaker, 2008): factor-analyse texts (SVD or other) to "discover dominant themes and meaning in your dataset" | Message-pillar discovery from a brand's corpus |
| **Narrative arc** | Boyd, Blackburn & Pennebaker (2020) *Science Advances*: staging, plot progression, cognitive tension; "graphs and metrics that reflect the degree to which each text resembles a normative narrative shape" | Long-form brand storytelling / campaign narrative |
| **Language style matching (LSM)** | Ireland & Pennebaker (2010): function-word-based similarity between texts — "how similarly two people talk with each other in dyads or larger groups, whether they write in similar styles, or more broadly how similarly two or more groups may be writing or thinking alike" | **Second highest. This is the natural "is this on-brand?" metric — LSM a candidate asset against the brand's canonical corpus. Function-word based, therefore topic-robust.** |
| **Contextualizer** | Keywords-in-context extraction, N words before/after a target word | Explainability / drill-down in the UI. See §8.4. |
| **Case studies** | All modules focused on a single text | Single-asset review workflow |
| **Prepare transcripts** | "helps users to clean conversation transcripts to run different types of LIWC analyses" | Low — conversation-specific |

Core module I/O `[MANUAL]` p.2, txt 101-109:
- **Input:** .txt, PDF, RTF, .docx, CSV, .xlsx. Spreadsheet cells can each be a separate text.
- **Interfaces:** GUI **and a Command Line Interface (CLI)** — *"via a Command Line Interface (CLI) from your command line, or from other platforms that can interface with your system's command line (for example, R or Python)."* **This is the integration path for a tool.**
- **Output:** CSV, newline-delimited JSON, others.
- **Platforms:** PC and Mac.
- From liwc.app: segmentation options exist (split into ~N-word segments, or by special characters / carriage returns).
- `UNKNOWN`: CLI flag syntax, exact JSON schema, throughput, whether there's a server/API mode. **No API endpoint is documented in any source I opened. Do not assume one exists.**

### 10.4 Licensing (cover page, verbatim, txt 16-18)

> "The LIWC-22 program is owned and distributed by Pennebaker Conglomerates and is intended for **academic, university-based research purposes only**. For all other uses of LIWC (e.g., **commercial use**, non-profit organization use), **Receptiviti, Inc. has exclusive distribution rights**."

Contact: `https://www.liwc.app/contact`. Pricing, license terms, seat counts, API availability: **`UNKNOWN` — no source I opened states any of these. Do not guess.**

---

## 11. WHAT CHANGED SINCE 2001 (philosophy + original methodology)

Skimmed only, per brief. Source: `extracted/Linguistic_inquiry_and_word_count_LIWC.txt` (LIWC2001 manual, Pennebaker/Francis/Booth, Lawrence Erlbaum, 946 lines, 23pp).

### 11.1 Original dictionary construction — the judge-agreement procedure `[MANUAL, 2001]` pp.13-14

Word generation: same seed sources as LIWC-22 — *"common emotion rating scales, such as the PANAS (Watson, Clark, & Tellegen, 1988), Roget's Thesaurus, and standard English dictionaries"* — then *"brain-storming sessions among 3-6 judges."*

**Judging phase 1** (scale level), verbatim rules:
> "1) a word remained on the scale list if two out of three judges agreed, 2) a word was deleted from the scale list if at least two of the three judges agreed it should be excluded, and 3) a word was added to the scale list if two out of three judges agreed. Due to the objective nature of elements in the Standard Language Dimensions category (e.g., articles, pronouns, prepositions), judges' ratings were not collected for the various scale lists in that category."

**Judging phase 2** (category discrimination): judges saw category-level alphabetized lists (e.g. all Cognitive Process words) and decided both category membership and which mid-level scale(s) applied.
> "Percentages of agreement for judges' ratings were acceptable for all LIWC2001 Category and scale lists (ranging from a **low of 86% agreement for Optimism to 100% agreement for Relatives**)."
After phase 2: *"The final percentages of judges' agreement for this second pass ranged from **93% agreement for Insight to 100% agreement for Eating, Metaphysical, Friends, Relatives, and Humans.**"*

**Timeline + 1997 revision:**
> "The initial LIWC judging took place in 1992-1994. A significant LIWC revision was undertaken in 1997... Text files from several dozen studies, totaling over 8 million words were analyzed... **Original LIWC categories that were used at very low rates (less than 0.3 percent of words made up the category) or that suffered from consistently poor reliability or validity were omitted.**... Finally, once the entire new LIWC dictionary was assembled, any words that were not used at least 0.005 percent of the time in our previous text files or were not listed in **Francis and Kucera's (1982) Frequency Analysis of English Usage** were excluded."

### 11.2 Philosophy shift 2001 → 2022

| Dimension | LIWC2001 | LIWC-22 | Note |
|---|---|---|---|
| **Selection authority** | Human judges, majority-of-3 rule, % agreement reported | Judges (3-4) **plus statistical/algorithmic screening**: base-rate analysis via MEH, top-5000-word candidate generation, correlation with existing categories, CoreNLP POS tagging, internal-consistency-driven omission, then a full repeat pass | Manual p.6, txt 240-303. Explicit: *"more recent versions have depended on establishing a harmony between the domain expertise and knowledge of human raters and sets of increasingly complex algorithms and statistical models."* |
| **Reliability reporting** | Judge % agreement + LIWC-vs-judge Pearson r per category | Cronbach's α + KR-20 per category, computed on a purpose-built 31M-word corpus; α explicitly deprecated | 2001 reported *external* validity per category (Judge 1 / Judge 2 columns); **LIWC-22 reports internal consistency and gives only aggregate validity ranges.** `[INFERENCE]`: this is arguably a *regression* in transparency — LIWC2001's Table 1 had per-category validity coefficients, LIWC-22 has none. |
| **Frequency floor** | Hard thresholds: category base rate ≥0.3%; word used ≥0.005%; must appear in Francis & Kucera (1982) | Softer: words must "occur at least once across multiple corpora"; internal-consistency-based pruning with a judge veto | LIWC-22 has categories far below the old 0.3% floor (`mental` 0.04%, `wellness` 0.05%, `memory` 0.09%) — **the old floor would have excluded most of the States block.** `[INFERENCE]` |
| **Norming corpus** | 43 studies, ≥1,695 writers, >1.6M words, 4 text classes (emotional writing / trivial writing / 30 top-selling 1995 paperbacks / 7 observational speech studies) | 15 curated corpora, 15,000 texts, >31M words, purpose-built "Test Kitchen" | 19× more words, and deliberately register-diverse rather than opportunistic. 2001 was explicitly *"whatever datasets we had collected or could find"* (LIWC-22 manual, txt 338-339) |
| **Variable count** | **74** output variables (2001 manual txt 137, 151, 340, 483); "up to 84 output variables" written per file (txt 572) | **117** | ~58% growth |
| **Dictionary size** | ~2,300 words `[INFERENCE]` from summing the 2001 Table 1 #Words column — not stated | "over 12,000 words, word stems, phrases, and select emoticons" | |
| **Coverage (Dic)** | "on average, 80 percent" | "between 80% and 90%" | |
| **Ambiguity resolution** | **Explicit conditional-category grammar** in the dictionary file: `(01 23)12/69` (preceding-word condition), `<of>20/12` (following-word condition) | Not mentioned. Replaced by "short phrases and even regular expressions" | The 2001 mechanism was a genuine mini-DSL for word-sense disambiguation. Whether `.dicx` retains it: `UNKNOWN`. |
| **Numerals/abbrev/emoticons** | User-configurable: "Ignore them" / "List them separately" / "Add to LIWC category"; abbreviation defined as ≥2 alpha chars separated by periods | Not documented; emoticons are just dictionary entries; "dictionaries can now accommodate numbers, punctuation" | LIWC-22 lost the documented user control (or at least the documentation of it) |
| **Emotion vs sentiment** | Undifferentiated: `Affect` → `Posemo`/`Negemo` → `Posfeel`/`Optim`/`Anx`/`Anger`/`Sad`; also `Inhib` | Bifurcated: sentiment (`tone_pos`/`tone_neg`) vs emotion (`emotion`/`emo_*`); `Inhib` gone; swear relocated | The single biggest conceptual change. Driven by Jaidka et al. (2020) and Sun et al. (2020) — see §6.4. |
| **Scope of ambition** | Single word-count engine + custom dictionary loading | Word count + 8 companion modules (MEM topic modeling, narrative arc, LSM, Contextualizer, workbench, case studies, word clouds, transcript prep) | LIWC-22 is a platform, not a counter |
| **Epistemic stance** | Confident: "the LIWC scales and judges' ratings are highly correlated" | Hedged and self-critical: r ≈ .15-.20; "One should not necessarily expect... to correlate strongly or, in some cases, even at all"; a whole module (Contextualizer) exists to challenge your assumptions | **The most striking change. The authors got substantially more honest about the instrument's limits over 21 years.** `[INFERENCE]` |

Continuity worth noting: the LIWC-22 manual's Step 1 language is nearly verbatim the 2001 text (PANAS, Roget's, standard English dictionaries, 3-4 judges brainstorming). The *seed methodology* did not change; the *filtering* methodology did.

---

## 12. CONSOLIDATED RISK REGISTER FOR THE BRAND-VOICE TOOL `[INFERENCE]`

| # | Risk | Severity | Mitigation |
|---|---|---|---|
| 1 | Analytic/Clout/Authentic/Tone cannot be computed without a license; weights undisclosed | **Blocking** | License via Receptiviti (commercial), or drop them and build named-differently transparent composites |
| 2 | No brand/marketing register in the norms; Table 3 has no baseline for brand copy | **Blocking for "vs. benchmark" features** | Build your own register-matched baseline corpus of brand copy. Never compare a brand asset to the "Others" column. |
| 3 | Register dominates voice ("every corpus has its own unique linguistic fingerprint") | **High** | Compare within channel/format only. Stratify by asset type. Never pool a blog with tweets. |
| 4 | 13 categories KR-20 < 0.75; whole `States` block weak | **High** | Suppress or heavily caveat: wellness, article*, filler, mental, fatigue, memory, lack, fulfill, they*, substances, assent, reward, nonflu. (*article/they are item-count artifacts, safe to use.) |
| 5 | Validity ceiling r ≈ .15-.20 vs self-report | **High** | No precise single-document claims. Report ranges/bands. Require minimum word counts. |
| 6 | Negation handled only by phrase enumeration → systematic over-scoring of positive sentiment in marketing copy ("no compromises", "never settle") | **High** | Test empirically on real brand copy. Consider a negation-scope pre-pass or post-hoc correction. |
| 7 | Emoji handling completely undocumented; only ASCII emoticons confirmed | **Medium-High** for social copy | Empirically test emoji before shipping any social-copy feature |
| 8 | 24 categories have r < 0.80 with LIWC2015 → prior literature doesn't transfer | **Medium-High** | Cite only post-2022 LIWC-22 studies for those. Use §6.5 table as a gate. |
| 9 | WPS unstable on fragment-heavy text (Twitter SD 100.6 > 3× mean); workbook and Table 3 disagree 4× on Conversations WPS | **Medium** | Do not use WPS on headlines/CTAs/bullets. Resolve the discrepancy or drop WPS. |
| 10 | Percentages are not independent; one word feeds up to 10 categories | **Medium** | No naive multivariate models over all 117. Reduce dimensionality or hand-select an orthogonal-ish subset. |
| 11 | Norms conditioned on Dic ≥ 65, ≥100 words, URLs/hashtags/@ stripped | **Medium** | Apply identical preprocessing, or your scores aren't comparable to any published norm |
| 12 | Low Dic on brand copy (proper nouns/product names) mechanically deflates all percentages | **Medium** | Report both %-of-total and %-of-dictionary-words; surface Dic prominently |
| 13 | Norms are pre-2021 language; latest corpus year 2020 | **Medium** | Disclose vintage. Expect drift on netspeak/social categories. |
| 14 | `allure` is the only ad-derived category, is brand-new, unvalidated, single weak citation, exemplars are high-frequency function words | **Medium** — and it's the most tempting variable for this use case | Do not make `allure` a headline metric without independent validation on your own corpus |
| 15 | Custom-dictionary runs lose Analytic (and possibly the other summary vars) | **Medium** | Plan two passes: default dictionary for summary vars, custom for brand lexicon |
| 16 | Multi-word phrase matching semantics (token consumption) undocumented | **Medium** for reimplementation | Do not reimplement. If forced, test whether percentages can exceed 100%. |
| 17 | Case sensitivity undocumented; ALL-CAPS headlines pervasive in marketing | **Medium** | Empirically test with a caps/lowercase pair |
| 18 | No test-retest reliability reported for any category | **Medium** | Estimate it yourself on paired brand assets before setting any threshold |
| 19 | `Authentic` measures *perceived* honesty from a deception-detection paper | **Medium** — reputational/legal | Never present as an honesty or truthfulness score |
| 20 | Table 2 vs Table 3 disagree on `substances` parent; workbook vs Table 3 disagree on Conv norms; manual's own `cried`/`tone_pos` example is wrong | **Low-Medium** | Treat the manual as authoritative-but-imperfect. Verify anything load-bearing against the workbook and empirically. |
| 21 | No documented API/server mode; CLI flags undocumented | **Low-Medium** | Confirm integration path with the vendor before architecting |

---

## Sources

Sources I actually opened, in order of weight.

**Primary — local PDF + extracted text (read in full):**
1. Boyd, R. L., Ashokkumar, A., Seraj, S., & Pennebaker, J. W. (2022). *The development and psychometric properties of LIWC-22*. Austin, TX: University of Texas at Austin. https://www.liwc.app
   - `extracted/LIWC-22Manual-DevelopmentandPsychometrics.txt` — all 2095 lines read.
   - `LIWC-22Manual-DevelopmentandPsychometrics.pdf` — PDF pages 12-13 (printed pp.11-12, Table 2) read as rendered images; PDF page indices 10, 11, 12, 14, 15, 16, 21, 22, 23 extracted with PyMuPDF span coordinates for exact column/indentation recovery.
   - Specific loci cited above: cover/licensing p.1 (txt 16-18); modules pp.2-4 (txt 91-198); dictionary + stems + netspeak p.5 (txt 199-235); development Steps 1-7 pp.6-7 (txt 239-311); Test Kitchen pp.8-9 (txt 331-388); Table 1 p.9 (txt 366-388); reliability argument p.10 (txt 392-428); Table 2 pp.11-12 (txt 432-573); validity p.13 (txt 577-612); context p.14 (txt 616-643); Table 3 pp.15-16 (txt 647-786); changes pp.17-21 (txt 791-994); Table 4 pp.22-23 (txt 998-1148); translations p.24 (txt 1154-1191); references pp.26-31; Appendix A pp.32-37 (txt 1475-1670); Appendix B pp.38-48.

**Primary — companion data file (downloaded and parsed):**
2. Boyd et al. (2022). *LIWC-22 Descriptive Statistics — Test Kitchen* (XLSX), workbook internal date 2022-12-14.
   https://www.liwc.app/static/documents/LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx
   Downloaded 2026-07-30, HTTP 200, 60,349 bytes. Local copy: `research/LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx`. Parsed with openpyxl: 119 rows × 33 cols = 117 variables × (15 corpora + Total) × (Mean, SD). This is the source for the 117-variable confirmation (§1.4) and the all-15-corpora norms (§4.5). Referenced by the manual's own footnote 3, p.14.

**Secondary — local:**
3. Pennebaker, J. W., Francis, M. E., & Booth, R. J. (2001). *Linguistic Inquiry and Word Count (LIWC): LIWC2001*. Lawrence Erlbaum.
   `extracted/Linguistic_inquiry_and_word_count_LIWC.txt` — skimmed per brief. Read: custom dictionaries & conditional categories (lines 174-268); numerals/abbreviations/emoticons (160-173); dictionary development & judge agreement (595-660); external validity (662-690); base rates (692-700); LIWC2001 Table 1 variable list (760-800+). Used only for §11.
4. Sajadi, A., Damevski, K., & Chatterjee, P. (2025). *Psycholinguistic Analyses in Software Engineering Text: A Systematic Literature Review*. arXiv:2503.05992v2.
   `extracted/2503.05992v2.txt` — targeted reads: lines 215-260 (LIWC description + "precise calculations... remain unknown"), 342-345 (12,000-word dictionary), 829-885 (which categories studies use). Used as independent corroboration in §2.3.
5. Tausczik, Y. R., & Pennebaker, J. W. (2010). *The psychological meaning of words: LIWC and computerized text analysis methods.* Journal of Language and Social Psychology, 29(1), 24–54.
   `extracted/TausczikPennebaker2010.txt` — grepped only, for summary-variable formulas. **Result: no hits for Analytic/Clout/Authentic/formula/z-score. It predates the summary variables and contains nothing about them.** Recorded as a negative finding.

**Web (fetched 2026-07-30):**
6. https://www.liwc.app/help/liwc — LIWC-22 official help. Source of: *"Although the algorithms are proprietary, you can compute them by going to the research articles on which they are based"*; *"The numbers are standardized scores that have been converted to percentiles (based on the area under a normal curve)"*; 1-99 range; Analytic = the CDI; Analytic unavailable with custom dictionaries; missing values for sparse texts; segmentation options; file formats.
7. https://www.liwc.app/help/psychometrics-manuals — document inventory for LIWC-22 / 2015 / 2007 / 2001 / 1999. Confirms no formula document is published.
8. https://www.liwc.app/help/howitworks — matching description ("word stems, emoticons, and other specific verbal constructions"; percentage computation; overlapping categories; the "celebrate" and "mad for her" examples; 10,000 vs 100 word reliability; 25-50 word skepticism floor). Confirms wildcards/case/negation/multi-word mechanics are NOT documented publicly.
9. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0115844 — Pennebaker, Chung, Frazee, Lavergne & Beaver (2014), *When small words foretell academic success*, PLOS ONE 9(12):e115844. **Source of the only published summary-variable formula:** `CDI = 30 + article + preposition - personal pronoun - impersonal pronoun – auxiliary verb – conjunction – adverb – negation`; constant-30 rationale; PCA 35.1% variance; r = .98 additive-vs-factor; α = .71.
10. https://journals.sagepub.com/doi/10.1177/0261927X13502654 — Kacewicz, Pennebaker, Davis, Jeon & Graesser (2014), *Pronoun use reflects standings in social hierarchies*, JLSP 33(2):125-143. **Fetch returned only Sage landing-page furniture; no article text (paywalled). I could NOT verify any Clout formula.** Recorded as unverified.
11. https://www.liwc.app/help/liwc-features — attempted; **HTTP 404**.

**Cited by the manual but NOT opened by me** (so nothing above is attributed to them beyond the manual's own characterization): Newman, Pennebaker, Berry & Richards (2003) *Lying words*, PSPB 29(5):665-675 (Authentic origin); Cohn, Mehl & Pennebaker (2004) *Linguistic markers of psychological change surrounding September 11, 2001*, Psychological Science 15(10):687-693 (Tone origin); Kannan & Tyagi (2013) *Use of language in advertisements* (allure origin); Al-Mosaiwi & Johnstone (2018); Chung & Pennebaker (2008) MEM; Ireland & Pennebaker (2010) LSM; Boyd, Blackburn & Pennebaker (2020) narrative arc; Kuder & Richardson (1937).

**Tools used for verification:** PyMuPDF (`fitz`) for coordinate-level span extraction and indentation recovery; `openpyxl` for the norms workbook; `pdftotext -layout` output (pre-existing); `curl` for the workbook download; Read tool's PDF image rendering for visual confirmation of Table 2 pp.11-12.

*Notes compiled 2026-07-30.*
