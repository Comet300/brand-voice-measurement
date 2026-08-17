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


REG = ["Applications","Blogs","Conversations","Emails","Facebook","Movies","Novels","NYT",
       "Reddit","Short Stories","SOC","Speeches","TAT","Tweets","Yelp"]
rows={}
with open(_norms_path()) as f:
    r=csv.DictReader(f); k0=None
    for row in r:
        k0=k0 or list(row.keys())[0]
        rows[row[k0]]=row
def num(v,c):
    x=rows[v][c]
    try: return float(x)
    except: return None

EXCL={'WC','WPS','Analytic','Clout','Authentic','Tone'}
pctvars=[v for v in rows if v not in EXCL]
print(f"{len(pctvars)} percentage variables")

print("\n=== DESIGN EFFECT (variance inflation) = (observed SD / binomial SD)^2 ===")
print("binomial SD of a percentage for a document of WC words = 100*sqrt(p(1-p)/WC)")
print(f"{'register':<15}{'WC':>8}{'median deff':>13}{'p25':>8}{'p75':>8}{'max':>9}{'maxvar':<12}")
allde={}
for reg in REG:
    wc = num('WC', reg+'_mean')
    des=[]
    for v in pctvars:
        p=num(v,reg+'_mean'); s=num(v,reg+'_sd')
        if p is None or s is None or p<=0 or p>=100: continue
        binsd = 100*math.sqrt((p/100)*(1-p/100)/wc)
        if binsd<=0: continue
        des.append(((s/binsd)**2, v))
    des.sort()
    vals=[d for d,_ in des]
    allde[reg]=des
    print(f"{reg:<15}{wc:>8.0f}{st.median(vals):>13.1f}{vals[len(vals)//4]:>8.1f}{vals[3*len(vals)//4]:>8.1f}{vals[-1]:>9.1f} {des[-1][1]:<12}")

# per-variable median design effect across registers
print("\n=== per-variable median design effect across the 15 registers ===")
pv={}
for v in pctvars:
    ds=[]
    for reg in REG:
        wc=num('WC',reg+'_mean'); p=num(v,reg+'_mean'); s=num(v,reg+'_sd')
        if None in (p,s) or p<=0 or p>=100: continue
        binsd=100*math.sqrt((p/100)*(1-p/100)/wc)
        ds.append((s/binsd)**2)
    if ds: pv[v]=st.median(ds)
sel=["function","Linguistic","AllPunc","BigWords","pronoun","prep","article","auxverb","adverb",
     "i","you","tone_pos","insight","affiliation","achieve","power","certitude","emo_pos",
     "emo_neg","moral","risk","reward","polite","emo_anger","emo_anx","wellness","lack","memory","fulfill"]
for v in sel:
    if v in pv: print(f"  {v:<14} deff={pv[v]:>8.1f}   -> SE inflation factor {math.sqrt(pv[v]):>5.1f}x  -> N multiplier {pv[v]:>7.1f}x")
allvals=sorted(pv.values())
print(f"\nAll {len(allvals)} pct vars: median deff={st.median(allvals):.1f}, p10={allvals[len(allvals)//10]:.1f}, p90={allvals[9*len(allvals)//10]:.1f}, min={allvals[0]:.2f}, max={allvals[-1]:.1f}")
