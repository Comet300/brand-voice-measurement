"""Adversarial check on the top proposal: does pinned POS-LM cross-entropy survive
(a) a different reference corpus, (b) correlation with formality, (c) tiny inputs?"""
import re, math, random
import numpy as np, spacy
from collections import Counter
nlp=spacy.load("en_core_web_sm",disable=["ner","lemmatizer"]); nlp.max_length=3000000
P="extracted/"
import os as _os, sys as _sys
# Text extracted from published papers is not redistributed here (copyright).
# Point P at a directory of long English .txt files to re-run this probe; the numbers
# it produced are recorded in the research notes alongside it.
if not _os.path.isdir(P):
    _sys.exit(f'input directory not distributed: {P}')

def load(p,n=400000): return re.sub(r"\s+"," ",open(P+p,encoding="utf-8",errors="ignore").read())[:n]
D={n:nlp(load(f)) for n,f in [("taus","TausczikPennebaker2010.txt"),
    ("man","LIWC-22Manual-DevelopmentandPsychometrics.txt"),("arx","2503.05992v2.txt"),
    ("liwc","Linguistic_inquiry_and_word_count_LIWC.txt")]}
def seq(d): return ["<s>"]+[t.pos_ for t in d if not t.is_space]

class LM:
    def __init__(s,tk,l=(0.6,0.3,0.09,0.01)):
        s.l=l; s.uni=Counter(tk); s.N=sum(s.uni.values())
        s.bi=Counter(zip(tk[:-1],tk[1:])); s.tri=Counter(zip(tk[:-2],tk[1:-1],tk[2:]))
        s.bc=Counter(tk[:-1]); s.tc=Counter(zip(tk[:-2],tk[1:-1])); s.V=len(s.uni)
    def xent(s,tk):
        l3,l2,l1,l0=s.l; tot=0.0;n=0
        for i in range(2,len(tk)):
            w1,w2,w3=tk[i-2],tk[i-1],tk[i]
            p1=s.uni.get(w3,0)/s.N
            p2=s.bi.get((w2,w3),0)/s.bc[w2] if s.bc.get(w2) else 0.0
            p3=s.tri.get((w1,w2,w3),0)/s.tc[(w1,w2)] if s.tc.get((w1,w2)) else 0.0
            tot+=math.log2(l3*p3+l2*p2+l1*p1+l0/(s.V+1)); n+=1
        return -tot/n if n else float('nan')

print("(a) DOES THE RANKING SURVIVE A CHANGE OF REFERENCE CORPUS?")
print("    (rows = reference corpus, cols = scored doc; bits/token on 2000-token windows)")
random.seed(2)
tgt=["taus","arx","liwc"]
print("        "+"".join(f"{t:>9}" for t in tgt))
rank={}
for refn in ("man","taus","arx"):
    lm=LM(seq(D[refn])); out=[]
    for t in tgt:
        s_=seq(D[t]); v=[]
        for _ in range(20):
            if len(s_)<=2005: continue
            st=random.randint(0,len(s_)-2000); v.append(lm.xent(s_[st:st+2000]))
        out.append(np.mean(v) if v else float('nan'))
    rank[refn]=out
    print(f"ref={refn:5s} "+"".join(f"{x:>9.4f}" for x in out))
print("    ranking of scored docs by each reference:")
for r,v in rank.items():
    order=[tgt[i] for i in np.argsort(v)]
    print(f"      ref={r:5s} -> {' < '.join(order)}")

print("\n(b) IS IT INDEPENDENT OF FORMALITY? (654-word windows, 3 docs)")
def cdi(sp):
    n=sum(1 for t in sp if t.is_alpha)
    if not n: return float('nan')
    f=lambda k:100.0*k/n
    return (30+f(sum(1 for t in sp if t.lower_ in("a","an","the")))
            +f(sum(1 for t in sp if t.tag_=="IN"))
            -f(sum(1 for t in sp if t.pos_=="PRON"))-f(sum(1 for t in sp if t.pos_=="AUX"))
            -f(sum(1 for t in sp if t.pos_ in("CCONJ","SCONJ")))-f(sum(1 for t in sp if t.pos_=="ADV"))
            -f(sum(1 for t in sp if t.dep_=="neg")))
lm=LM(seq(D["man"])); xs=[];ys=[];ms=[]
for nm in ("taus","arx","liwc"):
    toks=[t for t in D[nm] if not t.is_space]
    for _ in range(80):
        if len(toks)<=660: continue
        st=random.randint(0,len(toks)-654); sp=toks[st:st+654]
        xs.append(lm.xent(["<s>"]+[t.pos_ for t in sp])); ys.append(cdi(sp))
        w=[t.lower_ for t in sp if t.is_alpha]
        ms.append(np.mean([len(set(w[i:i+50]))/50 for i in range(max(1,len(w)-49))]))
M=np.array([xs,ys,ms]); ok=~np.isnan(M).any(axis=0); M=M[:,ok]
C=np.corrcoef(M)
print(f"    n={M.shape[1]}   r(LMxent, CDIproxy) = {C[0,1]:+.3f}   r(LMxent, MATTR50) = {C[0,2]:+.3f}")

print("\n(c) TINY INPUTS: SD across windows (the noise floor that sets the length gate)")
s_=seq(D["taus"])
for N in (30,50,100,200,336,654,1000):
    v=[lm.xent(s_[st:st+N]) for st in (random.randint(0,len(s_)-N) for _ in range(60))]
    print(f"    N={N:>5}  mean {np.mean(v):.4f}  sd {np.std(v,ddof=1):.4f}  ~95%CI half-width {1.96*np.std(v,ddof=1):.4f} bits")
