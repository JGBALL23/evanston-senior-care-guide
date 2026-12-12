# Reader review: hospice-in-assisted-living-illinois

Commit 4da0e4814ed5238cb3c1ba8192e7f58174a0c662, branch claude/hospice-assisted-living-guide. Read on 2026-12-12 in /tmp/reader-hospice-in-assisted-living-illinois (file _dist/guides/hospice-in-assisted-living-illinois/index.html).

## Checker output and pages read by hand

quotecheck: 14 quotations + 1 short term; 6 FOUND, 0 NEAR MATCH, 8 NOT FOUND + 1 short term NOT FOUND; 4 cited pages unreadable (all four ftp.ilga.gov pages, HTTP 000). The commit message's quotecheck line ("14 found ... 0 unreadable") does not match this run.

The four ILGA pages failed TLS verification through curl here (the egress chain to ftp.ilga.gov does not verify, and www.ilga.gov does the same). I read them with WebFetch, which returns a model reading of the page, not the raw text. For each NOT FOUND quotation it reported an exact character-for-character match and gave the subsection; it also quoted the surrounding text I asked for. Those results are below. A later session with raw access should diff the ILGA quotations once mechanically.

- 210 ILCS 9/75 (Source: P.A. 103-444, eff. 1-1-24; 103-844, eff. 7-1-25; 104-191, eff. 1-1-26): (a) quote exact; (c) lead-in "A person shall not be accepted for residency if:", (c)(3) "(3) the person requires total assistance with 2 or more activities of daily living;"; (d) exact; (e) first sentence exact, then "The establishment shall notify the resident and the resident's representative, if any, when there is a significant change in the resident's condition that affects the establishment's ability to meet the resident's needs." "The requirements of subsection (c) of Section 80 shall then apply."; (f) exact; (h) "Nothing in this Section is meant to limit a resident's right to choose his or her health care provider."
- 77 Ill. Adm. Code 295.2000 "Residency Requirements" (Source: Amended at 48 Ill. Reg. 12026, effective July 29, 2024): subsection (f) has the same sentence word for word, followed by "(Section 75(f) of the Act)".
- 210 ILCS 9/150 (Source: P.A. 104-295, eff. 1-1-26; 104-589 and 104-641, eff. 7-24-26): quote 1 is subsection (a), quote 2 is subsection (c), both exact; the section does not mention hospice.
- 210 ILCS 9/10: "Assisted living establishment" ... does not mean "(12) A supportive living facility as described in Section 5-5.01a of the Illinois Public Aid Code." and "(2) A long term care facility licensed under the Nursing Home Care Act,". The "Shared housing establishment" definition has the same item (12). The guide quotes a fragment that stops before the period; the characters it quotes are exact.
- Readable pages, re-read today: Medicare.gov hospice-care page (200), booklet 02154 "CMS Product No. 02154 • March 2026" (200), IDoA in-home care page (200), HFS SLP resident fact sheet (200; no occurrence of "hospice"; "Affordable assisted living model administered by the Department of Healthcare and Family Services (HFS)").

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | "You can usually get Medicare-approved hospice care in your home or other facility where you live, like an assisted living facility..." | Medicare hospice, parent living in assisted living; guide keeps "whether they can stay" separate | Medicare.gov hospice care, "Facility"; Medicare hospice benefit, any facility where you live | FOUND; same |
| 2 | "The Illinois Department of Public Health (IDPH) licenses Hospice Agencies ... six months or less." | Illinois, attributed to IDoA | IDoA, "I need assistance with end-of-life care such as:"; Illinois licensing | FOUND; same |
| 3 | establishment does not mean "A supportive living facility as described in Section 5-5.01a of the Illinois Public Aid Code" | Illinois ALSHA establishments; guide therefore excludes SLFs and nursing homes | 210 ILCS 9/10, "Assisted living establishment" item (12) (same item under shared housing) | FOUND by hand; same |
| 4 | Section 75 "begins: 'No individual shall be accepted for residency or remain in residence if the establishment cannot provide or secure appropriate services'" | ALSHA establishments, admission and continued residence | 210 ILCS 9/75(a) | FOUND by hand; same |
| 5 | (c) lists people who may not be accepted, e.g. "requires total assistance with 2 or more activities of daily living" | admission | 9/75(c)(3), lead-in "A person shall not be accepted for residency if:" | FOUND by hand; same |
| 6 | "A resident with a condition listed in items (1) through (15) of subsection (c) shall have his or her residency terminated." | current residents | 9/75(d) | FOUND by hand; same |
| 7 | (f) hospice sentence | terminally ill residents in ALSHA establishments, licensed hospice or home health professional, establishment and all parties agree | 9/75(f) | FOUND by hand; same |
| 8 | 295.2000 repeats the sentence and attributes it to Section 75(f) | IDPH rule for assisted living and shared housing | 77 Ill. Adm. Code 295.2000(f), "(Section 75(f) of the Act)" | holds; same |
| 9 | Three-part reading; "the text of subsection (f) does not oblige a community to give" agreement | ALSHA residents | 9/75(f) text ("and the establishment and all parties agree") | holds; same (stated as a reading of the text) |
| 10 | (f) names only (d), not (e); (e) quote "Residency shall be terminated when services available ... no longer adequate..." | ALSHA residents | 9/75(e) | FOUND by hand; holds; same |
| 11 | (f) is about residents and "continued residency"; does not mention admission | admission vs residence | 9/75(f) | FOUND by hand (short term); holds; same |
| 12 | Section 150 (a) "In addition to this Section, Alzheimer and dementia programs shall comply with all of the other provisions of this Act." | dementia programs in ALSHA establishments | 210 ILCS 9/150(a) | FOUND by hand; same |
| 13 | Section 150 (c) "No person shall be accepted for residency or remain in residence if the person's mental or physical condition..." | dementia programs | 9/150(c) | FOUND by hand; same |
| 14 | "Section 150 does not mention hospice" | 9/150 | 9/150 | holds |
| 15 | "Once you choose hospice care, your hospice benefit should cover everything you need." | Medicare hospice benefit | Medicare.gov, "Coverage details" (spacing difference only, from the glossary tooltip) | FOUND; same |
| 16 | Plan of care can include aide and homemaker services, nursing and medical services, drugs for pain and symptom management, medical supplies, social services, spiritual and grief counseling, "Depending on the illness" | Medicare hospice | Medicare.gov "Coverage details": "Depending on your terminal illness and related conditions, your plan of care might include any or all of these services" | holds; same |
| 17 | "Your hospice benefit doesn't cover room and board." | Medicare hospice, parent in a facility | Booklet 02154, list of what Medicare won't cover once hospice starts, "Room and board." | FOUND; same |
| 18 | "You may have to pay for room and board if you live in a facility (like a nursing home) and choose to get hospice care." | parent in assisted living on Medicare hospice | Medicare.gov "Costs"; any facility where the person lives | FOUND; same |
| 19 | Booklet: if the hospice team decides on short-term inpatient or respite care that it arranges, Medicare covers that stay | Medicare hospice | Booklet, "Room and board." item: "Medicare will cover your stay in the facility. You may have to pay a small copayment for the respite stay." | holds; same scope (copayment left out: see Recommended additions) |
| 20 | "Neither page sets out what an assisted living community charges while hospice visits" | Medicare.gov page and booklet | both pages read today: no such charge | holds |
| 21 | Medicare Advantage: Original Medicare covers everything related to the terminal illness once hospice starts, even if your parent stays in the plan; plan can still cover unrelated services | parent in a Medicare Advantage Plan | Medicare.gov "What if I'm in a Medicare Advantage Plan or other Medicare health plan?" | holds; same (source also covers "other Medicare health plan") |
| 22 | "Hospice is covered by Medicare, Medicaid and most private insurance plans." | general, Illinois agency | IDoA, end-of-life care section; general | FOUND; same (guide does not extend it to room and board) |
| 23 | SLP is "an affordable assisted living model that it administers" (HFS) | Illinois SLP | HFS SLP Resident Fact Sheet, "What:" | holds; same |
| 24 | HFS fact sheet "does not mention hospice" | HFS fact sheet | page read today: no "hospice" | holds |
| 25 | Booklet dated March 2026; "read ... on 12 December 2026" | n/a | booklet footer "CMS Product No. 02154 • March 2026" | holds |
| 26 | Advice: ask the community in writing about agreement, charges, choice of hospice, admission on hospice, notice | family choosing or keeping an ALSHA community | 9/75(f), (e), (h) | holds; one addition recommended (75(h)) |
| 27 | Links: /guides/illinois-assisted-living-involuntary-move-out/, /guides/illinois-memory-care-assisted-living/, /guides/medicare-hospice-benefit-explained/, /guides/does-medicare-pay-for-palliative-care/, /guides/levels-of-senior-care-explained/, /sourcing/, /privacy.html, /#levels /#cost /#paying-nav /#tour /#assessment /#about | n/a | all present on origin/main (_dist), anchors present in _dist/index.html; link text matches target content (hearing request, hospice eligibility/cost/duration, memory care rules) | holds |

