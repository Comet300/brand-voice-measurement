import csv, math, statistics as st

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



rows=list(csv.DictReader(open(_norms_path())))
CORPORA=["Applications","Blogs","Conversations","Emails","Facebook","Movies","Novels","NYT","Reddit","Short Stories","SOC","Speeches","TAT","Tweets","Yelp"]

print("="*120)
print("SIGNAL-TO-NOISE: minimum corpus size N at which sampling error is small vs REAL between-register variation")
print()
print("  signal  = SD of the 15 published corpus MEANS for that variable = how much the variable genuinely")
print("            moves between real, different kinds of text (Tweets vs NYT vs Novels vs Conversations).")
print("  noise   = binomial SE of estimating that percentage from N words.")
print("  N_req   = smallest N where noise <= signal/3  (i.e. measurement error is <=1/3 of the real effect scale).")
print("="*120)
print(f"{'variable':>15} {'p(Total)':>9} {'min':>7} {'max':>7} {'signal SD':>10} {'N_req':>9}   {'verdict'}")
print("-"*120)

out=[]
for r in rows:
    v=r['variable']
    if v in ("WC","Analytic","Clout","Authentic","Tone","WPS"): continue  # not simple percentages
    try:
        means=[float(r[c+"_mean"]) for c in CORPORA if r.get(c+"_mean")]
        p=float(r["Total_mean"])
    except (ValueError, KeyError, TypeError): continue
    if len(means)<10 or p<=0: continue
    sig=st.stdev(means)
    if sig<=0: continue
    pp=p/100.0
    # solve 100*sqrt(p(1-p)/N) = sig/3  ->  N = p(1-p)/((sig/300)^2)
    N=pp*(1-pp)/((sig/300.0)**2)
    out.append((v,p,min(means),max(means),sig,N))

out.sort(key=lambda x:x[5])
for v,p,lo,hi,sig,N in out:
    if N<=300: verdict="usable on a single page"
    elif N<=1500: verdict="needs a few pages"
    elif N<=10000: verdict="needs a real corpus"
    elif N<=50000: verdict="needs a LARGE corpus"
    else: verdict="effectively unmeasurable for brand copy"
    print(f"{v:>15} {p:9.2f} {lo:7.2f} {hi:7.2f} {sig:10.2f} {N:9.0f}   {verdict}")

print()
print("="*120)
print("SUMMARY BY THRESHOLD")
print("="*120)
for lim,lbl in [(300,'<=300 words'),(1500,'<=1,500'),(10000,'<=10,000'),(50000,'<=50,000'),(10**9,'>50,000')]:
    grp=[v for v,_,_,_,_,N in out if N<=lim]
    print(f"  {lbl:>12}: {len(grp):3d} of {len(out)} variables cumulatively usable")
print()
print("  Variables needing >50,000 words to resolve against real register variation:")
big=[v for v,_,_,_,_,N in out if N>50000]
print("   ", ", ".join(big) if big else "(none)")
