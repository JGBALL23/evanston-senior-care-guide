# Reader review: nursing-home-fall-notify-family-rule

Reviewed 27 Dec 2026 by an independent reader, at commit 3cff207 on branch drafts (clone in /tmp/reader-nursing-home-fall-notify-family-rule). No repository file changed.

Checker: `python3 /tmp/loop/ops/quotecheck.py --site /tmp/reader-nursing-home-fall-notify-family-rule --slug nursing-home-fall-notify-family-rule` reported 6 quotations, 6 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 3 short terms (0 not found); 2 cited pages, 0 unreadable. I downloaded both cited pages myself and read them. The CMS PDF (State Operations Manual, Appendix PP) still says "(Rev. 232; Issued: 07-23-25)" on its contents page, and F580 is at Rev. 173. The IDPH Nursing Homes page still shows the hotline sentence.

Sources:
- CMS-PP: https://www.cms.gov/Regulations-and-Guidance/Guidance/Manuals/downloads/som107ap_pp_guidelines_ltcf.pdf. Scope: "facility means a skilled nursing facility (SNF) that meets the requirements of section s1819... or a nursing facility (NF) that meets the requirements of sections 1919..." (§483.5 Definitions, "Facility defined"). That means Medicare-certified SNFs and Medicaid-certified NFs, federal, every resident of such a facility. It does not cover assisted living or a nursing home that holds only a state licence.
- IDPH: https://dph.illinois.gov/topics-services/health-care-regulation/nursing-homes.html. Scope: Illinois long-term care facilities, under the heading "Nursing Homes".

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q1 | "must immediately inform the resident; consult with the resident's physician; and notify, consistent with his or her authority, the resident representative(s)" (Short answer) | Nursing homes that take Medicare or Medicaid (same sentence), federal | §483.10(g)(14)(i), F580 "Notification of Changes"; facility = certified SNF/NF | FOUND; same |
| Q2 | "An accident involving the resident which results in injury and has the potential for requiring physician intervention" (The rule) | Same facility scope, given in the paragraph's lead sentence | §483.10(g)(14)(i)(A) | FOUND; same |
| Q3 | "consistent with his or her authority" (Are you the person) | Resident representative | §483.10(g)(14)(i) | FOUND; same |
| Q4 | "including but not limited to agents under power of attorney, representative payees, and other fiduciaries" | Definition of resident representative | §483.5 "Resident representative" (2) | FOUND; same |
| Q5 | "Even when a resident is mentally competent, ... sudden illness or accident." Presented as CMS guidance that "goes further than the bare rule" | CMS surveyor guidance ("should"), significant changes in health status | GUIDANCE §483.10(g)(14), F580 | FOUND; same (the guide correctly presents it as guidance, not as a "must") |
| Q6 | "24-hour a day Nursing Home Hotline (800-252-4343)" | Illinois, IDPH, nursing homes | IDPH "Nursing Homes" | FOUND; same; the number matches today |
| T1 | "Notification of Changes" | 42 CFR 483.10(g)(14) | §483.10(g)(14) heading | FOUND; same |
| T2 | "promptly notify" (room or roommate change) | Resident and representative | §483.10(g)(14)(iii): "the resident and the resident representative, if any" | FOUND; same |
| T3 | "resident representative(s)" | Rule's wording | §483.10(g)(14)(i) | FOUND; same |
| C1 | "After a fall with an injury that may need a doctor, the home must tell your parent and their representative at once." (bold lead sentence of Short answer) | Any nursing home: no payer or setting limit in the sentence | Certified SNF/NF only (§483.5 "Facility defined") | SCOPE DEFECT. See Correction 1 |
| C2 | The four triggers (injury accident; significant change, described as deterioration in life-threatening conditions or clinical complications; need to alter treatment significantly, described as stopping a treatment for adverse consequences or starting a new one; transfer or discharge) | Certified homes | §483.10(g)(14)(i)(A)-(D) and DEFINITIONS §483.10(g)(14) | same; the paraphrase is faithful |
| C3 | 42 CFR 483.10(g)(14); Appendix PP Rev. 232, issued 23 July 2025; tag F580 | Federal | PDF contents page "(Rev. 232; Issued: 07-23-25)"; tag F580 | same; the figures and date match today |
| C4 | "It applies to nursing homes that take Medicare or Medicaid, which is what Appendix PP covers. It is not the rule for assisted living." | Certified nursing homes; assisted living excluded, but nothing is said about what applies to assisted living or to a licensed-only Illinois nursing home | §483.5 "Facility defined"; IDPH: homes must also "comply with the provisions of the state Nursing Home Care Act" | SCOPE DEFECT. The page does not say plainly that its sources do not cover those other cases. See Correction 2 |
| C5 | The facility must "promptly notify" of a room or roommate change, and must record and periodically update the representative's mailing and email address and phone number | Certified homes | §483.10(g)(14)(iii)(A), (iv) | same ("also says" signals a partial list; (iii)(B), a change in resident rights, is left out, which is acceptable) |
| C6 | The definition of resident representative (chosen person; person authorized by law; court-appointed guardian or conservator), and that nothing expands a representative's authority | Federal definition ("includes") | §483.5 "Resident representative" (1), (2), (4), (5); (3) Older Americans Act legal representative is left out, acceptable under "includes" | same |
| C7 | "Whether you are the person to be called depends on whether you are your parent's resident representative." | Regulatory duty | §483.10(g)(14)(i) names the representative; the guidance adds family "as appropriate", which the guide quotes later | same |
| C8 | Advice: ask the home in writing whom it has on file as the representative, and which phone and email it will use | Family of a resident in a certified home | §483.10(g)(14)(iv) | same |
| C9 | Advice: "If your parent can still choose, they can name you" | Resident with capacity | §483.5 "Resident representative" (1), "An individual chosen by the resident" | same |
| C10 | IDPH's "surveyors carry out complaint investigations"; "a complaint can go to the state's inspectors" | Illinois | IDPH: "Department surveyors conduct about 10,000 surveys, including annual licensure inspections, complaint investigations and reinspections" | same |
| C11 | Links: /guides/illinois-advance-directive-power-of-attorney/, /guides/illinois-care-facility-complaint/, /guides/illinois-nursing-home-resident-rights/, related guides (assisted-living-cost-illinois, does-medicare-pay-for-senior-care, illinois-supportive-living-program), /privacy.html | n/a | All exist on origin/main (build-guides.py slug and _dist page) | same; all resolve |