## Required corrections

None. Every quotation is FOUND (eight of them by my own reading of the ILGA pages the checker could not read), and no claim is used outside its source's scope.

## Recommended additions (apply as Improve; verify in a later session)

1. Under "Questions to ask", beside "Can we choose any licensed hospice, or do you work only with certain ones?": 210 ILCS 9/75(h): "Nothing in this Section is meant to limit a resident's right to choose his or her health care provider." Scope: residents of Illinois ALSHA establishments; Section 75 only (it does not by itself bind the community to a given hospice).
2. Where the guide says Medicare covers a short-term inpatient or respite stay the hospice arranges: booklet 02154, "Room and board." item: "You may have to pay a small copayment for the respite stay." Scope: Medicare hospice benefit, respite stays.
3. After the subsection (e) quotation: 9/75(e): "The establishment shall notify the resident and the resident's representative, if any, when there is a significant change in the resident's condition that affects the establishment's ability to meet the resident's needs." Scope: ALSHA residents and their representatives.
4. In the Medicare Advantage paragraph: Medicare.gov, "What if I'm in a Medicare Advantage Plan or other Medicare health plan?": "Your plan must help you locate a Medicare-approved hospice provider in your area." Scope: a parent in a Medicare Advantage Plan or other Medicare health plan.

Note (not a correction): the commit message's quotecheck line says 0 unreadable pages; today's run gives 4 unreadable. The quotations are confirmed above, but the ILGA ones rest on a WebFetch reading, not a raw-text diff.

