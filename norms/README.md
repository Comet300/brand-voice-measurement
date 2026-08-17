# Register norms

Empty by design. `python scripts/fetch_norms.py` downloads LIWC-22's openly published descriptive
statistics workbook (117 variables x 16 register corpora, means and standard deviations) and converts
it to `liwc22_norms.csv`, which every analysis here reads.

The workbook is published by the LIWC authors outside the licensed software, with no stated licence.
Fetching it is not the same act as redistributing it, so this repository does the former.

These are used only as **interpretable anchors** ("more formal than New York Times articles"). Note
carefully: **no corpus in the set is marketing copy**, so they locate a register, they do not say
whether copy is good, and z-scores against them must not be presented as "compared to normal
language".
