# The hospital discharge opportunity, through professional channels (ACQ-1075, 15 Dec 2026)

ESCG worker, session cse_014eaiSasr1BtKVPWKKTXPjP. Owner, 14 Dec 2026: "Investigate the hospital discharge opportunity through appropriate professional channels while preserving privacy protections, editorial independence, and quality standards."

Earlier looks read first and not repeated: L16 (hospital public pages, 1 Dec), F53 (community-education calendars), F77 and F86 (the CMS list-and-choice rule, now on the live discharge guide), F116 and F578 (Aging Life Care), F329 (family libraries), F345 call script (ops/proposals/hospital-case-management-call.md), F451 (advisory councils), F655 (social work CE, rule text unreadable), F725 (CMSA standards behind a login), F782 (in-service education; CCMC review fee $125 per program).

## 1. The map: who prepares the family, and what the hospital gives them

| Hospital | Who prepares the family (public pages) | Written material the hospital gives or links publicly | Read |
|---|---|---|---|
| Endeavor Health Evanston Hospital | case management / discharge planning; social work (no public office page) | none for discharge on its visitor page; its community-programs page lists its own programs with phone numbers and one program referral address | endeavorhealth.org, 15 Dec (and L16, 1 Dec) |
| Saint Francis Hospital, Evanston (Prime Healthcare) | Case Management and Social Work Services departments (job postings, F345) | none: main number only | saintfrancisevanston.org, 15 Dec |
| Northwestern Medicine (system serving North Shore families) | discharge planner, case manager or social worker | its post-acute provider list and Medicare.gov; "You are not obligated to use a Northwestern Medicine Post-acute Care Provider" | L16, 1 Dec |
| State of Illinois (Department on Aging, "Hospital Discharge Planning") | the family caregiver | links national material only: Family Caregiver Alliance's discharge guide, AARP, Medicare DME, Eldercare Locator, Illinois Care Connections, Senior HelpLine | ilaging.illinois.gov/programs/caregiver/hospital-discharge-planning.html, read 15 Dec |

Medicare's own "Your discharge planning checklist" is national. None of the material above covers the Illinois steps a family meets in the same week: the screening before any nursing home admission (DON and PASRR Level I), the bed-hold notice, a pending Medicaid application, or the observation-status appeal.

## 2 and 3. Professional channels, each read on its own site today

| Route | Who keeps it | Public way in | What stops it | Verdict |
|---|---|---|---|---|
| ACMA Illinois chapter (acmaweb.org chapter site) | American Case Management Association | "If you are interested in presenting at a future conference, please submit your presentation here"; conference exhibitors | a presentation is an appearance (never asked of the owner); exhibiting is a fee; no resource listing or newsletter submission | watch |
| CMSA Mid-America chapter (cmsa.org chapter finder; cmsamidamerica.org) | Case Management Society of America, volunteer chapter | chapter site answered 403; national page lists dues ($25) and a named volunteer's address (not used: a person, not an organization address) | membership; chapter site unreadable | watch (reopens if the chapter site is readable and shows a resource or newsletter route) |
| SSWLHC Illinois (sswlhc.org) | Society for Social Work Leadership in Health Care | 403; search shows only membership forms | unreadable; members only | watch |
| NASW Illinois (naswil.org) | National Association of Social Workers, Illinois Chapter | "Job postings, banner ads, label rental, CE co-sponsorship, and event sponsorship"; banner ads "$325 per month" | every route is paid; no general email on the page (phone and a contact form) | drop (money) |
| ALCA Midwest chapter (aginglifecare.org) | Aging Life Care Association | "contact one of the current committee chairs" (addresses hidden); sponsor prospectus | sponsorship fee; member-run channels | drop (money); F578's care-manager list stays the route to that class |
| Illinois Health and Hospital Association (team-iha.org) | IHA | "Contact Us", "Member Login"; no post-acute or discharge resource page | no route | drop |
| Illinois Department on Aging | the State | "Apply to be a Provider" (a service provider application, not a resource listing); "Share a Compliment or Story" | provider application = an agreement; no suggestion route for a family resource | drop |
| AgeOptions (Area Agency on Aging, suburban Cook) | AgeOptions | site redirected and was not read today; earlier sessions hold its referral pages | not read | not judged today |
| The two Evanston hospitals' case management and social work | the hospitals | telephone only (F345) | a telephone call; the owner is never asked to phone anyone (owner, 25 and 29 Nov and 5 Dec) | finding only, not worked around |

Only the owner could open: none asked of him. A telephone route to the hospitals exists and is recorded as a finding; asking for it is against his standing word.

## 4. The asset

Missing, so built. What the hospitals and the State hand out is national (Medicare's checklist, Family Caregiver Alliance, AARP). The Illinois steps are answered by six live guides on six pages. Built: a one-page printable, "Before the discharge day: questions for an Illinois family whose parent may go to a nursing home or rehab", /downloads/hospital-discharge-questions.pdf, from tools/discharge_questions_sheet.mjs, as review pull request #327 against main (branch claude/discharge-questions-sheet; built 3da896f, corrected fb6dd25 and 2881829 after two independent readers: packet ops/reviews/discharge-questions-sheet.md, "Corrections verified"). Every sentence of rule is copied word for word from the named live guide, and tools/test_discharge_questions_pdf.py checks each against the built guide page, each guide's reviewed date, the disclosure, the untagged tour line and that there is no form, script, image, telephone number or tracking. Links carry ?ref=sheet-dc. It recommends and ranks no community; it asks for and stores nothing about any patient.

## 5. First test

No professional route passes every email safeguard today: each one is paid, behind a membership or login, an appearance, or a telephone call. So no new first email is written. The first test is the sheet itself through the classes that already meet these families and already had first emails (the Long-Term Care Ombudsman, SHIP counselling sites, care managers who do placement, elder-law offices: ops/research/ranked-but-never-sent-2026-12-14.md): once merged, the operator's next follow-ups in those classes offer the sheet ("for a family facing a discharge"), tagged sheet-dc. Measure: sheet-dc tagged visitors and fetches of the PDF; tour-path steps from them. Kill rule: no sheet-dc visitor 30 days after the first follow-up that offers it ships.
