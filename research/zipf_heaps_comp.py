"""Zipf exponent (Clauset discrete MLE, xmin=1 per Moreno-Sanchez), Heaps exponent,
compression ratio -- all vs text length. Which are length-stable?"""
import re, math, random, gzip, bz2, lzma
from collections import Counter
import numpy as np

TXT="extracted/TausczikPennebaker2010.txt"
import os as _os, sys as _sys
# This probe needs any long English plain-text file. The original used text extracted from a
# published paper, which is not redistributed here for copyright reasons. Point TXT at any
# long English text to reproduce the method; the recorded numbers are in the research notes.
if not _os.path.exists(TXT):
    _sys.exit(f'input not distributed: {TXT}\n'
              'Set TXT to any long English plain-text file to run this probe.')

raw=open(TXT,encoding="utf-8",errors="ignore").read()
toks=re.findall(r"[a-z']+",raw.lower())

def hurwitz(a, q, terms=200000):
    # zeta(a,q) = sum_{n=0..inf} (n+q)^-a  -- direct sum + Euler-Maclaurin tail
    N=2000
    s=sum((n+q)**(-a) for n in range(N))
    # tail integral approx
    s += ((N+q)**(1-a))/(a-1) - 0.5*(N+q)**(-a)
    return s

def zipf_mle_beta(freqs):
    """MLE of beta for discrete power law P(f) ~ f^-beta on frequency values f>=1
    (Moreno-Sanchez et al. 2016 f1: lower bound fixed at a=1).
    Solve max_beta L = -n ln zeta(beta,1) - beta * sum ln f_i  by golden section."""
    f=np.asarray([x for x in freqs if x>=1],float)
    n=len(f); slog=np.log(f).sum()
    def negL(b):
        return n*math.log(hurwitz(b,1.0)) + b*slog
    lo,hi=1.0001,4.0
    gr=(math.sqrt(5)-1)/2
    a,b_=lo,hi
    c=b_-gr*(b_-a); d=a+gr*(b_-a)
    for _ in range(80):
        if negL(c)<negL(d): b_=d
        else: a=c
        c=b_-gr*(b_-a); d=a+gr*(b_-a)
    return (a+b_)/2

def heaps_exponent(seq):
    """V(N) = K N^beta. Fit by OLS on log-log of the type-token growth curve
    sampled at geometric N. (Naive; we report it to show its drift.)"""
    Ns=[]; Vs=[]; seen=set()
    for i,t in enumerate(seq,1):
        seen.add(t)
        if i>=32 and (i & (i-1))==0 or i==len(seq):
            Ns.append(i); Vs.append(len(seen))
    if len(Ns)<4: return float('nan'), float('nan')
    x=np.log(Ns); y=np.log(Vs)
    b,a=np.polyfit(x,y,1)
    return float(b), float(math.exp(a))

def comp_ratio(text, algo):
    raw_b=text.encode("utf-8")
    if algo=="gzip": comp=gzip.compress(raw_b, compresslevel=9, mtime=0)
    elif algo=="bz2": comp=bz2.compress(raw_b, 9)
    else: comp=lzma.compress(raw_b, preset=9)
    return len(comp)/len(raw_b)

random.seed(3)
print(f"{'N':>6} {'ZipfB':>7} {'HeapsB':>7} {'gzipR':>7} {'bz2R':>7} {'lzmaR':>7} {'V':>6} {'hapaxF':>7}")
rows=[]
for N in (200,336,654,1000,2000,5000,10000):
    if N>len(toks)-5: break
    zs=[];hs=[];g=[];b2=[];lz=[];vv=[];hx=[]
    for _ in range(15):
        s=random.randint(0,len(toks)-N)
        seg=toks[s:s+N]
        c=Counter(seg); fr=list(c.values())
        zs.append(zipf_mle_beta(fr))
        hb,_=heaps_exponent(seg); hs.append(hb)
        txt=" ".join(seg)
        g.append(comp_ratio(txt,"gzip")); b2.append(comp_ratio(txt,"bz2")); lz.append(comp_ratio(txt,"lzma"))
        vv.append(len(c)); hx.append(sum(1 for v in fr if v==1)/len(fr))
    print(f"{N:>6} {np.mean(zs):>7.3f} {np.mean(hs):>7.3f} {np.mean(g):>7.4f} {np.mean(b2):>7.4f} {np.mean(lz):>7.4f} {np.mean(vv):>6.0f} {np.mean(hx):>7.4f}")
    rows.append((N,np.mean(zs),np.mean(hs),np.mean(g),np.mean(b2),np.mean(lz),np.mean(hx)))

print()
print("DRIFT 336 -> 10000:")
r0=[r for r in rows if r[0]==336][0]; r1=rows[-1]
for i,nm in enumerate(["ZipfBeta","HeapsBeta","gzipRatio","bz2Ratio","lzmaRatio","hapaxFrac"],1):
    print(f"  {nm:11s} {r0[i]:8.4f} -> {r1[i]:8.4f}   drift {100*(r1[i]-r0[i])/abs(r0[i]):+7.1f}%")
