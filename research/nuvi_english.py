"""Full read on the English NUVI corpus, plus the null test the design demands be run first.

Three parts:
  1. Where the corpus sits against all 15 published register anchors.
  2. The NULL TEST: every balanced split of the 12 documents into two halves of 6. If the
     documents are exchangeable samples of one brand voice, the measured difference between
     halves should fall inside the 95% interval ~95% of the time. More than that and the
     instrument is a noise generator, or K=1.26 is under-calibrated.
  3. Per-document spread, and what is actually separable at these lengths.
"""
import csv
import itertools
import math
import statistics as st
import sys
from pathlib import Path

import spacy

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



sys.path.insert(0, str(Path(__file__).parent.parent / 'prototype'))
TEXTS = Path('<CORPUS_DIR>')
NORMS = Path(__file__).parent.parent / 'norms' / _norms_path()
K = 1.26
IDS = [f'{i:02d}' for i in range(1, 13)]

ARTICLES = {'a', 'an', 'the'}
NEG = {'no', 'not', "n't", 'never', 'none', 'nothing', 'neither', 'nor', 'nobody', 'nowhere'}
PPRON = {'i', 'me', 'my', 'mine', 'myself', 'we', 'us', 'our', 'ours', 'ourselves',
         'you', 'your', 'yours', 'yourself', 'yourselves', 'he', 'him', 'his', 'she', 'her',
         'hers', 'himself', 'herself', 'they', 'them', 'their', 'theirs', 'themselves'}



def _require_corpus(*paths):
    """The 12-document corpus and its LIWC-22 export are NOT distributed with this repository:
    they are stimulus material for a live study. Point the path constants above at your own
    directory of .txt files and a LIWC-22 CSV export to reproduce the method. The numbers this
    script produced are recorded in research/25-spacy-proposal-tested.md."""
    from pathlib import Path as _P
    missing = [str(p) for p in paths if not _P(str(p)).exists()]
    if missing:
        raise SystemExit(
            'corpus not available: ' + ', '.join(missing) + '\n'
            + _require_corpus.__doc__)


def counts(doc):
    """Raw counts of the eight CDI inputs, so corpora can be pooled by summing."""
    words = [t for t in doc if not t.is_punct and not t.is_space]
    low = [t.text.lower() for t in words]
    c = {
        'wc': len(words),
        'article': sum(1 for w in low if w in ARTICLES),
        'prep': sum(1 for t in words if t.pos_ in ('ADP', 'PART') and t.text.lower() not in NEG),
        'ppron': sum(1 for w in low if w in PPRON),
        'auxverb': sum(1 for t in words if t.pos_ == 'AUX'),
        'conj': sum(1 for t in words if t.pos_ in ('CCONJ', 'SCONJ')),
        'adverb': sum(1 for t in words if t.pos_ == 'ADV'),
        'negate': sum(1 for w in low if w in NEG),
    }
    c['ipron'] = sum(1 for t in words if t.pos_ == 'PRON' and t.text.lower() not in PPRON)
    return c


TERMS = [('article', +1), ('prep', +1), ('ppron', -1), ('ipron', -1),
         ('auxverb', -1), ('conj', -1), ('adverb', -1), ('negate', -1)]


def cdi(c):
    return 30 + sum(w * 100 * c[k] / c['wc'] for k, w in TERMS)


def cdi_halfwidth(c):
    n = c['wc']
    ps = [(w, c[k] / n) for k, w in TERMS]
    var = sum(w * w * p * (1 - p) for w, p in ps)
    for i in range(len(ps)):
        for j in range(i + 1, len(ps)):
            var -= 2 * ps[i][0] * ps[j][0] * ps[i][1] * ps[j][1]
    return 1.96 * 100 * K * math.sqrt(max(var, 0) / n)


def pool(cs):
    out = {k: sum(c[k] for c in cs) for k in cs[0]}
    return out


