import spacy
nlp = spacy.load('en_core_web_sm')

def feats(doc):
    out = {"passive":[], "imperative":[], "modal":[], "question":[], "neg":[]}
    for sent in doc.sents:
        # passive: nsubjpass or auxpass
        if any(t.dep_ in ("nsubjpass","auxpass","agent") for t in sent):
            out["passive"].append(sent.text.strip())
        # imperative: ROOT verb, base form, no nominal subject, not a question
        root = sent.root
        if (root.pos_ in ("VERB","AUX") and root.tag_ == "VB"
            and not any(c.dep_ in ("nsubj","nsubjpass","expl") for c in root.children)):
            out["imperative"].append(sent.text.strip())
        for t in sent:
            if t.tag_ == "MD": out["modal"].append((t.text, sent.text.strip()))
            if t.dep_ == "neg" or t.text.lower() in ("n't","not","never","no"): out["neg"].append(t.text)
        if sent.text.strip().endswith("?"): out["question"].append(sent.text.strip())
    return out

TESTS = {
"active/imperative marketing": """Discover our new collection. Shop the sale now.
Build faster. We designed it for you. Try it free.""",
"passive corporate": """The platform was designed by our engineers. Orders are shipped within
24 hours. Your data is protected. Refunds will be processed automatically.""",
"modal/hedged": """We may be able to help. This might work for you. Results could vary.
You should probably consider it. It would seem to be effective.""",
"question-led": """Ready to start? Why wait? What if you could ship faster?""",
}

for name, text in TESTS.items():
    doc = nlp(text)
    f = feats(doc)
    sents = list(doc.sents)
    words = [t for t in doc if not t.is_punct and not t.is_space]
    print("="*90)
    print(name.upper(), f"— {len(sents)} sents, {len(words)} words")
    print("="*90)
    print(f"  passive rate   : {len(f['passive'])}/{len(sents)} = {100*len(f['passive'])/len(sents):5.1f}%  {f['passive'][:2]}")
    print(f"  imperative rate: {len(f['imperative'])}/{len(sents)} = {100*len(f['imperative'])/len(sents):5.1f}%  {f['imperative'][:3]}")
    print(f"  modal (MD) rate: {len(f['modal'])}/{len(words)} = {100*len(f['modal'])/len(words):5.1f}%  {[m[0] for m in f['modal']]}")
    print(f"  question rate  : {len(f['question'])}/{len(sents)} = {100*len(f['question'])/len(sents):5.1f}%")
    print(f"  negation tokens: {f['neg']}")
    print()

print("="*90)
print("KNOWN-FRAGILE CASES FOR THESE RECIPES")
print("="*90)
FRAGILE = [
 ("elliptical headline (no verb)", "Faster checkout. Zero fees."),
 ("imperative vs infinitive", "Learn more about our platform."),
 ("noun-initial that looks imperative", "Ship dates vary by region."),
 ("get-passive", "Your order gets shipped the same day."),
 ("adjectival passive", "The system is optimized for speed."),
 ("reduced passive", "Products sold here are guaranteed."),
]
for name, text in FRAGILE:
    doc = nlp(text)
    f = feats(doc)
    print(f"\n  {name}: {text!r}")
    for s in doc.sents:
        print(f"    ROOT={s.root.text!r}(pos={s.root.pos_},tag={s.root.tag_})  deps={[(t.text,t.dep_) for t in s]}")
    print(f"    -> passive={len(f['passive'])} imperative={len(f['imperative'])}")
