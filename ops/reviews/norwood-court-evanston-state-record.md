# Review: norwood-court-evanston-state-record

Independent reader. Branch claude/line-d-community-trulee at commit aceb11a, read in /tmp/reader-norwood-court-evanston-state-record. No repository file changed, nothing committed or pushed, no one contacted. Read 19 Dec 2026.

## Checker output (python3 /tmp/loop/ops/quotecheck.py, read in full)

```
norwood-court-evanston-state-record: 1 quotations, 1 found, 0 NEAR MATCH, 0 NOT FOUND; 3 short terms (2 not found); 6 cited pages, 0 unreadable
2. [FOUND] "A probationary license shall be valid for 120 days unless sooner suspended or revoked." (210 ILCS 9/40)
3. [NOT FOUND, short term] "Inactive - CHOW"
4. [NOT FOUND, short term] "Annual Licensure Only"
```

The checker counts the IDPH Facility Lookup as "readable", but a plain fetch returns only a Salesforce shell ("Licensing and Permitting ... CSS Error"). So both short terms were NOT FOUND because the page could not really be read.

## Sources read by this reader

- IDPH Facility Lookup (https://llcs.dph.illinois.gov/s/facility-lookup): this reader loaded it in headless Chromium (Playwright), today 19 Dec 2026. Typing "Trulee" in the Facility Name box offers two "TRULEE EVANSTON" entries. I opened both and read every tab of each (Facility Information, Ownership Information, Surveys, License Information).
  - Record A: Facility Status "Active"; Assisted Living/Shared Housing Establishment; 1815 Norwood Court, Evanston, Illinois 60201; Facility ID 6025886; units: Permanent 0, Floating 127, Alzheimer's 33, Independent 0; Alzheimer's Special Care Program "Yes", shown under "Approved Services". License tab: licensee "Evanston Opco 1 LLC", Effective 11/01/2026, Expiration 02/28/2027, Status "Probationary". The record also names an administrator.
  - Record B: Facility Status "Inactive - CHOW"; same type, address and Facility ID 6025886; Licensee ID 5108037. License tab: licensee "TRULEE EVANSTON", rows 02/25/2026–02/24/2027, 02/25/2025–02/25/2026 and 02/25/2024–02/25/2025, all Status "Active". No earlier license row is shown.
  - Surveys tab: identical on both records. The surveys whose type reads "Annual Lic. Only = Annual Licensure Only Survey" have exit dates 02/04/2026 (also typed 7D FRI and 30D FRI), 04/02/2025, 05/02/2024 and 04/20/2023. The other types are "Facility Reported Incident" and "Complaint Original Investigation". The links are labelled "View 2567" and, once, "View 2567/POC".
  - The Facility Type list offers only: Assisted Living/Shared Housing Establishment; Specialized Mental Health Rehabilitation Facility; Long Term Care Facility.
- 210 ILCS 9/40 (ftp.ilga.gov), HTTP 200.
- 210 ILCS 9/110, 77 Ill. Adm. Code 295.1020 and 210 ILCS 4/15. A direct fetch of the cited www.ilga.gov URLs gave HTTP 403, so I read the ftp.ilga.gov copies the checker fetched (in /tmp/quotecheck-cache).
- IDPH, Assisted Living (dph.illinois.gov), HTTP 200.
- origin/main, for links.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | Quotation: "A probationary license shall be valid for 120 days unless sooner suspended or revoked." | Illinois AL/shared housing establishments, probationary licence | 210 ILCS 9/40 "Probationary licenses" (Assisted Living and Shared Housing Act) | FOUND, word for word. Same |
| 2 | Short term "Inactive - CHOW" (status of the earlier record) | This establishment's earlier lookup record | Lookup record B, Facility Status: "Inactive - CHOW" | Found by this reader on the cited page. Same |
| 3 | Short term "Annual Licensure Only" (survey type) | Surveys tab of this record | Lookup Surveys tab: "Annual Lic. Only = Annual Licensure Only Survey" | Found as a substring of the source's type label. Same |
| 4 | The Department issues a probationary licence when the applicant has not been licensed under the Act before, or the establishment is not yet in operation, and it meets the requirements | Illinois, ALSHA | 9/40: "If the applicant has not been previously licensed under this Act or if the establishment is not in operation ... and if the Department determines that the applicant meets the licensure requirements ... shall issue a probationary license." | Same |
| 5 | In the last 30 days the Department reviews and, if the requirements are met, issues a licence | Illinois, ALSHA | 9/40: "Within 30 days prior to the termination of a probationary license, the Department shall fully and completely review the establishment and, if the establishment meets the applicable requirements for licensure, shall issue a license" (with a public-health-emergency exception that does not apply today) | Same |
| 6 | One renewal of up to 120 days is possible where it has made substantial progress | Illinois, ALSHA | 9/40: "does not meet the requirements for licensure but has made substantial progress ... may be renewed once for a period not to exceed 120 days" | Same |
| 7 | Name, address, facility type, facility status Active | Record A, read 19 Dec 2026 | Lookup record A | Same; confirmed today |
| 8 | Licensee Evanston Opco 1 LLC; licence status Probationary; current licence 1 Nov 2026 to 28 Feb 2027 | Record A | Record A, License Information tab | Same; confirmed. 120 days counting both ends, which fits 9/40 |
| 9 | Units: 0 permanent; 127 floating; 33 Alzheimer's; 0 independent. Alzheimer's Special Care Program: Yes | Record A | Record A, Facility Information tab | Same; confirmed |
| 10 | The lookup lists the establishment twice under the same name and address; the earlier record has licensee Trulee Evanston and status "Inactive - CHOW", "as can happen after a change of ownership"; both records list the same surveys | Both records | Records A and B (same Facility ID); the two Surveys tabs are identical | Same; confirmed. The page hedges the reading of "CHOW" ("as can happen"), and it is consistent with the change of licensee on the record |
| 11 | Annual licensure surveys, newest first: 4 Feb 2026, 2 Apr 2025, 2 May 2024, 20 Apr 2023 | Surveys tab, type includes Annual Licensure Only | Surveys tab (both records) | Same; confirmed. No later survey has that type |
| 12 | "All four were made before the current licensee's license began on November 1, 2026, so they record the establishment under its previous licensee." | Says all four surveys belong to the previous licensee (Trulee Evanston) | Record B, License Information: that licensee's licence rows start 02/25/2024. No row covers 20 Apr 2023 | **SCOPE DEFECT (year).** The first half holds. "Under its previous licensee" is supported for the 2024, 2025 and 2026 surveys, but not for 20 Apr 2023: the record does not show who held the licence then. Corrected sentence: "All four were made before the current licensee's license began on November 1, 2026, so none of them surveyed the establishment under its current licensee." |
| 13 | The tab also lists investigations of incidents the establishment reported and of complaints | Surveys tab | Types "Facility Reported Incident" and "Complaint Original Investigation" | Same |
| 14 | "for some surveys it offers the statement of deficiencies (form 2567) to view" | Surveys tab | The record labels the links only "View 2567" / "View 2567/POC". No cited page says what form 2567 is, and main's inspection-records guide does not either | **Correction (unsupported description).** Corrected: "for some surveys it offers a report to view (the record's link reads &ldquo;View 2567&rdquo;)". Or keep "statement of deficiencies" and cite an official source that names form 2567 |
| 15 | The page does not list, count or summarise the other surveys; open the record yourself | Instruction to the family | Lookup is public; the Surveys tab has the links | Same |
| 16 | "The law calls for an unannounced state visit to each assisted living establishment every year." | Illinois AL establishments | 210 ILCS 9/110(a): "The Department shall conduct an annual unannounced on-site visit at each assisted living and shared housing establishment" (emergency exception not in force) | Same |
| 17 | Illinois rules require the establishment to make its most recent survey results and any statement of correction in effect available for review; "The rule is written for residents, so a community may not have to show a family before move-in; ask anyway" | Illinois AL; residents; prospective families told that the rule may not cover them | 77 IAC 295.1020, "Information to Be Made Available to the Resident by the Licensee", (d): "The establishment shall make available for review the results of the most recent Department survey and any statement of correction currently in effect." | Same. The page limits the rule to its resident heading, as the scope rule requires |
| 18 | Record does not show prices, vacancies, night staffing, care planning or opinions | Record A | Lookup tabs read in full | Same |
| 19 | "Memory care is not a separate license: the record says only whether there is an approved Alzheimer's Special Care Program and how many units it lists" | Illinois licensing lookup | Lookup: the only facility types are AL/Shared Housing, SMHRF and LTC. The program appears under "Approved Services"; the unit count is under "Number of Alzheimer's Units" | Same |
| 20 | Question: may we see the written disclosure of your dementia program, including staffing, activities and costs | Family of a prospective resident, memory care | 210 ILCS 4/15, "Disclosure requirements": a facility offering care "through an Alzheimer's special care unit or center shall disclose ... to a potential or actual client of the facility or such a client's representative the following information in writing", including (5) staffing ratios, (7) activities and (9) costs | Same. Record A shows a program, so the statute's condition is met |
| 21 | Answer box: Trulee Evanston is an AL/Shared Housing Establishment licensed by IDPH; read 19 Dec 2026; the lookup is the current record; no rank or rating | Record A | Record A; IDPH AL page ("The Division of Assisted Living is responsible for all state licensure and survey processes for Assisted Living and Shared Housing establishments") | Same |
| 22 | desc: "a probationary license after a change of licensee" | Record A/B | Licensee changed from TRULEE EVANSTON (record B) to Evanston Opco 1 LLC (record A, Probationary) | Same |
| 23 | Links: /guides/check-illinois-inspection-records/, /guides/licensed-assisted-living-evanston-idph-list/ ("all four Evanston establishments"), /guides/illinois-memory-care-assisted-living/, /#tour ("twelve questions"), /#about, /#assessment, /#cost, /#levels, /#paying-nav, /privacy.html, /sourcing/ | Internal | origin/main: all exist. The list page says four establishments; main's home page has the heading "Twelve questions to ask on a tour" | Same. All links resolve on main |
| 24 | Disclosure: author works at Westminster Place; no referral fees | Site | Site footer and other pages | Same |

