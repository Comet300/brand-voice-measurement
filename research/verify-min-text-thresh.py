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


REG=["Applications","Blogs","Conversations","Emails","Facebook","Movies","Novels","NYT",
     "Reddit","Short Stories","SOC","Speeches","TAT","Tweets","Yelp"]
rows={}
with open(_norms_path()) as f:
    r=csv.DictReader(f); k0=None
    for row in r:
        k0=k0 or list(row.keys())[0]; rows[row[k0]]=row
def num(v,c):
    try: return float(rows[v][c])
    except: return None

print("="*100)
print("8. DO THE SUMMARY VARIABLES' SDs SHRINK LIKE 1/sqrt(N)? (test against register length)")
print("="*100)
print(f"{'register':<15}{'WC':>8}"+"".join(f"{v:>11}" for v in ('Analytic','Clout','Authentic','Tone')))
for rg in sorted(REG, key=lambda r: num('WC',r+'_mean')):
    print(f"{rg:<15}{num('WC',rg+'_mean'):>8.0f}"+"".join(f"{num(v,rg+'_sd'):>11.2f}" for v in ('Analytic','Clout','Authentic','Tone')))
print("\nNo 1/sqrt(WC) trend: SDs are 8-33 at every length. Because these SDs mix SAMPLING error")
print("with GENUINE between-document variation, they cannot be decomposed from published data.")
print("The Yelp column is the only one where length is held constant, so it is the only")
print("register whose SD is interpretable as (mostly) the error of a single short text.")

print("\n"+"="*100)
print("9. MINIMUM N PER TIER. Criterion: 95% CI half-width <= 1/3 of the variable's")
print("   between-register SD (the full Twitter-to-NYT dynamic range). Calibration factor")
print("   1.26 applied (median observed/binomial ratio measured on LIWC's own 100-word Yelp corpus).")
print("="*100)
K=1.26
def Nreq(p, target_halfwidth):
    # 1.96*K*100*sqrt(p(1-p)/N) <= target
    return (1.96*K*100)**2 * (p/100)*(1-p/100) / target_halfwidth**2
tiers={
 "(b) high base-rate function words (p>5%)":
   ["function","Linguistic","Dic","BigWords","pronoun","ppron","ipron","det","article","prep",
    "auxverb","adverb","conj","verb","adj","quantity","AllPunc","Period","Comma","i","allure",
    "Perception","space","focuspresent","focuspast","Cognition","cogproc","Social","socrefs","time"],
 "(c) mid base-rate psychological (0.5% <= p <= 5%)":
   ["tone_pos","tone_neg","emotion","emo_pos","insight","cause","discrep","tentat","certitude",
    "differ","affiliation","achieve","power","Drives","Affect","socbehav","prosocial","allnone",
    "you","we","they","shehe","negate","motion","visual","feeling","need","want","acquire",
    "curiosity","work","health","leisure","polite","QMark","Exclam","emo_neg","focusfuture"],
 "(d) low base-rate (p < 0.5%)":
   ["moral","risk","reward","conflict","emo_anger","emo_anx","emo_sad","wellness","mental",
    "lack","fulfill","fatigue","memory","illness","substances","sexual","death","friend",
    "family","religion","ethnicity","filler","assent","nonflu","attention","auditory"],
}
for tname, vs in tiers.items():
    print(f"\n### {tname}")
    print(f"{'var':<14}{'p%':>7}{'regSD':>8}{'target±':>9}"+"".join(f"{('N@'+lab):>12}" for lab in ('1/3regSD','1/2regSD','20%rel','10%rel')))
    res=[]
    for v in vs:
        p=num(v,'Total_mean')
        if p is None or p<=0: continue
        regsd=st.stdev([num(v,rg+'_mean') for rg in REG])
        t3=regsd/3; t2=regsd/2
        n3=Nreq(p,t3); n2=Nreq(p,t2)
        n20=Nreq(p,0.20*p); n10=Nreq(p,0.10*p)
        res.append((n3,v,p,regsd,t3,n2,n20,n10))
    res.sort()
    for n3,v,p,regsd,t3,n2,n20,n10 in res:
        print(f"{v:<14}{p:>7.2f}{regsd:>8.2f}{t3:>9.3f}{n3:>12,.0f}{n2:>12,.0f}{n20:>12,.0f}{n10:>12,.0f}")
    ns=[x[0] for x in res]
    print(f"  -> tier median N(1/3 regSD) = {st.median(ns):,.0f} ; 75th pct = {sorted(ns)[3*len(ns)//4]:,.0f} ; max = {max(ns):,.0f}")
