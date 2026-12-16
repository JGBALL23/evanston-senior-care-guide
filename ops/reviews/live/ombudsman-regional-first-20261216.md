# Reader review: ombudsman-regional-first-20261216

Commit 4db5b54 on claude/ombudsman-regional-first-20261216 (branch contains main at 4643afd5). Read in /tmp/reader-ombudsman-regional-first on 16 Dec 2026. Nothing in the repository was changed.

Pages: illinois-nursing-home-bed-hold-hospitalization, assisted-living-money-runs-out-illinois (two paragraphs), couple-different-care-needs-assisted-living-illinois, dementia-behavior-assisted-living-illinois, assisted-living-move-in-specials-illinois.

What changed: in six paragraphs, the instruction "reach the ombudsman through the Senior HelpLine" now comes after a new contact block that sends families first to the regional program. Two sources were added to each page: the City of Evanston ombudsman page and the IDoA regional contact list. Reviewed dates moved to 2026-12-16, and the sitemap lastmod values changed with them. Rendered _dist pages show all of this. The changed sentences contain no quotations.

## Checker (quotecheck.py, run one slug at a time; a comma-joined --slug is read as a single slug)

- bed-hold: 47 quotations, 47 FOUND, 0 NEAR, 0 NOT FOUND; 8 cited pages, 0 unreadable
- money-runs-out: 30/30 FOUND; 14 pages, 0 unreadable
- couple: 22/22 FOUND; 10 pages, 0 unreadable
- dementia: 30/30 FOUND; 8 pages, 0 unreadable
- move-in-specials: 20/20 FOUND; 9 pages, 0 unreadable

Every cited page was readable. I also fetched the three ombudsman pages myself today; all returned HTTP 200: ilaging.illinois.gov/programs/ltcombudsman.html, .../ltcop-regional-ombudsman-public-contact-list.html ("Updated 2/17/2025") and cityofevanston.org/.../ombudsman_unit/index.php.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | "Start with the regional Long-Term Care Ombudsman Program for the area where the facility is." (all 6 paragraphs) | Any family with a parent in, or considering, an Illinois NH/AL facility | IDoA LTCOP page, "How to contact an Ombudsman": "Call the Illinois Department on Aging Senior Helpline; Email us at Aging.SLTCOProgram@illinois.gov; or Find the Regional Long-Term Care Ombudsman Program in your area." Statewide, no payer or setting limit. The program covers AL/SLF by 20 ILCS 105/4.04 (cited on couple) and gets AL notices under the Act/ITR form (cited on money-runs-out, dementia) | same. The order of contacts is the guide's own advice, and it claims nothing about speed |
| 2 | The IDoA regional list "names the City of Evanston's Health and Human Services Department" for a facility in Evanston | Facilities in Evanston | Regional list, PSA 13: "City of Evanston & Suburban Cook County (Except the City of Evanston) ... City of Evanston - Health and Human Services ... ombudsman@cityofevanston.org (847) 448-8696". Geographic, no facility-type limit | same |
| 3 | The City's page says to call its Ombudsman Hotline at 847-448-8696 or email ombudsman@cityofevanston.org | Facility in Evanston (NH on bed-hold; AL on the other four) | City page, Long-term Care Ombudsman: "For more information, please call the Ombudsman Hotline at 847-448-8696 or email ombudsman@cityofevanston.org." The page covers "long-term care facilities, including nursing homes and similar settings". The guide does not say the City page names AL, and AL coverage rests on the regional list and 4.04 | same. Figures match today |
| 4 | Suburban Cook County outside Evanston: Legal Aid Chicago, (888) 401-8200 | Facility in suburban Cook outside Evanston | Regional list, PSA 13: "Suburban Cook County (Except the City of Evanston) Legal Aid Chicago ... (888) 401-8200 (S)" | same |
| 5 | "For a facility elsewhere, find its region on that list" | Any other Illinois facility | The regional list covers PSAs 1-13 statewide (the City of Chicago is PSA 12) | same |
| 6 | "If you do not know the region, call the Senior HelpLine at 1-800-252-8966 (711 TRS)." | Families who do not know the region | IDoA page header "Senior HelpLine: 1-800-252-8966 (711 TRS)", and "How to contact an Ombudsman" offers it to anyone | same. The guide's scope is narrower than the source's, and nothing is misstated |
| 7 | Bed-hold: "The Department's program also takes email at Aging.SLTCOProgram@illinois.gov." | Anyone | IDoA, "How to contact an Ombudsman": "Email us at Aging.SLTCOProgram@illinois.gov" | same |
| 8 | Dementia: "Its page says you can reach an ombudsman through the Senior HelpLine, by email, or through the regional program for your area." | Anyone | Same IDoA sentence as row 1 | same |
| Q1 | bed-hold "resident-directed advocacy program that protects and improves the quality of life for residents" | IL LTC residents | IDoA, heading "Long-Term Care Ombudsman Program": "...for residents in a variety of long-term care settings" | FOUND; same |
| Q2 | bed-hold "work to resolve problems of individual residents," / dementia "Ombudsmen work to resolve problems of individual residents" | IL LTC residents | IDoA, "Long-Term Care Ombudsman Program" | FOUND; same. The comma is the guide's own, outside the source |
| Q3 | bed-hold "The Services Provided are Free of Charge." | All served | IDoA, heading of the same name | FOUND; same |
| Q4 | bed-hold "Ombudsman work is directed by the resident." | Resident and family | IDoA, "Who the Long-Term Care Ombudsman Program Serves" | FOUND; same |
| Q5 | money-runs-out "Involuntary transfers or discharges" | AL/SLF resident facing move-out | IDoA, "When you should contact an Ombudsman". No setting limit | FOUND; same |
| Q6 | "Individuals and families who are considering long-term care facility placement as a long-term care option" (money-runs-out, couple, move-in) | Families before signing | IDoA, listed under "The Services Provided are Free of Charge" (who is served; list begins "Person(s) 18 or older ...") | FOUND; same |
| Q7 | couple 20 ILCS 105/4.04 "investigate and resolve complaints ... assisted living and shared housing establishments" | AL | 4.04, regional programs' duties | FOUND; same |
| Q8 | move-in 77 IAC 295.2030 contract notice of "the Department on Aging's Senior Helpline and the Long-Term Care Ombudsman Program for assistance with complaint resolution" | AL contract | 295.2030 contract contents | FOUND; same |

