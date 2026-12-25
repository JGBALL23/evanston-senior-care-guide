# Reader review: assisted-living-hospital-stay-charges-illinois

Reviewed 25 December 2026. Branch claude/assisted-living-hospital-stay-charges-20261225, commit be4d092, clone at /tmp/reader-assisted-living-hospital-stay-charges-illinois. No repository file was changed.

## How this was checked

- Checker: `python3 /tmp/loop/ops/quotecheck.py --site /tmp/reader-assisted-living-hospital-stay-charges-illinois --slug assisted-living-hospital-stay-charges-illinois`. Result: 17 quotations, 17 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 5 cited pages, 0 unreadable. I read the whole output.
- I fetched all five cited pages myself on 25 December 2026 and read each one in full: 77 IAC 295.2030, 210 ILCS 9/80, 89 IAC 146.225, 146.240 and 146.255.
- I also read these pages, which the guide does not cite:
  - 210 ILCS 9/90, the Act's contract contents section.
  - All 59 sections of 77 IAC Part 295, from the ILGA file repository. I searched them for "absen" and "hospitali". The only absence charge rule is in 295.2030(b)(2).
  - P.A. 104-191, to check the "Since 1 January 2026" date. Subsection 80(g) is underlined in the Act as new text, and the Act says "This Act takes effect January 1, 2026."
