"""Cross-lingual test of the formality index with the instrument held constant.

The earlier EN/RO comparison used LIWC-22 for English and LIWC2015 for Romanian, so
instrument version was confounded with language. Here the same spaCy code scores both
sides (en_core_web_sm / ro_core_news_sm) on the same 12 parallel documents, using
Universal Dependencies tags so the category definitions are identical by construction.

Also measures the enclitic-article mechanism directly: Romanian marks definiteness as a
morphological feature on the noun, not as a separate token, so any article RATE undercounts
it structurally.
"""
import math
import statistics as st
import sys
from pathlib import Path

import spacy

DIRS = {'en': Path('<CORPUS_DIR>'),
        'ro': Path('<CORPUS_DIR_RO>')}
MODELS = {'en': 'en_core_web_sm', 'ro': 'ro_core_news_sm'}
NEG = {'en': {'no', 'not', "n't", 'never', 'none', 'nothing', 'neither', 'nor', 'without'},
       'ro': {'nu', 'nici', 'niciun', 'nicio', 'nimic', 'niciodată', 'nimeni', 'fără', 'ba'}}
IDS = [f'{i:02d}' for i in range(1, 13)]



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


def profile(nlp, text, lang):
    doc = nlp(text)
    words = [t for t in doc if not t.is_punct and not t.is_space]
    wc = len(words)
    pct = lambda n: 100 * n / wc

    def pos(*tags):
        return pct(sum(1 for t in words if t.pos_ in tags))

    art = sum(1 for t in words if t.pos_ == 'DET' and 'Art' in t.morph.get('PronType'))
    # Universal Dependencies puts the Romanian enclitic definite article on the noun itself.
    def_nouns = sum(1 for t in words if t.pos_ in ('NOUN', 'PROPN')
                    and 'Def' in t.morph.get('Definite'))
    return {
        'WC': wc,
        'WPS': wc / max(1, len(list(doc.sents))),
        'article_tokens': pct(art),
        'article_plus_enclitic': pct(art + def_nouns),
        'enclitic_only': pct(def_nouns),
        'prep': pos('ADP'),
        'pron': pos('PRON'),
        'auxverb': pos('AUX'),
        'adverb': pos('ADV'),
        'conj': pos('CCONJ', 'SCONJ'),
        'negate': pct(sum(1 for t in words if t.text.lower() in NEG[lang])),
    }


def cdi(d, article_key='article_tokens'):
    return (30 + d[article_key] + d['prep'] - d['pron']
            - d['auxverb'] - d['conj'] - d['adverb'] - d['negate'])


def pearson(a, b):
    ma, mb = st.mean(a), st.mean(b)
    den = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
    return float('nan') if den == 0 else sum((x - ma) * (y - mb) for x, y in zip(a, b)) / den


def spearman(a, b):
    def rk(v):
        s = sorted(range(len(v)), key=lambda i: v[i])
        r = [0] * len(v)
        for p, i in enumerate(s):
            r[i] = p
        return r
    return pearson(rk(a), rk(b))


def main():
    _require_corpus(*DIRS.values())
    prof = {}
    for lang, model in MODELS.items():
        nlp = spacy.load(model)
        for i in IDS:
            text = (DIRS[lang] / f'nuvi_{lang}_{i}.txt').read_text(encoding='utf-8')
            prof[(lang, i)] = profile(nlp, text, lang)

    print('=== Instrument held constant: spaCy on both sides, UD tags, same code ===\n')
    print(f'{"variable":22s} {"EN mean":>8s} {"RO mean":>8s} {"RO/EN":>7s} {"r(EN,RO)":>9s} {"rho":>7s}')
    print('-' * 66)
    for k in ['WC', 'WPS', 'article_tokens', 'enclitic_only', 'article_plus_enclitic',
              'prep', 'pron', 'auxverb', 'adverb', 'conj', 'negate']:
        e = [prof[('en', i)][k] for i in IDS]
        o = [prof[('ro', i)][k] for i in IDS]
        ratio = st.mean(o) / st.mean(e) if st.mean(e) else float('nan')
        print(f'{k:22s} {st.mean(e):8.2f} {st.mean(o):8.2f} {ratio:7.2f} '
              f'{pearson(e, o):9.3f} {spearman(e, o):7.3f}')

    print('\n=== The enclitic mechanism, measured ===')
    for lang in ('en', 'ro'):
        a = st.mean([prof[(lang, i)]['article_tokens'] for i in IDS])
        d = st.mean([prof[(lang, i)]['enclitic_only'] for i in IDS])
        print(f'  {lang.upper()}: article tokens {a:5.2f}%   nouns marked Definite=Def {d:5.2f}%'
              f'   -> invisible to a token rate: {d:5.2f} pp')

    print('\n=== Formality index across languages, same instrument ===')
    ce = [cdi(prof[('en', i)]) for i in IDS]
    co = [cdi(prof[('ro', i)]) for i in IDS]
    print(f'  CDI (article = tokens only)      EN {st.mean(ce):6.2f}  RO {st.mean(co):6.2f}'
          f'   r = {pearson(ce, co):.3f}  rho = {spearman(ce, co):.3f}')
    ce2 = [cdi(prof[('en', i)], 'article_plus_enclitic') for i in IDS]
    co2 = [cdi(prof[('ro', i)], 'article_plus_enclitic') for i in IDS]
    print(f'  CDI (article + enclitic marking)  EN {st.mean(ce2):6.2f}  RO {st.mean(co2):6.2f}'
          f'   r = {pearson(ce2, co2):.3f}  rho = {spearman(ce2, co2):.3f}')
    print(f'\n  within-EN spread {min(ce):.1f}..{max(ce):.1f}   '
          f'within-RO spread {min(co):.1f}..{max(co):.1f}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
