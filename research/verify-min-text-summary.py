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

# ---------- 1. Analytic / CDI error propagation ----------
# CDI = 30 + article + prep - ppron - ipron - auxverb - conj - adverb - negate
TERMS=[('article',+1),('prep',+1),('ppron',-1),('ipron',-1),('auxverb',-1),('conj',-1),('adverb',-1),('negate',-1)]
print("="*100)
print("1. ANALYTIC (CDI) SAMPLING ERROR, by multinomial error propagation")
print("   CDI = 30 + article + prep - ppron - ipron - auxverb - conj - adverb - negate  (Pennebaker 2014)")
print("   Var(L) = (1/N)[ sum a_i^2 p_i - (sum a_i p_i)^2 ]   in proportion units; x100 for CDI points")
print("="*100)
cdi_by_reg={}
for reg in REG:
    p={v:num(v,reg+'_mean')/100 for v,_ in TERMS}
    cdi = 30 + 100*sum(a*p[v] for v,a in TERMS)
    s1 = sum((a**2)*p[v] for v,a in TERMS)
    s2 = (sum(a*p[v] for v,a in TERMS))**2
    var_unit = s1 - s2
    cdi_by_reg[reg]=(cdi,var_unit,num('Analytic',reg+'_mean'))
print(f"{'register':<15}{'CDI(recomputed)':>17}{'Analytic(pub)':>15}   SE of CDI at N=")
NS=[50,100,300,1000,5000,25000]
print(" "*47 + "".join(f"{n:>9}" for n in NS))
for reg in REG:
    cdi,vu,an=cdi_by_reg[reg]
    line=f"{reg:<15}{cdi:>17.2f}{an:>15.2f}   "
    line+=" "*8+"".join(f"{100*math.sqrt(vu/n):>9.2f}" for n in NS)
    print(line)
cdis=[cdi_by_reg[r][0] for r in REG]
ans=[cdi_by_reg[r][2] for r in REG]
# spearman
def rank(xs):
    s=sorted(range(len(xs)), key=lambda i:xs[i]); r=[0]*len(xs)
    for k,i in enumerate(s): r[i]=k
    return r
ra,rb=rank(cdis),rank(ans)
n=len(cdis); d2=sum((ra[i]-rb[i])**2 for i in range(n))
print(f"\nRecomputed-CDI vs published Analytic: Spearman rho = {1-6*d2/(n*(n*n-1)):.3f} (n=15 registers)")
print(f"CDI range across registers: {min(cdis):.1f} to {max(cdis):.1f}  (spread {max(cdis)-min(cdis):.1f} CDI pts, SD {st.stdev(cdis):.1f})")
vu_tot = None
p={v:num(v,'Total_mean')/100 for v,_ in TERMS}
vu_tot = sum((a**2)*p[v] for v,a in TERMS) - (sum(a*p[v] for v,a in TERMS))**2
print("\nAt LIWC's pooled Total base rates, SE of raw CDI (CDI points):")
for nn in NS:
    se=100*math.sqrt(vu_tot/nn)
    print(f"   N={nn:>6}: SE={se:6.2f} CDI pts;  95% CI width={3.92*se:6.2f};  as fraction of between-register CDI SD ({st.stdev(cdis):.1f}) = {se/st.stdev(cdis):.2f}")

# ---------- 2. Tone = tone_pos - tone_neg ----------
print("\n"+"="*100)
print("2. TONE proxy (Cohn 2004: posemo - negemo) SAMPLING ERROR")
print("="*100)
tp=num('tone_pos','Total_mean')/100; tn=num('tone_neg','Total_mean')/100
vu = (tp+tn) - (tp-tn)**2
tone_reg=[num('tone_pos',r+'_mean')-num('tone_neg',r+'_mean') for r in REG]
print(f"Total: tone_pos={tp*100:.2f}%, tone_neg={tn*100:.2f}%, diff={100*(tp-tn):.2f} pts")
print(f"Between-register spread of (pos-neg): {min(tone_reg):.2f} to {max(tone_reg):.2f}, SD={st.stdev(tone_reg):.2f}")
for nn in NS:
    se=100*math.sqrt(vu/nn)
    print(f"   N={nn:>6}: SE={se:5.2f} pts;  95% CI width={3.92*se:5.2f}; SE/betweenRegSD={se/st.stdev(tone_reg):.2f}")

# ---------- 3. WPS ----------
print("\n"+"="*100)
print("3. WORDS PER SENTENCE: SE = WPS/sqrt(#sentences); #sentences = N/WPS")
print("="*100)
for wps in (8,15,25):
    print(f"  true WPS={wps}: ", end="")
    for nn in NS:
        ns=nn/wps
        # SE of mean sentence length, assuming CV~0.6 (typical); report as relSE
        print(f"N={nn}:{ns:.0f}sent(relSE~{60/math.sqrt(ns):.0f}%) ", end="")
    print()