## Required corrections

1. **Scope defect (year), "Annual licensure surveys on the record", third paragraph.**
   - Now: "All four were made before the current licensee's license began on November 1, 2026, so they record the establishment under its previous licensee."
   - Source: IDPH Facility Lookup, record "Inactive - CHOW", License Information tab. Licensee TRULEE EVANSTON, rows "Effective Date 02/25/2024 Expiration Date 02/25/2025", 02/25/2025–02/25/2026 and 02/25/2026–02/24/2027. No row covers the 04/20/2023 survey.
   - Replace with: "All four were made before the current licensee's license began on November 1, 2026, so none of them surveyed the establishment under its current licensee."
2. **Unsupported description, "Where IDPH publishes findings", first paragraph.**
   - Now: "for some surveys it offers the statement of deficiencies (form 2567) to view".
   - Source: IDPH Facility Lookup, Surveys tab. The links read only "View 2567" (and once "View 2567/POC"). None of the six cited pages names form 2567.
   - Replace with: "for some surveys it offers a report to view (the record's link reads &ldquo;View 2567&rdquo;)". Alternatively, keep the wording and cite an official page that says what form 2567 is.

## Recommended additions

1. **Where to complain.**
   - The page tells a family how to read the record, but not where to report a concern.
   - Sources: the IDPH Assisted Living page, "Forms": "Complaint Form (PDF) | Complaint Form (Online)". The Active lookup record also shows a "File Complaint" button.
   - Scope: Illinois AL and shared housing establishments, anyone filing.
   - Add one sentence: "To report a concern about an Illinois assisted living establishment, IDPH takes complaints online or on its complaint form," with that link.
