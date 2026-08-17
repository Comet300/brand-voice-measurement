"""hedgehog: determinism + independence from CDI, at document scale.

Our documented gap: the hedging detector is `tag_==MD` only, seeing ~7% of the
hedge inventory. hedgehog is token-classification, so document aggregation is a
RATE (hedge cues per 100 words) rather than a pooled probability -- which is the
same statistical object our other measures are, and avoids the saturation that
destroyed the formality ranker.
"""
import os, sys, json, hashlib
import numpy as np

os.environ.setdefault("HF_HOME", "/tmp/hf_cache")
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
sys.path.insert(0, "prototype")
sys.path.insert(0, "/tmp")

import torch
from transformers import AutoTokenizer, AutoModelForTokenClassification
torch.set_num_threads(1)
import spacy
from voiceprint import VoicePrint, Estimate
from gatekeep_registers import REGISTERS, grow

M = "jeniakim/hedgehog"
LAB = ["C", "D", "E", "I", "N"]
tok = AutoTokenizer.from_pretrained(M)
mdl = AutoModelForTokenClassification.from_pretrained(M, dtype=torch.float32); mdl.eval()
nlp = spacy.load("en_core_web_sm")


@torch.inference_mode()
def hedge_counts(text, stride=400):
    """Sliding non-overlapping 400-wordpiece windows; count non-C cue tokens.
    Returns dict of label -> count, plus n wordpieces."""
    ids = tok(text, add_special_tokens=False)["input_ids"]
    counts = {l: 0 for l in LAB}
    for i in range(0, len(ids), stride):
        w = ids[i:i + stride]
        enc = {"input_ids": torch.tensor([[tok.cls_token_id] + w + [tok.sep_token_id]])}
        enc["attention_mask"] = torch.ones_like(enc["input_ids"])
        p = mdl(**enc).logits.argmax(-1)[0].tolist()[1:-1]
        for x in p:
            counts[LAB[x]] += 1
    return counts, len(ids)


# --- determinism: 3 repeats must be bit-identical in the COUNT (the reported number)
t0 = grow(REGISTERS["brand_warm"])
reps = [hedge_counts(t0) for _ in range(3)]
det = all(r[0] == reps[0][0] for r in reps)
print(f"determinism: 3 repeats identical counts = {det}  counts={reps[0][0]}")

# window-boundary sensitivity: does changing the chunk stride change the rate?
strides = {s: hedge_counts(t0, stride=s)[0] for s in (200, 300, 400, 500)}
print("stride sensitivity (chunk-aggregation problem, quantified):")
for s, c in strides.items():
    cue = sum(v for k, v in c.items() if k != "C")
    print(f"  stride={s:4d} total_cues={cue}  breakdown={ {k:v for k,v in c.items() if k!='C'} }")

# --- independence from CDI
rows = {}
for name, text in REGISTERS.items():
    t = grow(text)
    c, n_wp = hedge_counts(t)
    cues = sum(v for k, v in c.items() if k != "C")
    vp = VoicePrint(nlp, t)
    f = vp.formality()
    st = vp.stance()
    modal = st.get("modal")
    rows[name] = {
        "cdi": f.value if isinstance(f, Estimate) else None,
        "hedge_rate_per100wp": 100.0 * cues / n_wp,
        "modal_rate": modal.value if isinstance(modal, Estimate) else None,
        "breakdown": {k: v for k, v in c.items() if k != "C"},
    }

print(f"\n{'register':20s} {'CDI':>8s} {'hedge/100wp':>12s} {'modal_rate':>11s}  breakdown")
for k, v in rows.items():
    mr = v["modal_rate"]
    print(f"{k:20s} {v['cdi']:8.2f} {v['hedge_rate_per100wp']:12.3f} "
          f"{(f'{mr:.3f}' if mr is not None else 'Insuff'):>11s}  {v['breakdown']}")

cdi = np.array([v["cdi"] for v in rows.values()], float)
hr = np.array([v["hedge_rate_per100wp"] for v in rows.values()], float)


def rank(a):
    return np.argsort(np.argsort(np.asarray(a, float))).astype(float)


print(f"\n  r(CDI, hedge_rate)    = {np.corrcoef(cdi, hr)[0,1]:.4f}")
print(f"  rho(CDI, hedge_rate)  = {np.corrcoef(rank(cdi), rank(hr))[0,1]:.4f}")
mr = [v["modal_rate"] for v in rows.values()]
if all(x is not None for x in mr):
    mra = np.array(mr, float)
    print(f"  r(modal_rate, hedge_rate) = {np.corrcoef(mra, hr)[0,1]:.4f}  "
          "(overlap with what we ALREADY measure)")
else:
    print(f"  modal_rate Insufficient in {sum(x is None for x in mr)}/{len(mr)} registers")
json.dump(rows, open("/tmp/hedgehog_result.json", "w"), indent=1, default=str)
