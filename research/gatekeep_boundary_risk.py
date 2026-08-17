"""How often does a ~1e-6 probability perturbation flip a 2-decimal rounded score?

The single-sample probe answered "never observed". That is weak evidence on its own.
This quantifies the risk analytically and by simulation over many real scores, because
the failure mode is a score landing within epsilon of a .xx5 boundary.
"""
import os, json
import numpy as np

os.environ.setdefault("HF_HOME", "/tmp/hf_cache")
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

torch.set_num_threads(1)
MODEL = "SamLowe/roberta-base-go_emotions"
tok = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForSequenceClassification.from_pretrained(MODEL, dtype=torch.float32)
model.eval()

# A larger, more varied set of brand-copy-like sentences => more scores => better
# estimate of how near scores land to rounding boundaries.
SENTS = [
    "We believe design should be accessible to everyone.",
    "Our platform helps teams move faster and ship with confidence.",
    "Built for scale, trusted by millions of creators worldwide.",
    "Get started for free today.", "Why settle for less?",
    "Precision engineering and uncompromising materials since 1987.",
    "Join a community of over two million makers.",
    "The release introduces a redesigned workspace and faster rendering.",
    "Terms and conditions apply to all promotional offers.",
    "We are sorry that your order did not arrive on time.",
    "This changes everything.", "Sustainably sourced, ethically made.",
    "Contact our support team for assistance with your account.",
    "Unlock your creative potential with intelligent tools.",
    "Quarterly revenue increased by twelve percent year over year.",
    "Nothing about this is ordinary.",
    "Please review the documentation before deploying to production.",
    "You deserve better than good enough.",
    "Our mission is to empower every person on the planet.",
    "Shipping is free on orders over fifty dollars.",
    "Handcrafted in small batches in northern Italy.",
    "The results speak for themselves.",
    "We reduced onboarding time from three weeks to two days.",
    "Discover what happens when technology gets out of the way.",
]

@torch.inference_mode()
def probs(texts, batch_size, padding):
    out = []
    for i in range(0, len(texts), batch_size):
        enc = tok(texts[i:i + batch_size], return_tensors="pt", padding=padding,
                  truncation=True, max_length=512)
        out.append(torch.sigmoid(model(**enc).logits.to(torch.float64)).numpy())
    return np.concatenate(out, axis=0)

p_ref = probs(SENTS, 1, False)
p_alt = [probs(SENTS, bs, True) for bs in (2, 4, 8, 16)]

eps = max(float(np.abs(p_ref - a).max()) for a in p_alt)
n = p_ref.size

# distance of every score to the nearest 2-decimal rounding boundary (.xx5)
scaled = p_ref * 100.0
dist = np.abs(scaled - np.floor(scaled) - 0.5) / 100.0
n_at_risk = int((dist < eps).sum())
observed_flips = sum(int((np.round(p_ref, 2) != np.round(a, 2)).sum()) for a in p_alt)

# Analytic: for scores ~uniform mod the tick, P(within eps of boundary) = 2*eps/0.01
p_boundary = 2 * eps / 0.01
res = {
    "n_scores": n,
    "observed_perturbation_eps": eps,
    "min_distance_to_rounding_boundary": float(dist.min()),
    "scores_within_eps_of_boundary": n_at_risk,
    "observed_2dp_flips": observed_flips,
    "analytic_P_flip_per_score": p_boundary,
    "expected_flips_at_this_n": p_boundary * n,
    "n_scores_before_one_flip_expected": (1 / p_boundary) if p_boundary else None,
}
print(json.dumps(res, indent=2))
