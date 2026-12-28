# Reader review: town-record-pages-591

Pages: the 8 town pages /senior-living-<town>/ (Deerfield, Glenview, Highland Park, Lake Bluff, Lincolnwood, Morton Grove, Northbrook, Wilmette) and the 16 record pages /senior-living-<town>/<place>/, built by tools/build_towns.py from data/town-records.json, at commit cab68a1 on claude/town-record-pages-20261228. I read them in a fresh clone at /tmp/reader-town-record-pages-591. I changed no repository file, committed nothing and contacted no one. The administrator's name is not copied here, and none of the pages carries it.

Reader: independent reader, 28 December 2026.

## How I read

- **IDPH Facility Lookup** (https://llcs.dph.illinois.gov/s/facility-lookup), read 28 Dec 2026 with headless Chromium (Playwright).
  - Facility type Assisted Living/Shared Housing Establishment, Search with no name: 657 rows. I opened each record by its position in the paged list (Next Page, then View Details at row i mod 10) and read all four tabs: Facility Information, Ownership, Surveys, License.
  - I opened 24 positions. These were the 16 current entries, the earlier holders' entries (Arbor Terrace Glenview and Arbor Terrace Highland Park, Carrington, Emerald Place, North Shore Place, Sheridan at Green Oaks, Brookdale Northbrook) and Encore at the Lodge (Northbrook, Closed).
  - I re-opened Northbrook Inn a second time.
  - Long Term Care Facility list: 3,850 rows. I opened the 19 active entries whose city is one of the eight towns, to check the sheltered care beds behind the town pages.
  - In the browser I also confirmed the lookup's interface: typing "Vi at" lists the names, and pressing Search with that part of a name answers "No Results!".
- **CMS Provider Information** (dataset 4pq5-n9py, processing date 2026-11-01) read through the data.cms.gov API. The dataset page answers 403 to curl and 200 in the browser.
- **Rule and statute pages** on ftp.ilga.gov (77 Ill. Adm. Code 295.800, 295.1050, 295.1070, 295.2050; 210 ILCS 9/32; 210 ILCS 45/1-124) and the CMS memo QSO-20-01-NH (PDF).
- **Starting prices:** each place's own price page that the record page links, read 28 Dec 2026 in the browser. The Montclair page answers 502 to the headless browser and 200 to curl, so I read it with curl.
- **quotecheck.py.**
  - `--site /tmp/reader-town-record-pages-591 --slug town-record-pages-591` prints "no built page at …/_dist/guides/town-record-pages-591/index.html" (`SUMMARY: town-record-pages-591 ?/? found`). These pages are not under /guides/.
  - I then ran it with `--all` on copies of the 24 built pages, in a scratch tree outside the repository: 0 quotations of four or more words. The only flagged items were short terms, all checked by hand below.
  - Pages it could not read, which I fetched myself:
    - montclairalmc.com/pricing/ and /contact/: 200 with curl.
    - data.cms.gov/provider-data/dataset/4pq5-n9py: 200 in the browser; values read through the API.
- **Links against main** (origin/main 34c66344): every internal href, checked against main's _dist tree plus the 24 new pages. Every outside href checked with curl, and in the browser for those that answered 403.

## Table

Results: "same" means the value or claim matches the source and is used in the source's scope. "SCOPE DEFECT" means the claim reaches beyond what the source covers.

### Quotations (all under four words; quotecheck lists them as short terms)

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q1 | "View 2567" is the State's report; "View 2567/POC" is the place's plan of correction | every record page, Surveys tab | IDPH lookup, Surveys tab: both labels appear on the records (for example Wellshire 07/22/2025, which shows both) | same, FOUND |
| Q2 | Pressing Search with part of a name answers "No Results!" | every record page, "Open a report yourself" | IDPH lookup: typed "Vi at", the list appeared; Search answered "No Results!" | same, FOUND |
| Q3 | "Nothing posted" | the guide's own label, defined on the page as "the record shows no document for that visit" | n/a (the guide's own term) | same |
| Q4 | Its page does not say "a month" (Weinberg, Modena, Lincolnwood Place, North Shore Place, Artis) | each place's linked price page | Own pages read 28 Dec 2026. None has "a month", "/month" or "per month" by a price. Artis has "a month" only in a family testimonial ("once a month" support group), not by a price | same, verified absent by a price |
| Q5 | Type-in names: "Weinberg", "Arbor Terrace G", "Emerald", "Vi at", "Arbor Terrace H", "Sunrise of H", "Modena", "Carrington", "Lincolnwood P", "Montclair", "Wellshire", "Axelson", "Inspirations", "North Shore Pl", "Northbrook Inn", "Artis" (16) | "Open a report yourself" | Each is the start of the record name in the IDPH list (positions 444, 623, 561, 477, 624, 35, 603, 640, 189, 524, 6, 227, 590, 606, 331, 105) | same, FOUND |
| Q6 | "Two entries carry this name: the current license and an earlier holder's" (Arbor Terrace Glenview, Arbor Terrace Highland Park, Carrington, Emerald Place, North Shore Place) | those 5 pages | IDPH list: two rows each (76/623, 112/624, 29/640, 431/561, 182/606). The earlier one is "Inactive - CHOW" | same |