- Links: every internal link resolves on origin/main. I checked the four related guides, /sourcing/, /privacy.html, the #levels, #cost, #paying-nav, #tour, #assessment and #about anchors on the home page, and #main on the page itself. All five external source links return HTTP 200.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q1 | Contract must state "any fee or charge for any days a resident is absent from the establishment" (short answer) | Licensed Illinois assisted living or shared housing establishment | 77 IAC 295.2030(b)(2), "Establishment Contracts"; Part 295 is the Assisted Living and Shared Housing Establishment Code | same |
| Q2 | "The amount and purpose of any fee, charge, and deposit, including any fee or charge for any days a resident is absent from the establishment" | Licensed AL / shared housing, Illinois | 295.2030(b)(2) | same |
| Q3 | "The establishment's policy for refunding fees, charges, or deposits" | Licensed AL / shared housing | 295.2030(b)(3) | same |
| Q4 | "A copy of the establishment contract shall be given to the resident or the resident's representative." | Licensed AL / shared housing; resident or representative | 295.2030(c) | same |
| Q5 | "The establishment's responsibility to provide at least 30 days written notice before the effective date of any change in a fee or charge." | Not stated in the sentence; under the heading "If the care your parent needs changes after the hospital", which comes before the Supportive Living section | 295.2030(b)(4): licensed AL / shared housing only | Holds as quoted. The scope problem is in the advice drawn from it: see C6 |
| Q6 | "A licensee is not required to provide 30 days written notice of increase to a resident whose service needs change, as documented in the resident's service plan" | As Q5 | 295.2030(b)(4), licensed AL / shared housing | Holds as quoted. See C6 |
| Q7 | 80(g)(1), on a hospitalized resident and an emergency termination | Establishments under the Assisted Living and Shared Housing Act; emergency terminations; since 1 Jan 2026 | 210 ILCS 9/80(g): "may not initiate a termination of residency due to an emergency situation if the establishment is able to safely care for the resident and (1)…"; added by P.A. 104-191, eff. 1-1-26 | same |
| Q8 | "failure to readmit the resident following hospitalization, other medical leave of absence, or other absence" | Establishment under the Act; the Department is IDPH; a hearing dispute | 9/80(h), where the hearing is the "request for hearings" | same |
| Q9 | "shall order the immediate readmission of the resident to the establishment unless a condition which would have allowed transfer or discharge develops within that time frame." | As Q8 | 9/80(h) | same |
| Q10 | 146.225(f), on 30 days per State fiscal year and room and board | Medicaid resident of a Supportive Living facility; the guide adds "That rule is for Medicaid residents" | 89 IAC 146.225, "Reimbursement for Medicaid Residents", (f) | same |
| Q11 | "The day a resident is transferred to the hospital is the first day of the temporary absence." | SLP Medicaid absence count | 146.225(f)(1) | same |
| Q12 | "The day before resident returns to the SLP is the last day of the temporary absence." | SLP Medicaid absence count | 146.225(f)(3) | same |
| Q13 | "By agreement between the SLP and a resident, an SLP may continue to hold an apartment when a resident has exceeded the 30 days payable by the Department." | SLP | 146.225(f)(5) | same |
| Q14 | "The Department does not pay for temporary absence due to admission to a long-term care facility." | SLP; parent moves from hospital to nursing home | 146.225(f)(4) | same |
| Q15 | "An SLP may choose to hold an apartment while a resident is in a long-term care facility." | SLP | 146.225(f)(4) | same |
| Q16 | "The SLF's policy regarding temporary absences from the facility, including absences due to a resident's admission to a nursing facility" | Every Supportive Living resident contract | 89 IAC 146.240(b)(8), "Resident Contract": every resident | same |
| Q17 | "A temporary absence shall not be considered a basis for an involuntary discharge of a Medicaid-eligible resident until the Department has stopped payment pursuant to Section 146.225(f)." | SLF discharge; the quotation names Medicaid-eligible residents | 89 IAC 146.255(d)(7), "Discharge" | same |
| C1 | Short answer, first sentence: "In a licensed assisted living, the contract decides; in Supportive Living, a 30-day rule applies." | Every Supportive Living resident | 146.225(f): payment for a "Medicaid resident's temporary absence" only | **SCOPE DEFECT** (payer). Corrected: "In a licensed assisted living, the contract decides; in Supportive Living, a 30-day Medicaid rule applies to residents whose stay Medicaid pays for." |
| C2 | "the rules read for this guide do not set a charge for days away" | Licensed AL / shared housing | Part 295 (all 59 sections) and 210 ILCS 9/90: only 295.2030(b)(2) mentions absence, and it requires disclosure, not an amount | same (holds today) |
| C3 | Licensed AL and shared housing follow Part 295 | Illinois licensed establishments | Part 295, "Assisted Living and Shared Housing Establishment Code" | same |
| C4 | The rule "does not say what the charge must be, or that any part of the monthly rate stops" | Licensed AL | 295.2030(b) | same |
| C5 | Advice: ask for a copy of the contract and for the community's answer on hospital days in writing | Family of a licensed AL resident | 295.2030(c) | same |
| C6 | "So if your parent comes back needing more help, a higher charge for that help can start without the 30 days' notice, as long as the change in needs is documented in the service plan. Ask to see the updated service plan before you agree to a new rate." | Every reader. The heading and the sentence do not name the setting, and the section sits outside the licensed-AL section, ahead of the Supportive Living section | 295.2030(b)(4): licensed AL / shared housing only. For Supportive Living, 146.225(b): the Department's rate "shall constitute the full and complete charge for services rendered. Additional payment, other than patient credits authorized by the Department, may not be accepted." | **SCOPE DEFECT** (setting). Corrected: see correction 2 |
| C7 | "Since 1 January 2026" for 80(g) | Licensed establishments | P.A. 104-191 underlines 80(g) as new; "This Act takes effect January 1, 2026." | same |
| C8 | The Department in 80(h) is the Illinois Department of Public Health | Licensed establishments | 210 ILCS 9, Department of Public Health | same |
| C9 | Supportive Living facilities are certified by HFS under 89 IAC Part 146, not licensed as assisted living | Illinois SLF | Part 146 (Department of Healthcare and Family Services); 146.255(d)(4) speaks of "certification" | same |
| C10 | "That rule is for Medicaid residents; it does not say what a resident who pays privately is charged." | Private-pay SLF resident | 146.225 covers Medicaid residents only | same (the gap is stated plainly) |
| C11 | "30 days a year". Appears in the H2 "In Supportive Living: Medicaid pays for up to 30 days a year", the meta and JSON-LD description "In Supportive Living, Medicaid pays up to 30 days a year.", and the related-guide blurb "Supportive Living's 30 days a year" on two other guides | Any year; the blurb also names no payer | 146.225(f): "up to 30 days per State fiscal year during a Medicaid resident's temporary absence" | **SCOPE DEFECT** (year; payer in the blurb). Corrected: see correction 3 |
| C12 | The facility then discharges the resident from the Department's database | SLP, nursing home admission | 146.225(f)(4) | same |
| C13 | Ask list: "In Supportive Living: how many of the 30 days has my parent already used, and what is the facility's policy if the stay runs longer or ends in a nursing home?" | Every Supportive Living resident; any year | 146.225(f): Medicaid residents, per State fiscal year. 146.240(b)(8): the policy question applies to every resident | **SCOPE DEFECT** (payer, year). Corrected: see correction 4 |
| C14 | Ask list: "If my parent will need more help on return, what will it cost, and may we see the updated service plan?" | Every reader | 295.2030(b)(4): licensed AL. For a Medicaid SLF resident, 146.225(b) bars additional payment for services | **SCOPE DEFECT** (setting). Corrected: see correction 5 |
| C15 | 80(g) applies to terminations "for an emergency" | Licensed establishments | 9/80(g) "due to an emergency situation" | same |
| C16 | Pointer: going from hospital to a nursing home for a short stay, the nursing home bed-hold guide "covers the other direction" | Parent admitted to a nursing home | That guide covers nursing home residents who go into hospital | same (worded loosely, but the pointer is accurate) |
| C17 | Links | All | origin/main: every internal path and anchor resolves; the five ILGA pages return 200 | same |
| C18 | "Every figure on this page was read from the source listed above on 25 December 2026." | All | Checked against the sources as they read on 25 December 2026; figures unchanged | same |

