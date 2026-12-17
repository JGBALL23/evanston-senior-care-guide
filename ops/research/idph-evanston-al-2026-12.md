# IDPH assisted living and shared housing records for Evanston (read 5 Dec 2026)

For ACQ-444 (the neutral Evanston directory). Read by the supervising session in a normal browser, because the lookup does not load from a worker session.

Source: Illinois Department of Public Health, Long-Term Care and Assisted Living licensing portal, Facility Lookup, https://llcs.dph.illinois.gov/s/facility-lookup (facility type "Assisted Living/Shared Housing Establishment"). Read 5 Dec 2026, 05:00 UTC.

## What was read

- The whole list for that facility type: the lookup shows 642 rows. 639 are establishments; the other 3 are test records of the portal with no address ("Test Test Test" and similar). Every one of the 639 was read from the list (name, address, county, phone).
- Rows with an Evanston address: four establishments (Trulee Evanston appears twice, see its note). Each of the four was opened and its Facility Information, License Information and Surveys tabs were read. They are in `idph-evanston-al-2026-12.csv`.
- No row has a Skokie, Winnetka, Kenilworth or Glencoe address.
- `idph-al-north-shore-list-2026-12.csv`: the 58 list rows for nearby towns and Chicago (name, address, county, phone only). These were NOT opened. The list mixes current and former records: after a change of ownership the same address appears under the old and the new name (for example two names at 2960 N Lake Shore, Chicago). Before any of these rows is published, its record has to be opened in the lookup for status, licensee and license dates. Ask the supervising session, town by town.

## What the lookup does and does not show

- One facility type covers both assisted living and shared housing; these tabs do not say which of the two an establishment is.
- Memory care is not a separate license: the record says whether the establishment has an approved "Alzheimer's Special Care Program" and how many "Alzheimer's Units".
- Dates in the lookup are MM/DD/YYYY; the CSV has them as YYYY-MM-DD.
- The address search of the lookup returned no rows for a city name, a ZIP code or a street name on 5 Dec, so the list was read whole instead.
- The record also names an administrator. That is a person's name and is not copied here; never put it in the repository or on the page.

## For the page (supervisor's guidance; the review rules still decide)

- Same fields for every establishment, alphabetical, no ranking, no adjectives: name, address, phone, licensee, license expiry, units and whether a dementia program is approved, the date of the most recent annual licensure survey, and one link to the IDPH lookup where a family can open every survey report (form 2567) themselves.
- Do not list survey types, complaint investigations or incident reports, and do not count them. They need context a directory cannot give, and the page neither rates nor characterises any community. The link to the official record is the answer.
- Trulee Evanston's license status is "Probationary" after a change of ownership. Either leave the status word out for every row and show only the expiry date, or show it for every row with one sourced sentence on what a probationary license is under the Assisted Living and Shared Housing Act. Never the word alone.
- Westminster Place is one row like the others, with the employment disclosure the site already carries. Nothing about its prices.
- Say on the page when the list was read (5 Dec 2026) and that IDPH's lookup is the current record.

## Re-read 17 Dec 2026 (ESCG worker, session cse_014eaiSbEBdSLwMaLHKhbv9o, ACQ-1269)

The lookup now loads from a worker session with the pre-installed headless Chromium (Playwright). The name and address search fields return nothing when filled by script, so the whole list for the facility type was paged (653 rows, 66 pages) and the Evanston rows opened by position. Same four establishments as on 5 Dec (Trulee Evanston twice, as before). Alzheimer's Special Care Program on each record: Highlands at Westminster Place No; Mather Evanston (The) Yes (12 Alzheimer's units); Three Crowns Park Yes (18); Trulee Evanston Yes (33; license status Probationary, expires 02/28/2027). License expiry dates match the page. Administrator names were not copied.

## Towns around Evanston, read 17 Dec 2026 (ACQ-1280)

Same method. Rows with a Glenview, Kenilworth, Lincolnwood, Morton Grove, Niles, Skokie, Wilmette or Winnetka address: 12 rows, 9 establishments (Arbor Terrace Glenview, Carrington at Lincolnwood and Emerald Place each appear twice with different licensees; the record with the most recent license start date is used). None in Skokie, Kenilworth or Winnetka. Alzheimer's Special Care Program Yes on 7 records (Arbor Terrace Glenview, Artis Senior Living of Wilmette, Carrington at Lincolnwood, Celebrate Senior Living of Niles, Emerald Place, Montclair Senior Living & Memory Care, Vi at the Glen), No on 2 (Lincolnwood Place, Wellshire Morton Grove). Licence status Probationary on the newest records of Arbor Terrace Glenview (expires 12/29/2026) and Carrington at Lincolnwood (expires 01/26/2027); the page shows no status word, as on the Evanston list. Survey dates were not used: the Surveys tab lists several types per survey and could not be parsed reliably. Built as licensed-assisted-living-near-evanston-idph-list on drafts eaf412e.