### Record values (license, holder, name, address, units, program, last yearly inspection)

Each row was read on the current entry and compared field by field.

| # | Place (position) | Guide's values | Record, 28 Dec 2026 | Result |
|---|---|---|---|---|
| R1 | Weinberg Community (444) | Active 19 Jun 2026 to 18 Jun 2027; COUNCIL FOR JEWISH ELDERLY; 125 permanent, 40 Alzheimer's, floating and independent blank; Program Yes; last yearly 9 Jun 2026 | identical | same |
| R2 | Arbor Terrace Glenview (623) | Probationary 1 Sep 2026 to 29 Dec 2026; 4700 W Lake Ave Opco LLC; 59/0/24/0; Yes; 7 Nov 2025 | identical. Earlier entry 76 is Inactive - CHOW | same |
| R3 | Emerald Place (561) | Active 1 May 2026 to 30 Apr 2027; Glenview 1879 LLC; 0/0/66/0; Yes; 4 Jun 2025 | identical | same |
| R4 | Vi at The Glen (477) | Active 19 Nov 2026 to 18 Nov 2027; CC LAKE LLC; name "VI AT THE GLEN (Assisted Living)"; 23 permanent, 13 Alzheimer's, others blank; Yes; 1 Nov 2025 | identical | same |
| R5 | Arbor Terrace Highland Park (624) | Probationary 1 Sep 2026 to 29 Dec 2026; 1000 Central Ave Opco LLC; 64/0/22/0; Yes; 9 Jan 2025 | identical | same |
| R6 | Sunrise of Highland Park (35) | Active 20 Jul 2026 to 19 Jul 2027; SUNRISE HIGHLAND PARK SENIOR LIVING, LLC; 56 permanent, 19 Alzheimer's, others blank; Yes; 5 Mar 2026 | identical | same |
| R7 | Modena Green Oaks (603) | Active 27 Feb 2026 to 26 Feb 2027; TLREOF Chicago Operator LLC; 64/0/64/78; Yes; 29 Jul 2025 | identical (top license row). See recommended addition A2 | same |
| R8 | Carrington at Lincolnwood (640) | Probationary 29 Sep 2026 to 26 Jan 2027; TREA SRG Carrington at Lincolnwood Owner LLC; 88/0/44/251; Yes; 25 Nov 2025 | identical | same |
| R9 | Lincolnwood Place (189) | Active 30 Mar 2026 to 29 Mar 2027; GA HC REIT II LINCOLNWOOD TRS SUB,LLC; 45 permanent, 40 floating, others blank; No; 24 Feb 2026 | identical | same |
| R10 | Montclair (524) | Active 19 Aug 2026 to 18 Aug 2027; MONTCLAIR SENIOR LIVING & MEMORY CARE, LLC; 42/0/44/0; Yes; none since 1 Jan 2025 (town card: "none on the record") | identical. The Surveys tab lists no yearly inspection at all | same |
| R11 | Wellshire Morton Grove (6) | Active 25 Jun 2026 to 24 Jun 2027; WELLSHIRE MORTON GROVE; 45 permanent, others blank; No; 18 Jun 2026 | identical | same |
| R12 | Covenant / Axelson (227) | Active 30 Jul 2026 to 29 Jul 2027; COVENANT LIVING COMMUNITIES AND SERVICES; name AXELSON ASSISTED LIVING; 58 permanent, others blank; No; 7 Oct 2025 | identical | same |
| R13 | Inspirations of Northbrook (590) | Active 30 Sep 2026 to 29 Sep 2027; VOP Northbrook LLC; 44/26/0/0; No; 17 Jul 2025 | identical | same |
| R14 | North Shore Place (606) | Active 1 Feb 2026 to 31 Jan 2027; BlueStone North Shore OpCo LLC; 148/0/40/0; Yes; 27 Jan 2026 | identical | same |
| R15 | Northbrook Inn Memory Care (331) | Active 30 May 2026 to 29 May 2027; NORTHBROOK MEMORY CARE, LLC; 49 Alzheimer's, others blank; Yes; 1 May 2026 | identical | same |
| R16 | Artis Wilmette (105) | Active 7 Feb 2026 to 6 Feb 2027; ARTIS SENIOR LIVING OF WILMETTE, LLC; 64 Alzheimer's, others blank; Yes; none since 1 Jan 2025 (town card: 11 Mar 2024) | identical. The last annual on the record is 03/11/2024 | same |

