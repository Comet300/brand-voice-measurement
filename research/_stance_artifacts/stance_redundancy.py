"""Empirical redundancy probe: do Hyland-style stance rates track formality (CDI) or length?

Uses the project's own CDI term set and real text chunks from available corpora.
No claim here is taken from a source; every number is computed.
"""
import os as _os, sys as _sys
# Inputs not redistributed here: text extracted from published papers (copyright)
# and tables derived from a published taxonomy. Substitute equivalents to re-run;
# the numbers this produced are recorded in the research notes alongside it.
for _p in ['/tmp/hyland_stance.json']:
    if not _os.path.exists(_p):
        _sys.exit(f'input not distributed: {_p}')

import json, re, glob, math
import numpy as np
import spacy

nlp = spacy.load("en_core_web_sm")
LEX = json.load(open('/tmp/hyland_stance.json'))


def norm(s):
    return s.lower().replace('’', "'").strip()


# Build single-word and multiword matchers per category
SINGLE, MULTI = {}, {}
for cat, items in LEX.items():
    SINGLE[cat] = set()
    MULTI[cat] = []
    for it in items:
        n = norm(it)
        n = re.sub(r'\s*\(v\.\)\s*', '', n)
        if not n:
            continue
        if ' ' in n:
            MULTI[cat].append(tuple(n.split()))
        else:
            SINGLE[cat].add(n)


def stance_rates(doc_tokens):
    """Rate per 100 words for each stance category. Longest-match multiword first."""
    toks = [t.lower() for t in doc_tokens]
    n = len(toks) or 1
    out = {}
    for cat in LEX:
        used = [False] * len(toks)
        c = 0
        for ng in sorted(MULTI[cat], key=len, reverse=True):
            L = len(ng)
            for i in range(len(toks) - L + 1):
                if any(used[i:i + L]):
                    continue
                if tuple(toks[i:i + L]) == ng:
                    for j in range(i, i + L):
                        used[j] = True
                    c += 1
        for i, t in enumerate(toks):
            if not used[i] and t in SINGLE[cat]:
                used[i] = True
                c += 1
        out[cat] = 100.0 * c / n
    return out


# CDI, Pennebaker et al. 2014 unit-weighted form as recorded in the project.
def cdi(doc):
    words = [t for t in doc if not t.is_punct and not t.is_space]
    n = len(words) or 1
    def r(pred):
        return 100.0 * sum(1 for t in words if pred(t)) / n
    article = r(lambda t: t.lower_ in {'a', 'an', 'the'})
    prep = r(lambda t: t.tag_ == 'IN' or t.dep_ == 'prep')
    ppron = r(lambda t: t.tag_ in {'PRP', 'PRP$'})
    ipron = r(lambda t: t.lower_ in {'it', 'this', 'that', 'these', 'those', 'anything',
                                     'something', 'nothing', 'everything', 'which', 'what'})
    auxverb = r(lambda t: t.pos_ == 'AUX')
    conj = r(lambda t: t.pos_ in {'CCONJ', 'SCONJ'})
    adverb = r(lambda t: t.pos_ == 'ADV')
    negate = r(lambda t: t.dep_ == 'neg' or t.lower_ in {'no', 'not', 'never', 'none'})
    return 30 + article + prep - ppron - ipron - auxverb - conj - adverb - negate


def chunks(path, size=400, maxn=40):
    txt = open(path, errors='ignore').read()
    txt = re.sub(r'\s+', ' ', txt)
    w = txt.split()
    return [' '.join(w[i:i + size]) for i in range(0, min(len(w), size * maxn), size)]


files = sorted(glob.glob('research/_distill_src/*.txt') +
               glob.glob('extracted/*.txt'))
rows = []
for f in files:
    for ch in chunks(f, 400, 12):
        if len(ch.split()) < 380:
            continue
        doc = nlp(ch)
        words = [t.text for t in doc if not t.is_punct and not t.is_space]
        sr = stance_rates(words)
        md = 100.0 * sum(1 for t in doc if t.tag_ == 'MD') / max(1, len(words))
        sent_lens = [len([t for t in s if not t.is_punct]) for s in doc.sents]
        rows.append(dict(f=f.split('/')[-1], cdi=cdi(doc), md=md,
                         msl=float(np.mean(sent_lens)) if sent_lens else 0.0, **sr))

print(f"n chunks = {len(rows)} from {len(set(r['f'] for r in rows))} documents (400 words each)\n")
keys = ['hedge', 'booster', 'attitude', 'selfmention']
M = {k: np.array([r[k] for r in rows]) for k in keys + ['cdi', 'md', 'msl']}

print("Rate per 100 words (mean, sd, and % of chunks scoring exactly zero):")
for k in keys:
    v = M[k]
    print(f"  {k:12s} mean={v.mean():6.3f} sd={v.std():6.3f} zero-rate={100*(v==0).mean():5.1f}%")
print(f"  {'modal(MD)':12s} mean={M['md'].mean():6.3f} sd={M['md'].std():6.3f}")

print("\nPearson r against what we already ship:")
print(f"{'':14s}{'CDI':>9}{'modalMD':>9}{'meanSentLen':>13}")
for k in keys:
    rc = [np.corrcoef(M[k], M[o])[0, 1] for o in ('cdi', 'md', 'msl')]
    flag = '  <-- REDUNDANT' if max(abs(x) for x in rc) > 0.8 else ''
    print(f"  {k:12s}" + "".join(f"{x:9.3f}" for x in rc) + flag)

print("\nInter-stance correlations (are the 4 categories independent of each other?):")
for i, a in enumerate(keys):
    for b in keys[i + 1:]:
        print(f"  {a:12s} vs {b:12s} r={np.corrcoef(M[a], M[b])[0,1]:6.3f}")

# hedge minus booster: the certainty contrast
cert = M['booster'] - M['hedge']
print(f"\nCertainty contrast (booster - hedge): mean={cert.mean():.3f} sd={cert.std():.3f}")
for o in ('cdi', 'md', 'msl'):
    print(f"  r vs {o:4s} = {np.corrcoef(cert, M[o])[0,1]:6.3f}")

# Minimum length: split-half reliability by resampling word budget
print("\nSplit-half stability of hedge rate by text length (Spearman-Brown corrected):")
alltxt = []
for f in files:
    alltxt += re.sub(r'\s+', ' ', open(f, errors='ignore').read()).split()
rng = np.random.default_rng(0)
for size in (100, 200, 336, 500, 1000, 2000):
    a, b = [], []
    for _ in range(60):
        st = rng.integers(0, max(1, len(alltxt) - 2 * size))
        s1 = alltxt[st:st + size]
        s2 = alltxt[st + size:st + 2 * size]
        a.append(stance_rates(s1)['hedge'])
        b.append(stance_rates(s2)['hedge'])
    r = np.corrcoef(a, b)[0, 1]
    sb = 2 * r / (1 + r) if r > -1 else float('nan')
    print(f"  {size:5d} words: r_halves={r:6.3f}  Spearman-Brown={sb:6.3f}")
