import spacy
nlp = spacy.load('en_core_web_sm')

CASES = [
  ("contraction",      "I don't have time."),
  ("contraction2",     "We can't wait — it's here."),
  ("multiword_lack",   "I don't have enough."),
  ("multiword_need",   "You have to try this. We had to build it."),
  ("emoticon",         "Loving the new release :) so good :("),
  ("emoji",            "New drop 🔥 available now ✨"),
  ("netspeak",         "u gotta see this lol haha omg"),
  ("hyphen",           "A state-of-the-art, purpose-built platform."),
  ("possessive",       "The brand's voice is the team's asset."),
  ("url_hashtag",      "Read https://example.com/a?b=1 #BrandVoice @acme"),
  ("numerals",         "Save 20% on 3 items for $4.99."),
  ("tagline",          "Just do it."),
  ("ellipsis",         "Well... maybe. Sort of?"),
  ("sent_bound_abbr",  "Dr. Smith went to Acme Inc. on Jan. 5. He stayed."),
  ("sent_bound_nobrk", "Ships free\nOrder today\nNo minimum"),
]

print("="*100)
print("TOKENIZATION + SENTENCE SEGMENTATION PROBE — spaCy", spacy.__version__, "en_core_web_sm 3.8.0")
print("="*100)
for name, text in CASES:
    doc = nlp(text)
    toks = [t.text for t in doc]
    alpha = [t.text for t in doc if not t.is_punct and not t.is_space]
    sents = [s.text.replace("\n"," ") for s in doc.sents]
    print(f"\n--- {name} ---")
    print(f"  text        : {text!r}")
    print(f"  tokens ({len(toks):2d})  : {toks}")
    print(f"  non-punct({len(alpha):2d}): {alpha}")
    print(f"  sents  ({len(sents):2d})  : {sents}")
    print(f"  naive .split(): {len(text.split())} tokens")
    if len(alpha):
        print(f"  WPS spaCy = {len(alpha)/len(sents):.2f}   WPS naive-split-by-period = {len(text.split())/max(1,text.count('.')+text.count('!')+text.count('?')):.2f}")
