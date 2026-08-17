"""Does the chunk-aggregation problem destroy the formality ranker's signal?

The document-level probe returned r=-0.01 with the CDI. Two rival explanations:
  (H1) the model measures something independent of the CDI  -> potentially valuable
  (H2) the model saturates at ~1.0 on multi-sentence input and measures nothing
       at the text length brands have -> useless, and the low r is an artefact
The model was trained on GYAFC *sentences*. So score sentence-by-sentence and
mean-pool, versus scoring 512-token chunks, and compare against the CDI.
"""
import os, sys, json
import numpy as np

os.environ.setdefault("HF_HOME", "/tmp/hf_cache")
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
sys.path.insert(0, "prototype")

import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
torch.set_num_threads(1)
import spacy
from voiceprint import VoicePrint, Estimate

sys.path.insert(0, "/tmp")
from gatekeep_registers import REGISTERS, grow  # noqa

nlp = spacy.load("en_core_web_sm")
M = "s-nlp/roberta-base-formality-ranker"
tok = AutoTokenizer.from_pretrained(M)
mdl = AutoModelForSequenceClassification.from_pretrained(M, dtype=torch.float32); mdl.eval()


@torch.inference_mode()
def p_formal(batch_texts):
    enc = tok(batch_texts, return_tensors="pt", padding=True, truncation=True, max_length=512)
    return torch.softmax(mdl(**enc).logits.to(torch.float64), -1)[:, 1].numpy()


rows = {}
for name, text in REGISTERS.items():
    t = grow(text)
    doc = nlp(t)
    sents = list({s.text.strip() for s in doc.sents})  # dedupe (we repeated the text)
    sents = [s for s in sents if len(s.split()) >= 3]
    per_sent = np.concatenate([p_formal(sents[i:i + 8]) for i in range(0, len(sents), 8)])
    vp = VoicePrint(nlp, t)
    f = vp.formality()
    rows[name] = {
        "cdi": f.value if isinstance(f, Estimate) else None,
        "sent_mean": float(per_sent.mean()),
        "sent_sd": float(per_sent.std()),
        "sent_min": float(per_sent.min()),
        "sent_max": float(per_sent.max()),
        "n_sents": len(sents),
    }

print(f"{'register':20s} {'CDI':>8s} {'sentmean':>9s} {'sd':>7s} {'min':>7s} {'max':>7s} n")
for k, v in rows.items():
    print(f"{k:20s} {v['cdi']:8.2f} {v['sent_mean']:9.4f} {v['sent_sd']:7.4f} "
          f"{v['sent_min']:7.4f} {v['sent_max']:7.4f} {v['n_sents']}")

cdi = [v["cdi"] for v in rows.values()]
sm = [v["sent_mean"] for v in rows.values()]


def rank(a):
    return np.argsort(np.argsort(np.asarray(a, float))).astype(float)


print(f"\nSENTENCE-LEVEL mean-pooled:")
print(f"  pearson  r(CDI, formality) = {np.corrcoef(cdi, sm)[0,1]:.4f}")
print(f"  spearman rho              = {np.corrcoef(rank(cdi), rank(sm))[0,1]:.4f}")
json.dump(rows, open("/tmp/chunking_result.json", "w"), indent=1)