### Visits since 1 January 2025

For each visit I compared the exit date, every survey type and every posted document. The total is 90 visits on 16 pages.

| # | Place | Visits on the page | Result |
|---|---|---|---|
| V1 | Weinberg | 6 | same |
| V2 | Arbor Terrace Glenview | 7 | same; includes the 2 Dec 2025 desk audit |
| V3 | Emerald Place | 11 | same; 20 Feb 2025 has no survey type |
| V4 | Vi at The Glen | 2 | same |
| V5 | Arbor Terrace Highland Park | 8 | same; both 18 Feb 2026 rows and both 9 Jan 2025 rows |
| V6 | Sunrise of Highland Park | 5 | same |
| V7 | Modena Green Oaks | 10 | same |
| V8 | Carrington | 6 | same |
| V9 | Lincolnwood Place | 9 | same |
| V10 | Montclair | 3 | same |
| V11 | Wellshire | 3 | same |
| V12 | Covenant / Axelson | 1 | same |
| V13 | Inspirations | 5 | same |
| V14 | North Shore Place | 9 | same |
| V15 | **Northbrook Inn, 1 May 2026** | page: "State report and the place's plan of correction" | **Correction C3.** The record (read twice) shows only "View 2567/POC" for survey CEIG11, exit 05/01/2026, with no "View 2567". The 2 Jul 2025 row is the same as the record |
| V16 | Artis Wilmette | 3 | same |

### Starting prices against each place's own linked page

| # | Place | Guide | Own page, 28 Dec 2026 | Result |
|---|---|---|---|---|
| P1 | Weinberg | AL from $7,875 (one bedroom); MC no price; page does not say "a month" | "One-Bedroom Starting at $7,875"; no memory care price | same |
| P2 | Arbor Terrace Glenview | AL $6,145 a month; MC $8,800 a month; early memory loss $7,040 | "Apartments starting at $6,145 / $7,040 (Bridges) / $8,800"; the page calls it "a month-to-month rental community" | same |
| P3 | Emerald Place | MC from $6,999 a month | "$6,999/month" | same |
| P4 | Vi at The Glen | AL and MC no price; IL entrance fee from $459,900 (one bedroom; 0%, 60% or 90% comes back); monthly fee not printed | Juniper 1 BR "Entrance fees starting at $459,900". "The return option you choose (0%, 60% or 90% at Vi at The Glen) determines what percentage of your entrance fee will be returned to your chosen beneficiary upon termination of your contract" | same; see A3 |
| P5 | Arbor Terrace Highland Park | AL $5,245 a month; MC $9,450 a month; early memory loss $6,130 | "Apartments starting at $5,245 / $6,130 / $9,450"; "paid as one monthly payment" | same |
| P6 | Sunrise of Highland Park | AL $4,900 a month (studio); MC $8,400 a month (shared suite; studio $10,300) | "$4,900+ Per Month", Studio; "Companion Suite $8,400+ Per Month"; "Studio $10,300+ Per Month" | same |
| P7 | Modena Green Oaks | AL $7,450 (one bedroom); MC $7,200 (shared room; studio $8,725); IL $6,100 (one bedroom) | AL Willow A 1 BR $7,450; MC Shared Bedroom $7,200 and Studio $8,725; IL Birch A 1 BR $6,100 | same |
| P8 | **Carrington** | AL $7,100 a month "(studio, care charges extra)"; MC $9,100 (shared studio; private $11,500); IL $4,875 "(studio; a one-time fee of the first month's rent)"; "One-time fee: $6,000 for assisted living and memory care" | Figures match. The page says "*Assisted Living Care Options and Rates Vary Based on Individual Needs \| Independent Living Community Service Fee: First Month's Rent \| Assisted Living & Memory Care Community Service Fee: $6,000." It does not say care is charged extra, and it does not say the fee is one-time | **Correction C6** |
| P9 | Lincolnwood Place | "rates starting at $3,800", kind not named | "Rates starting at $3,800*" under "Premium Floor Plans" | same |
| P10 | Montclair | AL $4,800 a month (studio; community fee $5,500); MC $7,700 a month (studio; community fee $5,500) | "Community Fee $5,500 … Studio $4,800 Per month"; MC "Community Fee $5,500 Studio $7,700 Per month" | same |
| P11 | Wellshire | AL no price printed | no $ figure | same |
| P12 | **Covenant / Axelson** | AL no price; "Independent living: an entrance fee and a monthly fee, no amount printed", linked as "The page with its independent living price" | The linked IL page has no "entrance", "fee" beside a price, "monthly" or any price. The AL page says "nor will you have to pay an entrance fee to enter one of the areas noted above" (Assisted Living, Skilled Nursing, Rehabilitation) | **Correction C4** |
| P13 | Inspirations | AL and IL no price | no $ figure | same |
| P14 | North Shore Place | "rates starting at $10,104", kind not named | "Rates starting at $10,104*" | same |
| P15 | Northbrook Inn | MC no price | no $ figure | same |
| P16 | Artis | MC from $10,995 (studio); page does not say "a month" | "STARTING AT Studio Suite $10,995.00" | same |