2. **The dementia disclosure is a legal right.**
   - The question list says "may we see the written disclosure". The source makes it mandatory for this reader.
   - Source: 210 ILCS 4/15: a facility with an Alzheimer's special care unit "shall disclose ... to a potential or actual client of the facility or such a client's representative the following information in writing".
   - Scope: Illinois facilities offering an Alzheimer's special care unit or center (record A: program Yes); potential clients and their representatives, so it covers a family before move-in.
   - Add: "Illinois law requires a community with an Alzheimer's special care program to give a prospective resident or their representative this information in writing."

Quotations checked: 3. Claims scope-checked: 24. Scope defects: 1. Corrections required: 2.
Verdict: publish-ready after corrections

Reader: agent in cse_014eaiSdUMUTKoYwk78kDmwj
Corrections applied: claude/line-d-community-trulee c5bdaac (corrections 1 and 2; recommended additions not applied), 2026-12-19, cse_014eaiSdUMUTKoYwk78kDmwj

## Reader check 2026-12-19

Independent reader. Branch claude/line-d-community-trulee at c5bdaac, cloned to /tmp/reader-norwood-v; no file changed, nothing committed, pushed or sent. Ran quotecheck.py --slug norwood-court-evanston-state-record and read its whole output: the 1 quotation (210 ILCS 9/40) is FOUND; the short terms "Inactive - CHOW", "Annual Licensure Only" and "View 2567" are NOT FOUND, because the checker cannot render the IDPH Facility Lookup (a Salesforce page). This reader loaded the lookup in headless Chrome today, opened both "TRULEE EVANSTON" records and read all four tabs of each. All three terms are on the page. The commit changes only these two sentences, in build-guides.py and in _dist, and no links.

- "All four were made before the current licensee's license began on November 1, 2026, so none of them surveyed the establishment under its current licensee." Source: IDPH Facility Lookup, Active record, License Information tab: "Evanston Opco 1 LLC ... Effective Date 11/01/2026 Expiration Date 02/28/2027 Status Probationary" (its only licence row). Surveys tab, rows "Annual Lic. Only = Annual Licensure Only Survey": exit dates 02/04/2026, 04/02/2025, 05/02/2024 and 04/20/2023, all before 11/01/2026. The sentence no longer names who held the licence in April 2023, which the record does not show (the "Inactive - CHOW" record's TRULEE EVANSTON licence rows begin 02/25/2024). Same scope.
- "...and for some surveys it offers a document to view, labelled "View 2567"." Source: the same lookup, Surveys tab (identical on both records). Some survey rows carry a link labelled "View 2567" (the 04/02/2025 row also has "View 2567/POC"), and others have no link. The sentence no longer says what form 2567 is, which no cited page states, and quotes the label exactly. Same scope.

Corrections verified

Corrections verified: 2026-12-19, agent in cse_014eaiSdUMUTKoYwk78kDmwj (Reader check above)
