# Empath Is Not a Usable Fallback for Brand Copy — Measured

Every design variant proposes Empath (Fast, Chen & Bernstein, CHI 2016) as the openly-licensed
stand-in for LIWC's content categories. I installed it and ran it on realistic brand copy. **It
fails badly on this specific domain**, and the failure is systematic rather than incidental.

## Setup

`pip install empath` into `.venv` (Python 3.12.11). It
installs and imports cleanly, and `Empath().analyze()` returns **194 categories**. So the
"technically works" box is ticked.

## Maintenance status — worse than the notes imply

Checked against the PyPI and GitHub APIs on 2026-07-30:

| Fact | Value |
|---|---|
| PyPI version | 0.89 (also 0.9) |
| PyPI declared license | **UNKNOWN** (the GitHub repo is MIT; the package metadata declares nothing) |
| Last PyPI release | **2016-06-06** |
| Last GitHub commit (`Ejhfast/empath-client`) | **2017-04-22** |
| Archived? | No (but inactive for ~9 years) |
| Stars | 348 |

So it is **nine years unmaintained**, and the license is MIT only by virtue of the repository —
the distributed package declares `UNKNOWN`. Any dependency review will flag both. Note the
divergence between repo license and package metadata; if this ships, the license position
should be documented from the repo, not the wheel.

## The measured failure

Empath output on five pieces of ordinary brand copy, normalized, non-zero categories only:

| Copy | Top Empath categories |
|---|---|
| "Our purpose-built platform helps forward-thinking teams **ship** world-class experiences fast." | `beach` .10, `vehicle` .10, `sailing` .10, `ship` .10, `ocean` .10 |
| "Free **shipping** on all orders. **Shop** the new collection today and save 20%." | `art`, `healing`, `heroic`, `trust`, `toy`, `shopping`, `ship`, `giving` (all .077) |
| "We believe great **design** should be accessible to everyone, everywhere." | `art` .10, `divine` .10, `hipster` .10, **`deception` .10**, `achievement` .10, `positive_emotion` .10 |
| "**Scale** your business with our secure, enterprise-grade **cloud** infrastructure." | `business` .111, **`weather` .111** |
| "Open an **account** in minutes. No hidden fees, no minimum **balance**, no surprises." | `banking` .077, **`internet` .077** |

Read those again. A SaaS infrastructure line scores as being about **weather**. A design mission
statement scores on **deception**. A shipping-and-shopping promotion scores on **healing** and
**heroic**. The single most common verb in software marketing — *ship* — reliably lands the copy
in **beach, sailing, ocean**.

## Why this happens, and why it will not be patched away

Empath is a bag-of-words lookup over category seed lists expanded via a neural embedding trained
on fiction. It has **no part-of-speech tagging and no word-sense disambiguation**. `ship` as a
delivery verb and `ship` as a seagoing vessel are the same string, and the embedding expansion
was built from a corpus where the nautical sense dominates.

The problem is that marketing English is *unusually* dense in exactly this class of polysemous
verb repurposed from concrete domains:

> ship, launch, drive, scale, build, deliver, target, convert, bounce, funnel, pitch, brand,
> channel, campaign, engage, retain, acquire, onboard, spin up, roll out

Each has a vivid concrete sense that an embedding trained on narrative text will have absorbed.
This is not a tuning problem or a threshold problem; it is a category error about what the
instrument can distinguish.

It is also precisely the threat the methodology reader extracted from the systematic literature
review as **T-2, "domain-polysemous words silently misassigned"** — the review's central
criticism of applying LIWC to software engineering text. Here it reproduces on the proposed
*replacement* for LIWC, in the target domain, on the first five inputs tried.

## Consequences for the design

1. **Do not ship Empath as the content-category layer.** It is not a degraded version of LIWC's
   content categories; on this domain it is actively misleading, and it is misleading in a way
   that looks plausible in a dashboard (`weather`, `ocean`, `deception` are all real categories
   with real-looking numbers).
2. **This strengthens the case for the open design's own stated position.** The open-stack design
   already commits to shipping *zero* hand-built psychological content categories and confining
   itself to closed-class style markers. That commitment looked conservative; this measurement
   shows it is correct. The design should cite this evidence rather than listing Empath as a
   dependency.
3. **If any content-word measurement is wanted later, it must be POS-aware.** Minimum viable
   version: require a part-of-speech match on the dictionary entry (spaCy already supplies
   `token.pos_`), so `ship/VERB` cannot match a nautical noun category. That is a real design
   requirement, not a nicety, and it is one thing a spaCy-based instrument can do that a plain
   dictionary cannot — a genuine advantage worth building on.
4. **Sanity-check every proposed lexicon against actual brand copy before adopting it.** Five
   inputs and ten minutes were enough to disqualify the leading candidate. This should be a
   standing gate on lexicon selection, and the five cases above should become a characterization
   test.
5. **Empath's headline validation number does not transfer.** Its CHI paper reports high
   correlation with LIWC *on its own evaluation corpora*. That is not evidence about marketing
   copy, and the numbers above are the reason. Treat published cross-lexicon correlations as
   domain-specific until re-measured.

## Reproduction

```
.venv/bin/pip install empath
python  # then Empath().analyze(text, normalize=True)
```

Metadata verified via `https://pypi.org/pypi/empath/json` and
`https://api.github.com/repos/Ejhfast/empath-client`, both retrieved 2026-07-30.