### Rules, figures and instructions

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| S1 | "Illinois calls for a visit to every assisted living place each year"; "the State makes an unannounced visit to every place each year" | IL assisted living | 77 IAC 295.1070(a), "Annual On-Site Review…": "an annual unannounced on-site visit at each assisted living and shared housing establishment" | same |
| S2 | "a place must report a serious incident within 24 hours" | IL assisted living | 295.2050(a)–(b): "serious" means harm or injury to a resident; report "within 24 hours after the occurrence" | same |
| S3 | Type 1, 2 and 3 definitions | IL assisted living | 295.1050 "Violations" | same (paraphrase faithful) |
| S4 | Floating license: the licensed units can move, and services may be given only in a licensed unit | Lincolnwood Place, Inspirations | 210 ILCS 9/32 | same |
| S5 | "Sheltered care … the law defines it as maintenance and personal care" | Lincolnwood Place, town cards | 210 ILCS 45/1-124: "'Sheltered care' means maintenance and personal care." | same; see A5 |
| S6 | Probationary license: issued after a change of ownership, 120 days, reviewed in the last 30 days, then a regular license if the place meets the rules | Arbor Terrace Glenview, Arbor Terrace Highland Park, Carrington | 295.800(a)(4), (b), (c) | same; see A1 for (d) |
| S7 | Vi and Lincolnwood Place nursing homes: rating 5 of 5; 47 and 40 certified beds; Medicare only; last standard health inspection 26 Jun 2025 and 21 Nov 2025; CCNs 146107 and 145786 | those two pages | CMS Provider Info, processing date 2026-11-01 | same |
| S8 | **"Care Compare puts a red icon with a white hand beside a nursing home cited for abuse."** | every nursing home, any abuse citation | QSO-20-01-NH, "Abuse Indicator". The icon is only for facilities (1) "cited for abuse where residents were found to be harmed (Scope/Severity of G or higher) on the most recent standard survey, or on a complaint survey within the past 12 months", or (2) cited for potential-harm abuse (D or higher) in that window and also in the previous one. The memo does not describe the icon's colour or shape | **SCOPE DEFECT, C1** |
| S9 | **Covenant: "Medicare's nursing home data of 1 November 2026 has no entry at this address."** | the community's nursing home | CMS Provider Info 2026-11-01 lists CCN 145527 BRANDEL HEALTH AND REHAB, 2155 Pfingsten Road, Northbrook: legal business name COVENANT HEALTH CARE CENTER, INC.; chain COVENANT LIVING; Medicare and Medicaid; 102 beds; overall rating 5; last standard health inspection 2026-07-02. IDPH LTC lists it as Active. An inactive "AXELSON MANOR" sits at 2195 Foxglove | **Correction C5** |
| S10 | "Nothing posted" means no document; it does not say what was found | all record pages | the IDPH Surveys tab shows no link when no document is posted | same |
| S11 | Open a report: type part of the name, choose from the list, do not press Search | all record pages | IDPH lookup behaviour, checked in the browser | same |