Quotations checked: 15. Claims scope-checked: 27. Scope defects: 0. Corrections required: 0.
Verdict: publish-ready
Reader: agent in cse_014eaiSaoeFCJMdE2tuhrFBc
Corrections applied: claude/hospice-assisted-living-guide b12ca81, 2026-12-12, cse_014eaiSaoeFCJMdE2tuhrFBc (four recommended additions; PR #276)

## Reader check 2026-12-12

Commit b12ca817, branch claude/hospice-assisted-living-guide, read in /tmp/reader-hospice-in-assisted-living-illinois-v. quotecheck: 18 quotations, 18 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 8 cited pages, 0 unreadable. The four ILGA pages were read from the checker's cache; I fetched 210 ILCS 9/75 myself (curl with the Sectigo intermediate in /tmp/loop/ops/certs) and it is byte-identical to the cached copy. Booklet 02154 ("CMS Product No. 02154 • March 2026") and the Medicare.gov hospice page re-fetched today; both still carry the quoted sentences. Links in the changed paragraphs (/guides/medicare-hospice-benefit-explained/, /guides/does-medicare-pay-for-palliative-care/) exist on origin/main.

- "Subsection (e) also says: 'The establishment shall notify the resident and the resident's representative, if any, when there is a significant change in the resident's condition that affects the establishment's ability to meet the resident's needs.'" Source: 210 ILCS 9/75(e), second sentence, same wording (Source: P.A. 103-444; 103-844; 104-191, eff. 1-1-26). Same scope (residents of ALSHA establishments and their representatives; the guide places it in its Section 75 paragraph).
- "...Medicare covers that stay; for a respite stay it adds: 'You may have to pay a small copayment for the respite stay.'" Source: booklet 02154, list of what Medicare won't cover once the hospice benefit starts, item "Room and board.": "However, if the hospice team determines you need short-term inpatient or respite care services that they arrange, Medicare will cover your stay in the facility. You may have to pay a small copayment for the respite stay." Same scope (Medicare hospice benefit, respite stays the hospice team arranges).
- "Medicare.gov adds: 'Your plan must help you locate a Medicare-approved hospice provider in your area.'" Source: Medicare.gov hospice-care, "What if I'm in a Medicare Advantage Plan or other Medicare health plan?": "If you're in a Medicare Advantage Plan or other Medicare health plan: Your plan must help you locate a Medicare-approved hospice provider in your area." Same scope: the sentence continues the paragraph that opens "For a parent in a Medicare Advantage Plan, Medicare.gov says", and "adds" ties it to that case (the source also covers "other Medicare health plan"; the guide's narrower wording is not wrong).
- "Can we choose any licensed hospice, or do you work only with certain ones? Section 75(h) of the Act says: 'Nothing in this Section is meant to limit a resident's right to choose his or her health care provider.'" Source: 210 ILCS 9/75(h), second sentence, same wording. SCOPE DEFECT: the next subsection limits it. 9/75(i): "Subsection (h) is not applicable to residents admitted to an assisted living establishment under a life care contract as defined in the Life Care Facilities Act if the life care facility has both an assisted living establishment and a skilled nursing facility." The guide presents 75(h) as applying to every resident, and its Evanston readers include families in life plan (life care) communities. Corrected sentence: "Section 75(h) of the Act says: “Nothing in this Section is meant to limit a resident’s right to choose his or her health care provider.” Subsection (i) adds: “Subsection (h) is not applicable to residents admitted to an assisted living establishment under a life care contract as defined in the Life Care Facilities Act if the life care facility has both an assisted living establishment and a skilled nursing facility.”" (The earlier packet's Recommended addition 1 gave the scope as "Section 75 only" and missed subsection (i).)

Quotations checked: 4. Claims scope-checked: 4. Scope defects: 1. Corrections required: 1.
Reopened: 75(h) quotation in "Questions to ask" is presented for every resident, but 210 ILCS 9/75(i) says subsection (h) does not apply to residents admitted under a life care contract to a life care facility that has both assisted living and a skilled nursing facility; add the subsection (i) sentence as above.
Reader: agent in cse_014eaiSaoeFCJMdE2tuhrFBc
Corrections applied: claude/hospice-assisted-living-guide 7fe146d, 2026-12-12, cse_014eaiSaoeFCJMdE2tuhrFBc (75(i) sentence after the 75(h) quotation, per the reader check)

## Reader check 2026-12-12 (commit 7fe146d)

Commit 7fe146d6, branch claude/hospice-assisted-living-guide, read in /tmp/reader-hospice-in-assisted-living-illinois-v2. quotecheck: 19 quotations, 19 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 1 short term found; 8 cited pages, 0 unreadable. I fetched 210 ILCS 9/75 myself (curl with the Sectigo intermediate, HTTP 200; Source: P.A. 103-444, eff. 1-1-24; 103-844, eff. 7-1-25; 104-191, eff. 1-1-26): (h) and (i) read as quoted. The commit changes only this sentence (build-guides.py and _dist identical); no links added or changed.

- "Can we choose any licensed hospice, or do you work only with certain ones? Section 75(h) of the Act says: 'Nothing in this Section is meant to limit a resident's right to choose his or her health care provider.' Subsection (i) adds: 'Subsection (h) is not applicable to residents admitted to an assisted living establishment under a life care contract as defined in the Life Care Facilities Act if the life care facility has both an assisted living establishment and a skilled nursing facility.'" Source: 210 ILCS 9/75(h), second sentence, and 9/75(i), first sentence, both character for character. Same scope: the guide now states, in the same item, the life care contract exception that (i) puts on (h), so the 75(h) right is no longer shown as applying to every resident. The earlier reopening is closed.

Quotations checked: 2. Claims scope-checked: 1. Scope defects: 0. Corrections required: 0.
Corrections verified
Reader: agent in cse_014eaiSaoeFCJMdE2tuhrFBc
Corrections verified: 2026-12-12, agent in cse_014eaiSaoeFCJMdE2tuhrFBc (b12ca81 three additions same scope; 7fe146d 75(i) scope)
