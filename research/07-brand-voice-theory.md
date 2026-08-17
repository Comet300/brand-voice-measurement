# 07 — Brand Voice: The Target Construct

**Purpose.** Establish what "brand voice" formally IS, and what has actually been *shown*
about measuring it from text — so that LIWC-22 / spaCy numbers have something to be valid
*about*. Without this section, the tool measures psycholinguistic variance and calls it
"brand voice" by assertion.

**Reading conventions used throughout this file**
- `[SOURCE SAYS]` — direct claim from a source I opened, quoted or closely paraphrased.
- `[INFERENCE]` — my reasoning on top of sources. Not in any source.
- `UNKNOWN` — I looked and the value is not stated in a source I could open.
- `COULD NOT VERIFY` — I tried to open a source and was blocked (paywall / Cloudflare /
  403 / CAPTCHA). Named explicitly so nobody mistakes absence for evidence.

**Headline conclusion up front.** There is no published, validated instrument that measures
"brand voice" from text. What exists is three disconnected bodies of work:
1. practitioner **tone-of-voice frameworks** (dimensional, face-valid, essentially
   unvalidated as measurement instruments — they are *design* tools, not *measures*);
2. academic **brand personality** scales (well validated, but measured by asking *humans*
   to rate brands on adjectives — *never* by counting words in the brand's own copy);
3. **computational linguistics in marketing**, which has validated links from *specific*
   linguistic features to *specific outcomes* (persuasion, satisfaction, virality) but has
   almost never targeted "voice consistency" or "on-brandness" as the construct.

The gap between (2) and (3) is the single most important fact in this document. Aaker's
dimensions are *perceiver-side* constructs (what consumers think about a brand); LIWC
features are *producer-side* (what the brand's text contains). No source I opened
establishes a validated mapping between them. Anything the tool claims across that gap is
`[INFERENCE]` until we validate it ourselves.

---

## 1. BRAND VOICE / TONE-OF-VOICE FRAMEWORKS IN PRACTICE

### 1.1 Nielsen Norman Group — the four tone-of-voice dimensions

**Source:** Kate Moran, "The Four Dimensions of Tone of Voice", Nielsen Norman Group.
URL: https://www.nngroup.com/articles/tone-of-voice-dimensions/
Published **17 July 2016**; page states "last reviewed Aug. 16, 2023".

`[SOURCE SAYS]` The four dimensions, as the article's own section headings state them:

| # | Dimension (verbatim heading) | Notes given in the article |
|---|---|---|
| 1 | **Formal vs. casual** | Asks whether writing is formal, informal, or casual. Explicit caveat: "casual and conversational are not necessarily synonymous, but they do often appear together." |
| 2 | **Serious vs. funny** | Whether humor is attempted, or the topic handled seriously. Critically: the research measured only the *attempt* at humor, not whether jokes succeeded. |
| 3 | **Respectful vs. irreverent** | Most irreverence targets the *subject matter* to differentiate the brand, and is "not usually intentionally irreverent or offensive to the reader." |
| 4 | **Matter-of-fact vs. enthusiastic** | Whether the writer/organization seems excited about the product/service/information, or reads as dry. |

The article's summary framing names them as "humor, formality, respectfulness, and
enthusiasm."

`[SOURCE SAYS]` **Each dimension is a spectrum**, and a product's tone can be plotted as
"a point in the four-dimensional space described by these dimensions." This is the closest
thing in the practitioner literature to an explicit vector-space model of voice — worth
noting, because it licenses the centroid/distance framings in §5 without us inventing them.

`[SOURCE SAYS]` **Derivation of the dimensions** (this matters for how much weight they
can bear):
- Started from a long list of **literary tone words**, "many sourced from undergraduate
  English course sites."
- Cut those unrealistic for websites → **37 website-specific tone words**.
- Iteratively refined by: clustering synonyms (e.g. "upbeat" and "cheerful"); dropping
  words lacking obvious antonyms (e.g. "nostalgic"); dropping overly narrow words
  (e.g. "romantic").
- Result: 4 dimensions.

`[SOURCE SAYS]` **Validation of the *effects*** (not of the dimensions themselves):
- Paired samples for fictional sites across four industries (two per industry), identical
  except for tone.
- Survey of **50 U.S. respondents** rating friendliness and formality on **5-point Likert
  scales**.
- Within-pair differences were "statistically significant at *p* < 0.05," but the gaps were
  small — "around 0.5–1 point on a 5-point scale."
- Plus qualitative usability testing.

`[SOURCE SAYS]` **No count of real-world sites analysed is given** in the article.

**Critical read `[INFERENCE]`:** the NN/g four dimensions are a *taxonomy produced by
lexical clustering of English tone adjectives*, then shown to have *detectable perceptual
effects* in a n=50 survey on synthetic stimuli. That is a legitimate design framework. It
is **not** a validated measurement instrument, there is **no** published scoring
procedure, and there is **no** published mapping from text features to positions on the
four axes. If the tool reports "formality = 62", the number's provenance is ours, not
NN/g's. Say so in the UI.

### 1.2 Mailchimp — Voice and Tone

**Source:** https://styleguide.mailchimp.com/voice-and-tone/

`[SOURCE SAYS]` Voice/tone distinction: "You have the same voice all the time, but your
tone changes." Mailchimp's voice "doesn't change much from day to day"; its tone "changes
all the time," and shifts based on the emotional state of the person addressed.

`[SOURCE SAYS]` Four stated voice attributes, as headings:
1. **"We are plainspoken."** — they "value clarity above all" and avoid "distractions like
   fluffy metaphors and cheap plays to emotion."
2. **"We are genuine."** — speaking to customers "in a familiar, warm, and accessible way."
3. **"We are translators."** — the job is to "demystify B2B-speak and actually educate."
4. **"Our humor is dry."** — "straight-faced, subtle, and a touch eccentric."

`[SOURCE SAYS]` Contrast pairs (the *most* directly operationalisable material in any guide
I opened, because contrasts imply a scale):
- "We prefer the subtle over the noisy, the wry over the farcical."
- "We're weird but not inappropriate, smart but not snobbish."
- "We prefer winking to shouting."
- Educate "without patronizing or confusing them"; "We're never condescending or exclusive."
- Being clear outweighs being "entertaining".
- Style tips: **active over passive voice**, **plain English over slang and jargon**,
  **positive over negative phrasing**.

`[SOURCE SAYS]` Tone-varying contexts listed: dinner with close friends vs. meeting with
your boss; addressing someone "who's scared or upset" vs. "someone who's laughing"; reader
state-of-mind cues (relief at finishing a campaign; confusion while "seeking our help on
Twitter"). Humor is optional and situational — if uncertain, "keep a straight face."

Adjectives used across the page: plainspoken, genuine, conversational, offbeat, subtle,
wry, dry, straight-faced, eccentric, weird, smart, familiar, warm, accessible; brand as
business partner is "experienced and compassionate"; tone is "usually informal."

`[SOURCE SAYS]` Odd but real constraint: the Freddie mascot is non-verbal — "he does not
talk. Don't write in his voice."

**Note `[INFERENCE]`:** three of Mailchimp's style tips (active voice, plain English,
positive phrasing) are *directly measurable* — passive-voice ratio via spaCy dependency
parse, word length / syllable proxies, LIWC `tone_pos` vs `tone_neg` and `negate`. This is
the rare case where a practitioner guide states a rule that maps onto a computable feature
without extrapolation.

### 1.3 Atlassian Design System — Voice and tone

**Source:** https://atlassian.design/foundations/content/voice-tone
(Note: `https://atlassian.design/content/language` and `.../content/writing-style/voice-and-tone`
both **404** — the live path is `foundations/content/voice-tone`.)

`[SOURCE SAYS]` Voice is "Atlassian's personality"; tone "is how we express Atlassian's
voice" and "should change depending on the situation the user is in."

`[SOURCE SAYS]` **Three voice attributes (personality traits):**
1. **"Bold"** — "motivating teams with the right amount of support at the right time to do
   their best work."
2. **"Optimistic"** — "understanding where in the journey someone is and highlighting the
   key points that will help them along the way."
3. **"Practical, with a wink"** — practical means "getting to the point and being direct
   and concise."

`[SOURCE SAYS]` **Six named voice-and-tone principles:**

| Principle | Summary line |
|---|---|
| "Inform to build trust" | "Be open and clear about the experience." |
| "Empower to inspire action" | "Educate where people need it most." |
| "Encourage people along the path" | "Inspire by providing support in the right place." |
| "Motivate by showing possibilities" | "Provide incentive and enthusiasm for continued growth." |
| "Satisfy by meeting expectations" | "Give people what they need." |
| "Delight with unexpectedly pleasing experiences" | Delight only "once you've built trust." |

`[SOURCE SAYS]` **Atlassian operationalises tone as dialling each trait up/down against
the reader's emotional state** — this is the most explicitly *dimensional* practitioner
model I found besides NN/g:
- **Bold** — more when the reader feels "confident, interested, trust, anticipation"
  (power users, admins, daily users); less when "apprehension, confusion, annoyance, fear,
  anger" (new/trial users, new concepts).
- **Optimistic** — more when "ambitious, inspired, curious, admiration"; less when
  "anticipation, unsupported, confused, uncertain."
- **Practical / wink** — more *practical* when "overwhelmed, unsure, hesitant, stressed"
  (deadlines, blocking errors); add the *wink* when "successful, joy, proud, relief"
  (success messages, social interactions).

`[SOURCE SAYS]` Do/don't pairs include: tell people "only what they need to know in the
moment and nothing more"; be "more prescriptive" when someone is new or confused; focus
"more on the solution than on the problem"; treat delight as "little flourishes" and don't
use "humor or being cheeky"; "Once may amuse, but a dozen times may annoy"; ask whether a
wink "will be understood or appreciated by our global audience"; "use the same vocabulary
across all messaging"; and, notably, "Simply tell people what they need to know and get out
of the way."

`[SOURCE SAYS]` The page notes Atlassian staff are pointed to **separate internal brand
voice guidance for marketing** — i.e. the public design-system guidance is product-UI voice,
not the marketing brand voice. `[INFERENCE]` This is a general hazard: design-system voice
pages and brand/marketing voice guidelines are often different documents with different
attributes. A tool that scrapes a design system and calls the result "the brand voice" is
mis-scoping.

### 1.4 Shopify Polaris — Voice and tone

**Source:** https://polaris-react.shopify.com/content/voice-and-tone
(the older `polaris.shopify.com/content/voice-and-tone` **301s** to `polaris-react.`)

`[SOURCE SAYS]` **Polaris explicitly de-prioritises voice-and-tone as a framework**:
writers should not "worry too much about voice and tone, just focus on sounding human."
There is no formal dimensional model on the page.

`[SOURCE SAYS]` Attributes/qualities named: "sounding human", "plain language", "Be
direct", "lean", "shortest, clearest", "intuitive" labelling, "digestible steps",
"actionable instructions". Content limited to what is "necessary for clarity"; repetition
eliminated; readability target a **"7th grade reading level"**, described as "easiest for
merchants to digest". Jargon conditionally permitted — "okay, as long as it's what actual
merchants say."

`[SOURCE SAYS]` Do/don't pairs (verbatim):
1. Contractions: "don't" not "do not"
2. Directness: "add apps" not "you can add apps"
3. Icons over words: "+" not "+ Add"
Punctuation default: "Skip the punctuation", with "(exceptions: questions or text with 2+
sentences)". Balance warning: too much content makes a tool "feel cheap", too little "leads
to confusion and frustration."

Self-check heuristics offered instead of tone rules: could a word be an icon; treat content
"like Jenga" and remove what you can; read copy aloud to check if "it sound like something
a human would say"; if the single most important merchant action isn't clear, "start over."

**Note `[INFERENCE]`:** Polaris is a useful counter-example. A real, large, mature design
system deliberately declines to publish tone dimensions. Any tool premised on "every brand
has 3–5 voice attributes we can score against" will have nothing to score against for
brands like this. The fallback must be *derived-from-corpus*, not *guideline-driven*.

Polaris does give two *hard, computable* rules: contraction usage, and a Grade-7
readability target. Those are directly checkable.

### 1.5 IBM Carbon / IBM Design Language — COULD NOT VERIFY

- `https://carbondesignsystem.com/guidelines/content/general/` → **404**
- `https://carbondesignsystem.com/guidelines/content/overview/` → fetched but the extractor
  returned only a truncation notice; no content retrieved.

**COULD NOT VERIFY** IBM's named voice attributes or tone words from a primary source in
this session. I am deliberately not reporting IBM's voice attributes from memory. If IBM's
guide is needed, retry against the Carbon repo (Carbon is open source) or the IBM Design
Language site directly.

### 1.6 Salesforce Lightning Design System — COULD NOT VERIFY

- `https://www.lightningdesignsystem.com/guidelines/voice-and-tone/` returned only the
  title "Lightning Design System 2" — the body did not render for the fetcher (JS-driven
  SPA, `[INFERENCE]`).

**COULD NOT VERIFY** Salesforce's voice attributes from primary source in this session.

### 1.7 Adobe Spectrum — COULD NOT VERIFY

- `https://spectrum.adobe.com/page/voice-and-tone/` returned only the page title
  "Voice and tone - Spectrum"; no body text (JS-rendered, `[INFERENCE]`).
- Search for Spectrum voice/tone surfaced only *design* principles, third-party summaries
  (principles.design lists "Rational", "Human", "Focused" as Spectrum **design**
  principles — **not** voice attributes; do not conflate them).

**COULD NOT VERIFY** Adobe Spectrum's voice-and-tone attributes. Note this is Valentin's
own employer's design system, so it may be obtainable internally — worth doing before the
tool ships, since Adobe is the most likely first user.

### 1.8 Intuit — COULD NOT VERIFY

Search attempts for Intuit's content-design voice guidance were blocked (DuckDuckGo
CAPTCHA; Bing returned unrelated Gmail help pages; Mojeek 403). **COULD NOT VERIFY**
Intuit's named voice attributes.

### 1.9 Recurring attribute vocabulary across the guides I DID open

Across NN/g, Mailchimp, Atlassian, Polaris (4 primary sources verified), the recurring
attribute vocabulary clusters as follows. `[INFERENCE]` — the clustering is mine; the
words are from the sources.

| Cluster | Attribute words actually used | Which sources |
|---|---|---|
| **Clarity / plainness** | plainspoken, plain language, clear, clarity, shortest/clearest, lean, digestible, demystify, no jargon | Mailchimp, Polaris, Atlassian ("direct and concise") |
| **Warmth / humanity** | genuine, familiar, warm, accessible, compassionate, "sounding human", friendly, welcoming | Mailchimp, Polaris, Atlassian |
| **Formality** | formal, informal, casual, conversational, contractions | NN/g (axis), Mailchimp ("usually informal"), Polaris (contractions) |
| **Humor** | funny, dry, wry, subtle, straight-faced, eccentric, offbeat, "with a wink", cheeky | NN/g (axis), Mailchimp, Atlassian |
| **Enthusiasm / energy** | enthusiastic, matter-of-fact, upbeat, optimistic, bold, motivating, inspire, delight | NN/g (axis), Atlassian |
| **Respect / deference** | respectful, irreverent, never condescending, not patronizing, not snobbish, not exclusive | NN/g (axis), Mailchimp |
| **Directness / brevity** | direct, concise, "get out of the way", actionable, "only what they need to know" | Polaris, Atlassian, Mailchimp |
| **Authority / expertise** | knowledgeable, "like an expert", smart, translators/educators | Atlassian, Mailchimp |
| **Consistency (meta)** | "use the same vocabulary across all messaging", one consistent voice | Atlassian (+ Acrolinx marketing, §4) |

`[INFERENCE]` The convergent set is roughly: **formality, warmth, clarity/plainness,
humor, enthusiasm, directness/concision, authority, respectfulness**. Note that **three of
these eight (formality, humor, enthusiasm, respectfulness → four) are exactly the NN/g
axes**, which is unsurprising given NN/g derived theirs by clustering the same adjective
pool. The additions the guides contribute beyond NN/g are **clarity/plainness**,
**warmth**, **directness/concision**, and **authority**.

`[INFERENCE, important]` "Clarity", "directness" and "concision" are *quality* attributes
more than *identity* attributes — nearly every guide wants them, so they **do not
differentiate brands**. A tool that reports high scores on clarity/concision is measuring
adherence to generic good writing, not brand voice. Differentiation lives mostly in
formality, humor, enthusiasm, warmth, and authority. This distinction should shape which
metrics are framed as "voice" vs "quality."

---

## 2. BRAND PERSONALITY — ACADEMIC LITERATURE

### 2.1 Aaker (1997) — the primary source, read in full

**Citation.** Jennifer L. Aaker (1997), "Dimensions of Brand Personality," *Journal of
Marketing Research*, Vol. XXXIV (August 1997), **347–356**. DOI `10.2307/3151897`
(Crossref also records the SAGE DOI form `10.1177/002224379703400304` and an SSRN preprint
`10.2139/ssrn.945432`; the scale itself is catalogued as PsycTESTS `10.1037/t51177-000`).
Read from the scanned full text at
https://gsb-courses.stanford.edu/building-innovative-brands/wp-content/uploads/sites/25/2022/04/dimensions_of_brand_personality.pdf
(10 pages, image-only PDF — no text layer; read visually page by page.)

`[SOURCE SAYS]` **Definition** (p. 347): brand personality is defined formally as *"the set
of human characteristics associated with a brand."* Contrasted with "product-related
attributes," which "tend to serve a utilitarian function for consumers," whereas brand
personality "tends to serve a symbolic or self-expressive function (Keller 1993)."

`[SOURCE SAYS]` **The five dimensions** (Table 2, p. 351), with variance explained,
eigenvalues, and the highest item-to-total traits:

| # | Dimension | Variance explained | Eigenvalue | Traits with highest item-to-total correlations |
|---|---|---|---|---|
| 1 | **Sincerity** | 26.5% | 31.4 | Domestic, honest, genuine, cheerful |
| 2 | **Excitement** | 25.1% | 27.9 | Daring, spirited, imaginative, up-to-date |
| 3 | **Competence** | 17.5% | 14.2 | Reliable, responsible, dependable, efficient |
| 4 | **Sophistication** | 11.9% | 9.2 | Glamorous, pretentious, charming, romantic |
| 5 | **Ruggedness** | 8.8% | 6.7 | Tough, strong, outdoorsy, rugged |