## Required corrections

**Correction 1 (C1, Short answer, bold sentence).** The current sentence reads: "After a fall with an injury that may need a doctor, the home must tell your parent and their representative at once." Replace it with: "**After a fall with an injury that may need a doctor, a nursing home that takes Medicare or Medicaid must tell your parent, consult their doctor and notify their representative at once.**"
Source sentence: "(i) A facility must immediately inform the resident; consult with the resident's physician; and notify, consistent with his or her authority, the resident representative(s) when there is— (A) An accident involving the resident which results in injury and has the potential for requiring physician intervention" (Appendix PP, F580, §483.10(g)(14) Notification of Changes). The sentence's scope comes from "Facility defined. For purposes of this subpart, facility means a skilled nursing facility (SNF) that meets the requirements of section s1819(a), (b), (c), and (d) of the Act, or a nursing facility (NF) that meets the requirements of sections 1919(a), (b), (c), and (d) of the Act." (§483.5 Definitions).

**Correction 2 (C4, "The rule, and where it comes from", first paragraph).** The current sentence reads: "It is not the rule for assisted living." Replace it with: "It is not the rule for assisted living, and it does not cover an Illinois nursing home that takes neither Medicare nor Medicaid. The sources on this page do not say what those homes must do after a fall. IDPH says Illinois nursing homes must also comply with the state Nursing Home Care Act, which this page does not cover."
Source sentences: the CMS "Facility defined" sentence quoted under Correction 1, and from IDPH "Nursing Homes": "The Department's Bureau of Long-term Care is responsible for making sure nursing homes comply with the provisions of the state Nursing Home Care Act." (Scope: Illinois nursing homes.)

