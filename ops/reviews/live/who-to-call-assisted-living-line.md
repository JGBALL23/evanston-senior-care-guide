# who-to-call-assisted-living-line (PR #423)

Commit c0b8f36b on claude/who-to-call-assisted-living-line adds one sentence each to evanston-who-to-call, skokie-who-to-call and morton-grove-who-to-call (IDPH complaint line for licensed assisted living), the gap the reader of lincolnwood-who-to-call found. Built by cse_014eaiSc3BrfGhbM3BfgiVHF.

## Reader review: morton-grove-who-to-call (commit c0b8f36b), 19 Dec 2026

Independent reader. Clone: /tmp/reader-morton-grove-who-to-call-al (branch claude/who-to-call-assisted-living-line). quotecheck: 17 quotations, 17 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 12 cited pages, 0 unreadable. I fetched both IDPH sources myself (complaints page HTML, complaint form PDF; both HTTP 200 today).

Changed sentence (section "Your parent may be unsafe, abused, neglected or exploited"): "For a parent in a licensed assisted living facility, the Illinois Department of Public Health's complaint form lists "nursing homes, skilled nursing homes, licensed facilities for individuals with intellectual disability, and assisted living facilities" among the places its Central Complaint Registry covers; its complaints page, read 19 December 2026, gives that registry's hotline as 800-252-4343, Monday to Friday 8:30 a.m. to 4:30 p.m."

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q6 | "nursing homes, skilled nursing homes, licensed facilities for individuals with intellectual disability, and assisted living facilities" | parent in a licensed assisted living facility, Illinois, any payer; "among the places its Central Complaint Registry covers" | IDPH Health Care Facility Complaint Form (PDF, top of form, no heading): "Complaints submitted on this form are limited to occurrences in hospitals, ... nursing homes, skilled nursing homes, licensed facilities for individuals with intellectual disability, and assisted living facilities." Illinois, IDPH-licensed facilities, no payer limit | same (word-perfect; strictly the form says complaints submitted on this form, which go to the Central Complaint Registry: acceptable) |
| F1 | Hotline 800-252-4343 | parent in licensed assisted living | Form: "Central Complaint Registry Hotline – 800-252-4343"; complaints page "Ways to File a Complaint > Phone": "Central Complaint Registry Hotline - 800-252-4343" | same |
| F2 | Hours "Monday to Friday 8:30 a.m. to 4:30 p.m." | given as the hours a family with a parent in assisted living can call | Complaints page, "Ways to File a Complaint > Phone": "Monday-Friday 8:30 a.m. to 4:30 p.m." That page's own scope sentence: "Complaints submitted to this site are limited to hospitals, home health agencies, hospices, ... and health maintenance organizations (HMOs)", which does not include nursing homes or assisted living. The form whose scope does include assisted living gives the same hotline as "Available 24 hours a day - 7 days per week" and says "If a resident's immediate health and/or safety are at risk please call 800-252-4343 to speak with an IDPH representative." | SCOPE DEFECT: the hours come from the page whose list leaves out assisted living, and they contradict the form that does cover it. A family reading this could hold off on an urgent call made outside business hours. Correction 1 below |
| D1 | "read 19 December 2026" | date the page was read | complaints page as it reads 19 Dec 2026 | same (page text matches today) |
| L1 | Links in the paragraph: /guides/illinois-care-facility-complaint/, /guides/illinois-elder-abuse-reporting/ | n/a | both exist on origin/main | same |
| L2 | Sources added: idph_ccr (complaints.html), idph_ccr_form (PDF) | n/a | both resolve, HTTP 200; both already cited on main | same |
| Q1-Q5, Q7-Q18 | Unchanged sentences, not in this commit | n/a | quotecheck FOUND | not reviewed for scope in this pass (unchanged) |

### Required corrections