### Town pages

| # | Guide's claim | Guide's scope | Source's scope | Result |
|---|---|---|---|---|
| T1 | Deerfield, Glenview, Highland Park, Lake Bluff, Lincolnwood, Northbrook, Wilmette: "The N places the State licenses in <town> for assisted living or sheltered care" (1, 4, 2, 1, 2, 5, 1) | every licensed assisted living or sheltered care place in the town | IDPH AL list (657 rows; all active entries in these towns are on the pages; Encore at the Lodge is Closed; Sheridan and Brookdale are inactive). IDPH LTC list: sheltered care beds above 0 only at Belmont Village Glenview (182), Arden Courts Northbrook (56) and Lincolnwood Place (26) | same (7 rows) |
| T2 | **Morton Grove: "The 2 places the State licenses in Morton Grove for assisted living or sheltered care"**; title "Every Licensed Place" | every place licensed in Morton Grove for AL or sheltered care | IDPH LTC: BELLA TERRA MORTON GROVE, 8425 Waukegan Road, Active: Sheltered Care Capacity 2, Skilled Nursing Capacity 211, Total Licensed Beds 213. The page leaves it out | **SCOPE DEFECT, C2** |
| T3 | Belmont Village Glenview card: sheltered care, Unrestricted, 29 Dec 2024 to 28 Dec 2026, next 29 Dec 2026 to 31 Dec 2027; 182 beds; Program Yes; last yearly 3 Oct 2024 | Glenview page | IDPH LTC entry 84 | same |
| T4 | Arden Courts (Northbrook) card: Unrestricted, 1 Oct 2026 to 30 Sep 2027; 56 beds; Yes; last yearly 23 Feb 2023 | Northbrook page | IDPH LTC entry 192 (last "Annual Lic. Only", exit 02/23/2023) | same |
| T5 | AL cards: license, units, program, last yearly inspection | town pages | same values as R1–R16 | same |
| T6 | "See every licensed place that fits, in 17 towns" | /help/ | /help/ (this branch) names 10 towns with places and 7 with none | same |
| T7 | "A starting price is not the total cost. It is the lowest price a place prints, usually for its smallest apartment and often before care." | all pages | the site's own definition; consistent with P1–P16 | same |

### Links

| # | Check | Result |
|---|---|---|
| L1 | **Internal links against main (34c66344)** | **Correction C7.** /help/ and /senior-living-prices/ (on all 24 pages) are not in main's _dist and answer 404 on the live site. They come from earlier commits of this branch stack (6b8a6449, 4adea5f5, b8bdc683…). Every other internal link exists on main: /guides/, /guides/check-illinois-inspection-records/, /downloads/senior-living-tour-checklist.pdf, /sourcing/, /privacy.html and the new pages themselves |
| L2 | 41 outside links | All 200, except data.cms.gov dataset page (403 to curl, 200 in the browser) and arden-courts.org/communities/northbrook/ (403 to curl and to the headless browser). The second is the operator's own site (a script block, not a dead page); a person should open it by hand before publishing |

## Required corrections

**C1 (SCOPE DEFECT; Vi at The Glen and Lincolnwood Place, and Covenant if C5 adds a record)**

- Guide: "Care Compare puts a red icon with a white hand beside a nursing home cited for abuse. Look for it on every nursing home's record."
- Source, CMS QSO-20-01-NH, "Abuse Indicator": "we are adding an icon to highlight facilities that meet the following criteria: 1) Facilities cited for abuse where residents were found to be harmed (Scope/Severity of G or higher) on the most recent standard survey, or on a complaint survey within the past 12 months; or 2) Facilities cited for abuse where residents were found to be potentially harmed (Scope/Severity of D or higher) on the most recent standard survey or a complaint survey within the past 12 months, and on the previous (i.e., second most recent) standard survey or on a complaint survey in the prior 12 months".
- The icon's colour and shape are not in the cited source.
- Corrected sentence: "Care Compare marks with an abuse icon a nursing home cited for abuse that harmed a resident on its latest standard inspection or a complaint inspection in the past year, or cited for abuse that could have caused harm in both of the last two such periods. A home without the icon may still have a lesser abuse citation, so read its inspection results." If the red-and-white-hand description is kept, cite a Medicare.gov page that describes it.

