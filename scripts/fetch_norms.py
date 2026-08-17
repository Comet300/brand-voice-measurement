"""Download LIWC-22's published register norms and convert them to norms/liwc22_norms.csv.

Why this is a script and not a committed data file: the workbook is published openly by the
LIWC authors with no stated licence, and redistributing their artifact is a different act from
pointing at it. Every analysis in this repository that needs register anchors reads the CSV this
script produces.

Source: the LIWC-22 Development Manual, page 15 footnote 3.
Contents: 117 variables x 16 corpora (15 Test Kitchen registers plus a Total column), each with
a mean and a standard deviation. Sheet dated 2022-12-14.

    python scripts/fetch_norms.py

Requires: openpyxl.
"""
import csv
import sys
import urllib.request
from pathlib import Path

URL = ('https://www.liwc.app/static/documents/'
       'LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx')
OUT = Path(__file__).resolve().parent.parent / 'norms' / 'liwc22_norms.csv'
XLSX = OUT.with_name('LIWC-22.Descriptive.Statistics-Test.Kitchen.xlsx')


def main():
    try:
        import openpyxl
    except ImportError:
        sys.exit('needs openpyxl:  pip install openpyxl')

    OUT.parent.mkdir(parents=True, exist_ok=True)
    if not XLSX.exists():
        print(f'downloading {URL}')
        urllib.request.urlretrieve(URL, XLSX)
    print(f'{XLSX.name}: {XLSX.stat().st_size} bytes')

    ws = openpyxl.load_workbook(XLSX)['Sheet1']
    rows = list(ws.iter_rows(values_only=True))

    # Row 1 carries a register name above each pair of columns; row 2 labels them
    # Mean / Std. Deviation. Forward-fill the register name across its pair.
    registers, current = [], None
    for cell in rows[0][1:]:
        if cell:
            current = str(cell).strip()
        registers.append(current)
    stats = [str(c).strip() if c else '' for c in rows[1][1:]]

    header = ['variable']
    for reg, stat in zip(registers, stats):
        if not reg:
            continue
        header.append(f'{reg}_{"sd" if stat.lower().startswith("std") else "mean"}')

    with open(OUT, 'w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh)
        w.writerow(header)
        n = 0
        for row in rows[2:]:
            if not row[0]:
                continue
            w.writerow([str(row[0]).strip()] + [row[i + 1] for i, r in enumerate(registers) if r])
            n += 1
    print(f'wrote {OUT.relative_to(OUT.parent.parent)}: {n} variables, {len(header)-1} columns')


if __name__ == '__main__':
    main()