1. (SCOPE DEFECT, F2) Replace the clause after the semicolon with a sentence that gives both sources' hours, each with its own scope:
   "...among the places complaints on that form can cover. The form gives the Central Complaint Registry Hotline, 800-252-4343, as "Available 24 hours a day - 7 days per week" and says: "If a resident's immediate health and/or safety are at risk please call 800-252-4343 to speak with an IDPH representative." IDPH's complaints page, read 19 December 2026, gives the same hotline's hours as Monday to Friday 8:30 a.m. to 4:30 p.m."
   Source sentences: form PDF (top of form): "Central Complaint Registry Hotline – 800-252-4343 / TTY for the Hearing Impaired Only – 800-547-0466 / Available 24 hours a day - 7 days per week"; "If a resident’s immediate health and/or safety are at risk please call 800-252-4343 to speak with an IDPH representative." (curly apostrophe in the source); form FAQ "Q. How do I file a complaint with the Department?": "By telephone, you may call the Department’s Central Complaint Registry, 24 hours a day/7 days a week at 800-252-4343." Complaints page, "Ways to File a Complaint": "Central Complaint Registry Hotline - 800-252-4343 Monday-Friday 8:30 a.m. to 4:30 p.m." (Copy the quoted words from the source exactly, including the curly apostrophe. Q6 itself needs no change; the clause "among the places its Central Complaint Registry covers" may stay.)

### Recommended additions (not defects; apply as Improve, verify later)

- TTY line: complaints page, "Ways to File a Complaint > Phone": "TTY for the Hearing Impaired Only- 800-547-0466". Scope: all callers to the Central Complaint Registry, Illinois.
- Filing online or by mail/email: complaints page: "Complaints can be submitted online by visiting the OHCR Portal and selecting File a Complaint"; form: email dph.ccr@illinois.gov, fax 217-524-8885. Scope: all IDPH complaints. Form: "Emails, facsimiles, and mailed complaint forms that are sent/received after 4:30p.m. will not be seen until next business day."

Quotations checked: 17. Claims scope-checked: 6. Scope defects: 1. Corrections required: 1.
Verdict: publish-ready after corrections (one scope defect: the IDPH hotline hours are taken from a page whose complaint list leaves out assisted living, and the form covering assisted living says 24 hours a day, 7 days a week)

## Reader review, evanston-who-to-call (19 Dec 2026)

Independent reader. Clone: /tmp/reader-evanston-who-to-call-al at claude/who-to-call-assisted-living-line (c0b8f36b). quotecheck: 17 quotations, 17 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 23 cited pages, 0 unreadable. I fetched both new sources myself on 19 Dec 2026 (IDPH complaints page, HTML; IDPH Health Care Facility Complaint Form, PDF dated 20210625).

Changed sentence (section "Your parent may be unsafe, abused, neglected or exploited"): "For a parent in a licensed assisted living facility, the Illinois Department of Public Health's complaint form lists "nursing homes, skilled nursing homes, licensed facilities for individuals with intellectual disability, and assisted living facilities" among the places its Central Complaint Registry covers; its complaints page, read 19 December 2026, gives that registry's hotline as 800-252-4343, Monday to Friday 8:30 a.m. to 4:30 p.m." Sources added to the page: idph_ccr, idph_ccr_form.

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | Quotation: "nursing homes, skilled nursing homes, licensed facilities for individuals with intellectual disability, and assisted living facilities" | Licensed assisted living facility in Illinois; the parent living there; IDPH Central Complaint Registry; any payer | Complaint form, page 1, no heading (Directions paragraph): "Complaints submitted on this form are limited to occurrences in hospitals, ... nursing homes, skilled nursing homes, licensed facilities for individuals with intellectual disability, and assisted living facilities. The Department's Central Complaint Registry is limited to mandates provided in the licensing acts, regulations, ..." Form is addressed to the Central Complaint Registry. Illinois; no payer limit; covers assisted living facilities (licensed scope implied by "licensing acts") | Same. Word for word FOUND; "among the places" correctly signals a partial list; "licensed" matches the source's licensing-acts limit |
| 2 | Hotline 800-252-4343 for that registry | Same as row 1 | Complaints page, "Ways to File a Complaint" > "Phone": "Central Complaint Registry Hotline - 800-252-4343" | Same |
| 3 | Hours Monday to Friday 8:30 a.m. to 4:30 p.m., attributed to the complaints page read 19 Dec 2026 | Same; date-stamped to the page | Complaints page, "Phone": "Monday-Friday 8:30 a.m. to 4:30 p.m." (checked today) | Same. Note: the 2021 form calls the same number "Available 24 hours a day - 7 days per week"; the guide attributes its hours to the newer page, so the claim holds as written (see Recommended additions) |
| 4 | Date "read 19 December 2026" | n/a | Page fetched today, 19 Dec 2026; text as quoted | Same |
| 5 | Links: new sources idph_ccr, idph_ccr_form; existing in-sentence-block links /guides/illinois-elder-abuse-reporting/, tel:+18002524343 | n/a | Both source keys exist on origin/main (build-guides.py lines 466-470) and both URLs load; /guides/illinois-elder-abuse-reporting/ exists on main. The new sentence itself carries no link | Same |
| 6 | Advice (e): whom to call for a parent in licensed assisted living | Family of a parent in an Illinois licensed assisted living facility | As rows 1-3 | Right line for this reader. Gaps listed under Recommended additions |

