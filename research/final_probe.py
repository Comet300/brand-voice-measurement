"""1) Is there a LENGTH-STABLE rhythm measure independent of mean & SD?
   2) Is POS-bigram entropy independent of CDI formality?
   3) Pinned n-gram LM cross-entropy: deterministic + length behaviour."""
import os as _os, sys as _sys
# Inputs not redistributed here: text extracted from published papers (copyright)
# and tables derived from a published taxonomy. Substitute equivalents to re-run;
# the numbers this produced are recorded in the research notes alongside it.
for _p in ['extracted/2503.05992v2.txt', 'extracted/LIWC-22Manual-DevelopmentandPsychometrics.txt', 'extracted/TausczikPennebaker2010.txt']:
    if not _os.path.exists(_p):
        _sys.exit(f'input not distributed: {_p}')

import re, math, random
import numpy as np, spacy
from collections import Counter, defaultdict

nlp=spacy.load("en_core_web_sm",disable=["ner","lemmatizer"]); nlp.max_length=3000000
def load(p,n=400000):
    return re.sub(r"\s+"," ",open(p,encoding="utf-8",errors="ignore").read())[:n]
docs={}
for nm,p in [("tausczik","extracted/TausczikPennebaker2010.txt"),
             ("liwcman","extracted/LIWC-22Manual-DevelopmentandPsychometrics.txt"),
             ("arxiv","extracted/2503.05992v2.txt")]:
    docs[nm]=nlp(load(p))

# ---------- 1) rhythm ----------
def vn_ratio(x):
    """von Neumann ratio: sum (x_i+1-x_i)^2 / sum (x-xbar)^2.  ~2(1-ACF1); =2 for white noise."""
    x=np.asarray(x,float)
    if len(x)<3: return float('nan')
    d=np.diff(x); den=((x-x.mean())**2).sum()
    return float((d*d).sum()/den) if den>0 else float('nan')
def gini(x):
    """Gini coefficient of the sentence-length distribution -- scale-free inequality,
    bounded [0,1), does NOT depend on the mean by construction."""
    x=np.sort(np.asarray(x,float)); n=len(x)
    if n<2 or x.sum()==0: return float('nan')
    return float((2*np.arange(1,n+1)-n-1).dot(x)/(n*x.sum()))
def qcd(x):
    """Quartile coefficient of dispersion (Q3-Q1)/(Q3+Q1) -- robust, scale-free."""
    q1,q3=np.percentile(x,[25,75])
    return float((q3-q1)/(q3+q1)) if (q3+q1)>0 else float('nan')

sents=[[t for t in s if t.is_alpha] for s in docs["tausczik"].sents]
sents=[s for s in sents if len(s)>=1]
print("LENGTH STABILITY of rhythm candidates (mean over 40 draws):")
print(f"{'nSent':>6} {'sdL':>7} {'cvL':>7} {'VNR':>7} {'Gini':>7} {'QCD':>7}")
random.seed(5); rows=[]
for K in (10,20,30,50,80,120,200,400,800):
    if K>len(sents)-2: break
    acc=defaultdict(list)
    for _ in range(40):
        s=random.randint(0,len(sents)-K); ll=np.array([len(x) for x in sents[s:s+K]],float)
        acc['sd'].append(ll.std(ddof=1)); acc['cv'].append(ll.std(ddof=1)/ll.mean())
        acc['vnr'].append(vn_ratio(ll)); acc['gini'].append(gini(ll)); acc['qcd'].append(qcd(ll))
    r=[K]+[np.nanmean(acc[k]) for k in ('sd','cv','vnr','gini','qcd')]
    print(f"{r[0]:>6} {r[1]:>7.2f} {r[2]:>7.4f} {r[3]:>7.4f} {r[4]:>7.4f} {r[5]:>7.4f}")
    rows.append(r)
r0=[r for r in rows if r[0]==30][0]; r1=rows[-1]
print("drift 30->%d sentences:"%r1[0], "  ".join(
    f"{nm}={100*(r1[i]-r0[i])/abs(r0[i]):+.1f}%" for i,nm in enumerate(['sdL','cvL','VNR','Gini','QCD'],1)))

# ---------- 2) POS-bigram entropy vs CDI formality ----------
CDI_POS_HINT="article prep pron aux conj adv neg"
def cdi_like(sp):
    """Unit-weighted CDI proxy from spaCy tags only (article/prep up, pron/aux/conj/adv/neg down).
    NOT the shipped CDI (no LIWC lists) -- a proxy adequate for a correlation check."""
    n=sum(1 for t in sp if t.is_alpha)
    if n==0: return float('nan')
    art=sum(1 for t in sp if t.lower_ in ("a","an","the"))
    prep=sum(1 for t in sp if t.tag_=="IN")
    pron=sum(1 for t in sp if t.pos_=="PRON")
    aux=sum(1 for t in sp if t.pos_=="AUX")
    conj=sum(1 for t in sp if t.pos_ in ("CCONJ","SCONJ"))
    adv=sum(1 for t in sp if t.pos_=="ADV")
    neg=sum(1 for t in sp if t.dep_=="neg" or t.lower_ in ("not","no","never","n't"))
    f=lambda k: 100.0*k/n
    return 30+f(art)+f(prep)-f(pron)-f(aux)-f(conj)-f(adv)-f(neg)
def H(c):
    c=np.asarray(list(c),float); n=c.sum(); p=c/n
    return float(-(p*np.log(p)).sum())
def ngr(s,k): return [tuple(s[i:i+k]) for i in range(len(s)-k+1)]

random.seed(9)
rec=defaultdict(list)
for nm,d in docs.items():
    toks=[t for t in d if not t.is_space]
    for _ in range(120):
        N=654
        if len(toks)<=N+5: continue
        s=random.randint(0,len(toks)-N); sp=toks[s:s+N]
        up=[t.pos_ for t in sp]
        rec['CDIproxy'].append(cdi_like(sp))
        rec['H_UPOS'].append(H(Counter(up).values()))
        rec['H_bi'].append(H(Counter(ngr(up,2)).values()))
        rec['Hcond'].append(H(Counter(ngr(up,2)).values())-H(Counter(up).values()))
        rec['H_tri'].append(H(Counter(ngr(up,3)).values()))
        w=[t.lower_ for t in sp if t.is_alpha]
        rec['H_word'].append(H(Counter(w).values()))
        rec['MATTR50'].append(np.mean([len(set(w[i:i+50]))/50 for i in range(max(1,len(w)-49))]))
        L=np.array([len(list(x)) for x in nlp(" ".join(t.text for t in sp)).sents],float)
        rec['meanSentL'].append(L.mean()); rec['cvSentL'].append(L.std(ddof=1)/L.mean() if len(L)>2 else np.nan)
names=list(rec); M=np.array([rec[n] for n in names],float)
ok=~np.isnan(M).any(axis=0); M=M[:,ok]
print(f"\nCORRELATIONS at 654 words, n={M.shape[1]} windows across 3 documents:")
C=np.corrcoef(M)
print("            "+" ".join(f"{n[:9]:>10}" for n in names))
for i,n in enumerate(names):
    print(f"{n[:11]:>11} "+" ".join(f"{C[i,j]:>10.3f}" for j in range(len(names))))
