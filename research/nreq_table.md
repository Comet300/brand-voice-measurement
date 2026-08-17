# Per-Variable Minimum Corpus Size (`N_req`)

Regenerated from `norms/liwc22_norms.csv` with the **calibrated** criterion:
`K * 100*sqrt(p(1-p)/N) <= signal/3`, where `K = 1.26` (measured overdispersion at
marketing lengths, `verify-min-text.md` §4) and `signal` = SD of the 15 published register
means. Script: `research/nreq.py`.

This table is the authoritative source for the tool's length gates. The coarse tiers in
earlier notes are superseded by it.

| variable | base rate % | signal SD | N_req (words) |
|---|---|---|---|
| `AllPunc` | 20.61 | 8.34 | 336 |
| `Exclam` | 1.16 | 1.96 | 427 |
| `OtherP` | 4.33 | 3.51 | 479 |
| `QMark` | 1.20 | 1.75 | 550 |
| `Conversation` | 1.32 | 1.80 | 574 |
| `BigWords` | 17.13 | 5.59 | 648 |
| `female` | 1.39 | 1.58 | 786 |
| `shehe` | 2.02 | 1.90 | 786 |
| `Linguistic` | 69.70 | 6.13 | 804 |
| `i` | 4.57 | 2.71 | 847 |
| `health` | 0.73 | 1.10 | 858 |
| `Period` | 7.95 | 3.48 | 862 |
| `food` | 0.67 | 0.96 | 1,035 |
| `netspeak` | 0.74 | 1.01 | 1,036 |
| `you` | 1.67 | 1.49 | 1,057 |
| `pronoun` | 15.07 | 4.04 | 1,120 |
| `Comma` | 3.93 | 2.19 | 1,123 |
| `Dic` | 88.04 | 3.64 | 1,133 |
| `Apostro` | 2.05 | 1.52 | 1,241 |
| `politic` | 0.40 | 0.67 | 1,263 |
| `work` | 2.48 | 1.62 | 1,313 |
| `function` | 54.78 | 5.09 | 1,364 |
| `ppron` | 10.24 | 3.08 | 1,388 |
| `assent` | 0.34 | 0.58 | 1,440 |
| `number` | 2.14 | 1.32 | 1,712 |
| `Physical` | 2.41 | 1.38 | 1,754 |
| `allure` | 6.86 | 2.22 | 1,860 |
| `male` | 1.55 | 1.08 | 1,873 |
| `focuspast` | 4.73 | 1.85 | 1,877 |
| `verb` | 16.98 | 3.25 | 1,910 |
| `filler` | 0.11 | 0.29 | 1,928 |
| `Culture` | 0.85 | 0.79 | 1,950 |
| `socrefs` | 8.17 | 2.26 | 2,106 |
| `focuspresent` | 4.67 | 1.74 | 2,108 |
| `Lifestyle` | 4.27 | 1.61 | 2,256 |
| `auxverb` | 8.64 | 2.10 | 2,558 |
| `adverb` | 5.22 | 1.65 | 2,611 |
| `nonflu` | 0.20 | 0.33 | 2,617 |
| `Affect` | 5.35 | 1.65 | 2,647 |
| `power` | 1.29 | 0.80 | 2,823 |
| `money` | 0.72 | 0.60 | 2,844 |
| `emotion` | 1.88 | 0.95 | 2,916 |
| `Social` | 12.16 | 2.26 | 2,994 |
| `Drives` | 4.38 | 1.37 | 3,178 |
| `article` | 6.83 | 1.68 | 3,210 |
| `emo_pos` | 1.10 | 0.68 | 3,352 |
| `tone_pos` | 3.49 | 1.19 | 3,395 |
| `Cognition` | 11.76 | 2.09 | 3,400 |
| `prosocial` | 0.73 | 0.54 | 3,570 |
| `swear` | 0.26 | 0.32 | 3,674 |
| `cogproc` | 10.33 | 1.85 | 3,849 |
| `ipron` | 4.83 | 1.23 | 4,307 |
| `we` | 0.87 | 0.52 | 4,474 |
| `Perception` | 9.28 | 1.63 | 4,512 |
| `achieve` | 1.22 | 0.61 | 4,635 |
| `negate` | 1.63 | 0.70 | 4,702 |
| `prep` | 13.08 | 1.85 | 4,732 |
| `illness` | 0.20 | 0.23 | 5,392 |
| `det` | 14.38 | 1.77 | 5,600 |
| `tentat` | 2.06 | 0.68 | 6,184 |
| `polite` | 0.47 | 0.32 | 6,593 |
| `conj` | 6.11 | 1.10 | 6,791 |
| `focusfuture` | 1.53 | 0.53 | 7,564 |
| `tone_neg` | 1.54 | 0.53 | 7,609 |
| `allnone` | 1.35 | 0.50 | 7,732 |
| `socbehav` | 3.94 | 0.84 | 7,754 |
| `leisure` | 0.64 | 0.33 | 8,169 |
| `visual` | 0.98 | 0.39 | 9,065 |
| `emo_neg` | 0.65 | 0.32 | 9,288 |
| `they` | 0.88 | 0.36 | 9,371 |
| `affiliation` | 1.94 | 0.53 | 9,809 |
| `insight` | 2.31 | 0.57 | 10,094 |
| `motion` | 1.68 | 0.46 | 10,959 |
| `comm` | 1.60 | 0.44 | 11,521 |
| `space` | 5.96 | 0.83 | 11,639 |
| `tech` | 0.30 | 0.19 | 12,219 |
| `curiosity` | 0.36 | 0.20 | 12,782 |
| `relig` | 0.23 | 0.16 | 12,834 |
| `differ` | 3.12 | 0.58 | 12,952 |
| `certitude` | 0.62 | 0.26 | 13,261 |
| `time` | 4.39 | 0.66 | 13,914 |
| `discrep` | 1.73 | 0.41 | 14,269 |
| `reward` | 0.18 | 0.13 | 16,253 |
| `ethnicity` | 0.14 | 0.11 | 16,274 |
| `feeling` | 0.46 | 0.20 | 16,501 |
| `friend` | 0.17 | 0.12 | 18,161 |
| `want` | 0.39 | 0.17 | 18,213 |
| `auditory` | 0.31 | 0.15 | 20,295 |
| `fatigue` | 0.07 | 0.07 | 21,310 |
| `adj` | 5.97 | 0.59 | 22,807 |
| `acquire` | 0.84 | 0.23 | 23,462 |
| `emo_sad` | 0.13 | 0.09 | 24,428 |
| `cause` | 1.36 | 0.28 | 24,579 |
| `death` | 0.15 | 0.09 | 25,471 |
| `sexual` | 0.08 | 0.07 | 25,770 |
| `family` | 0.42 | 0.15 | 25,770 |
| `home` | 0.39 | 0.14 | 27,401 |
| `risk` | 0.24 | 0.11 | 29,891 |
| `conflict` | 0.23 | 0.10 | 30,582 |
| `emo_anx` | 0.13 | 0.08 | 31,590 |
| `quantity` | 4.03 | 0.41 | 32,132 |
| `need` | 0.51 | 0.15 | 32,846 |
| `moral` | 0.26 | 0.10 | 33,613 |
| `wellness` | 0.05 | 0.04 | 38,222 |
| `emo_anger` | 0.13 | 0.07 | 41,960 |
| `attention` | 0.47 | 0.13 | 42,131 |
| `mental` | 0.03 | 0.03 | 62,883 |
| `substances` | 0.06 | 0.04 | 66,279 |
| `lack` | 0.13 | 0.04 | 104,985 |
| `memory` | 0.09 | 0.03 | 124,082 |
| `fulfill` | 0.14 | 0.04 | 133,508 |

## Cumulative counts

| corpus size | variables usable (of 111) |
|---|---|
| 300 words | **0** |
| 500 words | **3** |
| 1,000 words | **12** |
| 1,500 words | **24** |
| 2,500 words | **35** |
| 5,000 words | **57** |
| 10,000 words | **71** |
| 25,000 words | **93** |
| 50,000 words | **106** |
| 100,000 words | **108** |

At 300 words **nothing** clears the calibrated bar. `AllPunc` is first at 336 words.
