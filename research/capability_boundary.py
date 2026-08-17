"""What is measurable at each realistic marketing-asset size?

Answers the product question directly: for a tagline, a subject line, a product card, a landing
page, a blog post or a brand corpus, how many distributional metrics clear their own reliability
threshold? Uses the calibrated per-variable N_req (see nreq.py) and excludes variables that are
not simple percentages, whose sampling behaviour is not binomial.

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
OVERDISPERSION = 1.26  # measured, see research/verify-min-text.md section 4
NOT_A_PERCENTAGE = {'WC', 'WPS', 'Analytic', 'Clout', 'Authentic', 'Tone'}
DICTIONARY_FREE = {
    'function', 'pronoun', 'ppron', 'i', 'we', 'you', 'shehe', 'they', 'ipron', 'det', 'article',
    'number', 'prep', 'auxverb', 'adverb', 'conj', 'negate', 'verb', 'adj', 'quantity',
    'Linguistic', 'AllPunc', 'Period', 'Comma', 'QMark', 'Exclam', 'Apostro', 'OtherP',
    'BigWords', 'focuspast', 'focuspresent', 'focusfuture',
}
ASSETS = [
    ("email subject line", 10), ("tagline / button", 15), ("push notification", 25),
    ("headline + subhead", 40), ("product card", 120), ("landing page", 300),
    ("long landing page", 600), ("blog post", 900), ("ten pages", 3_000),
    ("channel corpus", 10_000), ("brand corpus", 25_000),
]


def required_words(row):
    """Smallest N at which calibrated sampling error is at most a third of the register signal."""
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
    proportion = rate / 100
    return (OVERDISPERSION ** 2) * proportion * (1 - proportion) / ((signal / 300) ** 2)


def main():
    rows = list(csv.DictReader(open(_norms_path())))
    thresholds = {r['variable']: required_words(r) for r in rows}
    total = sum(1 for v in thresholds.values() if v)

    for label, words in ASSETS:
        usable = [name for name, req in thresholds.items() if req and req <= words]
        free = [n for n in usable if n in DICTIONARY_FREE]
        summary = ', '.join(sorted(usable)[:6]) if usable else 'NOTHING — rules layer only'
        print(f"{label:>22} {words:>7,}w  {len(usable):>3}/{total}  ({len(free)} dict-free)  {summary}")


if __name__ == '__main__':
    main()
