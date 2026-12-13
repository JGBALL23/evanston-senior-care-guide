# Reader review: assisted-living-move-in-specials-illinois

Reviewed 13 Dec 2026 by an independent reader, on branch claude/guide-move-in-specials at commit d1706743195b8b2474372f114c00a15dfe294c6a, cloned at /tmp/reader-assisted-living-move-in-specials-illinois. No repository file changed.

## Checker and pages fetched by hand

`quotecheck.py` reported 1/17 FOUND and 16 NOT FOUND. Four cited pages were unreadable (HTTP 000) because ftp.ilga.gov does not send its Sectigo intermediate certificate. I fetched all four myself with curl, using full TLS validation against the proxy CA bundle plus the recorded intermediate `/tmp/loop/ops/certs/sectigo-public-server-authentication-ca-ov-r40.pem`. All four returned HTTP 200:

- 210 ILCS 9/85: (Source: P.A. 91-656, eff. 1-1-01.)
- 210 ILCS 9/90: (Source: P.A. 104-191, eff. 1-1-26.)
- 77 Ill. Adm. Code 295.2030, Establishment Contracts
- 210 ILCS 9/10: definitions

I then compared every quotation with the fetched text, treating curly and straight apostrophes as the same and collapsing whitespace. **All 17 quotations are FOUND word for word.** There are no NEAR MATCH or NOT FOUND items left. I also fetched the IDPH Assisted Living page and the IDoA LTC Ombudsman page (both HTTP 200), and every internal link resolves on origin/main.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q1 | §85 "unless a written service delivery contract is executed … in accordance with Section 90" | Every licensed AL/SH establishment in Illinois | 210 ILCS 9/85 "Contract requirements": "No entity may establish, operate… an establishment in this State unless…" | same |
| Q2 | §90 "in the body or through supporting documents or attachments" | AL/SH contract | 9/90 "Contents of service delivery contract", lead-in | same |
| Q3 | §90 "the base rate to be paid by the resident and a description of the services…" | AL/SH contract | 9/90 item (7) | same |
| Q4 | §90 "the duration of the contract" | AL/SH contract | 9/90 item (6) | same |
| Q5 | §90 "a description of the process through which the contract may be modified, amended, or terminated" | AL/SH contract | 9/90 item (10) | same |
| Q6 | IDPH rule "The amount and purpose of any fee, charge, and deposit" | AL/SH contract | 295.2030(b)(2) "The establishment contract shall also include" (the sentence goes on: "including any fee or charge for any days a resident is absent") | same (truncation keeps the meaning) |
| Q7 | §85 "The resident or the resident's representative shall be given a complete copy…" | Resident or representative of an AL/SH | 9/85 | same |
| Q8 | Rule "Any modifications to the contract shall be made in writing and signed by both parties." | AL/SH contract | 295.2030(e) | same |
| Q9 | Rule "…at least 30 days written notice before the effective date of any change in a fee or charge." | Base rate after the special ends (no change in care needs) | 295.2030(b)(4); the exception for documented changes in service needs follows in the same item and is stated on the page under "Care-level and service charges are separate" | same in this section |
| Q10 | §90 community-fee statement | AL/SH contract | 9/90 item (20), added by P.A. 104-191, eff. 1-1-26 | same |
| Q11 | Rule "The establishment's policy for refunding fees, charges, or deposits" | AL/SH contract | 295.2030(b)(3) | same |
| Q12 | Rule "The contract may be terminated immediately at any time upon agreement of the parties." | AL/SH contract | 295.2030(f) | same |
| Q13 | §90 "a description of any additional services…" | AL/SH contract | 9/90 item (8) | same |
| Q14 | §90 "the fee schedules outlining the cost of any additional services" | AL/SH contract | 9/90 item (9) | same |
| Q15 | Rule exception "A licensee is not required to provide 30 days written notice of increase to a resident whose service needs change, as documented in the resident's service plan" → "a higher care charge can start without that 30-day notice" | Parent whose documented needs change | 295.2030(b)(4) | same. The guide's "care charge" is a subset of "increase" and not wrong. |
| Q16 | Rule contract item: complaint process plus notice of Senior Helpline and LTC Ombudsman | AL/SH contract, attributed to IDPH's rule (not §90) | 295.2030(a)(11). §90(11) names only the Senior Helpline, and the guide correctly attributes the Ombudsman wording to the rule | same |
| Q17 | IDoA serves "Individuals and families who are considering long-term care facility placement…" → "you can ask before you sign" | Prospective AL resident's family | IDoA LTCOP page, "The Services Provided are Free of Charge". The page says "long-term care facility" without defining it, but Ombudsman coverage of AL contracts is confirmed by 295.2030(a)(11) and 9/90(18) | same |
| R1 | Short answer: the contract must state "at least 30 days' written notice before a fee or charge changes" | Stated as covering every fee or charge change for every resident | 295.2030(b)(4): the same item says "A licensee is not required to provide 30 days written notice of increase to a resident whose service needs change, as documented in the resident's service plan" | **SCOPE DEFECT**. Corrected sentence below. |
| R2 | Short answer list (base rate and services, additional-service fee schedules, community fee and refundability, refund policy) | Licensed AL/SH | 9/90(7),(9),(20); 295.2030(b)(3) | same |
| R3 | "Nothing in the Illinois rules read for this guide mentions move-in specials, discounts or promotions" | §90 and 295.2030 | Searched all four ILGA texts for special/discount/promotion/incentive: no match | same |
| R4 | §90 "reads as amended by Public Act 104-191, effective 1 January 2026" | — | 9/90 source note "P.A. 104-191, eff. 1-1-26" | same |
| R5 | The Act's definitions leave out nursing homes under the NHCA and supportive living facilities; a life care community is covered only for the part licensed as AL | Setting | 9/10 exclusions (2), (12), (9) | same |
| R6 | "IDPH's Division of Assisted Living is responsible for their licensing and surveys" | AL/SH | IDPH Assisted Living page: "responsible for all state licensure and survey processes for Assisted Living and Shared Housing establishments" | same |
| R7 | "The Long-Term Care Ombudsman Program is free" | — | IDoA heading "The Services Provided are Free of Charge" | same |
| R8 | Senior HelpLine 1-800-252-8966 (711 TRS) | Illinois | IDoA page header "Senior HelpLine: 1-800-252-8966 (711 TRS)"; "How to contact an Ombudsman: Call the Illinois Department on Aging Senior Helpline" | same |
| R9 | IDPH page links a complaint form online and as PDF | — | IDPH Assisted Living, Forms: "Complaint Form (PDF) / Complaint Form (Online)" | same |
| R10 | How your parent can end the contract otherwise is part of the process §90 requires the contract to describe | AL/SH | 9/90(10) (and (17) termination criteria) | same |
| R11 | "The law does not say whether a community fee must be refundable… It requires the contract to say." | AL/SH | 9/90(20) requires disclosure only | same |
| R12 | "The rule does not say whether a discount ending on a date already written in the contract counts as a change that needs that notice" | — | 295.2030(b)(4) is silent on this | same |
| R13 | Links: /, /guides/, /sourcing/, /#assessment, rate-increase, involuntary-move-out, quote-checklist, cost, care-facility-complaint guides, /downloads/senior-living-tour-checklist.pdf | — | All present on origin/main (_dist); the guide titles match the descriptions in the link text | same |
| R14 | Review date 13 Dec 2026; figures read that day | — | Sources as read today, 13 Dec 2026, match | same |

