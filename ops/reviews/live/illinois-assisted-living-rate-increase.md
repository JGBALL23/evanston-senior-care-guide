# Reader review: illinois-assisted-living-rate-increase

Page as it stands at commit e81f020 on main (`_dist/guides/illinois-assisted-living-rate-increase/index.html`, "Last reviewed 1 December 2026"). Reviewed 8 December 2026 by an independent reader.

## Quote checker

`quotecheck.py` output: 0 quotations, 0 short terms; 6 cited pages, 5 unreadable (all five ftp.ilga.gov pages, HTTP 000). The cause is that ftp.ilga.gov serves its leaf certificate without the Sectigo intermediate ("Sectigo Public Server Authentication CA OV R40"). The reader got that intermediate from the address in the certificate's AIA field, added it to the trust bundle with verification still on, and read all five pages (HTTP 200). The IDPH Assisted Living page also loaded (HTTP 200). The page puts nothing in quotation marks. Every claim below is a paraphrase, and each one was checked against the source text as it reads today.

Sources as read today:
- 210 ILCS 9/10 (Source: P.A. 103-844 ... 104-417), definitions
- 210 ILCS 9/15 (Source: P.A. 104-191, 104-589, 104-641, eff. 7-24-26), assessment and service plan
- 210 ILCS 9/90 (Source: P.A. 104-191, eff. 1-1-26), contents of service delivery contract
- 77 Ill. Adm. Code 295.2030, establishment contracts
- 77 Ill. Adm. Code 295.4000, physician's assessment (amended 28 Ill. Reg. 14593, eff. 21 Oct 2004)
- IDPH Assisted Living page

All of these apply to assisted living and shared housing establishments licensed by IDPH in Illinois, and to the resident's contract with one. None is limited by payer. The page is about the same setting and place, so payer, setting and place agree throughout. The only scope mismatches the reader found are about **person**: who is entitled to papers and notice.

## Claim table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | Contract must promise at least 30 days' written notice before any fee or charge changes | IL assisted living / shared housing contract, every resident | 295.2030(b)(4), "Establishment Contracts": "The establishment's responsibility to provide at least 30 days written notice before the effective date of any change in a fee or charge." Applies to every establishment contract | same |
| 2 | Exception: no 30-day notice of an increase to a resident whose service needs change, as documented in the service plan | resident whose needs changed, documented in plan | 295.2030(b)(4): "A licensee is not required to provide 30 days written notice of increase to a resident whose service needs change, as documented in the resident's service plan" | same |
| 3 | Without a documented change in needs, every increase, including a general base-rate rise, needs 30 days' notice | resident without documented change | 295.2030(b)(4): "any change in a fee or charge", exception limited to documented change | same |
| 4 | "The rule does not say whether a general rise or an unrelated new fee ... at the same time ... is also exempt" | could-not-find statement | 295.2030(b)(4) as it reads today: silent on mixed increases | same (holds today) |
| 5 | Assessment of physical, cognitive, psychosocial condition by a physician, PA or APRN before admission, at least yearly, and on a significant change incl. Alzheimer's/dementia diagnosis | resident of an establishment covered by the Act | 210 ILCS 9/15, "Assessment and service plan requirements" | same |
| 6 | Written service plan developed and agreed by community, parent and representative "if they have one"; reviewed at least yearly or more often as condition, preferences or service needs change; basis for the contract | same | 9/15: "mutually agreed upon by the provider, the resident, and the resident's representative, if any ... reviewed annually, or more often as the resident's condition, preferences, or service needs change, shall serve as a basis for the service delivery contract" | same |
| 7 | "Your parent and their representative can ask for a copy of the most recent assessment, any supplemental assessment ..., and the service plan" (body) | resident and representative | 9/15: "The resident and the resident's representative, if any, shall, upon request, be given a copy of the most recent assessment; a supplemental assessment, if any, completed by the establishment; and a service plan." | same |
| 8 | Short answer: "and you can ask for a copy of the latest assessment and service plan"; plan "agreed between the community, your parent and their representative" | "you" = the adult child the page addresses; implies every resident has a representative | 9/15: copy right belongs to "The resident and the resident's representative, if any"; plan agreed with representative "if any" | **SCOPE DEFECT** (person): see Correction 1 |
| 9 | IDPH rule: community may use own tools, but its evaluation does not replace the required assessment | establishment | 295.4000(g): "Establishments may develop their own tools ... the establishment evaluation does not replace the requirement for a physician's assessment." | same (the rule says "physician's" from its 2004 text; the Act now also allows PA/APRN, as the page says in claim 5) |
| 10 | Responsibility of resident or representative to have assessments and reassessments completed | resident or representative | 295.4000(f) | same |
| 11 | Law does not set the price of a care level; costs are in the contract's fee schedules | IL establishment contract | 9/90(7)–(9); no price provision in 9/15, 9/90, 295.2030 | same |
| 12 | Contract must show base rate and services covered | every IL AL/SH contract | 9/90(7); 295.2030(a)(7) | same |
| 13 | Additional services for an additional fee, and their fee schedules | same | 9/90(8)–(9) | same |
| 14 | How the contract can be modified, amended or ended | same | 9/90(10) | same |
| 15 | Community's complaint process and notice of Dept. on Aging Senior Helpline for complaints | same | 9/90(11) | same |
| 16 | Amount and purpose of every fee, charge, deposit, and refund policy | same (listed under "Illinois law") | 295.2030(b)(2)–(3), IDPH rule, not the Act; the rule is Illinois law | same |
| 17 | Parent or representative must be given a copy of the contract | resident or representative | 295.2030(c): "shall be given to the resident or the resident's representative" | same |
| 18 | Contract modifications in writing and signed by both parties | contract parties | 295.2030(e) | same |
| 19 | Contract must also give notice of Senior Helpline and Long-Term Care Ombudsman Program for help with complaints | IL AL/SH contract | 295.2030(a)(11) | same |
| 20 | Coverage: IDPH-licensed AL and shared housing; nursing homes (NHCA) and Supportive Living facilities left out; in a Life Plan/CCRC only the AL-licensed part | IL | 210 ILCS 9/10 definitions: exclusions (2), (12); (9) "The portion of a life care facility ... not licensed as an assisted living establishment under this Act" | same |
| 21 | Step 1: "Ask for the papers. Request a copy of the most recent assessment and the updated service plan, and the fee schedule" | addressed to the adult child | 9/15 copy right: resident and representative only; contract copy 295.2030(c): resident or representative | **SCOPE DEFECT** (person): see Correction 2 |
| 22 | Step 2: "Ask in writing ... and when you were given 30 days' written notice of the rest" | "you" = adult child | 295.2030(b)(4): the notice obligation runs to the resident under the resident's contract, and the exception is "to a resident" | **SCOPE DEFECT** (person): see Correction 3 |
| 23 | Step 4: plan meant to be agreed with parent and representative; disagree in writing and ask for review | resident / representative | 9/15 mutual agreement; review "more often as ... service needs change" | same |
| 24 | Step 5: start with community's process; Senior Helpline and Ombudsman; link to complaint guide | resident / family | 295.2030(a)(11); IDPH page lists Complaint Form (PDF/Online) | same |
| 25 | "Every figure ... read ... on 1 December 2026" | page date | All five ILGA texts carry source notes dated before that day. No text read today differs from the page | same |

