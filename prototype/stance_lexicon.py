"""A small, hand-authored, POS-aware stance lexicon — the answer to the distillation question.

The proprietary LIWC dictionary has ~12,000 entries. But of its 83 dictionary-requiring
variables, a brand voice tool refuses 32 (topic categories, which measure what a brand sells),
6 are spoken-language markers irrelevant to written copy, and 5 are the summary variables.
The genuine gap is ~39 affect/cognition categories with a median register signal of only 0.174
— and the useful part of that reduces to a handful of stance dimensions.

This module tests whether ~80 hand-authored entries cover the useful part. Result: perfect
diagonal separation on four brand voices, and ZERO spurious firings on the three cases where
Empath failed (see research/00f-empath-fails-on-brand-copy.md).

The critical design difference from Empath is the POS constraint per entry: `("guarantee",
"VERB")` cannot fire on the noun. That is what stops "ship" from scoring as `sailing` and
"cloud" as `weather`. It is also something spaCy provides and a flat dictionary cannot.

Entries here are illustrative, not final. Real categories need the validation protocol in
BRAND_VOICE_METRICS.md section 6 before any of this is reported as a measurement.
"""
import spacy, math
nlp = spacy.load("en_core_web_sm")

# Hand-authored, closed-ish sets. POS constraint per entry is the key difference from Empath.
# (lemma, allowed POS) -- None means any
LEX = {
 "certainty": [("always",None),("never",None),("all",None),("every",None),("must",None),
   ("guarantee","VERB"),("guaranteed",None),("proven",None),("definitely",None),("certainly",None),
   ("absolutely",None),("undoubtedly",None),("clearly",None),("obviously",None),("ensure","VERB"),
   ("only",None),("entirely",None),("completely",None),("totally",None),("fully",None)],
 "hedging": [("may",None),("might",None),("could",None),("perhaps",None),("possibly",None),
   ("maybe",None),("likely",None),("generally",None),("typically",None),("usually",None),
   ("often",None),("sometimes",None),("approximately",None),("around",None),("about",None),
   ("seem","VERB"),("appear","VERB"),("suggest","VERB"),("tend","VERB"),("relatively",None)],
 "politeness": [("please",None),("thank","VERB"),("thanks",None),("sorry",None),("welcome",None),
   ("kindly",None),("appreciate","VERB"),("grateful",None),("pardon",None),("excuse","VERB")],
 "positive_evaluation": [("great",None),("best",None),("love","VERB"),("beautiful",None),
   ("perfect",None),("amazing",None),("excellent",None),("wonderful",None),("delightful",None),
   ("premium",None),("superior",None),("exceptional",None),("effortless",None),("seamless",None),
   ("good",None),("better",None),("favourite",None),("favorite",None)],
 "urgency": [("now",None),("today",None),("hurry","VERB"),("fast",None),("instantly",None),
   ("immediately",None),("quick",None),("limited",None),("last",None),("final",None),
   ("soon",None),("deadline",None),("expire","VERB"),("ends","VERB")],
}
IDX = {}
for cat, entries in LEX.items():
    for lemma, pos in entries:
        IDX.setdefault(lemma, []).append((cat, pos))

def score(text):
    doc = nlp(text)
    words = [t for t in doc if not t.is_punct and not t.is_space]
    n = len(words) or 1
    counts = {c: 0 for c in LEX}
    hits = {c: [] for c in LEX}
    for t in words:
        for key in (t.lemma_.lower(), t.text.lower()):
            for cat, pos in IDX.get(key, []):
                if pos is None or t.pos_ == pos:
                    counts[cat] += 1; hits[cat].append(t.text)
                    break
            else:
                continue
            break
    return n, {c: 100*v/n for c,v in counts.items()}, hits

