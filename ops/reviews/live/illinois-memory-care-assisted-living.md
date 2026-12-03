# Reader review: illinois-memory-care-assisted-living (commit 502a27d, branch claude/memory-care-local-support)

Independent reader, 3 Dec 2026. Read in /tmp/reader-illinois-memory-care-assisted-living (clone of the branch, nothing changed). quotecheck: 10 quotations, 10 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 4 cited pages, 0 unreadable. I also fetched the City of Evanston page and the IDPH plan PDF myself today. Commit 502a27d adds one section ("Support for you while you decide, in Evanston") with no quotations, and adds the City of Evanston page to Sources. The rest of the page was scope-checked as well, because no earlier packet exists for this slug.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q1 | IDPH calls assisted living "a state licensure program with no federal oversight" | Illinois licensed assisted living, including memory care areas | IDPH Alzheimer's plan 2026-2029, Assisted Living section (PDF, no heading read): Illinois assisted living and memory care areas, private pay through an establishment contract | same |
| Q2 | Staff in an AL facility providing Alzheimer's or dementia services must take "six hours of initial dementia training and three hours of annual dementia training thereafter" | Staff serving people with dementia in an Illinois assisted living facility that provides dementia services | Plan, training passage: staff serving clients with ADRD in an SNF, ALF, home health provider or hospice program providing Alzheimer's or dementia services | same (the guide names a subset of the settings the source names) |
| Q3 | Division of Assisted Living "responsible for all state licensure and survey processes for Assisted Living and Shared Housing establishments." | Illinois AL and shared housing | IDPH page "Assisted Living" | same |
| Q4 | "This is a state licensure program with no federal oversight, as the residents in both assisted living and memory care areas are private pay through an establishment contract." | Illinois AL and memory care areas | Plan, Assisted Living section | same |
| Q5 | "There are basic dementia provisions in the regulations for ALFs" | Illinois ALFs | Plan, Quality Care Measures (77 IL Adm. Code 295.4060) | same |
| Q6 | Staff in an SNF, ALF, home health or hospice program are required to take "six hours ... thereafter." | Same four settings | Plan, training passage | same |
| Q7 | "Alzheimer's services supervisors in skilled nursing facilities and assisted living facilities are required to take 12 hours of annual dementia training" | SNF and ALF supervisors | Plan, training passage (the 8-hour home health and hospice figure is correctly left out) | same |
| Q8 | Disclosure Act "requires licensed residential care settings that provide specialized care to individuals with dementia to disclose ..." | Licensed Illinois settings with specialised dementia care | Plan, Quality Care Measures | same |
| Q9 | "There are currently 20 SLP dementia care settings with approximately 520 apartments." | Illinois Supportive Living Program dementia settings | Plan, SLP and ALF passage | same |
| Q10 | "the availability of even costly assisted living facilities (ALFs) with dementia care does not meet the demand." | Illinois | Plan, same passage | same |
| C1 | Memory care in Illinois AL is licensed and surveyed by the state, not by Medicare | Illinois AL | IDPH Assisted Living page and plan | same |
| C2 | Each establishment sends an annual renewal application with its licence fee | Illinois AL | Plan: "Renewal applications and licensure fees are required yearly." | same |
| C3 | The division runs annual and complaint surveys, incident report investigations and follow-up surveys | Illinois AL | Plan, Assisted Living section | same |
| C4 | Special Care Unit rules apply to skilled nursing and intermediate care facilities, not to assisted living | SNF and ICF | Plan: "Special Care Unit (SCU) regulations exist for skilled nursing and intermediate care facilities (77 IL Adm. Code 300.7000-7080)" | same |
| C5 | The IDPH Assisted Living page links to the rules under Laws & Rules and to a licensing search | IDPH page | IDPH page has a "Laws & Rules" link and a link to llcs.dph.illinois.gov (HTTP 200) | same |
| C6 | Training topics are prescribed in statute and rules | Illinois | Plan: "Training topics are prescribed in statute and associated rules. (410 ILCS 406)" | same |
| C7 | SLP is an alternative to nursing home care for low-income older people, paid through an HFS Medicaid waiver, and the resident pays room and board | Illinois SLP, low-income older people | Plan, SLP passage: "HFS has obtained a 'waiver' ...", "The resident is responsible for paying the cost of room and board to the SLP provider." | same |
| C8 (new) | The City page lists "a weekly virtual memory café on Thursday afternoons" | Evanston families and caregivers | City of Evanston, Dementia Friendly Evanston Resources, heading "Memory Cafés": "Evanston Virtual Memory Café / Day & Time: Weekly on Thursdays from 2-3pm / No registration is required" | same |
| C9 (new) | It lists "a monthly in-person memory café at the Robert Crown Community Center" | Evanston | Same heading: "OAsis / In-person Memory Café that also includes other Older Adults / Day & Time: Monthly on 3rd Saturday from 1 pm – 2 pm / Location: Robert Crown Community Center, Rms. B-C / Register: Call 847-448-8630 or Register Here" | same |
| C10 (new) | It lists "adult day programmes" | Listed on the City page (the guide does not say they are inside Evanston) | Heading "Adult Day Services": "CJE Adult Day Services", "North Shore Senior Center's House of Welcome" | same |
| C11 (new) | Caregiver and family support groups, "which it says are held virtually for now" | Caregivers | Heading "Caregiver & Family Support Groups and Information": "Caregiver support groups: All held virtually until further notice" | same |
| C12 (new) | The respite care in Evanston guide explains where to start, including adult day services | Evanston family caregivers | /guides/evanston-respite-care/ on main covers the Caregiver Resource Center for Evanston and Niles Townships, adult day service and the City's dementia programmes | same |
| C13 | "Every figure on this page was read from the source listed above on 26 November 2026" and "Last reviewed 26 November 2026" | Whole page | Commit 502a27d says the City of Evanston page was read on 3 Dec 2026, and the café schedule and support-group details in the new section come from that reading | date wrong for the new section; see correction 1 |

