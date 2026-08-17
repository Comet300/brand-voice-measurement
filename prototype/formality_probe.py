"""End-to-end feasibility probe for the formality axis.

Computes the Categorical-Dynamic Index (Pennebaker et al. 2014, PLOS ONE, CC-BY) plus
syntactic style features on brand-voice-differentiated copy, using only spaCy and the
openly published LIWC-22 norm table as register anchors.

Answers: does the cheapest, most-open, best-validated axis actually separate brand voices?
"""
import csv, math, sys
from pathlib import Path
import spacy

import csv as _csv
from pathlib import Path as _Path


def _norms_path():
    """norms/liwc22_norms.csv, resolved from the repo root regardless of cwd.
    Generate it first with:  python scripts/fetch_norms.py"""
    for base in (_Path(__file__).resolve().parent, *_Path(__file__).resolve().parents):
        p = base / 'norms' / 'liwc22_norms.csv'
        if p.exists():
            return p
    raise SystemExit('norms/liwc22_norms.csv not found - run: python scripts/fetch_norms.py')



NORMS = Path(__file__).resolve().parent.parent / "norms" / _norms_path()

# Closed-class word lists for the eight CDI inputs. Function words only -- these are
# established linguistic classes, not LIWC's proprietary content dictionaries.
ARTICLES = {"a", "an", "the"}
PPRON = {"i","me","my","mine","myself","we","us","our","ours","ourselves","you","your","yours",
         "yourself","yourselves","he","him","his","himself","she","her","hers","herself",
         "they","them","their","theirs","themselves"}
IPRON = {"it","its","itself","this","that","these","those","which","what","who","whom","whose",
         "anybody","anyone","anything","everybody","everyone","everything","nobody","none",
         "nothing","somebody","someone","something","each","either","neither","both","few",
         "many","several","all","any","some","such","other","others","another","one","ones"}
NEGATE = {"no","not","never","none","nothing","nobody","nowhere","neither","nor","cannot",
          "n't","without","hardly","scarcely","barely"}

def load_norms():
    rows = {r["variable"]: r for r in csv.DictReader(open(NORMS))}
    corp = ["Applications","Blogs","Conversations","Emails","Facebook","Movies","Novels","NYT",
            "Reddit","Short Stories","SOC","Speeches","TAT","Tweets","Yelp"]
    def cdi_of(c):
        g = lambda v: float(rows[v][c + "_mean"])
        return (30 + g("article") + g("prep") - g("ppron") - g("ipron")
                - g("auxverb") - g("conj") - g("adverb") - g("negate"))
    return {c: cdi_of(c) for c in corp}

