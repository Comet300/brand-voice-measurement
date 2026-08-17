# Adversarial Verification: "LIWC categories can be mapped onto brand voice dimensions to produce meaningful brand voice measurements."

Role: adversarial verifier. Brief was to attack the claim, not support it. Bias toward
"could not verify". Written 2026-07-30.

**Headline result: the claim is PARTIALLY_TRUE, and I found one primary source that
neither refutes nor confirms it but reframes it — a study that did the exact experiment
the research phase declared missing, and got an answer that is bad for the tool's
premise but not fatal to it.**

---

## 0. The single most important find: the missing study exists, and it was measured

Research note `07-brand-voice-theory.md` states as a load-bearing claim:

> "I could not locate any study that measures a brand's personality on a validated scale,
> independently measures LIWC/stylometric features of that same brand's copy, and reports
> the correlation between them — this is the largest evidentiary hole in the tool's premise."

**That study exists. I found it, downloaded it, and read it in full.**

Xu, A., Liu, H., Gou, L., Akkiraju, R., Mahmud, J., Sinha, V. S., Hu, Y., & Qiao, M. (2016).
"Predicting Perceived Brand Personality with Social Media." *Proceedings of the Tenth
International AAAI Conference on Web and Social Media (ICWSM 2016)*, Vol. 10 No. 1,
pp. 436-445. DOI 10.1609/icwsm.v10i1.14733.

- Retrieved via OpenAlex (`oa_status: diamond`), PDF downloaded from
  `https://ojs.aaai.org/index.php/ICWSM/article/download/14733/14582` (757,494 bytes),
  extracted with `pdftotext -layout` to `/tmp/brandpers.txt` (658 lines), figures read
  visually from PDF pages 5-8.
- All authors IBM Research – Almaden.

### Design (verbatim from the paper)

