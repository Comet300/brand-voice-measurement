"""Empirical: how badly do entropy estimators drift with text length?
Uses a real English text as the population; subsamples contiguous blocks."""
import re, math, random
import numpy as np

TXT = "extracted/TausczikPennebaker2010.txt"
import os as _os, sys as _sys
# This probe needs any long English plain-text file. The original used text extracted from a
# published paper, which is not redistributed here for copyright reasons. Point TXT at any
# long English text to reproduce the method; the recorded numbers are in the research notes.
if not _os.path.exists(TXT):
    _sys.exit(f'input not distributed: {TXT}\n'
              'Set TXT to any long English plain-text file to run this probe.')

raw = open(TXT, encoding="utf-8", errors="ignore").read()
toks = re.findall(r"[a-z']+", raw.lower())
print("total tokens:", len(toks))

def H_ml(counts):
    n = counts.sum(); p = counts / n
    return float(-(p * np.log(p)).sum())

def H_mm(counts):
    n = counts.sum(); m = (counts > 0).sum()
    return H_ml(counts) + (m - 1) / (2 * n)

def H_cs(counts):
    n = counts.sum()
    m1 = int((counts == 1).sum())
    C = 1.0 - m1 / n            # Good-Turing coverage
    if C <= 0: C = 1.0 / n
    p = C * counts / n
    denom = 1.0 - (1.0 - p) ** n
    return float(-(p * np.log(p) / denom).sum())

def H_grass(counts):
    """Grassberger 2003 Eq.35: H = ln N - (1/N) sum n_i G(n_i)"""
    from math import lgamma
    n = counts.sum()
    # digamma via series; use numpy's not available -> implement
    def digamma(x):
        r = 0.0
        while x < 6:
            r -= 1.0 / x; x += 1
        f = 1.0 / (x * x)
        return r + math.log(x) - 0.5 / x + f * (
            -1/12.0 + f * (1/120.0 + f * (-1/252.0 + f * (1/240.0 + f * (-1/132.0)))))
    # G_n per Eq.28/29:  G1=-gamma-ln2 ; G2 = 2-gamma-ln2 ; G_{2n+1}=G_{2n} ; G_{2n+2}=G_{2n}+2/(2n+1)
    mx = int(counts.max())
    G = np.zeros(mx + 3)
    gam = 0.5772156649015329
    G[1] = -gam - math.log(2.0)
    if mx >= 2: G[2] = 2.0 - gam - math.log(2.0)
    for k in range(1, (mx + 2) // 2 + 1):
        i2n = 2 * k
        if i2n + 1 <= mx + 2: G[i2n + 1] = G[i2n]
        if i2n + 2 <= mx + 2: G[i2n + 2] = G[i2n] + 2.0 / (2 * k + 1)
    nz = counts[counts > 0].astype(int)
    return float(math.log(n) - (nz * G[nz]).sum() / n)

def counts_of(seq):
    from collections import Counter
    c = Counter(seq)
    return np.array(sorted(c.values(), reverse=True), dtype=float)

# "true" entropy of the whole doc, ML on all tokens (the population reference)
full = counts_of(toks)
print(f"FULL-TEXT ML entropy (N={len(toks)}): {H_ml(full):.4f} nats  = {H_ml(full)/math.log(2):.4f} bits")

random.seed(7)
print()
print(f"{'N':>7} {'H_ML':>8} {'H_MM':>8} {'H_CS':>8} {'H_Grass':>8}  {'V(types)':>8}")
for N in (100, 200, 336, 500, 654, 1000, 2000, 5000, 10000, 20000):
    if N > len(toks): break
    mls, mms, css, grs, vs = [], [], [], [], []
    for _ in range(40):
        s = random.randint(0, len(toks) - N)
        c = counts_of(toks[s:s+N])
        mls.append(H_ml(c)); mms.append(H_mm(c)); css.append(H_cs(c)); grs.append(H_grass(c))
        vs.append(len(c))
    print(f"{N:>7} {np.mean(mls):>8.3f} {np.mean(mms):>8.3f} {np.mean(css):>8.3f} {np.mean(grs):>8.3f}  {np.mean(vs):>8.0f}")