`[SOURCE SAYS]` **The 15 facets** (Figure 1, p. 352): Sincerity and Excitement each have
**four** facets, Competence has **three**, Sophistication and Ruggedness have **two** each
(4+4+3+2+2 = 15).
- **Sincerity**: Down-to-earth, Honest, Wholesome, Cheerful
- **Excitement**: Daring, Spirited, Imaginative, Up-to-date
- **Competence**: Reliable, Intelligent, Successful
- **Sophistication**: Upper class, Charming
- **Ruggedness**: Outdoorsy, Tough

`[SOURCE SAYS]` **The 42 trait items** (Appendix A, p. 354 — "A BRAND PERSONALITY SCALE
(Means and Standard Deviations)", footnoted "*Based on n = 9,910*"), grouped by facet.
Means/SDs are per-trait on the 5-point scale:

| Factor | Facet | Traits (mean, SD) |
|---|---|---|
| **Sincerity** (M 2.72, SD .99) | Down-to-earth (1a) | down-to-earth (2.92, 1.35); family-oriented (3.07, 1.44); small-town (2.26, 1.31) |
| | Honest (1b) | honest (3.02, 1.35); sincere (2.82, 1.34); real (3.28, 1.33) |
| | Wholesome (1c) | wholesome (2.81, 1.36); original (3.19, 1.36) |
| | Cheerful (1d) | cheerful (2.66, 1.33); sentimental (2.23, 1.26); friendly (2.95, 1.37) |
| **Excitement** (M 2.79, SD 1.05) | Daring (2a) | daring (2.54, 1.36); trendy (2.95, 1.39); exciting (2.79, 1.38) |
| | Spirited (2b) | spirited (2.81, 1.38); cool (2.75, 1.39); young (2.73, 1.40) |
| | Imaginative (2c) | imaginative (2.81, 1.35); unique (2.89, 1.36) |
| | Up-to-date (2d) | up-to-date (3.60, 1.30); independent (2.99, 1.36); contemporary (3.00, 1.32) |
| **Competence** (M 3.17, SD 1.02) | Reliable (3a) | reliable (3.63, 1.28); hard working (3.17, 1.43); secure (3.05, 1.37) |
| | Intelligent (3b) | intelligent (2.96, 1.39); technical (2.54, 1.39); corporate (2.79, 1.45) |
| | Successful (3c) | successful (3.69, 1.32); leader (3.34, 1.39); confident (3.33, 1.36) |
| **Sophistication** (M 2.66, SD 1.02) | Upper class (4a) | upper class (2.85, 1.42); glamorous (2.50, 1.39); good looking (2.97, 1.42) |
| | Charming (4b) | charming (2.43, 1.30); feminine (2.43, 1.43); smooth (2.74, 1.34) |
| **Ruggedness** (M 2.49, SD 1.08) | Outdoorsy (5a) | outdoorsy (2.41, 1.40); masculine (2.45, 1.42); Western (2.05, 1.33) |
| | Tough (5b) | tough (2.88, 1.43); rugged (2.62, 1.43) |

That is 42 traits. Sincerity 11, Excitement 11, Competence 9, Sophistication 6,
Ruggedness 5.

`[SOURCE SAYS]` **How it is measured — the actual instrument** (p. 350):
- **"Using a five-point Likert scale (1 = not at all descriptive, 5 = extremely
  descriptive), subjects were asked to rate the extent to which the 114 personality traits
  describe a specific brand."**
- Footnote 2: "A Likert scale was preferred over a semantic-differential scale because the
  objective of this study was to determine the extent to which a brand can be described by
  certain human characteristics (i.e., brand personality content and strength), rather than
  to determine when brands are associated with negative versus positive brand attributes
  (i.e., brand personality valence)."
- Instruction to subjects: "We would like you to think of each brand as if it were a
  person."
- Primarily **positively valenced** traits were used, "because brands typically are linked
  to positive (versus negative) associations."

**⚠️ CORRECTION OF A WEB SOURCE.** `researchmethods.imem.nl` states respondents "rate each
trait on a **7-point** Likert scale". **This is wrong.** The primary source says
**five-point** (p. 350, quoted above). Do not use that secondary page.
(https://researchmethods.imem.nl/wp/2024/11/20/brand-personality-scale/ — also omits the
facet layer and reports no reliability figures.)

`[SOURCE SAYS]` **Scale construction pipeline** (pp. 349–352):
- 309 candidate traits assembled from three sources (personality scales from psychology
  contributing 204 unique traits; marketer-used scales contributing 133; free-association
  task with n=25 contributing 295 → deduplicated to 309).
- n=25 subjects (70% female, mean age 33), paid $20, rated the 309 traits for
  descriptiveness of brands on a 1–7 scale (1 = not at all descriptive, 7 = extremely
  descriptive). Cutoff of **6 (very descriptive)** → **114 traits** retained.
- 37 brands selected from the **EquiTrend (1992)** study — 131 brands / 39 categories, all
  with salience > 50%, clustered into 9 personality clusters, then grouped into **four
  "Brand Groups" of ten brands each**, with **Levi's jeans included in all four** as an
  anchor. (Table 1, p. 350 lists all four groups.)
- 1,200 questionnaires sent by Federal Express to a national mail panel; **~55% returned
  (n = 631)**; sample matched 1992 US Census on gender, age, household income, ethnicity,
  geography.
- **"O" analysis**: the 114×114 correlation matrix across brands (n=37), with scores
  averaged across subjects (n=631), factor-analysed by **principal components with varimax
  rotation**.
- Five-factor solution retained on five criteria, including: all five eigenvalues > 1; a
  significant Scree-plot dip after the fifth factor; and the five-factor solution
  **"explained a high level of variance in brand personality (92%)."**
- Four traits (urban, proud, healthy, flexible) removed for loading below .40; the rest
  loaded > .60 on one of five factors.
- Facets identified by factor-analysing the items *within* each factor separately (varimax,
  unrestricted number of factors) → 15 facets. Then a Nunnally (1978) clustering procedure
  selected **three traits per facet**, giving 45 traits.

`[SOURCE SAYS]` **Reliability** (p. 352):
- **Test–retest**: subset of n=200 (50 per Brand Group) re-surveyed **two months** later;
  81 returned (**41% return rate**). Average Pearson r across the 45 traits between Time 1
  and Time 2 = **.80** (range **.49 to .90**). Three traits with test–retest below .60 were
  **dropped**, giving the final **42-trait** scale. Per-factor test–retest:
  **Sincerity .75, Excitement .74, Competence .76, Sophistication .75, Ruggedness .77** —
  all above Nunnally's .70 criterion.
- **Cronbach's alpha** on the 42-trait scale: **Sincerity .93, Excitement .95,
  Competence .93, Sophistication .91, Ruggedness .90**. Item-to-total correlations averaged
  **.85**, all exceeding **.55**.

`[SOURCE SAYS]` **Stability across subgroups** (p. 351): separate PCAs for males (n=278),
females (n=353), younger (n=316), older (n=315). Same number, type, and similar weights of
factors. Factor congruence correlations between subsamples averaged **.92 to .95**;
interpreted as "essentially invariant" per the >.90 convention (Everett 1983).

`[SOURCE SAYS]` **Confirmatory study** (p. 353): a second, independent sample —
250 questionnaires, **n = 180 (72% response)**, 20 different brands in 10 categories
(Table 3, p. 353), **42 traits** (vs 114). Generalized Least Squares CFA on a five-factor
model for 42 traits, factors allowed to correlate: **CFI = .98, GFI = .91, AGFI = .86,
RMSR = .07, χ² = 9,216.80 (809 df), p < .01**. With factors restricted to orthogonal:
**CFI = .94, GFI = .86, AGFI = .85, RMSR = .15, χ² = 9,447.11 (819 df), p < .01**.
Footnote 6 concedes "the chi-square is of limited value in this context." Factor congruence
correlations for the exploratory replication ranged **.97 to .99**.

`[SOURCE SAYS]` **Aaker's own stated caveat on the Big Five mapping** (p. 353): three brand
dimensions relate to three Big Five dimensions (Agreeableness↔Sincerity — "both capture the
idea of warmth and acceptance"; Extroversion↔Excitement — "both connote the notions of
sociability, energy, and activity"; Conscientiousness↔Competence — "both encapsulate
responsibility, dependability, and security"), but **Sophistication and Ruggedness "differ
from any of the 'Big Five' of human personality"** — they "tap a dimension that individuals
desire but do not necessarily have."

`[SOURCE SAYS]` **Aaker also names antecedents of brand personality** (p. 348), which is
directly relevant to whether *text* can carry it: personality traits attach to a brand
"in a direct way by the people associated with the brand — such as the brand's user
imagery... the company's employees or CEO; and the brand's product endorsers", and
indirectly "through product-related attributes, product category associations, brand name,
symbol or logo, **advertising style**, price, and distribution channel (Batra, Lehmann, and
Singh 1993)."

**⚠️ THE CENTRAL METHODOLOGICAL POINT `[INFERENCE]`, grounded in the above.** The Aaker BPS
is a **perceiver-side survey instrument**. Every number in it comes from humans rating
brands on adjectives. Nowhere in the paper is brand personality measured from the brand's
own text. "Advertising style" is listed only as one of eight *antecedents*, with no
operationalisation. Therefore: **there is no warrant in Aaker (1997) for computing Sincerity
or Excitement from word counts.** If the tool reports "Excitement = 71", that is our
construct, not Aaker's, and calling it Aaker's dimension without validation would be
misattribution.

### 2.2 Geuens, Weijters & De Wulf (2009) — the main competing scale

**Citation.** Maggie Geuens, Bert Weijters, Kristof De Wulf (2009), "A new measure of brand
personality," *International Journal of Research in Marketing* **26**(2), **97–107**.
DOI `10.1016/j.ijresmar.2008.12.002`. Also a working-paper version (Ghent 08-545,
IDEAS/RePEc `https://ideas.repec.org/p/rug/rugwps/08-545.html`).

`[SOURCE SAYS, from search snippets + repository metadata]` The scale has **12 items** and
**five factors: Activity, Responsibility, Aggressiveness, Simplicity, Emotionality**
(reported in the Academia.edu listing snippet for the paper). Study data: **12,789 Belgian
respondents across 193 brands** (snippet). UGent repository keywords include "5-FACTOR
MODEL", "GENERALIZABILITY", "SCALE DEVELOPMENT", "BIG-5". Repository record:
https://biblio.ugent.be/publication/967308 (hdl `1854/LU-967308`, WoS
`000267569700003`). Full text on the UGent record is marked **"UGent only."**

`[SOURCE SAYS]` OpenAlex holds no abstract for this DOI and no OA copy exists
(`open_access.oa_url = null`; only locations are the DOI and the UGent record).

**COULD NOT VERIFY from full text:** the exact 12 items, the per-factor reliability
figures, the factor→item assignment, or the paper's own critique of Aaker's BPS.
ScienceDirect returned **403**. The commonly-cited critique — that the Aaker BPS mixes
brand-personality with non-personality content and is not brand-specific — I saw only
gestured at via a search snippet referencing a paper on whether brand personality scales
"really measure brand personality"; **I did not open that and am not asserting it.**

`[INFERENCE]` The 12-item / 5-factor structure matters for us for one reason: it is
*smaller* and claims *generalisability across brands, product categories, and countries*.
If we ever want a survey-side criterion to validate text features against, this is the
cheaper instrument to administer (12 items vs 42).

### 2.3 Mälär, Krohmer, Hoyer & Nyffenegger (2011)

**Citation.** *"Emotional Brand Attachment and Brand Personality: The Relative Importance
of the Actual and the Ideal Self," Journal of Marketing* **75**(4), **35–52**.
DOI `10.1509/jmkg.75.4.35`. (OpenAlex confirms title/year; repository copy at
BORIS Bern `https://boris.unibe.ch/13677/`, which now redirects to
`https://boris-portal.unibe.ch/items/6399b5d1-...` and is behind an Anubis anti-bot gate.)

