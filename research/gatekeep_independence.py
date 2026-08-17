"""Independence test: do candidate HF model outputs correlate with our CDI formality?

Rule 4 of the brief: a model that predicts formality is REDUNDANT. This measures it
on register-varied text rather than asserting it. Uses the project's own CDI via
voiceprint.py so the comparison is against what we actually ship.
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

# Register-varied passages. Each needs to be long enough that the CDI is computable,
# so these are deliberately padded to a few hundred words by repetition of
# register-consistent sentences (the CDI is a rate, so repetition preserves it).
REGISTERS = {
    "legal_formal": (
        "The parties acknowledge that the provisions of this agreement shall be "
        "governed by the laws of the applicable jurisdiction. In the event of a "
        "dispute regarding the interpretation of any clause, the matter shall be "
        "referred to arbitration in accordance with the rules of the association. "
        "The obligations of the contracting entity remain in force for the duration "
        "of the term, notwithstanding any change in the composition of the board. "
        "Liability for consequential damages is excluded to the extent permitted by "
        "the relevant statute. Notice under this section must be delivered in writing "
        "to the registered address of the recipient. "
    ),
    "corporate_neutral": (
        "The quarterly results reflect an improvement in operating margin across the "
        "principal business segments. Revenue growth was driven by an increase in "
        "subscription renewals and by expansion within the enterprise customer base. "
        "Management expects the investment in infrastructure to contribute to a "
        "reduction in unit costs over the coming periods. The company continues to "
        "evaluate opportunities for the deployment of capital in adjacent markets. "
        "Operating expenses remained within the guidance provided at the beginning of "
        "the financial year. "
    ),
    "brand_warm": (
        "We built this for the people who care about the details. Our team spends "
        "months getting a single feature right, because we think you can tell the "
        "difference. We started in a small workshop with a simple idea, and we still "
        "make every piece the same careful way. You will find that our materials are "
        "chosen for how they age, not just how they look on the first day. We would "
        "rather make fewer things and make them properly. "
    ),
    "casual_expressive": (
        "Okay, so this is genuinely exciting! We have been working on it forever and "
        "we cannot wait for you to try it. Is it perfect? No! But it is really, really "
        "good, and it gets better every week. Just give it a go and tell us what you "
        "think. Seriously, we read everything. Oh, and it is free, which is nice. "
        "What are you waiting for? "
    ),
    "support_plain": (
        "To reset your password, open the settings page and select the account tab. "
        "Enter your current password, then type the new password twice. If you do not "
        "remember your current password, click the link that says forgot password and "
        "check your email. The message can take a few minutes to arrive. If it does "
        "not arrive, look in your spam folder. Contact support if you still cannot get "
        "in. "
    ),
    "narrative": (
        "She opened the shop at five every morning, before the street had woken up. "
        "Her father had done the same thing for thirty years, and his mother before "
        "him. He never wrote the recipes down, so she learned them by watching his "
        "hands. When he died the ovens stayed cold for a week, and the neighbours left "
        "flowers by the door. She lit them again on a Tuesday, and the smell brought "
        "half the street out onto the pavement. "
    ),
}

# Repeat each to clear the CDI 654-word gate while preserving closed-class rates.
def grow(t, target=900):
    out = t
    while len(out.split()) < target:
        out += t
    return out

nlp = spacy.load("en_core_web_sm")

CANDIDATES = {
    "s-nlp/roberta-base-formality-ranker": ("formal_prob", 1),
    "SamLowe/roberta-base-go_emotions": ("multi", None),
}

rows = {}
for name, text in REGISTERS.items():
    t = grow(text)
    vp = VoicePrint(nlp, t)
    f = vp.formality()
    e = vp.expressiveness()
    rows[name] = {
        "text": t,
        "cdi": f.value if isinstance(f, Estimate) else None,
        "expr": e.value if isinstance(e, Estimate) else None,
    }

print("register CDI / expressiveness:")
for k, v in rows.items():
    print(f"  {k:20s} CDI={v['cdi']} expr={v['expr']}")

# --- formality ranker: expect HIGH correlation with CDI => redundant
M = "s-nlp/roberta-base-formality-ranker"
tok = AutoTokenizer.from_pretrained(M)
mdl = AutoModelForSequenceClassification.from_pretrained(M, dtype=torch.float32); mdl.eval()

@torch.inference_mode()
def formal_score(text):
    """Chunk to 512 tokens, mean-pool the formal probability."""
    ids = tok(text, add_special_tokens=False)["input_ids"]
    win = 510
    chunks = [ids[i:i + win] for i in range(0, len(ids), win)]
    ps = []
    for c in chunks:
        enc = {"input_ids": torch.tensor([[tok.cls_token_id] + c + [tok.sep_token_id]])}
        enc["attention_mask"] = torch.ones_like(enc["input_ids"])
        p = torch.softmax(mdl(**enc).logits.to(torch.float64), -1)[0, 1].item()
        ps.append(p)
    return float(np.mean(ps)), len(chunks)

cdi, hf = [], []
print("\nformality-ranker vs CDI:")
for k, v in rows.items():
    s, nch = formal_score(v["text"])
    print(f"  {k:20s} CDI={v['cdi']:.2f}  hf_formal={s:.4f}  chunks={nch}")
    cdi.append(v["cdi"]); hf.append(s)
r = float(np.corrcoef(cdi, hf)[0, 1])


def rank(a):
    order = np.argsort(np.argsort(np.asarray(a, dtype=float)))
    return order.astype(float)


rho = float(np.corrcoef(rank(cdi), rank(hf))[0, 1])
print(f"\n  PEARSON  r(CDI, hf_formality) = {r:.4f}   n={len(cdi)}")
print(f"  SPEARMAN rho(CDI, hf_formality) = {rho:.4f}")
json.dump({"pearson": r, "spearman": rho, "n": len(cdi),
           "cdi": cdi, "hf_formal": hf, "registers": list(rows)},
          open("/tmp/independence_formality.json", "w"), indent=1)

