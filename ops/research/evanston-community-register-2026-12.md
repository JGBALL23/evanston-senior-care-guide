# Evanston community register (read 20 Dec 2026)

ACQ-1433, ESCG worker session cse_014eaiSf9tmJk8nQexXjtXhy. Research and data only: no page, no pull request, no contact with any community. The same rows, with a source and read date on every fact, are in `evanston-community-register.json` beside this file. Administrator and other personal names are not copied.

## Sources read
- Nursing homes: CMS Provider Information, dataset 4pq5-n9py (processing date 2026-11-01), read 20 Dec 2026 through its API: 8 Evanston, IL rows.
- Licensed assisted living: IDPH Facility Lookup, read 19 Dec 2026 for #432 (ops/research/idph-evanston-al-2026-12.md): 4 establishments. Not re-read on 20 Dec.
- Life care: IDPH's Life Care Facilities Program page (read 20 Dec; it says about 90 hold permits statewide) links a permit-holder list, labelled 'Permit Holder Application (External Use)': https://dph.illinois.gov/content/dam/soi/en/web/idph/files/publications/external-use-permit-holder-information-21419.pdf. The document prints no date; its file properties say modified 8 Oct 2021, and its newest permit is dated 5 Sep 2018. Evanston entries: Three Crowns Park, Mather Place of Wilmette (1603 Orrington), Westminster Place and Two Arbor Lane (3200 Grant), The Mather, The Merion (1611 Chicago). Current permit status is confirmed only by IDPH's Life Care Program. Corrected 20 Dec (ACQ-1438): this line said no list is published and named only the July 2012 update.
- Supportive Living: HFS Cook County operational list (read 20 Dec): no Evanston facility.
- Independent living and 55+ rentals: each operator's own site, read 20 Dec (no state record exists).
- Affordable senior apartments: HUD Multifamily Assisted layer (records updated 2026-10-06), the Housing Authority of Cook County's property page, read 20 Dec. The City of Evanston publishes no building list (311 article 953 refers seniors to its ombudsman).
- Not checked: licensed long-term care that is not Medicare-certified (e.g. sheltered care).

## Count by kind (a community can count under several)
- Nursing homes (CMS): 8. Alden Estates, Aliya, Alpine Care, Dobson Plaza, The Pearl, The Mather, Three Crowns Park, Westminster Place.
- Licensed assisted living (IDPH): 4. Highlands at Westminster Place, The Mather, Three Crowns Park, Trulee Evanston.
- Independent living or 55+ (own sites): 7. The Mather, The Merion, Ten Twenty Grove, Three Crowns Park, Trulee Evanston, Westminster Place, Avidor Evanston.
- Affordable senior apartments (HUD, HACC): 4. Ebenezer Primm Towers (1001 Emerson), Jacob Blake Manor (1615 Emerson, Section 202), Evanston Senior Redevelopment (1900 Sherman; also 2300 Noyes Ct; 62+ and disability preference, not senior-only), Ann Rainey Apartments (1011 Howard, 62+).
- Supportive Living: 0.
- Distinct communities: 16 (12 market-rate or care communities + 4 affordable buildings). Unverified, not counted: King Home (1555 Oak Ave, July 2012 life care roster only; not on IDPH's current permit-holder list) and a senior building at 1015 Howard (search snippets only).
- Operated by Presbyterian Homes, the owner's employer: Westminster Place (IDPH licensee of its assisted living) and Ten Twenty Grove (listed among Presbyterian Living's locations on the same site; the July 2012 roster named The Presbyterian Homes as its permit holder; it is not on IDPH's current permit-holder list).

## Pull request #439 (/evanston-visits/) against the register
| # | #439 entry | Register | Result |
|---|---|---|---|
| 1 | Alden Estates, 2520 Gross Point Road, skilled nursing | CMS same | same |
| 2 | ALIYA, 1300 Oak Avenue, skilled nursing | CMS same; its own contact page also names "behavioral services (including memory care)" | same (kinds: its site says more) |
| 3 | Alpine Care, 500 Asbury Avenue | CMS: 500 ASBURY STREET; its own contact page: 500 Asbury Ave | differs: address (CMS Street vs #439 and own site Avenue) |
| 4 | Avidor, 1727 Oak Avenue, 55+ apartments | own site same (55 and better, Greystar) | same |
| 5 | Dobson Plaza, 120 Dodge Avenue | CMS same | same |
| 6 | The Mather, 425 Davis Street, IL/AL/MC/SN | CMS, IDPH (Alzheimer's program Yes), own site | same |
| 7 | The Merion, 1611 Chicago Avenue, IL | own site same | same |
| 8 | The Pearl, 820 Foster Street | CMS same | same |
| 9 | Ten Twenty Grove, 1020 Grove Street, IL | own site same; Presbyterian Living location | differs: no word that the author's employer's organisation operates it (the page's only disclosure names Westminster Place) |
| 10 | Three Crowns Park, 2323 McDaniel Avenue, IL/AL/MC/SN | CMS "2323 MCDANIEL AVE", IDPH "2323 McDaniel" | same. Its link (path life-plan-schedule-tour) opens "Come for a Visit at Three Crowns Park", a general visit form listing all care levels: fits every reader |
| 11 | Trulee Evanston, 1815 Norwood Court, IL/AL/MC | IDPH same (license Probationary), own site same | same |
| 12 | Westminster Place, "3131 Simpson Street · Highlands", IL/AL/SN | CMS and its own site: 3200 Grant Street; IDPH gives 3131 Simpson Street for Highlands (its assisted living) | differs: address (campus is 3200 Grant; 3131 Simpson is only the assisted-living record); kinds: no memory care, which its own site lists |

Also: #439 calls its twelve "Selected communities" without a rule. Against the register it leaves out the four affordable senior buildings; its twelve otherwise match the register's market-rate and care communities. It shows no phone numbers. Its Westminster Place entry links to this guide's own form; the other eleven link to each community's own contact or tour page.

## #439's eleven outside links (opened 20 Dec 2026)
1. Alden: "Schedule a Tour | Alden Estates of Evanston, IL", tour request (rehab, nursing). 2. ALIYA: "Admissions & Contact — ALIYA of Evanston". 3. Alpine: "Contact Us - Alpine Care of Evanston", tour form. 4. Avidor: home page, "55 & Over Senior Apartment Rentals". 5. Dobson: "Contact - Dobson Plaza Rehabilitation and Healthcare". 6. Mather: "Contact Us | The Mather in Evanston". 7. Merion: "Contact Us | The Merion". 8. Pearl: "Contact - The Pearl of Evanston". 9. Ten Twenty Grove: "Contact Ten Twenty Grove | Senior Living Inquiry & Support". 10. Three Crowns: "Come for a Visit at Three Crowns Park". 11. Trulee: "Contact Trulee Evanston - Senior Living Community in Evanston & North Chicago, IL". All opened; none redirected elsewhere that the reads could see. (Page titles from fetches summarised by a smaller model, except Westminster Place and Ten Twenty Grove, read directly.)

## For the hub (ACQ-1435, waiting on the owner)
Every name and address on a later page comes from the JSON. Where records differ (Alpine's street suffix; Westminster Place's two addresses) the page shows the record's value for that kind and cites it. The affordable buildings need their own sites or HACC/HUD pages opened before a page names them.