Ground truth: **"We collect 10,950 survey responses to obtain 219 brands"**; "50 survey
responses were collected" per brand from "3,060 participants"; Aaker's 42 traits, and the
paper states the scale was **7-point** ("on a 7-point scale, the standard error of an
estimation of a brand's personality trait was from 0.15 to 0.25 with a mean of 0.20").

> Note: this is a genuine conflict with `07-brand-voice-theory.md`, which established from
> Aaker (1997) p.350 that the *original* scale was five-point. Xu et al. used a 7-point
> adaptation. Both notes are right about their own source. Do not cite Xu et al. as
> evidence about Aaker's scale.

Features: **"we used the same features from Linguistic Inquiry and Word (LIWC)"** —
**"Over 60 LIWC features were extracted"**, "(60 categories in total)", times "seven
descriptors of the distribution of documents over each LIWC feature: mean, 5th to 95th
percentile, variance, skew, kurtosis, minimum, and maximum" = "420 predictive variables
(60 LIWC features x 7 descriptors = 420 predictors)".

Three text sources, and this is the crux:
1. **User Imagery** — 1,996,214 Twitter follower self-descriptions (avg 12.1 words)
2. **Employee Imagery** — 312,400 Glassdoor employee reviews (avg 86.85 words)
3. **Official Announcement** — 680,056 brand tweets (avg 14.0 words) — **this is the only
   source that is brand-authored copy**

Model: Lasso, glmnet, 10-fold CV nested inside 10-fold CV, "predicted R2".

### Result 1 — the brand's OWN copy is the WEAKEST of the three predictors

Read visually from **Figure 1, PDF page 5**. Predicted R² by factor, used individually:

| Factor | predicted R² (read from Figure 1) |
|---|---|
| User Imagery (what customers say) | ~0.255 |
| Employee Imagery (what staff say) | ~0.245 |
| **Official Announcement (the brand's own tweets)** | **~0.10** |

Verbatim text: **"Post-hoc tests between paired factors showed that R2 values predicted
from Official Announcement factor were significantly lower than from User Imagery and
Employee Imagery factors (p < 0.01). This indicates that Official Announcement has
significantly less predictive power than User Imagery and Employee Imagery factors."**

And: **"the Official Announcement factor had significantly lower R2 values than other
factors across all the brand personality dimensions (p < 0.05)."**

Figure 3 (PDF page 7) gives the relative weight in the combined model:
**Users Imagery 40.9%, Employees Imagery 38.0%, Announcements 21.1%.**

The footnote closes the obvious escape route — it is not a sample-size artifact:
**"We also undersampled the User data until the number of user descriptions was equal to
the number of tweets (Announcement) for each brand. There were no statistically significant
differences in predicted R2 values between the undersampled and full-size data (p = 0.32,
t-test). R2 values from Announcement was still lower than from the undersampled User data
(p < 0.01)."**

**This is the strongest single piece of evidence against the claim as normally stated.**
The one published study that regressed measured brand personality on LIWC features of the
brand's own copy found the brand's own copy explains roughly 10% of variance and is
significantly the weakest of three available signals. A brand voice tool reads *only* the
Official Announcement channel. It is operating on the weakest leg of the tripod.

### Result 2 — topic content dominates, exactly as the objection predicts

Read visually from **Figure 4, PDF page 8** — predictive power by LIWC branch:

| LIWC branch | weight |
|---|---|
| **Personal Concerns** | **23.1%** |
| Linguistic Processes | 13.2% |
| Cognitive Processes | 12.2% |
| Relativity | 12.2% |
| Social Processes | 11.7% |
| Biological Processes | 11.9% |
| Affective Processes | 8.0% |
| Perceptual Processes | 5.6% |
| Spoken Categories | 2.4% |

Verbatim: **"We found Personal Concerns had the most predictive power in predicting brand
personality."** Personal Concerns in LIWC2001 is the topical-content branch (work, home,
leisure, money, religion, death).

The reported coefficients are almost a parody of the topic confound:

- **"we found that sport words offered the most significant influence within the model for
  Ruggedness. A greater proportional use of sport words was likely to increase the chance
  for a brand to be perceived as masculine (β = 0.38), rugged (β = 0.20), tough (β = 0.18),
  and outdoorsy (β = 0.09)."**
- **"the frequency of eating words was negatively correlated with good-looking (β = -0.18),
  feminine (β = -0.14), glamorous (β = -0.12), and upper-class (β = -0.10). One possible
  explanation is that eating words can be associated with body size"**
- **"money words were negatively correlated to the perception of family-oriented (β = -0.14);
  death words were positively correlated to the perception of hard-working (β = 0.1)"**

Cross-reference the paper's own Table 1 (PDF page 4) top-rated brands: masculine =
"ESPN, Dick's, Advance Auto Parts, Home Depot, Lowe's"; outdoorsy = "Columbia Sportswear,
The North Face, Dick's, Sports Authority".

So the model learned: sporting-goods retailers use sports words, and sporting-goods
retailers are rated masculine and rugged. **That is an industry classifier wearing a
personality label.** The brief's hypothetical ("a skincare brand and a bank differ in
body/health words because of WHAT they sell") is not hypothetical; it is the published
finding, with coefficients.

### Result 3 — but the STYLE half also worked, and worked on the right constructs

This is where honesty requires conceding ground to the claim. Verbatim:

> **"Linguistic Processes had a significant influence on regression models for Competence
> and Sophistication dimensions. For example, a high frequency of prepositions was likely
> to enhance the perception of Competence including corporate (β = 0.16), secure (β = 0.12),
> successful (β = 0.08), reliable (β = 0.06), technical (β = 0.06), and leader (β = 0.06).
> The frequent use of first & second person pronouns had a negative correlation with the
> perception of Sophistication such as upper-class (β = -0.20). ... Many prepositions and
> fewer first & second person pronouns are often found in official documents and academic
> writings (Herring 1996). This indicates that a formal language style could enhance the
> perception of Competence and Sophistication."**

Prepositions up, personal pronouns down, predicting Competence and Sophistication, and the
authors themselves name the mechanism as **formality**. Those are literally CDI/Analytic
terms with the CDI's signs (`+preposition`, `−personal pronoun`). Independent
corroboration from my own PCA-of-norms work (`00d-effective-dimensionality.md`): PC1 =
28.5% of variance = formality, negative pole `Analytic`/`prep`/`article`/`BigWords`,
positive pole `ppron`/`auxverb`/`adverb`.

Two independent routes converge on the same conclusion: **the formality axis is the part
that transfers.** The topical branches are the part that is an industry classifier.

Caveats on Xu et al. that I am not glossing over:
- 219 observations, 1,260 predictors. Lasso with nested CV mitigates but does not eliminate
  the overfit risk; the R² are cross-validated ("predicted R2") which is the right choice.
- 42 dependent variables, and per-trait R² ranged **"from 0.18 (MAE = 0.1215) to 0.67
  (MAE = 0.0807) with an average value of 0.42"**. The headline 0.67 is `technical`, a
  trait a topical classifier would nail trivially. **"The R2 values of Western and honest
  traits were below 0.20"** — `honest` R² = 0.18. The construct closest to "authenticity"
  is the second-worst-predicted trait in the paper.
- LIWC2001-era (paper cites "Pennebaker, J.W.; Martha E.F.; and Roger J.B. 2001"). Per
  `03-methodology-pitfalls.md`, `Relativity` and `Inclusive` were deleted in LIWC-22, so
  the 12.2% Relativity branch **cannot be reproduced on LIWC-22 at all.**
- Ground truth is *perceived* personality, which is the correct target for a brand voice
  tool but is not "brand voice"; it is audience reception.

---

## 1. Objection: LIWC was validated on individuals writing spontaneously about themselves

### Verified

The Test Kitchen corpus is 15 corpora, enumerated in Table A1 (manual pp.33-35) and
already transcribed by the orchestrator in `00-orchestrator-verified.md` §2. I re-grepped
the manual and confirm: **zero marketing, advertising, brand-authored, or press-release
text.**

The manual is explicit that its unit of analysis is a person, manual p.8 (extracted lines
356-359, read directly):

> **"Note that for most corpora, single texts reflected the writings from a single person.
> For example, each text from the Blog or Email corpus included multiple blog entries or
> emails from the same person."**

And states its design goal, manual p.8 (extracted lines 331-332):

> **"The challenge for psychological researchers, however, is to assemble a large array of
> texts that broadly represent the ways words are used by everyday people in everyday
> life."**

"Everyday people in everyday life" is the stated target population. Brand copy is not in
it, and this is the instrument's own framing, not an outsider's characterisation.

I also grepped the full 2,095-line manual for institutional-authorship guidance
(`organization|institution|committee|multiple author|collective|corporate|company`). There
is **no guidance anywhere on applying LIWC to text with no single author.** The only hits
are the Receptiviti licence line, the Enron corpus description, acknowledgements, and
bibliography entries. The instrument's documentation is silent on the case brand copy
occupies.

### Can careful design neutralise it?

**Partially, and only by abandoning the psychological reading.** Two facts do real work
here, and both are in the instrument's own data:

1. The Test Kitchen already contains three corpora that are *not* spontaneous
   self-reference and LIWC scores them anyway without complaint: **Movies** (fictional
   dialogue written by screenwriters and performed by actors — the closest structural
   analogue to ghostwritten brand copy in the entire corpus), **Novels/Short Stories**
   (invented narrators), and **NYT** (institutionally edited journalism). LIWC's authors
   included ghostwritten, committee-edited, performed text in their own norming corpus.
2. Therefore "LIWC cannot process ghostwritten text" is false. What is false is the
   *inference* from the score to an author's mind.

**Verdict on this objection: not fatal to measurement, fatal to psychological inference.**
The distinction is exact: a dictionary count is a property of a text and is well-defined
regardless of who wrote it or how many people edited it. What dies is every sentence of
the form "this brand is X". Nothing dies in sentences of the form "this text contains X% of
words in category Y, versus Z% in the reference corpus."

**Design action:** the unit of measurement must be the *text*, never the *brand-as-agent*.
Schema field names must be measurement names, not construct names. (Already recorded as a
gotcha in `02-construct-validity.md`; I confirm it independently and would strengthen it
from a gotcha to a hard schema constraint.)

---

## 2. Objection: brand copy is ghostwritten and committee-optimised; there is no psyche to infer

### Verified — and stronger than the brief states

The brief says "there is no psyche to infer." That is true but it is the weaker version of
the objection. The stronger version, which I can support from the norm table, is:
**LIWC's status and authenticity variables rank a fictional character above a real
legislator.**

Computed from `research/liwc22_norms.csv` (the official vendor workbook, downloaded by the
orchestrator, 60,349 bytes, sheet dated 2022-12-14), full ranking of all 15 registers:

**Clout — vendor definition (liwc.app/help/liwc, fetched this session): Clout "refers to
the relative social status, confidence, or leadership that people display through their
writing or talking."**

| rank | register | Clout |
|---|---|---|
| 1 | **Movies** (fictional dialogue) | **77.73** |
| 2 | **TAT** (made-up stories about pictures) | **77.38** |
| 3 | Novels | 66.23 |
| 4 | Short Stories | 65.69 |
| 5 | Emails (Enron) | 56.54 |
| 6 | **Speeches (U.S. Congress)** | **55.10** |
| 7 | NYT | 53.90 |
| … | … | … |
| 15 | SOC (stream of consciousness) | 6.48 |

**Screenwriters' invented dialogue scores 22.6 points higher on "social status, confidence,
or leadership" than speeches actually delivered on the floor of the United States Congress.
Psychology-experiment subjects inventing stories about ambiguous pictures (TAT, 77.38) beat
Congress by 22.3 points.** Whatever Clout measures, it is not status; on LIWC's own norms
it tracks second-person and third-person address density, which is a property of the
*dialogue form*, not the speaker's rank. (Consistent with the vendor grounding it in
Kacewicz et al.; per `01-liwc22-internals.md` and `06-oss-lexicon-alternatives.md` the
formula itself is closed-access and could not be verified by anyone on this project.)