## Required corrections

1. **Short answer, first sentence (C1).** Change it to: "In a licensed assisted living, the contract decides; in Supportive Living, a 30-day Medicaid rule applies to residents whose stay Medicaid pays for."
   - Source: 89 IAC 146.225 "Reimbursement for Medicaid Residents" (f): "Payment shall be made by the Department for up to 30 days per State fiscal year during a Medicaid resident's temporary absence from the SLP when the absence is due to situations such as hospitalizations or vacations."

2. **"If the care your parent needs changes after the hospital" (C6).**
   - Name the setting in the sentences. Suggested text: "In a licensed assisted living or shared housing establishment, the contract must also state "The establishment's responsibility to provide at least 30 days written notice before the effective date of any change in a fee or charge." … So if your parent lives in a licensed assisted living and comes back needing more help, a higher charge for that help can start without the 30 days' notice, as long as the change in needs is documented in the service plan."
   - Then state the Supportive Living rule plainly, from the source already cited: "In Supportive Living, the rule for Medicaid residents is different: "The payment rate received by the SLP from the Department for services provided in accordance with Section 146.230 shall constitute the full and complete charge for services rendered. Additional payment, other than patient credits authorized by the Department, may not be accepted.""
   - Optionally rename the heading to "If the care your parent needs changes after the hospital (licensed assisted living)".
   - Sources: 77 IAC 295.2030(b)(4), quoted above; 89 IAC 146.225(b), "Reimbursement for Medicaid Residents", quoted above.

3. **"30 days a year" (C11).** Change the following:
   - H2: "In Supportive Living: Medicaid pays for up to 30 days per State fiscal year".
   - Meta and JSON-LD description (build-guides.py "desc"): "In Supportive Living, Medicaid pays up to 30 days per State fiscal year of a Medicaid resident's absence."
   - Related-guide blurb (build-guides.py, near line 34122), now showing on assisted-living-move-in-specials-illinois and illinois-nursing-home-bed-hold-hospitalization: "What the contract must say about days away, and Supportive Living's 30 Medicaid-paid days per State fiscal year."
   - Source: 146.225(f), "up to 30 days per State fiscal year during a Medicaid resident's temporary absence".

4. **Ask list, third item (C13).** Change it to: "In Supportive Living: what is the facility's policy if the stay runs longer or ends in a nursing home? If Medicaid pays for your parent, how many of the 30 days this State fiscal year has your parent already used?"
   - Sources: 146.225(f), quoted above; 146.240(b)(8), "The SLF's policy regarding temporary absences from the facility, including absences due to a resident's admission to a nursing facility", which applies to every resident contract.

5. **Ask list, fourth item (C14).** Change it to: "In a licensed assisted living: if my parent will need more help on return, what will it cost, and may we see the updated service plan?"
   - Sources: 295.2030(b)(4), quoted above, which applies to licensed establishments; 146.225(b), quoted above, which bars additional payment for a Medicaid SLF resident's services.

## Recommended additions

These are not defects and do not bar publish-ready. They are applied like corrections and verified by a later session.

- **Supportive Living discharge notice and appeal.** This is for a parent whose absence runs past the facility's policy, and it applies to every SLF resident. Source: 89 IAC 146.255 "Discharge", (b):
  - "The SLF shall provide a resident with a 30-day written notice of proposed involuntary discharge unless such a delay might jeopardize the health, safety, and well-being of the resident or others."
  - The required notice text: "You may file a request for a hearing with the Department within ten days after receiving this notice."
  - Suggested addition after the Q17 paragraph: if the facility gives notice because of the absence, the resident has ten days after receiving it to request a hearing with HFS.
- **Why a licensed assisted living has no Medicaid-paid hospital days.** This applies to licensed establishments. Source: 77 IAC 295.2030(a)(16), with the same text in 210 ILCS 9/90(16): the contract must include "A statement that medical assistance under Article V or Article VI of the Illinois Public Aid Code is not available for payment for services provided in an establishment". This tells a private-pay family that nothing outside the contract will cover the held apartment.

