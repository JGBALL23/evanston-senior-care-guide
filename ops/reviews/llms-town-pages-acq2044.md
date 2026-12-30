# Reader review: llms.txt, commit 7805bbec (branch claude/llms-town-pages-20261230), ACQ-2044

Read 30 December 2026 by an independent reader, in a clone at /tmp/reader-llms.txt. No repository file was changed.

## What the commit changed

The commit adds one section to llms.txt (and _dist/llms.txt), "## Licensed places by town, near Evanston". It has eight lines, one each for Deerfield, Glenview, Highland Park, Lake Bluff, Lincolnwood, Morton Grove, Northbrook and Wilmette. tools/build_llms.py writes each line from the town page's own <title> and meta description, so every line reads:

"[Assisted Living and Memory Care in <Town>, IL: Every Licensed Place](https://evanstonseniorcareguide.com/senior-living-<town>/): Every licensed assisted living and memory care place in <Town>, IL that the State's record lists: its license, its units, its last yearly inspection, the starting price it prints and how to open each report."

## Checker output

`python3 /tmp/loop/ops/quotecheck.py --site /tmp/reader-llms.txt --slug llms.txt` printed:
"llms.txt: no built page at /tmp/reader-llms.txt/_dist/guides/llms.txt/index.html" and "SUMMARY: llms.txt ?/? found".
The checker did not read the file. I read the added lines myself: they hold no quotation marks, so there is no quotation to check. Each line describes the town page it links to, so I checked each line against that page (_dist/senior-living-<town>/index.html and the record pages it links to) and against main.

## Table

| # | The guide's claim (llms.txt line) | The guide's scope | The source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | Link target /senior-living-<town>/ for the 8 towns | 8 town pages | Each exists on origin/main (source and _dist) and returns 200 on the live site today | same |
| 2 | Link text = page title, "Assisted Living and Memory Care in <Town>, IL: Every Licensed Place" | 8 pages | Matches each page's <title> character for character | same |
| 3 | "Every licensed assisted living and memory care place in <Town>, IL that the State's record lists" | Every licensed assisted living or memory care place in the town, of any license type | Page intro, under "Assisted living and memory care in <Town>: every licensed place": "The N places in <Town> that the State licenses for assisted living, or for sheltered care alone ... A nursing home can also hold sheltered care beds; nursing homes are not listed here." Source: IDPH Facility Lookup, read 28 December 2026 | SCOPE DEFECT (all 8 lines). The pages list only places with an IDPH assisted living license or a sheltered-care-only license. A memory care unit in a nursing home is licensed but is left out. Corrected: "Every place in <Town>, IL that the State licenses for assisted living, or for sheltered care alone (nursing homes are not listed), as the State's record read 28 December 2026 lists it: ..." |
| 4 | "its license" | Each place | Every entry has a "License" row (type, status, dates) | same |
| 5 | "its units" | Each place | Assisted living entries: "Units on the record". Sheltered care entries (Belmont Village Glenview; Arden Courts at Northbrook): "Beds on the record" | Holds for 6 lines. For Glenview and Northbrook, part of the defect in row 7 (beds, not units) |
| 6 | "its last yearly inspection" | Each place | Every entry has "Last yearly inspection on the record" | same |
| 7 | "the starting price it prints and how to open each report" | Each place on the page | Assisted living entries link to a record page whose "The starting price it prints" row shows the price, or "no price printed", and which explains "Open a report yourself" / "how to open each inspection report yourself". The 2 sheltered care entries (Belmont Village Glenview; Arden Courts at Northbrook) have no record page. They carry only "Its long term care record is on the State's lookup." with no link and no steps; their price ("no price printed") appears only on /senior-living-prices/ | SCOPE DEFECT for Glenview and Northbrook. Holds for the other 6 towns. Corrected (Glenview, Northbrook): "... its license, its units (beds, for a place licensed for sheltered care), its last yearly inspection and, for each assisted living place, the starting price it prints and how to open each report; for a place licensed for sheltered care, where its long term care record is." |
| 8 | Placement under "## Licensed places by town, near Evanston"; Evanston and prices pages left out; any page naming Westminster Place left out | llms.txt structure | build_llms.py excludes senior-living-evanston and senior-living-prices and skips any page containing "Westminster Place". None of the 8 pages contains it | same |

## Required corrections