**Authentic — vendor definition: low scores are "prepared/pre-written speeches and socially
cautious text"; the vendor now frames it as "the degree to which a person is
self-monitoring", and states it "has less to do with 'deception' in a traditional sense".**

| rank (lowest = most "scripted") | register | Authentic |
|---|---|---|
| 1 | TAT | 19.18 |
| 2 | NYT | 28.90 |
| 3 | Speeches | 29.97 |
| 4 | Novels | 32.02 |
| … | … | … |
| 15 | SOC | 87.66 |

Brand copy is *by definition* prepared, pre-written, socially cautious, legally reviewed
text. It will land at the bottom of this scale. **A low Authentic score on brand copy is a
restatement of the input condition, not a finding.** It carries zero information about the
brand because it could not have come out any other way.

Note the brief's framing needs one correction: the brief says Authentic and Clout are
"literally deception- and status-detection instruments." For Authentic that is now
historically true but currently disavowed by the vendor — I fetched liwc.app/help/liwc and
it says the interpretation is "more a reflection of the degree to which a person is
self-monitoring" and "has less to do with 'deception' in a traditional sense." The vendor
has already walked this back. Attacking it as a deception detector is attacking a claim its
own maker no longer makes; the sharper attack is the tautology above.

### Can careful design neutralise it?