`[SOURCE SAYS — abstract, reconstructed verbatim from the OpenAlex inverted index]`
"Creating emotional brand attachment is a key branding issue in today's marketing world.
One way to accomplish this is to match the brand's personality with the consumer's self. A
key question, however, is whether the brand's personality should match the consumer's
actual self or the consumer's ideal self. On the basis of two empirical studies of **167
brands** (evaluated by **1329 and 980 consumers**), the authors show that the implications
of self-congruence for consumers' emotional brand attachment are complex and differ by
consumers' product involvement, consumers' individual difference variables, and the type of
self-congruence (fit of the brand's personality with the consumer's actual self versus with
the consumer's ideal self). **On a general level, actual self-congruence has the greatest
impact on emotional brand attachment.** Product involvement, self-esteem, and public
self-consciousness **increase** the positive impact of actual self-congruence but
**decrease** the impact of ideal self-congruence on emotional brand attachment."

**Why this matters for the tool `[INFERENCE]`.** Mälär et al. is the strongest available
argument that brand personality *positions* have consequences (attachment), and that the
consequence depends on **congruence with the audience**, not on the brand's absolute
position. Translated to our problem: "on brand voice" cannot be defined purely
brand-internally — the *audience-relative* framing (does the voice match who we are talking
to) has better empirical support than "does the copy sit near the brand centroid." This is
an argument for the Language Style Matching framing in §5(d) as a first-class metric, not a
footnote.

**COULD NOT VERIFY:** which brand-personality scale Mälär et al. used (Aaker vs Geuens vs
a reduced set), or the per-study effect sizes. Full text not reachable.

### 2.4 Research linking brand personality specifically to LANGUAGE features

This is the weakest link in the whole chain, and I want to be blunt about it.

**What I found:**
- **Measuring Internet Slang Style in the Marketing Context** — Frontiers in Psychology
  (2021), `https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2021.751806/full`.
  Search snippet states slang dimensions "align with brand personality dimensions" but have
  **"no influence on brand attitude."** I did **not** open the full text. Treat as a
  pointer only. `[SOURCE SAYS — snippet only]`
- **Consumers' brand personality perceptions in a digital world: a systematic literature
  review** — *International Journal of Consumer Studies*,
  `https://onlinelibrary.wiley.com/doi/full/10.1111/ijcs.12791`. Snippet: reviews **107
  articles** using the TCCM framework; digital brand personality shapes "consumer
  engagement, trust, and purchase intentions." Not opened. `[SOURCE SAYS — snippet only]`

**What I could NOT find, having looked:** any study that (a) measures a brand's personality
on a validated scale, (b) independently measures LIWC/stylometric features of that brand's
own copy, and (c) reports the correlation between them. **If such a study exists I did not
locate it in this session.** This is the single biggest evidentiary hole for the tool's
premise, and it should be stated in the tool's documentation, not hidden.

`[INFERENCE]` Consequence for design: the tool cannot claim to *measure brand personality*.
It can claim to measure *linguistic style*, and — if we run our own validation — report
empirically fitted associations between style features and human ratings of voice
attributes. That validation study is small and cheap (rate N brands' copy on the 8
convergent attributes from §1.9, regress on LIWC features) and would be the tool's only
genuine scientific contribution.

---

## 3. COMPUTATIONAL LINGUISTICS APPLIED TO BRAND / MARKETING TEXT

This is where the *actual empirical evidence* lives. Ordered by how load-bearing each result
is for us.

### 3.1 Humphreys & Wang (2018) — the methodology touchstone

**Citation.** Ashlee Humphreys & Rebecca Jen-Hui Wang, "Automated Text Analysis for Consumer
Research," *Journal of Consumer Research* **44**(6), **1274–1306**. Published online
29 September 2017; issue April 2018. DOI `10.1093/jcr/ucx104`.
URL: https://academic.oup.com/jcr/article/44/6/1274/4795503
Editor Eileen Fischer; AE Linda Price. Metrics shown on the landing page at time of access:
18,043 total views, 459 Web of Science citations. OpenAlex `cited_by_count` = **617**.

`[SOURCE SAYS — abstract/landing page only]`
- Premise: the volume of digital text available to consumer researchers "has risen
  dramatically." Named sources: online consumer discussions, product reviews, and digital
  archives of news articles and press releases — treated as evidence about "consumer
  attitudes, interaction, and culture."
- The article "draws on linguistic theory and methods" to give "an overview of automated
  text analysis."
- **Three stated contributions**: (1) linking linguistic theory to constructs used in
  consumer research; (2) **"guidance for choosing amongst methods"**; (3) **"advice for
  resolving sampling and statistical issues unique to text analysis."**
- **Central caveat, in the authors' own framing:** the method "cannot be used to study all
  phenomena," but is valuable for surfacing "patterns in text that neither researchers nor
  consumers can detect unaided."
- Stated payoff: studying psychological and sociological constructs in consumer-generated
  text "by enabling discovery or by providing ecological validity."
- Keywords: "automated text analysis," "computer-assisted text analysis," "automated
  content analysis," "computational linguistics."

**⚠️ COULD NOT VERIFY — and this is a real gap.** The **full text is paywalled**
(OpenAlex: `oa_status = "closed"`, `any_repository_has_fulltext = false`, no OA location).
I tried: OUP landing page (abstract only); ResearchGate PDF link (returned a 17-byte
placeholder); Springer chapter PDF `10.1007/978-3-319-57413-4_26` (server returned HTML,
not PDF); Springer landing page (redirects to `idp.springer.com` auth); two guessed
author-hosted URLs (404). **Therefore I do NOT have:**
- the typology of methods (dictionary vs supervised classification vs topic model) —
  I know from the Springer chapter's search snippet that it "walk[s] through a *sample text
  analysis* of top-down dictionary methods across **six stages**", but I could not read what
  the six stages are;
- the construct-validity / reliability protocol;
- the sampling and statistical guidance;
- any LIWC-specific validation advice.

**This paper is the single most important acquisition target for the project.** It is
explicitly the methodology touchstone; the tool's validity argument will be judged against
it. **Action: obtain it via institutional access (Adobe library / a university affiliate)
before finalising the metric spec.** Related, potentially-obtainable substitutes:
- Humphreys, "Automated Text Analysis," in *Handbook of Market Research*, pp. 633–664,
  DOI `10.1007/978-3-319-57413-4_26` (2021); and the earlier online-first version
  DOI `10.1007/978-3-319-05542-8_26-1` (2018), pp. 1–32. The 2021 chapter's search snippet
  says it "reprints material from the Web Appendix" of the JCR article — so it may be the
  cheapest route to the six-stage dictionary procedure.

### 3.2 Packard & Berger (2020) — concrete language and customer satisfaction. **The strongest, most transferable empirical result.**

**Citation.** Grant Packard & Jonah Berger, "How Concrete Language Shapes Customer
Satisfaction," *Journal of Consumer Research* **47**(5), **787–806** (2020).
DOI `10.1093/jcr/ucaa038`. OpenAlex reports an OA PDF at
`https://academic.oup.com/jcr/article-pdf/47/5/787/36105690/ucaa038.pdf` (that direct URL
returned HTML for me, but the article page rendered).
URL read: https://academic.oup.com/jcr/article/47/5/787/5873490

`[SOURCE SAYS]` **Construct.** "linguistic concreteness — the tangibility, specificity, or
imaginability of words employees use when speaking to customers."

`[SOURCE SAYS]` **How concreteness was operationalised — this is the part we can copy.**
- Automated dictionary approach: "natural language processing to measure linguistic
  concreteness", scoring words with perceived concreteness ratings from
  **Paetzold & Specia (2016)** — described as "a bootstrapped extension of the MRC
  psycholinguistic database" covering **"over 85,000 modern English words on a continuous
  scale of 100–700."**
- Concreteness scores **averaged across all words in each conversational turn, then averaged
  across each speaker's turns**. **Stop words excluded** (results held either way).
- Robustness checked against the **Brysbaert et al. (2014)** concreteness dictionary (the
  Paetzold–Specia lexicon is a direct extension of it).
- **Deliberately rejected** the Linguistic Category Model's four-level scheme: they "move
  beyond the constrained lexical typology of concreteness in the linguistic category model
  (LCM)", arguing it "ignores concreteness variation within each of its levels."

`[SOURCE SAYS]` **Human validation of the automated measure — the exact design we should
replicate.** Three **hypothesis-blind** judges rated 100 agent responses for concreteness:
**ICC(2,3) = 0.86; F = 7.30, p < .001**. Their ratings correlated with the automated score
at **r = 0.71, p < .001**. (Separately, two judges coded call severity as a control,
ICC(2,1) = 0.720.)

`[SOURCE SAYS]` **LIWC's role in this paper — note carefully.** LIWC was used as a set of
**control variables, not as the focal measure**: "psychological process dictionaries from
Linguistic Inquiry and Word Count (LIWC...)" covering cognition, emotion, sociality,
perception, motivation, time, and formality (Pennebaker et al. 2015) "were entered as
language controls for both customer and employee speech in studies 1 and 2." LDA topic
modelling (Blei 2012) captured call content; continuous variables were z-standardised.

`[SOURCE SAYS]` **Effect sizes** (headline): a one-SD concreteness increase "improves
customer satisfaction by 9% and actual spending by at least 13%." Selected model results:

| Study | Result |
|---|---|
| 1 (base) | b = 0.17, SE = 0.07, t = 2.36, p = .019; 1 SD (a 5.6% rise) ≈ 8.9% satisfaction gain |
| 1 (full, 50+ controls) | b = 0.12–0.13, SE = 0.06, t = 1.95, p = .026; marginal R² = 0.47, conditional R² = 0.74 |
| 1 (ordinal logit) | b = 0.70, p = .001 (with controls); b = 0.62, p = .020 (none) |
| 1 (turn level) | b = 0.002, SE = 0.001, t = 4.45, p < .001 |
| 2 (base) | b = 0.08, SE = 0.03, t = 2.86, p = .004; ~$10 (30%) more spending, $32.73 → $42.80 |
| 2 (entry dummy) | b = 0.07, p = .006; smaller, "$4 or 13%" |
| 2 (full) | b = 0.13, SE = 0.05, t = 2.54, p = .011; R² = 0.26 |
| 3 (N = 206) | satisfaction/WTP M = 3.73 vs 3.16, F(1,204) = 7.05, p = .009, η² = 0.033; listening M = 4.64 vs 4.06, F = 5.74, p = .017; indirect effect 0.16 (CI 0.03, 0.29) |
| 4 (N = 481) | b = 0.10, SE = 0.02, t = 4.78, p < .001; listening b = 0.11, t = 5.05; indirect 0.07 (CI 0.05, 0.10) |
| 5 (N = 415) | concreteness × relevance on satisfaction F(1,411) = 5.95, p = .015; baseline M = 4.10 vs 3.62, p = .036; low relevance n.s. (p = .179); listening interaction F = 9.74, p = .002 |

`[SOURCE SAYS]` **Mechanism = perceived listening.** Customers infer that employees using
more concrete language "are listening (i.e., attending to and understanding their needs)."
**Ruled-out mediators** (study 3): mimicry, fluency, factual truth, typicality,
memorability. (Study 5): caring, perspective-taking, empathic concern, closeness,
helpfulness, effort, trust, expertise — "all CIs spanning zero", though several emerged as
*downstream* consequences of listening.

`[SOURCE SAYS]` **Field corpora and their sizes** (useful as a realistic data-volume
benchmark):
- Study 1: 200 recorded service calls from a large US online apparel retailer; 15 partly
  inaudible → **185 analysed** (50 sampled per satisfaction level). Calls averaged 6.19 min
  (SD 3.97) and 66.75 turns (SD 44.49); turn-level VAR analysis used **12,349 turns**;
  130 employees as a random effect.
- Study 2: **941** email interactions (one customer email + one employee reply) from a
  large Canadian multi-channel consumer-durables retailer, with spending 90 days pre/post.
- Study 5 manipulation-check MRC scores: 345.81 vs 363.68 — i.e. **real, consequential
  concreteness differences are ~5% on the 100–700 scale**, which is a sobering effect-size
  calibration for any tool that displays such a number.

**Why this is the most transferable result `[INFERENCE]`.** (a) The construct
(concreteness) is measurable from text with a public dictionary, not a proprietary one.
(b) The paper demonstrates the *validation pattern* we need: automated score vs blind human
ratings, r = 0.71. (c) It shows a real business outcome moves. (d) It also shows the
honest scale of things: 50+ controls, effects of b ≈ 0.1, and LIWC relegated to controls.
**Concreteness is a stronger candidate metric for our tool than most LIWC categories,
and it is not a LIWC category.**

### 3.3 Packard & Berger (2017) — explicit vs implicit endorsement ("how language shapes word of mouth")

**Citation.** Grant Packard & Jonah Berger, "How Language Shapes Word of Mouth's Impact,"
*Journal of Marketing Research* **54**(4), **572–588** (2017). DOI `10.1509/jmr.15.0248`.
OpenAlex: 192 citations, no OA copy (paywalled — abstract obtained via OpenAlex inverted
index).

`[SOURCE SAYS — abstract verbatim, reconstructed from OpenAlex]` "Five studies, including
textual analysis of more than **1,000 online reviews**, demonstrate that compared to more
implicit endorsements (e.g., 'I liked it,' 'I enjoyed it'), **explicit endorsements
(e.g., 'I recommend it') are more persuasive and increase purchase intent.** This occurs
because explicit endorsers are perceived to like the product more and have more expertise.
Looking at the endorsement language consumers actually use, however, shows that while
consumer knowledge does affect endorsement style, its effect actually works in the opposite
direction. Because novices are less aware that others have heterogeneous product
preferences, they are more likely to use explicit endorsements."

`[INFERENCE]` The explicit/implicit endorsement distinction is a *lexical-pattern* feature
("I recommend" vs "I liked"), which is exactly the kind of thing a spaCy `Matcher` rule can
detect and LIWC cannot. It is also a plausible index of the **authority/confidence**
attribute in §1.9. Note the paper studies *consumer* WOM, not brand copy — transferring it
to brand voice is `[INFERENCE]`, not established.

### 3.4 Packard, Berger & Boghrati (2023) — verb tense and persuasion

**Citation.** *"How Verb Tense Shapes Persuasion," Journal of Consumer Research* **50**(3),
**645–660** (2023). DOI `10.1093/jcr/ucad006`. OpenAlex: 35 citations, no OA.

`[SOURCE SAYS — abstract verbatim, via OpenAlex]` "A multimethod investigation, including
eight studies conducted in the field and lab, demonstrates that using **present (vs. past)
tense can increase persuasion**. Natural language processing of **over 500,000 online
reviews** in multiple product and service domains, for example, illustrates that reviews
that use more present tense are **seen as more helpful and useful**. Follow-up experiments
demonstrate that shifting from past to present tense increases persuasion... When
communicators use present (rather than past) tense to express their opinions and
experiences, it suggests that they are **more certain** about what they are saying, which
increases persuasion."

**Why this one matters operationally `[INFERENCE]`.** Verb tense is **directly derivable
from spaCy** (`token.morph.get("Tense")`, `tag_` in `{VBD, VBN}` vs `{VBP, VBZ, VBG}`) and
**also** present as LIWC-22 categories `focuspast` / `focuspresent` / `focusfuture`. This is
one of the very few places where a well-powered marketing result (500k reviews) lines up
with a feature we can compute two independent ways. Caveat: again the corpus is consumer
reviews, not brand copy.

### 3.5 Berger & Milkman (2012) — virality

**Citation.** Jonah Berger & Katherine L. Milkman, "What Makes Online Content Viral?"
*Journal of Marketing Research* **49**(2), **192–205** (2012). DOI `10.1509/jmr.10.0353`.
OpenAlex records the year as 2011 (online-first) and **3,114 citations**; no OA copy.
(There is also an SSRN preprint `10.2139/ssrn.1528077` and a practitioner-facing version:
"Emotion and Virality: What Makes Online Content Go Viral?", *GfK Marketing Intelligence
Review* 5(1), 18–23, DOI `10.2478/gfkmir-2014-0022` — this last one is in a
generally-open journal and is the likeliest freely-readable route.)

`[SOURCE SAYS — abstract verbatim, via OpenAlex]` "Using a unique data set of **all the
New York Times articles published over a three-month period**, the authors examine how
emotion shapes virality. The results indicate that **positive content is more viral than
negative content, but the relationship between emotion and social transmission is more
complex than valence alone. Virality is partially driven by physiological arousal. Content
that evokes high-arousal positive (awe) or negative (anger or anxiety) emotions is more
viral. Content that evokes low-arousal, or deactivating, emotions (e.g., sadness) is less
viral.** These results hold even when the authors control for how surprising, interesting,
or practically useful content is (all of which are positively linked to virality), as well
as external drivers of attention (e.g., how prominently content was featured)."

**⚠️ The key lesson, and it is a warning `[INFERENCE]`.** Berger & Milkman is the canonical
cite for "emotion in text predicts sharing", but the finding is explicitly **not about
valence — it is about AROUSAL**. LIWC-22 has valence categories (`tone_pos`, `tone_neg`,
`emo_pos`, `emo_neg`) and some arousal-adjacent ones (`emo_anx`, `emo_anger` = high arousal;
`emo_sad` = low arousal), but **it has no arousal dimension**. Any tool that reports
"positive tone → more engagement" while citing Berger & Milkman is misciting it. If we want
arousal we need a different resource (e.g. an affective-norms lexicon with an arousal
dimension); **I did not verify which lexicon Berger & Milkman actually used** — that is in
the paywalled full text. **COULD NOT VERIFY: their operationalisation of arousal.**

### 3.6 Kronrod & Danziger (2013) — figurative language

**Citation.** Ann Kronrod & Shai Danziger, "'Wii Will Rock You!' The Use and Effect of
Figurative Language in Consumer Reviews of Hedonic and Utilitarian Consumption,"
*Journal of Consumer Research* **40**(4), **726–739** (2013). DOI `10.1086/671998`.
OpenAlex: 290 citations, no OA copy.
(Earlier conference versions: `10.1037/e621072012-028`, `10.1037/e620972012-033`.)

`[SOURCE SAYS — abstract verbatim, via OpenAlex]` "**Figurative language in advertising
affects product attitudes positively across contexts.** In contrast, the present research
demonstrates that the use and effectiveness of figurative language in **consumer-generated
content is context specific**, because of conversational norms unique to this form of
communication. Study 1 shows that consumer reviews containing more figurative language lead
to more favorable attitudes in **hedonic, but not utilitarian**, consumption contexts... 
Study 2 reveals that reading a review containing figurative language increases choice of
hedonic over utilitarian options. Finally, via analysis of online consumer reviews and a
lab experiment, studies 3 and 4 indicate that consumers use figurative language more when
sharing experiences about hedonic than utilitarian consumption, and that review extremity
influences figurative language use only in reviews of hedonic consumption."

**Two things this gives us `[INFERENCE]`.**
1. The opening clause is a *stated background finding*: figurative language helps in
   **advertising** across contexts. That is a licence for treating figurativeness as a
   brand-voice-relevant feature in *ad copy* specifically.
2. The paper's own contribution is a **moderator: hedonic vs utilitarian category**. This
   generalises to a design constraint for us: **a brand-voice metric may need a
   product-category covariate.** A tool that compares a hedonic brand (cosmetics) to a
   utilitarian one (enterprise software) on "figurativeness" or "emotionality" and calls the
   difference a voice difference is partly measuring the category, not the brand.
3. **COULD NOT VERIFY** how Kronrod & Danziger *detected* figurative language
   computationally (human coders vs a lexicon). Full text paywalled. **Practical note:
   figurative language / metaphor detection is NOT something LIWC does, and is hard in
   spaCy.** Do not promise it.

### 3.7 Berger, Rocklage & Packard (2021) — speaking vs writing

**Citation.** *"Expression Modalities: How Speaking Versus Writing Shapes Word of Mouth,"
Journal of Consumer Research* **49**(3), **389–408** (2021, online 25 Dec).
DOI `10.1093/jcr/ucab076`. OpenAlex: 58 citations, no OA.

`[SOURCE SAYS — abstract verbatim, via OpenAlex]` "Six studies, conducted in the laboratory
and field, demonstrate that **compared to speaking, writing leads consumers to express less
emotional attitudes. The effect is driven by deliberation.** Writing offers more time to
deliberate about what to say, which reduces emotionality."

`[INFERENCE]` Directly relevant as a **confound warning**: modality systematically shifts
emotional language independent of the communicator's identity. For brand voice this means
channel (a scripted video VO vs a support email vs a tweet) will move emotion metrics on its
own. **Channel must be a stratification variable, not pooled.** This is corroborated by the
LIWC-22 manual's own Table 3 (see §6.3): Twitter Tone mean 68.00 vs NYT 37.08.

### 3.8 Language Style Matching — Ireland & Pennebaker (2010) and the LIWC-22 LSM module

**Citation.** Molly E. Ireland & James W. Pennebaker (2010), "Language style matching in
writing: Synchrony in essays, correspondence, and poetry," *Journal of Personality and
Social Psychology* **99**(3), **549–571**. DOI `10.1037/a0020386`. OpenAlex: **377
citations**; no OA copy (abstract via OpenAlex).
Second key cite (per the LIWC docs): Gonzales, Hancock & Pennebaker (2010), "Language style
matching as a predictor of social dynamics in small groups," *Communication Research*
**37**(1), 3–19. DOI `10.1177/0093650209351468`.

`[SOURCE SAYS — abstract verbatim, via OpenAlex]` "**LSM is the relative use of 9 function
word categories (e.g., articles, personal pronouns) between any 2 texts.** In the first
project, 2 samples totaling **1,744 college students** answered 4 essay questions written in
very different styles. **Students automatically matched the language style of the target
questions. Overall, the LSM metric was internally consistent and reliable across writing
tasks.** Women, participants of higher socioeconomic status, and students who earned higher
test grades matched with targets more than others did. In the second project, 74
participants completed cliffhanger excerpts from popular fiction. **Judges' ratings of
excerpt-response similarity were related to content matching but not function word matching,
as indexed by LSM. Further, participants were not able to intentionally increase style or
content matching.** In the final project, an archival study tracked the professional writing
and personal correspondence of 3 pairs of famous writers... Language matching in poetry and
letters reflected fluctuations in the relationships of 3 couples: Sigmund Freud and Carl
Jung, Elizabeth Barrett and Robert Browning, and Sylvia Plath and Ted Hughes. Implications
for using LSM as an **implicit marker of social engagement and influence** are discussed."

**⚠️ Three findings in that abstract cut BOTH ways for us `[INFERENCE]`:**
- **For:** LSM is "internally consistent and reliable across writing tasks", and it is
  sensitive enough to track relationship dynamics across archival corpora. It is a real,
  cheap, well-cited similarity metric on function words. It has a **9-category** definition,
  so it is reproducible.
- **Against (a):** "Judges' ratings of excerpt-response similarity were related to content
  matching **but not function word matching**." I.e. **LSM does not track what humans
  perceive as stylistic similarity.** For a tool whose users are humans judging "does this
  sound like us", this is a direct threat to face validity.
- **Against (b):** "participants were not able to **intentionally** increase style or content
  matching." If writers cannot deliberately move LSM, then an LSM-based "make this more
  on-brand" recommendation is not actionable by a human writer. (It may still be actionable
  by an LLM rewriter — `[INFERENCE]`, untested.)

**LIWC-22's LSM module — what is and is not documented.**
Source: https://www.liwc.app/help/lsm and the local manual.
- `[SOURCE SAYS — local manual, LIWC-22Manual-DevelopmentandPsychometrics.txt lines 167–174]`
  "When describing the 'style' of someone's language, we typically are basing our evaluation
  on the ways in which authors use function words (e.g., pronouns, articles, auxiliary verbs,
  prepositions, and other short, common words). The Language Style Matching (LSM) module
  compares the language style among different texts. LSM analyses can provide a metric of how
  similarly two people talk with each other in dyads or larger groups, whether they write in
  similar styles, or more broadly how similarly two or more groups may be writing or thinking
  alike (Ireland & Pennebaker, 2010)."
