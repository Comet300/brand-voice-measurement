"""What dimensions of style remain after formality is accounted for?

Our instrument's primary axis is formality (the CDI). Any candidate new feature that correlates
highly with it adds no information. This residualises every licence-free variable on the CDI and
runs a PCA on the residuals, so the remaining dimensions are by construction independent of
formality.

Run from norms/ (reads liwc22_norms.csv).
"""
import csv
import numpy as np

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



CORPORA = ["Applications", "Blogs", "Conversations", "Emails", "Facebook", "Movies", "Novels",
           "NYT", "Reddit", "Short Stories", "SOC", "Speeches", "TAT", "Tweets", "Yelp"]

# Only variables we can compute without a licensed dictionary.
LICENCE_FREE = ['article', 'prep', 'auxverb', 'conj', 'adverb', 'negate', 'ppron', 'ipron', 'i',
                'we', 'you', 'shehe', 'det', 'number', 'quantity', 'verb', 'adj', 'AllPunc',
                'Period', 'Comma', 'QMark', 'Exclam', 'Apostro', 'OtherP', 'BigWords', 'WPS',
                'focuspast', 'focuspresent', 'focusfuture', 'Dic', 'Linguistic', 'function',
                'pronoun']


def main():
    rows = list(csv.DictReader(open(_norms_path())))
    data = {r['variable']: {c: float(r[c + '_mean']) for c in CORPORA}
            for r in rows if all(r.get(c + '_mean') for c in CORPORA)}
    g = lambda v, c: data[v][c]

    cdi = np.array([30 + g('article', c) + g('prep', c) - g('ppron', c) - g('ipron', c)
                    - g('auxverb', c) - g('conj', c) - g('adverb', c) - g('negate', c)
                    for c in CORPORA])

    names = [v for v in LICENCE_FREE if v in data]
    X = np.array([[g(v, c) for c in CORPORA] for v in names])
    Z = (X - X.mean(1, keepdims=True)) / (X.std(1, keepdims=True) + 1e-12)
    anchor = (cdi - cdi.mean()) / cdi.std()

    residual = np.array([z - (np.dot(z, anchor) / np.dot(anchor, anchor)) * anchor for z in Z])
    U, S, _ = np.linalg.svd(residual - residual.mean(0), full_matrices=False)
    explained = S ** 2 / (S ** 2).sum()

    print(f"{len(names)} licence-free variables residualised on the CDI, then PCA:\n")
    cumulative = 0.0
    for i, e in enumerate(explained[:6]):
        cumulative += e
        print(f"  residual PC{i + 1}: {100 * e:5.1f}%  (cumulative {100 * cumulative:5.1f}%)")

    for pc in range(3):
        component = U[:, pc]
        order = np.argsort(component)
        high = [names[i] for i in order[-7:]][::-1]
        low = [names[i] for i in order[:7]]
        scores = (residual - residual.mean(0)).T @ component
        ranked = sorted(zip(CORPORA, scores), key=lambda x: -x[1])
        print(f"\n  RESIDUAL PC{pc + 1} ({100 * explained[pc]:.1f}%)")
        print(f"     + {', '.join(high)}")
        print(f"     - {', '.join(low)}")
        print(f"     high: {', '.join(n for n, _ in ranked[:3])}"
              f"   low: {', '.join(n for n, _ in ranked[-3:])}")


if __name__ == '__main__':
    main()