Links against main: every internal link exists on main (/, /#assessment with id="assessment", /guides/, check-illinois-inspection-records, dementia-evaluation-parent-illinois, evanston-respite-care, illinois-care-facility-complaint, illinois-supportive-living-program, levels-of-senior-care-explained, pay-for-memory-care-illinois, /sourcing/). All four external links return HTTP 200.

## Required corrections

1. Review and read date (rule c). The page says every figure was read on 26 November 2026 and was last reviewed that day, but the new Evanston section was read on 3 December 2026. Today I re-read all three sources: quotecheck found 10 of 10 IDPH quotations, and the City page holds as described in C8 to C11. Fix: set this guide's "reviewed" key in build-guides.py to 3 December 2026 and rebuild, so that the sentence reads "Every figure on this page was read from the source listed above on 3 December 2026." and the page shows "Last reviewed 3 December 2026." (dateModified 2026-12-03). Source sentence behind it: commit 502a27d message, "Source: City of Evanston, Dementia Friendly Evanston Resources ... read 3 Dec 2026."

## Recommended additions (not defects)

- For the in-person café, add the day and how to register. Source, City of Evanston page, heading "Memory Cafés", OAsis entry: "In-person Memory Café that also includes other Older Adults / Day & Time: Monthly on 3rd Saturday from 1 pm – 2 pm / Location: Robert Crown Community Center, Rms. B-C / Register: Call 847-448-8630 or Register Here". Scope: Evanston, open to people with dementia and other older adults. Suggested wording: "a monthly in-person memory café, open to other older adults too, on the third Saturday from 1 to 2 pm at the Robert Crown Community Center (register by calling 847-448-8630)".
- For the virtual café, give the time and note that no registration is needed. Source, same heading: "Weekly on Thursdays from 2-3pm / No registration is required". Scope: Evanston virtual café.
- Nit: "programmes" sits next to "program" elsewhere on this page. The site's house style allows both, so this is not a correction.

Quotations checked: 10. Claims scope-checked: 23. Scope defects: 0. Corrections required: 1.
Verdict: publish-ready after corrections

Reader: agent in cse_014eaiSdG4YwCJNGLfCF2J8k
Corrections applied: claude/memory-care-local-support 2a0fd3b, 3 Dec 2026, cse_014eaiSdG4YwCJNGLfCF2J8k (the reviewed date and both recommended additions, in one commit)

## Reader check 3 Dec 2026

Commit 2a0fd3b on claude/memory-care-local-support, read in a fresh clone (nothing changed). quotecheck today: 10 quotations, 10 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 4 cited pages, 0 unreadable. I fetched the City of Evanston page myself today (HTTP 200).

- "...lists a weekly virtual memory café on Thursday afternoons that needs no registration, a monthly in-person memory café on the third Saturday at the Robert Crown Community Center (register by calling 847-448-8630), adult day programmes, and caregiver and family support groups, which it says are held virtually for now." Source: City of Evanston, Dementia Friendly Evanston Resources, heading "Memory Cafés": "Evanston Virtual Memory Café / Day & Time: Weekly on Thursdays from 2-3pm / No registration is required" and "OAsis / In-person Memory Café that also includes other Older Adults / Day & Time: Monthly on 3rd Saturday from 1 pm – 2 pm / Location: Robert Crown Community Center, Rms. B-C / Register: Call 847-448-8630 or Register Here". Same scope (Evanston cafés, any family or person with dementia; day, place, phone number and no-registration rule all match; the guide gives the phone route and leaves out the online form, which is not wrong). The respite-care link is unchanged and exists on main.
- "Every figure on this page was read from the source listed above on 3 December 2026." Source: quotecheck run today found all 10 IDPH quotations on the plan PDF and the IDPH Assisted Living page, and the City page reads today as the Evanston section says. Same scope (whole page, read 3 Dec 2026).
- "Last reviewed 3 December 2026." (with dateModified 2026-12-03 and sitemap lastmod 2026-12-03; build-guides.py sets "reviewed": "2026-12-03" and keeps "listed": "2026-11-26", which build-guides.py reads as the original listing date). Same scope; consistent with the read date above.
Corrections verified

Corrections verified: 3 Dec 2026, Reader: agent in cse_014eaiSdG4YwCJNGLfCF2J8k