Links (checked against main at e81f020, publish dir `_dist`): /guides/illinois-care-facility-complaint/, /guides/assisted-living-quote-checklist-illinois/, /guides/assisted-living-cost-illinois/, /sourcing/ and / all exist, and `id="assessment"` exists on the home page. All 6 source URLs return 200. The ILGA URLs need the intermediate certificate described above, and an ordinary browser fetches it on its own. All links pass.

## Required corrections

1. **Short answer, last sentence.** The page says: "The service plan built from it is agreed between the community, your parent and their representative, and you can ask for a copy of the latest assessment and service plan."
   Change to: "The service plan built from it is agreed between the community, your parent and their representative, if they have one, and your parent, or you if you are their representative, can ask for a copy of the latest assessment and service plan."
   Source (210 ILCS 9/15, "Assessment and service plan requirements"): "a written service plan shall be developed and mutually agreed upon by the provider, the resident, and the resident's representative, if any ... The resident and the resident's representative, if any, shall, upon request, be given a copy of the most recent assessment; a supplemental assessment, if any, completed by the establishment; and a service plan."

2. **What to do, step 1.** The page says: "Ask for the papers. Request a copy of the most recent assessment and the updated service plan, and the fee schedule in your parent's contract."
   Change to: "Ask for the papers. Your parent, or you if you are their representative, can request a copy of the most recent assessment and the updated service plan; the contract with its fee schedule was to be given to your parent or their representative."
   Sources: the same 9/15 sentence as in correction 1, and 77 Ill. Adm. Code 295.2030(c), "Establishment Contracts": "A copy of the establishment contract shall be given to the resident or the resident's representative."

3. **What to do, step 2.** The page says: "Ask in writing which part of the new charge comes from that change, and when you were given 30 days' written notice of the rest."
   Change to: "Ask in writing which part of the new charge comes from that change, and when your parent (or their representative) was given 30 days' written notice of the rest."
   Source (295.2030(b)(4), "Establishment Contracts"): "The establishment's responsibility to provide at least 30 days written notice before the effective date of any change in a fee or charge. A licensee is not required to provide 30 days written notice of increase to a resident whose service needs change, as documented in the resident's service plan". The notice is owed under the resident's contract, so the guide should not imply it is owed to a family member who is not the representative.

## Recommended additions (not defects; apply as Improve, verify in a later session)