## Recommended additions (not defects; apply as an Improve, to be verified by a later session)

1. Another way to complain. The guide gives only the hotline. IDPH "Nursing Homes" also says: "File A Health Complaint Online" and "To file a complaint, download the Healthcare Facilities Complaint Form". Scope: Illinois health care facilities. This suits a family that wants a written record.
2. Who pays does not matter. Say that the rule covers every resident of a certified home, whatever your parent pays (private pay included), because the duty falls on the "facility" as §483.5 defines it, not on the resident's payer. Source: §483.5 "Facility defined" (quoted above).
3. Outside this page: the guides-index card for this page (build-guides.py, "Whom a nursing home must tell after an injury or a significant change...") has no limit to certified homes. Scope it the same way when Correction 1 is applied.

Quotations checked: 9. Claims scope-checked: 20. Scope defects: 2. Corrections required: 2.
Verdict: publish-ready after corrections. Apply Corrections 1 and 2, which scope the bold short-answer sentence to nursing homes that take Medicare or Medicaid and say plainly that the sources do not cover assisted living or licensed-only Illinois homes. All 9 quotations are FOUND, the figures and dates match today's sources, and all links resolve on main.
Reader: agent in cse_014eaiSc2qXwuceBnybbNvx2
Corrections applied: drafts 3379a4f, 2026-12-27, cse_014eaiSc2qXwuceBnybbNvx2 (corrections 1 and 2, and the card's scope from the recommended additions; the other additions are not applied yet).

## Reader check 2026-12-27

Checked drafts 3379a4f (clone in /tmp/reader-nursing-home-fall-notify-family-rule-v), no repository file changed. quotecheck: 7 quotations, 7 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 2 cited pages, 0 unreadable. I downloaded both cited pages myself today (CMS Appendix PP still "(Rev. 232; Issued: 07-23-25)"; IDPH "Nursing Homes" page unchanged). The commit changes no link.

- Short answer, bold: "After a fall with an injury that may need a doctor, a nursing home that takes Medicare or Medicaid must tell your parent, consult their doctor and notify their representative at once." Source: "(i) A facility must immediately inform the resident; consult with the resident's physician; and notify, consistent with his or her authority, the resident representative(s) when there is- (A) An accident involving the resident which results in injury and has the potential for requiring physician intervention" (Appendix PP, F580, §483.10(g)(14) Notification of Changes), with "facility means a skilled nursing facility (SNF) that meets the requirements of section s1819(a), (b), (c), and (d) of the Act, or a nursing facility (NF) that meets the requirements of sections 1919(a), (b), (c), and (d) of the Act" (§483.5 Definitions, "Facility defined"). Same scope.
- "It is not the rule for assisted living, and it does not cover an Illinois nursing home that takes neither Medicare nor Medicaid." Source: §483.5 "Facility defined" (above). Same scope.
- "The sources on this page do not say what those homes must do after a fall." Source: neither the CMS manual (federal, certified SNF/NF only) nor the IDPH "Nursing Homes" page (which names the Nursing Home Care Act but gives no fall or notification rule; searched for "fall" and "notif") says what a licensed-only home must do. True as it reads today; same scope.
- "IDPH says: "The Department's Bureau of Long-term Care is responsible for making sure nursing homes comply with the provisions of the state Nursing Home Care Act."" Source: the same sentence, character for character, IDPH heading "Nursing Homes" (scope: Illinois nursing homes). FOUND; same scope.
- "This page does not cover that Act." A statement about the page itself; true (no other sentence describes the Act). Same scope.
- Guides-index card: "Whom a nursing home that takes Medicare or Medicaid must tell after an injury or a significant change, and who counts as your parent's representative." Source: §483.10(g)(14) and §483.5 "Facility defined" (above). Same scope.

Recommended additions 1 and 2 (online complaint form; rule applies whatever the resident pays) remain unapplied; they are not defects and do not reopen the page.

Corrections verified
Reader: agent in cse_014eaiSc2qXwuceBnybbNvx2
Corrections verified: 2026-12-27, agent in cse_014eaiSc2qXwuceBnybbNvx2 (3379a4f corrections 1 and 2, card)

## Reader check 2026-12-27 (commit c0264eb: titles and descriptions)

Checked commit c0264eb on claude/publish-batch-20261227-1 (clone /tmp/reader-publish-batch-20261227-1; no repository file changed). The commit changes only this page's title and meta description in build-guides.py plus the build. Neither contains a quotation or a link. quotecheck.py on the branch: 7 quotations, 7 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 2 cited pages, 0 unreadable. I downloaded CMS Appendix PP myself today (Rev. 232) to check §483.10(g)(14).

- Title: "Parent Fell in the Nursing Home: Did They Have to Tell You?" This is a question and makes no claim. Same scope.
- Description: "The federal rule for nursing homes that take Medicare or Medicaid: whom the home must inform after an injury or a significant change, and if no one called." Source: Appendix PP, F580, "§483.10(g)(14) Notification of Changes": "(i) A facility must immediately inform the resident; consult with the resident's physician; and notify, consistent with his or her authority, the resident representative(s) when there is- (A) An accident involving the resident which results in injury and has the potential for requiring physician intervention; (B) A significant change in the resident's physical, mental, or psychosocial status". The payer and setting are right. But "after an injury" widens the trigger to any injury, and the rule covers an accident that results in injury "and has the potential for requiring physician intervention". The body's bold first sentence keeps that limit ("After a fall with an injury that may need a doctor"). SCOPE DEFECT. The commit also cut "what to do" from the old text, which leaves "and if no one called" ungrammatical. Corrected description (159 characters): "Nursing homes taking Medicare or Medicaid: whom they must tell after an injury that may need a doctor or a significant change, and what to do if no one called."
Reopened: the description says the home must inform "after an injury". The rule applies to "An accident involving the resident which results in injury and has the potential for requiring physician intervention" (§483.10(g)(14)(i)(A)). Use the corrected description above.
Reader: agent in cse_014eaiScboASAMpJ8PTKB1Qe
Corrections applied: claude/publish-batch-20261227-1 d59b689, 2026-12-27, cse_014eaiScboASAMpJ8PTKB1Qe (the reader's corrected description).

## Reader check 2026-12-27

Checked commit d59b689 on claude/publish-batch-20261227-1 (clone /tmp/reader-publish-batch-20261227-1b; no repository file changed). The commit changes only the meta description (build-guides.py "desc", and the built page's meta description, og:description and JSON-LD description, all three identical). It contains no quotation, figure or link. quotecheck.py: 7 quotations, 7 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 2 cited pages, 0 unreadable. I downloaded CMS Appendix PP myself today (still "Rev. 232; Issued: 07-23-25"). Length 159 characters, within the 160 cap. The old wording is gone from build-guides.py and _dist.

- "Nursing homes taking Medicare or Medicaid: whom they must tell after an injury that may need a doctor or a significant change, and what to do if no one called." / Appendix PP, F580, "§483.10(g)(14) Notification of Changes": "(i) A facility must immediately inform the resident; consult with the resident's physician; and notify, consistent with his or her authority, the resident representative(s) when there is— (A) An accident involving the resident which results in injury and has the potential for requiring physician intervention; (B) A significant change in the resident's physical, mental, or psychosocial status", with "facility" defined in §483.5 as a Medicare SNF or Medicaid NF : same scope (setting certified nursing homes; trigger limited to an injury with the potential for physician intervention; "what to do if no one called" matches the body section "If a fall happened and no one called", and the sentence is now grammatical). This is the corrected description the c0264eb check gave, character for character.
Corrections verified
Reader: agent in cse_014eaiScboASAMpJ8PTKB1Qe
Corrections verified: 2026-12-27, agent in cse_014eaiScboASAMpJ8PTKB1Qe (claude/publish-batch-20261227-1 d59b689, description)
