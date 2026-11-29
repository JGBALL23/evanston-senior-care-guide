# Reader review: illinois-nursing-home-bed-hold-hospitalization

Reviewed 2026-11-29 by an independent reader. The draft is the guide entry in build-guides.py, branch drafts, commit c3b636d, cloned to /tmp/reader-illinois-nursing-home-bed-hold-hospitalization. No repository file was changed.

Checker run: `python3 /tmp/loop/ops/quotecheck.py --site /tmp/reader-illinois-nursing-home-bed-hold-hospitalization --slug illinois-nursing-home-bed-hold-hospitalization`
Result: 35 quotations, 34 FOUND, 0 NEAR MATCH, 1 NOT FOUND (#20). There was 1 short term ("the safety", found). All 3 cited pages were readable.

Sources I read in full myself, as they read today:
- CMS Appendix PP at the cited URL (cms.gov/files/document/appendix-pp-guidance-surveyor-long-term-care-facilities.pdf). The PDF is dated September 2022, and §483.15 is still at Rev. 173 (11-22-17).
- **The current CMS Appendix PP**, Rev. 232, issued 07-23-25 (cms.gov/Regulations-and-Guidance/Guidance/Manuals/downloads/som107ap_pp_guidelines_ltcf.pdf). It replaces the guidance the guide cites, and two quoted passages are no longer in it (see C9).
- The HFS Provider Notice of 08/30/12 (prn120830b).
- The IDoA Long-Term Care Ombudsman Program page.
- The HFS notices of 09/17/13 (prn130917a, ICF/DD only) and 10/15/04 (prn041015b), to test the "most recent HFS statement" sentence.
- I could not reach the ILGA statute pages (HTTP 503 and blocked), so I could not read the Nursing Home Care Act's current text.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| A1 | Answer lead: "Federal law requires every nursing home to give you written notice of its bed-hold policy ... and the right to come back does not depend on who pays for the hold" | every nursing home; "you" (the family); every resident | Appendix PP F625 §483.15(d), "Notice of Bed-Hold Policy". The rule covers certified nursing facilities, and the notice goes "to the resident or resident representative". F626: after the hold period, the right to return applies only if the resident "Requires the services provided by the facility; and ... Is eligible for Medicare skilled nursing facility services or Medicaid nursing facility services" | SCOPE DEFECT, see C1 |
| Q1 | "must provide written information about these policies ... for such absences" | all residents | F625 Guidance, all residents of certified facilities | same |
| Q2 | "this information must be provided to all facility residents, regardless of their payment source." | all residents | F625 Guidance | same scope. Wording: the source has "This" with a capital, see W1 |
| Q3 | Answer: Medicare itself will not pay: "Medicare will not pay to hold the bed." | Medicare in general | F625 Guidance: "When a resident residing in a skilled nursing facility under Medicare is hospitalized ..." The source is silent on Medicare Advantage | SCOPE DEFECT, see C2 |
| Q4 | Answer: Illinois stopped paying Medicaid nursing facilities to hold a bed "for residents 21 and older", effective 1 July 2012 | NF residents 21+ | HFS 08/30/12. Payment was "discontinued for all residents of nursing facilities (skilled nursing facilities and intermediate care facilities) and Institutions for Mental Diseases". The 21+ limit is about ICF/DD only | SCOPE DEFECT (person), see C3 |
| Q4b | Answer: NHCA "still requires ... ten days when a resident is hospitalized." | dated "A 2012 notice" | HFS 08/30/12 | same |
| Q5 | Answer: the first-available-bed right applies "even if the residents have outstanding Medicaid balances." | any resident eligible for Medicare or Medicaid | F626 Guidance: "Medicaid-eligible residents must be permitted to return ..." | SCOPE DEFECT, see C4 |
| Q6 | (d)(1) notice before transfer; contents | resident or representative | §483.15(d)(1) | same |
| Q7 | "At the time of transfer", second notice with duration | resident | §483.15(d)(2), to "the resident and the resident representative" | same |
| Q8 | "The first notice could be given well in advance ... admission packet," plus reissue on change | facility's/state's policy | F625 Guidance | same |
| Q9 | "The second notice ... within 24 hours." | resident and representative | F625 Guidance | same |
| Q10 | "This information must be provided to all facility residents, regardless of their payment source." | all payers | F625 Guidance | same |
| Q11 | Body, Medicare: the full sentence "When a resident residing in a skilled nursing facility under Medicare ..." | Medicare SNF stay (the scope is inside the quotation) | F625 Guidance | same. Medicare Advantage is not addressed, see C2 |
| Q12 | "Federal regulations do not require states to pay ..." | Medicaid, state plans | F625 Guidance | same scope. Wording: the source has lowercase "federal", see W1 |
| Q13 | HFS: "effective 7/1/2012 payment for bed reserve has been discontinued for all residents of nursing facilities ..." | Illinois Medicaid, NF/IMD, 2012 | HFS 08/30/12 | same |
| F1 | "it is thirteen years old" | the age of the 30 Aug 2012 notice today | 30 Aug 2012 to 29 Nov 2026 is 14 years | FIGURE ERROR, see C5 |
| F2 | "That is the most recent HFS statement on this point found for this guide" | Illinois NF bed-reserve payment | The only later HFS notice I found (09/17/13) is limited to "Intermediate Care Facilities for the Developmentally Disabled (ICF/DD) Only" | holds |
| F3 | SMART Act = Public Act 97-0689, effective 1 July 2012 | Illinois | HFS 08/30/12 | same |
| Q14 | "None of this stops a family from paying privately to hold a bed longer than any program covers." / "... the resident could use his/her own income ..." / "If you decide not to pay privately, that does not cost your parent the bed" | the family; any program; any facility; keeps "the bed" | F625 Guidance. The resident's "own income" past the State's limit. "Facility policies may allow the resident to pay privately." A resident who does not pay "will be permitted to return to the next available bed, consistent with the requirements at §483.15(e)", which carries the F626 eligibility conditions. HFS 08/30/12 for Illinois: "resident income cannot be used as an allowable medical expense" for a bed hold | SCOPE DEFECT (person, place, facility discretion), see C6 |
| Q15 | H2 "Illinois law separately requires the facility to hold the bed" + NHCA quote | present tense, no year | HFS 08/30/12, the 2012 notice's own description of the Act (I could not reach the statute text) | SCOPE DEFECT (year), see C7 |
| Q16 | "On the 11th day ... even if there is a waiting list." | hospitalized NH resident | HFS 08/30/12 | same (year is fixed by C7) |
| Q17 | therapeutic home visit sentence | non-hospital absence | HFS 08/30/12 | same |
| Q18 | §483.15(e)(1) readmission after the hold period, with conditions A and B | residents who need the care and are Medicare SNF / Medicaid NF eligible | F626 regulation text | same |
| Q19 | "Money owed does not change that." + "Medicaid-eligible residents ... outstanding Medicaid balances." | any money owed, any resident | F626 Guidance: Medicaid-eligible residents and Medicaid balances only. Nonpayment is itself a lawful discharge ground, §483.15(c)(1)(i)(E) | SCOPE DEFECT, see C4 |
| Q20 | "this right, like the notice duty, 'applies to all residents, regardless of their payment source.'" | the right to return, every resident | NOT FOUND. F626 Guidance §483.15(e) reads: "These policies apply to all residents, regardless of their payment source." The right to the first available bed is then limited to residents who still need the services and are Medicare SNF / Medicaid NF eligible | NOT FOUND + SCOPE DEFECT, see C8 |
| Q21 | "Not permitting a resident to return ... constitutes a facility-initiated discharge ... A facility must not discharge a resident unless" | federal | In Rev. 173 at the cited URL. **Current Rev. 232 (07-23-25)** reads "constitutes a discharge and requires ...", and the "A facility must not discharge a resident unless" list has been removed | CURRENCY, see C9 |
| Q22–Q28 | the six lawful grounds (welfare / improved / safety / health / failed to pay / ceases to operate) | federal, certified NF | §483.15(c)(1)(i)(A)–(F) regulation text, the same in both revisions | same |
| Q29–Q31 | 30-day notice; exceptions incl. "a resident has not resided in the facility for 30 days"; "as soon as practicable." | federal | §483.15(c)(4) | same |
| Q32 | notice contents incl. "the name, address... and telephone number of the Office of the State Long-Term Care Ombudsman," + copy to Ombudsman | federal | §483.15(c)(3),(5) | same |
| Q33 | "The facility may not transfer or discharge the resident while the appeal is pending... unless ..." | "If you appeal" | §483.15(c)(1)(ii), "when a resident exercises his or her right to appeal". A representative acts for the resident | same |
| Q34 | "The resident must be permitted to return and resume residence in the facility while an appeal of the discharge is pending." | federal | In Rev. 173 only. Not in current Rev. 232 | CURRENCY, see C9 |
| Q35–Q36 | IDoA ombudsman descriptions | Illinois LTC residents | IDoA LTCOP page, "Long-Term Care Ombudsman Program" | same |
| F4 | "The service is free." | everyone | IDoA: "The Services Provided are Free of Charge". It serves residents, "Friends and relatives", and others | same |
| F5 | Senior HelpLine 1-800-252-8966 (711 TRS); Aging.SLTCOProgram@illinois.gov; regional program | Illinois | IDoA LTCOP page, "How to contact an Ombudsman" | same |
| F6 | "This is the office to call to ask what your parent's own facility currently charges or requires for a bed-hold" | the ombudsman as the source of a facility's charges | The IDoA page lists "facility regulations", "residents' rights", "Involuntary transfers or discharges". Under F625 the facility's own written notice carries its bed-hold terms | SCOPE DEFECT (instruction), see C10 |
| L1–L4 | Links /guides/illinois-nursing-home-resident-rights/, /guides/illinois-care-facility-complaint/, /guides/hospital-discharge-not-safe-to-go-home/, / | | All exist on main (build-guides.py slug and _dist page) | same |

## Required corrections

**C1 (scope, answer lead).** Replace the bolded lead with: "Federal rules require every nursing home certified for Medicare or Medicaid to give your parent (and you, if you are their representative) written notice of its bed-hold policy, both before and at the time of any hospital transfer. Whether or not anyone pays to hold the bed, a resident who still needs the facility's care and is eligible for Medicare skilled nursing or Medicaid nursing facility services has a right to come back."
Sources (Appendix PP F625/F626):
- §483.15(d)(1): "the nursing facility must provide written information to the resident or resident representative"
- F626: "(A) Requires the services provided by the facility; and (B) Is eligible for Medicare skilled nursing facility services or Medicaid nursing facility services."

**C2 (scope, payer).** In the answer, replace `Medicare itself will not pay: "Medicare will not pay to hold the bed."` with: "For a resident whose skilled nursing facility stay is covered by Medicare, CMS says 'Medicare will not pay to hold the bed'; CMS's guidance does not address Medicare Advantage plans, so a parent in one should ask the plan." Add the same Medicare Advantage sentence after the Medicare paragraph in "Who pays while the bed is held".
Source (F625 Guidance): "When a resident residing in a skilled nursing facility under Medicare is hospitalized or takes therapeutic leave, Medicare will not pay to hold the bed."

**C3 (scope, person).** In the answer, replace "Illinois stopped paying Medicaid nursing facilities to hold a bed for residents 21 and older" with "Illinois stopped paying Medicaid bed-hold (bed reserve) payments for all nursing facility residents".
Source (HFS 08/30/12): "Effective 7/1/2012 payment for bed reserve has been discontinued for all residents of nursing facilities (skilled nursing facilities and intermediate care facilities) and Institutions for Mental Diseases." The 21+ limit belongs to "Intermediate Care Facilities for the Developmentally Disabled who are 21 years of age and older".

**C4 (scope, payer and debt).**
- In the answer, replace `CMS's guidance says this applies "even if the residents have outstanding Medicaid balances."` with: "For a Medicaid-eligible resident, CMS's guidance says this applies 'even if the residents have outstanding Medicaid balances.'"
- In the body, replace "Money owed does not change that." with: "For a Medicaid-eligible resident, an unpaid Medicaid balance does not change that; other unpaid bills can be a lawful ground for discharge (see below), but only with proper notice."
Sources: F626: "Medicaid-eligible residents must be permitted to return to the first available bed even if the residents have outstanding Medicaid balances." §483.15(c)(1)(i)(E): "The resident has failed, after reasonable and appropriate notice, to pay for (or to have paid under Medicare or Medicaid) a stay at the facility."

**C5 (figure).** Change "it is thirteen years old" to "it is fourteen years old". The notice is dated "August 30, 2012" (HFS prn120830b), and the review date is 29 Nov 2026.

**C6 (scope, private payment).** Replace the paragraph's opening and closing sentences as follows.
- Opening: "Whether you can pay to hold the bed longer depends on the facility: CMS's guidance says 'Facility policies may allow the resident to pay privately to hold his or her bed,' and that once the State's limit is passed, 'the resident could use his/her own income to pay for the bed-hold.' For an Illinois Medicaid resident, though, HFS says holding a bed 'is not a medical service' and 'resident income cannot be used as an allowable medical expense,' so ask the facility and the caseworker before agreeing to pay."
- Closing: "If your parent does not pay to hold the bed, CMS's guidance says 'the resident will be permitted to return to the next available bed,' which may not be the same bed, as long as your parent still needs the facility's care and is eligible for Medicare skilled nursing or Medicaid nursing facility services (see below)."
Sources:
- F625: "Bed-hold for days of absence in excess of the State's bed-hold limit is considered a non-covered service which means that the resident could use his/her own income to pay for the bed-hold. However, if a resident does not elect to pay to hold his or her bed, the resident will be permitted to return to the next available bed, consistent with the requirements at §483.15(e)."
- F625: "Facility policies may allow the resident to pay privately to hold his or her bed."
- HFS 08/30/12: "Since holding a bed in a facility while a resident is temporarily absent is not a medical service resident income cannot be used as an allowable medical expense as outlined in PM 15-08-05."

**C7 (scope, year).**
- Change the H2 to "Illinois's 2012 notice says the facility must still hold the bed for up to 10 days".
- Change the first sentence to: "Apart from who gets reimbursed, the 2012 HFS notice says Illinois law requires the facility itself to keep a bed open: ..."
Source: HFS Provider Notice "issued 08/30/12": "The Nursing Home Care Act still requires a nursing facility to hold a bed for a maximum of ten days when a resident is hospitalized." I could not reach the statute's current text.

**C8 (NOT FOUND + scope).** Replace `And this right, like the notice duty, "applies to all residents, regardless of their payment source."` with: "CMS's guidance says the facility's bed-hold and return policies 'apply to all residents, regardless of their payment source,' but the right to the first available bed after the hold period belongs to a resident who still needs the facility's services and is eligible for Medicare skilled nursing facility or Medicaid nursing facility services."
Source (F626 Guidance §483.15(e), the same in Rev. 173 and Rev. 232): "These policies apply to all residents, regardless of their payment source. ... residents who seek to return to the facility after the expiration of the bed-hold period ... are allowed to return ... provided that the resident: • Still requires the services provided by the facility; and • Is eligible for Medicare skilled nursing facility or Medicaid nursing facility services."

**C9 (currency of source).** CMS has replaced the cited Appendix PP. The current version is Rev. 232, issued 07-23-25. Make three changes:
- Cite and link the current Appendix PP.
- Change the quote to "Not permitting a resident to return following hospitalization or therapeutic leave constitutes a discharge and requires a facility to meet the requirements as outlined in §483.15(c)(1)(ii)." Keep the six grounds, but attribute them to the regulation, 42 CFR 483.15(c)(1)(i). Their wording is unchanged.
- Replace the sentence "The resident must be permitted to return and resume residence ... pending." with the current text: "If the resident chooses to appeal the discharge, the facility must allow the resident to return to his or her room or an available bed in the nursing home during the appeal process, unless there is documented evidence that the resident's return would endanger the health or safety of the resident or other individuals in the facility."
Source: Appendix PP Rev. 232, "§483.15(e)(1)(ii) Not Permitting Residents to Return". The other quotations are unchanged in Rev. 232.

**C10 (scope, instruction).** Replace "This is the office to call to ask what your parent's own facility currently charges or requires for a bed-hold, or for help if a facility will not readmit your parent after a hospital stay." with: "Ask the facility itself for its written bed-hold notice to learn what it charges or requires; call the ombudsman for help with facility rules or if the facility will not readmit your parent after a hospital stay."
Sources: IDoA LTCOP, "When you should contact an Ombudsman": "facility regulations; ... residents' rights; Involuntary transfers or discharges." F625: "The notice must provide information to the resident that explains the duration of bed-hold, if any, and the reserve bed payment policy."

**W1 (wording).** Copy the source's characters exactly:
- Answer: write "This information must be provided to all facility residents, regardless of their payment source." with a capital T. Alternatively, run it into the sentence without the capital, outside the quotation marks.
- Body: write "federal regulations do not require ..." with a lowercase f. The source sentence is "However, federal regulations do not require states to pay ...", so either start the quotation mid-sentence after "Federal rule does not make a state pay for it:" or write [F]ederal.

## Recommended additions

- **R1:** For a parent sent to the hospital in an emergency, CMS's current guidance says this counts as a transfer, not a discharge, and that the facility must judge your parent's condition when they are ready to return, not when they left.
  - Scope: federal, certified nursing facilities, emergency transfers to acute care.
  - Source (Appendix PP Rev. 232, "Emergency Transfers to Acute Care"): "When residents are sent emergently to an acute care setting, these scenarios are considered transfers, NOT discharges, because the resident's return is generally expected." Also: "the facility must have evidence that the resident's status at the time the resident seeks to return to the facility (not at the time the resident was transferred for acute care) meets one of the criteria at §483.15(c)(1)(i)(A) through (D)."
- **R2:** For a family member calling the ombudsman, add that the program serves families but follows the resident's wishes.
  - Scope: Illinois LTCOP.
  - Source (IDoA LTCOP page): "Ombudsman work is directed by the resident." The page also lists "Friends and relatives of persons who live in long-term care facilities" among those served.
- **R3:** The guide tells a family to appeal a refusal to readmit but gives no Illinois nursing-home appeal deadline or where to file. The cited CMS rule says the notice itself must say how. None of the cited sources gives the Illinois Nursing Home Care Act deadline. The 2013 HFS notice's "request a hearing with the Department of Public Health within ten days" is limited to ICF/DD residents under the ID/DD Community Care Act, so do not use it here. Cite an official IDPH or statute source for nursing homes instead.
  - Scope: federal, all certified NFs.
  - Source (§483.15(c)(5)(iv)): "A statement of the resident's appeal rights, including the name, address (mailing and email), and telephone number of the entity which receives such requests; and information on how to obtain an appeal form and assistance in completing the form and submitting the appeal hearing request."

Quotations checked: 36. Claims scope-checked: 48. Scope defects: 8. Corrections required: 11.
Verdict: publish-ready after corrections
Reader: agent in cse_014eaiSe1cfDTF5zXL8L5t17
Corrections applied: drafts ad06f92, 2026-11-29, cse_014eaiSe1cfDTF5zXL8L5t17 (C1-C10, W1, R1, R2; source switched to Appendix PP Rev. 232; R3 not applied: no official Illinois appeal-deadline source readable, ilga.gov unreachable)
