"""POS-tag entropy has a BOUNDED alphabet -> should converge. Word entropy does not.
Also: is POS entropy redundant with MATTR/MTLD (which we already ship)?"""
import re, math, random
from collections import Counter
import numpy as np
import spacy

nlp = spacy.load("en_core_web_sm", disable=["ner","lemmatizer"])
nlp.max_length = 3000000

TXT = "extracted/TausczikPennebaker2010.txt"
import os as _os, sys as _sys
# This probe needs any long English plain-text file. The original used text extracted from a
# published paper, which is not redistributed here for copyright reasons. Point TXT at any
# long English text to reproduce the method; the recorded numbers are in the research notes.
if not _os.path.exists(TXT):
    _sys.exit(f'input not distributed: {TXT}\n'
              'Set TXT to any long English plain-text file to run this probe.')

raw = open(TXT, encoding="utf-8", errors="ignore").read()
raw = re.sub(r"\s+", " ", raw)
doc = nlp(raw[:400000])
UPOS = [t.pos_ for t in doc if not t.is_space]
XPOS = [t.tag_ for t in doc if not t.is_space]
WORDS = [t.lower_ for t in doc if t.is_alpha]
print("tokens:", len(UPOS), "| distinct UPOS:", len(set(UPOS)), "| distinct XPOS:", len(set(XPOS)))

def H_ml(c):
    c = np.asarray(c, float); n = c.sum(); p = c/n
    return float(-(p*np.log(p)).sum())
def H_mm(c):
    c = np.asarray(c, float); n=c.sum(); m=(c>0).sum()
    return H_ml(c) + (m-1)/(2*n)
def H_cs(c):
    c = np.asarray(c, float); n=c.sum(); m1=int((c==1).sum())
    C = 1.0 - m1/n
    if C <= 0: C = 1.0/n
    p = C*c/n; den = 1.0-(1.0-p)**n
    return float(-(p*np.log(p)/den).sum())
def cts(seq): return np.array(list(Counter(seq).values()), float)

def mattr(words, w=50):
    if len(words) < w: return float('nan')
    vals=[len(set(words[i:i+w]))/w for i in range(len(words)-w+1)]
    return float(np.mean(vals))

def ngrams(seq, n): return [tuple(seq[i:i+n]) for i in range(len(seq)-n+1)]

# conditional POS bigram entropy H(t2|t1) = H(bigram) - H(unigram)
random.seed(11)
rows=[]
print()
hdr = f"{'N':>6} {'H_UPOS':>7} {'CS':>7} | {'H_XPOS':>7} {'CS':>7} | {'H_bi(U)':>8} {'Hcond':>7} | {'H_word':>7} {'MATTR50':>7}"
print(hdr)
for N in (100,200,336,500,654,1000,2000,5000,10000,20000,40000):
    if N > len(UPOS)-10: break
    a=[];b=[];c_=[];d=[];e=[];f=[];g=[];h=[]
    for _ in range(30):
        s=random.randint(0,len(UPOS)-N)
        u=UPOS[s:s+N]; x=XPOS[s:s+N]
        a.append(H_ml(cts(u))); b.append(H_cs(cts(u)))
        c_.append(H_ml(cts(x))); d.append(H_cs(cts(x)))
        hb=H_ml(cts(ngrams(u,2))); e.append(hb); f.append(hb-H_ml(cts(u)))
        w=[t for t in u]  # placeholder
        ws=WORDS[s:s+N] if s+N<=len(WORDS) else WORDS[-N:]
        g.append(H_ml(cts(ws))); h.append(mattr(ws,50))
    print(f"{N:>6} {np.mean(a):>7.4f} {np.mean(b):>7.4f} | {np.mean(c_):>7.4f} {np.mean(d):>7.4f} | {np.mean(e):>8.4f} {np.mean(f):>7.4f} | {np.mean(g):>7.3f} {np.mean(h):>7.4f}")
    rows.append((N,np.mean(a),np.mean(c_),np.mean(e),np.mean(f),np.mean(g),np.mean(h)))

print()
print("DRIFT 336 -> largest N (as fraction of the 336 value):")
r0=[r for r in rows if r[0]==336][0]; r1=rows[-1]
names=["H_UPOS","H_XPOS","H_bigramUPOS","H_cond","H_word","MATTR50"]
for i,nm in enumerate(names, start=1):
    print(f"  {nm:14s} {r0[i]:8.4f} -> {r1[i]:8.4f}   drift {100*(r1[i]-r0[i])/abs(r0[i]):+7.1f}%")
