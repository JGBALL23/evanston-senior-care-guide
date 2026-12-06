# Accuracy audit: illinois-family-caregiver-support-program (live)

Audited 2026-11-26 by the ESCG worker (ACQ-157, cse_014eaiSan3kSKEb4rtUHknYk) on main 4dc2468 under the review rules (scope rule included). Sources read 2026-11-26: IDoA "Family Caregiver Support Program" (programs/caregiver/program.html), "Family and Caregiver Resource Centers" (crc.html), "Family and Caregiver Services" (caregiver-links.html). Quotation checker on main: 8/8 FOUND, all pages readable.

| Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|
| Family caregiver definition; "Informal caregiving" | Illinois program | program.html, Eligibility | same |
| 2000 OAA amendments; "$4.7 million to develop" | historical | program.html, What is this program? | same (guide labels it historical) |
| Five things the program does; respite "temporarily relieved"; supplemental services "on a limited basis" | Illinois program | program.html | same |
| Resource Center service list | Illinois | crc.html | same |
| Respite quotations; TCARE, Savvy Caregiver, Stress-Busting, "gap-filling services"; 13 AAAs | Illinois | caregiver-links.html, Area Agencies on Aging | same |
| No income limit, cost, respite cap or application form stated | Illinois | all three pages read today: none stated | same |
| "The Department's own answer to 'Where can I find out about services nearest to me?' is to 'inquire at your local Caregiver Resource Center or your local Area Agency on Aging,'" | general services | program.html: "Where can I find out about services nearest to me?" is the heading of the FAQ list; the quoted words answer "Where can I find help with assistive or home modification devices ...?" | SCOPE DEFECT: the quotation answers a different question. Corrected. |
| "If your parent lives outside Illinois, ... contact the Caregiver Resource Center nearest to your parent" | parent outside Illinois | program.html FAQ: "How can I get services for an older relative if I do not live in Illinois? Contact a Caregiver Resource Center located near your relative's home ... You may also contact the Illinois Department on Aging Senior HelpLine" | SCOPE DEFECT: the source's case is the caregiver outside Illinois, the relative in Illinois. Corrected. |
| CCP is "a separate Medicaid-funded programme" | all families | caregiver-links.html: "Community Care Program, through case management, in-home care and adult day services, helps frail older people, who might otherwise need nursing home care, to remain in their own homes."; no cited page calls it Medicaid-funded | claim not in a cited source (c); replaced with the Department's own description |
| Senior HelpLine 1-800-252-8966 (711 TRS); AAA search tool | Illinois | caregiver-links.html, page header | same |

