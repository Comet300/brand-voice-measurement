"""Minimum text length for stance features, using the project's own N_req criterion.

N_req = K^2 * p(1-p) / (signal/300)^2 , K = 1.26 (project's measured overdispersion)

The project takes `signal` from LIWC's published per-register SD. Stance has no such published
norm matrix, so `signal` here is taken from the ONE published register contrast I could verify:
Shen & Tao 2021 (PLOS ONE, CC BY 4.0, doi:10.1371/journal.pone.0247981), medical research
articles vs NYT opinion columns, rates per 1000 words. Two registers gives a range, not an SD;
I use signal = |diff| / 2 as a deliberately conservative stand-in for a 2-register spread and
also report the raw-diff variant. This is MY construction, not the paper's.
"""
import numpy as np

K = 1.26

# Shen & Tao 2021, Table 3/4 macro-category rates per 1000 words (OC = opinion, RA = medical).
# Values verified from the CC BY figshare workbook 10.6084/m9.figshare.13720711.v2.
PUB = {
    #             OC/1000, RA/1000
    'hedge':      (20.2515, 13.5263),
    'booster':    (17.2769, 9.9),
    'attitude':   (6.3401, 2.2),
    'selfmention': (12.5376, 8.0),
}


def nreq(p_pct, signal_pct):
    p = p_pct / 100.0
    return K ** 2 * p * (1 - p) / ((signal_pct / 300.0) ** 2)


print("Stance N_req under the project's own criterion (error <= signal/3, K=1.26)")
print(f"{'feature':>13}{'base %':>9}{'signal %':>10}{'N_req(diff/2)':>15}{'N_req(diff)':>13}")
for k, (oc, ra) in PUB.items():
    base = (oc + ra) / 2 / 10.0          # per-1000 -> percent
    diff = abs(oc - ra) / 10.0           # percent
    print(f"{k:>13}{base:9.3f}{diff/2:10.3f}{nreq(base, diff/2):15,.0f}{nreq(base, diff):13,.0f}")

print("\nSame criterion applied to the measured sd across my 177 real 400-word chunks")
print("(within-corpus spread, which is a LOWER bound on cross-register signal):")
MEAS = {  # mean %, sd % from stance_redundancy.py on real text
    'hedge': (1.495, 0.973),
    'booster': (1.019, 0.639),
    'attitude': (0.319, 0.493),
    'certainty_contrast': (0.476, 1.021),
    'emphatic(Biber)': (0.430, 0.31),
    'downtoner(Biber)': (0.144, 0.20),
    'amplifier(Biber)': (0.159, 0.22),
}
for k, (m, sd) in MEAS.items():
    print(f"  {k:22s} base={m:6.3f}% sd={sd:5.3f}%  N_req={nreq(m, sd):9,.0f}")

print("\nQuantization floor: smallest non-zero rate observable in N words = 100/N %")
for n in (12, 50, 100, 336, 500, 1000):
    print(f"  {n:5d} words -> {100.0/n:6.2f} pp per token; "
          f"hedge base 1.50% = {1.50*n/100:5.2f} expected hits")
