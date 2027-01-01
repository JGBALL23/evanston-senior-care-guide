# Reader review: memory-care-evanston, commit e867014 (branch claude/memory-care-answer-to-list-20270101)

Reader: independent reader, 1 January 2027. Read in /tmp/reader-memory-care-evanston at e867014cc40f4c2c7b759dd137a1529379c12217. No file of the repository changed; nothing committed, pushed or sent.

## What the commit changed

One sentence, added to the paragraph on who licenses assisted living memory care (build-guides.py, memory-care-evanston; _dist/guides/memory-care-evanston/index.html):

> "On the State's records, an Alzheimer's Special Care Program is listed at three Evanston assisted living establishments and one Evanston nursing home (read 28 December 2026): this site's Evanston list shows the four side by side, with what each record says."

The link is /senior-living-evanston/#memory-care. The sentence holds no quotation.

## Quote checker

`python3 /tmp/loop/ops/quotecheck.py --site /tmp/reader-memory-care-evanston --slug memory-care-evanston`: 23 quotations, 23 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 13 cited pages, 0 unreadable. I read the whole output. None of the 23 is in the changed sentence, and all of them were in the page before this commit. Nothing was left for me to fetch by hand for wording.

## Sources read for the changed sentence

1. The IDPH Facility Lookup (https://llcs.dph.illinois.gov/s/facility-lookup), read today, 1 January 2027, through the lookup's own public search and record calls. I read every row with an Evanston city for both facility types, "Assisted Living/Shared Housing Establishment" (658 rows) and "Long Term Care Facility" (3,849 rows), and opened each record's "Alzheimer's Special Care Program" field.
   - Assisted Living/Shared Housing, Evanston, active records: Mather Evanston (The), 425 Davis St: Yes, 12 Alzheimer's units. Three Crowns Park, 2323 McDaniel: Yes, 18. Trulee Evanston, 1815 Norwood Court: Yes, 33. This is the active record; the older record, "Inactive - CHOW", also says Yes, 33. Highlands at Westminster Place, 3131 Simpson Street: No. That makes three.
   - Long Term Care Facility, Evanston, active records: Westminster Place, 3200 Grant Street: Yes, with a skilled nursing capacity of 105. Alpine Care of Evanston: No. Every other active Evanston LTC record leaves the field blank: ALIYA of Evanston, Dobson Plaza, Three Crowns Park (LTC), The Pearl of Evanston, Alden Estates of Evanston, Mather Evanston (LTC) and Shore Homes East. That makes one.
2. The linked page on main, /senior-living-evanston/ (origin/main, _dist/senior-living-evanston/index.html). It has the section id="memory-care", headed "Memory care: 4 state-listed programs": "On the State's assisted living record, memory care shows as an Alzheimer's Special Care Program. The record lists one at 3 Evanston establishments (read 28 December 2026). The State's long term care records list a program at 1 Evanston nursing home." The section has four cards: The Mather, Three Crowns Park, Trulee Evanston and Westminster Place. Each card has its record line and "Illinois Department of Public Health lookup, read 28 December 2026".

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | An Alzheimer's Special Care Program is listed at three Evanston assisted living establishments | State (IDPH) records; assisted living; Evanston address; as read 28 Dec 2026 | IDPH Facility Lookup, facility type "Assisted Living/Shared Housing Establishment", field "Alzheimer's Special Care Program" under "Approved Services". Three active Evanston records say Yes today (Mather, Three Crowns Park, Trulee). Main list, "Memory care": "The record lists one at 3 Evanston establishments (read 28 December 2026)". | Same. It holds today, 1 Jan 2027. |
| 2 | ... and one Evanston nursing home | State records; nursing home (long term care licence); Evanston | IDPH Facility Lookup, facility type "Long Term Care Facility". Westminster Place, 3200 Grant Street, is the only active Evanston record that says Yes. Main list: "The State's long term care records list a program at 1 Evanston nursing home." | Same. The guide says "nursing home" and the source says long term care facility, a record with skilled nursing capacity 105, so the setting matches. The guide calls this one a nursing home, not an assisted living establishment. |
| 3 | (read 28 December 2026) | A date for all four records | Each of the four cards on the main list reads "Illinois Department of Public Health lookup, read 28 December 2026". | Same. Today's lookup gives the same four. |
| 4 | "On the State's records" | IDPH, Illinois | Both readings come from IDPH licensing records, one AL/SH record and one LTC record. No federal or payer claim is made. | Same. The guide says "records", in the plural, which covers the two record types. |
| 5 | This site's Evanston list "shows the four side by side, with what each record says" | Link /senior-living-evanston/#memory-care | On main, the anchor id="memory-care" exists. The section shows exactly those four cards, each with what its record says (units for AL; program listed for the LTC record). | Same. The link resolves on main. |
| 6 | Setting word "assisted living establishments" | Assisted living | The lookup type is "Assisted Living/Shared Housing Establishment". Per the research note, the tabs do not say which of the two an establishment is. | Same, for the reader's purpose. The paragraph's previous sentence already links the "licensed assisted living establishments" list, and all three present themselves as assisted living with memory care. No correction is needed. |

## Required corrections

None.

## Recommended additions (Improve; not a defect, no bar to publish-ready)

1. The sentence counts "four", and a family may read that as the whole memory care field. The linked list gives a further case the guide's readers plainly face, in the same section ("Memory care", /senior-living-evanston/#memory-care, this site's list from the IDPH records read 28 Dec 2026): "A nursing home can also have a dementia unit: ask each place which license its memory care is under." It also says: "ALIYA of Evanston also describes memory care on its own site (read 20 December 2026). Its State record leaves the program field blank, so ask how its memory care is licensed." Today's lookup confirms that the ALIYA of Evanston LTC record leaves the field blank. Scope: Evanston, State licensing records. Suggested clause after the new sentence: "A place can also describe memory care without a program on its State record, so ask each place which license its memory care is under." A later session should verify this.