**No. This one is fatal, and it is fatal for a reason no design can route around.**

Authentic on brand copy is uninformative *by construction*: the variable is defined so that
the property all brand copy shares (being prepared) is the property it detects. Ratio of
signal to definition is zero. There is no normalisation, no baseline, no register-matching
that rescues a variable whose output is determined by the inclusion criterion.

Clout is not tautological but is misnamed to the point of being actively misleading: on the
vendor's own norms it ranks fiction above Congress. Since the formula is undisclosed
(verified in `01-liwc22-internals.md`: manual states "The summary variables are the only
non-transparent dimensions in the LIWC-22 output", zero hits for 'weight' or 'z-score' in
48 pages) it cannot even be decomposed to see which part is salvageable.

**Design action: Authentic and Clout must not appear in the product at all — not renamed,
not caveated, not behind a disclosure. Drop them.** A caveat next to a number labelled
"Authenticity: 22 / 100" will be screenshotted without the caveat and put in a deck.

---

## 3. Objection: topic confounds dominate style in marketing copy

### Verified, quantitatively, two independent ways

**Route A — Xu et al.'s coefficients.** Already given in §0 Result 2: Personal Concerns is
the single largest branch at 23.1%, and the mechanism is explicitly "sport words →
masculine/rugged" for sporting-goods retailers.

**Route B — my own computation on LIWC's published norms.** If topical categories are
industry markers and function-word categories are style markers, topical categories should
swing far harder across contexts. I computed, over the 15 Test Kitchen registers (excluding
Total), the coefficient of variation of each variable's register means and the max/min fold
range:

| variable class | median CV across registers | median fold range |
|---|---|---|
| function-word / style (19 vars) | **0.26** | **2.8×** |
| topical / content (24 vars) | **0.63** | **11.1×** |

Topical categories are ~2.4× more volatile by CV and ~4× more volatile by range. Worst
offenders: `politic` CV 1.63 (110× range), `health` CV 1.45 (42×), `food` CV 1.38 (42×).

**Route B2 — the decisive test, holding style constant and varying only topic.** NYT and
Speeches are both formal, prepared, professionally-edited, institutionally-authored written
English — near-identical register, different subject matter. If topic and style are
separable, style variables should agree and topical variables should diverge. Computed
Cohen's d and fold-ratio for both classes:

| NYT vs Speeches | median abs Cohen's d | notable |
|---|---|---|
| style / function-word (14 vars) | **0.48** | article 1.1× fold, prep 1.0×, BigWords 1.0×, conj 1.0× |
| topical (20 vars) | 0.16 (d is small — see note) | **leisure 5.7× fold, food 4.3×, tech 2.5×, politic 2.0×** |

