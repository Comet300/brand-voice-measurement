"""What fraction of LIWC's affect/cognition dictionary is publicly available as seeds?

LIWC's manual Table 2 publishes exactly four exemplar words per category plus the total entry
count. Those exemplars are the only legitimate seed for any induction method, so the ratio of
published-to-total bounds how much any distillation attempt would have to invent.

Entry counts transcribed from the LIWC-22 manual Table 2 (see research/01-liwc22-internals.md).
"""
ENTRY_COUNTS = {
    'memory': 26, 'allnone': 35, 'fulfill': 49, 'need': 55, 'want': 56, 'reward': 62,
    'fatigue': 66, 'acquire': 74, 'curiosity': 76, 'lack': 89, 'allure': 105, 'discrep': 108,
    'emo_anx': 120, 'risk': 128, 'certitude': 131, 'emo_sad': 134, 'polite': 142, 'cause': 169,
    'emo_anger': 181, 'tentat': 230, 'prosocial': 242, 'achieve': 277, 'conflict': 305,
    'differ': 325, 'emo_pos': 337, 'comm': 350, 'moral': 356, 'insight': 383,
    'affiliation': 384, 'emo_neg': 618, 'power': 856, 'tone_pos': 1020, 'emotion': 1030,
    'tone_neg': 1530,
}
PUBLISHED_EXEMPLARS = 4  # Table 2 gives four per category
HAND_AUTHORABLE_CEILING = 250  # from prototype/stance_lexicon.py: ~80 entries covered 5 categories


def main():
    total = sum(ENTRY_COUNTS.values())
    seeds = PUBLISHED_EXEMPLARS * len(ENTRY_COUNTS)
    print(f"categories                : {len(ENTRY_COUNTS)}")
    print(f"total entries             : {total:,}")
    print(f"published as seeds        : {seeds}")
    print(f"fraction public           : {100 * seeds / total:.1f}%")
    print(f"required expansion factor : {(total - seeds) / seeds:.0f}x")
    print()
    tractable = {c: n for c, n in ENTRY_COUNTS.items() if n <= HAND_AUTHORABLE_CEILING}
    print(f"hand-authorable (<= {HAND_AUTHORABLE_CEILING} entries): {len(tractable)} categories, "
          f"{sum(tractable.values()):,} entries")
    print(f"  {', '.join(sorted(tractable, key=tractable.get))}")
    print()
    hard = {c: n for c, n in ENTRY_COUNTS.items() if n > HAND_AUTHORABLE_CEILING}
    print(f"needs an existing open lexicon: {len(hard)} categories, {sum(hard.values()):,} entries")
    print(f"  {', '.join(sorted(hard, key=hard.get, reverse=True))}")


if __name__ == '__main__':
    main()