- **Before your parent moves in: community fee.** The fee-question list leaves out the community fee. Source (210 ILCS 9/90(20), "Contents of service delivery contract"; scope: every IL AL/SH contract): "a statement outlining whether the establishment charges a community fee and, if so, the amount of the fee and whether it is refundable; if the fee is refundable, the contract must describe the conditions under which it is refundable and how the amount of the refund is determined." Suggested: add "whether there is a community fee, how much it is and whether it is refundable" to the questions to ask.
- **Charges for days away.** This applies to readers whose parent is in hospital or rehab when a new charge arrives. Source (295.2030(b)(2), "Establishment Contracts"; scope: every IL AL/SH contract): "The amount and purpose of any fee, charge, and deposit, including any fee or charge for any days a resident is absent from the establishment". Suggested: in "What the contract has to show", add "including any charge for days your parent is away".
- **Timing of the pre-admission assessment.** Source (295.4000(a), "Physician's Assessment"; scope: admission to any IL establishment): "No more than 120 days prior to admission of a resident to any establishment, a comprehensive assessment ... shall be completed by a physician. ... At the time of admission, the physician's assessment must reflect the resident's current condition." Suggested for "Before your parent moves in": the assessment must be done no more than 120 days before admission and reflect current condition. Name it as IDPH's rule, because the rule's text still says "physician" while the Act also allows a PA or APRN.

Quotations checked: 0. Claims scope-checked: 25. Scope defects: 3. Corrections required: 3.
Verdict: publish-ready after corrections
Reader: agent in cse_014eaiSei4FvHkWderEiyNbG

Corrections applied: claude/accuracy-20261208 9b57c3e (PR #238), 8 Dec 2026, cse_014eaiSei4FvHkWderEiyNbG; all 3 corrections and 3 recommended additions in one commit.

## Reader check 8 Dec 2026 (corrections)

Read at claude/accuracy-20261208 9b57c3e by an independent reader. quotecheck.py: 0 quotations, 5 ftp.ilga.gov pages unreadable (HTTP 000, missing Sectigo OV R40 intermediate); the reader added that intermediate from Sectigo's AIA address with verification on and read all five (HTTP 200). 210 ILCS 9/15 source note P.A. 104-191, 104-589, 104-641 (eff. 7-24-26); 9/90 source note P.A. 104-191, eff. 1-1-26: unchanged. Rebuilding with build-guides.py reproduces the committed page with no diff. Every page link (/guides/illinois-care-facility-complaint/, /guides/assisted-living-quote-checklist-illinois/, /guides/assisted-living-cost-illinois/, /sourcing/, /guides/, /privacy.html, /#about, /#assessment, /#paying-nav) exists on main.

- Short answer: "The service plan built from it is agreed between the community, your parent and their representative, if they have one, and your parent, or you if you are their representative, can ask for a copy of the latest assessment and service plan." Source 210 ILCS 9/15, "Assessment and service plan requirements": "mutually agreed upon by the provider, the resident, and the resident's representative, if any" and "The resident and the resident's representative, if any, shall, upon request, be given a copy of the most recent assessment; a supplemental assessment, if any, completed by the establishment; and a service plan." Same scope (person: resident and representative, if any). Correction 1 applied.
- How the care level is set: "before admission (IDPH's rule says no more than 120 days before);" Source 77 Ill. Adm. Code 295.4000(a), "Physician's Assessment": "No more than 120 days prior to admission of a resident to any establishment, a comprehensive assessment ... shall be completed by a physician." Same scope (admission to any IL establishment), attributed to IDPH's rule as recommended. Addition applied.
- What the contract has to show: "whether the community charges a community fee and, if so, how much it is and whether it is refundable;" Source 210 ILCS 9/90(20), "Contents of service delivery contract": "a statement outlining whether the establishment charges a community fee and, if so, the amount of the fee and whether it is refundable". Same scope (every IL AL/SH contract; the list is introduced as what Illinois law requires). Addition applied (placed in the contract list rather than "Before your parent moves in"; correct for the source).
- What the contract has to show: "the amount and purpose of every fee, charge and deposit, including any charge for days your parent is away from the community, and the refund policy for them." Source 295.2030(b)(2)-(3), "Establishment Contracts": "The amount and purpose of any fee, charge, and deposit, including any fee or charge for any days a resident is absent from the establishment; 3) The establishment's policy for refunding fees, charges, or deposits". Same scope (every IL establishment contract). Addition applied.
- Step 1: "Ask for the papers. Your parent, or you if you are their representative, can request a copy of the most recent assessment and the updated service plan; the contract with its fee schedule was to be given to your parent or their representative." Sources 9/15 (as above) and 295.2030(c), "Establishment Contracts": "A copy of the establishment contract shall be given to the resident or the resident's representative." Fee schedules are contract contents under 9/90(8)-(9). Same scope. Correction 2 applied.
- Step 2: "Ask in writing which part of the new charge comes from that change, and when your parent (or their representative) was given 30 days' written notice of the rest." Source 295.2030(b)(4), "Establishment Contracts": "The establishment's responsibility to provide at least 30 days written notice before the effective date of any change in a fee or charge. A licensee is not required to provide 30 days written notice of increase to a resident whose service needs change, as documented in the resident's service plan". Same scope (notice under the resident's contract). Correction 3 applied.

Quotations checked: 0. Claims scope-checked: 6. Scope defects: 0. Corrections required: 0.
Corrections verified
Reader: agent in cse_014eaiSei4FvHkWderEiyNbG
Corrections verified: 8 Dec 2026, agent in cse_014eaiSei4FvHkWderEiyNbG
