# Release check: pull request #580 (Evanston list and record pages)

Head checked: 661b1314e24b8a2e3bf9d547f2b6b26c0fdab901 (branch claude/evanston-directory-20261228), still the head at 12:30Z.
Checked on 28 December 2026, 12:12Z to 12:30Z, by session cse_014eaiSdMR1d39zc8BJDZtYD. This session built none of these pages. Every source below was read by this session, not through the builder's scripts.

## Sources and when they were read (28 Dec 2026, UTC)

- IDPH Facility Lookup (llcs.dph.illinois.gov), in a browser: the four assisted living entries, the earlier Trulee entry, and the long term care entries of all eight nursing homes, 12:16Z to 12:22Z. The Cook County list of Assisted Living/Shared Housing Establishments (111 results, 103 distinct name and address pairs), 12:29Z.
- CMS Provider Data Catalog 4pq5-n9py (processing date 2026-11-01), by its API, by CCN and by city EVANSTON, IL, 12:14Z and 12:27Z.
- HUD Multifamily Properties - Assisted (HUD's ArcGIS service), city Evanston, 12:28Z.
- The communities' own sites and the HACC page, 12:24Z to 12:29Z.
- ftp.ilga.gov: 77 Ill. Adm. Code 295.800, 295.1050, 295.1070, 295.2050; 210 ILCS 9/32; 210 ILCS 45/1-124, 12:25Z to 12:27Z. CMS QSO-20-01-NH (PDF and its page-1 icon image), 12:27Z.

## (1) Every field

| Page / card | Source | Result |
|---|---|---|
| /senior-living-evanston/the-mather/ | IDPH AL entry: Active 22 Jul 2026 to 21 Jul 2027; holder The Mather Evanston; 10 permanent, 12 Alzheimer's; program Yes; visits 28 Jul 2026 (annual, 2567), 19 Apr 2026 (FRI, 2567), 25 Jul 2025 (FRI + annual, none), 7 May 2025 (FRI, none). IDPH LTC entry: 37 skilled, others 0, program blank. CMS 146145: 5 stars, 37 beds, Medicare only, last standard survey 2025-03-20 | agrees |
| /senior-living-evanston/three-crowns-park/ | IDPH AL: Active 11 Mar 2026 to 10 Mar 2027; holder Three Crowns Park; 18 Alzheimer's; program Yes; visits 7 Apr 2026 (annual, 2567 and 2567/POC), 26 Jan 2026 (complaint, none), 5 Nov 2025 (complaint, 2567), 5 Jun 2025 (annual, none). IDPH LTC: 48 skilled, 39 sheltered, 0 intermediate, program blank. CMS 146199: 2 stars, 34 beds, Medicare only, 2026-06-11 | agrees |
| /senior-living-evanston/trulee-evanston/ | IDPH AL (Active entry): Probationary 1 Nov 2026 to 28 Feb 2027; holder Evanston Opco 1 LLC; 0 / 127 floating / 33 Alzheimer's / 0; program Yes; all eleven visits since 1 Jan 2025 with their reasons and documents. Second entry of the same name: Inactive - CHOW, earlier holder | agrees, including "Two entries carry this name" |
| /senior-living-evanston/westminster-place/ | IDPH AL (Highlands at Westminster Place, 3131 Simpson Street): Active 10 Apr 2026 to 9 Apr 2027; holder Presbyterian Homes; 85 permanent, others blank; program No; visits 31 Jul 2026 (FRI, 2567), 5 Sep 2025 (complaint, 2567), 5 Jun 2025 (annual, 2567), 9 May 2025 (FRI, 2567). IDPH LTC: 105 skilled, 99 intermediate, 51 sheltered, program Yes. CMS 145026: 5 stars, 105 beds, 2025-08-15 | agrees, including the notes on memory care and on no yearly inspection after 5 June 2025 |
| Assisted living cards (4) | same records | agrees; the State's Cook County list has exactly these four at an Evanston address |
| Memory care cards (4) and the ALIYA line | IDPH AL program fields; IDPH LTC program fields (Yes only at Westminster Place; Alpine No; the others blank); ALIYA's own site names memory care | agrees |
| Nursing home cards (8) | CMS by CCN and by city (exactly 8 in Evanston, IL); IDPH LTC beds by kind (Alden 99, ALIYA 57, Alpine 124, Dobson 97, Mather 37, Pearl 154 skilled; Three Crowns and Westminster as above) | agrees; Alpine's address note agrees (CMS prints 500 ASBURY STREET) |
| Affordable cards (4) | HUD: Ebenezer Primm Towers wholly elderly, Section 8, 101 of 107, 847-864-0052; Jacob Blake Manor Section 202, wholly elderly, 75 of 76, 847-570-4850; Evanston Senior Redevelopment partially elderly/handicapped, 199 of 201. HACC: 62 and over, PBV program, "No Available Units" still shown today | agrees |
| Independent living cards (7) | own sites: The Mather "Life Plan Community for those 62 and better"; Ten Twenty Grove "A 62+ Adult Community", independent living; Avidor 55 and over rentals; The Merion independent living; Three Crowns Park "Residential Living"; Westminster Place independent living | agrees (see wording notes) |
| Every contact link (12 own sites + HACC) | opened today | each opens and is that place's own page (Trulee's behind a bot check, opened in a browser) |
| Sentences of law on the record pages | 295.800 (120 days, change of ownership, review in the last 30 days), 295.1050 (three types), 295.1070 (annual unannounced visit), 295.2050 (serious incident within 24 hours), 210 ILCS 9/32 (floating license), 210 ILCS 45/1-124 (sheltered care), QSO-20-01-NH (abuse icon; the icon is a white hand on red) | each agrees with the source in scope |

