# Accuracy audit (live): medicare-guide-model-dementia-care

Audit of the live guide as served from main (clone at the main head of 13 Dec 2026), by the ESCG worker session cse_014eaiSdKqWEmT4je1tow92e (task ACQ-999). The session did not write this page (built ACQ-223; reviewed, corrected and verified 28 Nov 2026, ops/reviews/medicare-guide-model-dementia-care.md).
Why now: Netlify observability for the 24 hours to 13 Dec 2026 17:00Z shows this guide as the page that AI agents request most (19 of 234 ai-agent requests), so answer engines read it more than any other page on the site.

Quotation checker (ops/quotecheck.py, run 13 Dec 2026): 27 quotations, 27 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 9 cited pages, 0 unreadable.

| Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|
| GUIDE began 1 July 2024 and runs 8 years | the model, nationwide | CMS model page, "GUIDE (Guiding an Improved Dementia Experience) Model" | same |
| Services list incl. "respite services up to $2,500 annually" | the model's patients and caregivers | CMS model page, "Key Points" | same |
| Cap $2,625 for the year from 1 July 2026, resets yearly, no carry-over | GUIDE respite, performance year 2026-27 | Payment methodology paper, PY update | same |
| Eligibility: Parts A and B, not MA/SNP/PACE, Medicare primary, not hospice, not with another GUIDE program | the patient | CMS FAQ, "Patients and Caregivers" | same |
| Residence: private home or approved partnered RCC; "not a long-term nursing home resident and not residing in a Memory Care Unit" | the patient's setting | CMS FAQ, "Patients and Caregivers" | same |
| Respite only for moderate and high complexity dyad tiers (moderate or severe dementia with a primary caregiver) | the patient's tier | Payment methodology paper | same |
| RCC residents not eligible for GUIDE respite; caregiver education still available; partnership required from 1 July 2026 | parent in assisted living | CMS FAQ, "Patients and Caregivers" | same |
| Memory care unit residents not eligible as of July 2026 | parent in memory care | CMS FAQ, "Patients and Caregivers" | same |
| Participants may not charge aligned patients for GUIDE services incl. respite | GUIDE services only | CMS FAQ, "Payment Methodology" | same |
| Respite not a Medicare-covered service outside hospice | Original Medicare generally | Overview fact sheet (PDF) | same |
| Hospice inpatient respite: "You may pay 5%" | parent in hospice | Medicare.gov hospice care | same |
| Participant list "last updated October 2026", one application cycle closed early 2024 | Illinois families finding a program | Participant list xlsx (fetched 13 Dec, Last-Modified 24 Nov 2026, header "Last updated October 2026"); CMS FAQ | same |
| Family Caregiver Support Program aim | Illinois caregivers | IDoA program page | same |

Links: the 7 internal guide links (hospice benefit, family caregiver support, PACE, levels of care, Medicare pays, dementia wandering, memory care) all exist on main. The 9 external sources opened today.
Advice a family would act on (rule e): whom to ask (the participating program, the parent's doctor, 1-800-MEDICARE), what to ask a community (assisted living or memory care unit; approved partnership) and what respite is left this year: right for the reader the guide addresses. No recommended additions found.

Quotations checked: 27. Claims scope-checked: 13. Scope defects: 0. Corrections required: 0.
Verdict: holds