Required corrections: none. No NEAR MATCH, no NOT FOUND, no scope defect, no figure or date out of step with today's source, no broken link.

Recommended additions (not defects; apply as Improve, verify in a later session):
1. Written route and urgent cases. Source (complaint form, page 1, Directions; scope: complaints about the listed facilities, assisted living included): "You may download this form, complete the information, and mail, fax, or email it to the Illinois Department of Public Health's Central Complaint Registry" (email dph.ccr@illinois.gov, fax 217-524-8885), and "Emails, facsimiles, and mailed complaint forms that are sent/received after 4:30p.m. will not be seen until next business day. If a resident's immediate health and/or safety are at risk please call 800-252-4343 to speak with an IDPH representative." A family calling outside the page's hours needs to know the written route and that forms wait until the next business day; the page already says to call 911 first in danger. Do not point this reader to the online portal on the complaints page: that page says "Complaints submitted to this site are limited to hospitals, home health agencies, ..." and its list does not include assisted living.
2. Same number, stated plainly. The sentence before gives 1-800-252-4343 as the Nursing Home Complaint Hotline and the new one gives 800-252-4343 for the registry. Saying that this is the same number would spare the reader the confusion. Also, the 2021 form calls the line "Available 24 hours a day - 7 days per week" while the current page gives weekday hours. The guide could say the two IDPH documents differ on hours, as the page did on 19 December 2026.

Quotations checked: 17. Claims scope-checked: 6. Scope defects: 0. Corrections required: 0.
Verdict: publish-ready

## Independent reader: skokie-who-to-call (commit c0b8f36b), 19 December 2026

Read in /tmp/reader-skokie-who-to-call-al (branch claude/who-to-call-assisted-living-line). quotecheck: 19 quotations, 19 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 20 cited pages, 0 unreadable. The commit changes one sentence in the body ("Your parent may be unsafe, abused, neglected or exploited") and adds two sources (idph_ccr, idph_ccr_form). I fetched both IDPH pages myself on 19 Dec 2026, and also the Department on Aging's Report Abuse page.

### Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | IDPH complaint form lists "nursing homes, skilled nursing homes, licensed facilities for individuals with intellectual disability, and assisted living facilities" "among the places its Central Complaint Registry covers" | The registry as a whole, for a parent in licensed assisted living, Illinois | Form IOCI 20-202, top of page 1 (no heading): "Complaints submitted on this form are limited to occurrences in hospitals, ... nursing homes, skilled nursing homes, licensed facilities for individuals with intellectual disability, and assisted living facilities." The list covers complaints submitted **on this form**. The complaints page (dph.illinois.gov, intro) gives a different list for complaints "submitted to this site", and that list names neither nursing homes nor assisted living. So the coverage list depends on the channel. | SCOPE DEFECT: quoted word for word, but the source's list belongs to the form, not to the registry in every channel (see correction 1) |
| 2 | Registry hotline 800-252-4343 | Licensed assisted living, Illinois | Complaints page, "Ways to File a Complaint > Phone": "Central Complaint Registry Hotline - 800-252-4343"; the form gives the same number | same |
| 3 | Hours "Monday to Friday 8:30 a.m. to 4:30 p.m.", from the complaints page read 19 Dec 2026 | Hotline hours | Complaints page, "Phone": "Monday-Friday 8:30 a.m. to 4:30 p.m." (matches today). The form, also cited, says the hotline is "Available 24 hours a day - 7 days per week". | same as attributed, but the other cited source conflicts with it (Recommended addition A) |
| 4 | "read 19 December 2026" | Date of reading | Fetched 19 Dec 2026; the text matches | same |
| 5 | Setting: "a parent in a licensed assisted living facility" | Assisted living, Illinois, the resident | The form says "assisted living facilities" (IDPH-licensed); Illinois | same |
| 6 | Footer: "Every figure on this page was read from the source listed above on 15 December 2026" | Every figure on the page | The new hours and number were read 19 Dec 2026, as the new sentence itself says | DEFECT (date): the footer is no longer true (correction 2) |
| 7 | Link: dph.illinois.gov/.../complaints.html (new source) | | Cited on main as idph_ccr; loads today | same |
| 8 | Link: .../healthcarefacilitycomplaintform20210625.pdf (new source) | | Cited on main as idph_ccr_form; loads today | same |
| 9 | Links in the changed paragraph: /guides/illinois-care-facility-complaint/, /guides/illinois-elder-abuse-reporting/ | | Both exist in _dist on origin/main | same |
| 10 | Advice: call 800-252-4343 about a parent in assisted living | A family with a concern about a parent in licensed assisted living | The form says: "If a resident's immediate health and/or safety are at risk please call 800-252-4343 to speak with an IDPH representative." The guide's illinois-care-facility-complaint page on main already gives both the 24/7 and the weekday statements. | Right line; leaves out a further option (Recommended additions A, B) |