def measure(nlp, text):
    doc = nlp(text)
    # Word denominator: exclude pure punctuation and whitespace, keep emoji/emoticons out of
    # the count separately. Frozen choice -- see research/00b.
    words = [t for t in doc if not t.is_punct and not t.is_space]
    n = len(words)
    if not n:
        return None
    low = [t.text.lower() for t in words]
    def pct(k): return 100.0 * k / n

    article = pct(sum(1 for w in low if w in ARTICLES))
    prep    = pct(sum(1 for t in words if t.tag_ == "IN" or t.dep_ == "prep"))
    ppron   = pct(sum(1 for t, w in zip(words, low) if t.pos_ == "PRON" and w in PPRON))
    ipron   = pct(sum(1 for t, w in zip(words, low) if w in IPRON and t.pos_ in ("PRON", "DET")))
    auxverb = pct(sum(1 for t in words if t.pos_ == "AUX"))
    conj    = pct(sum(1 for t in words if t.pos_ in ("CCONJ", "SCONJ")))
    adverb  = pct(sum(1 for t in words if t.pos_ == "ADV"))
    negate  = pct(sum(1 for t, w in zip(words, low) if w in NEGATE or t.dep_ == "neg"))

    cdi = 30 + article + prep - ppron - ipron - auxverb - conj - adverb - negate

    # The CDI aggregates eight proportions of the same denominator, so its uncertainty is
    # multinomial, not the binomial error of any single input. K=1.26 is the empirically
    # measured overdispersion at marketing lengths (research/verify-min-text.md).
    terms = [(1, article), (1, prep), (-1, ppron), (-1, ipron),
             (-1, auxverb), (-1, conj), (-1, adverb), (-1, negate)]
    var = sum(w * w * (p / 100) * (1 - p / 100) for w, p in terms)
    for i in range(len(terms)):
        for j in range(i + 1, len(terms)):
            wi, pi = terms[i]
            wj, pj = terms[j]
            var -= 2 * wi * wj * (pi / 100) * (pj / 100)
    cdi_se = 100 * 1.26 * math.sqrt(max(var, 0.0) / n)

    sents = list(doc.sents)
    finite = [s for s in sents if any(t.pos_ in ("VERB","AUX") for t in s)]
    passive = sum(1 for s in finite if any(t.dep_ in ("nsubjpass","auxpass","agent") for t in s))
    def is_imper(s):
        r = s.root
        if s.text.strip().endswith("?"): return False          # excludes "Why wait?"
        if any(t.tag_ in ("WRB","WP","WDT") for t in s): return False
        return (r.pos_ in ("VERB","AUX") and r.tag_ == "VB"
                and not any(c.dep_ in ("nsubj","nsubjpass","expl") for c in r.children))
    imper = sum(1 for s in sents if is_imper(s))
    modal = sum(1 for t in words if t.tag_ == "MD")
    return {
        "words": n, "sents": len(sents), "verbless_sents": len(sents) - len(finite),
        "cdi": cdi, "article": article, "prep": prep, "ppron": ppron, "auxverb": auxverb,
        "you": pct(sum(1 for w in low if w in ("you","your","yours","yourself"))),
        "we": pct(sum(1 for w in low if w in ("we","us","our","ours","ourselves"))),
        "bigwords": pct(sum(1 for w in low if len(w) >= 7)),
        "exclam": 100.0*sum(1 for t in doc if t.text == "!")/n,
        "qmark": 100.0*sum(1 for t in doc if t.text == "?")/n,
        "passive_rate": 100.0*passive/len(finite) if finite else float("nan"),
        "imperative_rate": 100.0*imper/len(sents) if sents else float("nan"),
        "modal_rate": pct(modal),
        "cdi_se": cdi_se,
        "cdi_ci": 1.96 * cdi_se,
    }

BRANDS = {
"institutional-formal (bank/enterprise)": """
Our organisation provides comprehensive financial solutions for institutional clients across
global markets. The framework has been designed in accordance with regulatory requirements and
industry best practice. Portfolio allocations are reviewed on a quarterly basis by the investment
committee. Documentation regarding fee structures and associated risks is available upon request.
Clients receive consolidated statements detailing the performance of each account. The advisory
team maintains extensive experience in the management of complex multi-jurisdictional mandates.
Compliance with applicable legislation remains a fundamental principle of the organisation.
Additional information concerning the terms of engagement may be obtained from the relevant
documentation. All investment decisions are subject to approval under the established governance
process. Historical performance is not indicative of future results and capital remains at risk.
""",
"direct-imperative (DTC retail)": """
Shop the new collection. Find your fit. Free shipping, always. Order today and get it tomorrow.
Love it or send it back — no questions, no fees. Pick your colour. Choose your size. Add to bag.
Skip the queue with express checkout. Save your favourites for later. Tell us what you think.
Join thousands who already made the switch. Get 20% off your first order. Sign up now.
Try it for 30 days. Keep what works, return the rest. Track your order anytime.
Refer a friend and you both save. Never pay full price again. Start here.
""",
"warm-conversational (lifestyle brand)": """
We think making things should feel good. That's why we're a bit obsessive about the details you
can't even see. You know that feeling when something just works? We're chasing that, every day.
We're not going to pretend we get it right every time — we don't. But we listen, and we fix it.
Our team is small, and we like it that way. We answer our own emails. We read every review.
If you have an idea, tell us; some of our best products started as a customer's suggestion.
We believe you deserve to know where your money goes, so we publish what everything costs us.
Thanks for being here. It genuinely means a lot to us.
""",
"technical-precise (developer platform)": """
The API exposes a stateless HTTP interface over JSON. Requests are authenticated using bearer
tokens issued by the identity service. Each endpoint enforces idempotency through a client-supplied
request key. Rate limits are applied per credential at a granularity of one second. Responses
include a pagination cursor when the result set exceeds the configured page size. Schema changes
follow semantic versioning and deprecated fields remain available for two major releases.
Errors return a structured payload containing a stable machine-readable code. Latency percentiles
are published for each region. The client libraries implement automatic retry with exponential
backoff and jitter. Webhook deliveries are signed and retried according to a documented schedule.
""",
}

