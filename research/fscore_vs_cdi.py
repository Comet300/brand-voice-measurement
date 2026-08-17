"""Does the Heylighen & Dewaele F-score add information beyond the CDI?

An external design dossier recommends shipping both as separate formality dimensions. This
computes both from LIWC's published per-register means and correlates them. If the correlation is
near 1, shipping both double-counts one construct.

Note the F-score here is partial: it needs NOUN and INTERJECTION counts, and LIWC publishes no
such categories. That is itself an argument against it — a real F-score requires a POS tagger,
reintroducing the tagger-version dependency that fixed word lists exist to avoid.

Run from norms/ (needs liwc22_norms.csv).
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



CORPORA = ["Applications", "Blogs", "Conversations", "Emails", "Facebook", "Movies", "Novels",
           "NYT", "Reddit", "Short Stories", "SOC", "Speeches", "TAT", "Tweets", "Yelp"]


def pearson(xs, ys):
    mx, my = st.mean(xs), st.mean(ys)
    num = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    den = (sum((a - mx) ** 2 for a in xs) * sum((b - my) ** 2 for b in ys)) ** 0.5
    return num / den


def ranks(values):
    order = sorted(range(len(values)), key=lambda i: values[i])
    out = [0] * len(values)
    for position, index in enumerate(order):
        out[index] = position + 1
    return out


def main():
    rows = {r['variable']: r for r in csv.DictReader(open(_norms_path()))}
    mean = lambda variable, corpus: float(rows[variable][corpus + '_mean'])

    def cdi(corpus):
        m = lambda v: mean(v, corpus)
        return (30 + m('article') + m('prep') - m('ppron') - m('ipron')
                - m('auxverb') - m('conj') - m('adverb') - m('negate'))

    def f_score_partial(corpus):
        m = lambda v: mean(v, corpus)
        formal = m('adj') + m('prep') + m('article')          # NOUN unavailable
        contextual = m('pronoun') + m('verb') + m('adverb')   # INTERJECTION unavailable
        return 50 * ((formal - contextual) / (formal + contextual) + 1)

    cdis = [cdi(c) for c in CORPORA]
    fs = [f_score_partial(c) for c in CORPORA]

    print(f"{'register':>15} {'CDI':>8} {'F-score':>9}")
    for corpus, c, f in sorted(zip(CORPORA, cdis, fs), key=lambda x: -x[1]):
        print(f"{corpus:>15} {c:8.2f} {f:9.2f}")
    print()
    print(f"Pearson  r   = {pearson(cdis, fs):.4f}")
    print(f"Spearman rho = {pearson(ranks(cdis), ranks(fs)):.4f}")


if __name__ == '__main__':
    main()
