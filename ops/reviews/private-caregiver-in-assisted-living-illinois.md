# Reader review: private-caregiver-in-assisted-living-illinois

Commit 275fdca, branch claude/guide-private-caregiver-assisted-living. Independent reader, 2026-12-13. Clone at /tmp/reader-private-caregiver-in-assisted-living-illinois (unchanged, nothing committed or pushed).

## How it was checked

- `quotecheck.py` output read in full: 14 quotations, 2 FOUND, 12 NOT FOUND, plus 2 short terms not found. All five ftp.ilga.gov pages were UNREADABLE (HTTP 000) for the checker. Every NOT FOUND sits on one of those five pages.
- I fetched all five pages myself with curl. I used the proxy CA bundle plus the repo's `certs/sectigo-public-server-authentication-ca-ov-r40.pem` intermediate, and all five returned HTTP 200. I converted each to text and string-matched every quotation:
  - 295.2030 Establishment Contracts: https://ftp.ilga.gov/JCAR/AdminCode/077/077002950B20300R.html
  - 295.6000 Resident Rights: https://ftp.ilga.gov/JCAR/AdminCode/077/077002950F60000R.html
  - 295.4010 Service Plan: https://ftp.ilga.gov/JCAR/AdminCode/077/077002950D40100R.html
  - 295.2000 Residency Requirements: https://ftp.ilga.gov/JCAR/AdminCode/077/077002950B20000R.html
  - 295.3040 Health Care Worker Background Check: https://ftp.ilga.gov/JCAR/AdminCode/077/077002950C30400R.html
- I refetched the two ilaging.illinois.gov pages (CCP and CCRS) today. Both returned 200.
- **(a) Wording.** All 14 quotations and both short terms are FOUND, word for word, on the cited pages. The only difference is that the guide uses a typographic apostrophe (&rsquo;) where the ILGA HTML has a straight apostrophe. That is the site's house typography, and the checker treats the two as the same. No NEAR MATCH.
- **(d) Links.** The four internal guide links exist on origin/main and return 200 live:
  - /guides/illinois-home-caregiver-background-check/
  - /guides/illinois-assisted-living-involuntary-move-out/
  - /guides/illinois-community-care-program/
  - /guides/assisted-living-quote-checklist-illinois/

  /, /guides/, /sourcing/ and /privacy.html also return 200. All 7 external citation URLs return 200. The descriptions of the linked guides match what those guides say: the IDPH Healthcare Worker Registry that the Department on Aging tells direct hirers to check, the 30-day notice rules, and CCP eligibility.

## Table

