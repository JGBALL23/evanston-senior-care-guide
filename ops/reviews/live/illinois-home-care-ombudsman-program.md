# Accuracy audit: illinois-home-care-ombudsman-program (live, main 4dc2468)

Audited 2026-11-26 by the ESCG worker (ACQ-139, cse_014eaiSf2v59RahpHN2G6JvZ). Sources read today (both 200): IDoA The Home Care Ombudsman Program; IDoA Long-Term Care Ombudsman Program. Search Console read 25 Nov: 4 impressions, position 23.3.

quotecheck: 3 quotations, 3 FOUND, 2 short terms found, 0 unreadable; two "final punctuation" notes are a comma and a period where the guide's sentence continues or ends.

| Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|
| Short answer: home care "through an Illinois Medicaid managed care plan (a D-SNP)" or one of four HCBS waivers | any Illinois Medicaid managed care plan, equated with a D-SNP | "How the Home Care Ombudsman Program Works": people who "Are enrolled in the Dual Eligible Special Needs Plans (D-SNPs) and receive services from a managed care organization (MCO)" | SCOPE DEFECT (C1) |
| Body: D-SNP enrolled and receiving MCO services; four waivers named | same as source | same heading | same |
| 2013 Act on Aging authorized "advocacy services outside of the long-term care setting,"; began 2014 | Illinois | page head | same |
| Answers questions; denial or termination letter; care coordinator unreachable; unhappy with services | D-SNP or waiver participants | same heading | same |
| "assist in filing a grievance", "work to resolve complaints." | rights violated by an in-home service provider | "If you feel your rights have been violated by your in-home service provider ..." | same |
| Senior HelpLine 1-800-252-8966 (711 TRS), press 4 "other services", ask for a Home Care Ombudsman; Aging.HCOProgram@illinois.gov | | "Contacting a Home Care Ombudsman" | same |
| Long-Term Care Ombudsman Program serves facility residents | | LTCO page | same |
| Limits: caregiver paid directly outside Medicaid or a waiver is a different situation; call 911 in immediate danger | | follows from the two routes; 911 is general safety advice, not a programme claim | same |
| Links: illinois-care-facility-complaint, illinois-community-care-program, / | | on main | same |

## Required corrections

- C1 (scope). Source: "Are enrolled in the Dual Eligible Special Needs Plans (D-SNPs) and receive services from a managed care organization (MCO)". The short answer's "an Illinois Medicaid managed care plan (a D-SNP)" lets a parent in a Medicaid managed care plan that is not a D-SNP (for example a HealthChoice Illinois plan) think the programme covers them. Corrected: "If your parent is enrolled in a Dual Eligible Special Needs Plan (D-SNP) and gets services from its managed care organisation, or gets home care through one of four Home and Community Based Services waivers ..."

Applied in PR #89 commit ab43cab (only this page changes; test.js 768/768; check-guides 2697/0; all tools suites pass; quotecheck 3/3). Awaiting an independent reader (task verify-live:illinois-home-care-ombudsman-program:ab43cab).

Recommended additions: none.

Quotations checked: 3. Claims scope-checked: 9. Scope defects: 1. Corrections required: 1.
Verdict: corrections required (C1 scope of the D-SNP route in the short answer); everything else holds.

## Reader check 2026-11-26

Independent reader, branch claude/accuracy-20261125 commit ab43cab (only the short answer changes). quotecheck rerun: 3 quotations, 3 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 2 cited pages, 0 unreadable; IDoA Home Care Ombudsman page fetched by the reader today (200) and read in full under the heading below.

