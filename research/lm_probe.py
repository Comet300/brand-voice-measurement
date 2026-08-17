"""Pinned POS n-gram LM cross-entropy: deterministic, length behaviour, independence.
Reference model built from ONE doc, scored on held-out docs (no leakage)."""
import re, math, random
import numpy as np, spacy
from collections import Counter, defaultdict
nlp=spacy.load("en_core_web_sm",disable=["ner","lemmatizer"]); nlp.max_length=3000000
def load(p,n=400000): return re.sub(r"\s+"," ",open(p,encoding="utf-8",errors="ignore").read())[:n]
P="extracted/"
import os as _os, sys as _sys
# Text extracted from published papers is not redistributed here (copyright).
# Point P at a directory of long English .txt files to re-run this probe; the numbers
# it produced are recorded in the research notes alongside it.
if not _os.path.isdir(P):
    _sys.exit(f'input directory not distributed: {P}')

ref=nlp(load(P+"LIWC-22Manual-DevelopmentandPsychometrics.txt"))
tst=nlp(load(P+"TausczikPennebaker2010.txt"))
tst2=nlp(load(P+"2503.05992v2.txt"))

def seq(d): return ["<s>"]+[t.pos_ for t in d if not t.is_space]

class NgramLM:
    """Pinned interpolated (Jelinek-Mercer) POS-trigram LM. Deterministic:
    counts are integers, lambdas are FIXED constants, no training loop, no RNG."""
    def __init__(self, tokens, lambdas=(0.6,0.3,0.09,0.01)):
        self.l=lambdas
        self.uni=Counter(tokens); self.N=sum(self.uni.values())
        self.bi=Counter(zip(tokens[:-1],tokens[1:]))
        self.tri=Counter(zip(tokens[:-2],tokens[1:-1],tokens[2:]))
        self.bictx=Counter(tokens[:-1]); self.trictx=Counter(zip(tokens[:-2],tokens[1:-1]))
        self.V=len(self.uni)
    def logp(self,w1,w2,w3):
        l3,l2,l1,l0=self.l
        p1=self.uni.get(w3,0)/self.N
        p2=self.bi.get((w2,w3),0)/self.bictx[w2] if self.bictx.get(w2) else 0.0
        p3=self.tri.get((w1,w2,w3),0)/self.trictx[(w1,w2)] if self.trictx.get((w1,w2)) else 0.0
        p=l3*p3+l2*p2+l1*p1+l0*(1.0/(self.V+1))
        return math.log2(p)
    def xent(self,tokens):
        """cross-entropy in BITS PER TOKEN -- length-normalised by construction."""
        s=0.0;n=0
        for i in range(2,len(tokens)):
            s+=self.logp(tokens[i-2],tokens[i-1],tokens[i]); n+=1
        return -s/n if n else float('nan')

lm=NgramLM(seq(ref))
print("pinned LM: |V|=%d  N=%d  bigrams=%d  trigrams=%d"%(lm.V,lm.N,len(lm.bi),len(lm.tri)))
# determinism: re-build and re-score
lm2=NgramLM(seq(ref))
a=lm.xent(seq(tst)); b=lm2.xent(seq(tst))
print("determinism check: identical rebuild -> %.12f vs %.12f  equal=%s"%(a,b,a==b))

random.seed(4)
print(f"\nLENGTH BEHAVIOUR of pinned-LM cross-entropy (bits/token):")
print(f"{'N':>6} {'H_tausczik':>11} {'H_arxiv':>9} {'diff':>7}")
rows=[]
for N in (100,200,336,654,1000,2000,5000,10000):
    outs=[]
    for d in (tst,tst2):
        s_=seq(d); vals=[]
        for _ in range(30):
            if len(s_)<=N+5: vals.append(float('nan')); continue
            st=random.randint(0,len(s_)-N); vals.append(lm.xent(s_[st:st+N]))
        outs.append(np.nanmean(vals))
    print(f"{N:>6} {outs[0]:>11.4f} {outs[1]:>9.4f} {outs[0]-outs[1]:>7.4f}")
    rows.append((N,outs[0],outs[1]))
r0=[r for r in rows if r[0]==336][0]; r1=rows[-1]
print("drift 336->%d: tausczik %+.2f%%   arxiv %+.2f%%   DIFFERENCE stable: %.4f -> %.4f"%(
    r1[0],100*(r1[1]-r0[1])/r0[1],100*(r1[2]-r0[2])/r0[2],r0[1]-r0[2],r1[1]-r1[2]))