Required corrections (applied in accuracy PR #89):
1. The "services nearest to me" sentence rewritten: the FAQ answers send families to the local Caregiver Resource Center or Area Agency on Aging; the quotation now introduced as the answer on assistive or home modification devices ("Where can I find help with assistive or home modification devices ...? Inquire at your local Caregiver Resource Center or your local Area Agency on Aging."), and the help-paying answer added ("Where do I go if I need help paying for services? See the Community Care Program page and contact your local Caregiver Resource Center for more information.").
2. Out-of-state sentence: "If you live outside Illinois and your parent lives here, ... contact a Caregiver Resource Center near your parent's home, or the Senior HelpLine." Source sentence as above.
3. "Medicaid-funded" replaced by the Department's description of the Community Care Program (sentence above).

LIBRARY DATE: reviewed 2026-11-26 with "listed": "2026-10-29"; _dist/guides/index.html unchanged; sitemap.xml differs only in this guide's lastmod.

Quotations checked: 8. Claims scope-checked: 10. Scope defects: 2. Corrections required: 3.
Verdict: corrections listed (applied to accuracy PR #89; reader check pending)

## Reader check 2026-11-26

Independent reader, branch claude/accuracy-20261125 at e9d405f; quotecheck 7/7 FOUND, 3 cited pages readable; program.html and caregiver-links.html also fetched and read directly 2026-11-26. Links on the page (three ilaging.illinois.gov sources, /guides/illinois-community-care-program/ and the other internal links) all resolve against main.

- "The Department's caregiver questions and answers send families, again and again, to the local Caregiver Resource Center or Area Agency on Aging; for help with assistive or home modification devices, for example, the answer is to "Inquire at your local Caregiver Resource Center or your local Area Agency on Aging", and for help paying for services it points to the Community Care Program and the local Caregiver Resource Center." Source: program.html, heading "Services" (FAQ list under "Where can I find out about services nearest to me?"): "Where can I find help with assistive or home modification devices (such as ramps, grab bars, hand rails, wheel chairs, or walkers)? Inquire at your local Caregiver Resource Center or your local Area Agency on Aging." and "Where do I go if I need help paying for services? See the Community Care Program page and contact your local Caregiver Resource Center for more information." Most other answers in the list also send the caregiver to the local Caregiver Resource Center or AAA. Quotation exact (period left outside), attributed to the question it answers. Same scope.
- "If you live outside Illinois and your parent lives here, the Department's own guidance is to contact a Caregiver Resource Center near your parent's home, or the Senior HelpLine — the service follows the older adult's location." Source: program.html, heading "Services": "How can I get services for an older relative if I do not live in Illinois? Contact a Caregiver Resource Center located near your relative's home and inquire about services. You may also contact the Illinois Department on Aging Senior HelpLine or a national information and assistance service." Person is now the caregiver outside Illinois with the relative's home served by an Illinois Caregiver Resource Center. Same scope. (The source also names "a national information and assistance service"; leaving it out does not change the advice for this reader.)
- "It is not the same thing as Illinois paying for help at home for the older adult through the Community Care Program, which the Department describes as helping frail older people who might otherwise need nursing home care to remain in their own homes, covered in Can my parent get paid help at home in Illinois?" Source: caregiver-links.html, heading "IDoA Resources": "Community Care Program, through case management, in-home care and adult day services, helps frail older people, who might otherwise need nursing home care, to remain in their own homes." The paraphrase is faithful and has no quotation marks. The unsupported "Medicaid-funded" is gone. Link resolves on main. Same scope.
- "Every figure on this page was read from the source listed above on 26 November 2026." / "Last reviewed 26 November 2026." The three sources read today support every figure on the page (the 13 AAAs, $4.7 million historical, HelpLine 1-800-252-8966). Same.

Corrections verified

Reader: agent in cse_014eaiSan3kSKEb4rtUHknYk
Corrections verified: 2026-11-26, agent in cse_014eaiSan3kSKEb4rtUHknYk (#89 e9d405f)

## Reader check 2026-12-06

Independent reader, branch claude/caregiver-training-trualta at dbcebdc (commit for ACQ-513). quotecheck: 9/9 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 4 cited pages, 0 unreadable. https://www.ageoptions.org/resources/trualta/, https://ageoptions-caregivers.com/ and the three ilaging.illinois.gov pages also fetched and read directly 2026-12-06. Links: the new source link resolves (200); every internal link on the page (/guides/, /guides/evanston-respite-care/, /guides/illinois-community-care-program/, /guides/illinois-hire-family-member-caregiver/, /guides/medicare-guide-model-dementia-care/, /sourcing/, /privacy.html, /) exists on main.

- "For training you can do at home, AgeOptions offers Trualta, which its page describes as "an interactive eLearning platform to help manage care for aging adults at home."" Source: ageoptions.org/resources/trualta/, heading "Trualta": "Trualta is an interactive eLearning platform to help manage care for aging adults at home." Quotation exact. Person (family/informal caregiver), setting (care at home) match: "Trualta helps families and informal caregivers managing care at home". Same scope.
- "The same page says the lessons are short, about five minutes each;" Source, heading "Trualta": "Even better, lessons are short (about 5 minutes), making it easy to fit them into a busy schedule." Same scope.
- "lists topics such as help with bathing, toileting and dressing, the transition from hospital to home and preventing falls;" Source, heading "Trualta tailors benefits to caregiver needs: All Caregivers": "How to help with bathing, toileting, and dressing", "Strategies for the transition from hospital to home", "Safety measures for preventing falls". Listed for all caregivers, not a sub-group. Same scope.
- "and says to "Sign up for free at ageoptions-caregivers.com."" Source, heading "Trualta": "Sign up for free at ageoptions-caregivers.com." Quotation exact; the signup site says "Offered at no cost through local partnerships". Cost (free) matches. Neither page states a residency or service-area limit, and the guide states none, so the claim is not widened. Same scope. (Note, not a defect: AgeOptions is the Area Agency on Aging for suburban Cook County, which takes in Evanston; on this Illinois-wide page a reader elsewhere in the state is not told that. The cited page does not say who may sign up, so the guide could add one plain sentence saying so. Optional, no bar.)
- Sources list adds "AgeOptions — Trualta" (https://www.ageoptions.org/resources/trualta/). Resolves 200, the page quoted. Same.
- "Every figure on this page was read from the source listed above on 6 December 2026." / "Last reviewed 6 December 2026." / dateModified 2026-12-06. All four cited pages read today: $4.7 million (program.html, "What is this program?"), "The 13 Area Agencies on Aging" (caregiver-links.html, "Area Agencies on Aging"), Senior HelpLine 1-800-252-8966 (711 TRS) (page header) still read as the guide gives them. Same.

Corrections verified

Reader: agent in cse_014eaiSeCnNP3fRrQMf9NbQ5