| # | Guide's claim | Guide's scope | Source's scope (page and heading) | Result |
|---|---|---|---|---|
| Q1 | "A statement affirming the resident's freedom to receive services from service providers with whom the establishment does not have a contractual arrangement, which may also disclaim liability on the part of the establishment for those services" | Every contract of an Illinois licensed assisted living or shared housing establishment | 295.2030(a)(15), Establishment Contracts: an element every establishment contract "shall include", "in the body or through supporting documents or attachments" | same |
| Q2 | "The right to direct his or her own care and negotiate the terms of his or her own care" | Resident of an IL licensed AL or shared housing establishment; a right not forfeited | 295.6000(a)(6), Resident Rights: "nor shall a resident forfeit any of the following rights" | same |
| Q3 | "The right to exercise free choice in selecting a primary care provider, pharmacy, home health provider, or other service provider and to assume responsibility for any additional costs incurred as a result of such choices." | Same | 295.6000(a)(9). The source sentence continues: "However, an establishment may specify how medications are packaged by a pharmacy if the resident receives administration of medication" | same (the quote ends at a full stop in the source; the medication-packaging carve-out is listed under Recommended additions) |
| Q4 | "Nothing in this Part is meant to limit a resident's right to choose his or her health care provider." | Part 295 residents | 295.6000(b), Resident Rights (Section 75(h) of the Act) | same |
| Q5 | "An establishment shall comply with the Health Care Worker Background Check Act and the Health Care Worker Background Check Code." Guide adds "says only" | The establishment | 295.3040: the whole operative text of the section is that one sentence | same |
| Q6 | "The right to privacy with regard to mail, phone calls, and visitors" | Resident | 295.6000(a)(17) | same |
| Q7 | "A person shall not be accepted for residency if:" | Admission to IL licensed AL or shared housing | 295.2000(c), Residency Requirements | same |
| Q8 | "The person requires the assistance of more than one paid caregiver at any given time with an activity of daily living" | Presented as applying to every prospective resident ("If your parent needs two people at once for any activity of daily living, ask…") | 295.2000(c)(4), limited by 295.2000(g): "Subsections (c)(3), (4), (5), and (9) shall not apply to individuals who are quadriplegic or paraplegic, or individuals with neuro-muscular diseases, such as muscular dystrophy and multiple sclerosis, or other chronic diseases and conditions if the individual is able to communicate their needs and does not require assistance with complex medical problems, and the establishment is able to accommodate the individual's needs." | **SCOPE DEFECT**: correction 1 |
| Q9 | "A resident with a condition listed in subsection (c) shall have their residency terminated in accordance with Section 295.2010." | Presented as applying to every resident with a (c) condition | 295.2000(d), limited by 295.2000(f): "Subsection (d) of this Section shall not apply to terminally ill residents who receive or would qualify for hospice care and such care is coordinated by a hospice program licensed under the Hospice Program Licensing Act or other licensed health care professional employed by a licensed home health agency and the establishment and all parties agree to the continued residency." It is also limited by (g) for (c)(3), (4), (5) and (9) | **SCOPE DEFECT**: correction 2 |
| Q10 | "The establishment shall respect and accept the resident's choices regarding the service plan." | Resident's service plan | 295.4010(a), Service Plan | same |
| Q11 | "The resident, resident's representative or any individual requested by the resident" | Who develops the service plan | 295.4010(b)(1) | same |
| Q12 | "The service plan shall include all support services provided or arranged for by the establishment." | Service plan | 295.4010(h) | same |
| Q13 | "to remain in their homes by providing in-home and community-based services." | IDoA Community Care Program, Illinois | ccp.html, top of the program text ("Established in 1979 by Public Act 81-202…") | same |
| Q14 | "a demonstration project that offers a social model of affordable assisted living in the state of Illinois" | CCRS sites only | comprehensive-care-in-residential-settings.html, heading "Comprehensive Care in Residential Settings" | same |
| T1 | Short term "other service provider" (answer box) | Resident right | 295.6000(a)(9) | same |
| T2 | Short term "paid caregiver"; "The section does not define" it | 295.2000 | 295.2000: no definition in that section | same |
| C1 | Answer: every establishment contract must include the outside-provider freedom statement; the contract may disclaim liability | IL licensed AL and shared housing | 295.2030(a)(15) | same |
| C2 | "Illinois's rules for licensed assisted living and shared housing point towards yes" | IL licensed AL and shared housing (Part 295) | Part 295, Assisted Living and Shared Housing Establishment Code | same (the guide says "licensed assisted living and shared housing" in the same sentence) |
| C3 | "The rules read for this guide do not say what a community may require of an outside caregiver" (could-not-find) | The 5 cited Part 295 sections | Rechecked 2030, 6000, 4010, 2000, 3040 today: none addresses approval, background check, insurance, sign-in, hours or house rules for an outside caregiver | same, holds |
| C4 | The rules are in Part 295 of the Illinois Administrative Code | IL | Title 77, Part 295 | same |
| C5 | "Among the rights a resident does not forfeit" | Resident | 295.6000(a) lead-in | same |
| C6 | Two limits: the cost is the parent's, and the contract may disclaim liability | Resident who chooses an outside provider | 295.6000(a)(9); 295.2030(a)(15) | same |
| C7 | "None of the Part 295 sections cited on this page says whether a community may require…" (could-not-find) | Cited sections | As C3 | same, holds |
| C8 | 295.3040 "does not say whether that reaches a caregiver your family hires" | 295.3040 | The section is one sentence | same, holds |
| C9 | The Department on Aging tells families to check the state registry (linked guide) | A caregiver hired directly | Linked guide on main quotes IDoA: "you should check the IDPH Healthcare Worker Registry…" | same |
| C10 | Resident rights do not say whether a paid caregiver counts as a visitor | 295.6000 | 295.6000: no such statement | same, holds |
| C11 | Advice: "If your parent needs two people at once for any activity of daily living, ask the community how it reads this rule … before you sign" | Every parent | 295.2000(c)(4) with (g) | **SCOPE DEFECT** (part of correction 1) |
| C12 | Move-out guide "covers the notice rules" | Link | Linked guide on main: 30-day written notice | same |
| C13 | Look for the statement in the contract or its attachments | Contract | 295.2030(a): "in the body or through supporting documents or attachments" | same |
| C14 | A written service plan is developed and agreed between the establishment and the resident | Resident | 295.4010(a): "Based on the physician's assessment and establishment evaluation…, a written service plan shall be developed and mutually agreed upon by the establishment and the resident" | same |
| C15 | Parent can ask for you, or the aide, to take part | Resident | 295.4010(b)(1); also 295.6000(a)(4) | same |
| C16 | Rule does not say the plan must list care the family arranges | 295.4010 | 295.4010(h) covers only services "provided or arranged for by the establishment" | same, holds |
| C17 | Resident assumes extra costs, so the aide's pay is on top of community charges | Resident choosing an outside provider | 295.6000(a)(9) | same |
| C18 | CCP page "does not mention assisted living" (could-not-find) | ccp.html | ccp.html refetched today: no occurrence of "assisted living" | same, holds |
| C19 | CCRS sites get care services through CCP | CCRS | CCRS page: "state-assisted care services provided through the Department on Aging's Community Care Program (CCP)" | same |
| C20 | "Neither page says whether the program can serve someone living in another assisted living, or pay for an aide your family has hired" (could-not-find) | Both IDoA pages | Both refetched today: no such statement | same, holds |
| C21 | Senior HelpLine 1-800-252-8966 (711 TRS) | IDoA, Illinois | Both IDoA pages, header: "Senior HelpLine: 1-800-252-8966 (711 TRS)" | same |
| C22 | CCP guide "sets out who qualifies" | Link | Linked guide on main: 60+, $17,500 non-exempt assets, assessed need, Medicaid | same |
| C23 | Ask the community for its policy in writing, as an attachment to the contract | Family before signing | 295.2030(a) (attachments), 295.2030(e) (modifications in writing, signed by both) | same |

