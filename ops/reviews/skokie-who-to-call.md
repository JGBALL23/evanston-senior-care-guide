# Review: skokie-who-to-call

Commit 580c531, branch claude/skokie-who-to-call-20261215, read in /tmp/reader-skokie (nothing changed, committed or pushed). Reviewed 2026-12-15 by an independent reader.

quotecheck: 13 quotations, 13 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 16 cited pages, 0 unreadable. I read its whole output, then fetched all 16 cited pages myself (all HTTP 200 on 15 Dec 2026) and read each page's body text. I also read the Department on Aging's Report Abuse page (https://ilaging.illinois.gov/protectionadvocacy/abuse-reporting.html, linked from the cited APS page; HTTP 200) for the facility rule behind correction C1.

Wording: all 13 quotations match their source character for character. No NEAR MATCH or NOT FOUND.

Links: each internal link exists on main (origin/main = 270e32a3, the branch's parent): /guides/illinois-elder-abuse-reporting/, /guides/illinois-benefit-access-program/, /guides/evanston-who-to-call/, /sourcing/, /, /#assessment (id="assessment" on the home page), /?tour=form#plan-visit (handled by app.js, as on the Evanston guide). All 16 source URLs return 200. The correction below adds /guides/illinois-care-facility-complaint/, which also exists on main.

## Claims table

| # | Guide's claim | Guide's scope | Source's scope (page, heading) | Result |
|---|---|---|---|---|
| 1 | Village "offers 'short-term counseling, resource navigation, and support to connect residents with essential services.'" | Skokie residents, Village HHS | Skokie 211 Social Services & Resource Coordination: "The Skokie Human Services Department offers short-term counseling..." | same |
| 2 | HelpLine "linking individuals aged 60 and older and their caregivers to local resources..." | 60+ and caregivers, Illinois | IDoA Senior HelpLine (Information): same sentence | same |
| 3 | Body: "To report suspected abuse, neglect, exploitation of and self-neglect of an older person, call the statewide, 24-hour Adult Protective Services Hotline": 1-866-800-1409 | Any older parent in any setting (nothing limits it; facility residents are sent only to the ombudsman, as an advocate) | IDoA APS page, same section: APS "investigates reports of abuse, neglect, exploitation, and self-neglect of adults age 60 or older, and adults age 18-59 with disabilities living in the community." IDoA Report Abuse page: "For residents who live in nursing facilities, call the Illinois Department of Public Health's Nursing Home Complaint Hotline: 1-800-252-4343" | SCOPE DEFECT (setting): see C1 |
| 4 | Ombudsman list gives Legal Aid Chicago, (888) 401-8200, for "Suburban Cook County (Except the City of Evanston)"; list updated 17 Feb 2025 | Parent in a nursing home or other long-term care facility, suburban Cook | IDoA Regional Ombudsman contact list, PSA 13: "Suburban Cook County (Except the City of Evanston) Legal Aid Chicago ... (888) 401-8200"; "Updated 2/17/2025" | same |
| 5 | Senior Reassurance Program "ensures that seniors receive regular check-in phone calls..." | Village program, older Skokie residents | Skokie 1543 Senior Reassurance Program: "designed to support the well-being of our senior residents. This program ensures..." | same |
| 6 | "The Lending Closet provides Skokie residents with a variety of mobility equipment..." | Skokie residents | Skokie 199 Disability Services (Lending Closet): same | same |
| 7 | Benefit Access: "To be eligible, applicants must be at least 65 years old or have a disability and meet low-income requirements." | Village help for Skokie residents applying for the state program; attributed to the Village | Skokie 1536 Benefit Access Assistance: same sentence, about the state's Benefit Access Program | same (the state's exact age rule is recommended addition A2) |
| 8 | SHIP "provides free, year-round health insurance counseling and community education for Medicare beneficiaries." | Medicare beneficiaries, Village program | Skokie 1542 SHIP: same sentence; "assist residents who are turning 65..." | same |
| 9 | Township covers "Serving Skokie, Lincolnwood, Golf" | Niles Township area | Niles FAQs (General-FAQs, "What cities are in Niles Township?") | same |
| 10 | General Assistance "A program that offers financial assistance to eligible Niles Township residents who currently have no income due to lack of employment or are awaiting a decision on their ... (SSI) or ... (SSDI) claim." | As quoted: residents with no income | Niles 170 Programs & Assistance (General Assistance) | same (quotation carries its own limits; further terms are addition A3) |
| 11 | Emergency Assistance: "you must have a 5 day eviction notice from a landlord or a disconnection notice from a utility company" | To qualify for EA | Niles 170 (Emergency Assistance): "In order to qualify, you must have..." | same |
| 12 | EA "is available once in a 12-month period per household." | EA | Niles 170 (Emergency Assistance) | same |
| 13 | Legal Help Desk "is available to Niles Township residents age 60 or older who meet financial eligibility and need assistance with a legal question." | As quoted | Niles 205 Legal Assistance (Senior Legal Help Desk) | same |
| 14 | HHS Department at 5127 Oakton Street | Village | Skokie Human Services pages (Contact Us): "5127 Oakton Street Skokie, IL 60077" | same |
| 15 | Human Services pages give 847-933-8208, Mon-Fri 8:30 a.m. to 5 p.m. | Village Human Services | Skokie 199, 211, 212 (Contact Us, Human Services): "Phone: 847-933-8208 ... Monday - Friday 8:30 a.m. - 5 p.m." | same |
| 16 | Senior and Disability Services page gives the Village's main number, 847-673-0500 | Village | Skokie 1544: "Need help or have questions? 847-673-0500"; site footer "Village of Skokie ... Phone: 847-673-0500" | same |
| 17 | Senior HelpLine 1-800-252-8966 (711 TRS), Mon-Fri 8:30 a.m. to 5:00 p.m. | Illinois | IDoA HelpLine: "call our Senior HelpLine at 1-800-252-8966, Monday through Friday, from 8:30 a.m. to 5:00 p.m."; "1-800-252-8966 (711 TRS)" | same |
| 18 | Short answer: HelpLine "links people 60 and older and their caregivers to local services" | 60+ and caregivers | as row 2 | same |
| 19 | Short answer: "For suspected abuse, neglect or exploitation of an older person, the statewide, 24-hour Adult Protective Services Hotline is 1-866-800-1409." | Any older person, any setting | as row 3: adults 60+ "living in the community"; nursing facility residents go to IDPH 1-800-252-4343 | SCOPE DEFECT (setting): see C2 |
| 20 | APS: Illinois Relay 711 for deaf and speech-impaired callers | APS callers | IDoA APS page: "For deaf and speech-impaired communication over the telephone, dial Illinois Relay at 711." | same |
| 21 | Check-in calls: to enrol, call 847-933-8208 | Village program | Skokie 1543 (How to Enroll): "contact ... at 847-933-8208 to enroll" | same |
| 22 | Valid driver's license required for wheelchair loans; call 847-933-8208 | Lending Closet | Skokie 199 (Lending Closet): "A valid driver's license is required for wheelchair loans."; "please contact us at 847-933-8208" | same |
| 23 | Transportation: contact Human Services Division at 847-933-8208 | Older residents and people with disabilities | Skokie 212 (Transportation Resources): "please contact the Human Services Division at 847-933-8208" | same (Medicaid / Medicare Advantage line is addition A1) |
| 24 | Village helps Skokie residents apply for Benefit Access, by appointment at 847-933-8208 | Skokie residents | Skokie 1536: "appointment-based assistance for Skokie residents applying for the Benefit Access Program"; "please call 847-933-8208" | same |
| 25 | SHIP page prints 847-933-8252, while its tap-to-call link and the other pages use 847-933-8208 | Village SHIP | Skokie 1542: `<a href="tel:847-933-8208">847-933-8252</a>` | same (the guide reports the conflict accurately) |
| 26 | Niles Township serves Skokie; Social Services Office 847-673-9300 | Township | Niles FAQs (as row 9); Niles 167 Social Services Office (Contact Us): "Phone: 847-673-9300" | same |
| 27 | Food Pantry 847-983-0073 | Township pantry | Niles 162 Food Pantry (Contact): "call 847-983-0073" | same (eligibility and hours are addition A4) |
| 28 | Legal Help Desk appointments required, Wednesdays 1 to 5 p.m., 5255 Lincoln Avenue, Skokie; call 773-508-1000 | Help Desk | Niles 205 (Appointments): "Appointments are required."; "Wednesdays, 1 to 5 pm at the Niles Township Government Office, located at: 5255 Lincoln Avenue Skokie, Illinois 60077 Call 773-508-1000." | same |
| 29 | Short answer: Niles Township runs "... a legal help desk for residents 60 and older." | Every resident 60+ | Niles 205 (Senior Legal Help Desk): "available to Niles Township residents age 60 or older who meet financial eligibility" | SCOPE DEFECT (person): see C3 |
| 30 | Short answer: Village HHS runs check-in calls, Benefit Access help, Medicare counseling, transportation help and a lending closet | Skokie residents | Skokie 1543, 1536, 1542, 212, 199 | same |
| 31 | Short answer: Niles Township runs General Assistance, Emergency Assistance, a food pantry | Existence only, no eligibility claimed | Niles 170, 162 | same |
| 32 | Numbers and hours as printed on each office's page on 15 Dec 2026 | Date | All 16 pages read 15 Dec 2026; each number appears as stated | same |
| 33 | If someone is in danger right now, call 911 first | Anyone | Not stated on a cited page; general safety instruction (accepted the same way in the evanston-who-to-call review) | same (general advice) |

## Required corrections

C1. Body, "Your parent may be unsafe, abused, neglected or exploited", APS paragraph (row 3). The quotation is word-perfect but the guide uses it for an older parent in any setting. The same APS page limits the program to people living in the community, and the Department sends nursing-facility residents to a different line. Corrected text:
> The Department on Aging says: "To report suspected abuse, neglect, exploitation of and self-neglect of an older person, call the statewide, 24-hour Adult Protective Services Hotline": 1-866-800-1409. On the same page it says APS covers "adults age 60 or older, and adults age 18-59 with disabilities living in the community". For a parent who lives in a nursing facility, the Department's Report Abuse page says to call the Illinois Department of Public Health's Nursing Home Complaint Hotline, 1-800-252-4343; How to report a problem at an Illinois care facility (/guides/illinois-care-facility-complaint/) covers that line. For deaf and speech-impaired callers it gives Illinois Relay at 711. Reporting elder abuse in Illinois explains what happens after a report.

Source sentences: IDoA APS page (https://ilaging.illinois.gov/programs/adult-protective-services-aps-.html, section "Adult Protective Services"): "The Adult Protective Services Program (APS) investigates reports of abuse, neglect, exploitation, and self-neglect of adults age 60 or older, and adults age 18-59 with disabilities living in the community." IDoA Report Abuse page (https://ilaging.illinois.gov/protectionadvocacy/abuse-reporting.html): "For residents who live in nursing facilities, call the Illinois Department of Public Health's Nursing Home Complaint Hotline: 1-800-252-4343". The Report Abuse page must be added to Sources.

C2. Short answer, APS sentence (row 19). Same setting defect. Corrected text:
> For suspected abuse, neglect or exploitation of an older person living at home or elsewhere in the community, the statewide, 24-hour Adult Protective Services Hotline is 1-866-800-1409; for a parent in a nursing home, the state's line is the Illinois Department of Public Health's Nursing Home Complaint Hotline, 1-800-252-4343.

Source sentences: as C1 (APS page: "living in the community"; Report Abuse page: "For residents who live in nursing facilities, call ... 1-800-252-4343").

C3. Short answer, Niles Township sentence (row 29). The sentence offers the legal help desk to every resident 60 and older and leaves out the source's financial limit. Corrected text:
> Niles Township, which serves Skokie, runs General Assistance, Emergency Assistance, a food pantry and a legal help desk for residents 60 and older who meet its financial eligibility.

Source sentence: Niles Township Legal Assistance (https://www.nilestownshipgov.com/205/Legal-Assistance, heading "Senior Legal Help Desk"): "This program is available to Niles Township residents age 60 or older who meet financial eligibility and need assistance with a legal question."

## Recommended additions (not defects; apply as Improve, verify in a later session)

A1. Getting around, for a parent on Illinois Medicaid or in a Medicare Advantage plan. Skokie 212 Transportation Services (heading "Transportation Resources"): "Medicaid or Medicare Advantage: Non-emergency transportation for medical appointments and other health-related needs may be covered by Illinois Medicaid or Medicare Advantage plans. Contact your health insurance provider for more information." Scope: Illinois Medicaid or a Medicare Advantage plan only. The source says nothing about Original Medicare, so the guide must not extend this line to it.

A2. Benefit Access age rule, for a parent turning 65 this year. The Village's "at least 65 years old" is its own summary. The state rule, as the site's own Benefit Access guide quotes it from the Department on Aging, is "65 years of age or older before January 1 of the current year" or turning 65 during the year (FAQ: 65 or older "by December 31 of the current year"). Scope: Illinois, the current calendar year. Suggest one clause pointing a parent who turns 65 this year to the Benefit Access guide.

A3. General Assistance terms, so a family can see that a parent already on Social Security is unlikely to qualify. Niles 170 (General Assistance): "Eligible individuals can receive up to $700 a month toward rent or utilities paid directly to the vendor on behalf of the client. You must be 18 years or older and be actively seeking employment or social security benefits to qualify." Scope: Niles Township residents with no income.

A4. Food Pantry use. Niles 162 Food Pantry: "operated for the benefit of Township residents who are in need"; hours "Monday through Friday ... 9:30 am to 11:30 am, 1:00 pm to 3:30 pm" with "Tuesday Extended Hours 4:30 pm to 6:30 pm"; "The Food Pantry is closed on the last two business days of the month for cleaning and restocking." Scope: Niles Township residents, as of 15 Dec 2026.

Quotations checked: 13. Claims scope-checked: 33. Scope defects: 3. Corrections required: 3.
Verdict: publish-ready after corrections (C1 and C2: the APS hotline is presented for an older parent in any setting, but the Department limits it to people living in the community and sends nursing-facility residents to the IDPH Nursing Home Complaint Hotline; C3: the short answer leaves out the Legal Help Desk's financial-eligibility limit)
Reader: agent in cse_014eaiScQ8CXghycCydvKkh2
Corrections applied: claude/skokie-who-to-call-20261215 d36e53a, 2026-12-15, cse_014eaiScQ8CXghycCydvKkh2