Quotations checked: 17. Claims scope-checked: 35. Scope defects: 5. Corrections required: 5.

Verdict: publish-ready after corrections (all 17 quotations are FOUND and every link resolves, but there are five open scope defects. Two pieces of Supportive Living advice are not limited to Medicaid residents or to the State fiscal year. Two pieces of licensed assisted living advice, on the 30-day notice and charges for more help, are not limited to licensed establishments. Corrections 1-5 close them.)
Reader: agent in cse_014eaiSakfuHKZFisxb8Zw6S
Corrections applied: claude/assisted-living-hospital-stay-charges-20261225 9892be3, 2026-12-25, cse_014eaiSakfuHKZFisxb8Zw6S (corrections 1 to 5; recommended additions not applied)

## Reader check 2026-12-25

Checked commit 9892be3 on claude/assisted-living-hospital-stay-charges-20261225 in a fresh clone at /tmp/reader-assisted-living-hospital-stay-charges-illinois. I changed no repository file. Checker result: 19 quotations, 19 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 5 cited pages, 0 unreadable. I read the whole output. I fetched 89 IAC 146.225, 146.240, 146.255, 77 IAC 295.2030 and 210 ILCS 9/80 myself today, and all returned HTTP 200. The commit adds no links. Every internal link on the page resolves on origin/main.

- **Meta, og and JSON-LD description**: "In Supportive Living, Medicaid pays up to 30 days per fiscal year."
  - Source: 89 IAC 146.225 "Reimbursement for Medicaid Residents" (f): "up to 30 days per State fiscal year during a Medicaid resident's temporary absence".
  - Still wrong. The year is not named. "per fiscal year" drops "State", so a reader cannot tell whose fiscal year it is (the facility's, or Illinois's, which runs 1 July to 30 June). Correction 3 asked for "per State fiscal year". Fix: "In Supportive Living, Medicaid pays up to 30 days per State fiscal year of a Medicaid resident's absence."
- **Short answer**: "In a licensed assisted living, the contract decides; for a Medicaid resident in Supportive Living, a 30-day rule applies."
  - Source: 146.225 "Reimbursement for Medicaid Residents" (f), quoted above.
  - Same scope.
- **Section "If the care your parent needs changes after the hospital", first sentence**: "In a licensed assisted living or shared housing establishment, the contract must also state "The establishment's responsibility to provide at least 30 days written notice before the effective date of any change in a fee or charge.""
  - Source: 77 IAC 295.2030 "Establishment Contracts" (b)(4), in the Assisted Living and Shared Housing Establishment Code.
  - Same scope. The next two sentences of the paragraph, on (b)(4)'s exception and the service plan, now sit inside that licensed-establishment scope.
- **New paragraph, first sentence**: "That 30-day rule is in Part 295 and covers licensed assisted living and shared housing."
  - Source: Part 295, "Assisted Living and Shared Housing Establishment Code".
  - Same scope. Optional clarity fix: write "That 30-day notice rule", because the short answer also calls the Supportive Living absence rule "a 30-day rule".
- **New paragraph, second sentence**: "For a Medicaid resident of a Supportive Living facility, HFS's rule says the payment rate the facility receives from the Department for services "shall constitute the full and complete charge for services rendered", and "Additional payment, other than patient credits authorized by the Department, may not be accepted.""
  - Source: 146.225 "Reimbursement for Medicaid Residents" (b): "The payment rate received by the SLP from the Department for services provided in accordance with Section 146.230 shall constitute the full and complete charge for services rendered. Additional payment, other than patient credits authorized by the Department, may not be accepted."
  - Both quotations are FOUND, and the Medicaid scope matches.
  - Still wrong under rule (b): the section now covers licensed establishments and Medicaid Supportive Living residents, but it does not say plainly that neither rule covers a Supportive Living resident who pays privately. Fix: add "Neither rule covers a Supportive Living resident who pays privately; for them, the contract's "Arrangements for payment" sets what is charged."
  - Source for the fix: 89 IAC 146.240 "Resident Contract" (b)(2), "Arrangements for payment", which applies to every SLF resident contract.
- **H2**: "In Supportive Living: Medicaid pays for up to 30 days per State fiscal year"
  - Source: 146.225(f), quoted above.
  - Same scope.
