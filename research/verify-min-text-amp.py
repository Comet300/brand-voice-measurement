import csv, math, statistics as st, random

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
TERMS=[('article',+1),('prep',+1),('ppron',-1),('ipron',-1),('auxverb',-1),('conj',-1),('adverb',-1),('negate',-1)]
cdis=[];ans=[]
for reg in REG:
    p={v:num(v,reg+'_mean')/100 for v,_ in TERMS}
    cdis.append(30+100*sum(a*p[v] for v,a in TERMS)); ans.append(num('Analytic',reg+'_mean'))
# OLS Analytic ~ CDI
mx=st.mean(cdis);my=st.mean(ans)
b=sum((x-mx)*(y-my) for x,y in zip(cdis,ans))/sum((x-mx)**2 for x in cdis)
a=my-b*mx
r=sum((x-mx)*(y-my) for x,y in zip(cdis,ans))/math.sqrt(sum((x-mx)**2 for x in cdis)*sum((y-my)**2 for y in ans))
print("="*100)
print("4. PERCENTILE AMPLIFICATION: how CDI sampling error maps onto the 1-100 Analytic scale")
print("="*100)
print(f"OLS across 15 registers: Analytic = {a:.2f} + {b:.3f} * CDI ;  r = {r:.4f}, r^2={r*r:.4f}")
print(f"So 1 CDI point ~= {b:.2f} Analytic percentile points near the middle of the distribution.")
p={v:num(v,'Total_mean')/100 for v,_ in TERMS}
vu=sum((A**2)*p[v] for v,A in TERMS)-(sum(A*p[v] for v,A in TERMS))**2
print(f"\n{'N':>7}{'SE(CDI)':>10}{'SE(Analytic) pts':>19}{'95% CI width (Analytic pts)':>30}")
for nn in [50,100,300,1000,5000,25000]:
    se=100*math.sqrt(vu/nn); print(f"{nn:>7}{se:>10.2f}{se*b:>19.1f}{3.92*se*b:>30.1f}")
print("\nDesign-effect-corrected (x sqrt(6.7) = 2.59, the median overdispersion factor):")
for nn in [50,100,300,1000,5000,25000]:
    se=100*math.sqrt(vu/nn)*math.sqrt(6.7); print(f"{nn:>7}{se:>10.2f}{se*b:>19.1f}{3.92*se*b:>30.1f}")

# ---------- 5. Minimum detectable difference between two brands ----------
print("\n"+"="*100)
print("5. MINIMUM DETECTABLE DIFFERENCE between two brands (each N words), alpha=.05 two-sided, 80% power")
print("   MDD = 2.80 * sqrt(2) * SE_single   (z_.975+z_.80=2.80), SE includes design effect")
print("="*100)
sel=[("function",11.8),("Linguistic",14.0),("AllPunc",50.9),("BigWords",15.2),("pronoun",10.8),
     ("prep",3.0),("article",4.8),("auxverb",6.6),("i",16.3),("you",9.3),("tone_pos",8.8),
     ("insight",5.5),("affiliation",9.3),("power",9.4),("certitude",4.6),("emo_pos",6.9),
     ("moral",5.0),("risk",3.8),("reward",3.9),("polite",6.0),("emo_anger",3.9),
     ("wellness",4.6),("lack",3.8),("memory",2.9),("fulfill",2.2)]
NS=[50,100,300,1000,5000,25000,100000]
# real between-register spread as the yardstick for "is this difference big?"
print(f"{'var':<12}{'p%':>7}{'regSD':>7}{'deff':>6}"+"".join(f"{('MDD@'+str(n)):>11}" for n in NS))
for v,de in sel:
    p=num(v,'Total_mean')
    regsd=st.stdev([num(v,rg+'_mean') for rg in REG])
    line=f"{v:<12}{p:>7.2f}{regsd:>7.2f}{de:>6.1f}"
    for nn in NS:
        se=100*math.sqrt((p/100)*(1-p/100)/nn)*math.sqrt(de)
        line+=f"{2.80*math.sqrt(2)*se:>11.3f}"
    print(line)
print("\nSame, expressed as a MULTIPLE of the variable's entire between-register SD")
print("(a value >1 means the smallest detectable brand difference is bigger than the whole")
print(" Twitter-to-NYT spread of that variable -- i.e. the comparison is uninformative)")
print(f"{'var':<12}"+"".join(f"{('@'+str(n)):>11}" for n in NS))
for v,de in sel:
    p=num(v,'Total_mean'); regsd=st.stdev([num(v,rg+'_mean') for rg in REG])
    line=f"{v:<12}"
    for nn in NS:
        se=100*math.sqrt((p/100)*(1-p/100)/nn)*math.sqrt(de)
        line+=f"{2.80*math.sqrt(2)*se/regsd:>11.2f}"
    print(line)