def main():
    nlp = spacy.load("en_core_web_sm")
    norms = load_norms()
    results = {k: measure(nlp, v) for k, v in BRANDS.items()}

    print("=" * 118)
    print("FORMALITY AXIS ON DIFFERENTIATED BRAND COPY — spaCy 3.8.14 / en_core_web_sm 3.8.0")
    print("CDI = 30 + article + prep - ppron - ipron - auxverb - conj - adverb - negate")
    print("=" * 118)
    hdr = (f"{'brand voice':>38} {'words':>6} {'CDI':>7} {'95% CI':>17} {'artcl':>6} "
           f"{'prep':>6} {'ppron':>6} {'aux':>5} {'big':>6}")
    print(hdr); print("-" * 118)
    for k, r in sorted(results.items(), key=lambda x: -x[1]["cdi"]):
        ci = f"[{r['cdi']-r['cdi_ci']:6.1f},{r['cdi']+r['cdi_ci']:6.1f}]"
        print(f"{k:>38} {r['words']:6d} {r['cdi']:7.2f} {ci:>17} {r['article']:6.2f} "
              f"{r['prep']:6.2f} {r['ppron']:6.2f} {r['auxverb']:5.2f} {r['bigwords']:6.2f}")

    print()
    print(f"{'brand voice':>38} {'passive%':>9} {'imper%':>8} {'modal%':>7} {'you%':>6} {'we%':>6} {'!%':>5} {'?%':>5} {'verbless':>9}")
    print("-" * 118)
    for k, r in sorted(results.items(), key=lambda x: -x[1]["cdi"]):
        print(f"{k:>38} {r['passive_rate']:9.1f} {r['imperative_rate']:8.1f} {r['modal_rate']:7.2f} "
              f"{r['you']:6.2f} {r['we']:6.2f} {r['exclam']:5.2f} {r['qmark']:5.2f} {r['verbless_sents']:9d}")

    print()
    print("=" * 118)
    print("REGISTER ANCHORS (CDI computed from the published LIWC-22 norm table, same formula)")
    print("=" * 118)
    anchors = sorted(norms.items(), key=lambda x: -x[1])
    print("  " + "   ".join(f"{c}={v:.1f}" for c, v in anchors[:5]))
    print("  " + "   ".join(f"{c}={v:.1f}" for c, v in anchors[-5:]))
    print()
    print("  Each brand placed against the anchors:")
    for k, r in sorted(results.items(), key=lambda x: -x[1]["cdi"]):
        above = [c for c, v in norms.items() if v < r["cdi"]]
        below = [c for c, v in norms.items() if v >= r["cdi"]]
        nearest = min(norms.items(), key=lambda x: abs(x[1] - r["cdi"]))
        print(f"    {k:>38}: CDI {r['cdi']:6.2f}  nearest register = {nearest[0]} ({nearest[1]:.1f});"
              f" more formal than {len(above)}/15 registers")

    spread = max(r["cdi"] for r in results.values()) - min(r["cdi"] for r in results.values())
    anchor_spread = max(norms.values()) - min(norms.values())
    print()
    print(f"  Brand CDI spread      : {spread:.2f}")
    print(f"  Register CDI spread   : {anchor_spread:.2f}  (Conversations .. NYT)")
    print(f"  Ratio                 : {100*spread/anchor_spread:.0f}% of the full human-register range")

    print()
    print("=" * 118)
    print("PAIRWISE: WHICH DIFFERENCES SURVIVE THE ERROR BARS AT THESE SAMPLE SIZES")
    print("=" * 118)
    keys = list(results)
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            a, b = keys[i], keys[j]
            ra, rb = results[a], results[b]
            diff = ra["cdi"] - rb["cdi"]
            ci = 1.96 * math.sqrt(ra["cdi_se"] ** 2 + rb["cdi_se"] ** 2)
            verdict = "distinguishable" if abs(diff) > ci else "INDISTINGUISHABLE"
            print(f"  {a[:34]:>34} vs {b[:34]:<34} {diff:+7.2f} ±{ci:5.2f}  {verdict}")
    print()
    print("  Note: the two formal voices and the two informal voices are NOT separable at ~110")
    print("  words each, despite differing sharply on the syntactic features. Formality alone is")
    print("  insufficient; this is why the stance features are a required second axis, and why")
    print("  between-brand comparison needs far more text than single-brand description.")

if __name__ == "__main__":
    sys.exit(main())
