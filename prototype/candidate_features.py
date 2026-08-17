"""Do candidate NEW features add independent signal, or just re-measure formality?

Tests syntactic/structural features computable from spaCy at zero licence cost, on the same four
brand-voice exemplars used in prototype/formality_probe.py. Reports each feature alongside the CDI
so redundancy is visible.
"""
import spacy, math, statistics as st
nlp = spacy.load("en_core_web_sm")

NOMINAL_SUFFIXES = ("tion","sion","ment","ity","ness","ance","ence","ship","ism","age")
INTENSIFIERS = {"very","extremely","incredibly","really","totally","absolutely","completely",
                "highly","deeply","truly","utterly","remarkably","exceptionally","so"}
APPROXIMATORS = {"about","around","roughly","approximately","some","several","fairly","quite",
                 "somewhat","rather","nearly","almost","generally","typically","usually","often"}

def feats(text):
    doc = nlp(text)
    words = [t for t in doc if not t.is_punct and not t.is_space]
    n = len(words) or 1
    sents = [s for s in doc.sents]
    ns = len(sents) or 1
    pct = lambda k: 100.0*k/n

    # --- CDI (our existing formality anchor), for redundancy comparison
    ART={"a","an","the"}
    PP={"i","me","my","we","us","our","you","your","he","him","his","she","her","they","them","their"}
    IP={"it","its","this","that","these","those","which","what","something","anything","all","some"}
    NEG={"no","not","never","none","nothing","n't","cannot","without"}
    low=[t.text.lower() for t in words]
    cdi = (30 + pct(sum(1 for w in low if w in ART))
             + pct(sum(1 for t in words if t.tag_=="IN" or t.dep_=="prep"))
             - pct(sum(1 for t,w in zip(words,low) if t.pos_=="PRON" and w in PP))
             - pct(sum(1 for t,w in zip(words,low) if w in IP and t.pos_ in ("PRON","DET")))
             - pct(sum(1 for t in words if t.pos_=="AUX"))
             - pct(sum(1 for t in words if t.pos_ in ("CCONJ","SCONJ")))
             - pct(sum(1 for t in words if t.pos_=="ADV"))
             - pct(sum(1 for t,w in zip(words,low) if w in NEG or t.dep_=="neg")))

    # --- CANDIDATE NEW FEATURES ---
    # 1. Mean dependency distance (Liu 2008; Futrell PNAS 2015) - parse-based, no lexicon
    dists=[abs(t.i - t.head.i) for t in doc if t.head != t and not t.is_punct]
    mdd = st.mean(dists) if dists else float('nan')

    # 2. Parse tree depth
    def depth(tok):
        d=0
        while tok.head != tok and d < 100:
            tok = tok.head; d += 1
        return d
    depths=[depth(t) for t in words]
    tree_depth = st.mean(depths) if depths else float('nan')

    # 3. Nominalisation density - classic informational-register marker
    nom = pct(sum(1 for w in low if len(w)>5 and w.endswith(NOMINAL_SUFFIXES)))

    # 4. Noun-phrase complexity: premodifiers per noun chunk
    chunks=list(doc.noun_chunks)
    npmod = st.mean([sum(1 for t in c if t.dep_ in ("amod","compound","nummod","det","poss"))
                     for c in chunks]) if chunks else float('nan')

    # 5. Clause-type inventory from dependency labels
    subord = pct(sum(1 for t in doc if t.dep_ in ("advcl","acl","relcl","ccomp","xcomp")))

    # 6. Noun-to-verb ratio (informational vs involved, Biber D1 proxy)
    nouns=sum(1 for t in words if t.pos_ in ("NOUN","PROPN"))
    verbs=sum(1 for t in words if t.pos_ in ("VERB","AUX"))
    nv = nouns/verbs if verbs else float('nan')

    # 7. Intensifier / booster rate  (stance: boosting)
    boost = pct(sum(1 for w in low if w in INTENSIFIERS))

    # 8. Approximator / hedge rate beyond modals (stance: hedging)
    hedge = pct(sum(1 for w in low if w in APPROXIMATORS))

    # 9. Sentence-length variation - copywriters explicitly talk about this
    slens=[len([t for t in s if not t.is_punct and not t.is_space]) for s in sents]
    sl_cv = (st.stdev(slens)/st.mean(slens)) if len(slens)>1 and st.mean(slens)>0 else float('nan')

    # 10. POS-tag entropy (information-theoretic, no lexicon)
    from collections import Counter
    c=Counter(t.pos_ for t in words)
    H = -sum((v/n)*math.log2(v/n) for v in c.values())

    return dict(words=n, sents=ns, cdi=cdi, mdd=mdd, tree_depth=tree_depth, nominal=nom,
                np_mod=npmod, subord=subord, noun_verb=nv, boost=boost, hedge=hedge,
                sl_cv=sl_cv, pos_entropy=H)

