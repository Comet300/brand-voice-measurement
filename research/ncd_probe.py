"""NCD caveats: (a) gzip 32KB window breaks it on long texts; (b) asymmetry; (c) determinism."""
import gzip,bz2,lzma,re,random
import numpy as np
P="extracted/"
import os as _os, sys as _sys
# Text extracted from published papers is not redistributed here (copyright).
# Point P at a directory of long English .txt files to re-run this probe; the numbers
# it produced are recorded in the research notes alongside it.
if not _os.path.isdir(P):
    _sys.exit(f'input directory not distributed: {P}')

def load(p,n): return re.sub(r"\s+"," ",open(P+p,encoding="utf-8",errors="ignore").read())[:n]
def C(b,algo):
    if algo=="gzip": return len(gzip.compress(b,9,mtime=0))
    if algo=="bz2":  return len(bz2.compress(b,9))
    return len(lzma.compress(b,preset=9))
def ncd(x,y,algo):
    cx,cy,cxy=C(x,algo),C(y,algo),C(x+y,algo)
    return (cxy-min(cx,cy))/max(cx,cy)

print("(a) NCD(x,x) should be 0 (idempotency). Measured across sizes and compressors:")
print(f"{'size':>8} {'gzip':>8} {'bz2':>8} {'lzma':>8}")
for n in (2000,10000,32000,60000,200000):
    x=load("TausczikPennebaker2010.txt",n).encode()
    print(f"{n:>8} "+" ".join(f"{ncd(x,x,a):>8.4f}" for a in ("gzip","bz2","lzma")))

print("\n(b) asymmetry |NCD(x,y)-NCD(y,x)| (Cilibrasi-Vitanyi require symmetry):")
x=load("TausczikPennebaker2010.txt",20000).encode()
y=load("2503.05992v2.txt",20000).encode()
for a in ("gzip","bz2","lzma"):
    f,r=ncd(x,y,a),ncd(y,x,a)
    print(f"  {a:5s} NCD(x,y)={f:.5f}  NCD(y,x)={r:.5f}  |diff|={abs(f-r):.5f}")

print("\n(c) determinism: same bytes 5x ->", 
      len({ncd(x,y,'gzip') for _ in range(5)})==1,
      "| bz2:", len({ncd(x,y,'bz2') for _ in range(5)})==1,
      "| lzma:", len({ncd(x,y,'lzma') for _ in range(5)})==1)

print("\n(d) does NCD track brand identity or just length? NCD between two SAMPLES OF THE SAME doc")
print("    vs NCD between DIFFERENT docs, at matched sizes (bz2):")
random.seed(1)
a_full=load("TausczikPennebaker2010.txt",300000); b_full=load("2503.05992v2.txt",300000)
for n in (1000,2000,5000,10000,20000):
    same=[];diff=[]
    for _ in range(8):
        i=random.randint(0,max(0,len(a_full)-n)); j=random.randint(0,max(0,len(a_full)-n))
        k=random.randint(0,max(0,len(b_full)-n))
        same.append(ncd(a_full[i:i+n].encode(),a_full[j:j+n].encode(),"bz2"))
        diff.append(ncd(a_full[i:i+n].encode(),b_full[k:k+n].encode(),"bz2"))
    print(f"  n={n:>6}  same-doc {np.mean(same):.4f}   cross-doc {np.mean(diff):.4f}   separation {np.mean(diff)-np.mean(same):+.4f}")
