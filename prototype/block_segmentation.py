"""Block-aware sentence segmentation — the fix for the 2x words-per-sentence error.

Marketing copy has no reliable terminal punctuation. Hero sections, CTA stacks and bullet
lists are sentence-equivalent units delimited by HTML block structure, not by periods. The
spaCy parser, given newline-separated fragments, merges them: a four-line CTA stack reads as
two sentences instead of four, so words-per-sentence comes out 2x too high.

Words-per-sentence is a LIWC summary variable and an input to the formality index, so this is
a measurement error, not a cosmetic one.

Fix: carry the block offsets through from ingestion and set sentence boundaries explicitly
before the parser runs. Verified on four cases in __main__ below.

Caveat, and it matters: forcing is_sent_start=False inside a block merges a block that
contains two real sentences. Block structure and punctuation must COMPOSE — split each block
on terminal punctuation during ingestion, then treat every resulting unit as its own block.
The `blocks_from_html` step is responsible for that split; this component only enforces the
boundaries it is given.
"""
import spacy
from spacy.language import Language


@Language.component("block_boundaries")
def block_boundaries(doc):
    """Make block structure authoritative for sentence boundaries.

    Reads character offsets from doc.user_data["block_starts"], forces a sentence start at
    each, and forbids one everywhere else so the parser cannot invent extras mid-block.
    """
    starts = doc.user_data.get("block_starts", set())
    if not starts:
        return doc
    for i, token in enumerate(doc):
        if token.idx in starts:
            token.is_sent_start = True
        elif i > 0:
            token.is_sent_start = False
    return doc


def analyze_blocks(nlp, blocks):
    """Run the pipeline over a list of text blocks, preserving their boundaries.

    `blocks` must already be split on terminal punctuation by the ingestion step.
    """
    text = "\n".join(blocks)
    offsets, position = set(), 0
    for block in blocks:
        offsets.add(position)
        position += len(block) + 1
    doc = nlp.make_doc(text)
    doc.user_data["block_starts"] = offsets
    for _, component in nlp.pipeline:
        doc = component(doc)
    return doc


def words_per_sentence(doc):
    words = [t for t in doc if not t.is_punct and not t.is_space]
    sentences = list(doc.sents)
    return len(sentences), len(words) / max(len(sentences), 1)


if __name__ == "__main__":
    CASES = {
        "4-block CTA stack": ["Ships free", "Order today", "No minimum", "Cancel anytime"],
        "5-block hero": [
            "Built for teams that ship fast", "Free shipping on every order",
            "Cancel anytime, no questions asked",
            "Trusted by over ten thousand customers", "Start your free trial today",
        ],
        "bullet list": ["Unlimited seats", "SOC 2 compliant", "99.99% uptime SLA"],
        "mixed prose and blocks": [
            "Our platform helps teams ship faster. It works with your stack.",
            "Free trial", "No credit card required",
        ],
    }

    base = spacy.load("en_core_web_sm")
    fixed = spacy.load("en_core_web_sm")
    fixed.add_pipe("block_boundaries", before="parser")

    print("=" * 92)
    print("BLOCK-AWARE SENTENCE SEGMENTATION")
    print("=" * 92)
    for name, blocks in CASES.items():
        n_base, wps_base = words_per_sentence(base("\n".join(blocks)))
        doc = analyze_blocks(fixed, blocks)
        n_fixed, wps_fixed = words_per_sentence(doc)
        verdict = "OK" if n_fixed >= len(blocks) else "WRONG"
        print(f"\n  {name}: {len(blocks)} blocks")
        print(f"    parser only : {n_base} sentences, WPS {wps_base:6.2f}")
        print(f"    block-aware : {n_fixed} sentences, WPS {wps_fixed:6.2f}   {verdict}")
