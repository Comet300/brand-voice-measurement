"""Propagated N_req for the composite categorical-dynamic index.

The CDI's inputs are proportions over a shared denominator, so its variance is multinomial and
includes cross terms -2*wi*wj*pi*pj. Because the CDI's weights have opposite signs those terms
subtract, so the composite is far more precise than its individual inputs. Gating it on
per-input thresholds would refuse sound measurements.

Run from norms/ (needs liwc22_norms.csv).
"""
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



K = 1.26  # measured overdispersion at marketing lengths, research/verify-min-text.md
WEIGHTS = {'article': 1, 'prep': 1, 'ppron': -1, 'ipron': -1,
           'auxverb': -1, 'conj': -1, 'adverb': -1, 'negate': -1}
CORPORA = ["Applications", "Blogs", "Conversations", "Emails", "Facebook", "Movies", "Novels",
           "NYT", "Reddit", "Short Stories", "SOC", "Speeches", "TAT", "Tweets", "Yelp"]

rows = {r['variable']: r for r in csv.DictReader(open(_norms_path()))}

register_cdis = [30 + sum(w * float(rows[k][c + '_mean']) for k, w in WEIGHTS.items())
                 for c in CORPORA]
signal = st.stdev(register_cdis)

p = {k: float(rows[k]['Total_mean']) / 100 for k in WEIGHTS}
keys = list(WEIGHTS)
variance = sum(WEIGHTS[k] ** 2 * p[k] * (1 - p[k]) for k in keys)
for i in range(len(keys)):
    for j in range(i + 1, len(keys)):
        variance -= 2 * WEIGHTS[keys[i]] * WEIGHTS[keys[j]] * p[keys[i]] * p[keys[j]]

n_req = (100 * K) ** 2 * variance / ((signal / 3) ** 2)

print(f"CDI across 15 registers : {min(register_cdis):.2f} .. {max(register_cdis):.2f}")
print(f"signal (SD of registers): {signal:.3f}")
print(f"N_req (noise <= sig/3)  : {n_req:,.0f} words")
for n in (300, 500, 1000, 2000, 5000):
    se = 100 * K * math.sqrt(variance / n)
    print(f"  N={n:5d}: SE={se:6.2f}  95% CI half-width={1.96 * se:6.2f}")
