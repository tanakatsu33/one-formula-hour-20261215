"""Write the make.fun entry for "One Spreadsheet Formula That Saves an Hour"."""
from pathlib import Path

ENTRY = r"""Timesheet -> hours per person (Google Sheets, US/UK). Paste in D1:

=ARRAYFORMULA(QUERY({TRIM(A2:A),IFERROR(REGEXEXTRACT(B2:B,"(?i)(\d+(?:\.\d+)?)\s*h")*1,0)+IFERROR(REGEXEXTRACT(B2:B,"(?i)(\d+(?:\.\d+)?)\s*m")/60,0)},"select Col1,sum(Col2) where Col1<>'' group by Col1 label Col1 'Name',sum(Col2) 'Hours'",0))

Example (A=Name, B=Time, rows 2-6):
Ana  | 1h 30m
Ben  | 45m
Ana  | 2h
Ben  | 1.5 hrs
Cy   | 90 min
Returns:
Name | Hours
Ana  | 3.5
Ben  | 2.25
Cy   | 1.5

Use when: h/m logs cost an hour of weekly duration cleanup and per-person subtotals; new rows update.

Checklist:
- Array literal error: A2:A and B2:B must cover the same rows.
- Parse error: locale uses ; - set File > Settings > Locale to US/UK.
- Use nonnegative h/m text, not clock times: 45m, 1h30m.
- 1,5h reads as 5h: replace commas with dots.
- ana and Ana total apart: fix case (TRIM already strips spaces).
- Row with no name is skipped: fill it in.
- #REF!: clear cells below/right so it can spill.
"""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
