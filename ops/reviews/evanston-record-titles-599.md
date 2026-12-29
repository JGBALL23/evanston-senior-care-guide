# Reader review: evanston-record-titles-599 (senior-living-evanston record pages)

Commit 14d22962d6f69cd2745a04ff3f017b565783baf4 on claude/evanston-record-titles-20261229, read 29 December 2026 in /tmp/reader-senior-living-evanston. Main at baabf6b1 is an ancestor of the commit.

Pages changed: senior-living-evanston/the-mather, three-crowns-park, trulee-evanston (source and _dist identical). westminster-place: not changed by the commit (checked with git show; its source and _dist are byte-identical).

## Quotecheck

`quotecheck.py --site /tmp/reader-senior-living-evanston --slug senior-living-evanston` answered "no built page at _dist/guides/senior-living-evanston/index.html": the tool reads only _dist/guides/SLUG/. To run it, I copied the five built pages (hub and four records) unchanged into a scratch site under _dist/guides/ and ran it with one --slug for each. Exit 0.
- senior-living-evanston (hub, not changed by this commit): 2 quotations, both FOUND ("55 and Over Apartment Rentals", avidorliving.com/evanston/; "Life Plan Community for those 62 and better", thematherevanston.com/). One short term was not found ("Partially elderly handicapped", HUD). It is a note only, and the sentence is not changed here.
- the-mather, three-crowns-park, trulee-evanston, westminster-place: 0 quotations of four or more words. The short terms not found ("Nothing posted", "No Results!", "View 2567", "View 2567/POC", Trulee's "a month") are interface labels of the IDPH lookup, which is built in JavaScript, or the guide's own negative. They are notes, and none sits in a changed sentence.
- Pages the checker could not read, which I fetched myself: data.cms.gov/provider-data/dataset/4pq5-n9py answers 403 to the landing page. Its metastore API reads "modified":"2026-11-01", which matches "Provider Information of 1 November 2026" (unchanged text). alpine-evanston.com/contact-us/ answers 200 (hub, unchanged). llcs.dph.illinois.gov/s/facility-lookup answers 200 but is a JavaScript application. The record facts were checked against data/evanston-records.json.

## Table

| # | Guide's claim (changed sentence) | Guide's scope | Source's scope, with its heading | Result |
|---|---|---|---|---|
| 1 | The Mather title, og:title and JSON-LD name: "The Mather, Evanston: Assisted Living License and Inspections" | The Mather's Illinois assisted living license (425 Davis St, Evanston) and the State's visits under it | IDPH Facility Lookup, entry of type "Assisted Living/Shared Housing Establishment", "Mather Evanston (The)", 425 Davis St, Active 22 Jul 2026 to 21 Jul 2027, 10 permanent and 12 Alzheimer's units (22 units, above the 16 that bound shared housing, so an assisted living establishment). The nursing home has a separate license, and the page keeps it in its own section. No price claim, because the Mather prints only an independent living price. | same |
| 2 | Three Crowns Park title, og:title and JSON-LD name: "Three Crowns Park, Evanston: Assisted Living License and Inspections" | Three Crowns Park's assisted living license (2323 McDaniel, Evanston) and its visits | IDPH entry of type "Assisted Living/Shared Housing Establishment", Active 11 Mar 2026 to 10 Mar 2027, 18 Alzheimer's units. The page says the nursing home and sheltered care beds are separate licenses. No care price printed, so no "Starting Price". | same |
| 3 | Trulee title, og:title and JSON-LD name: "Trulee Evanston: Assisted Living License, Inspections and Starting Price" | Trulee's assisted living license and visits, plus the prices its site prints | IDPH entry "Trulee Evanston", Probationary 1 Nov 2026 to 28 Feb 2027, 127 floating and 33 Alzheimer's units. truleeevanston.com/floor-plans/ (checker's copy; a direct curl today got 403) under "Assisted Living Floor Plans": "Studio Prices starting at $7,575"; under "Memory Care Floor Plans": "Private Studio Prices starting at $11,750", "Rates listed include the cost of care for each memory care floor plan". No ", Evanston" is added because the name already has it. | same |
| 4 | Trulee meta, og and JSON-LD description: "...how to open each report, and the starting price its own site prints." | the prices Trulee's own site prints | the same floor-plans page prints "Prices starting at" for IL, AL and MC. The page body adds "Its page does not say 'a month'", and the page shows no "month". | same |
| 5 | The Mather, figure: starting price section unchanged ("entrance fee from $734,900") | (not changed by this commit) | (not changed) | not in scope of this commit |
| 6 | The Mather, visit-questions button: href changed from https://www.thematherevanston.com/contact-us/ to https://www.thematherevanston.com/, label "Its own site, with its information request" | where a family sends its questions before a visit | thematherevanston.com/contact-us/ is live today (HTTP 200, title "Contact Us \| The Mather in Evanston"). Under "Contact Us" / "Get ready to nourish your aspirations" it reads: "For more information about The Mather, complete the form below or call (847) 492.5000." followed by its own HubSpot form (adb05cbb...). The home page carries only the brochure form (c6892598...), whose text is "Upon submission, you will instantly receive the guide". The same form appears on /contact-us/. The home page has no information request form, only a nav link to Contact. | **CORRECTION** (not a scope defect: the link and label send the family to the wrong page). The change comes from data/evanston-communities.json line 92 (commit 6fd4fb34, already on main), which points `contact` at the home page so that the Evanston list cites the page that prints "Life Plan Community...". The rebuild carried it onto the record page, and the commit message does not mention it. |
| 7 | The Mather JSON-LD about.url changed to https://www.thematherevanston.com/ | the organization's site | home page, 200 | same (a home page is a correct url for the place itself) |
| 8 | Links against main | all internal hrefs on the three changed pages | every one exists on origin/main. External: thematherevanston.com/ 200, /contact-us/ 200 | same |
| 9 | Westminster Place keeps its old title and description | (not changed) | git show 14d22962 touches no Westminster file | same |

## Required corrections

1. The Mather record page, visit-questions button (senior-living-evanston/the-mather/index.html line 195 and _dist). Point it back to the page with the information request form, as on main: `<a class="place__go" href="https://www.thematherevanston.com/contact-us/" ...>Its own information request page</a>`. Do this in the record builder, for example from help-places.json `"contact": "https://www.thematherevanston.com/contact-us/"`, or from a separate field in evanston-communities.json. The Evanston list's citation of the home page for "Life Plan Community for those 62 and better" stays as it is. The source sentence, from https://www.thematherevanston.com/contact-us/ under "Contact Us": "For more information about The Mather, complete the form below or call (847) 492.5000." The home page now linked has no such form, only a brochure download ("Upon submission, you will instantly receive the guide").

## Recommended additions

None.

Quotations checked: 2. Claims scope-checked: 9. Scope defects: 0. Corrections required: 1.

Verdict: publish-ready after corrections

Reader: agent in cse_014eaiSeBykdN59KstADzh39

Corrections applied: claude/evanston-record-titles-20261229 5cd8d8a, 2026-12-29, cse_014eaiSeBykdN59KstADzh39 (The Mather record page keeps /contact-us/ and the label "Its own information request page").

## Reader check 2026-12-29

Commit 5cd8d8a405d1cf2aa2704b988f302a161b72ad28 on claude/evanston-record-titles-20261229, read in /tmp/reader2-senior-living-evanston by a second reader. The commit changes only senior-living-evanston/the-mather/index.html (source and _dist are byte-identical) and tools/build_records.py. three-crowns-park, trulee-evanston and westminster-place are not touched by it. I ran tools/build_records.py again in a scratch copy, and it rebuilds the committed pages byte for byte, with no change to any other record page. quotecheck.py on this clone answers "no built page at _dist/guides/senior-living-evanston/index.html" (exit 1). Run on a scratch copy of the four built record pages placed under _dist/guides/, it gives 0 quotations of four or more words on each page. Its short terms ("Nothing posted", "No Results!", "View 2567", "View 2567/POC", "a month") are the IDPH lookup's JavaScript interface labels or the guide's own negative, and none is in a changed sentence. It could not read one page, data.cms.gov/provider-data/dataset/4pq5-n9py (403). I fetched its metastore myself: "modified":"2026-11-01", which matches the unchanged text. Compared with main, The Mather's page now differs only in its title, og:title and JSON-LD name (row 1 of the table above, same scope).
- Visit-questions button: `<a class="place__go" href="https://www.thematherevanston.com/contact-us/" ...>Its own information request page</a>`. The source is https://www.thematherevanston.com/contact-us/, fetched today (HTTP 200, title "Contact Us | The Mather in Evanston"). Under "Contact Us" / "Get ready to nourish your aspirations" it reads: "For more information about The Mather, complete the form below or call (847) 492.5000." The page carries its own information request form (HubSpot adb05cbb...) next to the brochure form (c6892598...). Same scope: the link is The Mather's own information request, the place where a family sends its questions before a visit, and the label says just that. It matches main.
- JSON-LD about.url: "https://www.thematherevanston.com/contact-us/". The source is the same page, which is The Mather's own site. Same as main, so this is no new claim. Row 7 above judged the home page acceptable, and the contact page on the same domain is also The Mather's own URL. Nothing is wrong.
- Links against main: /downloads/senior-living-tour-checklist.pdf, /guides/, /guides/check-illinois-inspection-records/, /privacy.html and /sourcing/ (#disclosure) all exist in main's _dist. The external link thematherevanston.com/contact-us/ answers 200.
- Builder change (tools/build_records.py): it replaces the record page's contact only when the Evanston list's contact is a bare home page and help-places holds a different contact page. The Evanston list's citation of the home page for "Life Plan Community for those 62 and better" stays unchanged, as correction 1 asked.
Corrections verified

Reader: agent in cse_014eaiSeBykdN59KstADzh39
