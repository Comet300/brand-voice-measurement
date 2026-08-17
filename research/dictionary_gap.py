"""How much does the proprietary LIWC dictionary actually buy a brand voice tool?

Partitions the 117 published variables into those computable from spaCy POS tags, punctuation
and structure (no dictionary needed) versus those requiring curated word lists, then measures
each group's register signal via exact one-way ANOVA from the published means, SDs and n=1000.

Run from norms/ (needs liwc22_norms.csv).
"""
import csv, statistics as st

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

NO_DICTIONARY = {
    'function', 'pronoun', 'ppron', 'i', 'we', 'you', 'shehe', 'they', 'ipron', 'det', 'article',
    'number', 'prep', 'auxverb', 'adverb', 'conj', 'negate', 'verb', 'adj', 'quantity',
    'Linguistic', 'AllPunc', 'Period', 'Comma', 'QMark', 'Exclam', 'Apostro', 'OtherP', 'WC',
    'WPS', 'BigWords', 'focuspast', 'focuspresent', 'focusfuture',
}
TOPIC = {
    'health', 'illness', 'wellness', 'mental', 'substances', 'sexual', 'food', 'death', 'work',
    'money', 'relig', 'politic', 'ethnicity', 'tech', 'Culture', 'Lifestyle', 'leisure', 'home',
    'Physical', 'family', 'friend', 'female', 'male', 'socrefs', 'time', 'space', 'motion',
    'visual', 'auditory', 'attention', 'Perception', 'feeling',
}
SPOKEN = {'assent', 'nonflu', 'filler', 'netspeak', 'Conversation', 'swear'}


def register_eta_squared(row, n=1000):
    """Share of total variance explained by register. Exact given group means, SDs and n."""
    try:
        means = [float(row[c + '_mean']) for c in CORPORA]
        sds = [float(row[c + '_sd']) for c in CORPORA]
    except (ValueError, KeyError, TypeError):
        return None
    grand = sum(means) / len(means)
    between = n * sum((m - grand) ** 2 for m in means)
    within = sum((n - 1) * s * s for s in sds)
    return between / (between + within) if (between + within) > 0 else None


def main():
    rows = list(csv.DictReader(open(_norms_path())))
    groups = {'no dictionary': [], 'needs dictionary': []}
    detail = {'topic': [], 'spoken': [], 'affect/cognition': []}

    for row in rows:
        name = row['variable']
        eta = register_eta_squared(row)
        if eta is None:
            continue
        if name in NO_DICTIONARY:
            groups['no dictionary'].append((name, eta))
        else:
            groups['needs dictionary'].append((name, eta))
            if name in TOPIC:
                detail['topic'].append((name, eta))
            elif name in SPOKEN:
                detail['spoken'].append((name, eta))
            elif name not in {'Analytic', 'Clout', 'Authentic', 'Tone', 'Dic'}:
                detail['affect/cognition'].append((name, eta))

    for label, items in groups.items():
        etas = [e for _, e in items]
        print(f"{label:18}: {len(items):3d} variables, median eta2 = {st.median(etas):.3f}")
    print()
    for label, items in detail.items():
        if items:
            etas = [e for _, e in items]
            print(f"  of which {label:18}: {len(items):3d}, median eta2 = {st.median(etas):.3f}")
    print()
    combined = sorted(groups['no dictionary'] + groups['needs dictionary'], key=lambda x: -x[1])
    free = sum(1 for v, _ in combined[:20] if v in NO_DICTIONARY)
    print(f"{free} of the 20 highest-signal variables need no dictionary.")


if __name__ == '__main__':
    main()
