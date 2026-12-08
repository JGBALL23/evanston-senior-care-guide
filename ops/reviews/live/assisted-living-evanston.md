# Review: assisted-living-evanston (commit 5161afa, branch claude/al-evanston-memory-care)

Reader: independent reader, 28 November 2026. Clone: /tmp/reader-assisted-living-evanston (nothing changed, committed or pushed).

Scope of review: the sentences 5161afa changed: the new section `#memory-care` ("If your parent may need memory care in Evanston", three paragraphs), two new source-list entries, and the review-date line. The _dist copy is identical to the source page for this section.

Checker note: quotecheck.py reads `_dist/guides/<slug>/index.html`, but this page is built at `_dist/assisted-living-evanston/index.html`. The first run said "no built page". I copied the built file, unchanged, into a scratch mirror at `_dist/guides/assisted-living-evanston/index.html` and ran the checker on that copy. Result: 5 quotations, 5 FOUND, 0 NEAR MATCH, 0 NOT FOUND. It read all 8 cited pages. I also read both new sources myself: the IDPH plan PDF (pdftotext, pages 26 to 31) and the City of Evanston page (fetched 28 Nov 2026, HTTP 200).

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q1 | "This is a state licensure program with no federal oversight, as the residents in both assisted living and memory care areas are private pay through an establishment contract." | Illinois; IDPH Division of Assisted Living; residents of licensed assisted living and its memory care areas | IDPH plan 2026–2029, "Assisted Living Facilities": the IDPH Division of Assisted Living's ~570 establishments licensed under 77 Ill. Adm. Code 295; Illinois | FOUND; same |
| Q2 | staff ... required to take "six hours of initial dementia training and three hours of annual dementia training thereafter." | Illinois; staff serving people with dementia in an assisted living facility providing Alzheimer's or dementia services | "Dementia-Specific Training Requirements": "Staff serving clients with ADRD within a skilled nursing facility, assisted living facility, home health provider, or hospice program providing Alzheimer's or dementia services" (410 ILCS 406); Illinois | FOUND; same (the guide names one of the four settings the source lists) |
| Q3 | "There are currently 20 SLP dementia care settings with approximately 520 apartments." + "That figure is for the whole state." | Illinois statewide; Supportive Living Program; as of the 2026–2029 plan | "Residential Options for Persons with Dementia" (Illinois) and "Supportive Living Program Settings" ("Among these are 20 dementia sites with 520 apartments"; "The SLP operates statewide"); the plan's "currently" | FOUND; same. It is consistent with main's SLP guide (IDPH 2025 report: twenty sites, more than 520 apartments) |
| Q4 | Evanston Virtual Memory Café meets "Weekly on Thursdays from 2-3pm" | City of Evanston listing, virtual café | "Activities, Events, and Newsletters" > Memory Cafés > Evanston Virtual Memory Café | FOUND; same |
| Q5 | in-person memory café at Robert Crown Community Center, "Monthly on 3rd Saturday from 1 pm – 2 pm" | City of Evanston listing, in-person café | same heading > "OAsis In-person Memory Café that also includes other Older Adults", Location Robert Crown Community Center, Rms. B-C | FOUND (the source and the guide both use an en dash); same |
| C1 | "In Illinois, the state licenses assisted living, memory care areas included." | Illinois licensed assisted living | "Assisted Living Facilities": state licensure under 77 Ill. Adm. Code 295, residents "in both assisted living and memory care areas" | same |
| C2 | Tour advice: ask whether the memory care area is part of the state licence, look it up in the IDPH facility lookup, ask about staff dementia-training hours | family touring an Illinois assisted living community | follows from Q1, Q2 and C1 (Illinois ALF); the lookup link returns HTTP 200 | same |
| C3 | SLP is "an alternative to nursing home care for low-income older people" | Illinois; a low-income older parent | "Supportive Living Program Settings": "alternative to nursing home care for low-income older people and people with physical disabilities ages 22-64" | same (the guide names only the part of the source that fits its reader) |
| C4 | "with Medicaid waiver funding for services and the resident paying room and board" | Illinois SLP residents | "HFS has obtained a 'waiver' to allow payment for services not routinely covered by Medicaid ... The resident is responsible for paying the cost of room and board to the SLP provider." | same |
| C5 | "It says supply for dementia care is short" | Illinois, SLP dementia settings | "Residential Options for Persons with Dementia": "The need for affordable Supportive Living Program (SLP) settings that are appropriate for people with dementia is especially acute and the availability of even costly assisted living facilities (ALFs) with dementia care does not meet the demand." | same |
| C6 | Virtual café "needs no registration" | virtual café | "No registration is required" (under the virtual café entry) | same |
| C7 | in-person café: "registration by phone at 847-448-8630 or online" | in-person café | "Register: Call 847-448-8630 or Register Here" (under the OAsis entry) | same |
| C8 | page "also lists adult day services, caregiver support groups and links on choosing and paying for long-term care" | City of Evanston page | Headings "Adult Day Services" (CJE; House of Welcome), "Caregiver & Family Support Groups and Information", "Long-term care/residential care" (level of care, compare options, "How will you pay for long-term care?") | same |
| C9 | "Reviewed 21 November 2026; memory care section added 28 November 2026." | page metadata | commit date 28 Nov 2026 | same |