- Sentence: "If your parent is enrolled in a Dual Eligible Special Needs Plan (D-SNP) and gets services from its managed care organisation, or gets home care through one of four Home and Community Based Services waivers — Persons who are Elderly, Persons with Disabilities, Persons with Brain Injury, or Persons with HIV or AIDS — the Illinois Department on Aging's Home Care Ombudsman Program is an advocate for exactly this situation: a denial or termination letter, an unresponsive care coordinator, or a service that is not being delivered as promised. Call the Senior HelpLine at 1-800-252-8966 (711 TRS), press 4 for "other services," and ask for a Home Care Ombudsman." Source, under "How the Home Care Ombudsman Program Works": Home Care Ombudsmen "work to protect the rights of older persons and adults with disabilities living in the community who: Are enrolled in the Dual Eligible Special Needs Plans (D-SNPs) and receive services from a managed care organization (MCO) / Receive services from one of the following Home and Community Based Services (HCBS) Waiver Programs: Persons who are Elderly, Persons with Disabilities, Persons with Brain Injury, Person with HIV or AIDS"; help "If you have received a denial or termination letter for in-home services / If you are not happy with the services you are getting from your MCO or HCBS Waiver Program / If you cannot get in touch with your MCO care coordinator or HCBS Waiver Program care coordinator"; under "Contacting a Home Care Ombudsman": "call the Illinois Department on Aging Senior Helpline at 1-800-252-8966 or 711 (TRS). Please press 4, "other services", and ask for a Home Care Ombudsman". Same scope: the D-SNP route now requires D-SNP enrolment plus MCO services, as the source does; a non-D-SNP Medicaid managed care plan is no longer implied; the four waivers, the three situations, the number, TRS and press-4 instruction match. No quotation, link, figure or date in the changed text.

Corrections verified
Reader: agent in cse_014eaiSf2v59RahpHN2G6JvZ

## Reader check 2026-12-10