## Required corrections

**Correction 1 (SCOPE DEFECT, Q8 and C11).** The guide presents the "more than one paid caregiver" admission bar as applying to every parent. 295.2000(g) says it does not apply to some residents.

- Source sentence, 295.2000(g), Residency Requirements: "Subsections (c)(3), (4), (5), and (9) shall not apply to individuals who are quadriplegic or paraplegic, or individuals with neuro-muscular diseases, such as muscular dystrophy and multiple sclerosis, or other chronic diseases and conditions if the individual is able to communicate their needs and does not require assistance with complex medical problems, and the establishment is able to accommodate the individual's needs."
- Corrected text, added after the Q8 sentence: The same section says this bar "shall not apply to individuals who are quadriplegic or paraplegic, or individuals with neuro-muscular diseases, such as muscular dystrophy and multiple sclerosis, or other chronic diseases and conditions if the individual is able to communicate their needs and does not require assistance with complex medical problems, and the establishment is able to accommodate the individual's needs."
- Corrected advice: If your parent needs two people at once for any activity of daily living, and does not fall under that exception, ask the community how it reads this rule for your parent before you sign. If your parent may fall under the exception, ask the community whether it can accommodate your parent's needs.

**Correction 2 (SCOPE DEFECT, Q9).** The guide presents the termination rule as applying to every resident with a (c) condition. 295.2000(f) exempts some hospice residents, and (g) exempts the residents named in correction 1 from (c)(3), (4), (5) and (9).

- Source sentence, 295.2000(f), Residency Requirements: "Subsection (d) of this Section shall not apply to terminally ill residents who receive or would qualify for hospice care and such care is coordinated by a hospice program licensed under the Hospice Program Licensing Act or other licensed health care professional employed by a licensed home health agency and the establishment and all parties agree to the continued residency."
- Corrected sentence: The same section says: "A resident with a condition listed in subsection (c) shall have their residency terminated in accordance with Section 295.2010." It adds that this does not apply to a terminally ill resident who receives or would qualify for hospice care coordinated by a licensed hospice program or a licensed home health agency, when the establishment and all parties agree to the continued residency, and that the paid-caregiver bar does not apply to the residents listed above.
- The hospice guide (/guides/hospice-in-assisted-living-illinois/) can be linked here.

## Recommended additions (not defects; apply as Improve, verify later)

1. **Medicaid, in "Paying for the aide".**
   - Source: 295.2030(a)(16), Establishment Contracts: every contract must include "A statement that medical assistance under Article V or Article VI of the Illinois Public Aid Code is not available for payment for services provided in an establishment".
   - Scope: every Illinois licensed AL or shared housing contract.
   - Why it matters: the guide sends readers to ask whether CCP (whose eligibility includes enrolling in Medicaid) might pay. The contract itself tells them Medicaid medical assistance does not pay for services in the establishment.
2. **Whom to call if the community refuses the aide.**
   - Source: 295.2030(a)(11): every contract must include "A description of the establishment's complaint resolution process available to residents and notice of the availability of the Department on Aging's Senior Helpline and the Long-Term Care Ombudsman Program for assistance with complaint resolution".
   - Source: 295.6000(a)(18): "The right to uncensored access to the State Ombudsman or his or her designee".
   - Scope: residents of IL licensed AL and shared housing.
