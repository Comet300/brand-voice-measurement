import spacy
nlp = spacy.load('en_core_web_sm')

COPY = """Our purpose-built, state-of-the-art platform helps forward-thinking teams
ship world-class experiences. We don't believe in one-size-fits-all. You have to
see it to believe it. Ships free. Order today. No minimum."""

doc = nlp(COPY)
print("="*92)
print("BIGWORDS DIVERGENCE — LIWC BigWords = 'percent words 7 letters or longer'")
print("="*92)
# spaCy tokenization
sp_words = [t for t in doc if not t.is_punct and not t.is_space]
sp_big = [t.text for t in sp_words if len(t.text) >= 7]
# whitespace tokenization (closer to how a human/LIWC reads a hyphenated compound as one word)
import re
ws_words = [w.strip(".,!?;:") for w in COPY.split()]
ws_words = [w for w in ws_words if w]
ws_big = [w for w in ws_words if len(w) >= 7]

print(f"\nspaCy      : {len(sp_words):3d} words, {len(sp_big):2d} big  -> BigWords = {100*len(sp_big)/len(sp_words):5.2f}%")
print(f"  big words: {sp_big}")
print(f"whitespace : {len(ws_words):3d} words, {len(ws_big):2d} big  -> BigWords = {100*len(ws_big)/len(ws_words):5.2f}%")
print(f"  big words: {ws_big}")
print(f"\n>>> ABSOLUTE DIVERGENCE: {abs(100*len(sp_big)/len(sp_words) - 100*len(ws_big)/len(ws_words)):.2f} percentage points")
print(f">>> LIWC-22 norms: BigWords SD across corpora is ~2.5-6.7 (manual Table 3).")
print(f">>> So this tokenization choice alone moves BigWords by a large fraction of a between-register SD.")

print()
print("="*92)
print("SENTENCE SEGMENTATION ON HEADLINE-STACK COPY (no terminal punctuation)")
print("="*92)
STACK = "Ships free\nOrder today\nNo minimum\nCancel anytime"
d2 = nlp(STACK)
print(f"  input has 4 display lines / 4 intended 'sentences'")
print(f"  spaCy parser sents: {len(list(d2.sents))} -> {[s.text.strip() for s in d2.sents]}")
w2=[t for t in d2 if not t.is_punct and not t.is_space]
print(f"  WPS computed = {len(w2)/len(list(d2.sents)):.2f}  vs intended = {len(w2)/4:.2f}")
print("  >>> WPS is a LIWC summary variable AND an input to Analytic. Web copy with")
print("      headline stacks / bullets will report inflated sentence length.")

print()
print("="*92)
print("EMOTICON vs EMOJI CLASSIFICATION (LIWC codes ':)' as a positive-tone WORD)")
print("="*92)
d3 = nlp("Great news :) shipping now 🔥 don't miss it")
for t in d3:
    print(f"  {t.text!r:12} is_punct={str(t.is_punct):5} is_alpha={str(t.is_alpha):5} pos={t.pos_:6} -> counted as word if we filter punct? {not t.is_punct and not t.is_space}")
print("  >>> Filtering is_punct drops ':)' which LIWC counts as a tone_pos word.")
print("  >>> LIWC also outputs AllPunc/Period/Comma/QMark/Exclam/Apostro/OtherP as")
print("      variables, so punctuation must be RETAINED and counted, not discarded.")
