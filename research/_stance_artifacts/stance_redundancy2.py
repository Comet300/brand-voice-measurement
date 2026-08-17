"""Second probe: (a) is self-mention redundant with the shipped i+we pronoun profile?
(b) does 'engagement' add anything beyond shipped 2nd-person/imperative/question rates?
(c) what does the Biber (pybiber, MIT) stance list add over the Hyland-style one?
"""
import os as _os, sys as _sys
# Inputs not redistributed here: text extracted from published papers (copyright)
# and tables derived from a published taxonomy. Substitute equivalents to re-run;
# the numbers this produced are recorded in the research notes alongside it.
for _p in ['/tmp/hyland_stance.json']:
    if not _os.path.exists(_p):
        _sys.exit(f'input not distributed: {_p}')

import json, re, glob
import numpy as np
import spacy

nlp = spacy.load("en_core_web_sm")
LEX = json.load(open('/tmp/hyland_stance.json'))
norm = lambda s: s.lower().replace('’', "'").strip()

SINGLE, MULTI = {}, {}
for cat, items in LEX.items():
    SINGLE[cat], MULTI[cat] = set(), []
    for it in items:
        n = re.sub(r'\s*\(v\.\)\s*', '', norm(it))
        if not n:
            continue
        (MULTI[cat].append(tuple(n.split())) if ' ' in n else SINGLE[cat].add(n))

# Biber lexical stance classes, transcribed from pybiber/biber_dict.py (MIT, David Brown 2025)
BIBER = {
    'downtoner': {'almost', 'barely', 'hardly', 'merely', 'mildly', 'nearly', 'only',
                  'partially', 'partly', 'practically', 'scarcely', 'slightly', 'somewhat'},
    'amplifier': {'absolutely', 'altogether', 'completely', 'definitely', 'drastically',
                  'enormously', 'entirely', 'extremely', 'fully', 'greatly', 'highly',
                  'intensely', 'perfectly', 'strongly', 'thoroughly', 'totally', 'utterly',
                  'very'},
    'emphatic': {'just', 'really', 'most', 'more'},
}


def rate(toks, S, M=()):
    n = len(toks) or 1
    used = [False] * len(toks)
    c = 0
    for ng in sorted(M, key=len, reverse=True):
        L = len(ng)
        for i in range(len(toks) - L + 1):
            if not any(used[i:i + L]) and tuple(toks[i:i + L]) == ng:
                for j in range(i, i + L):
                    used[j] = True
                c += 1
    for i, t in enumerate(toks):
        if not used[i] and t in S:
            used[i] = True
            c += 1
    return 100.0 * c / n


def chunks(path, size=400, maxn=12):
    w = re.sub(r'\s+', ' ', open(path, errors='ignore').read()).split()
    return [' '.join(w[i:i + size]) for i in range(0, min(len(w), size * maxn), size)]


files = sorted(glob.glob('research/_distill_src/*.txt') +
               glob.glob('extracted/*.txt'))
rows = []
for f in files:
    for ch in chunks(f):
        if len(ch.split()) < 380:
            continue
        doc = nlp(ch)
        words = [t for t in doc if not t.is_punct and not t.is_space]
        low = [t.lower_ for t in words]
        n = len(words) or 1
        r = {}
        r['selfmention'] = rate(low, SINGLE['selfmention'], MULTI['selfmention'])
        r['i_we'] = 100.0 * sum(1 for t in low if t in
                                {'i', 'me', 'my', 'mine', 'myself',
                                 'we', 'us', 'our', 'ours', 'ourselves'}) / n
        r['you'] = 100.0 * sum(1 for t in low if t in
                               {'you', 'your', 'yours', 'yourself', 'yourselves'}) / n
        r['quest'] = 100.0 * sum(1 for s in doc.sents if s.text.strip().endswith('?')) / \
            max(1, len(list(doc.sents)))
        r['imper'] = 100.0 * sum(1 for s in doc.sents
                                 if (lambda h: h is not None and h.pos_ == 'VERB'
                                     and h.tag_ == 'VB'
                                     and not any(c.dep_ == 'nsubj' for c in h.children))
                                 (s.root)) / max(1, len(list(doc.sents)))
        for k, S in BIBER.items():
            r[k] = rate(low, S)
        r['hedge'] = rate(low, SINGLE['hedge'], MULTI['hedge'])
        r['booster'] = rate(low, SINGLE['booster'], MULTI['booster'])
        # engagement beyond the shipped three: reader-directed shared-knowledge + asides
        r['shared_know'] = rate(low, set(), [tuple(x.split()) for x in
            ['of course', 'obviously', 'as we know', 'as is well known', 'it is well known',
             'clearly', 'as you know', 'needless to say', 'evidently', 'as expected',
             'well known', 'familiar to', 'commonly', 'traditionally', 'conventionally']])
        r['aside'] = 100.0 * (len(re.findall(r'\([^)]{10,}\)', doc.text)) +
                              len(re.findall(r'—[^—]{10,}—', doc.text))) / n
        rows.append(r)

M = {k: np.array([r[k] for r in rows]) for k in rows[0]}
print(f"n = {len(rows)} chunks of 400 words\n")

print("(a) SELF-MENTION vs shipped i/we pronoun rate:")
print(f"    r = {np.corrcoef(M['selfmention'], M['i_we'])[0,1]:.3f}   "
      f"means {M['selfmention'].mean():.3f} vs {M['i_we'].mean():.3f}")

print("\n(b) ENGAGEMENT candidates vs the three we already ship "
      "(2nd person, imperative, question):")
print(f"{'':16s}{'you':>9}{'imper':>9}{'quest':>9}")
for k in ('shared_know', 'aside'):
    print(f"    {k:12s}" + "".join(f"{np.corrcoef(M[k], M[o])[0,1]:9.3f}"
                                   for o in ('you', 'imper', 'quest')))
    print(f"      {k} mean={M[k].mean():.3f} sd={M[k].std():.3f} "
          f"zero-rate={100*(M[k]==0).mean():.1f}%")

print("\n(c) BIBER lexical classes vs Hyland-style hedge/booster:")
print(f"{'':16s}{'hedge':>9}{'booster':>9}")
for k in BIBER:
    print(f"    {k:12s}" + "".join(f"{np.corrcoef(M[k], M[o])[0,1]:9.3f}"
                                   for o in ('hedge', 'booster')) +
          f"   mean={M[k].mean():.3f} zero={100*(M[k]==0).mean():.0f}%")

print("\n(d) amplifier+emphatic vs downtoner as an intensity contrast:")
inten = M['amplifier'] + M['emphatic'] - M['downtoner']
print(f"    mean={inten.mean():.3f} sd={inten.std():.3f}")
for o in ('hedge', 'booster', 'you'):
    print(f"    r vs {o:9s} = {np.corrcoef(inten, M[o])[0,1]:6.3f}")