## Required corrections

1. **SCOPE DEFECT, Short answer.** The current text reads "…the refund policy for fees, charges and deposits, and at least 30 days' written notice before a fee or charge changes."
   Change it to: "…the refund policy for fees, charges and deposits, and at least 30 days' written notice before a fee or charge changes, except for an increase to a resident whose service needs change, as documented in the resident's service plan."
   Source sentence: 77 Ill. Adm. Code 295.2030(b)(4), Section 295.2030 Establishment Contracts: "The establishment's responsibility to provide at least 30 days written notice before the effective date of any change in a fee or charge. A licensee is not required to provide 30 days written notice of increase to a resident whose service needs change, as documented in the resident's service plan".

## Recommended additions (not defects; apply like a correction)

- **Absence days (the tour question about going into hospital).** 295.2030(b)(2): "The amount and purpose of any fee, charge, and deposit, including any fee or charge for any days a resident is absent from the establishment". Scope: every AL/SH contract. Suggestion: quote the full item so families ask what the special and the rent do during a hospital stay.
- **Automatic renewal (duration).** 295.2030(e): "Establishment contracts may be automatically renewed from year to year." Scope: every AL/SH contract. This bears on the guide's 12-month comparison and on when the post-special rate applies.
- **Payer.** 210 ILCS 9/90(16): the contract must include "a statement that medical assistance under Article V or Article VI of the Illinois Public Aid Code is not available for payment for services provided in an establishment, excluding contracts executed with residents residing in licensed establishments participating in the Department on Aging's Comprehensive Care in Residential Settings Demonstration Project". Scope: licensed AL/SH, with that demonstration-project exception. A family weighing a discount should know that Medicaid will not pick up the full rate after the special ends. The guide could point to the cost guide's "If paying privately is not realistic" section, which covers supportive living.

