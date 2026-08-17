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


rows={}
with open(_norms_path()) as f:
    r=csv.DictReader(f); k0=None
    for row in r:
        k0=k0 or list(row.keys())[0]; rows[row[k0]]=row
def num(v,c):
    try: return float(rows[v][c])
    except: return None
WC=num('WC','Yelp_mean')  # 99.254
print("="*104)
print("7. THE YELP NATURAL EXPERIMENT: LIWC's own EMPIRICAL error at ~100 words")
print("   Manual p.38 (line 1669): Yelp entries were 'reviews that were exactly 100 words';")
print("   after cleaning mean WC = 99, SD = 1.33. So the Yelp SD column IS the observed")
print("   document-to-document SD of each LIWC variable at a fixed 100-word length --")
print("   i.e. the real standard error of a single 100-word marketing-length text.")
print("="*104)
sel=["function","Linguistic","AllPunc","Period","Comma","QMark","Exclam","BigWords","Dic","pronoun",
     "ppron","i","we","you","ipron","det","article","prep","auxverb","adverb","conj","negate",
     "verb","adj","tone_pos","tone_neg","emotion","emo_pos","emo_neg","emo_anger","emo_anx",
     "insight","cause","tentat","certitude","differ","affiliation","achieve","power",
     "prosocial","polite","conflict","moral","risk","reward","curiosity","allure",
     "wellness","mental","lack","fulfill","memory","fatigue","Analytic","Clout","Authentic","Tone","WPS"]
print(f"{'var':<12}{'mean%':>8}{'obsSD':>8}{'binSD':>8}{'obs/bin':>9}{'95%CI width':>12}{'CIwidth/mean':>14}{'regSD':>8}{'CI/regSD':>10}")
REG=["Applications","Blogs","Conversations","Emails","Facebook","Movies","Novels","NYT",
     "Reddit","Short Stories","SOC","Speeches","TAT","Tweets","Yelp"]
ratios=[]
for v in sel:
    mn=num(v,'Yelp_mean'); s=num(v,'Yelp_sd')
    if mn is None or s is None: continue
    regsd=st.stdev([num(v,rg+'_mean') for rg in REG])
    ci=3.92*s
    if v in ('Analytic','Clout','Authentic','Tone','WPS'):
        binsd=float('nan'); ratio=float('nan')
        print(f"{v:<12}{mn:>8.2f}{s:>8.2f}{'--':>8}{'--':>9}{ci:>12.2f}{100*ci/mn:>13.0f}%{regsd:>8.2f}{ci/regsd:>10.2f}")
    else:
        binsd=100*math.sqrt((mn/100)*(1-mn/100)/WC)
        if binsd<=0: continue
        ratio=s/binsd; ratios.append(ratio)
        print(f"{v:<12}{mn:>8.2f}{s:>8.2f}{binsd:>8.2f}{ratio:>9.2f}{ci:>12.2f}{100*ci/mn:>13.0f}%{regsd:>8.2f}{ci/regsd:>10.2f}")
print(f"\nobs/bin ratio over these {len(ratios)} percentage vars: median {st.median(ratios):.2f}, min {min(ratios):.2f}, max {max(ratios):.2f}")
allr=[]
EXCL={'WC','WPS','Analytic','Clout','Authentic','Tone'}
for v in rows:
    if v in EXCL: continue
    mn=num(v,'Yelp_mean'); s=num(v,'Yelp_sd')
    if None in (mn,s) or mn<=0 or mn>=100: continue
    if mn==0: continue
    b=100*math.sqrt((mn/100)*(1-mn/100)/WC)
    allr.append(s/b)
allr.sort()
print(f"All {len(allr)} pct vars at fixed 100 words: median obs/bin = {st.median(allr):.2f}, p10={allr[len(allr)//10]:.2f}, p90={allr[9*len(allr)//10]:.2f}")
print("=> The binomial model is a GOOD approximation once document length is held fixed at 100 words.")
print("   The large design effects in longer registers are driven by BETWEEN-DOCUMENT topic/author")
print("   heterogeneity, not by within-document word dependence.")