SAMPLES = {
 "institutional-formal": """Our organisation provides comprehensive financial solutions for institutional clients across global markets. The framework has been designed in accordance with regulatory requirements and industry best practice. Portfolio allocations are reviewed on a quarterly basis by the investment committee. Documentation regarding fee structures and associated risks is available upon request. Clients receive consolidated statements detailing the performance of each account. Compliance with applicable legislation remains a fundamental principle of the organisation.""",
 "technical-precise": """The API exposes a stateless HTTP interface over JSON. Requests are authenticated using bearer tokens issued by the identity service. Each endpoint enforces idempotency through a client-supplied request key. Rate limits are applied per credential at a granularity of one second. Responses include a pagination cursor when the result set exceeds the configured page size. Schema changes follow semantic versioning and deprecated fields remain available for two major releases.""",
 "direct-imperative": """Shop the new collection. Find your fit. Free shipping, always. Order today and get it tomorrow. Love it or send it back, no questions, no fees. Pick your colour. Choose your size. Add to bag. Skip the queue with express checkout. Save your favourites for later. Tell us what you think. Get twenty percent off your first order. Sign up now. Try it for thirty days.""",
 "warm-conversational": """We think making things should feel good. That is why we are a bit obsessive about the details you cannot even see. You know that feeling when something just works? We are chasing that, every day. We are not going to pretend we get it right every time, we don't. But we listen, and we fix it. Our team is small, and we like it that way. We answer our own emails. We read every review.""",
}

res={k:feats(v) for k,v in SAMPLES.items()}
KEYS=["cdi","mdd","tree_depth","nominal","np_mod","subord","noun_verb","boost","hedge","sl_cv","pos_entropy"]

print("="*116)
print("CANDIDATE NEW FEATURES vs THE EXISTING FORMALITY ANCHOR (CDI)")
print("="*116)
hdr=f"{'sample':>22} {'words':>6} " + " ".join(f"{k[:11]:>11}" for k in KEYS)
print(hdr); print("-"*116)
for k,v in sorted(res.items(), key=lambda x:-x[1]['cdi']):
    print(f"{k:>22} {v['words']:6d} " + " ".join(f"{v[m]:11.2f}" for m in KEYS))

# Redundancy: correlate each candidate with the CDI across the 4 samples
print()
print("="*116)
print("REDUNDANCY CHECK — |r| with CDI across these 4 samples (n=4, indicative only)")
print("="*116)
cdis=[res[k]['cdi'] for k in res]
def pear(xs,ys):
    mx,my=st.mean(xs),st.mean(ys)
    num=sum((a-mx)*(b-my) for a,b in zip(xs,ys))
    den=(sum((a-mx)**2 for a in xs)*sum((b-my)**2 for b in ys))**0.5
    return num/den if den else float('nan')
rows=[]
for m in KEYS[1:]:
    vals=[res[k][m] for k in res]
    if any(isinstance(v,float) and math.isnan(v) for v in vals): continue
    r=pear(cdis,vals); rows.append((abs(r),m,r))
rows.sort()
for a,m,r in rows:
    flag = "INDEPENDENT" if a<0.5 else ("partly redundant" if a<0.8 else "REDUNDANT with formality")
    print(f"  {m:>14}  r={r:+.3f}  |r|={a:.3f}   {flag}")