The other 18 quotations on the page were not changed by this commit. All of them are FOUND.

### Required corrections

1. **Scope of the coverage list (row 1).** Source sentence (IDPH Health Care Facility Complaint Form, p. 1): "Complaints submitted on this form are limited to occurrences in hospitals, ... nursing homes, skilled nursing homes, licensed facilities for individuals with intellectual disability, and assisted living facilities." Source sentence (complaints page, intro): "Complaints submitted to this site are limited to hospitals, home health agencies, ... and health maintenance organizations (HMOs)." (Neither nursing homes nor assisted living is named.) Corrected sentence:
   "For a parent in a licensed assisted living facility, the Illinois Department of Public Health's complaint form for its Central Complaint Registry says complaints submitted on it are limited to occurrences in places that include &ldquo;nursing homes, skilled nursing homes, licensed facilities for individuals with intellectual disability, and assisted living facilities&rdquo; (the department's online complaint site lists neither nursing homes nor assisted living, so use the phone line or the form); its complaints page, read 19 December 2026, gives the registry's hotline as 800-252-4343, Monday to Friday 8:30 a.m. to 4:30 p.m."
2. **Footer date (row 6).** "Every figure on this page was read from the source listed above on 15 December 2026" is now wrong for the IDPH line. Change it to something like "...on 15 December 2026, except the IDPH complaint line, read 19 December 2026", or bring the page's date of reading up to date.

### Recommended additions (Improve; a later session verifies them)

A. The form gives other hours for the same hotline. The form (p. 1, under the hotline numbers) says: "Available 24 hours a day - 7 days per week". It applies to the Central Complaint Registry Hotline for every facility on the form, assisted living included. The guide cites the form but gives only the page's weekday hours. Say that the two sources differ, as illinois-care-facility-complaint on main already does.
B. The form (p. 1, after the coverage paragraph) says: "If a resident's immediate health and/or safety are at risk please call 800-252-4343 to speak with an IDPH representative." This applies to residents of the facilities on the form, assisted living included. A family facing urgent risk needs it. (The paragraph already says to call 911 first when someone is in danger.)
C. (Not changed by this commit, noted only.) The ombudsman sentence says "a nursing home or other long-term care facility". It does not say whether that includes assisted living.

Quotations checked: 1 (the changed sentence; quotecheck FOUND all 19 on the page). Claims scope-checked: 10. Scope defects: 1. Corrections required: 2.
Verdict: publish-ready after corrections (the coverage quote must be scoped to the form rather than the whole registry, and the footer's 15 December reading date must allow for the 19 December IDPH reading)
Reader: agents in cse_014eaiSc3BrfGhbM3BfgiVHF
Corrections applied: 6086fb91 (form's 24/7 line beside the page's weekday hours) and 0033e106 (the form's list scoped to the form), 2026-12-19, cse_014eaiSc3BrfGhbM3BfgiVHF