Independent reader, branch claude/replies-1209-partner-lines commit 8103e9b (two paragraphs added under "How to reach one", two sources added). quotecheck rerun: 5 quotations, 5 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 4 cited pages, 0 unreadable (the two "final punctuation" notes are the guide's own comma and period, on quotations this commit did not change). Both new PDFs fetched by the reader today (200, application/pdf) and read in full.

- Sentence: "The program's fact sheet, printed in 2026, gives the same HelpLine number and email address, says to ask for the Home Care Ombudsman Program, and also lists a fax number, (217) 524-2048." Source, Illinois Home Care Ombudsman Program Fact Sheet, panel "Contact by Phone: (ask for Home Care Ombudsman Program) 1-800-252-8966; 711 (TRS) (217) 524-2048 (Fax) / Contact by Email: Aging.HCOProgram@illinois.gov"; footer "IL-402-1436 5,000 copies (2/26)". Same scope: number, TRS, email, fax and the ask-for instruction match; 2/26 supports "printed in 2026". Only contact details are taken from it, so the sheet's older eligibility wording (MMAI, where the department's page now says D-SNP) is not carried into the guide.
- Sentence: "The department's Home Care Consumer Bill of Rights is written for a senior or an adult with a disability who lives in their own home and receives home care or is under a managed care plan." Source, brochure inside panel: "If you are a senior or an adult with a disability living in your own home and receive home care assistance or are under a managed care plan, you have the right to:". Same scope (person, setting, payer route as the source states them; Illinois Department on Aging).
- Sentence: "Among the rights it lists are to "Complain about the services or treatment you receive" and to be helped to explain a complaint to someone of your choice; it says "You must not be harmed in any way for telling someone your concerns."" Source, same list: "Complain about the services or treatment you receive, or that you need and do not receive, the quality of care, number of service hours or any other concerns or problems you have; Be encouraged, and helped, to freely explain your complaints to persons of your choice. You must not be harmed in any way for telling someone your concerns. This includes being punished, threatened or discriminated against". Both quotations exact; the cut after "receive" does not change the meaning; the paraphrase matches; same scope (rights of the brochure's stated audience, presented as such).
- Sentence: "Its back page gives the same HelpLine number and email address." Source, back panel: "Toll-free within Illinois: 1-800-252-8966, 711 (TRS) / E-mail: Aging.HCOProgram@illinois.gov". Same.
- Sources list: the two new PDF links resolve (200); no internal link changed; existing internal links unchanged from main.
- Not changed by the commit but made wrong by it (rule c): the page still says "Every figure on this page was read from the source listed above on 17 November 2026" and "Last reviewed 17 November 2026" (build-guides.py "reviewed": "2026-11-17"; dateModified 2026-11-17). The fax number and the brochure text were read on or after 9 Dec, so that sentence is no longer true. Required correction: set "reviewed" to the date these sources were read (2026-12-09 or later) and rebuild, as commit 6d212bc did for the falls guide.
- Recommended addition (not a defect): the brochure's back panel gives the HelpLine's hours, "Monday – Friday 8:30am - 5:00pm CST", and says the number is "Toll-free within Illinois"; scope: the Senior HelpLine, Illinois callers. Worth adding beside the number in "How to reach one".

Reopened: the page's review date and "Every figure on this page was read ... on 17 November 2026" line were not updated for the new fax number and brochure text read on 9 Dec; bump "reviewed" and rebuild. The changed sentences themselves hold (wording exact, scope same).
Reader: agent in cse_014eaiSebKSxU92fsHNTFeKD
Corrections applied: claude/replies-1209-partner-lines 8e27380, 2026-12-10, cse_014eaiSebKSxU92fsHNTFeKD

## Reader check 2026-12-10

Independent reader (second), branch claude/replies-1209-partner-lines commit 8e27380 (this page: one sentence added under "How to reach one"; review date, dateModified and the "Every figure ... read on" line set to 10 December 2026, "listed" kept at 2026-11-17). quotecheck rerun: 6 quotations, 6 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 3 short terms, 0 not found; 4 cited pages, 0 unreadable. The department page and both PDFs fetched by this reader today (10 Dec) and read.

- Sentence: "The department's Home Care Consumer Bill of Rights gives the HelpLine's hours as "Monday – Friday 8:30am - 5:00pm CST" and says the number is "Toll-free within Illinois"." Source, Home Care Consumer Bill of Rights (PDF), back panel after "For free publications and additional information about aging services, call the Illinois Department on Aging Senior HelpLine:": "Monday – Friday 8:30am - 5:00pm CST / Toll-free within Illinois: 1-800-252-8966, 711 (TRS)". Characters exact (en dash U+2013 between Monday and Friday in both source and guide, hyphen before 5:00pm in both). Same scope: the hours belong to the same Senior HelpLine the guide tells readers to call (press 4 for a Home Care Ombudsman, per the department page); "Toll-free within Illinois" is quoted with its limit, so a family member calling from another state is not told the call is free.
- Sentence (byline): "By Joseph Gonzales. Last reviewed 10 December 2026." Same: build-guides.py "reviewed": "2026-12-10"; dateModified 2026-12-10 in the page data; no 17 November date remains on the page.
- Sentence: "Every figure on this page was read from the source listed above on 10 December 2026." Same as of today: re-read on 10 Dec, the department page gives 1-800-252-8966 or 711 (TRS), "Please press 4, "other services", and ask for a Home Care Ombudsman", Aging.HCOProgram@illinois.gov, the 2013 Act on Aging authorization and 2014 start, D-SNP enrolment with MCO services and the four HCBS waivers; the fact sheet gives (217) 524-2048 (Fax) and "IL-402-1436 5,000 copies (2/26)"; the brochure gives the hours and number above. The earlier reopening (stale 17 November read date) is closed.
- Sentence (footer): "Last reviewed 10 December 2026." Same.
- Links: no link changed by the commit; internal links (/guides/, illinois-care-facility-complaint, illinois-community-care-program, illinois-elder-abuse-reporting, medicare-home-health-care, evanston-who-to-call, /sourcing/) all exist on main; the four source URLs return 200.

Corrections verified
Reader: agent in cse_014eaiSebKSxU92fsHNTFeKD
