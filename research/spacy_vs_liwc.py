"""Implements the proposed spaCy->LIWC mappings verbatim and scores the same texts LIWC scored.

Ground truth: LIWC-22 output for 12 English NUVI brand-copy files (~199 words each).
Reports, per variable, the correlation across documents AND the absolute agreement in
percentage points, because a tool that says "more formal than NYT" needs the absolute value.
"""
import csv
import math
import statistics as st
import sys
from pathlib import Path

import spacy

TEXTS = Path('<CORPUS_DIR>')
TRUTH = Path('<LIWC_OUTPUT_CSV>')

FUNCTION_POS = {'ADP', 'AUX', 'CCONJ', 'SCONJ', 'DET', 'PRON', 'PART'}
FIRST_SG = {'i', 'me', 'my', 'mine', 'myself'}
FIRST_PL = {'we', 'us', 'our', 'ours', 'ourselves'}
SECOND = {'you', 'your', 'yours', 'yourself', 'yourselves'}
THIRD_SG = {'he', 'him', 'his', 'she', 'her', 'hers', 'himself', 'herself'}
THIRD_PL = {'they', 'them', 'their', 'theirs', 'themselves'}
NEGATE = {'no', 'not', 'never', 'none', 'nothing', 'nobody', 'nowhere', 'neither',
          'nor', 'cannot', "n't", 'without'}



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


def score(nlp, text):
    doc = nlp(text)
    words = [t for t in doc if not t.is_punct]
    wc = len(words)
    lem = [t.lemma_.lower() for t in words]
    txt = [t.text.lower() for t in words]
    pct = lambda n: 100 * n / wc

    def pos(*tags):
        return pct(sum(1 for t in words if t.pos_ in tags))

    def lex(vocab):
        return pct(sum(1 for a, b in zip(lem, txt) if a in vocab or b in vocab))

    out = {
        'WC': wc,
        'WPS': wc / max(1, len(list(doc.sents))),
        'BigWords': pct(sum(1 for t in words if len(t.text) > 6)),
        'function': pct(sum(1 for t in words if t.pos_ in FUNCTION_POS)),
        'pronoun': pos('PRON'),
        'ppron': lex(FIRST_SG | FIRST_PL | SECOND | THIRD_SG | THIRD_PL),
        'i': lex(FIRST_SG),
        'we': lex(FIRST_PL),
        'you': lex(SECOND),
        'shehe': lex(THIRD_SG),
        'they': lex(THIRD_PL),
        'det': pos('DET'),
        'article': pct(sum(1 for t in words if t.text.lower() in {'a', 'an', 'the'})),
        'prep': pos('ADP'),
        'auxverb': pos('AUX'),
        'adverb': pos('ADV'),
        'conj': pos('CCONJ', 'SCONJ'),
        'negate': pct(sum(1 for t in words if t.dep_ == 'neg' or t.text.lower() in NEGATE)),
        'verb': pos('VERB'),
        'adj': pos('ADJ'),
    }
    out['ipron'] = max(0.0, out['pronoun'] - out['ppron'])
    puncts = [t for t in doc if t.is_punct]
    out['AllPunc'] = pct(len(puncts))
    out['Period'] = pct(sum(1 for t in puncts if t.text == '.'))
    out['Comma'] = pct(sum(1 for t in puncts if t.text == ','))
    out['QMark'] = pct(sum(1 for t in puncts if t.text == '?'))
    out['Exclam'] = pct(sum(1 for t in puncts if t.text == '!'))
    return out


def cdi(d):
    return (30 + d['article'] + d['prep'] - d['ppron'] - d['ipron']
            - d['auxverb'] - d['conj'] - d['adverb'] - d['negate'])


def pearson(a, b):
    ma, mb = st.mean(a), st.mean(b)
    den = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
    return float('nan') if den == 0 else sum((x - ma) * (y - mb) for x, y in zip(a, b)) / den


def main():
    _require_corpus(TEXTS, TRUTH)
    nlp = spacy.load('en_core_web_sm')
    truth = {r['Filename']: r for r in csv.DictReader(open(TRUTH, encoding='utf-8-sig'))}
    mine, ref = {}, {}
    for name in sorted(truth):
        mine[name] = score(nlp, (TEXTS / name).read_text(encoding='utf-8'))
        ref[name] = {k: float(v) for k, v in truth[name].items() if k not in ('Filename', 'Segment')}
    names = sorted(truth)

    print(f'n = {len(names)} documents, LIWC WC {min(ref[n]["WC"] for n in names):.0f}'
          f'-{max(ref[n]["WC"] for n in names):.0f} words\n')
    print(f'{"variable":10s} {"LIWC":>7s} {"spaCy":>7s} {"bias":>7s} {"MAE":>6s} {"r":>7s}  verdict')
    print('-' * 62)
    rows = []
    for k in ['WC', 'WPS', 'BigWords', 'function', 'pronoun', 'ppron', 'i', 'we', 'you',
              'shehe', 'they', 'ipron', 'det', 'article', 'prep', 'auxverb', 'adverb',
              'conj', 'negate', 'verb', 'adj', 'AllPunc', 'Period', 'Comma', 'QMark', 'Exclam']:
        L = [ref[n][k] for n in names]
        S = [mine[n][k] for n in names]
        bias = st.mean(S) - st.mean(L)
        mae = st.mean([abs(s - l) for s, l in zip(S, L)])
        r = pearson(L, S)
        ok = 'OK' if (r > 0.9 and abs(bias) < 1.0) else ('rank only' if r > 0.9 else 'FAILS')
        rows.append((k, r, bias, mae, ok))
        print(f'{k:10s} {st.mean(L):7.2f} {st.mean(S):7.2f} {bias:+7.2f} {mae:6.2f} {r:7.3f}  {ok}')

    print()
    cl = [cdi(ref[n]) for n in names]
    cs = [cdi(mine[n]) for n in names]
    print('CDI from LIWC counts   mean %6.2f' % st.mean(cl))
    print('CDI from spaCy counts  mean %6.2f' % st.mean(cs))
    print('  bias %+.2f   MAE %.2f   r = %.3f' % (
        st.mean(cs) - st.mean(cl), st.mean([abs(a - b) for a, b in zip(cs, cl)]), pearson(cl, cs)))
    ana = [ref[n]['Analytic'] for n in names]
    print("  r(spaCy CDI, LIWC's own Analytic) = %.3f" % pearson(cs, ana))

    print()
    n_ok = sum(1 for r in rows if r[4] == 'OK')
    n_rank = sum(1 for r in rows if r[4] == 'rank only')
    print(f'{n_ok}/{len(rows)} usable in absolute terms, {n_rank} rank-only, '
          f'{len(rows) - n_ok - n_rank} fail outright')
    return 0


if __name__ == '__main__':
    sys.exit(main())
