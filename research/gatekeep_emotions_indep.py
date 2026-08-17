"""Is go_emotions independent of CDI formality AND our expressiveness axis?

MIT model, apache-2.0 training data => the only licence-clean candidate so far.
So the deciding question is Rule 4: does it add a dimension, or re-measure
formality / punctuation-driven expressiveness?
"""
import os, sys, json
import numpy as np

os.environ.setdefault("HF_HOME", "/tmp/hf_cache")
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
sys.path.insert(0, "prototype")
sys.path.insert(0, "/tmp")

import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
torch.set_num_threads(1)
import spacy
from voiceprint import VoicePrint, Estimate
from gatekeep_registers import REGISTERS, grow

nlp = spacy.load("en_core_web_sm")
M = "SamLowe/roberta-base-go_emotions"
tok = AutoTokenizer.from_pretrained(M)
mdl = AutoModelForSequenceClassification.from_pretrained(M, dtype=torch.float32); mdl.eval()
LABELS = [mdl.config.id2label[i] for i in range(len(mdl.config.id2label))]


@torch.inference_mode()
def emo(batch):
    enc = tok(batch, return_tensors="pt", padding=True, truncation=True, max_length=512)
    return torch.sigmoid(mdl(**enc).logits.to(torch.float64)).numpy()


rows = {}
for name, text in REGISTERS.items():
    t = grow(text)
    doc = nlp(t)
    sents = sorted({s.text.strip() for s in doc.sents})
    sents = [s for s in sents if len(s.split()) >= 3]
    E = np.concatenate([emo(sents[i:i + 8]) for i in range(0, len(sents), 8)])
    vp = VoicePrint(nlp, t)
    f, e, a = vp.formality(), vp.expressiveness(), vp.adjective_density()
    rows[name] = {
        "cdi": f.value if isinstance(f, Estimate) else None,
        "expr": e.value if isinstance(e, Estimate) else None,
        "adj": a.value if isinstance(a, Estimate) else None,
        "emo_mean": E.mean(0),
        "neutral": float(E[:, LABELS.index("neutral")].mean()),
        # aggregate valence-ish summaries that a brand would plausibly report
        "n_sents": len(sents),
    }

names = list(rows)
cdi = np.array([rows[n]["cdi"] for n in names], dtype=float)
expr = np.array([rows[n]["expr"] for n in names], dtype=float)
_adj = [rows[n]["adj"] for n in names]
if any(v is None for v in _adj):
    print("NOTE: adjective_density returned Insufficient for "
          f"{sum(v is None for v in _adj)}/{len(_adj)} registers -> r_adj omitted")
    adj = np.full(len(names), np.nan)
else:
    adj = np.array(_adj, dtype=float)
Emat = np.vstack([rows[n]["emo_mean"] for n in names])   # (6 registers, 28 labels)


def safe_r(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if np.isnan(a).any() or np.isnan(b).any():
        return float("nan")
    if np.std(a) == 0 or np.std(b) == 0:
        return float("nan")
    return float(np.corrcoef(a, b)[0, 1])


print(f"{'label':18s} {'r_CDI':>8s} {'r_expr':>8s} {'r_adj':>8s} {'mean':>8s} {'range':>8s}")
out = {}
for j, lab in enumerate(LABELS):
    col = Emat[:, j]
    rc, re_, ra = safe_r(cdi, col), safe_r(expr, col), safe_r(adj, col)
    out[lab] = {"r_cdi": rc, "r_expr": re_, "r_adj": ra,
                "mean": float(col.mean()), "range": float(col.max() - col.min())}
    if col.max() > 0.05:   # only labels that ever fire on brand-like copy
        print(f"{lab:18s} {rc:8.3f} {re_:8.3f} {ra:8.3f} {col.mean():8.4f} "
              f"{col.max()-col.min():8.4f}")

print("\nneutral score per register (the discriminating label):")
for n in names:
    print(f"  {n:20s} CDI={rows[n]['cdi']:7.2f} neutral={rows[n]['neutral']:.4f}")
neu = np.array([rows[n]["neutral"] for n in names])
print(f"\n  r(CDI, neutral)  = {safe_r(cdi, neu):.4f}")
print(f"  r(expr, neutral) = {safe_r(expr, neu):.4f}")
json.dump({"labels": LABELS, "per_label": out,
           "r_cdi_neutral": safe_r(cdi, neu)},
          open("/tmp/emotions_indep.json", "w"), indent=1)