## (2) The same for every place

Alphabetical inside every kind with a leading "The" not counted (checked for all five kinds). The same fields, links and sentences on every card of a kind and on every record page; the memory care and late-inspection notes stand only where the record has that field; one wording about inspections everywhere; no ranking or recommending word found.

## (3) The disclosure

The short sentence stands once on exactly the ten pages check-guides.js lists (home, privacy, /assisted-living-evanston/, the IDPH-list and independent living guides, /senior-living-evanston/ and its four record pages), each with the link to /sourcing/#disclosure, and on no other page. Every sentence of /sourcing/#disclosure checked is true as far as a public source can show (both Westminster Place and Ten Twenty Grove are on presbyterianliving.org). No footer names a community.

## (4) The count

In a browser on the built pages: the first click on an own-site link sends one GET to /t/community-click.txt?s=<arrival note> with an origin-only referrer; a second own-site click on the same page sends nothing; a Care Compare link sends nothing. The privacy notice says exactly this ("one total for all communities, which does not say which one").

## (5) The suites, at this head

check-guides.js 12695 of 12695; test.js 863 of 863; all 15 tools/test_*.py, all 9 tools/test_*.mjs and tools/simple_first_check.mjs exit 0.

## Wording notes (written down, not changed)

- Avidor Evanston: the card says "No care services." under "Each line below is what the community says about itself". Avidor's site lists no care service, but it does not print those words.
- Evanston Senior Redevelopment: "a preference for people 62 and over and for people with disabilities". HUD's record says "Partially elderly handicapped"; the word "preference" is not in it.
- Medicare's data marks the abuse icon for one Evanston nursing home (Three Crowns Park, 146199) and for none of the other seven. The pages, by one rule for all eight, tell the reader to look for the icon and state it for none. A question for the owner, not a difference from a source.
- app.js in this pull request also rewords the disclosure inside the tour form and the result card (to the one short sentence). Noted because it touches how Westminster Place is presented beside the form; it matches the disclosure rule the checks hold.

No field differed from its source, so no commit was made to the branch of #580.

Reader: session cse_014eaiSdMR1d39zc8BJDZtYD

VERDICT: PASS at 661b1314e24b8a2e3bf9d547f2b6b26c0fdab901