Quotations checked: 17. Claims scope-checked: 31. Scope defects: 1. Corrections required: 1.

Verdict: publish-ready after corrections. One scope defect: the short answer states the 30-day notice rule without the rule's own exception for documented changes in service needs. All 17 quotations were verified word for word against the cited pages.
Reader: agent in cse_014eaiSarXdSyiqArPLpNddC
Corrections applied: claude/guide-move-in-specials aa3bf46, 2026-12-13, cse_014eaiSarXdSyiqArPLpNddC (correction 1 and the three recommended additions, one commit)

## Reader check 2026-12-13

Commit aa3bf463 on claude/guide-move-in-specials, read in a fresh clone. quotecheck: 20 quotations, 1 FOUND, 19 NOT FOUND, all 19 on the four ftp.ilga.gov pages it could not read (HTTP 000, TLS). I fetched those four pages myself today (210 ILCS 9/85, 9/90, 9/10; 77 Ill. Adm. Code 295.2030), and all 19 appear there word for word. Only the curly-versus-straight apostrophe differs. The new link /guides/assisted-living-cost-illinois/ exists on main and has the heading "If paying privately is not realistic". No file in the repository was changed.

- Short answer: "...and at least 30 days' written notice before a fee or charge changes, except for an increase to a resident whose service needs change, as documented in the resident's service plan." Source: 77 IAC 295.2030(b)(4), under "Section 295.2030 Establishment Contracts" ("The establishment shall also include:"): "The establishment's responsibility to provide at least 30 days written notice before the effective date of any change in a fee or charge. A licensee is not required to provide 30 days written notice of increase to a resident whose service needs change, as documented in the resident's service plan". Same scope: a licensed Illinois AL/SH establishment's contract, and the exception covers increases only.
- "Plan for who pays the full rate. Section 90 requires the contract to include "a statement that medical assistance ... Comprehensive Care in Residential Settings Demonstration Project"." Source: 210 ILCS 9/90(16), "Sec. 90. Contents of service delivery contract.", quoted word for word. Same scope.
- "Outside that project, Medicaid will not take over the bill when the special ends." Source: the same 9/90(16) item, which says "not available for payment for services provided in an establishment", meaning one licensed under the Act. Supportive living facilities are excluded from that definition by 210 ILCS 9/10 ("A supportive living facility as described in Section 5-5.01a of the Illinois Public Aid Code"), and HFS says the Supportive Living Program is paid "under Medicaid". SCOPE DEFECT: this sentence drops the setting limit ("in an establishment") and so reads as if Medicaid never takes over an assisted living bill. Correct it to: "Outside that project, Medicaid will not take over the bill at a licensed assisted living or shared housing establishment when the special ends; Illinois's Medicaid option is a supportive living facility, which works under other rules." Source for the second clause: HFS, Illinois Supportive Living Program (https://hfs.illinois.gov/medicalprograms/slf.html): "Illinois developed the Supportive Living Program (SLP) as an alternative to nursing home care for low-income older persons and persons with physical disabilities under Medicaid." Cite that page in the guide's sources.
- "...How much does assisted living cost in Illinois? has a section on what to look at if paying privately is not realistic." The link is on main and the section heading matches. Same scope.
- "The same rule requires the contract to state "The amount and purpose of any fee, charge, and deposit, including any fee or charge for any days a resident is absent from the establishment". If your parent goes into hospital during the discounted months, ask what is charged for those days and whether the special still runs." Source: 77 IAC 295.2030(b)(2), same heading. Same scope: "the same rule" points back to the IDPH rule named in the paragraph before the question list, and the advice stays within what the contract must state.
- "IDPH's rule says: "Establishment contracts may be automatically renewed from year to year." Ask how long the first contract runs, whether it renews automatically, and what rate applies when it does." Source: 77 IAC 295.2030(e), same heading. Same scope.

Quotations checked: 20. Claims scope-checked: 6. Scope defects: 1. Corrections required: 1.
Reopened: the Medicaid sentence ("Outside that project, Medicaid will not take over the bill when the special ends.") drops the source's "in an establishment" limit; it must name the licensed assisted living or shared housing establishment and say that supportive living is the Illinois Medicaid option (HFS SLP page)
Corrections applied: claude/guide-move-in-specials a39cee5, 2026-12-13, cse_014eaiSarXdSyiqArPLpNddC (reopened Medicaid sentence)

## Reader check 2026-12-13 (commit a39cee5)

Read in a fresh clone of claude/guide-move-in-specials at a39cee5f, /tmp/reader-assisted-living-move-in-specials-illinois-check2. No file in the repository was changed. quotecheck gave 20 quotations: 1 FOUND and 19 NOT FOUND, with 0 NEAR MATCH. All 19 NOT FOUND quotations come from the four ftp.ilga.gov pages the checker could not read (HTTP 000, TLS). I fetched those four pages myself today with full TLS validation, using the proxy CA plus the recorded Sectigo intermediate, and all returned HTTP 200: 210 ILCS 9/85, 9/90 (Source: P.A. 104-191, eff. 1-1-26), 9/10, and 77 IAC 295.2030. All 19 quotations appear there word for word. The only difference is curly versus straight apostrophes. I also read the HFS Supportive Living Program page (HTTP 200) and the checker read it too.

- Changed sentence: "Outside that project, Medicaid will not take over the bill at a licensed assisted living or shared housing establishment when the special ends; Illinois's Medicaid option is a supportive living facility, which works under other rules."
  - Source for the first clause: 210 ILCS 9/90(16), "Sec. 90. Contents of service delivery contract.": "a statement that medical assistance under Article V or Article VI of the Illinois Public Aid Code is not available for payment for services provided in an establishment, excluding contracts executed with residents residing in licensed establishments participating in the Department on Aging's Comprehensive Care in Residential Settings Demonstration Project". Under 9/10 an "establishment" is one licensed as assisted living or shared housing, and 9/10 exclusion (12) leaves out "A supportive living facility as described in Section 5-5.01a of the Illinois Public Aid Code". Same scope: the payer is Medicaid, the setting is a licensed AL/SH establishment, the place is Illinois, and the project exception is kept.
  - Source for the second clause: HFS, "Illinois Supportive Living Program": "Illinois developed the Supportive Living Program (SLP) as an alternative to nursing home care for low-income older persons and persons with physical disabilities under Medicaid." Same scope: Illinois and Medicaid. The guide states no eligibility rule and says the program "works under other rules". The next sentence links to the cost guide, whose section "If paying privately is not realistic" is on main and gives the age, disability and income conditions.
  - Recommended addition, not a defect: the same HFS page says "The resident is responsible for paying the cost of room and board at the facility." Its scope is SLP residents. The clause could say that SLP is for low-income older persons and persons with physical disabilities, and that the resident still pays room and board.
- Sources list: the new entry "Illinois HFS — Supportive Living Program" (https://hfs.illinois.gov/medicalprograms/slf.html) returns HTTP 200 and supports the clause above. Same scope.
- Unchanged sentence in the same paragraph, quoting 9/90(16): checked again, word for word. Its link to /guides/assisted-living-cost-illinois/ is present on main.

Quotations checked: 20. Claims scope-checked: 3. Scope defects: 0. Corrections required: 0.
Corrections verified
Reader: agent in cse_014eaiSarXdSyiqArPLpNddC
Corrections verified: 2026-12-13, independent automated reader (agent in cse_014eaiSarXdSyiqArPLpNddC), commits aa3bf46 and a39cee5