3. **Licensed outside professionals for specific care, in "One rule to ask about".**
   - Source: 295.2000(c)(7)–(10): IV therapy, gastrostomy feedings, catheter care and sterile wound care bar admission "unless self-administered or administered by a licensed health care professional" (for (c)(7), "a qualified, licensed health care professional").
   - Source: 295.2000(h): "For the purposes of subsections (c)(7) through (10), a licensed health care professional may not be employed by the owner or operator of the establishment, its parent entity, or any other entity with ownership common to either the owner or operator of the establishment or parent entity, including but not limited to an affiliate of the owner or operator of the establishment."
   - Source: 295.2000(c)(11) is the same for routine insulin injections, without the (h) employer limit.
   - Scope: admission to and residency in IL licensed AL or shared housing. This applies to a family whose outside caregiver is a licensed nurse.
4. **Medication packaging carve-out to the free-choice right (Q3).**
   - Source: 295.6000(a)(9) continues: "However, an establishment may specify how medications are packaged by a pharmacy if the resident receives administration of medication".
   - Scope: residents who receive medication administration from the establishment. It is relevant to the tour question about medications.
5. **Who to contact for CCP.**
   - Source: CCP page, "How Do I Access Services?": "Community Care Program services are coordinated on a community level by local organizations called Care Coordination Units (CCUs) that are part of our Aging Network."
   - Source: CCRS page: "CCP and CCRS services are coordinated on a community level by local organizations called Care Coordination Units (CCUs)".
   - Scope: Illinois CCP and CCRS. Name the local CCU alongside the Senior HelpLine.

Quotations checked: 14. Claims scope-checked: 39. Scope defects: 2. Corrections required: 2.

Verdict: publish-ready after corrections. All 14 quotations are verbatim on the cited Part 295 and IDoA pages (fetched by hand where the checker could not read them), and links and figures hold. The residency section is quoted without its own exceptions in 295.2000(f) and (g), which change the rule for hospice residents and for people with paraplegia, quadriplegia, neuromuscular or other chronic conditions. Corrections 1 and 2 must be applied before this page is published.

Reader: agent in cse_014eaiSbqLyhRzJdp1xNgPcd

Corrections applied: claude/guide-private-caregiver-assisted-living ba7ffa1, 2026-12-13, cse_014eaiSbqLyhRzJdp1xNgPcd (both corrections and all five recommended additions in one commit; quotecheck 23/23 FOUND).

## Reader check 2026-12-13

Commit ba7ffa1, branch claude/guide-private-caregiver-assisted-living. Independent reader; clone at /tmp/reader-private-caregiver-in-assisted-living-illinois, unchanged, nothing committed or pushed. quotecheck.py output read in full: 23 quotations and 2 short terms. It found 3, all on the two ilaging.illinois.gov pages. The other 20 and both short terms were NOT FOUND only because the five ftp.ilga.gov pages were UNREADABLE (HTTP 000). I fetched all five myself today with curl, using the proxy CA bundle and the repo's Sectigo intermediate, and every one returned HTTP 200. Matched against the text of those pages, all 20 quotations and both short terms are FOUND exactly, with their full-stop and colon endings. The only difference is the house typographic apostrophe. 295.2000 was last amended at 48 Ill. Reg. 12026, effective July 29, 2024. The new link /guides/hospice-in-assisted-living-illinois/ is on origin/main and returns 200 live. That guide quotes 295.2000(f) in full. The commit changed only the body sentences below; the answer box, the tour questions and the sources are unchanged.