- `[SOURCE SAYS — liwc.app/help/lsm]` LSM "is measured by calculating people's similarity in
  the use of function words." Similarity is computed "for each person category of language
  separately, then averaged to create a composite measure of LSM."
- `[SOURCE SAYS]` **"The 0.0001 in the denominator is there to prevent dividing by zero"** —
  used for the rare case where a dyad uses none of a given category.
- **THE FORMULA IS PUBLISHED ONLY AS AN IMAGE** (`/static/images/help/lsm/lsm-01.png`), so I
  **could not read it as text and will not reconstruct it**. UNKNOWN as far as this session
  goes. The full list of the 9 function-word categories is also **not enumerated** on that
  page — only examples ("articles, prepositions, conjunctions, and so on"). **UNKNOWN from
  this source.** The authoritative list is in Ireland & Pennebaker (2010), which is
  paywalled. **Action: get the 9 categories from the primary paper before implementing LSM.**
- `[SOURCE SAYS]` Two comparison modes are offered:

  | Mode | Purpose | Method | Example |
  |---|---|---|---|
  | Pairwise | "Use when interested in relationships between individual people within a group" | "calculated between each dyadic pair of individuals within each group" | "Person 1 vs. Person 2" |
  | One-to-Many | "Use when interested in the fit of each person within the whole group" | compared against "the combined (i.e., weighted average) language of the rest of the group" | "P1 vs. Avg(P2, P3)" |

  `[INFERENCE]` **One-to-Many is exactly the "is this asset on brand?" shape** — one document
  vs the weighted-average language of the rest of the brand corpus. That is a real,
  vendor-supported operation, not something we invent.
- `[SOURCE SAYS]` Output granularity: person-level, group-level, or both (group-level output
  "only provides the Group-Level average"). Three input flows: "Compare 2+ Files",
  "Analyze Spreadsheet" (Group ID / Person ID / Text columns), and "Transcript Files" with
  speaker detection "as long as you have a common delimiter after each speaker, such as a
  colon (:)". An "Include Expanded LSM Output" option reports each LSM component; text is
  aggregated per speaker per conversation by default, with segmentation alternatives such as
  splitting "by word count".

### 3.9 Brand social media + LIWC — thin, and honestly so

- **Labrecque & Swani (2017)**, "Does Linguistic Style in Social Media Communications Impact
  Consumer Engagement? An Abstract," in *Creating Marketing Magic and Innovative Future
  Marketing Trends*, **pp. 597–598**.
  URL: https://corescholar.libraries.wright.edu/marketing/55/
  `[SOURCE SAYS]` Data: **Facebook posts from Fortune 500 companies.** Tool: **LIWC**
  ("Linguistic Inquiry Word Count", citing Tausczik & Pennebaker 2010), used to build
  **"a linguistic style profile for each post."** Model: **Multivariate Poisson Regression**,
  chosen to "simultaneously compare message characteristics across our three levels of
  consumer engagement (likes, comments, and shares)." Framing: accounting for both "*what* is
  being said but also *how* it is communicated," extending de Vries et al. (2012) and
  Berger & Milkman (2012).
  **⚠️ This is an EXTENDED ABSTRACT (2 pages) and discloses NO empirical results.** No LIWC
  dimension is named, no coefficient or direction is reported. `[INFERENCE]` It establishes
  that the "LIWC profile per brand post → engagement" design has been *attempted*; it
  establishes **nothing** about which features matter. Do not cite it as evidence of an
  effect.

- **Meire, Coussement, De Caigny & Hoornaert (2022)**, "Does it pay off to communicate like
  your online community? Evaluating the effect of content and linguistic style similarity on
  B2B brand engagement," *Industrial Marketing Management* **106**, **292–307**.
  DOI `10.1016/j.indmarman.2022.09.006`. OpenAlex: 20 citations, **no abstract stored**, no
  OA; ScienceDirect returned **403**.
  `[SOURCE SAYS — search snippet only]` described as the first work to combine content and
  "linguistic style similarity", contributing message-composition guidelines to brand
  engagement research.
  **COULD NOT VERIFY** the method, which features, or the findings. **But the title alone is
  the closest published match to framing (d) in §5** — brand-to-audience style similarity as
  a predictor of engagement — and it is a B2B context. **High-priority acquisition target,
  second only to Humphreys & Wang.**

- **Mohammadinodooshan & Carlsson (2025)**, "Successful Rhetorics: How Do Linguistic
  Dimensions Affect User Engagement with Different News Categories on Twitter?",
  *Proceedings of the International AAAI Conference on Web and Social Media* **19**(1),
  **1246–1261**. DOI `10.1609/icwsm.v19i1.35871`.
  URLs: https://ojs.aaai.org/index.php/ICWSM/article/view/35871 ;
  https://liu.diva-portal.org/smash/record.jsf?pid=diva2:2009086 ;
  code at https://github.com/alireza-mon/liwc-news
  `[SOURCE SAYS]` Data: **5.5 million tweets**, **1,553 news publishers**, "over
  **480 million** tweet interactions." LIWC dimensions used: **four — "analytical, clout,
  perceptual, and risk language."** Method: "category-based analysis" of relative feature
  impact on engagement rates, comparing publishers grouped by political bias and reliability.
  `[SOURCE SAYS]` Directional findings: **Clout** → higher engagement for "highly biased and
  unreliable publishers"; **Risk** → same pattern; **Analytical** → benefited "the least
  biased ones" more; **Perceptual** → "uniformly reduced engagement".
  `[SOURCE SAYS]` **No effect sizes, coefficients, CIs, or significance levels appear in the
  abstract** — those need the full PDF. **UNKNOWN.** Also unstated: which interaction types
  compose the engagement rate.
  `[INFERENCE]` This is **news publishers, not brands**, and the headline pattern is that the
  LIWC dimensions' effects are **moderated by publisher type** — i.e. there is no
  context-free "high Clout is good". That is another argument against absolute scoring.
  It does, however, prove that a **4-variable LIWC summary vector at 5.5M-document scale**
  is a workable analysis unit. There is **public code**, which is worth reading.