def main():
    _require_corpus(TEXTS, NORMS)
    nlp = spacy.load('en_core_web_sm')
    docs = {i: counts(nlp((TEXTS / f'nuvi_en_{i}.txt').read_text(encoding='utf-8'))) for i in IDS}
    whole = pool([docs[i] for i in IDS])
    score, hw = cdi(whole), cdi_halfwidth(whole)

    print('=== 1. The corpus against published register anchors ===\n')
    print(f'NUVI English, pooled: {whole["wc"]} words   CDI = {score:.2f}  [{score-hw:.2f}, {score+hw:.2f}]\n')
    rows = {r['variable']: r for r in csv.DictReader(open(NORMS, encoding='utf-8-sig'))}
    # Only the _mean columns are register centres. The _sd columns are dispersions; a weighted
    # sum of standard deviations is not the standard deviation of the weighted sum.
    regs = [c for c in rows['article'] if c.endswith('_mean') and not c.startswith('Total')]
    anchors = {}
    for reg in regs:
        try:
            anchors[reg[:-5]] = 30 + sum(w * float(rows[k][reg]) for k, w in TERMS)
        except (KeyError, ValueError):
            pass
    print(f'{"register":16s} {"CDI":>7s}   position')
    for reg, v in sorted(anchors.items(), key=lambda kv: -kv[1]):
        if v > score + hw:
            pos = 'more formal than NUVI'
        elif v < score - hw:
            pos = 'less formal than NUVI'
        else:
            pos = '<-- NUVI is indistinguishable from this'
        print(f'{reg:16s} {v:7.2f}   {pos}')
    sep_above = sum(1 for v in anchors.values() if v > score + hw)
    sep_below = sum(1 for v in anchors.values() if v < score - hw)
    print(f'\n  separable: {sep_below} registers below, {sep_above} above, '
          f'{len(anchors)-sep_above-sep_below} indistinguishable')

    print('\n=== 2. NULL TEST: all 462 balanced splits of one corpus ===\n')
    flagged, diffs = 0, []
    seen = set()
    for combo in itertools.combinations(IDS, 6):
        other = tuple(i for i in IDS if i not in combo)
        key = frozenset([combo, other])
        if key in seen:
            continue
        seen.add(key)
        a, b = pool([docs[i] for i in combo]), pool([docs[i] for i in other])
        d = cdi(a) - cdi(b)
        joint = 1.96 * 100 * K * math.sqrt(
            (cdi_halfwidth(a) / (1.96 * 100 * K)) ** 2 + (cdi_halfwidth(b) / (1.96 * 100 * K)) ** 2)
        diffs.append(abs(d))
        if abs(d) > joint:
            flagged += 1
    n = len(seen)
    print(f'  splits tested: {n}')
    print(f'  halves declared DIFFERENT at 95%: {flagged}  ({100*flagged/n:.1f}%)')
    print(f'  expected under the null: ~5%')
    print(f'  |CDI difference| between halves: median {st.median(diffs):.2f}, '
          f'max {max(diffs):.2f}, mean {st.mean(diffs):.2f}')
    verdict = 'PASSES' if flagged / n <= 0.10 else 'FAILS'
    print(f'\n  NULL TEST {verdict} — the instrument does not manufacture differences '
          f'within one brand corpus' if verdict == 'PASSES' else
          f'\n  NULL TEST {verdict} — {100*flagged/n:.1f}% false positives means either the '
          f'documents are not exchangeable or K is under-calibrated')

    print('\n=== 3. Per-document spread, and what is separable ===\n')
    per = sorted(((i, cdi(docs[i]), cdi_halfwidth(docs[i]), docs[i]['wc']) for i in IDS),
                 key=lambda t: t[1])
    print(f'{"doc":6s} {"words":>6s} {"CDI":>7s}  95% interval')
    for i, v, h, wc in per:
        print(f'{i:6s} {wc:6d} {v:7.2f}  [{v-h:6.2f}, {v+h:6.2f}]')
    pairs = list(itertools.combinations(per, 2))
    sep = [(a, b) for a, b in pairs
           if abs(a[1] - b[1]) > math.sqrt(a[2] ** 2 + b[2] ** 2)]
    print(f'\n  observed spread: {per[0][1]:.2f} to {per[-1][1]:.2f} '
          f'({per[-1][1]-per[0][1]:.2f} CDI points)')
    print(f'  separable document pairs: {len(sep)} of {len(pairs)} '
          f'({100*len(sep)/len(pairs):.0f}%)')
    print(f'  typical single-document interval: +/- {st.median([h for _,_,h,_ in per]):.2f}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
