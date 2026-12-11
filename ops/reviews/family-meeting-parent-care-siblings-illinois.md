# Reader review: family-meeting-parent-care-siblings-illinois

Reviewed at commit 08650be (branch drafts), clone at /tmp/reader-family-meeting-parent-care-siblings-illinois, on 11 December 2026. Independent reader; no file of the repository was changed.

Checker: `quotecheck.py` reported 13 quotations, 13 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 6 cited pages, 0 unreadable. I also fetched all six sources myself (including the CMS-10106 PDF, all pages) to read the scope around each quotation.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q1 | "In Illinois, each individual has the right to appoint an agent to make personal and health care decisions for the individual." | Illinois; every adult; health care agent | IDoA Advance Directives, "Description of Advance Directives / POWER OF ATTORNEY FOR HEALTH CARE": Illinois, each individual | Same |
| Q2 | "Competent medical and legal professionals, social workers, caretakers, family and friends should consult and agree on a suitable course of action whenever possible." | Illinois; family deciding a parent's care; the guide says this is GAC's answer on alternatives to guardianship | GAC FAQ, "7. Living wills, powers of attorney, surrogate decision makers, and other alternatives to guardianship": a person in need of personal or financial assistance, before guardianship | Same (the guide names the context) |
| Q3 | "In Illinois, each individual has the right to appoint an agent to make property and financial decisions for the individual." | Illinois; property agent | IDoA, "POWER OF ATTORNEY FOR PROPERTY": Illinois, each individual | Same |
| Q4 | "By law, you must give 1-800-MEDICARE permission in writing before 1-800-MEDICARE can share any information with someone other than you." | Lead-in sentence: "Medicare needs your parent's permission in writing" (all of Medicare) | CMS-10106 (03/2026), top of form: 1-800-MEDICARE only; the form does not cover a Medicare Advantage or drug plan | SCOPE DEFECT (C1) |
| Q5 | "How can I get services for an older relative if I do not live in Illinois?" | Sibling living away from a parent in Illinois | IDoA caregiver program, "Services" FAQ: asker outside Illinois, relative in Illinois | Same |
| Q6 | "Contact a Caregiver Resource Center located near your relative's home ... national information and assistance service." | Same as Q5 | Same as Q5 (answer to that question) | Same |
| Q7 | "Monday through Friday, from 8:30 a.m. to 5:00 p.m." | Senior HelpLine hours | IDoA Senior HelpLine, "How Can We Help" | Same |
| Q8 | "help you locate services in your community, ... assistance, and literature." | What the HelpLine staff do | IDoA Senior HelpLine, "How Can We Help" (anyone seeking support for self or a loved one) | Same |
| Q9 | "You don't need to be a relative or live with the Veteran to be considered a general caregiver." | Lead-in: "If your parent is a veteran enrolled in VA health care, VA has a support program for the people who help them", placed right after a far-away sibling's tasks (calls, paperwork, bills, research) | VA.gov PGCSS, "Is the Program of General Caregiver Support Services right for me?": only a person who cares for a Veteran enrolled in VA health care AND "provide[s] personal care services to the Veteran" (health and well-being; everyday personal needs like feeding, bathing, dressing; safety, protection or instruction in daily living) | SCOPE DEFECT (C2) |
| Q10 | "To lead family caregivers to individual counseling, support groups or caregiver training" | "The person caring day to day" | IDoA, "What is this program?" plus "Eligibility": an adult family member or other individual who is an informal (unpaid) provider of in-home and community care to an older individual | Same |
| Q11 | "To lead family caregivers to respite care to enable them to be temporarily relieved from their caregiving responsibilities" | As Q10 | As Q10 | Same |
| Q12 | "Guardianship can be the most restrictive alternative available to a person in need of personal or financial assistance." | Illinois guardianship as last step | GAC FAQ, section 7 | Same |
| Q13 | "All possible alternatives should be explored before instituting guardianship proceedings." | As Q12 | GAC FAQ, section 7 | Same |
| R1 | Short answer: each Illinois adult may name an agent for health care and an agent for property | Illinois, adult | IDoA Advance Directives (both POA paragraphs) | Same |
| R2 | Short answer: 1-800-MEDICARE will not discuss your parent with you without your parent's written permission | 1-800-MEDICARE | CMS-10106: 1-800-MEDICARE (a personal representative may also sign; see Recommended additions) | Same |
| R3 | Short answer: Senior HelpLine 1-800-252-8966 and the Caregiver Resource Center near the parent's home help families, including relatives in another state | Parent in Illinois; relatives anywhere | IDoA HelpLine page and caregiver FAQ | Same |
| R4 | "Medicare needs your parent's permission in writing." | All of Medicare | 1-800-MEDICARE only | SCOPE DEFECT (C1) |
| R5 | "In Illinois there are two separate powers of attorney." | Illinois | IDoA lists Power of Attorney for Property and Power of Attorney for Health Care separately | Same |
| R6 | Senior HelpLine number 1-800-252-8966 | Illinois | IDoA HelpLine page, read today | Same; figure correct |
| R7 | Form CMS-10106 dated 03/2026 | Federal | PDF footer "Form CMS-10106 (03/2026)", read today | Same; figure correct |
| R8 | VA program applies to "the people who help them" if the parent is enrolled in VA health care | Any helper, incl. far-away sibling doing calls/paperwork | Caregiver providing personal care services to an enrolled Veteran | SCOPE DEFECT (C2), same as Q9 |
| R9 | Instruction: parent can sign CMS-10106 while the family is together to name the sibling who calls | Parent with Medicare who can sign | Form signed by the person with Medicare (or a personal representative with paperwork); up to 2 names on front, more on back | Same |
| R10 | Instruction: the day-to-day caregiver can ask the Caregiver Support Program for help | Family caregiver of an older parent | Informal provider of care to an older individual | Same |
| R11 | "Every figure on this page was read from the source listed above on 11 December 2026." | Date | All figures re-read 11 December 2026 and match | Same |
| R12 | Links (13 internal guide links, /#assessment, /#paying-nav, /guides/, /privacy.html, 6 external sources) | — | All 13 guide pages exist on main (_dist/guides/<slug>/index.html); main index.html has id="assessment" and id="paying-nav"; privacy.html exists; all 6 external sources returned their pages today | Same |

## Required corrections

C1. Under "Check the papers: who can speak and sign for your parent", replace "Medicare needs your parent's permission in writing." with:
"1-800-MEDICARE needs your parent's permission in writing. The form covers 1-800-MEDICARE only; it does not say whether a Medicare Advantage or drug plan accepts it, so if your parent is in one, call the number on the plan card and ask what it needs."
Source (CMS-10106 (03/2026), top of form): "Use this form to give 1-800-MEDICARE permission to share your personal health information with someone other than you." and "By law, you must give 1-800-MEDICARE permission in writing before 1-800-MEDICARE can share any information with someone other than you." The form names only 1-800-MEDICARE and says nothing about health or drug plans, so the guide must say so (the linked guide call-medicare-for-parent-authorization already uses this wording on main).

C2. Under "Share the work, including from another state", replace "If your parent is a veteran enrolled in VA health care, VA has a support program for the people who help them." with:
"If your parent is a veteran enrolled in VA health care, VA has a support program for the people who give them personal care: help with health and well-being, with everyday needs like feeding, bathing and dressing, or with safety at home. A sibling who only handles calls or paperwork may not qualify."
Source (VA.gov, "Is the Program of General Caregiver Support Services right for me?"): "This program may be right for you if all these descriptions are true for you: You care for a Veteran who is enrolled in VA health care, and You provide personal care services to the Veteran, and You want to connect with other caregivers, get more support from a professional care team, or grow your skills as a caregiver" and "Personal care services are services the Veteran needs from another person. They include care or assistance to support these parts of the Veteran's life: Health and well-being; Everyday personal needs (like feeding, bathing, and dressing); Safety, protection, or instruction in their daily living environment". As placed, right after the far-away sibling's calls, paperwork and bills, the quotation reads as if any helper qualifies.

## Recommended additions (not defects; apply as Improve, verify later)

A1. Parent who can no longer sign, sibling holds a POA (CMS-10106, "Personal Representative Information"; scope: 1-800-MEDICARE, a personal representative of the person with Medicare): "Check here if you're signing as a personal representative and complete the fields below. Attach a copy of the paperwork that shows you can act for the person (like a Power of Attorney)."

A2. Parent who lacks capacity and signed no power of attorney (GAC FAQ, section 7; scope: Illinois, health care decisions for an incapacitated person with no guardian, POA or living will): "Under this law, a parent, spouse, child, sibling, relative, or friend of a person who lacks capacity to consent or refuse medical decisions, can act as a substitute decision maker. The surrogate decision maker may act without court appointment ... This process provided for under this law may be invoked where no guardian has been appointed, and no power of attorney or living will has been executed." (Health Care Surrogate Act.)

A3. Alternatives to guardianship for money matters (GAC FAQ, section 7; scope: Illinois, a person needing financial help): "The use of representative or protective payee ships, financial counseling and bill paying assistance programs, living trusts, homemaker and other in-home support programs, and other advocacy services may avoid the need for guardianship."

A4. Veteran parent not yet enrolled, and the enrolment step (VA.gov PGCSS, "What if the Veteran isn't enrolled in VA healthcare yet?" and "How do I enroll in this program?"; scope: caregiver of a Veteran): "The Veteran must apply for VA healthcare benefits first. After the Veteran enrolls in VA healthcare, you can then ask about enrolling in the general caregiver program." and "The Veteran must agree to receive care from you and have you listed as their caregiver in their health care record."

Quotations checked: 13. Claims scope-checked: 25. Scope defects: 2. Corrections required: 2.
Verdict: publish-ready after corrections (C1: "Medicare needs" overstates a 1-800-MEDICARE-only form and omits plans; C2: VA program presented as open to any helper when it requires personal care services)
Reader: agent in cse_014eaiSbKPAB9ZDnMvW2vF8r
Corrections applied: drafts 0211c76, 2026-12-11, cse_014eaiSbKPAB9ZDnMvW2vF8r (C1, C2 and additions A1-A4 in one commit)