- **Pointers I did not open** (recorded so they aren't re-discovered from scratch):
  - "Understanding consumer engagement with brand posts on social media"
    https://www.sciencedirect.com/science/article/pii/S1567422321000405
  - "Measuring Internet Slang Style in the Marketing Context", *Frontiers in Psychology*
    (2021), 10.3389/fpsyg.2021.751806 — snippet says slang dimensions align with brand
    personality dimensions but have **"no influence on brand attitude."**
  - "Tweeting with the Stars: Automated Text Analysis of the Effect of Celebrity Social Media
    Communications on Consumer Word of Mouth", *Journal of Interactive Marketing* (2019),
    DOI `10.1016/j.intmar.2019.03.003` — **OpenAlex shows this one IS open access** at
    ScienceDirect and at SSRN abstract_id=3347460. Cheapest available full-text example of
    automated text analysis in a marketing journal.

### 3.10 Pronoun use in advertising — **NOT FOUND, and I want to be explicit**

I searched Crossref for pronoun/advertising work (queries on second-person "you",
we-vs-you, persuasion) and got **nothing on point** — results were a Cambridge volume
*The Stylistics of 'You'* (2021, DOI `10.1017/9781108966757`, chapters incl. "Theorising the
'You Effects'", pp. 1–34) and irrelevant hits. DuckDuckGo was CAPTCHA-blocked for several
of these attempts.

**COULD NOT VERIFY / NOT FOUND:** a specific empirical marketing study on pronoun use in
advertising. `The Stylistics of 'You'` is a stylistics monograph, not marketing, and I did
not open it.

**What I DO have on pronouns is from the LIWC literature, not the advertising literature** —
see §7 for the Tausczik & Pennebaker appendix rows. That is a real evidence base (status,
formality, social focus), but it is **not** evidence about advertising effectiveness. Do not
let the tool blur the two.

### 3.11 "Linguistic style" and brand equity — NOT FOUND

Crossref searches for brand-equity × linguistic-style / computational voice measurement
returned only handbook chapters on corporate brand communication with no computational
content (e.g. `10.4324/9781032694702-7`, `10.4337/9781802200874.ch27`,
`10.4337/9781802201963.00012`). **I could not verify that any study links measured
linguistic style to measured brand equity.** If it exists, I did not find it.

### 3.12 The SLR in the local corpus — the discipline-transfer warning

Source: `extracted/2503.05992v2.txt` — Sajadi, Damevski &
Chatterjee (2025), "Psycholinguistic Analyses in Software Engineering Text: A Systematic
Literature Review" (arXiv 2503.05992v2, 80pp). This is the closest thing we have to a
*meta-analysis of what happens when you take LIWC into a domain it was not built for* —
exactly our situation.

`[SOURCE SAYS — lines 1340–1352]` "While LIWC's psychometric measures are often trusted
without direct evaluation, formally assessing its accuracy and applicability within SE
research would benefit the community... Evaluating LIWC in tasks like sentiment analysis may
be relatively simple, but **assessing its measures of psychological concepts, such as
personality or emotions, is more complex and requires validation through psychological
instruments like specific questionnaires or personality tests.** So far, **no significant
effort has been made to evaluate LIWC directly within software engineering**, leaving a gap
for future research to address."

`[SOURCE SAYS — RQ4 Summary, ~line 1346]` "**Out of the 43 papers reviewed, 26 did not
conduct a formal evaluation of LIWC's output, relying instead on its established reputation
in the scientific community.** Of the remaining 17 papers, most assessed LIWC indirectly by
evaluating models or tools that incorporated LIWC's outputs, often using ground-truth data."

`[SOURCE SAYS — line ~1357, Table 9]` "**29 out of the 43 papers refrain to acknowledge
potential limitations of using LIWC.**" Limitations that *were* raised: domain specificity
(9 studies), English-only lexicon (1), bias against non-native speakers (1), lack of
qualitative analysis (1), limited sentiment capability on informal communications (1),
**inability to account for negation (1)**.

`[SOURCE SAYS — §5.5.1, lines ~1387–1400]` "**For instance, according to LIWC, the sentence
'This is not good' contains positive emotion, since the word 'good' is associated with
positive emotion in LIWC's dictionary.**" — the negation failure, stated concretely.

`[SOURCE SAYS — §5.5.1, ~line 1406]` "Non-native speakers often use a more restricted
vocabulary in their communications, potentially influencing the outcomes generated by LIWC."

**⚠️ THE MOST IMPORTANT SENTENCE IN THIS SECTION FOR A *MARKETING* TOOL.**
`[SOURCE SAYS]` "A potential concern with psycholinguistic tools is that authors might
**intentionally manipulate their language to influence the analysis**. However, **this is
largely irrelevant in SE contexts, where communications, such as those on GitHub, are
organic and not written with the expectation of being psycholinguistically analyzed.** As
such, we do not consider this a meaningful limitation for our review."

`[INFERENCE]` **That escape hatch does not exist for us.** Marketing copy is *the* genre
that is deliberately optimised, A/B tested, and — once a tool like ours exists — will be
written *to score well*. The SLR explicitly dismisses gaming as a non-issue because
SE text is organic; brand copy is the opposite. **Goodhart's law applies to this tool in a
way it does not apply to the SE literature.** Design consequences: prefer features that are
costly to fake or whose faking is itself the desired behaviour; never expose a single
optimisable composite score without the components; monitor for score inflation over time.

`[SOURCE SAYS — ~line 1435, and the closing]` The SLR also notes that "when analyzing large
corpora of text, the sheer abundance of the data can compensate, to a certain extent, for"
LIWC's contextual blindness — i.e. **volume partially rescues dictionary methods, small
samples do not.** Consistent with §6.

---

## 4. COMMERCIAL TOOLS: CLAIMS vs DISCLOSED METHOD

**Summary judgement up front `[INFERENCE]`.** Across seven vendors I examined, **exactly one
published a scoring formula** (Acrolinx, and only via a search snippet — the article itself
is Cloudflare-gated). **None** published a dimensional model of brand voice with
definitions. **None** published validation evidence. The category standard is: name some
quality attributes, assert scoring, disclose nothing. This is commercially normal and
strategically useful to us — a tool that documents its method has a real differentiator —
but it also means **there is no prior art to calibrate against.**

### 4.1 Acrolinx

Sources opened: https://www.acrolinx.com/ , https://www.acrolinx.com/product/ , and DDG
result snippets for the support articles.

`[SOURCE SAYS — acrolinx.com]` Named checking dimensions in the product feature blocks:
**Brand, Tone, Terminology, Style, Clarity, Context, Spelling, Grammar.** Hero copy: the AI
agents "Safeguard your brand, tone, terminology, and more." Brand/style block lists checks
for "style, clarity, context, spelling, grammar and more."
Additional named categories: **Inclusive language** (a dedicated use case: discriminatory
language, first-language readers, accessibility, "respect gender diversity");
**Regulatory / compliance**; **Readability**; **Translatability**; **Trademarks & Branding
terminology**; **Consistency** (framed as speaking "in one consistent voice").

`[SOURCE SAYS — the one real formula disclosure]` A DuckDuckGo snippet of the official
support article "The Acrolinx Score Explained" states: **"The Acrolinx Score is the average
of all the goal scores rounded to the nearest whole number."** The same search result set
lists the supported **goals** as "**correctness, clarity, consistency, tone, scannability,
words and phrases, and inclusive language**" (7 goals).
- Article URL: https://support.markup.ai/hc/en-us/articles/10210995244178-The-Acrolinx-Score-Explained
- Companion: https://support.markup.ai/hc/en-us/articles/10210919692562-Scorecard-Essentials
- **⚠️ Note the domain change: `support.acrolinx.com` now 308-redirects to
  `support.markup.ai`.** `[INFERENCE]` Acrolinx appears to have rebranded or been
  restructured under "markup.ai"; worth knowing before citing Acrolinx URLs in a deliverable.
- **COULD NOT VERIFY by opening the article** — `support.markup.ai` returns **403 behind
  Cloudflare** ("Just a moment... Enable JavaScript and cookies to continue") to every UA I
  tried, and the Zendesk API path returned `RecordNotFound`. The formula above is quoted from
  a search-engine snippet of that page, which I regard as reliable-but-second-hand.
  **The per-goal score definitions and the score range remain UNKNOWN.**
- Third-party confirmation of structure: https://docs.scandio.com/acrolinx-connector/use-the-acrolinx-scorecard
  `[SOURCE SAYS]` The Scorecard "rates your content based on the types of issues that you're
  checking for" — **so the dimensions shown depend on which checks are configured** — and
  assigns "an overall Acrolinx Score". No scale, no formula on that page.

`[SOURCE SAYS — marketing claims, method NOT disclosed]` Suggestions on "over **87%** of your
standards"; "Reach **100%** editorial coverage"; "Acrolinx **measures content quality and
correlates it with performance**"; agents that "scan, score and fix content at scale";
"scores model generation to hold LLMs accountable". Customer-reported: "**30%** reduction in
translation edits" (Roche); **15 million** brand/style violations found at an $80B tech firm;
**42%** product release acceleration; 3 weeks → 2 days review cycles; **$3 million** fines
avoided; **40+** integrations. Infrastructure: AI "powered by **Azure AI**", with data "never
shared with public models or used to train external AI models."

`[INFERENCE]` The architecture is clear even without the docs: **Acrolinx is framing (c) in
§5 — rule/guideline compliance checking.** The "standards" are customer-supplied ("digitizing
your style guides, terminology sets, and rules", with variations for "different target
audiences"). The score is an unweighted mean over configured goals. **There is no brand
voice *model*; there is a rule engine with an averaging layer.** The "correlates it with
performance" claim is the strongest analytical assertion on their site and carries **zero**
disclosed data source, method, or validation.

### 4.2 Grammarly Business — Brand Tones

Sources: https://www.grammarly.com/tone ,
https://support.grammarly.com/hc/en-us/articles/10674801783309-How-do-Grammarly-s-tone-suggestions-work ,
https://www.grammarly.com/business/brand-tones

`[SOURCE SAYS — grammarly.com/tone]` **18 tone labels** appear as image captions:
Disheartening, Accusatory, Worried, Curious, Surprised, Disapproving, Unassuming, Formal,
Assertive, Confident, Appreciative, Concerned, Sad, Informal, Regretful, Encouraging,
Egocentric, Joyful. (Two further qualities appear in body copy rather than as labels:
"personable", and suggestions aimed at "the right level of positivity and approachability".)

`[SOURCE SAYS — the only method disclosure I found from any vendor about *features*]` The
detector "instantly identifies the tone of your writing by **analyzing your word choice,
phrasing, punctuation, and even capitalization**." Timing: as you write. Output: categorical
labels plus suggestions. **"No scoring system is described"** — no numeric scores,
percentages, confidence levels, or thresholds anywhere on the page. Coverage claim: "1
million+ websites and apps."

`[SOURCE SAYS — support article]` Tone *suggestions* (beta, paid plans) rewrite single
sentences to sound "more personable, positive, and confident"; the tone *detector*
"identifies the overall tone of your text rather than offering suggestions for individual
sentence rewrites." **No model, dictionary, rule set, or heuristic is named. No minimum text
length is stated. No UI presentation detail (emoji/badge/percentage) is described.**

`[SOURCE SAYS — brand-tones page]` Configuration model: "**Create a custom tone profile that
embodies your brand's voice**"; "**Select which tones are in sync with your brand and which
aren't** to create helpful guidelines for your team." Multiple profiles per team supported.
Feedback: "Real-time feedback helps teams adjust their tone to match any situation or
audience"; the UI "shows when your message is off-brand." Feature tabs are only "Easy setup",
"Feedback", "Customization". **The count of brand tones is not disclosed and no individual
tone is named on that page. No conformance score, percentage match, algorithm, or evaluation
criteria is disclosed.** Social proof: "Join 50,000 organizations."

`[INFERENCE]` **Grammarly is framing (b)+(c): a fixed tone classifier plus an allow/deny
list.** The brand voice is not modelled — it is expressed as a *subset selection over
Grammarly's own 18-label tone taxonomy*. This is a genuinely clever product decision worth
copying in spirit: **give the user a fixed, comprehensible vocabulary and let them mark
in/out**, rather than asking them to describe their voice in free text. It is also the
cheapest thing for us to build, since our §1.9 convergent attribute list can serve the same
role.

### 4.3 Persado — the most method-disclosing vendor

Source: https://www.persado.com/platform/

`[SOURCE SAYS]` **Named tagging categories applied to each message element:** "**emotional
driver, narrative type, CTA format, compliance attributes, and performance history**."
Positioned as "a structured ontology representing **channels, customer lifecycle stages, and
motivational language classifiers**", labelled a "**Marketing Knowledge Graph**" /
"Knowledge Graph Decomposition", attributed to a decade of development.

`[SOURCE SAYS]` Worked examples show per-variant tag pairs, e.g. for "You're pre-approved —
claim your exclusive rate before Friday": "Urgency : Loss Aversion", "CTA : Time-bound",
"Product : Rate Lock", plus a "Compliance ✓" marker. Directional cues appear as
"Urgency ↑ Loss aversion" and "Personalization ↑ Exclusive".

`[SOURCE SAYS]` **Three validation axes, each a named agent:**
- **Performance Agent** — ranks variants by predicted conversion lift, using "**causal
  language intelligence — not correlation**".
- **Brand Agent** — checks "**brand voice, tone guidelines, and terminology rules at
  generation time**".
- **Compliance Agent** — flags "prohibited claims, required disclosures, and fair-lending
  violations"; sub-checks listed as fair lending, disclosures, rate claims.

`[SOURCE SAYS]` Disclosed methodology: a domain-tuned model rather than a generic LLM,
trained on "**120K+ real campaigns**" with performance outcomes attached; the compliance
agent trained on **10+ years** of compliance-officer review comments across **20+**
regulatory frameworks; predictive scoring built on "**1M+ real A/B test outcomes**", claimed
at "**96% correlation with actual campaign performance**"; automated A/B and multivariate
testing with traffic allocation shifting "from exploration to exploitation as confidence
builds"; best variant served per segment.

`[SOURCE SAYS — the caveats]` Several figures on the page render as **placeholder zeros**
("0%", "+0%", "Variant A +0% vs baseline"), so only the narrative numbers above are legible.
**The page gives no detail on how the emotional categories were derived or validated, and no
full published list of the taxonomy's dimensions beyond the examples shown.**

`[INFERENCE]` Persado is the only vendor whose disclosed approach is **outcome-anchored**:
the language taxonomy is validated by conversion lift, not by resemblance to a style guide.
That is methodologically the strongest position of any vendor here — and it is also why
their "brand voice" component is a *side constraint* (the Brand Agent) rather than the
metric. **The 96% correlation claim is unverifiable** — no data source, no holdout
description, no definition of what is being correlated. Record it as a marketing claim.
Note also that Persado's "brand voice" check happens **at generation time**, i.e. it is a
generation constraint, not a measurement instrument.

### 4.4 Jasper — Brand Voice / Brand IQ

Source: https://www.jasper.ai/features/brand-voice

`[SOURCE SAYS]` Positioning: "**AI that sounds like you**"; "Unlock the power of AI at scale
by ensuring every output reflects your unique brand voice"; "Automate brand voice management
even as you scale content across brands, audiences, geographies, and languages." Brand IQ
billed as "The first and only AI product that gives marketers complete brand control."
Behaviours: "**Jasper flags instances where the tone is off-brand and provides recommended
adjustments**"; "Prevent brand voice violations before they happen"; a "Brand Voice Preview
window comparing two sample blog posts".

`[SOURCE SAYS]` Named dimensions: only a loose, unquantified set — users can tune "brand
settings **like** voice, tone, style, and visual guidelines". The word "like" signals this is
illustrative, not a schema. **No scored dimensions, no tone axes, no attribute taxonomy, no
confidence or compliance scoring is disclosed.**

`[SOURCE SAYS — the notable absence]` **The page never states how a brand voice gets built.**
No URL scan, document/file upload, sample-content ingestion, **word-count minimum**, required
number of examples, or training/fine-tuning step is mentioned. The only interaction described
is manual: "Easily engage with and fine-tune brand settings." (A separate Brand Compliance
Diagnostic elsewhere on their site does describe "Scan your website and public content" —
but that is not Brand Voice creation.) Several "Learn More" links point to `#`.
Schema markup classifies it as a `SoftwareApplication` on "Web" with a free trial at price
"0" USD.

`[INFERENCE]` **Jasper discloses the least of any vendor examined.** For our purposes the
important negative finding is the **word-count minimum: UNKNOWN**. That is precisely the
number a customer will ask us ("how much of our copy do you need?"), and no competitor
publishes it — see §6 for what the *literature* says, which is the only defensible basis for
our answer.

### 4.5 Writer.com — COULD NOT VERIFY

- `https://writer.com/product/` → **403**.
- `https://support.writer.com/` → returned only the KB landing page: collections are
  "Getting started" (7), "What's new" (1), "WRITER Agent" (11), "Playbooks & skills" (9),
  "Knowledge & connectors" (13), "Administration" (48), "Generating content" (16). Popular
  articles: "What is WRITER?", "WRITER Glossary", "What can WRITER Agent do?", AI Academy
  items. **No article text retrieved.**
- `https://dev.writer.com/home/introduction` → `[SOURCE SAYS]` describes "a full-stack
  platform for building AI agents"; three build paths (no-code agents, Agent Builder,
  API/SDKs); the **Palmyra** model family incl. Palmyra X5 plus domain models for finance,
  healthcare, creative content; external models via AWS Bedrock; **Guardrails** covering
  "content safety, PII protection, and compliance policies"; Observability for usage/cost;
  integrations with LangChain, AWS Strands, Instructor, telemetry "via OpenLLMetry".
  **It names NO style-guide, brand-voice, or terminology-checking API, lists no endpoints,
  and mentions no scoring output** on that page. The page itself advises using the docs index
  "to discover all available pages", so absence here is not evidence of absence overall.

**COULD NOT VERIFY** Writer's brand-voice dimensions or method. `[INFERENCE]` Notable that
Writer's *current* public positioning is agent-platform, not style-checking — the brand-voice
framing may have been de-emphasised. Worth a re-check before any competitive claim.

### 4.6 Frase

Source: https://www.frase.io/

`[SOURCE SAYS]` Named scores: **SEO score** (shown as 88), **GEO score** (79, also a
standalone "GEO Score Checker" tool), **AI visibility / share of voice** (percentage per
domain, e.g. "34% your share" vs 26/22/18), **Agent readiness** (named as a free tool, no
detail), and a **composite draft score** that rises after fixes ("84 → 92 projected after
these fixes"). Third-party: "4.8/5 on G2 & Capterra, 500+ reviews".

`[SOURCE SAYS]` **Brand Voice feature exists**: Frase "**reads your published work and learns
how your team writes**", building "a brand profile from your existing content and voice";
output pitched as sounding like your team rather than "a stock model wearing your logo";
drafts labelled in-product as being in a named client's voice. A "Multilingual" feature
claims "70+ languages, never translated".

`[SOURCE SAYS]` Disclosed methodology: **thin.** Engines covered: ChatGPT, Perplexity,
Claude, Gemini, Google AI. Cadence: "Daily monitoring, with an alert the day your visibility
shifts." Inputs: "live SERP and competitor analysis", first-party visitor questions,
published pages. Scoring basis stated only generally: drafts are "**scored against what
actually ranks and gets cited**". **No weightings, sample sizes, prompt-selection logic,
score ranges, or benchmark sources are published.** The 84→92 figure is explicitly labelled
a projection, and surrounding numbers appear in illustrative mockups with fictional-sounding
brands. Pricing shown: plans "open at $39/mo billed yearly", Professional at "$103/mo",
7-day trial without a card.

`[INFERENCE]` Frase's brand-voice claim is the closest to framing (a)/(b) — **learn a profile
from the brand's own published corpus** — but the profile is used for *generation*, not
reported as a measurement. Their actual scores are SEO/GEO, not voice. `[INFERENCE]` Frase is
better read as a competitor for the *generation* use case than the *measurement* use case.

### 4.7 Semrush / Contentsquare-style tools — NOT EXAMINED

I did not open Semrush or Contentsquare in this session (time went to the primary literature
and the vendors with explicit brand-voice claims). **UNKNOWN** what they claim about voice
measurement. `[INFERENCE]` Based on the Frase pattern, expect SEO/experience analytics with a
brand-voice generation add-on rather than a voice measurement instrument — but that is a
guess and should be checked before any competitive-landscape claim.

### 4.8 The pattern, stated plainly

| Vendor | Dimensions named? | Scoring formula disclosed? | Voice model? | Framing (§5) |
|---|---|---|---|---|
| Acrolinx | Yes — 7 "goals" + 8 check areas | **Partially** — "average of all the goal scores, rounded" (via snippet only) | No — customer-supplied rules | (c) rule compliance |
| Grammarly | Yes — **18 tone labels** | No ("no scoring system is described") | No — subset selection over their taxonomy | (b) classifier + (c) allow/deny |
| Persado | Partially — 5 tagging categories, examples only | No (predictive model; 96% correlation claim unverifiable) | No — brand is a side constraint | outcome-anchored generation |
| Jasper | No — "like voice, tone, style" | No | Undisclosed | (c) flagging, method unknown |
| Writer | COULD NOT VERIFY | COULD NOT VERIFY | COULD NOT VERIFY | — |
| Frase | No (voice); yes for SEO/GEO | No | "learns from published work" | (a)/(b) for generation |
| Semrush / Contentsquare | NOT EXAMINED | NOT EXAMINED | NOT EXAMINED | — |

`[INFERENCE]` **Nobody in this market publishes a validated construct.** The differentiator
available to us is not accuracy — we cannot demonstrate superior accuracy against
undisclosed baselines — it is **transparency and stated uncertainty**. That should be the
product's positioning, and it also happens to be the only honest option.


---

## 5. THE MEASUREMENT PROBLEM: WHAT DOES "ON BRAND VOICE" MEAN?

`[INFERENCE — this whole section is my formalisation.]` No source I opened enumerates these
framings. NN/g licenses the vector-space idea ("a point in the four-dimensional space");
LIWC's LSM module licenses (d) including its One-to-Many mode; Acrolinx instantiates (c);
Grammarly instantiates (b)+(c). But the taxonomy below is mine, and the failure modes are
mine unless a citation is attached.

**The framings are NOT interchangeable.** They answer different questions, need different
inputs, and fail differently. Picking one is the central design decision of the tool, and
the honest answer is probably "three of them, reported separately, never averaged."

### (a) Distance from a brand centroid in feature space

**Question answered:** "How far is this asset from our typical output?"

**Inputs required:**
- A reference corpus of the brand's own on-brand copy — segmented by channel (§3.7).
- A feature vector definition (e.g. the ~118 LIWC-22 variables, or a chosen subset, or
  LIWC + spaCy syntactic features).
- A per-feature standardisation basis. **This is the hidden hard requirement:** raw LIWC
  percentages are not commensurable (`function` mean ≈ 47–59%, `emo_sad` mean well under 1%),
  so Euclidean distance without scaling is dominated by function words. Needs z-scoring
  against *something* — either the brand's own corpus (makes distance relative to internal
  variance) or an external norm corpus (makes distance absolute but imports the norm corpus's
  genre).
- A decision on the distance metric (Euclidean / Mahalanobis / cosine). Mahalanobis is the
  statistically correct choice given LIWC categories are heavily intercorrelated (`Cognition`
  contains `cogproc` contains `insight`… — the hierarchy in Table 2 guarantees collinearity),
  but it needs enough documents to estimate a stable covariance matrix.

**Outputs:** a scalar distance per asset; optionally per-feature contributions (which is
what makes it actionable).

**Failure modes:**
1. **Topic ≠ voice.** The centroid absorbs whatever the brand *talks about*. A pricing page
   and a careers post differ enormously on `money` and `work` while sharing an identical
   voice. Distance will flag the careers post as off-brand. **This is the dominant failure
   mode** and it is why content categories must be excluded or residualised.
2. **Circularity.** The centroid is defined by whatever copy was fed in. If the corpus
   already contains off-brand drift, the tool certifies the drift as the brand.
3. **No zero point / uninterpretable units.** "Distance 2.7" means nothing to a marketer. Any
   threshold is arbitrary unless calibrated against human judgement.
4. **Covariance instability.** Mahalanobis on a small corpus with 118 collinear features is
   numerically unstable (singular or near-singular covariance).
5. **Regression to the mean penalises deliberate range.** Brands legitimately have a voice
   *range* (Atlassian's explicit "dial the trait up/down" model, §1.3). A centroid model
   treats intentional tonal variation as error. Atlassian's own guidance would score badly
   against an Atlassian centroid.
6. **Length sensitivity.** LIWC percentages have variance inversely related to word count;
   short assets sit further from any centroid purely as an artefact. See §6.

**Verdict `[INFERENCE]`:** viable *only* with (i) content categories excluded, (ii) channel
stratification, (iii) per-feature contributions shown, (iv) thresholds calibrated against
human ratings. Without all four it produces confident nonsense.

### (b) Classification against a trained brand classifier

**Question answered:** "Would a model that has learned our voice recognise this as ours?"

**Inputs required:** a labelled corpus — the brand's copy as positive class, and a
*negative* class. **The negative class is the hard problem, and it is usually glossed over.**
Options: competitor copy (then the classifier learns industry/product differences),
same-industry generic copy, or random web text (then the task is trivially easy and the
classifier learns topic). A held-out test set. Feature representation + classifier choice.

**Outputs:** a probability/confidence that the text is brand-authored; with a linear model,
per-feature weights.

**Failure modes:**
1. **Learns topic, not voice — worse here than in (a),** because a discriminative model will
   greedily seize on the highest-signal features, which are almost always brand-name mentions,
   product nouns, and domain terms. A brand classifier that hits 97% accuracy has almost
   certainly learned the company's product vocabulary. **Mitigation is mandatory:** strip
   named entities and brand/product terms, and restrict to function words + syntactic
   features (which is what stylometry does deliberately, §6).
2. **High accuracy is not evidence of construct validity.** It is evidence of separability.
   These are different claims, and the first is routinely reported as if it were the second.
3. **Confidence is not "on-brandness."** A classifier's probability reflects distance from
   the decision boundary under its own feature basis, not degree of brand fit. Presenting it
   as a 0–100 "brand voice score" is a category error.
4. **Cannot score novel copy for a new brand** (cold start: no positive class).
5. **Negative-class leakage defines the metric.** Change the competitor set and every score
   changes. The number is not a property of the asset.
6. **Adversarial degradation** — this is where §3.12's Goodhart warning bites hardest, since
   a differentiable score invites optimisation.

**Verdict `[INFERENCE]`:** useful as a *diagnostic* ("is our voice even distinguishable?" — a
classifier that can't beat chance on function words alone is real evidence that a brand has
no distinctive voice), and dangerous as a *score*.

### (c) Rule / guideline compliance checking

**Question answered:** "Does this asset violate our documented rules?"

**Inputs required:** an explicit, machine-checkable rule set. Real examples that exist today
from §1: Polaris's "use contractions", "7th grade reading level", "'add apps' not 'you can
add apps'"; Mailchimp's "active over passive voice", "positive over negative phrasing";
Atlassian's "use the same vocabulary across all messaging". Plus terminology lists.
**This is Acrolinx's model** (§4.1): customer-supplied "style guides, terminology sets, and
rules", scored as the mean of per-goal scores.

**Outputs:** violation list with locations; per-goal score; optionally a mean.

**Failure modes:**
1. **Only covers what is writable as a rule.** "Our humor is dry" (Mailchimp) and
   "Practical, with a wink" (Atlassian) are not expressible as rules. The most
   brand-distinctive attributes are precisely the unruleable ones.
2. **Measures quality, not identity.** Nearly every guide wants clarity and concision
   (§1.9) — so compliance scores converge across brands and **do not differentiate**.
3. **Requires a guideline to exist.** Polaris explicitly declines to publish tone dimensions
   (§1.4); many brands have nothing. And design-system voice ≠ marketing brand voice
   (§1.3, Atlassian's own note).
4. **Averaging over goals is arbitrary** — Acrolinx's disclosed formula is an unweighted mean
   over whatever goals happen to be configured, so the score changes when configuration
   changes, not when the writing changes.
5. **Rules become the target.** Passive-voice avoidance drives writers to worse sentences that
   pass the check.
6. **False positives on legitimate exceptions** (Polaris's own punctuation rule already has
   stated exceptions).

**Verdict `[INFERENCE]`:** the highest-precision, lowest-ambition framing. It genuinely
works, is genuinely useful, and genuinely does not measure brand voice. It should be a
*separate panel* in the tool, labelled "guideline compliance", never folded into a voice
score.

### (d) Language Style Matching to a reference corpus

**Question answered:** "How similar is this asset's function-word profile to our reference
corpus (or to our audience's language)?"

**Inputs required:** the asset; a reference corpus (brand corpus, or audience corpus, or a
specific competitor); the 9 LSM function-word categories. **Note: I could not verify the
exact 9 categories or the formula in this session — the liwc.app formula is an image and
Ireland & Pennebaker (2010) is paywalled (§3.8). Get these before implementing.** The
0.0001 denominator guard is documented.

**Outputs:** a bounded similarity score per category, averaged to a composite. LIWC-22
supports **One-to-Many mode** — one text vs the weighted-average language of the rest of the
group — which is *exactly* the "is this asset on brand?" shape (§3.8).

**Failure modes — and these are the best-documented failure modes of any framing here,
because Ireland & Pennebaker report them themselves:**
1. **`[SOURCE SAYS — Ireland & Pennebaker 2010 abstract]` "Judges' ratings of
   excerpt-response similarity were related to content matching but not function word
   matching, as indexed by LSM."** → LSM does not track *perceived* stylistic similarity.
   For a tool whose users are humans saying "this doesn't sound like us", this is a direct
   validity threat.
2. **`[SOURCE SAYS — same]` "participants were not able to intentionally increase style or
   content matching."** → not actionable by human writers. A recommendation to "raise LSM"
   cannot be followed.
3. **Function words are topic-insensitive — which is the strength AND the ceiling.** LSM
   won't be fooled by topic (unlike (a) and (b)), but it also cannot see anything about
   warmth, humour, or enthusiasm, which live largely in content words.
4. **Symmetric and unsigned.** LSM says "different", not "too formal" or "too stiff". No
   direction, so no diagnosis.
5. **Ceiling compression.** Function-word rates are high and relatively stable across
   English text, so LSM scores cluster high (`[INFERENCE]` — I did not verify the empirical
   distribution) and small differences may be hard to interpret.
6. **Word-count sensitivity** — the 0.0001 guard exists precisely because short texts can
   have zero counts in a category.

**Verdict `[INFERENCE]`:** **the best-grounded framing here, and the one whose limits are
best documented.** It has a named metric, a published reliability claim ("internally
consistent and reliable across writing tasks"), vendor tooling, a One-to-Many mode built for
our exact question — and a published finding that humans don't perceive what it measures.
Ship it, and ship the caveat with it. Its strongest use is the **audience-relative** one,
which is where Mälär et al. (§2.3) provides theoretical support: congruence with the
audience predicts attachment.

### (e) Drift monitoring over time

**Question answered:** "Has our voice changed, and when?"

**Inputs required:** a longitudinal, **timestamped** corpus with **stable channel/genre
composition**. A within-brand baseline window. A change-detection method.

**Outputs:** per-feature time series; changepoints; drift magnitude and direction.

**Failure modes:**
1. **Composition change masquerades as voice change.** If the brand published more support
   docs this quarter and fewer blog posts, every metric moves. **This is the dominant failure
   mode.** Requires per-channel series, or explicit reweighting.
2. **Confounded with product, market, and season.** A crisis, a launch, or a pricing change
   moves language for reasons that are not voice.
3. **Multiple comparisons.** 118 LIWC variables × many time windows manufactures
   "significant" changepoints. Needs correction or a pre-registered small feature set.
4. **Author turnover.** Voice drift and staff turnover are the same signal.
5. **No ground truth for "drift is bad."** Brands intentionally reposition.

**Verdict `[INFERENCE]`:** **the most defensible framing, and the most under-sold.** It
requires *no* absolute construct validity — a within-brand, within-channel comparison over
time only needs the metric to be *reliable*, not *valid*. It answers a question a marketer
actually has. And every threat is a design constraint we can meet. `[INFERENCE]` If I had to
pick one framing for a v1, it would be this one.

### (f) Differentiation from competitors

**Question answered:** "Do we sound different from our competitors, and on what?"

**Inputs required:** brand corpus + ≥1 competitor corpus, **matched on channel and content
type** (comparing our blog to their support docs measures nothing). A feature set.
A significance/effect-size procedure for between-corpus differences.

**Outputs:** per-feature differences with effect sizes; a ranked "what makes us distinctive"
list; a positioning map.

**Failure modes:**
1. **Category confound.** Kronrod & Danziger (§3.6) show hedonic vs utilitarian category
   *itself* drives figurative language use. Cross-category "voice" comparisons partly measure
   category. Same-category comparison is mandatory.
2. **Corpus non-comparability** is nearly always violated in practice — competitor corpora are
   whatever was scrapeable.
3. **Differentiation ≠ desirability.** Being the only brand using long sentences is a
   difference, not an advantage. The tool must not imply otherwise.
4. **Sample-size asymmetry** — a big brand's 500-doc corpus vs a small one's 20 docs produces
   spurious "differences" in variance-sensitive features.
5. **Multiple comparisons** again, across 118 features × N competitors.
6. **Scraping bias** — public web copy over-represents SEO content and under-represents
   product UI and email, which is where voice is most controlled.

**Verdict `[INFERENCE]`:** high perceived value to marketers, high methodological risk. Safe
only with same-category, channel-matched corpora and effect sizes reported with CIs.

### 5.1 Cross-cutting: what "on brand voice" means depends on the framing, and the framings disagree

`[INFERENCE]` The same asset can be simultaneously:
- **near the centroid** (a) — typical of us,
- **classified as ours** (b) — recognisably us,
- **non-compliant** (c) — breaks a documented rule,
- **low LSM** (d) — function-word profile unlike the corpus,
- **on-trend** (e) — consistent with where we've been heading,
- **undifferentiated** (f) — indistinguishable from a competitor.

These are not inconsistent measurements of one thing; they are **six different things**.
A single "Brand Voice Score" that averages them is not a measurement — it is a weighted
opinion with the weights hidden. **Recommendation: never produce one.** Report the framings
separately and name the question each answers.

---

## 6. HOW MUCH TEXT IS NEEDED, AND HOW STABLE ARE STYLOMETRIC PROFILES?

This is the question a customer will ask first, and it is the one question where there is
genuinely good published evidence — from stylometry, not from marketing.

### 6.1 Eder (2015) — the best empirical answer, read in full

**Citation.** Maciej Eder, "Does size matter? Authorship attribution, small samples, big
problem," *Digital Scholarship in the Humanities* **30**(2), **167–182** (2015; first
published online 14 November 2013). DOI `10.1093/llc/fqt066`. OpenAlex: **200 citations**,
no OA at the publisher.
**Read the author's own preprint in full** (title there reads "short samples"):
https://github.com/computationalstylistics/preprints/blob/master/Eder_Does_size_matter.pdf
(raw: https://raw.githubusercontent.com/computationalstylistics/preprints/master/Eder_Does_size_matter.pdf)
Local copy extracted to `/tmp/eder.txt` (767 lines).

`[SOURCE SAYS — abstract]` "Depending on the corpus used, **the minimal sample length varied
from 2,500 words (Latin prose) to 5,000 or so words (in most cases, including English,
German, Polish and Hungarian novels)**... **the minimal amount of textual data needed for
reliable authorship attribution turned out to be method-independent.**"

`[SOURCE SAYS — results, p. 5 of preprint]` On the English novel corpus: the learning curve
"climbing up very quickly, tends to stabilize at a certain point, which indicates the minimal
sample size for the best attributing rate... it becomes quite obvious that **samples shorter
than 5,000 words provide a poor 'guessing', because they can be immensely affected by random
noise. Below the size of 3,000 words, the obtained results are simply disastrous (more than
60% of false attributions for 1,000-word samples may serve as a convincing caveat).**"

`[SOURCE SAYS]` **"The critical point of attributive saturation could be found at about
5,000 words per sample in most of the corpora analyzed** (and no significant difference
between inflected and non-inflected languages could be observed)." Exception: Latin prose
saturated at **~2,500 words**. English epic poetry appeared to need 3,000 but had scattered
very-poor outliers, so shorter than 5,000 words "might bring about a risk of severe
misclassification."

`[SOURCE SAYS — the upper bound, which is equally useful]` "the 'guessing' scores for each
corpus analyzed also seem to show that **effectiveness would not increase in samples
exceeding 15,000 words.** This is also a valuable observation, suggesting that **there are
limits to Hoover's statement that 'for statistical analysis, the longer the text the
better'** (Hoover, 2001)."

`[SOURCE SAYS — method-independence, §7 Evaluation]` Cross-checks with **SVM** and **k-NN**
on 200 MFWs, and with **character 3-grams, character 4-grams, and POS-tag 3-grams**, followed
by **100-fold cross-validation**: "It turns out that SVM indeed outperforms other methods,
Delta being an undisputed runner-up... Despite the differences between particular classifiers,
**the shapes of the 'learning curves' remain stable. This shows that the short sample problem
cannot be easily by-passed by switching to sophisticated machine-learning algorithms.**"

`[SOURCE SAYS — the sampling surprise, directly useful to us]` "contrary to common sense,
**randomly excerpted 'bags of words' turned to be much more effective than the classical
solution, i.e. using original sequences of words ('passages') of desired size.**"
`[INFERENCE]` Implication for us: when we need a fixed-size sample of a brand's corpus,
**randomly sampling words/sentences across the whole corpus beats taking one contiguous
block** — because a contiguous block inherits local topical idiosyncrasy. This is a concrete,
free improvement to our sampling design.

`[SOURCE SAYS — evaluation scale]` The evaluation involved "dozens of tests involving some
2 million iterations and almost 100 million single 'guesses'." Sample sizes tested: "500, 600,
700, ..., 20,000 words". For each sample size, training texts were chosen randomly (one per
author) in **100 independent iterations**. Corpora: 63/64/66/69/72/94 texts respectively
across English, Hungarian, German, Polish novels, Ancient Greek prose, Latin prose, plus
English and Latin epic poetry.

`[SOURCE SAYS — the prior literature Eder is correcting, all quoted in his intro]`
- Craig (2004: 287) — an analysed text should be "long".
- **Holmes et al. (2001: 406)** — "for stylometric reliability **the minimum sample size
  allowed is 1,000 words**".
- **Burrows (2002: 276)** — "with texts of **1,500 words or more**, the Delta procedure is
  effective enough to serve as a direct guide to likely authorship".
- Eder's assessment: "Those statements, however, have not been followed by thorough empirical
  investigation. Additionally, many otherwise successful attribution studies do not obey even
  the assumed limit of 1,000 words per sample."

**`[INFERENCE]` The number to quote to customers.** The defensible statement is:
**≈5,000 words per unit of comparison for a stable stylometric profile; below 3,000 words
results are unreliable; above ~15,000 words there is no further gain.** Caveats that must
travel with it: (i) this is *authorship attribution on literary prose*, not brand voice on
marketing copy; (ii) transfer is `[INFERENCE]` — marketing copy is more formulaic and more
multi-authored than novels, which could push the requirement either way; (iii) the finding is
about *identifying* an author, which is framing (b); it does not directly license a threshold
for (a), (d), (e) or (f).

**Related Eder work worth knowing** (not read in full):
- Eder, "Mind your corpus: systematic errors in authorship attribution," *Literary and
  Linguistic Computing* **28**(4), **603–614** (2013), DOI `10.1093/llc/fqt039`. OpenAlex:
  61 citations, no OA. Title alone is the relevant warning.
- Eder & Rybicki, "Do birds of a feather really flock together, or how to choose training
  samples for authorship attribution," *LLC* **28**(2), **229–236** (2012),
  DOI `10.1093/llc/fqs036` — i.e. **training-set choice matters**, relevant to framing (b)'s
  negative-class problem.

### 6.2 Grieve (2007) — which features actually carry authorial signal

**Citation.** Jack Grieve, "Quantitative Authorship Attribution: An Evaluation of
Techniques," *Literary and Linguistic Computing* **22**(3), **251–270** (2007).
DOI `10.1093/llc/fqm020`. OpenAlex: **431 citations**; OA location listed as
`https://lirias.kuleuven.be/handle/123456789/331335` — **that URL returned a JS-only
Primo discovery shell for me, so I read only the abstract via OpenAlex.**

`[SOURCE SAYS — abstract verbatim, via OpenAlex]` "Over the past three centuries, many types
of textual measurements have been proposed, but never before have the majority of these
measurements been tested on the same dataset... This article presents the results of a
comparison of **thirty-nine different types of textual measurements** commonly used in
attribution studies, in order to determine which are the best indicators of authorship. Based
on the results of these tests, **a more accurate approach to quantitative authorship
attribution is proposed, which involves the analysis of many different textual
measurements.**"

**COULD NOT VERIFY:** *which* of the 39 measurement types performed best. That is the part I
actually wanted, and it is in the full text. **UNKNOWN.** Recorded as an acquisition target.
`[SOURCE SAYS]` The one thing the abstract does establish is the paper's conclusion that
**combining many measurement types outperforms any single one** — which supports a
multi-feature vector over a single index, and is consistent with Eder's method-independence
finding.

### 6.3 Stability / instability evidence from the LOCAL corpus

**Aaker's stability evidence (survey-side, §2.1)** is the cleanest stability data I have,
though it is about the *scale*, not about text: test–retest over **two months** averaged
**r = .80** across 45 traits (range .49–.90); per-factor .74–.77; factor congruence across
demographic subsamples **.92–.95**. `[INFERENCE]` This sets a *ceiling expectation*: even a
carefully-built survey instrument for brand personality only reaches ~.80 two-month
stability. A text-derived voice profile should not be expected to be more stable than the
construct it targets.

**LIWC-22's own reliability figures** — from
`extracted/LIWC-22Manual-DevelopmentandPsychometrics.txt`,
Table 2 (lines 432–573). `[SOURCE SAYS]` The manual reports both Cronbach's α and KR-20, and
explicitly warns (lines 423–428) that "the traditional Cronbach's α method, calculated from
relative word frequencies, **tends to sorely underestimate reliability** in language
categories due the highly variable base rates of word usage... **The Kuder–Richardson Formula
20 should generally be considered to be a more 'true' approximation** of each category's true
internal consistency." Footnote (lines 569–573): all alphas computed on **15,000 texts** from
the Test Kitchen corpus, and readers are told to "focus primarily on the Kuder–Richardson
Formula 20 (KR-20) values."

Selected KR-20 values relevant to us (α in parentheses, to show the gap):
`function` .99 (.28); `pronoun` .97 (.43); `i` .85 (.49); `we` .78 (.43); `you` .82 (.37);
`article` **.61 (.12)** ← the weakest function-word category; `prep` .95 (.16);
`auxverb` .97 (.44); `adverb` .97 (.63); `conj` .89 (.11); `negate` .92 (.49);
`tone_pos` .98 (.61); `tone_neg` .98 (.62); `emo_anx` .80; `emo_anger` .82; `emo_sad` .80;
`polite` .87 (.58); `prosocial` .89 (.49); `certitude` .88 (.22); `allnone` .88 (.37);
`focuspast` .98 (.71); `focuspresent` .96 (.60); `focusfuture` .92 (.32);
`netspeak` .96 (.73); `swear` .93 (.79); `memory` **.64 (.23)**; `wellness` **.57 (.31)**;
`mental` **.63 (.40)**; `fulfill` **.68 (.04)**; `lack` **.65 (.03)**; `filler` **.61 (.23)**.

`[INFERENCE]` Practical rule: **do not build a brand-voice dimension on any category with
KR-20 below ~.75.** That rules out `article` (.61) — which is unfortunate, because articles
are a classic formality marker — and rules out `memory`, `wellness`, `mental`, `fulfill`,
`lack`, `filler`, `nonflu` (.74), `reward` (.74), `assent` (.72), `substances` (.72),
`friend` (.75 borderline), `they` (.69).

**The genre-dependence evidence — the most operationally important table in the manual.**
`[SOURCE SAYS — lines 626–636]` "The base rate of word use varies considerably depending on
what people are talking about and the context of their communication... Transcribed daily
conversations, for example, typically have much shorter and common words, more positive
emotion words, and far more I-words (e.g., I. me, my) than New York Times articles.
**In fact, every corpus in Table 3 has its own unique linguistic fingerprint. This is
particularly apparent when looking at the four summary variables and function word
categories.**"

`[SOURCE SAYS — Table 3, lines 647–665]` Means (SDs) across genres, N=1,000 texts each:

| Variable | Twitter | Conversation | Blogs | NYT |
|---|---|---|---|---|
| Word count | 4442.1 (2858.2) | 613.7 (495.2) | 2144.4 (1919.6) | 744.1 (493.6) |
| **Analytic** | 42.86 (27.48) | **11.03** (9.27) | 38.70 (23.20) | **87.62** (12.41) |
| **Clout** | 49.10 (28.36) | 61.01 (21.01) | **29.99** (23.45) | 53.90 (17.59) |
| **Authentic** | 52.33 (25.58) | 55.20 (22.44) | **68.08** (23.50) | **28.90** (19.61) |
| **Tone** | **68.00** (26.36) | 63.88 (24.51) | 44.99 (20.48) | **37.08** (22.30) |
| Words/sentence | 30.79 (100.62) | 5.77 (2.20) | 14.27 (6.03) | 19.88 (6.21) |
| Big words | 15.98 (5.63) | 11.34 (2.80) | 14.19 (4.21) | **24.77** (4.54) |
| Dictionary words | 83.53 | 93.60 | 88.30 | 80.34 |
| function | 47.45 (8.39) | 58.68 (4.16) | 56.62 (6.52) | 46.75 (5.33) |
| pronoun | 15.38 (5.17) | 17.54 (2.77) | 16.28 (4.03) | **7.65** (3.20) |
| ppron | 11.10 (4.16) | 9.77 (2.39) | 11.04 (3.35) | **4.15** (2.65) |

**`[INFERENCE]` This table alone justifies the single hardest design constraint on the tool:
Analytic ranges 11 → 88 and Tone ranges 37 → 68 *across genres, with no brand involved at
all*. The genre effect is far larger than any plausible brand effect. Therefore: NEVER
compare across channels without stratification, and never report an absolute Analytic/Tone
value as a brand property.** The manual's own words — "every corpus... has its own unique
linguistic fingerprint" — are the citation for this.

`[SOURCE SAYS — lines 617–619]` Coverage: "the LIWC-22 dictionary captures, on average,
between **80% and 90%** of all words people use."

`[SOURCE SAYS — Test Kitchen construction, lines 350 and 1544–1559]` For corpus inclusion,
"files had to have a **minimum of 100 words**", and they "selected 1,000 text samples with a
minimum of 100 words. For any texts with more than 10,000 [words]..." (truncation applied).
`[INFERENCE]` **LIWC's own developers used a 100-word floor for corpus construction.** That
is the closest thing to a vendor-endorsed minimum in the manual — but note it is a *corpus
construction* criterion, not a stated analysis minimum, and it is *far* below Eder's 3,000–
5,000. **Reconcile: 100 words may be enough to compute a number; ~5,000 is what's needed for
that number to identify anything.** Report both, and never let a per-asset score on a 60-word
push notification look as trustworthy as a corpus-level profile.

`[SOURCE SAYS — liwc.app/help/liwc]` The vendor's help page warns that **short texts may not
yield summary scores at all**: a text of one word "does not contain enough content to
determine its level of analytic thinking or authenticity." It also confirms most variables are
percentages of total words, with **WC, WPS, and the four summary measures** as exceptions, and
that **the four summary measures are percentiles from 1 to 99 with proprietary algorithms.**
`[SOURCE SAYS — local manual, lines 305–311]` "**The summary variables are the only
non-transparent dimensions in the LIWC-22 output.**" Provenance: Analytic (Pennebaker et al.,
2014), Clout (Kacewicz et al., 2014), Authentic (M. L. Newman et al., 2003), Tone
(Cohn et al., 2004); "measures are calculated, then converted to percentiles based on
standardized scores from large comparison corpora."

**`[INFERENCE]` Consequence: the four summary variables cannot be reimplemented from the
manual, and their percentile basis is an external norm corpus we do not control.** Using them
for brand comparison means importing that corpus's genre composition into every score.

### 6.4 The Tausczik & Pennebaker (2010) reliability caveat on LIWC↔construct correlations

`[SOURCE SAYS — local manual, lines 590–599]` "In the dozens of studies from our own labs,
**correlations between LIWC affect or emotion categories from texts people write and their
self-reports of the relevant affective feelings typically range from .05 to .40, averaging
around ~.15 to ~.20.** The correlations between judges' ratings of people's writing samples
and the LIWC scores of the authors' writing samples are typically a bit higher, in the
**.15 to .30** range... We find slightly higher correlations among self-reports, judges'
ratings, and LIWC for cognitive and social processes."

`[SOURCE SAYS — lines 600–612]` "One should **not** necessarily expect self-report
questionnaires and LIWC scores of the same constructs to correlate strongly or, in some
cases, **even at all.**"

**`[INFERENCE]` This is the single most important number in the entire project.** LIWC-to-
perceived-construct correlations run **r ≈ .15–.30**, i.e. **2–9% of variance explained.**
Compare: Packard & Berger's *concreteness* measure correlated with blind human judges at
**r = 0.71** (§3.2) — because concreteness is a property of words, whereas "sincerity" is a
property of minds. **Design implication: prefer constructs that are lexically instantiated
(concreteness, formality, tense, politeness markers) over constructs that are inferred
psychological states (sincerity, authenticity, warmth).** The first kind validates at .7;
the second at .2.

---

## 7. CANDIDATE BRAND VOICE DIMENSIONS AND THEIR LINGUISTIC CORRELATES

**How to read the evidence column.** I have been deliberately stingy. "EMPIRICAL" means a
source I actually opened reports a quantitative link between *that linguistic feature* and
*that construct or a close proxy*. Note what EMPIRICAL does **not** mean: it does **not**
mean the link was established on *brand* text, or that the construct was a *brand voice*
attribute. Almost none of the empirical work is on brand copy. Every row is therefore at
least one transfer step away from our use case, and I mark the transfer.

**Primary empirical source for the LIWC↔construct rows:** the Appendix to
Tausczik & Pennebaker (2010), "Summary Table Linking LIWC Word Categories to Published
Research Studies," at `extracted/TausczikPennebaker2010.txt`
**lines 700–830**. That appendix lists, per category, "Psychological Correlates" plus numbered
references to published articles. I cite it as `T&P App.` with the line number. **Caveat I
want on the record: the appendix gives correlate *labels* and reference *numbers*, not effect
sizes.** So "EMPIRICAL" for those rows means "the correlate is asserted in a peer-reviewed
review with citations attached", not "I verified an effect size". Where I could get an actual
number (Packard & Berger, Eder, Berger & Milkman, Ireland & Pennebaker) I say so explicitly.

### 7.1 The dimensions

Derived from the §1.9 convergence analysis. Eight dimensions, split into ones that
*differentiate* brands and ones that are *quality* attributes shared by all brands.

**Differentiating (identity):** Formality, Warmth, Enthusiasm/Energy, Humour/Playfulness,
Authority/Confidence, Respectfulness/Deference.
**Quality (shared, do not differentiate — measure but label separately):**
Clarity/Plainness, Directness/Concision.

### 7.2 The mapping table

| # | Dimension | LIWC-22 categories | spaCy-derivable features | Evidence |
|---|---|---|---|---|
| 1 | **Formality** (NN/g axis 1; Mailchimp "usually informal"; Polaris contractions) | `Analytic` (summary); `BigWords`; `WPS`; `function`; `ppron`; `i`; `you`; `netspeak`; `swear`; `assent`; `nonflu`; `filler`; `Conversation`; `Dic` | contraction rate (`token.text` matches `n't`/`'re`/`'ll`/`'ve`/`'m`/`'s` as `PART`/`AUX`); mean sentence length; subordinate-clause depth (`advcl`,`ccomp`,`xcomp` per sentence); nominalisation rate (suffix `-tion/-ment/-ness/-ity` on `NOUN`); type–token ratio; punctuation profile (`!`, `?`, `…`); ALL-CAPS token rate; emoji rate | **EMPIRICAL (strong, but for *genre* not *brand*).** LIWC-22 manual Table 3 (lines 647–665): `Analytic` = 11.03 in conversation vs **87.62** in NYT; `BigWords` 11.34 vs 24.77; `Dic` 93.60 vs 80.34; `pronoun` 17.54 vs 7.65. Manual lines 632–636: "every corpus in Table 3 has its own unique linguistic fingerprint." T&P App. (line 708): "Dictionary words → Informal, nontechnical language"; (711) "Words >6 letters → Education, social class"; (714) "Total pronouns → Informal, personal"; (738) "Auxiliary verbs → Informal, passive voice"; (751) "Swear words → Informal, aggression"; (824) "Fillers → Informal, Unprepared". T&P line 689: "some of the most striking cultural differences in language — such as markers of politeness, **formality**, and social closeness — are inherent in function words rather than content words." **Transfer step:** genre formality → brand formality. `[INFERENCE]` |
| 2 | **Warmth / Personableness** (Mailchimp "genuine… familiar, warm, and accessible"; Polaris "sounding human") | `polite`; `prosocial`; `socbehav`; `Social`; `socrefs`; `you`; `we`; `affiliation`; `emo_pos`; `tone_pos`; `comm` | 2nd-person pronoun rate; direct-address vocatives; imperative-with-please patterns (`Matcher`); greeting/closing detection; question rate (`?` + `advmod` wh-words) | **PARTIAL EMPIRICAL, weak.** T&P App.: (714) pronouns → "Informal, personal"; (720) `we` → "socially connected to group (sometimes)"; (723) `you` → "Social, elevated status"; (752) Social processes → "Social concerns, social support". LIWC-22 `polite` KR-20 .87, `prosocial` .89 — reliable *as measurements*. **BUT:** manual lines 590–599 — LIWC↔self-report correlations for affect run **r ≈ .15–.30**. And `[SOURCE SAYS — 2503.05992v2 §5.5.1]` LIWC scores "This is not good" as positive emotion. **The FACE-VALID→EMPIRICAL gap is largest on this row.** Note "(sometimes)" is T&P's own hedge on `we`. |
| 3 | **Enthusiasm / Energy** (NN/g axis 4 "matter-of-fact vs enthusiastic"; Atlassian "Bold"/"Optimistic") | `Tone` (summary); `tone_pos`; `emo_pos`; `Affect`; `certitude`; `reward`; `focusfuture`; `allnone` | exclamation-mark rate; intensifier adverb rate (`advmod` + amplifier list); superlative rate (`JJS`,`RBS`); imperative-mood rate (sentence-initial `VB` as `ROOT`); average sentence length (short = punchy) | **EMPIRICAL but MIS-CITED IN PRACTICE — read carefully.** Berger & Milkman (2012), *JMR* 49(2):192–205, **3,114 citations**, on all NYT articles over three months: "positive content is more viral than negative content, **but the relationship between emotion and social transmission is more complex than valence alone. Virality is partially driven by physiological arousal.** Content that evokes **high-arousal** positive (awe) or negative (anger or anxiety) emotions is more viral. Content that evokes **low-arousal**… emotions (e.g., sadness) is less viral." → **The validated construct is AROUSAL, and LIWC-22 has no arousal dimension.** `emo_anx`/`emo_anger` are high-arousal, `emo_sad` low-arousal, but `tone_pos` conflates arousal levels. **Using `Tone` and citing Berger & Milkman is a misattribution.** Also: manual Table 3 shows `Tone` = 68.00 (Twitter) vs 37.08 (NYT) — genre swamps brand. **Exclamation marks, intensifiers, superlatives, imperatives: FACE-VALID ONLY.** |
| 4 | **Humour / Playfulness** (NN/g axis 2; Mailchimp "Our humor is dry"; Atlassian "with a wink") | *(no adequate LIWC-22 category exists)* — closest weak proxies: `netspeak`, `leisure`, `swear`, `Conversation` | *(nothing adequate)* — weak proxies: emoji/`lol`-class token rate, rhetorical-question rate, pun/alliteration heuristics | **NO EMPIRICAL SUPPORT. FACE-VALID AT BEST, and I recommend NOT SHIPPING THIS DIMENSION.** Three independent reasons: (i) NN/g themselves measured only the *attempt* at humour, "not whether jokes succeeded"; (ii) Kronrod & Danziger (2013) *JCR* 40(4):726–739 establish that figurative-language effects are **moderated by hedonic vs utilitarian category**, so any figurativeness score partly measures product category — and **I COULD NOT VERIFY how they detected figurative language computationally**; (iii) metaphor/irony detection is not something LIWC does and is hard in spaCy. `[INFERENCE]` Claiming to measure humour would be the tool's most likely source of embarrassing output. Mailchimp's own "dry, straight-faced, subtle" humour is, by construction, *lexically invisible*. |
| 5 | **Authority / Confidence** (Atlassian "like an expert"; Mailchimp "translators", "smart") | `Clout` (summary); `we`; `i` (inverse); `certitude`; `allnone`; `tentat` (inverse); `discrep` (inverse); `power`; `achieve`; `focuspresent` | hedge-phrase rate (`Matcher`: "may","might","we think","perhaps"); modal-verb distribution (`MD` lemma classes); passive-voice rate (`nsubj:pass`/`aux:pass`); explicit-endorsement patterns ("we recommend" vs "we like"); present- vs past-tense ratio (`token.morph` `Tense`) | **EMPIRICAL, and the best-supported row after formality.** (a) Status↔pronouns: T&P lines 419–433 — "Across **five studies** in which status was either experimentally manipulated, determined by partner ratings, or based on existing titles, **increased use of first-person plural was a good predictor of higher status, and in four of the studies increased use of first-person singular was a good predictor of lower status** (Kacewicz et al., 2009)"; Sexton & Helmreich (2000) flight crews: greater `we` correlated with higher rank, and "**Higher-ranked crew members asked fewer questions**." T&P App. (717) `i` → "Honest, depressed, **low status**"; (720) `we` → "Detached, **high status**"; (723) `you` → "Social, **elevated status**". Kacewicz et al. (2014) is LIWC-22's own cited basis for `Clout` (manual line 306). (b) **Verb tense → persuasion via certainty:** Packard, Berger & Boghrati (2023) *JCR* 50(3):645–660 — NLP of "**over 500,000 online reviews**" shows more present tense → "seen as more helpful and useful"; experiments show shifting past→present increases persuasion because it signals the communicator is "**more certain**". (c) **Explicit vs implicit endorsement → persuasion:** Packard & Berger (2017) *JMR* 54(4):572–588, five studies incl. textual analysis of "**more than 1,000 online reviews**": explicit ("I recommend it") beats implicit ("I liked it") on persuasion and purchase intent. **Transfer steps:** (a) is interpersonal status, not brand authority; (b) and (c) are consumer reviews, not brand copy. Hedge-rate and modal-distribution features: **FACE-VALID ONLY.** |
| 6 | **Respectfulness / Deference** (NN/g axis 3; Mailchimp "never condescending or exclusive") | `polite`; `moral`; `conflict` (inverse); `swear` (inverse); `certitude` (inverse) | imperative rate (bare imperatives read as commanding); "please"/"sorry"/"thank you" patterns; second-person imperative vs modal-request ratio ("do X" vs "you can X" — Polaris's own do/don't) | **FACE-VALID ONLY for the *dimension*. Weak partial support for the *features*:** T&P line 689 names politeness as a function-word-borne phenomenon; LIWC `polite` KR-20 = .87 (reliable). **But nothing I opened links politeness markers to perceived respectfulness in brand copy, and NN/g's own axis is about irreverence toward the *subject matter*, not toward the reader** — "not usually intentionally irreverent or offensive to the reader." `[INFERENCE]` That means the NN/g construct is about *stance toward topic*, which none of these features measure. **This row is the weakest-justified of the six identity dimensions.** |
| 7 | **Clarity / Plainness** *(quality, not identity)* (Mailchimp "plainspoken… clarity above all"; Polaris "plain language", Grade 7) | `BigWords` (inverse); `Dic`; `WPS` (inverse); `Analytic`; `cogproc`; `differ`; `conj`; `prep` | Flesch–Kincaid / Grade-level (syllable counts + WPS); mean dependency-tree depth; clauses per sentence; passive-voice rate; jargon rate vs a domain wordlist; **concreteness score via Brysbaert et al. (2014) or Paetzold & Specia (2016) — NOT a LIWC feature** | **EMPIRICAL — the strongest row in the table, but only for concreteness.** Packard & Berger (2020) *JCR* 47(5):787–806: concreteness measured by averaging **Paetzold & Specia (2016)** word ratings ("over 85,000 modern English words on a continuous scale of 100–700"), stop words excluded, averaged per turn then per speaker; robustness-checked against **Brysbaert et al. (2014)**. **Validated against three hypothesis-blind human judges: ICC(2,3) = 0.86, and automated↔human r = 0.71, p < .001.** Outcome: 1-SD concreteness ↑ → satisfaction ↑ ~9%, spending ↑ ≥13% (b = 0.17, SE 0.07, t = 2.36, p = .019 base; b = 0.12–0.13, p = .026 with 50+ controls). Mechanism = **perceived listening**; mimicry, fluency, truth, typicality, memorability all ruled out as mediators. **Note LIWC was used only as CONTROLS in that paper, not as the focal measure.** Complexity features have separate support: T&P lines 530–543 — exclusion words and conjunctions operationalise Tetlock's differentiation/integration; "Prepositions… cognitive mechanisms… and words greater than six letters are all also indicative of more complex language". Readability formulae themselves: **FACE-VALID ONLY** (I verified no source linking Grade level to brand perception). |
| 8 | **Directness / Concision** *(quality, not identity)* (Atlassian "get to the point"; Polaris "Keep it lean") | `WPS` (inverse); `WC`; `function` (inverse); `prep` (inverse); `auxverb` (inverse); `Analytic` | words per sentence; passive-voice rate; expletive-construction rate ("there is/it is" — `expl` dep); pre-modifier chain length; hedge count; the Polaris rule literally ("add apps" not "you can add apps") | **FACE-VALID ONLY for the dimension.** Related empirical anchors exist but do not measure concision: T&P App. (704) "Word count → Talkativeness, verbal fluency" (25 cited studies) and (706) "Words/sentence → Verbal fluency, cognitive complexity"; T&P lines 430–433 — Leshed et al. (2007): group members "are rated as being more involved and task focused by their teammates if they **use more words**", i.e. **the empirical direction on word count is the OPPOSITE of the brand-guideline preference for brevity.** `[INFERENCE]` That contradiction is worth surfacing: guidelines want concision; the interpersonal evidence associates verbosity with engagement and status. We do not have brand-copy evidence either way. |

### 7.3 Cross-cutting features that index *no single dimension* but matter

| Feature | Derivation | Role | Evidence |
|---|---|---|---|
| **Language Style Matching (9 function-word categories)** | LIWC-22 LSM module (One-to-Many mode) | brand↔corpus or brand↔audience similarity, framing (d) | **EMPIRICAL with published limits.** Ireland & Pennebaker (2010), *JPSP* 99(3):549–571, 377 citations: 1,744 students; "the LSM metric was internally consistent and reliable across writing tasks"; tracked relationship dynamics in archival correspondence. **BUT: "Judges' ratings of excerpt-response similarity were related to content matching but not function word matching, as indexed by LSM," and "participants were not able to intentionally increase style or content matching."** Formula + the 9 categories: **UNKNOWN from sources I could open** (liwc.app publishes the formula only as an image; the paper is paywalled). |
| **Verb tense distribution** | LIWC `focuspast`/`focuspresent`/`focusfuture` **and** spaCy `token.morph.get("Tense")` — computable two independent ways | certainty / immediacy | **EMPIRICAL.** Packard, Berger & Boghrati (2023), 500k+ reviews (see row 5). LIWC KR-20: `focuspast` .98, `focuspresent` .96, `focusfuture` .92 — all high. |
| **Concreteness** | External lexicon (Brysbaert 2014 / Paetzold & Specia 2016). **NOT a LIWC category, NOT a spaCy feature** | clarity, perceived listening | **EMPIRICAL, r = 0.71 vs human judges.** Packard & Berger (2020). See row 7. |
| **Named-entity / brand-term density** | spaCy NER + a brand termlist | **a CONFOUND TO REMOVE, not a metric** | `[INFERENCE]` This is the feature a brand classifier will latch onto (§5b). Must be stripped before any (a)/(b) analysis. |
| **Channel / genre** | metadata | **a mandatory stratification variable** | **EMPIRICAL.** Manual Table 3: `Analytic` 11→88, `Tone` 37→68 across genres with no brand involved. Corroborated by Berger, Rocklage & Packard (2021) *JCR* 49(3):389–408: "compared to speaking, writing leads consumers to express less emotional attitudes." |
| **Product category (hedonic/utilitarian)** | metadata | **a covariate for cross-brand comparison** | **EMPIRICAL.** Kronrod & Danziger (2013): figurative-language effects and usage differ by hedonic vs utilitarian context. |
| **Document word count** | trivial | **a reliability gate on every other number** | **EMPIRICAL.** Eder (2015): <3,000 words "disastrous" (>60% error at 1,000 words); ~5,000 words = saturation; >15,000 words no gain. LIWC's own corpus floor was 100 words; liwc.app warns short texts may not yield summary scores. |

### 7.4 What is honestly in each column

**EMPIRICAL (a source I opened reports a quantitative link):**
- concreteness → customer satisfaction & spending, with automated↔human r = 0.71 *(Packard & Berger 2020)*
- present tense → perceived helpfulness / persuasion, 500k+ reviews *(Packard, Berger & Boghrati 2023)*
- explicit endorsement wording → persuasion & purchase intent *(Packard & Berger 2017)*
- arousal (not valence) → virality *(Berger & Milkman 2012)* — **and LIWC cannot measure arousal**
- 1st-person plural vs singular → social status, 5 studies *(Kacewicz et al. 2009, via T&P; also LIWC's basis for Clout)*
- function-word profile → genre, very large effects *(LIWC-22 manual Table 3)*
- LSM internal consistency & reliability across writing tasks *(Ireland & Pennebaker 2010)* — with the judges'-ratings null attached
- ≈5,000 words needed for stable stylometric identification; <3,000 unreliable *(Eder 2015)*
- combining many measurement types beats any single one *(Grieve 2007, abstract)*
- figurative-language effects moderated by hedonic/utilitarian category *(Kronrod & Danziger 2013)*
- writing (vs speaking) reduces expressed emotionality *(Berger, Rocklage & Packard 2021)*
- LIWC↔self-report correlations r ≈ .15–.30 *(LIWC-22 manual, lines 590–599)*
- Aaker BPS reliability: 2-month test–retest r = .80; α .90–.95; congruence .92–.95 *(Aaker 1997)*

**FACE-VALID ONLY (no source I opened supports the link):**
- every mapping from a LIWC category to an *NN/g axis position* or an *Aaker dimension*
- exclamation marks / intensifiers / superlatives → "enthusiasm"
- any computational measure of **humour** (recommend not shipping)
- politeness markers → perceived "respectfulness"
- readability grade level → brand perception
- passive-voice rate → "directness"
- hedge rate / modal distribution → "confidence"
- contraction rate → "casualness" *(strongly face-valid, and Polaris states the rule — but I found no study)*
- concision features → any brand outcome *(and the one adjacent finding points the other way)*

`[INFERENCE]` **The empirical column is short, and it should stay short.** Four of the twelve
empirical items are about *confounds* (genre, category, modality, length) rather than about
brand voice. Two of the strongest (concreteness, arousal) point *outside* LIWC. The single
best-supported feature we can compute — concreteness, validated at r = 0.71 against blind
human judges with a downstream business outcome — is **not a LIWC-22 category at all.** That
is the most actionable finding in this document.

---

## Sources

### Local corpus (read directly)
1. Boyd, R. L., Ashokkumar, A., Seraj, S., & Pennebaker, J. W. (2022). *The Development and Psychometric Properties of LIWC-22*. Austin, TX: University of Texas at Austin. https://www.liwc.app — `extracted/LIWC-22Manual-DevelopmentandPsychometrics.txt`. Lines cited: 16–23 (licensing), 100–120 (processing), 160–174 (modules incl. LSM), 202–204 (dictionary size), 300–311 (summary variables & their provenance), 350 (100-word corpus floor), 418–428 (reliability metrics; KR-20 preferred), 432–573 (**Table 2**, full category list with α and KR-20), 577–612 (validity discussion; **r ≈ .15–.30**), 616–643 (genre variability; "unique linguistic fingerprint"), 647–665 & 722+ (**Table 3**, genre descriptives), 784–790 (Table 3 notes), 791–840 (LIWC-22 changes), 1323/1342/1411 (Ireland & Pennebaker; Kacewicz; Pennebaker et al. 2014 refs), 1544–1559, 1669 (corpus construction).
2. Tausczik, Y. R., & Pennebaker, J. W. (2010). The psychological meaning of words: LIWC and computerized text analysis methods. *Journal of Language and Social Psychology*, 29(1), 24–54. — `extracted/TausczikPennebaker2010.txt`. Lines cited: 255, 293, 322 (function words as style), 405–433 (**Status, Dominance, and Social Hierarchy**), 434–445 (group processes), 480–481 (complexity & exclusive words), 525–560 (**cognitive complexity**: exclusion words, conjunctions, prepositions, >6-letter words), 584–607 (individual differences), 689–691 (politeness/formality/closeness in function words), **700–830 (Appendix: category → psychological correlates → cited studies)**, incl. 704–711 (WC, WPS, Dic, >6 letters), 714–730 (pronouns), 733–751 (articles, auxverbs, tense, prepositions, negations, swear), 752+ (social/affective), 824 (fillers).
3. Sajadi, A., Damevski, K., & Chatterjee, P. (2025). *Psycholinguistic Analyses in Software Engineering Text: A Systematic Literature Review*. arXiv:2503.05992v2. — `extracted/2503.05992v2.txt`. Lines cited: 137–147 (RQ5), 402 (dictionary-approach limits), 1330–1352 (**RQ4: 26 of 43 papers did no formal evaluation**), 1352–1386 (**Table 9**: 29 of 43 acknowledged no limitations), 1387–1415 (**negation failure — "This is not good"; non-native-speaker bias; the "authors might intentionally manipulate their language" passage dismissed as SE-irrelevant**), 1435, 1489–1542.
4. Pennebaker, J. W., Francis, M. E., & Booth, R. J. (2001). *Linguistic Inquiry and Word Count (LIWC)*. — `extracted/Linguistic_inquiry_and_word_count_LIWC.txt`. Consulted for historical minimum-word-count guidance; grep found no minimum stated.

### Downloaded and read in full
5. **Aaker, J. L. (1997). Dimensions of Brand Personality.** *Journal of Marketing Research*, XXXIV (August 1997), 347–356. DOI 10.2307/3151897. PDF: https://gsb-courses.stanford.edu/building-innovative-brands/wp-content/uploads/sites/25/2022/04/dimensions_of_brand_personality.pdf — scanned, no text layer; read visually, all 10 pages. Cited: p. 347 (definition), p. 348 (antecedents incl. "advertising style"), pp. 349–350 (trait generation, stimuli, method, **5-point Likert**, Table 1), p. 351 (**Table 2**: five dimensions, variance, eigenvalues; subsample stability, congruence .92–.95), p. 352 (**Figure 1**: 15 facets; test–retest .80; α .90–.95), p. 353 (Table 3; CFA fit statistics; Big Five comparison), **p. 354 (Appendix A: all 42 traits with means/SDs, n = 9,910)**, pp. 355–356 (references).
6. **Eder, M. (2015). Does size matter? Authorship attribution, small samples, big problem.** *Digital Scholarship in the Humanities*, 30(2), 167–182. DOI 10.1093/llc/fqt066. Author preprint read in full: https://github.com/computationalstylistics/preprints/blob/master/Eder_Does_size_matter.pdf (raw: https://raw.githubusercontent.com/computationalstylistics/preprints/master/Eder_Does_size_matter.pdf). Cited: abstract (2,500–5,000 words; bags-of-words > passages; method-independence), intro (Craig 2004:287; **Holmes et al. 2001:406 — 1,000 words**; **Burrows 2002:276 — 1,500 words**), results (**<5,000 poor; <3,000 disastrous; >60% error at 1,000; saturation ~5,000; Latin prose ~2,500; no gain >15,000**), §7 Evaluation (SVM/k-NN/char-3grams/char-4grams/POS-3grams; 100-fold CV; "the short sample problem cannot be easily by-passed").

### Web pages opened (practitioner guides)
7. Moran, K. (2016, reviewed 2023). The Four Dimensions of Tone of Voice. Nielsen Norman Group. https://www.nngroup.com/articles/tone-of-voice-dimensions/
8. Mailchimp Content Style Guide — Voice and Tone. https://styleguide.mailchimp.com/voice-and-tone/
9. Atlassian Design System — Voice and tone. https://atlassian.design/foundations/content/voice-tone
10. Shopify Polaris — Voice and tone. https://polaris-react.shopify.com/content/voice-and-tone (from a 301 on https://polaris.shopify.com/content/voice-and-tone)

### Web pages opened (LIWC vendor documentation)
11. LIWC — LIWC Analysis help. https://www.liwc.app/help/liwc (four summary measures as 1–99 percentiles with proprietary algorithms; short-text warning; module list)
12. LIWC — Language Style Matching help. https://www.liwc.app/help/lsm (Pairwise vs **One-to-Many** modes; averaging across categories; **0.0001 denominator guard**; formula published only as an image at /static/images/help/lsm/lsm-01.png; cites Ireland & Pennebaker 2010 and Gonzales, Hancock & Pennebaker 2010)

### Web pages opened (commercial tools)
13. Acrolinx homepage. https://www.acrolinx.com/ (Brand, Tone, Terminology, Style, Clarity, Context, Spelling, Grammar; inclusive language; 87%/100% claims)
14. Acrolinx product page. https://www.acrolinx.com/product/ (Azure AI; "check and score content against your standards"; "measures content quality and correlates it with performance")
15. Grammarly — Writing Tone Detector. https://www.grammarly.com/tone (**18 tone labels**; detection "by analyzing your word choice, phrasing, punctuation, and even capitalization"; no scoring system described)
16. Grammarly Support — How do Grammarly's tone suggestions work? https://support.grammarly.com/hc/en-us/articles/10674801783309-How-do-Grammarly-s-tone-suggestions-work
17. Grammarly Business — Brand Tones. https://www.grammarly.com/business/brand-tones (custom tone profiles by selecting in/out tones; no count, no method)
18. Persado Platform. https://www.persado.com/platform/ (tagging categories: emotional driver, narrative type, CTA format, compliance attributes, performance history; Performance/Brand/Compliance Agents; 120K+ campaigns; 1M+ A/B outcomes; 96% correlation claim)
19. Jasper — Brand Voice. https://www.jasper.ai/features/brand-voice (flags off-brand tone; **no creation inputs, no word-count minimum, no dimensions, no method disclosed**)
20. Frase homepage. https://www.frase.io/ (SEO/GEO scores; Brand Voice "reads your published work"; no voice scoring method)
21. Writer AI Studio docs — Introduction. https://dev.writer.com/home/introduction (Palmyra models, Guardrails, Observability; **no style-guide/brand-voice API named on this page**)
22. Writer Knowledge Base landing page. https://support.writer.com/ (collection list only; no article text retrieved)
23. Scandio — Use the Acrolinx scorecard. https://docs.scandio.com/acrolinx-connector/use-the-acrolinx-scorecard (Scorecard "rates your content based on the types of issues that you're checking for"; no scale or formula)

### Web pages opened (academic landing pages / abstracts)
24. Humphreys, A., & Wang, R. J.-H. (2018). Automated Text Analysis for Consumer Research. *JCR*, 44(6), 1274–1306. DOI 10.1093/jcr/ucx104. https://academic.oup.com/jcr/article/44/6/1274/4795503 — **abstract only; full text paywalled.**
25. Packard, G., & Berger, J. (2020). How Concrete Language Shapes Customer Satisfaction. *JCR*, 47(5), 787–806. DOI 10.1093/jcr/ucaa038. https://academic.oup.com/jcr/article/47/5/787/5873490 — **read in detail: measurement, validation (ICC 0.86; r = 0.71), all effect sizes, corpora.**
26. Mohammadinodooshan, A., & Carlsson, N. (2025). Successful Rhetorics… *ICWSM* 19(1), 1246–1261. DOI 10.1609/icwsm.v19i1.35871. https://ojs.aaai.org/index.php/ICWSM/article/view/35871 (5.5M tweets, 1,553 publishers, 480M interactions; Analytic/Clout/Perceptual/Risk; directional findings only). Code: https://github.com/alireza-mon/liwc-news . Mirror: https://liu.diva-portal.org/smash/record.jsf?pid=diva2:2009086
27. Labrecque, L. I., & Swani, K. (2017). Does Linguistic Style in Social Media Communications Impact Consumer Engagement? An Abstract. Pp. 597–598. https://corescholar.libraries.wright.edu/marketing/55/ — **extended abstract; no results disclosed.**
28. Geuens, M., Weijters, B., & De Wulf, K. (2009). A new measure of brand personality. *IJRM*, 26(2), 97–107. DOI 10.1016/j.ijresmar.2008.12.002. Repository record read: https://biblio.ugent.be/publication/967308 (hdl 1854/LU-967308; full text "UGent only"). ScienceDirect https://www.sciencedirect.com/science/article/abs/pii/S0167811609000172 → **403.** Working paper: https://ideas.repec.org/p/rug/rugwps/08-545.html
29. researchmethods.imem.nl — Brand Personality Scale. https://researchmethods.imem.nl/wp/2024/11/20/brand-personality-scale/ — **opened and found to CONTAIN AN ERROR (claims 7-point Likert; Aaker 1997 p. 350 says five-point). Do not use.**
30. Eder publications list. https://maciejeder.org/publications/ (source of the preprint URL)

### Bibliographic APIs queried (metadata + abstracts)
31. **Crossref REST API** (`api.crossref.org/works?query.bibliographic=…`) — used to establish exact citations for: Aaker 1997 (10.2307/3151897; 10.1177/002224379703400304; 10.2139/ssrn.945432; PsycTESTS 10.1037/t51177-000); Geuens et al. 2009; Berger & Milkman 2012 (10.1509/jmr.10.0353) and its GfK version (10.2478/gfkmir-2014-0022) and SSRN preprint (10.2139/ssrn.1528077); Packard & Berger 2017 (10.1509/jmr.15.0248); Packard & Berger 2020 (10.1093/jcr/ucaa038); Packard, Berger & Boghrati 2023 (10.1093/jcr/ucad006); Berger, Rocklage & Packard 2021 (10.1093/jcr/ucab076); Kronrod & Danziger 2013 (10.1086/671998) + conference versions; Humphreys & Wang 2018 (10.1093/jcr/ucx104) + Humphreys handbook chapters (10.1007/978-3-319-57413-4_26; 10.1007/978-3-319-05542-8_26-1); Ireland & Pennebaker 2010 (10.1037/a0020386); Gonzales, Hancock & Pennebaker 2010 (10.1177/0093650209351468); Meire et al. 2022 (10.1016/j.indmarman.2022.09.006); Eder 2015 (10.1093/llc/fqt066), Eder 2013 (10.1093/llc/fqt039), Eder & Rybicki 2012 (10.1093/llc/fqs036); Grieve 2007 (10.1093/llc/fqm020); Mälär et al. 2011 (10.1509/jmkg.75.4.35).
32. **OpenAlex API** (`api.openalex.org/works/doi:…`) — used to reconstruct **verbatim abstracts** (from `abstract_inverted_index`) for Mälär et al. 2011, Berger & Milkman 2012, Packard & Berger 2017 & 2020, Packard/Berger/Boghrati 2023, Berger/Rocklage/Packard 2021, Kronrod & Danziger 2013, Ireland & Pennebaker 2010, Eder 2015, Grieve 2007; and to establish OA status and citation counts. Geuens et al. and Meire et al. have **no abstract stored**.
33. Search engines used to locate sources: DuckDuckGo HTML (`html.duckduckgo.com/html/`) — frequently CAPTCHA-blocked mid-session; Mojeek and Bing attempted and unusable (403 / off-topic results); Startpage blocked by the fetcher.

### Sources I attempted and could NOT open (recorded so absence is not mistaken for evidence)
34. Humphreys & Wang 2018 **full text** — paywalled at OUP; ResearchGate PDF link returned a 17-byte placeholder; Springer chapter PDF returned HTML; Springer landing page redirects to `idp.springer.com` auth; two guessed author-hosted URLs 404. **The six-stage dictionary procedure and the sampling/validity guidance are UNVERIFIED.**
35. Acrolinx support articles — https://support.markup.ai/hc/en-us/articles/10210995244178-The-Acrolinx-Score-Explained and .../10210919692562-Scorecard-Essentials → **403 behind Cloudflare** to every user-agent tried; Zendesk API returned `RecordNotFound`. The score formula ("average of all the goal scores rounded to the nearest whole number") and goal list (correctness, clarity, consistency, tone, scannability, words and phrases, inclusive language) come from **DuckDuckGo snippets of those pages**, not from the pages themselves. Note `support.acrolinx.com` **308-redirects to support.markup.ai**.
36. IBM Carbon content guidelines — https://carbondesignsystem.com/guidelines/content/general/ **404**; .../content/overview/ returned no body content.
37. Salesforce Lightning Design System voice and tone — https://www.lightningdesignsystem.com/guidelines/voice-and-tone/ returned title only.
38. Adobe Spectrum voice and tone — https://spectrum.adobe.com/page/voice-and-tone/ returned title only.
39. Intuit content-design voice guidance — all search routes blocked (CAPTCHA / 403 / off-topic).
40. Ireland & Pennebaker 2010 full text (the authoritative **9 LSM function-word categories** and the **LSM formula**) — paywalled at APA. liwc.app publishes the formula only as a PNG.
41. Grieve 2007 full text (**which of the 39 measurement types won**) — the OpenAlex OA link https://lirias.kuleuven.be/handle/123456789/331335 resolves to a JS-only Primo shell.
42. Meire et al. 2022 full text (brand↔community linguistic style similarity → B2B engagement) — ScienceDirect **403**; no abstract in OpenAlex.
43. Mälär et al. 2011 full text — BORIS Bern repository behind an **Anubis** anti-bot gate; publisher paywalled. Abstract obtained via OpenAlex only.
44. Berger & Milkman 2012 full text (**their arousal operationalisation** — which lexicon) — paywalled.
45. Kronrod & Danziger 2013 full text (**how figurative language was detected computationally**) — paywalled.
46. Semrush and Contentsquare — **not examined at all** this session.
47. Writer.com product page — https://writer.com/product/ **403**.

### Pointers recorded but NOT opened (for follow-up, not cited as evidence)
48. "Measuring Internet Slang Style in the Marketing Context", *Frontiers in Psychology* (2021), 10.3389/fpsyg.2021.751806 — https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2021.751806/full
49. "Consumers' brand personality perceptions in a digital world: a systematic literature review", *IJCS*, 10.1111/ijcs.12791
50. "Understanding consumer engagement with brand posts on social media", https://www.sciencedirect.com/science/article/pii/S1567422321000405
51. Gambetti/Kumar et al., "Tweeting with the Stars…", *Journal of Interactive Marketing* (2019), 10.1016/j.intmar.2019.03.003 — **OpenAlex reports this one IS open access**; cheapest full-text example of automated text analysis in a marketing journal.
52. *The Stylistics of 'You'* (Cambridge, 2021), 10.1017/9781108966757 — stylistics monograph on second-person address; **not marketing**, not opened.
53. Paetzold & Specia (2016) and Brysbaert et al. (2014) concreteness lexicons — named by Packard & Berger as their measurement basis; I did **not** locate or verify the licences, download URLs, or coverage figures beyond what Packard & Berger state. **Do that before implementing concreteness.**
