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
        k0=k0 or list(row.keys())[0]; rows[row[k0]]=row
def num(v,c):
    try: return float(rows[v][c])
    except: return None
print("="*112)
print("6. BETWEEN-DOCUMENT (cluster) STANDARD ERROR -- uses ONLY LIWC's published means and SDs.")
print("   For a brand corpus of K documents drawn from a population with document-level SD s:")
print("        SE(brand rate) = s / sqrt(K)     and total words N = K * (mean doc length)")
print("   I use the two registers closest to marketing copy in length: NYT (744 wds/doc, formal")
print("   published prose) and Yelp (99 wds/doc, short promotional-ish consumer copy).")
print("="*112)
sel=["function","Linguistic","AllPunc","Exclam","QMark","BigWords","pronoun","article","prep",
     "auxverb","i","you","tone_pos","tone_neg","insight","affiliation","power","achieve",
     "certitude","emo_pos","polite","moral","risk","reward","emo_anger","wellness","lack","memory","fulfill",
     "Analytic","Clout","Authentic","Tone","WPS"]
for reg in ("NYT","Yelp","Blogs"):
    wc=num('WC',reg+'_mean')
    print(f"\n--- reference register: {reg}  (mean {wc:.0f} words/document) ---")
    Ks=[1,2,5,10,25,50,100,250]
    print(f"{'var':<12}{'mean':>8}{'docSD':>8}   "+ "".join(f"{('K='+str(k)):>9}" for k in Ks))
    print(f"{'':<12}{'':>8}{'':>8}   "+ "".join(f"{('N='+str(int(k*wc))):>9}" for k in Ks))
    for v in sel:
        mn=num(v,reg+'_mean'); s=num(v,reg+'_sd')
        if mn is None or s is None: continue
        line=f"{v:<12}{mn:>8.2f}{s:>8.2f}   "
        for k in Ks: line+=f"{s/math.sqrt(k):>9.2f}"
        print(line)
