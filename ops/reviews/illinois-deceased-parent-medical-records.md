# Reader review: illinois-deceased-parent-medical-records

Page: _dist/guides/illinois-deceased-parent-medical-records/index.html, branch claude/publish-batch-20261227-1, commit c71f49b. Read in /tmp/reader-illinois-deceased-parent-medical-records. Nothing in the repository was changed.

Checker: `quotecheck.py` gave 2 quotations, 2 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 1 short term (0 not found), 2 cited pages, 0 unreadable. I also fetched both cited ILGA pages myself on 2026-12-27 and read them in full.

Sources:
- S1: 735 ILCS 5/8-2001.5, "Authorization for release of a deceased patient's records" (https://ftp.ilga.gov/ILCS/Ch%200735/Act%200005/073500050K8-2001.5.html)
- S2: 735 ILCS 5/8-2001, "Examination of health care records" (https://ftp.ilga.gov/ILCS/Ch%200735/Act%200005/073500050K8-2001.html). The page prints two texts: the text before amendment by P.A. 104-598 and the text after it, effective 1-1-27. Subsections (d), (d-5) and (e) are the same in both. Only (h) changes: "Aid to the Aged, Blind, or Disabled" becomes "Aid to the Aged, Blind, or Persons with Disabilities".

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q1 | The records "must be released upon written request of the executor or administrator of the deceased person's estate or to an agent appointed by the deceased under a power of attorney for health care." | Deceased person's records; executor, administrator or health care agent; Illinois | S1 (a): "a deceased person's health care records", in addition to Section 8-802 disclosure; Illinois; any health care facility or practitioner | same (FOUND, exact) |
| Q2 | "The handling fee shall not be collected from the patient or the patient's personal representative who obtains copies of records under Section 8-2001.5." | The relative asking under 8-2001.5 | S2 (d-5); under S1 (a) the relative "is considered to be a personal representative of the patient"; same in both texts of S2 | same (FOUND, exact) |
| C1 | When no executor, administrator or agent exists and the person did not object in writing, the surviving spouse may ask; if there is no spouse, any one or more of an adult son or daughter, a parent, or an adult brother or sister | Relatives of a deceased patient, Illinois | S1 (a)(1)-(2) | same |
| C2 | "Often yes, if no one ranks ahead of you." | Adult son or daughter | S1 (a): the relative route applies only when no executor, administrator or agent exists, there is no written objection, and there is no surviving spouse; the same sentence states these conditions | same |
| C3 | Who may ask, item 1: the executor or administrator, or the health care agent | as Q1 | S1 (a) | same |
| C4 | Item 2: if none of them exists and your parent did not object in writing, the surviving spouse | as C1 | S1 (a)(1) | same |
| C5 | Item 3: if there is no surviving spouse, any one or more of an adult son or daughter, a parent, or an adult brother or sister | as C1 | S1 (a)(2) | same |
| C6 | The relative is treated as a personal representative for releasing the records | Relatives under the section | S1 (a): "considered to be a personal representative of the patient for the purpose of the release of a deceased patient's health care records" | same |
| C7 | "You sign an 'Authorized Relative Certification' and attach a certified copy of the death certificate." | The son or daughter asking as a relative | S1 (d): "the named authorized relative shall provide ... a certified copy of the death certificate and a certification". This is the relative route only, and the sentence before it in the guide sets that context. | same (see Recommended addition 3) |
| C8 | What the certification states: no executor or administrator appointed, no health care agent, no written objection, to the best of your knowledge; plus your relationship | Authorized relative | S1 (d), form text ("to the best of my knowledge and belief") | same |
| C9 | The certification is made under penalty of perjury | Authorized relative | S1 (d) | same |
| C10 | Facilities and practitioners may provide a copy on payment of the statutory fee and the signed certification | Facilities and practitioners | S1 (b): "are authorized to provide" | same |
| C11 | Section 8-2001 covers health care facilities, including hospitals and nursing homes | Hospitals and nursing homes | S2 (a): facility includes hospital and nursing home; the section also covers health care practitioners | same (the guide narrows the setting, which is accurate) |
| C12 | Section 8-2001 sets the copying charges | Facilities | S2 (d), facilities and practitioners | same |
| C13 | "Its 30-day deadline is for written requests by a patient or a legally authorized representative and the others it lists" | Implicitly the reader, an adult child asking under 8-2001.5 | S2 (e) lists the patient, the patient's legally authorized representative, health care practitioner, authorized attorney, or a person presenting a valid authorization signed by the patient or the legally authorized representative. Unlike (b), (e) does not name a request "as authorized by Section 8-2001.5". | SCOPE DEFECT: the source does not say whether the deadline covers the reader, and the guide does not say so plainly. Correction 1 |
| C14 | If the facility needs more time, it must say why in writing within those 30 days and give the date | as C13 | S2 (e), which goes on: "In any event ... no later than 60 days after receiving the request." | same scope as C13; the 60-day limit is left out. This sentence is rewritten in Correction 1 |
| C15 | "This page does not set out the per-page charges, which the section sets out in detail." | All requesters | S2 (d) prints the base charges and says "These rates shall be automatically adjusted as set forth in Section 8-2006." | Inaccurate. The amounts printed in the section are not necessarily what is charged today. Correction 2 |
| C16 | While the parent is alive, a different rule applies; links to the nursing home chart page | Living nursing home resident | S2 (b)-(c) (patient requests); the linked batch page | same |
| C17 | "Every figure on this page was read from the source listed above on 27 December 2026." | The page | The only figure is 30 days (S2 (e)), read today | same |

Links:
- The two ILGA source links resolve (fetched 2026-12-27).
- These resolve on main: /, /guides/, /sourcing/, /senior-living-evanston/, /#assessment (the anchor exists in index.html) and /guides/illinois-advance-directive-power-of-attorney/.
- **Not on main:** /guides/nursing-home-records-copy-family-illinois/ (linked from the body and from Related guides) and /guides/illinois-who-decides-burial-cremation-family/ (Related guides). Both exist only on this batch branch; their reviews there read "Corrections verified".
- Packaging condition: this page goes to main only together with those two pages, or those links are removed. As the batch stands, this is not a text correction.

## Required corrections

1. **SCOPE DEFECT, Cost and timing, 30-day deadline.**
   - Replace "Its 30-day deadline is for written requests by a patient or a legally authorized representative and the others it lists; if the facility needs more time, it must say why in writing within those 30 days and give the date." with:
     > "Its 30-day deadline is for written requests by a patient or by his or her legally authorized representative, health care practitioner, authorized attorney, or a person presenting a valid authorization signed by the patient or the patient's legally authorized representative; that list does not name a relative asking under Section 8-2001.5, so the section does not say plainly whether the deadline covers your request. Where it applies, a facility that needs more time must, within those 30 days, tell the requester in writing why and by what date, and must provide the records no later than 60 days after receiving the request."
   - Source, S2 (e): "The requirements of this Section shall be satisfied within 30 days of the receipt of a written request by a patient or by his or her legally authorized representative, health care practitioner, authorized attorney, or any person, entity, or organization presenting a valid authorization for the release of records signed by the patient or the patient's legally authorized representative. If the facility or health care practitioner needs more time to comply with the request, then within 30 days after receiving the request, the facility or health care practitioner must provide the requesting party with a written statement of the reasons for the delay and the date by which the requested information will be provided. In any event, the facility or health care practitioner must provide the requested information no later than 60 days after receiving the request."
   - Compare S2 (b), which does name "or as authorized by Section 8-2001.5".
   - Scope: Illinois facilities and practitioners; the same text before and after P.A. 104-598.

2. **Cost and timing, per-page charges.**
   - Replace "This page does not set out the per-page charges, which the section sets out in detail." with:
     > "This page does not set out the per-page charges; the section lists them and says \"These rates shall be automatically adjusted as set forth in Section 8-2006,\" so the amount charged can differ from the figures printed in it."
   - Source, S2 (d): "These rates shall be automatically adjusted as set forth in Section 8-2006."
   - Scope: all requesters under 8-2001.

## Recommended additions (apply as Improve; a later session verifies them)

1. **Free copy for benefit claims.**
   - Source, S2 (h): "a health care facility or health care practitioner shall provide without charge one complete copy of a patient's records if the records are being requested by ... such other requester as is authorized by statute if the patient is deceased, for the purpose of supporting a claim for: (1) federal veterans' disability benefits; (2) federal Social Security or Supplemental Security Income benefits, or both, under any title of the Social Security Act; or (3) Aid to the Aged, Blind, or Disabled benefits."
   - From 1-1-27 the third item reads "Aid to the Aged, Blind, or Persons with Disabilities benefits".
   - Scope: Illinois facilities and practitioners; a deceased patient's authorized requester; only for those claims. This is directly relevant to a family pursuing a survivor or VA claim.
2. **Electronic copies.**
   - Source, S2 (d): "Records already maintained in an electronic or digital format shall be provided in an electronic format when so requested." Electronic records are charged at "50% of the per page charge for paper copies".
   - Scope: all requesters under 8-2001.
3. **If you are the executor, administrator or health care agent.**
   - The Authorized Relative Certification is only for the relative route. Its form text has the signer certify "that no executor or administrator has been appointed for the deceased's estate, that no agent was authorized to act for the deceased under a power of attorney for health care".
   - The section does not say what proof an executor or agent presents. The guide should say that plainly for a son or daughter who is the executor or the agent.
   - Scope: S1 (a) and (d), Illinois.

Quotations checked: 2. Claims scope-checked: 17. Scope defects: 1. Corrections required: 2.

Verdict: publish-ready after corrections (Correction 1 is an open scope defect on the 30-day deadline, and Correction 2 fixes the per-page charge sentence; once both are applied, publish only together with the batch pages nursing-home-records-copy-family-illinois and illinois-who-decides-burial-cremation-family, or remove the links to them)
Reader: agent in cse_014eaiScboASAMpJ8PTKB1Qe
Corrections applied: claude/publish-batch-20261227-1 5089ab2, 2026-12-27, cse_014eaiScboASAMpJ8PTKB1Qe (corrections 1 and 2; the executor or agent addition; not applied: the free copy for benefit claims (its AABD wording changes on 1-1-27) and electronic copies, left for a later round). The linked records and burial pages are in the same batch.

## Reader check 2026-12-27

Read in /tmp/reader-illinois-deceased-parent-medical-records-2 (claude/publish-batch-20261227-1 at 5089ab2); nothing in the repository changed. quotecheck: 3 quotations, 3 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 2 cited pages, 0 unreadable. Both ILGA pages fetched again by me today (HTTP 200, ILGA intermediate verified by openssl against the system roots); the built page in _dist carries the same paragraph as build-guides.py. The changed paragraph has no links.

- "Its 30-day deadline is for written requests by a patient or by his or her legally authorized representative, health care practitioner, authorized attorney, or a person presenting a valid authorization signed by the patient or the patient's legally authorized representative; that list does not name a relative asking under Section 8-2001.5, so the section does not say plainly whether the deadline covers your request." / 735 ILCS 5/8-2001 (e), Sec. 8-2001 "Examination of health care records": "The requirements of this Section shall be satisfied within 30 days of the receipt of a written request by a patient or by his or her legally authorized representative, health care practitioner, authorized attorney, or any person, entity, or organization presenting a valid authorization for the release of records signed by the patient or the patient's legally authorized representative." (compare (b), which adds "or as authorized by Section 8-2001.5"; (e) does not) / same scope: the list is the source's, the uncertainty for the relative is stated plainly; same text before and after P.A. 104-598.
- "Where it applies, a facility that needs more time must, within those 30 days, tell the requester in writing why and by what date, and must provide the records no later than 60 days after receiving the request." / 8-2001 (e): "If the facility or health care practitioner needs more time to comply with the request, then within 30 days after receiving the request, the facility or health care practitioner must provide the requesting party with a written statement of the reasons for the delay and the date by which the requested information will be provided. In any event, the facility or health care practitioner must provide the requested information no later than 60 days after receiving the request." / same scope ("Where it applies" ties it to the (e) list); 30 and 60 days match the source today.
- "This page does not set out the per-page charges; the section lists them and says "These rates shall be automatically adjusted as set forth in Section 8-2006," so the amount charged can differ from the figures printed in it." / 8-2001 (d): "These rates shall be automatically adjusted as set forth in Section 8-2006." (the per-page and handling charges are printed in (d)) / same scope, all requesters under 8-2001; quotation FOUND, words exact; the closing comma inside the marks stands in for the source's period as the guide's sentence punctuation (checker note), not a change of the source's words.
- "If you are the executor or the health care agent, the certification is not your route, and the section does not say what proof you present; ask the facility." / 735 ILCS 5/8-2001.5 (a) and (d), Sec. 8-2001.5 "Authorization for release of a deceased patient's records": the certification is for "the named authorized relative", who certifies "that no executor or administrator has been appointed for the deceased's estate, that no agent was authorized to act for the deceased under a power of attorney for health care"; neither 8-2001.5 nor 8-2001 states what an executor or agent presents / same scope: Illinois, executor, administrator or health care agent; the "could not find" statement holds as both sections read today (Recommended addition 3 applied as written).

Corrections verified
Reader: agent in cse_014eaiScboASAMpJ8PTKB1Qe
Corrections verified: 2026-12-27, agent in cse_014eaiScboASAMpJ8PTKB1Qe (5089ab2 corrections 1 and 2 and the addition)
