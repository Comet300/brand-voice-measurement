"""How much INFORMATION does a 13-of-118 variable subset lose?

"13 of 118" counts columns, not information. LIWC's variables are heavily redundant
(measured effective dimensionality 6.75 by participation ratio, research/00d). This script
asks the question that matters: does our reproducible subset preserve the geometry that
distinguishes registers?

Method: standardise the 15 published register means per variable, then compare the
15x15 inter-register distance matrix computed from (a) all 117 variables, (b) our usable
subset, (c) the 81 dictionary-only variables we cannot compute. If (b) correlates highly
with (a), the subset carries the discriminating structure.
"""
import csv
import itertools
import math
import statistics as st
from pathlib import Path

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



NORMS = Path(__file__).parent.parent / 'norms' / _norms_path()

USABLE_NOW = ['BigWords', 'ppron', 'i', 'you', 'shehe', 'number', 'AllPunc', 'Period',
              'Comma', 'QMark', 'Exclam', 'Apostro', 'OtherP', 'WPS']
USABLE_LONGER = ['we', 'they', 'article', 'prep', 'negate', 'adj']
DICT_ONLY = """Dic quantity Drives affiliation achieve power allnone cogproc insight cause
    discrep tentat certitude differ memory tone_pos tone_neg emotion emo_pos emo_neg emo_anx
    emo_anger emo_sad swear socbehav prosocial polite conflict moral comm socrefs family friend
    female male politic ethnicity tech leisure home work money relig health illness wellness
    mental substances sexual food death need want acquire lack fulfill fatigue reward risk
    curiosity allure attention motion space visual auditory feeling time netspeak assent nonflu
    filler""".split()


def load():
    rows = {r['variable']: r for r in csv.DictReader(open(NORMS, encoding='utf-8-sig'))}
    regs = [c[:-5] for c in next(iter(rows.values()))
            if c.endswith('_mean') and not c.startswith('Total')]
    data = {}
    for var, row in rows.items():
        try:
            vals = [float(row[f'{r}_mean']) for r in regs]
        except (KeyError, ValueError):
            continue
        sd = st.pstdev(vals)
        if sd > 0:
            data[var] = [(v - st.mean(vals)) / sd for v in vals]
    return regs, data


def dist_matrix(regs, data, keys):
    keys = [k for k in keys if k in data]
    out = []
    for i, j in itertools.combinations(range(len(regs)), 2):
        out.append(math.sqrt(sum((data[k][i] - data[k][j]) ** 2 for k in keys) / len(keys)))
    return out, keys


def pearson(a, b):
    ma, mb = st.mean(a), st.mean(b)
    d = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / d


def eta_sq_proxy(data, keys):
    """Register signal per variable = SD of standardised means is 1 by construction, so use
    the raw SD/mean ratio on the unstandardised table instead."""
    return None


def main():
    regs, data = load()
    full, fk = dist_matrix(regs, data, list(data))
    print(f'{len(regs)} registers, {len(fk)} variables with non-zero register variance.\n')

    print('Does a subset preserve the inter-register geometry?')
    print(f'{"subset":34s} {"vars":>5s} {"r vs full 117-var distances":>28s}')
    print('-' * 70)
    for label, keys in [
        ('all variables (reference)', list(data)),
        ('USABLE NOW (13 + WPS)', USABLE_NOW),
        ('usable with a longer corpus (+6)', USABLE_NOW + USABLE_LONGER),
        ('the 81 dictionary-only variables', DICT_ONLY),
        ('punctuation alone', ['AllPunc', 'Period', 'Comma', 'QMark', 'Exclam', 'Apostro', 'OtherP']),
        ('pronouns alone', ['ppron', 'i', 'we', 'you', 'shehe', 'they']),
    ]:
        d, used = dist_matrix(regs, data, keys)
        print(f'{label:34s} {len(used):5d} {pearson(full, d):28.3f}')

    print('\nRaw register signal: SD of the 15 register means, per variable group')
    raw = {r['variable']: r for r in csv.DictReader(open(NORMS, encoding='utf-8-sig'))}
    regnames = [c[:-5] for c in next(iter(raw.values()))
                if c.endswith('_mean') and not c.startswith('Total')]

    def sig(keys):
        out = []
        for k in keys:
            if k not in raw:
                continue
            try:
                vals = [float(raw[k][f'{r}_mean']) for r in regnames]
            except (KeyError, ValueError):
                continue
            m = st.mean(vals)
            if m > 0:
                out.append(st.pstdev(vals) / m)  # coefficient of variation across registers
        return out

    for label, keys in [('USABLE NOW', USABLE_NOW),
                        ('usable with longer corpus', USABLE_NOW + USABLE_LONGER),
                        ('the 81 dictionary-only', DICT_ONLY)]:
        v = sig(keys)
        print(f'  {label:28s} n={len(v):3d}  median CV across registers = {st.median(v):.3f}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
