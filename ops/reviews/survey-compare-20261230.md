# Survey rows, data files against the State's lookup: run of 30 Dec 2026

Tool: ops/tools/survey_compare.js (task ACQ-2050, session cse_014eaiSf2diLGgBgXDpjHeg7), run on a clone of main d29902fc: data/evanston-records.json (4 places), data/town-records.json (16 places and the held record of Lake Forest Place). Surveys since 1 January 2025. One reader (the tool); the differences below are to be read by hand before any page changes.

```
SAME  the-mather  State 4 / data 4  entries 6024078 AL
SAME  three-crowns-park  State 4 / data 4  entries 6025778 AL, 6007462 Long Term Care Facility
SAME  trulee-evanston  State 11 / data 11  entries 6025886 AL
SAME  westminster-place  State 4 / data 4  entries 6023536 AL
SAME  wellshire-morton-grove  State 3 / data 3  entries 6026478 AL
SAME  artis-senior-living-of-wilmette  State 3 / data 3  entries 6020486 AL
DIFF  lincolnwood-place  State 10 / data 10  entries 6023886 AL, 6013213 Long Term Care Facility
      2026-08-29: posted State plan+report, data plan
SAME  covenant-living-of-northbrook  State 1 / data 1  entries 6020936 AL
DIFF  northbrook-inn-memory-care  State 2 / data 2  entries 6024303 AL
      2026-05-01: posted State plan+report, data plan
SAME  weinberg-community  State 6 / data 6  entries 6026453 AL
SAME  vi-at-the-glen  State 2 / data 2  entries 6025936 AL
SAME  montclair-senior-living-and-memory-care  State 3 / data 3  entries 6020028 AL
SAME  emerald-place  State 11 / data 11  entries 6022628 AL, 6022628 AL
SAME  inspirations-of-northbrook  State 5 / data 5  entries 6021436 AL
SAME  north-shore-place  State 9 / data 9  entries 6024286 AL, 6024286 AL
SAME  arbor-terrace-glenview  State 7 / data 7  entries 6020386 AL
SAME  carrington-at-lincolnwood  State 6 / data 6  entries 6021611 AL
SAME  sunrise-of-highland-park  State 5 / data 5  entries 6025578 AL
SAME  modena-green-oaks  State 10 / data 10  entries 6025111 AL
DIFF  arbor-terrace-highland-park  State 7 / data 8  entries 6020403 AL
      count: State 7, data 8
      data row not on the State's list: 2026-02-18 
SAME  lake-forest-place  State 2 / data 2  entries 6023553 AL
18 of 21 agree
```

## What the three differences need

- lincolnwood-place, 29 Aug 2026 and northbrook-inn-memory-care, 1 May 2026: the data says only the place's plan of correction is posted; the State's list shows the link 'View 2567/POC' (in the other rows of that kind, the data says report and plan). Open the document behind the link and record what it holds; then bring the data in line, or record why 'plan' alone is right. These are the only two rows with posted ['plan'] in data/town-records.json.
- arbor-terrace-highland-park, 18 Feb 2026: the data has two rows with that exit date (one with no type and nothing posted, one complaint and incident with the report); the State's list as the tool read it has one. Read the Surveys tab of both entries named ARBOR TERRACE HIGHLAND PARK by hand; then either the data loses a row or the tool learns what it missed.

## Read by hand, 30 Dec 2026 (task ACQ-2052)

- lincolnwood-place, 29 Aug 2026: the document behind "View 2567/POC" (SOCLincolnwood8.29.pdf, 2 pages) is the place's plan of correction alone, with no State statement of deficiencies. The data's posted ["plan"] HOLDS. The tool now prints such a row as CHECK, since the link's name does not say which kind of document it opens.
- northbrook-inn-memory-care, 1 May 2026: the document behind the link (4 pages) is the State's statement of deficiencies (State form, Annual Licensure Survey) with the provider's plan of correction filled in. The data said the plan alone: CORRECTED to report and plan on branch claude/northbrook-inn-posted-20261230 (commit 39b798c); the page's row now reads "State report and the place's plan of correction".
- arbor-terrace-highland-park, 18 Feb 2026: the State's list prints survey D9I611 twice with that date, once with no type and nothing posted, once with three types and "View 2567". The data reproduces both rows, so it HOLDS. The tool had joined them by Survey ID; it now keeps two different rows under one ID (identical rows in two entries of one name still count once).
- Run of the corrected tool on these three, against the correction branch: arbor-terrace-highland-park SAME (8 / 8), northbrook-inn-memory-care SAME (2 / 2), lincolnwood-place CHECK (read above: holds).
