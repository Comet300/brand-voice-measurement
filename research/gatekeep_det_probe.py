"""Empirical determinism probe for pinned local HF transformer inference (GATEKEEPING).

Tests the axes the brief names: repeat runs, batch size, sequence padding, thread
count. Reports max absolute divergence in the raw score AND -- the key practical
question -- whether a 2-decimal rounded output ever changes.
"""
import os, sys, json, hashlib
import numpy as np

os.environ.setdefault("HF_HOME", "/tmp/hf_cache")
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")

import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

MODEL = sys.argv[1] if len(sys.argv) > 1 else "SamLowe/roberta-base-go_emotions"
NTHREADS = int(os.environ.get("PROBE_THREADS", "1"))
torch.set_num_threads(NTHREADS)

# Brand-copy-like sentences of deliberately varying length so that batching
# changes the amount of pad tokens each item sees.
TEXTS = [
    "We believe design should be accessible to everyone, everywhere.",
    "Our platform helps teams move faster.",
    "Built for scale. Trusted by millions of creators who demand more from their tools every day.",
    "Get started free.",
    "The new release introduces a redesigned workspace, faster rendering, and collaboration "
    "features requested by our community over the past eighteen months.",
    "Why settle?",
    "Precision engineering, uncompromising materials, and a commitment to craft.",
    "Join us.",
]

tok = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForSequenceClassification.from_pretrained(MODEL, dtype=torch.float32)
model.eval()


def weight_hash():
    h = hashlib.sha256()
    for name, p in sorted(model.state_dict().items()):
        h.update(name.encode())
        h.update(np.ascontiguousarray(p.detach().cpu().numpy()).tobytes())
    return h.hexdigest()[:16]


@torch.inference_mode()
def logits_for(texts, batch_size, padding):
    out = []
    for i in range(0, len(texts), batch_size):
        chunk = texts[i:i + batch_size]
        enc = tok(chunk, return_tensors="pt", padding=padding,
                  truncation=True, max_length=512)
        out.append(model(**enc).logits.to(torch.float64).numpy())
    return np.concatenate(out, axis=0)


def to_probs(logits):
    t = torch.from_numpy(logits)
    if logits.shape[1] > 2:
        return torch.sigmoid(t).numpy()   # go_emotions is multi-label
    return torch.softmax(t, dim=-1).numpy()


R = {}
variants = {}

# A. Repeat runs, byte-identical configuration.
variants["bs1_nopad"] = logits_for(TEXTS, 1, False)
base = variants["bs1_nopad"]
reps = [logits_for(TEXTS, 1, False) for _ in range(5)]
R["A_repeat_bs1_bit_exact"] = all(np.array_equal(base, r) for r in reps)
R["A_repeat_bs1_max_logit_diff"] = float(max(np.abs(base - r).max() for r in reps))

# B. Batch size (co-varies padding, which is the realistic case).
for bs in (1, 2, 4, 8):
    variants[f"bs{bs}_pad"] = logits_for(TEXTS, bs, True)
ref = variants["bs1_pad"]
R["B_batchsize_bit_exact"] = all(
    np.array_equal(ref, variants[f"bs{bs}_pad"]) for bs in (1, 2, 4, 8))
R["B_batchsize_max_logit_diff"] = float(max(
    np.abs(ref - variants[f"bs{bs}_pad"]).max() for bs in (1, 2, 4, 8)))

# C. Explicit pad-to-512 at batch size 1 vs no padding at all.
variants["bs1_pad512"] = logits_for(TEXTS, 1, "max_length")
R["C_pad512_vs_nopad_bit_exact"] = bool(np.array_equal(base, variants["bs1_pad512"]))
R["C_pad512_vs_nopad_max_logit_diff"] = float(
    np.abs(base - variants["bs1_pad512"]).max())

# D. THE KEY QUESTION: does any variant change a 2-decimal rounded probability?
pv = {k: to_probs(v) for k, v in variants.items()}
for r in reps:
    pv[f"rep{len(pv)}"] = to_probs(r)
p0 = pv["bs1_nopad"]
rounded = {k: np.round(v, 2) for k, v in pv.items()}
R["D_rounded_2dp_identical_all_variants"] = all(
    np.array_equal(rounded["bs1_nopad"], v) for v in rounded.values())
worst = float(max(np.abs(p0 - v).max() for v in pv.values()))
R["D_max_prob_diff_all_variants"] = worst
R["D_worst_diff_as_fraction_of_rounding_tick"] = worst / 0.005 if worst else 0.0
# how near did any probability sit to a .xx5 rounding boundary?
dist_to_edge = np.abs((p0 * 100) - np.round(p0 * 100 - 0.5) - 0.5).min() / 100
R["D_closest_any_prob_sat_to_a_rounding_boundary"] = float(dist_to_edge)

R["_meta"] = {
    "model": MODEL, "torch": torch.__version__, "threads": NTHREADS,
    "arch": os.uname().machine,
    "blas": "accelerate" if "BLAS_INFO=accelerate" in torch.__config__.show() else "other",
    "weight_sha16": weight_hash(), "n_labels": int(base.shape[1]),
    "numpy": np.__version__,
}
print(json.dumps(R, indent=2))