## Advice check (e)

The sentence sends a family to a list of four named places, with the State record behind each. It states no cost, deadline or phone number. The paragraph's existing HelpLine number (1-800-252-8966) and the Care Compare pointer are unchanged. It is right for the reader the guide addresses (a family comparing memory care in Evanston). The one gap is the Recommended addition above.

Quotations checked: 0 (the changed sentence holds none; the page-wide checker run shows 23/23 FOUND). Claims scope-checked: 6. Scope defects: 0. Corrections required: 0.
Verdict: publish-ready
Reader: agent in cse_014eaiSd5djTwzmB3oxdE8F8

## Reader check 2027-01-01

Checked commit 8b5d15c9842a032681806302698b701e317e14c5 (branch claude/memory-care-answer-to-list-20270101), read in /tmp/reader-memory-care-evanston. No file of the repository changed; nothing committed, pushed or sent. Quote checker rerun: 23 quotations, 23 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 13 cited pages, 0 unreadable. The commit adds no quotation and no link.

- Changed sentence (Short answer, memory-care-evanston): "A place can also describe memory care without a program on its State record, so ask each place which license its memory care is under." Source: this site's list on main, /senior-living-evanston/#memory-care, section "Memory care: 4 state-listed programs": "A nursing home can also have a dementia unit: ask each place which license its memory care is under." and "ALIYA of Evanston also describes memory care on its own site (read 20 December 2026). Its State record leaves the program field blank, so ask how its memory care is licensed." Read today: ALIYA's own site (aliyaevanston.com) still lists "memory care" under "Levels of Care" and "specialized Memory Care support". The IDPH Facility Lookup, read earlier today for this review, shows the ALIYA of Evanston long term care record with the Alzheimer's Special Care Program field blank. Same scope: Evanston, the State's (IDPH) licensing records, any setting (assisted living or nursing home). The sentence gives no payer, figure or deadline. It is the Recommended addition as suggested, word for word, and it is right for the family reader the guide addresses.
Corrections verified
Reader: agent in cse_014eaiSd5djTwzmB3oxdE8F8