Links (checked against main): the regional list URL and the City page URL both return 200. tel:+18474488696 matches the printed number. /guides/illinois-care-facility-complaint/ exists in _dist. The source keys evanston_ombudsman and idoa_ombudsman_regions are already defined on main and were reused, not redefined.

Advice a family would act on: the Evanston and suburban Cook numbers, the email addresses and the HelpLine are correct today. Each is offered to the right reader, the service is free (as the page says), and no deadline is attached to these contacts. The ITR 10-day hearing deadline on money-runs-out is unchanged and still sits before the ombudsman advice.

## Required corrections

None.

## Recommended additions

1. bed-hold (nursing home only): the City page says the Evanston hotline also takes calls about nursing homes outside Evanston and refers callers to the right office. Source, City of Evanston "Long-term Care Ombudsman": "If you have questions or concerns regarding a nursing home that is NOT located in Evanston, please call the number listed below, and you will be referred to the Ombudsman office in the correct jurisdiction." Scope: nursing homes, from the City page. The sentence "If you do not know the region ..." could add: "for a nursing home, the City's Ombudsman Hotline (847-448-8696) also says it will refer you to the right office." Do not add this to the four AL guides, because the City sentence names only nursing homes.

## Notes (not defects)

- The City page defines a resident as "a person 60 or older". The IDoA page says "Person(s) 18 or older", and 4.04 gives regional programs "the option to serve residents ... under the age of 60". The guides address a parent, so this does not affect them.
- The commit also adds a 3,032-line CA bundle, .ilga-bundle.pem, at the repository root. It is not published, because netlify.toml publishes _dist, but it looks like a working file committed by accident. This is for the owner to decide and outside the sentence review.

Quotations checked: 149. Claims scope-checked: 38. Scope defects: 0. Corrections required: 0.
Verdict: publish-ready

## Reader check 2026-12-16

Commit 1ade39d on claude/ombudsman-regional-first-20261216, read in /tmp/reader-illinois-nursing-home-bed-hold-hospitalization. quotecheck.py on illinois-nursing-home-bed-hold-hospitalization: 47 quotations, 47 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 8 cited pages, 0 unreadable. The changed sentence holds no quotation. I fetched the City page myself today (HTTP 200). The regional list and the IDoA program page also return 200. build-guides.py and the _dist page carry the same sentence. The commit also deletes the stray .ilga-bundle.pem that the earlier review noted, and changes nothing else.

- "The City's page adds that for a nursing home that is not in Evanston you can call the same number and be referred to the ombudsman office for that area." Source: City of Evanston, Ombudsman Unit page (https://www.cityofevanston.org/departments/health_human_services/ombudsman_unit/index.php), last paragraph before "Coalition Meetings & Resources": "If you have questions or concerns regarding a nursing home that is NOT located in Evanston, please call the number listed below, and you will be referred to the Ombudsman office in the correct jurisdiction. For more information, please call the Ombudsman Hotline at 847-448-8696 or email ombudsman@cityofevanston.org." Scope is the same. Both are limited to a nursing home outside Evanston, with no payer limit. The sentence appears only on the nursing-home bed-hold guide, not the four AL guides. "The same number" is the 847-448-8696 hotline given two sentences earlier, which is the number the City page lists below its sentence. The guide does not repeat the City's "questions or concerns" and refers to the facility's area as "that area", and neither change alters what the source means. This is the recommended addition from the earlier review, applied as worded there.

Corrections verified

Reader: agent in cse_014eaiSe3PpPFXfAw445H188 (check of 4db5b54 and check of 1ade39d)
Corrections verified: 2026-12-16, agent in cse_014eaiSe3PpPFXfAw445H188. Pull request #369.
