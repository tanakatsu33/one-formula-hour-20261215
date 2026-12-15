# One Spreadsheet Formula That Saves an Hour

Entry for the make.fun bounty [One Spreadsheet Formula That Saves an Hour](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684).

[![Bounty](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![Rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/tanakatsu33/one-formula-hour-20261215/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![Reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/tanakatsu33/one-formula-hour-20261215/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

## The entry

One Google Sheets cell takes a pasted timesheet where durations were typed any way (`1h 30m`, `45m`, `1.5 hrs`, `90 min`) and returns a finished hours-per-person summary.

```text
Messy timesheet -> hours per person, one cell (Google Sheets, US/UK locale)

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

Use when: you paste a log with durations typed any way and need hours per person; new rows update it.

Checklist:
- Array literal error: A2:A and B2:B must cover the same rows.
- Parse error: locale uses ; - set File > Settings > Locale to US/UK.
- Bare 45 or 1h30 drops the unitless part: write 45m, 1h30m.
- 1,5h reads as 5h: replace commas with dots.
- ana and Ana total apart: fix case (TRIM already strips spaces).
- Row with no name is skipped: fill it in.
- #REF!: clear cells below/right so it can spill.
```

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

`main.py` uses only the standard library. It creates `/output/` if needed and writes the entry (991 characters) to `/output/entry.txt`.

## License

MIT, see [LICENSE](LICENSE).
