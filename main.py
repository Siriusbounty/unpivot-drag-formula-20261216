#!/usr/bin/env python3
"""Write the spreadsheet-formula entry deterministically (stdlib only)."""
import os

ENTRY = """Unpivot a wide month table without Power Query — paste in F2, drag down to F10:

=IF(INDEX($B$2:$D$4,INT((ROW()-2)/3)+1,MOD(ROW()-2,3)+1)="","",INDEX($A$2:$A$4,INT((ROW()-2)/3)+1)&"|"&INDEX($B$1:$D$1,MOD(ROW()-2,3)+1)&"|"&INDEX($B$2:$D$4,INT((ROW()-2)/3)+1,MOD(ROW()-2,3)+1))

Input A1:D4: Product|Jan|Feb|Mar; Apple|10|12|; Banana|7|9|11; Cherry|5||8
Output F2:F10: Apple|Jan|10, Apple|Feb|12, (blank), Banana|Jan|7, Banana|Feb|9, Banana|Mar|11, Cherry|Jan|5, (blank), Cherry|Mar|8

Use: wide monthly export → tidy list ready for PivotTable/chart/import, no Power Query or manual copy. INDEX/INT/MOD only: old Excel, 365, Sheets, LibreOffice (tested Calc 24.2).

Fixes: months ≠3 → change divisor 3 + B:D ranges; start ≠row 2 → adjust ROW()-2; filter blank rows (real 0 still shows); text-numbers stay text; drag too far → #REF!, stop at products×months rows.
"""


def main() -> None:
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