**C2 (SCOPE DEFECT; /senior-living-morton-grove/)**

- Guide: "The 2 places the State licenses in Morton Grove for assisted living or sheltered care, in alphabetical order…". The title says "Every Licensed Place".
- Source, IDPH Facility Lookup, Long Term Care Facility, BELLA TERRA MORTON GROVE, 8425 Waukegan Road, Facility Information: "Sheltered Care Capacity 2 … Skilled Nursing Capacity 211 … Total Licensed Beds 213", status Active.
- Corrected sentence: "The 2 places the State licenses in Morton Grove for assisted living, in alphabetical order, each with the same facts from the State's record. Bella Terra Morton Grove, a nursing home at 8425 Waukegan Road, also holds a long term care license that includes 2 sheltered care beds." Alternatively, add a Bella Terra card like the Belmont and Arden cards. The builder's dek should change for every town to say what the set is, for example "licensed for assisted living, and the sheltered care places that /help/ lists", so that it stays true.

**C3 (/senior-living-northbrook/northbrook-inn-memory-care/; data/town-records.json)**

- Guide, row 1 May 2026: "State report and the place's plan of correction".
- Source, IDPH Facility Lookup, NORTHBROOK INN MEMORY CARE, Surveys tab: survey CEIG11, exit 05/01/2026, "Annual Lic. Only = Annual Licensure Only Survey", "View 2567/POC". There is no "View 2567". Read twice on 28 Dec 2026.
- Corrected row: "1 May 2026 · Yearly licensing inspection · The place's plan of correction". In the data, set posted to ["plan"].

**C4 (/senior-living-northbrook/covenant-living-of-northbrook/; data/printed-prices.json "entrance": true)**

- Guide: "Independent living: an entrance fee and a monthly fee, no amount printed", with the link "The page with its independent living price".
- Source: https://www.covlivingnorthbrook.org/independent-living-seniors-northbrook-il/ (read 28 Dec 2026) names no entrance fee, no monthly fee and no price. Its only "fee" is in "you might be surprised — it can be more affordable than you think".
- Corrected line: "Independent living: no price printed". Link text: "The page with its independent living homes". If an entrance fee is meant, cite the Covenant page that says so.

**C5 (/senior-living-northbrook/covenant-living-of-northbrook/, "The nursing home at the same community")**

- Guide: "Medicare's nursing home data of 1 November 2026 has no entry at this address."
- Source: CMS Provider Information, processing date 2026-11-01, CCN 145527, "BRANDEL HEALTH AND REHAB", 2155 PFINGSTEN ROAD, NORTHBROOK. Legal business name "COVENANT HEALTH CARE CENTER, INC.", chain "COVENANT LIVING", provider type "Medicare and Medicaid", 102 certified beds, overall rating 5, standard health inspection date 2026-07-02. IDPH LTC also lists BRANDEL HEALTH AND REHAB, Active, 102 beds. Covenant's own site offers "Skilled Nursing" at the community and names no other nursing home.
- Corrected text: "Medicare lists Covenant Living's Northbrook nursing home under another address: Brandel Health and Rehab, 2155 Pfingsten Road. Medicare's overall rating: 5 of 5. 102 certified beds, Medicare and Medicaid. Last standard health inspection: 2 July 2026." Add a link to https://www.medicare.gov/care-compare/details/nursing-home/145527, followed by the C1 sentence. Before publishing, a person confirms with Covenant that Brandel is its on-site nursing home.

**C6 (/senior-living-lincolnwood/carrington-at-lincolnwood/; data/printed-prices.json notes)**

- Guide:
  - "Assisted living: from $7,100 a month (studio, care charges extra)"
  - "Independent living: from $4,875 a month (studio; a one-time fee of the first month's rent)"
  - "One-time fee: $6,000 for assisted living and memory care"
- Source (floor-plans-and-pricing, read 28 Dec 2026): "*Assisted Living Care Options and Rates Vary Based on Individual Needs | Independent Living Community Service Fee: First Month's Rent | Assisted Living & Memory Care Community Service Fee: $6,000."
- Corrected lines:
  - "Assisted living: from $7,100 a month (studio; its page adds that care options and rates vary with each person's needs)"
  - "Independent living: from $4,875 a month (studio; a community service fee of the first month's rent)"
  - "Community service fee: $6,000 for assisted living and memory care"

**C7 (all 24 pages; links against main)**