- "The free-choice right goes on: "However, an establishment may specify how medications are packaged by a pharmacy if the resident receives administration of medication"." | 295.6000(a)(9), Resident Rights: "…as a result of such choices. However, an establishment may specify how medications are packaged by a pharmacy if the resident receives administration of medication;" | same scope (the limit to residents who receive medication administration is inside the quotation)
- "The same section says this bar "shall not apply to individuals who are quadriplegic or paraplegic, … and the establishment is able to accommodate the individual's needs."" | 295.2000(g), Residency Requirements: "Subsections (c)(3), (4), (5), and (9) shall not apply to individuals who are quadriplegic or paraplegic, …, and the establishment is able to accommodate the individual's needs." | same scope ("this bar" is (c)(4), which (g) names; its conditions are quoted in full)
- "The same section says: "A resident with a condition listed in subsection (c) shall have their residency terminated in accordance with Section 295.2010."" | 295.2000(d), Residency Requirements: same words | same scope, now limited by the sentence that follows
- "It adds that this does not apply to a terminally ill resident who receives or would qualify for hospice care coordinated by a licensed hospice program or a licensed home health agency, when the establishment and all parties agree to the continued residency, and that the paid-caregiver bar does not apply to the residents listed above." | 295.2000(f): "Subsection (d) of this Section shall not apply to terminally ill residents who receive or would qualify for hospice care and such care is coordinated by a hospice program licensed under the Hospice Program Licensing Act or other licensed health care professional employed by a licensed home health agency and the establishment and all parties agree to the continued residency." Also 295.2000(g) as above | same scope (the payer, setting and agreement condition are kept; "a licensed home health agency" shortens "licensed health care professional employed by a licensed home health agency" without widening it)
- "The guide to hospice in Illinois assisted living covers the hospice exception." | linked guide on main quotes 295.2000(f) in full and explains the agreement condition | same
- "If your parent needs two people at once for any activity of daily living, and does not fall under that exception, ask the community how it reads this rule for your parent before you sign." | 295.2000(c)(4) with (g) | same scope (correction 1 applied)
- "If your parent may fall under the exception, ask the community whether it can accommodate your parent's needs." | 295.2000(g): "…and the establishment is able to accommodate the individual's needs." | same scope
- "The same list bars admission of a person who needs intravenous therapy or feedings, gastrostomy feedings, certain catheter care or sterile wound care, unless the care is "self-administered or administered by a licensed health care professional" (for intravenous therapy, "a qualified, licensed health care professional")." | 295.2000(c)(7)–(10), under "A person shall not be accepted for residency if:" (c)(9) reads "insertion, sterile irrigation, and replacement of catheter, except for routine maintenance of urinary catheters", which the guide gives as "certain catheter care" | same scope (admission to Illinois licensed AL or shared housing)
- "For those four, the section says "a licensed health care professional may not be employed by the owner or operator of the establishment, its parent entity, or any other entity with ownership common to either the owner or operator of the establishment or parent entity"." | 295.2000(h): "For the purposes of subsections (c)(7) through (10), a licensed health care professional may not be employed by … or parent entity, including but not limited to an affiliate of the owner or operator of the establishment." | same scope ((h) covers exactly the four items; the cut-off "including … affiliate" only gives an example and does not narrow the rule)
- "Routine insulin injections have the same rule, without that limit on the employer." | 295.2000(c)(11): "…unless the injections are self-administered or administered by a licensed health care professional"; (h) names only (c)(7) through (10) | same
- "If the caregiver who helps your parent now is a licensed nurse, ask the community how these rules apply to the care that nurse gives." | 295.2000(c)(7)–(11), (h) | same (advice suited to a family with an outside licensed caregiver)
- "Every contract must also include "A description of the establishment's complaint resolution process … for assistance with complaint resolution"." | 295.2030(a)(11), Establishment Contracts, under "shall include at least the following elements in the body or through supporting documents or attachments" | same scope (every Illinois licensed AL or shared housing contract)
- "If the community refuses the aide after the move, that is where to start." | 295.2030(a)(11), as above | same (a resident's complaint goes through the establishment process, the Senior Helpline or the Ombudsman, as the contract must say)
- "The resident rights include "The right to uncensored access to the State Ombudsman or his or her designee"." | 295.6000(a)(18): "The right to uncensored access to the State Ombudsman or his or her designee, and the right to refuse access to a State Ombudsman or Department reviewer;" | same scope (resident)
- "Every contract must also include "A statement that medical assistance under Article V or Article VI of the Illinois Public Aid Code is not available for payment for services provided in an establishment"." | 295.2030(a)(16), Establishment Contracts, same lead-in | same scope (every contract; the guide claims nothing beyond the required statement and still sends the reader to the Senior HelpLine before counting on CCP)
- "The page says "Community Care Program services are coordinated on a community level by local organizations called Care Coordination Units (CCUs) that are part of our Aging Network", so your local Care Coordination Unit can also be asked." | ccp.html, heading "How Do I Access Services?", same words (checker FOUND) | same scope (Illinois CCP). Optional wording fix, not a defect: the sentence before says "Neither page", so "The page" is unclear and could read "The Community Care Program page".
- Recommended addition (optional, not a defect): the same CCP passage goes on "To find your local CCU, use our map tool" (ccp.html, "How Do I Access Services?"; scope: Illinois CCP). The guide could point the reader to that map, so the reader knows how to find the CCU it names.

Corrections verified

Reader: agent in cse_014eaiSbqLyhRzJdp1xNgPcd
Corrections verified: 2026-12-13, agent in cse_014eaiSbqLyhRzJdp1xNgPcd
