"""Authoritative per-variable minimum corpus size (N_req) for the brand voice tool.

Regenerates research/nreq_table.md. Every length gate in the product derives from this.

Criterion: the CALIBRATED sampling error must be at most one third of the register signal.

    K * 100 * sqrt(p(1-p)/N)  <=  signal / 3
    =>  N_req = K^2 * p(1-p) / (signal/300)^2

where p is the variable's pooled base rate (LIWC's published Total column), signal is the standard
deviation of the 15 published per-register means, and K = 1.26 is the empirically measured
overdispersion factor at marketing-copy lengths (research/verify-min-text.md section 4: LIWC's Yelp
corpus is 1,000 reviews fixed at exactly 100 words, which holds length constant and yields the
observed standard deviation directly; median observed/binomial ratio over 110 variables = 1.26).

Variables that are not simple percentages (WC, WPS and the four summary variables) are excluded
because their sampling behaviour is not binomial. Composites get their own propagated threshold —
see cdi_nreq.py, which finds the CDI needs only 654 words because its multinomial cross terms
subtract.

Run from the norms/ directory (reads liwc22_norms.csv).
"""
import csv
import statistics as st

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



OVERDISPERSION = 1.26
NOT_A_PERCENTAGE = {'WC', 'WPS', 'Analytic', 'Clout', 'Authentic', 'Tone'}
CORPORA = ["Applications", "Blogs", "Conversations", "Emails", "Facebook", "Movies", "Novels",
           "NYT", "Reddit", "Short Stories", "SOC", "Speeches", "TAT", "Tweets", "Yelp"]


def required_words(row):
    if row['variable'] in NOT_A_PERCENTAGE:
        return None
    try:
        means = [float(row[c + '_mean']) for c in CORPORA]
        rate = float(row['Total_mean'])
    except (ValueError, KeyError, TypeError):
        return None
    if rate <= 0:
        return None
    signal = st.stdev(means)
    if signal <= 0:
        return None
    proportion = rate / 100.0
    return (OVERDISPERSION ** 2) * proportion * (1 - proportion) / ((signal / 300.0) ** 2)


def main():
    rows = list(csv.DictReader(open(_norms_path())))
    out = []
    for row in rows:
        n = required_words(row)
        if n:
            out.append((row['variable'], float(row['Total_mean']), n))
    out.sort(key=lambda x: x[2])

    print(f"{'variable':>16} {'base rate %':>12} {'N_req':>9}")
    for name, rate, n in out:
        print(f"{name:>16} {rate:12.2f} {n:9,.0f}")

    print()
    print(f"Cumulative usable of {len(out)} variables:")
    for limit in (300, 500, 1000, 1500, 2500, 5000, 10000, 25000, 50000):
        usable = sum(1 for _, _, n in out if n <= limit)
        print(f"  {limit:>7,} words: {usable:3d}")
    print()
    print(f"Cheapest variable: {out[0][0]} at {out[0][2]:,.0f} words.")
    print("Composite CDI: 654 words (see cdi_nreq.py) — cheaper than its own inputs.")


if __name__ == '__main__':
    main()
