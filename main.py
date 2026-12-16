#!/usr/bin/env python3
"""One Spreadsheet Formula That Saves an Hour (make.fun entry).

Writes one reusable Google Sheets formula with example, when-to-use line
and error checklist to /output/entry.txt. Self-contained: no network,
no secrets, no files outside the repo.
"""

import os

ENTRY = 'GOOGLE SHEETS — Friday\'s overdue-invoice chase list, oldest first. Put cutoff date in F1 (e.g. 2026-12-15), paste in G2:\n=SORT(FILTER(A2:D401,(D2:D401<$F$1)*(D2:D401<>"")*(C2:C401>0)),4,TRUE)\nExample (A Invoice, B Customer, C $ owed, D Due): INV-7 Acme 400 2026-12-01 / INV-9 Beta 0 2026-11-20 / INV-11 Cygnus 250 2026-12-10 / INV-12 Delta 900 2026-12-20\nResult: INV-7 Acme 400 2026-12-01, then INV-11 Cygnus 250 2026-12-10 (paid INV-9 and not-yet-due INV-12 excluded; $650 to chase)\nWhen: collections scans 400 invoices every Friday; instead of filtering, sorting and deleting paid rows by hand (~1 hr), Priya pastes one formula and starts calling from the oldest debt down.\nCheck: #N/A = nobody overdue, good news, wrap in IFERROR(...,"All clear"). Empty result with old debts = D stored as text; reformat as date. Wrong rows = ranges must all end at row 401.'


MAX_CHARS = 1000


def validate_entry() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS or not ENTRY.strip():
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, not only whitespace")


def main() -> None:
    validate_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