1. All 8 lines (row 3), a scope defect. "Every licensed assisted living and memory care place" is wider than what the pages list. Source sentence (each town page, intro under its H1): "The N places in <Town> that the State licenses for assisted living, or for sheltered care alone, in alphabetical order, each with the same facts from the State's record. A nursing home can also hold sheltered care beds; nursing homes are not listed here." Corrected line: "Every place in <Town>, IL that the State licenses for assisted living, or for sheltered care alone (nursing homes are not listed): its license, its units, its last yearly inspection, the starting price it prints and how to open each report." Because build_llms.py copies the meta description, the fix goes in the town page template's meta description and the files are rebuilt. That also corrects the same wording on the pages themselves.
2. Glenview and Northbrook lines (row 7), a scope defect. "the starting price it prints and how to open each report" does not hold for Belmont Village Glenview or Arden Courts at Northbrook. Source text (town page, those entries): "Beds on the record 182" / "Beds on the record 56" and "Its long term care record is on the State's lookup." (no link, no steps, no price). Corrected line: "... its license, its units (beds, for a place licensed for sheltered care), its last yearly inspection and, for each assisted living place, the starting price it prints and how to open each report; for a place licensed for sheltered care, where its long term care record is." Another fix that would also work: give the sheltered care entries a link to the State's lookup and steps to open their report, plus their price row ("no price printed"), and then keep the current wording.

## Recommended additions

- None found for llms.txt. Outside the changed sentences, for whoever owns the Glenview page: Arbor Terrace Glenview's license reads "Probationary, 1 September 2026 to 29 December 2026", and that end date passed yesterday. The page was read 28 December 2026. The next license on the State's lookup should be re-read, the way the Belmont Village entry already shows "the next".

## Notes on what I could not re-read

- The llms.txt lines carry no figures or dates of their own. The claim of completeness ("that the State's record lists") rests on the pages' 28 December 2026 reading of the IDPH Facility Lookup (https://llcs.dph.illinois.gov/s/facility-lookup). That lookup is a script-driven app; a plain fetch returns 301, and I did not re-read it today. The pages state their read date, and the lines point to them.

Quotations checked: 0. Claims scope-checked: 48. Scope defects: 10. Corrections required: 10.
Verdict: publish-ready after corrections

Reader: agent in cse_014eaiSdJkGWoqiQW7mWGJNM

Corrections applied: claude/llms-town-pages-20261230 c2c806a, 2026-12-30, cse_014eaiSdJkGWoqiQW7mWGJNM (both scope defects: tools/build_towns.py description; 8 town pages and llms.txt rebuilt)

## Reader check 2026-12-30 (commit c2c806a)

Read in a fresh clone of claude/llms-town-pages-20261230 at /tmp/reader-llms.txt. No repository file was changed. `quotecheck.py --slug llms.txt` printed "no built page at .../_dist/guides/llms.txt/index.html" and "SUMMARY: llms.txt ?/? found". It did not read the file, so I read it myself. The changed lines hold no quotation marks. llms.txt and _dist/llms.txt are identical. Each line's text is the same as the meta description of the town page it links to (_dist/senior-living-<town>/index.html). All 8 link targets exist on origin/main.

- Deerfield, Glenview, Highland Park, Lake Bluff, Lincolnwood, Morton Grove, Northbrook, Wilmette (8 lines, one wording): "Every place in <Town>, IL that the State licenses for assisted living, or for sheltered care alone (nursing homes are not listed), with the facts from the State's record and the starting price where the place prints one." Source: each town page's intro under "Assisted living and memory care in <Town>: every licensed place": "The N places in <Town> that the State licenses for assisted living, or for sheltered care alone, in alphabetical order, each with the same facts from the State's record. A nursing home can also hold sheltered care beds; nursing homes are not listed here. ... Read on 28 December 2026." Same scope: the place (Illinois, the town), the license (assisted living, or sheltered care alone) and the exclusion (nursing homes) all match. Row 3 is closed.
- The same sentence, on price, for Glenview and Northbrook. Source: Belmont Village Glenview and Arden Courts at Northbrook carry "Beds on the record" and "Its long term care record is on the State's lookup." On /senior-living-prices/ they read "no price printed". Every assisted living entry links to a record page with "The starting price it prints". I checked all 16 record pages: 9 print a price and 7 read "no price printed". The line no longer promises units, a price or report steps for every place. "Where the place prints one" holds for the two sheltered care places, which print no price. Same scope. Row 7 is closed.
- Not a defect: the town page shows each price one link away, on the place's record page or on /senior-living-prices/, not on the town page itself. The line does not give the 28 December 2026 read date, but the page it links to does.

Corrections verified

Reader: agent in cse_014eaiSdJkGWoqiQW7mWGJNM
