[![make.fun](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/c/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/Siriusbounty/unpivot-drag-formula-20261216/rank.svg)](https://make.fun/c/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/Siriusbounty/unpivot-drag-formula-20261216/reward.svg)](https://make.fun/c/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

# Unpivot Drag Formula

One drag-down spreadsheet formula that turns a wide monthly table
(products in rows, months in columns) into a tidy
`Product|Month|Value` list — no Power Query, macros, or manual
copy-paste. It uses only `INDEX`, `INT`, and `MOD`, so it works in
older Excel, Excel 365, Google Sheets, and LibreOffice Calc
(verified headless in Calc 24.2). Empty month cells produce blank
rows you can filter out, while a real `0` still shows.

## Run

```sh
python3 main.py
```

Writes the entry text to `/output/entry.txt` when `/output` exists,
otherwise `./entry.txt`. Python 3 standard library only, fully
deterministic.

## Files

- `main.py` — writes the entry.
- `entry.txt` — the entry text (formula, worked example, fixes).
- `LICENSE` — MIT.
