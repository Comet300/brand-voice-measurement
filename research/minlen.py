import csv, math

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
norms={r['variable']: r for r in rows}

# Use the 'Total' column as the pooled base rate
def rate(v):
    x=norms[v]['Total_mean']
    return float(x) if x else None

TIERS = [
 ("summary/structural", ["WPS","BigWords","Dic"]),
 ("very high base rate (function)", ["function","pronoun","det","prep","verb","auxverb","adverb","conj"]),
 ("high (major categories)",        ["Linguistic","Social","Cognition","cogproc","Affect","Perception","socbehav"]),
 ("mid (subcategories)",            ["ppron","i","you","we","article","negate","tone_pos","tone_neg","insight","differ","focuspast","focuspresent"]),
 ("low (specific constructs)",      ["affiliation","achieve","power","emotion","emo_pos","emo_neg","allnone","certitude","tentat","cause","discrep","work","money","tech","reward","risk","polite","prosocial","curiosity","focusfuture"]),
 ("very low (rare)",                ["emo_anx","emo_anger","emo_sad","memory","conflict","moral","friend","family","relig","death","fatigue","fulfill","swear","illness","wellness","mental"]),
]

Ns=[50,100,300,1000,5000,25000]
print("="*118)
print("BINOMIAL PRECISION OF A LIWC CATEGORY PERCENTAGE BY CORPUS SIZE")
print("Base rate p = LIWC-22 published 'Total' mean (all 15 Test Kitchen corpora pooled).")
print("SE = 100*sqrt(p(1-p)/N) in percentage points. '95% CI width' = 2*1.96*SE.")
print("="*118)
hdr = f"{'variable':>15} {'p (%)':>7} " + " ".join(f"{('N='+str(n)):>13}" for n in Ns)
for tname, vars in TIERS:
    print(f"\n### {tname}")
    print(hdr)
    print(" "*24 + " ".join(f"{'SE / CIw':>13}" for n in Ns))
    agg={n:[] for n in Ns}
    for v in vars:
        p=rate(v)
        if p is None: continue
        pp=p/100.0
        cells=[]
        for n in Ns:
            se=100*math.sqrt(max(pp*(1-pp),0)/n)
            ciw=2*1.96*se
            cells.append(f"{se:5.2f}/{ciw:5.2f}")
            agg[n].append((se,p))
        print(f"{v:>15} {p:7.2f} " + " ".join(f"{c:>13}" for c in cells))
    # relative error: how big is the CI compared to the value itself
    print(f"{'--> median rel.':>15} {'':>7} " + " ".join(
        f"{ (100*2*1.96*sorted(se for se,_ in agg[n])[len(agg[n])//2] / max(sorted(p for _,p in agg[n])[len(agg[n])//2],1e-9)) :12.0f}%" for n in Ns) + "   <- 95% CI width as % of the value")
