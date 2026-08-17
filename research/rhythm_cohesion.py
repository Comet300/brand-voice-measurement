"""Sentence-length rhythm and cohesion: is anything here independent of what we ship?
Key question: does a lag-1 autocorrelation of sentence length add anything over SD?"""
import os as _os, sys as _sys
# Inputs not redistributed here: text extracted from published papers (copyright)
# and tables derived from a published taxonomy. Substitute equivalents to re-run;
# the numbers this produced are recorded in the research notes alongside it.
for _p in ['extracted/TausczikPennebaker2010.txt']:
    if not _os.path.exists(_p):
        _sys.exit(f'input not distributed: {_p}')

import re, math, random
import numpy as np, spacy
from collections import Counter

nlp=spacy.load("en_core_web_sm",disable=["ner","lemmatizer"])
nlp.max_length=3000000
raw=re.sub(r"\s+"," ",open("extracted/TausczikPennebaker2010.txt",
        encoding="utf-8",errors="ignore").read())
doc=nlp(raw[:400000])
sents=[[t for t in s if t.is_alpha] for s in doc.sents]
sents=[s for s in sents if len(s)>=1]
L=np.array([len(s) for s in sents],float)
print("n sentences:",len(L),"mean len %.2f  sd %.2f  cv %.3f"%(L.mean(),L.std(ddof=1),L.std(ddof=1)/L.mean()))

def acf1(x):
    x=np.asarray(x,float); x=x-x.mean()
    if len(x)<3 or x.var()==0: return float('nan')
    return float((x[:-1]*x[1:]).sum()/ (x*x).sum())

def mad_succ(x):
    """Mean absolute successive difference, normalised by mean -- a 'variety' index
    that is NOT the SD: it measures local alternation, not global spread."""
    x=np.asarray(x,float)
    if len(x)<2: return float('nan')
    return float(np.abs(np.diff(x)).mean()/x.mean())

def lex_overlap(sents_tokens):
    """Adjacent-sentence content-word type overlap (Jaccard), a cohesion proxy."""
    vals=[]
    for a,b in zip(sents_tokens[:-1],sents_tokens[1:]):
        A={t.lower_ for t in a if not t.is_stop}; B={t.lower_ for t in b if not t.is_stop}
        if not A or not B: continue
        vals.append(len(A&B)/len(A|B))
    return float(np.mean(vals)) if vals else float('nan')

def rep_rate(tokens):
    """token/type repetition rate = 1 - V/N (raw; length-dependent, shown to prove it)"""
    return 1.0-len(set(tokens))/len(tokens)

random.seed(5)
print()
print(f"{'nSent':>6} {'meanL':>7} {'sdL':>7} {'cvL':>7} {'ACF1':>7} {'MADsucc':>8} {'Overlap':>8}")
rows=[]
for K in (10,20,30,50,80,120,200,400,800):
    if K>len(sents)-2: break
    a=[];b=[];c=[];d=[];e=[];f=[]
    for _ in range(40):
        s=random.randint(0,len(sents)-K)
        seg=sents[s:s+K]; ll=np.array([len(x) for x in seg],float)
        a.append(ll.mean()); b.append(ll.std(ddof=1)); c.append(ll.std(ddof=1)/ll.mean())
        d.append(acf1(ll)); e.append(mad_succ(ll)); f.append(lex_overlap(seg))
    print(f"{K:>6} {np.mean(a):>7.2f} {np.mean(b):>7.2f} {np.mean(c):>7.4f} {np.nanmean(d):>7.4f} {np.mean(e):>8.4f} {np.nanmean(f):>8.4f}")
    rows.append((K,np.mean(a),np.mean(b),np.mean(c),np.nanmean(d),np.mean(e),np.nanmean(f)))

# REDUNDANCY: correlate the candidates across many windows
print()
print("REDUNDANCY CHECK (Pearson r across 300 windows of 40 sentences):")
K=40; feats={k:[] for k in ("meanL","sdL","cvL","ACF1","MADsucc","Overlap","repRate")}
for _ in range(300):
    s=random.randint(0,len(sents)-K); seg=sents[s:s+K]
    ll=np.array([len(x) for x in seg],float)
    toks=[t.lower_ for x in seg for t in x]
    feats["meanL"].append(ll.mean()); feats["sdL"].append(ll.std(ddof=1))
    feats["cvL"].append(ll.std(ddof=1)/ll.mean()); feats["ACF1"].append(acf1(ll))
    feats["MADsucc"].append(mad_succ(ll)); feats["Overlap"].append(lex_overlap(seg))
    feats["repRate"].append(rep_rate(toks))
names=list(feats); M=np.array([feats[n] for n in names],float)
ok=~np.isnan(M).any(axis=0); M=M[:,ok]
C=np.corrcoef(M)
print("        "+" ".join(f"{n:>8}" for n in names))
for i,n in enumerate(names):
    print(f"{n:>8}"+" ".join(f"{C[i,j]:>8.3f}" for j in range(len(names))))