- /help/ and /senior-living-prices/ are not on main (origin/main 34c66344 _dist has neither) and answer 404 on the live site.
- These pages may publish only together with, or after, the pages that add /help/ and /senior-living-prices/. If they publish alone, remove those links.

## Recommended additions (not defects; apply as Improve and verify in a later session)

**A1 (Arbor Terrace Glenview, Arbor Terrace Highland Park, Carrington)**

- 77 IAC 295.800(d), "Probationary License": "If the Department finds that the establishment does not meet the requirements for licensure but has made substantial progress toward meeting those requirements, the license may be renewed once for a second probationary license for a period not to exceed 120 days from the expiration date of the initial probationary license."
- Scope: any probationary license in Illinois assisted living.
- Both Arbor Terrace licenses end 29 December 2026, so a family reading in the next weeks should know that the next license may be a regular one or a second probationary one. Suggest: "If the State finds the place does not yet meet the rules but has made substantial progress, it may issue one more probationary license of up to 120 days. Check which kind follows this one."

**A2 (Modena Green Oaks, Inspirations of Northbrook, Emerald Place, North Shore Place)**

- The same rule as the Arbor and Carrington pages, applied to every place: the record shows a new holder and probationary licenses, but these pages do not say so.
- IDPH License tab:
  - Modena: Probationary 02/27/2026 to 06/26/2026, then Probationary 06/26/2026 to 10/23/2026. The earlier entry is SHERIDAN AT GREEN OAKS, Inactive.
  - Inspirations: Probationary 10/01/2025 to 03/28/2026, then 03/28/2026 to 07/25/2026. The earlier entry is BROOKDALE NORTHBROOK, Inactive - CHOW.
  - Emerald Place: Probationary 05/01/2025 to 08/29/2025. The earlier entry is Inactive - CHOW, licensee ANTHEM GLENVIEW MANAGEMENT LLC.
  - North Shore Place: Probationary 02/01/2026 to 05/31/2026. The earlier entry is Inactive - CHOW, licensee BMSH I NORTHBROOK IL LLC.
- Suggest the Carrington sentence on each page: "The visits below that ended before <date> were made under the earlier holder." For Modena and Inspirations, also say that the State issued a second probationary license (295.800(d)).

**A3 (Vi at The Glen)**

- Own page, "How Our Pricing Works": "plus the cost of assisted living, memory support and skilled nursing rolled into your contract", and "Those fees will not increase if you need to transition into our supportive or skilled care environments".
- Scope: residents who move in under Vi's entrance-fee contract.
- "Assisted living: no price printed" is right for someone moving straight into assisted living. Add, in the same line, that for an entrance-fee resident the page says assisted living and memory support are included in the contract.

**A4 (Montclair record page)**

- "The record lists no yearly inspection since 1 January 2025, so ask when the last one was."
- The record's Surveys tab lists no yearly inspection at all, and the town card already says "none on the record". Suggest: "The record lists no yearly inspection at all, so ask when the last one was."

**A5 (Lincolnwood Place)**

- IDPH LTC entry LINCOLNWOOD PLACE, 7000 N McCormick Boulevard: "Sheltered Care Capacity 26", Total Licensed Beds 66, Unrestricted to 31 Jan 2027, next license 1 Feb 2027 to 31 Jan 2028.
- Scope: this campus's long term care license.
- The page says sheltered care is "another kind of State license" without saying this place holds one. Suggest: "Its long term care license covers 26 sheltered care beds and 40 nursing beds."

Quotations checked: 21. Claims scope-checked: 73. Scope defects: 2. Corrections required: 7.

Verdict: publish-ready after corrections: the record values on all 16 pages and all 90 visits since 1 January 2025 match the State's lookup except one posted document (C3). Two scope defects (C1 abuse icon, C2 Morton Grove completeness), two unsupported price wordings (C4, C6), one "no entry" sentence that Medicare's data contradicts (C5) and the link dependency on /help/ and /senior-living-prices/ (C7) must be corrected first.

Reader: agent in cse_014eaiSbXJGWfE9fgJPgjFk3
Corrections applied: C1, C4, C6 on claude/record-prices-20261228 a497b6c and 6a7f73c (also on #590, and the abuse icon sentence on the live Evanston list); C2, C3, C5 on claude/town-record-pages-20261228 f22654a; 28 Dec 2026, cse_014eaiSbXJGWfE9fgJPgjFk3. C7 waits for #581. Recommended additions not applied.
