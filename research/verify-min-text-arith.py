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
    r=csv.DictReader(f)
    for row in r:
        rows[row[list(row.keys())[0]]]=row

def m(v,reg): 
    x=rows[v][reg+'_mean']
    return float(x) if x not in (None,'') else None
def sd(v,reg):
    x=rows[v][reg+'_sd']
    return float(x) if x not in (None,'') else None

NS=[50,100,300,1000,5000,25000]

def se(p,N): return 100*math.sqrt(p/100*(1-p/100)/N)

# ---- Table A: representative categories across base-rate range ----
cats = [
 ("function","very high"),("Linguistic","very high"),("AllPunc","structural"),
 ("BigWords","structural"),("pronoun","high"),("prep","high"),("article","high"),
 ("auxverb","high"),("adverb","high"),("i","mid-high"),("you","mid-high"),
 ("tone_pos","mid"),("insight","mid"),("affiliation","mid"),("achieve","mid"),
 ("power","mid"),("certitude","low"),("emo_pos","mid"),("emo_neg","low"),
 ("moral","low"),("risk","low"),("reward","low"),("polite","low"),
 ("emo_anger","very low"),("emo_anx","very low"),("wellness","very low"),
 ("lack","very low"),("memory","very low"),("fulfill","very low"),
]
print("="*110)
print("TABLE A: binomial SE (percentage points) and relative SE (%) of a LIWC percentage at N words")
print("p = LIWC-22 published Total mean (pooled across all 15 Test Kitchen corpora)")
print("="*110)
hdr = f"{'var':<12}{'p%':>7}{'lattice@50':>11}"+"".join(f"{('SE@'+str(n)):>10}" for n in NS)
print(hdr)
for c,_ in cats:
    p=float(rows[c]['Total_mean'])
    line=f"{c:<12}{p:>7.3f}{100/50:>11.2f}"
    for n in NS: line+=f"{se(p,n):>10.3f}"
    print(line)
print()
hdr = f"{'var':<12}{'p%':>7}"+"".join(f"{('relSE@'+str(n)):>11}" for n in NS)
print(hdr)
for c,_ in cats:
    p=float(rows[c]['Total_mean'])
    line=f"{c:<12}{p:>7.3f}"
    for n in NS: line+=f"{100*se(p,n)/p:>10.0f}%"
    print(line)
print()
print("P(zero hits in N words) = (1-p)^N")
hdr=f"{'var':<12}{'p%':>7}"+"".join(f"{('P0@'+str(n)):>11}" for n in NS)
print(hdr)
for c,_ in cats:
    p=float(rows[c]['Total_mean'])/100
    line=f"{c:<12}{p*100:>7.3f}"
    for n in NS: line+=f"{(1-p)**n:>10.3f} "
    print(line)
