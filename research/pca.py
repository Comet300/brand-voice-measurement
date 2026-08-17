"""PCA on the published LIWC-22 norm table to measure effective dimensionality.
Run from the norms/ directory (needs liwc22_norms.csv) with numpy available."""
import csv, numpy as np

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
CORP=["Applications","Blogs","Conversations","Emails","Facebook","Movies","Novels","NYT",
      "Reddit","Short Stories","SOC","Speeches","TAT","Tweets","Yelp"]
names=[];M=[]
for r in rows:
    if r['variable']=='WC': continue
    try: vals=[float(r[c+'_mean']) for c in CORP]
    except (ValueError,TypeError,KeyError): continue
    if len(vals)==15: names.append(r['variable']); M.append(vals)
X=np.array(M)
Z=(X-X.mean(1,keepdims=True))/(X.std(1,keepdims=True)+1e-12)
U,S,Vt=np.linalg.svd(Z-Z.mean(0), full_matrices=False)
ev=S**2/ (S**2).sum()
print("matrix:",X.shape)
for i,e in enumerate(ev[:8]): print(f"PC{i+1}: {100*e:5.1f}%  cum {100*ev[:i+1].sum():5.1f}%")
print(f"participation ratio: {(ev.sum()**2)/(ev**2).sum():.2f}")
scores=(Z-Z.mean(0)).T @ U[:,:2]
for i,c in enumerate(CORP): print(f"  {c:>15}: PC1={scores[i,0]:8.2f} PC2={scores[i,1]:8.2f}")