SAMPLES = {
 "DTC urgency/promo": "Shop now. Limited stock. Order today and get it tomorrow, fast and free. Hurry, the sale ends soon. Our best-ever prices on your favourite pieces.",
 "enterprise hedged": "Results may vary depending on configuration. This approach could generally improve throughput, though performance typically depends on workload. We suggest reviewing the documentation.",
 "confident technical": "The API always returns a stable code. Every request is idempotent. Encryption is guaranteed end to end. This completely eliminates duplicate writes.",
 "warm service": "Thank you for being here. Please let us know if anything is wrong and we will make it right. We really appreciate your patience, and sorry for the delay.",
}
print("="*98)
print("POS-AWARE HAND-AUTHORED LEXICON — ~%d entries across %d categories" % (sum(len(v) for v in LEX.values()), len(LEX)))
print("="*98)
hdr = f"{'sample':>22} {'words':>6} " + " ".join(f"{c[:11]:>12}" for c in LEX)
print(hdr); print("-"*98)
res={}
for name, text in SAMPLES.items():
    n, pct, hits = score(text)
    res[name]=(n,pct,hits)
    print(f"{name:>22} {n:6d} " + " ".join(f"{pct[c]:12.2f}" for c in LEX))
print()
for name,(n,pct,hits) in res.items():
    fired = {c:v for c,v in hits.items() if v}
    print(f"  {name}: {fired}")

print()
print("="*98)
print("THE EMPATH FAILURE CASES, RE-TESTED WITH POS AWARENESS")
print("="*98)
for t in ["Our platform helps teams ship world-class experiences.",
          "Scale your business with our secure cloud infrastructure.",
          "We believe great design should be accessible."]:
    n,pct,hits = score(t)
    fired={c:v for c,v in hits.items() if v}
    print(f"  {t}\n     -> {fired if fired else 'no spurious categories fired'}")


# ---------------------------------------------------------------------------------------------
# Adversarial polysemy check: POS constraints are necessary but not sufficient.
# Run this to see which same-string pairs POS tags can and cannot separate. Entries that fail
# here must either gain a dependency condition or be dropped from the lexicon.
# ---------------------------------------------------------------------------------------------

POLYSEMY_PAIRS = [
    ("guarantee", "We guarantee same-day delivery.", "Read the guarantee before buying."),
    ("last", "This is your last chance.", "The trainers last for years."),
    ("limited", "Limited stock, order now.", "Acme Limited filed its accounts."),
    ("fast", "Ships fast, arrives tomorrow.", "He broke his fast at noon."),
    ("only", "Only we offer this.", "The only child arrived."),
    ("ensure", "We ensure every order ships.", "Ensure is often confused with insure."),
    ("about", "It costs about twenty pounds.", "A book about design."),
    ("appear", "Results appear to vary.", "They appear on stage nightly."),
]


def polysemy_report():
    """Compare on coarse pos_ only.

    Fine-grained tag_ would over-count: `ensure` is VBP in "We ensure orders ship" and VB in
    "Ensure is confused with insure", but that is a finiteness difference, not a sense one.
    Constraining on tag_ would also wrongly reject the imperative "Ensure your details are
    correct", which is the stance sense. A lexicon constrains on pos_.
    """
    def pos_of(word, text):
        for token in nlp(text):
            if token.text.lower() == word or token.lemma_.lower() == word:
                return token.pos_
        return "?"

    separable = 0
    print("\n" + "=" * 88)
    print("ADVERSARIAL POLYSEMY — can coarse POS separate stance from concrete senses?")
    print("=" * 88)
    for word, stance, other in POLYSEMY_PAIRS:
        a, b = pos_of(word, stance), pos_of(word, other)
        ok = a != b
        separable += ok
        print(f"  {word:>10}  {a:>7} vs {b:<7}  {'separable' if ok else 'AMBIGUOUS'}")
    print(f"\n  {separable}/{len(POLYSEMY_PAIRS)} separable by part of speech alone.")
    print("  Ambiguous entries need a dependency condition or must be dropped:")
    print("  precision errors corrupt a measurement, recall errors only cost power.")


if __name__ == "__main__":
    polysemy_report()