Read the *fold* column, not d: the topical categories differ by 2-6× in rate while the
style categories differ by 0-10%. (Cohen's d is small for topical categories only because
their within-register SDs are large relative to their tiny means — which is the noise
problem of §5, not evidence of similarity.) `leisure` is 5.7× higher in the NYT than in
Congress because newspapers have a sports section and Congress does not. That is a
difference in *what is being discussed*, in two corpora matched on *how*.

**Structural corroboration.** I classified all 112 published percentage/structural
variables into LIWC-22's branches: **52 of 112 (46%) sit in purely referential-topic
branches** (Drives, Social, Culture, Lifestyle, Physical, States, Motives, Perception).
Nearly half the instrument is a topic detector by design. And the `Cognition` and `Affect`
branches (20 more) are mixed.

**Bonus finding on `allure`, the one advertising-derived category.** The manual, p.21
(extracted lines 962-964) verbatim: **"Allure is a dimension derived from the world of
advertising (Kannan & Tyagi, 2013) made up of words commonly used in successful ads and
persuasive communications."** Table 2 (line 550) gives its exemplars: **`have, like, out,
know`** — 105 entries, alpha 0.68, KR-20 0.98. Those four exemplars are high-frequency
function/light-verb words. My register analysis confirms this is not measuring
persuasiveness: `allure` has eta² = 0.550 (12th-most register-determined variable of 117)
and CV 0.31 — it behaves like a *style* variable, not a persuasion variable. It is highest
in **Conversations (11.59)** and lowest in **NYT (2.91)**. Casual speech is not more
persuasive than the New York Times; `allure` is picking up informality. The single
advertising-derived category in LIWC-22 does not measure advertising.

### Can careful design neutralise it?

**Yes — this one is genuinely neutralisable, and it is the objection with the cleanest fix.**

Three mechanisms, in order of strength:

1. **Restrict to function-word and punctuation categories.** Topical confounding is
   confined to the 52+ referential categories. Function words are, in the strong sense,
   topic-independent: this is the entire foundation of forensic stylometry and of LSM. My
   own numbers above show style categories moving 0-10% between two topically-different
   matched registers where topical categories move 2-6×. **Suppressing the topical branches
   removes the confound rather than adjusting for it.** That is a much stronger fix than
   any statistical control.
2. **Compare only within product category.** A skincare brand versus other skincare brands
   holds the topic roughly constant by construction. Note this only works for *relative*
   claims and it does not rescue absolute topical scores.
3. **Compare within channel.** Register (eta² up to 0.64 on the norms) is a separate and
   larger confound than topic, and stratifying by channel is mandatory anyway.

The cost is honest and should be stated in the design doc: fixes (1) removes roughly half
the instrument, including everything that sounds interesting to a brand strategist
(`moral`, `prosocial`, `reward`, `affiliation`, `power`). What survives is formality,
address-stance, expressiveness — which is exactly what Xu et al. found actually predicted
Competence and Sophistication, and exactly what PC1 of the norms is. **The narrow product
is the defensible product.**

---

## 4. Objection: LIWC and brand-voice frameworks are incommensurable constructs

### Verified

This is the objection the brief did not make explicitly but which I think is the real
killer for "mapped onto brand voice dimensions". There is no published crosswalk. Every
route I checked comes up empty:

- **The manual's LSM module description** (p.4, extracted lines 167-174) is the only
  vendor-supported text-to-text similarity operation, and it is described as measuring
  "how similarly two people talk with each other in dyads or larger groups, whether they
  write in similar styles". It cites Ireland & Pennebaker (2010). It is a *similarity*
  metric, not a *dimension* metric — it cannot tell you a brand is "warm", only that two
  texts' function-word profiles are close.
- OpenAlex search `brand personality text analysis advertising language LIWC` → 321 hits,
  none is a validated LIWC→brand-voice-dimension mapping. The nearest is Xu et al. above,
  which maps LIWC → *perceived personality traits* by fitted regression, not by
  construct-to-construct mapping — and its own strongest predictors are topical.
- OpenAlex search `effect of editing on authorship attribution stylometric signal
  copyeditor` → **count 0**. There is no literature I could find on what committee editing
  does to a stylometric signal. This is a genuine gap, and it is the gap the tool sits in.
- OpenAlex search `organizational identity linguistic style consistency corporate
  communication computational` → 10 hits, none on-point.

There is one supporting primary result worth recording *for* the claim, on a single
dimension: Cruz, Leonhardt & Pezzuti (2017), "Second Person Pronouns Enhance Consumer
Involvement and Brand Attitude", *Journal of Interactive Marketing*, DOI
10.1016/j.intmar.2017.05.001. Abstract retrieved verbatim via OpenAlex: **"The presence
(vs. absence) of second person pronouns in online brand messaging enhances involvement and
brand attitude for consumers that are lower, but not higher, in collectivism"**, supported
by "A field study involving actual brand posts on Facebook and two subsequent experiments".
That is a real, experimentally-supported, brand-specific link from one countable LIWC
category (`you`) to a receiver-side outcome — and note it is a *reception* claim, not a
personality-inference claim. I did not obtain the full text; effect sizes are UNVERIFIED
(the Uchile repository record showed no OA PDF).

### Can careful design neutralise it?

**No, not by design — only by doing the missing validation work.** A construct mapping is
an empirical claim. It cannot be established by careful engineering; it requires a study
this project has not run: build a register-matched marketing corpus, collect human
ratings of the *same* copy on the target dimensions, and report the correlation. Until
then, every arrow from a LIWC category to a named brand-voice dimension is an assertion.

**What can be done without that study** is to reframe the output as description rather
than dimension: report the measurement, and let the human map it. "This copy addresses the
reader directly at 3.2× the rate of your category peers" requires no construct mapping.
"This brand scores 71 on Warmth" requires one that does not exist.

---

## 5. Objection: category percentages in short copy are dominated by sampling noise

### Verified independently, and worse than the brief implies

I recomputed from scratch rather than trusting `00c-minimum-corpus-arithmetic.md`. Using
each category's rate `p` from the norm workbook's `Total` column and the binomial
SE = 100·√(p(1−p)/N):

**At N = 25 words (a headline, a CTA, a tweet):** the value lattice is 4.00 percentage
points — a category cannot take any value between 0 and 4.00.

| category | p (Total) | E[hits] in 25 words | P(zero hits) | SE (pp) | relative SE |
|---|---|---|---|---|---|
| `conflict` | 0.23% | 0.06 | **94.4%** | 0.96 | 417% |
| `moral` | 0.26% | 0.07 | **93.7%** | 1.02 | 392% |
| `curiosity` | 0.36% | 0.09 | 91.4% | 1.20 | 333% |
| `polite` | 0.47% | 0.12 | 88.9% | 1.37 | 291% |
| `certitude` | 0.62% | 0.15 | 85.6% | 1.57 | 253% |
| `we` | 0.87% | 0.22 | 80.4% | 1.86 | 213% |
| `you` | 1.67% | 0.42 | 65.6% | 2.56 | 153% |
| `insight` | 2.31% | 0.58 | 55.8% | 3.00 | 130% |
| `allure` | 6.86% | 1.72 | 16.9% | 5.06 | 74% |

At 25 words the modal reading for nine of these ten categories is **zero**, and the
standard error exceeds the value itself for all ten. At N=100 the picture improves but
`moral` still reads zero 77% of the time and its relative SE is 196%.

This is *before* the burstiness correction. `08-stats-and-scoring.md` reports that observed
between-text SDs in the official norms exceed binomial SDs by 1.0×-10.4× (variance
inflation 4×-100×), implying a design effect of ~2-4× on top. I did not re-derive that
number but it is directionally certain: word occurrences are clustered, not independent.

### Can careful design neutralise it?

**Yes, and it is the easiest of the five to fix — but the fix rules out the product most
people want.**

Two exact mechanisms:

1. **Per-variable minimum-N gate, enforced in the type system.** Each category has an N
   below which it returns an insufficient-data marker rather than a number. This is not a
   caveat; it is making the invalid state unrepresentable. Already the right
   recommendation in `00c`; I confirm the arithmetic.
2. **Pool to the corpus, never score the document.** A brand's whole corpus can reach
   10⁴-10⁵ words. Individual assets cannot.

The cost, stated plainly: **"analyse this tagline's brand voice" is not answerable and the
tool must refuse it.** Refusing is the correct behaviour and it will be commercially
unpopular. Every competitor will return a number.

---

## 6. Cross-checks I ran on the research phase's own claims

Adversarial duty includes attacking the notes I was handed.

| Research-phase claim | My finding |
|---|---|
| "No study links measured linguistic style to measured brand personality" (`07`, medium confidence) | **REFUTED.** Xu et al. 2016 ICWSM does exactly this, n=219 brands, 10,950 survey responses. The note's own hedge ("recorded as NOT FOUND rather than as absence") was correct and honest, but the fact is now found. |
| "Aaker uses a FIVE-point Likert, not seven" (`07`, high) | **UPHELD for Aaker (1997).** But note Xu et al. used a 7-point adaptation. Both are true of their own source; the note's warning against the secondary web page still stands. |
| Authentic on brand copy is a tautology (`02`, high) | **UPHELD and strengthened.** Confirmed the vendor's current framing by fetching liwc.app/help/liwc directly. Added the full 15-register ranking from the workbook. |
| Clout ordering is "counterintuitive and disqualifying" (`02`, gotcha) | **UPHELD and strengthened well past "counterintuitive".** The note cites Conversations (61.01) > NYT (53.90) from Table 3. The full workbook is far worse: Movies 77.73 and TAT 77.38 both beat Congressional Speeches 55.10. |
| `allure` is "the highest-prior LIWC category for brand copy" (`03`, gotcha) | **CHALLENGED.** My register analysis shows `allure` behaves as an informality marker (highest in Conversations 11.59, lowest in NYT 2.91; eta² 0.550). Its exemplars are `have, like, out, know`. Treat it as a style variable that happens to have an advertising-flavoured provenance story, not as a persuasion measure. |
| Table 3 vs workbook disagree on Conversations Clout (38.41 vs 61.01) (`01`, gotcha) | **CONFIRMED unresolved.** I reproduced both numbers (workbook 38.41, Table 3 line 655 = 61.01). Also reproduced the WPS discrepancy: workbook 21.51 vs Table 3 5.77. **This is load-bearing for my §2 argument, and I flag it: my Clout ranking uses the workbook.** The qualitative point survives either way, because Movies (77.73) and TAT (77.38) are absent from Table 3 entirely and are not in dispute. |

---

## 7. The line: what the tool may and may not claim

### MAY claim — defensible stylometric description

1. **Raw rates with intervals.** "Second-person pronouns occur at 3.1% ± 0.4 of words in
   this corpus." Property of a text; no author, no psyche, no construct.
2. **Register-relative position on a NAMED reference.** "More formal than New York Times
   articles on the Categorical-Dynamic Index" — where the reference corpus is named in the
   sentence, because the reference choice moves the answer by a median 2.82 z (`08`).
3. **Within-brand, within-channel change over time.** Drift only needs the metric to be
   *reliable*, not *valid*. This is the most defensible claim class in the product.
4. **Within-category, within-channel relative comparison on function-word and punctuation
   variables only.** "Addresses the reader directly 3.2× more often than the median brand
   in your category."
5. **Function-word style distance to an approved corpus (LSM-style), labelled as such.**
   With the note from `02`/`07` that Ireland & Pennebaker found judges' similarity ratings
   tracked content, not function-word matching — so this must never be labelled "how
   similar this reads".
6. **Rule compliance on countable, brand-declared rules.** Contractions, sentence length,
   exclamation rate, reading level. No construct inference at all; the brand supplies the
   rule.
7. **The formality axis, named as formality.** Best-supported single dimension: PC1 of
   LIWC's own norms (28.5% variance), converges with Xu et al.'s prepositions-up /
   pronouns-down → Competence & Sophistication finding, and with the NN/g
   formal-vs-casual dimension. Anchor the product here.

### MAY NOT claim — unsupported psychological inference about a brand

1. **Any trait predicated of the brand as an agent.** "This brand is warm / confident /
   sincere / authentic." No psyche; no validated instrument; Aaker's construct is
   perceiver-side by construction.
2. **Anything derived from `Authentic`.** Tautological on prepared copy. Drop the variable
   entirely, do not rename it.
3. **Anything derived from `Clout`.** Ranks fictional movie dialogue above the U.S.
   Congress on "status, confidence, leadership" in the vendor's own norms; formula
   undisclosed and unverifiable.
4. **Honesty, trustworthiness, transparency, or deception.** Newman et al. 2003 is 61%/67%
   accurate two-class (per `02`), the vendor has disavowed the deception reading, and
   `honest` was the second-worst-predicted trait (R² = 0.18) in the one study that tried.
5. **Any absolute score on a topical category presented as a voice property.** `moral`,
   `prosocial`, `reward`, `affiliation`, `power`, `health`, `food`, `leisure` are industry
   markers. 46% of the instrument is in this class.
6. **Cross-channel comparison of anything.** Register eta² reaches 0.64 on the norms;
   Analytic spans 9.46 (Conversations) to 87.62 (NYT).
7. **Any per-document score for a document below the per-variable minimum N.** At 25 words
   the modal reading of most interesting categories is literally zero.
8. **A single composite "Brand Voice Score."** Hidden weights over six non-equivalent
   framings (per `07`).
9. **Any claim that a LIWC category *is* a brand-voice dimension.** No published crosswalk
   exists. Mapping is a hypothesis this project has not tested.
10. **"Emotional resonance" / "virality" from `Tone` or `tone_pos`.** Berger & Milkman's
    driver is arousal; LIWC-22 has no arousal dimension (per `07`). Plus LIWC has no
    negation scope, so "no hidden fees" scores positive.

---

## 8. Sources actually opened this session

| # | Source | How | What it gave |
|---|---|---|---|
| 1 | Xu et al. 2016 ICWSM, *Predicting Perceived Brand Personality with Social Media* | OpenAlex → PDF download → `pdftotext -layout` + visual read of pages 5-8 | The missing study. Official Announcement R²≈0.10 and significantly weakest (p<0.01); Figure 3 weights 40.9/38.0/21.1%; Figure 4 Personal Concerns 23.1%; sport→masculine β=0.38; prepositions→Competence β=0.16; per-trait R² 0.18-0.67, avg 0.42; `honest` R²=0.18 |
| 2 | `research/liwc22_norms.csv` (official vendor workbook, 117 vars × 16 cols, sheet dated 2022-12-14) | own Python computations | Full Clout/Authentic 15-register rankings; style-vs-content CV 0.26 vs 0.63 and fold 2.8× vs 11.1×; NYT-vs-Speeches matched-register test; register eta² per variable; binomial SE tables |
| 3 | `extracted/LIWC-22Manual-DevelopmentandPsychometrics.txt` | direct read of lines 160-185, 325-365, 545-560, 580-650, 955-970, 1600-1650 | "writings from a single person" (p.8); "everyday people in everyday life"; base-rate/context passage p.14; `allure` derivation + exemplars `have, like, out, know`; LSM module description; validity ceiling .05-.40 avg ~.15-.20; Table 3 Conversations Clout 61.01 / WPS 5.77 |
| 4 | https://www.liwc.app/help/liwc | WebFetch | Clout = "relative social status, confidence, or leadership"; Authentic "has less to do with 'deception'... more a reflection of the degree to which a person is self-monitoring", low = "prepared/pre-written speeches"; "the algorithms are proprietary"; summary vars withheld on very short texts |
| 5 | Cruz, Leonhardt & Pezzuti 2017, *J. Interactive Marketing*, DOI 10.1016/j.intmar.2017.05.001 | OpenAlex abstract, verbatim | The one brand-specific experimental link from a LIWC-countable feature (`you`) to a receiver outcome; collectivism moderates. Effect sizes UNVERIFIED |
| 6 | OpenAlex API, 6 distinct searches | curl | `effect of editing on authorship attribution` = **count 0**; no LIWC-on-marketing-copy validation found; no corporate-voice-consistency stylometry found |
| 7 | Local research notes `00`, `00c`, `00d`, `01`-`08` | direct read | Cross-checked and challenged (see §6) |

### What I could not verify

- **Xu et al.'s exact Figure 1/2/4 values.** Read visually from bar charts; the paper gives
  no numeric table for them. Only the ~0.10 / ~0.25 / ~0.25 magnitudes and the significance
  tests are safe to cite, plus the Figure 3 percentages which are printed as text.
- **Whether Xu et al.'s "Official Announcement is weakest" result generalises beyond
  Twitter.** Their brand-authored channel was 680,056 tweets averaging 14.0 words. A tool
  reading long-form website copy might do better. Nobody has tested it. This is the single
  most important open question for the tool's premise and I am not going to paper over it.
- **The Clout formula.** Nobody on this project has seen it; Kacewicz et al. 2014 is
  closed-access (confirmed in `01` and `06`). My §2 argument rests on the vendor's own
  norms, not on the formula.
- **Whether the workbook or Table 3 is correct on Conversations Clout** (38.41 vs 61.01).
  Unresolved. Flagged as material to §2, though the Movies/TAT result carries the argument
  independently.
- **Effect sizes in Cruz et al. 2017.** Abstract only.
- **Any register-matched marketing-copy norm.** Does not exist publicly; must be built.
- **WebSearch was unavailable** (ToolSearch returned no match for it; only WebFetch loaded).
  Discovery ran through OpenAlex/Crossref APIs and direct URL fetches. My "I found no such
  study" statements are statements about that search path, not proofs of absence — as the
  Xu et al. find demonstrates, since a prior agent's identical conclusion was wrong.