- **Ask list, third item**: "In Supportive Living, if Medicaid pays: how many of the 30 days has my parent already used this State fiscal year, and what is the facility's policy if the stay runs longer or ends in a nursing home?"
  - Sources: 146.225(f), quoted above; 146.240 "Resident Contract" (b)(8), "The SLF's policy regarding temporary absences from the facility, including absences due to a resident's admission to a nursing facility".
  - Same scope. The policy question applies to every resident, and the wording lets a private payer still ask it.
- **Ask list, fourth item**: "In a licensed assisted living: if my parent will need more help on return, what will it cost, and may we see the updated service plan?"
  - Source: 295.2030(b)(4), quoted above.
  - Same scope.
- **Related-guide blurb**: "What the contract must say about days away, and the Medicaid 30 days per fiscal year in Supportive Living."
  - It appears on assisted-living-move-in-specials-illinois, illinois-nursing-home-bed-hold-hospitalization and the /guides/ index.
  - Source: 146.225(f), quoted above.
  - Still wrong, for the same reason as the description. Fix: "per State fiscal year".
- **Recommended additions** (146.255(b) notice and appeal; 295.2030(a)(16)) were not applied. They remain open for a later session and do not bar publish-ready.

Reopened: "per fiscal year" in the meta/og/JSON-LD description and in the related-guide blurb on three pages must read "per State fiscal year" (146.225(f)). The new 146.225(b) paragraph must also say plainly that neither the Part 295 notice rule nor 146.225(b) covers a Supportive Living resident who pays privately, whose charges are set by the contract's "Arrangements for payment" (146.240(b)(2)).
Reader: agent in cse_014eaiSakfuHKZFisxb8Zw6S
Corrections applied: 0c60254, 2026-12-25, cse_014eaiSakfuHKZFisxb8Zw6S (both reopened points)

## Reader check 2026-12-25

Checked commit 0c60254 on claude/assisted-living-hospital-stay-charges-20261225 in a fresh clone at /tmp/reader-assisted-living-hospital-stay-charges-illinois. No repository file was changed.
- Checker: 19 quotations, 19 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 1 short term ("Arrangements for payment", found), 5 cited pages, 0 unreadable. I read the whole output.
- I fetched 89 IAC 146.225, 146.240, 146.255, 77 IAC 295.2030 and 210 ILCS 9/80 myself today. All five returned HTTP 200.
- Links: the commit adds no new link targets. The related-guide links in the changed lines resolve on origin/main. The one exception is the link to this page, which is new on this branch.
- Leftovers: no "per fiscal year" or "30 days a year" remains for this guide in build-guides.py or _dist.

- **Meta, og and JSON-LD description**: "In Supportive Living, Medicaid pays up to 30 days per State fiscal year."
  - Source: 89 IAC 146.225 "Reimbursement for Medicaid Residents" (f): "Payment shall be made by the Department for up to 30 days per State fiscal year during a Medicaid resident's temporary absence from the SLP".
  - Same scope: payer (Medicaid), setting (Supportive Living) and year (State fiscal year) are all named.
- **Related-guide blurb**: "What the contract must say about days away, and the Medicaid 30 days per State fiscal year in Supportive Living."
  - It appears on assisted-living-move-in-specials-illinois, illinois-nursing-home-bed-hold-hospitalization and the /guides/ index card.
  - Source: 146.225(f), as above.
  - Same scope.
- **Section "If the care your parent needs changes after the hospital"**: "That 30-day notice rule is in Part 295 and covers licensed assisted living and shared housing."
  - Source: 77 IAC Part 295, "Assisted Living and Shared Housing Establishment Code", 295.2030 "Establishment Contracts" (b)(4).
  - Same scope. The word "notice" now separates this rule from the 146.225(f) absence rule.
- **Same section**: "Neither rule covers a Supportive Living resident who pays privately: every Supportive Living resident contract must include "Arrangements for payment", and for a resident who pays privately that is where the charges are set."
  - Source: 89 IAC 146.240 "Resident Contract" (b): "The resident contract shall include, but not be limited to, the following: ... 2) Arrangements for payment;". This applies to every SLF resident.
  - The "neither rule" part rests on two scopes. Part 295 covers licensed establishments only. 146.225 is headed "Reimbursement for Medicaid Residents".
  - Same scope. The quotation is FOUND. The private-pay gap is now stated plainly in the same sentence and tied to a requirement that covers every resident.
- **Recommended additions** from the review (146.255(b) notice and appeal; 295.2030(a)(16)) are still not applied. They remain open for a later session and do not bar publish-ready.

Corrections verified
Reader: agent in cse_014eaiSakfuHKZFisxb8Zw6S