Links (d), checked against origin/main:
- `/guides/illinois-supportive-living-program/` exists on main (`_dist/guides/illinois-supportive-living-program/index.html`).
- `/guides/levels-of-senior-care-explained/` exists on main. It is not new in this commit.
- `/#assessment` exists in main's index.
- External links, all HTTP 200 on 28 Nov 2026: the IDPH facility lookup, the IDPH Alzheimer's plan PDF and the City of Evanston Dementia Friendly Evanston resources page.

Figures and dates (c):
- 6 + 3 hours, 20 settings / ~520 apartments, 2026–2029, Thursdays 2–3pm, 3rd Saturday 1–2 pm and 847-448-8630 all match the sources as they read today.
- The section has no "could not find" sentence.

Advice (e): the reader the section addresses is a family in Evanston whose parent may need memory care. The advice fits that reader:
- the tour questions;
- the IDPH lookup;
- SLP if private pay is not possible, marked as statewide, with a link to the SLP guide (main's SLP guide adds that no SLP site is in Evanston and the nearest dementia care setting is in Des Plaines);
- the free city memory cafés.

No advice is wrong for this reader.

## Required corrections

None. Every quotation is FOUND, and every claim's scope matches its source's scope.

## Recommended additions (not defects; apply as Improve, verify in a later session)

1. Supervisor training, on the same Illinois ALF scope as Q2. Source, IDPH plan, "Dementia-Specific Training Requirements": "Alzheimer's services supervisors in skilled nursing facilities and assisted living facilities are required to take 12 hours of annual dementia training". Scope: Illinois assisted living (and SNF) Alzheimer's services supervisors. It gives families a second tour question: ask how many hours of annual dementia training the memory care supervisor has completed.
2. Dementia program disclosure. Source, IDPH plan, "Quality Care Measures": "Illinois has an Alzheimer's Disease and Related Dementias Special Care Disclosure Act that requires licensed residential care settings that provide specialized care to individuals with dementia to disclose information about their program to the state agency responsible for licensing of that setting". Scope: Illinois licensed residential care settings that offer specialized dementia care, which includes an assisted living memory care area. On a tour, a family can ask to see what the community has disclosed to IDPH about its dementia program.

Quotations checked: 5. Claims scope-checked: 14. Scope defects: 0. Corrections required: 0.
Verdict: publish-ready

Corrections verified: 2026-11-28, agent in cse_014eaiSciSmPDNJW5sH6Zuua (commit 5161afa)
Reader: agent in cse_014eaiSciSmPDNJW5sH6Zuua

Corrections applied: claude/al-evanston-memory-care 8cfea0f, 2026-11-28, cse_014eaiSciSmPDNJW5sH6Zuua (recommended additions 1 and 2)

## Reader check 2026-11-28

Commit 8cfea0f on claude/al-evanston-memory-care, cloned at /tmp/reader-assisted-living-evanston. The commit changes one paragraph under "If your parent may need memory care in Evanston" and its _dist copy. It adds three sentences and no links. quotecheck reads only _dist/guides/<slug>/, so it was run on a scratch copy of _dist/assisted-living-evanston/index.html placed at that path. Result: 7 quotations, 7 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 8 cited pages, 0 unreadable. I fetched the IDPH plan PDF myself (HTTP 200, 28 Nov 2026) to read the headings, which the checker could not print for a PDF.

- "The plan adds that "Alzheimer's services supervisors in skilled nursing facilities and assisted living facilities are required to take 12 hours of annual dementia training", so ask who supervises the memory care program and when that training was last done." Source: IDPH 2026–2029 Alzheimer's Disease Illinois State Plan, under "Dementia-Specific Training Requirements": "Alzheimer's services supervisors in skilled nursing facilities and assisted living facilities are required to take 12 hours of annual dementia training and Alzheimer's services supervisors at home health providers or hospice programs are required to take eight hours of annual dementia training. ... (410 ILCS 406)". The quotation is FOUND. The quotation names its own settings (SNF and AL). The source is an Illinois plan and the guide frames it as an Illinois rule. The part of the sentence left out covers home health and hospice, which this page does not address. Scope: same. The 12 hours is right. The PDF prints a curly apostrophe (’) where the guide prints a straight one ('); this is typography only, the checker counts it as FOUND, and the page uses the straight form throughout.
- "It also says Illinois has an Alzheimer's Disease and Related Dementias Special Care Disclosure Act that "requires licensed residential care settings that provide specialized care to individuals with dementia to disclose information about their program to the state agency responsible for licensing of that setting"." Source: the same plan, under "Quality Care Measures" (p. 30): "Illinois has an Alzheimer's Disease and Related Dementias Special Care Disclosure Act that requires licensed residential care settings that provide specialized care to individuals with dementia to disclose information about their program to the state agency responsible for licensing of that setting, as outlined in the act." The quotation is FOUND. The source covers Illinois licensed residential care settings that offer specialized dementia care, and the guide applies it to Illinois assisted living memory care. The guide correctly names the state licensing agency as the recipient. Scope: same.
- "Ask a community that offers memory care to show you the program information it disclosed." Source: the same "Quality Care Measures" sentence. This is advice phrased as a request. It does not claim that the community must hand the information to the family, which the plan does not say. Scope: same. Note for a later session, not a defect: the Act itself (410 ILCS 410) may also require disclosure to people seeking placement. ilga.gov returned 503 and a TLS failure on 28 Nov 2026, so I could not confirm this and do not recommend it as an addition.
- Links (d): the commit adds or changes no link. Figures (c): 12 hours matches the source as it reads today. The changed text has no "could not find" sentence.

Corrections verified
Corrections verified: 2026-11-28, agent in cse_014eaiSciSmPDNJW5sH6Zuua (commit 8cfea0f)
Reader: agent in cse_014eaiSciSmPDNJW5sH6Zuua

## Reader check 2026-12-08

Commit a231793 on claude/al-evanston-median-read-date, cloned at /tmp/reader-assisted-living-evanston. The commit changes one sentence under "What does assisted living cost in Evanston?" and its _dist copy: it adds "(read from the survey PDF on 8 December 2026)". It adds or changes no quotation and no link. quotecheck reads only _dist/guides/<slug>/, so it was run on a scratch copy of _dist/assisted-living-evanston/index.html placed at that path. Result: 7 quotations, 7 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 8 cited pages, 0 unreadable (all 7 are in the memory care section, unchanged by this commit). I fetched the CareScout PDF myself (HTTP 200, 284,906 bytes, 8 Dec 2026) because the changed sentence has no quotation for the checker to test.

- "The CareScout 2025 Cost of Care Survey, published in 2026, reports an Illinois statewide median of $6,219 per month for assisted living (read from the survey PDF on 8 December 2026)." Source: CareScout "Cost of Care Survey 2025, Ranked Median Costs by State Data Tables" (© 2026, document 298701 dated 03/06/26; data "Cost of Care Survey, July through November 2025"), table "Assisted Living Community*", row "26 Illinois $74,628 $6,219 $204" (Monthly column: "Based on annual rate divided by 12 months"). The figure $6,219 matches the PDF as it reads today, and so do the year 2025 and "published in 2026". The source gives a statewide median for one care type, and the guide says it is a statewide Illinois median for assisted living, and in the next sentence that it is not an Evanston quote. The read date is true: I read the PDF on the same day. Scope: same.
- Links (d): the paragraph's links are the CareScout PDF (HTTP 200, same URL that main cites in the same sentence and in its sources list), /guides/assisted-living-cost-illinois/ and /guides/does-medicare-pay-for-senior-care/ (both on main at _dist/guides/<slug>/index.html, both HTTP 200 live). The commit changes no link. The changed text has no "could not find" sentence.

Corrections verified
Reader: agent in cse_014eaiSeFd2pehBaaTAD6Rzw
