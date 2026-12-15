# Live packet: illinois-medicaid-prepaid-funeral

Correction (ACQ-1040, 15 Dec 2026), from main d6aa5a0 as read 14 Dec 2026: the short answer and the section "Why the month you buy it matters" gave three earlier (retroactive) months with no mention of the 2027 change.

| Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|
| HFS decides eligibility for the three months before the month of application | every application, any year | HFS federal-changes FAQ: "Effective January 1, 2027, retroactive coverage will be decreased from 3 months to 2 months for all Illinois Medicaid customers." | SCOPE DEFECT for applications from 1 Jan 2027: corrected |

Required corrections
1. Short answer: "during the three months before the application" → "during the three months before the application (two for an application made from 1 January 2027)". Source sentence above, hfs.illinois.gov/info/fedresctr/faqshowwillfedchimpactmedicaid.html, read 15 Dec 2026.
2. Section "Why the month you buy it matters": a new paragraph quoting that sentence, with "For an application made in 2027 or later, count on at most two earlier months, not three." Source key hfs_fed_changes_medicare added to the guide's sources; reviewed 2026-12-15, listed 2026-12-12.

Quotations checked: 12. Claims scope-checked: 1. Scope defects: 1. Corrections required: 2.
Corrections applied: claude/accuracy-20261214 5700802, 2026-12-15, cse_014eaiSewzuQHXk7kxRt2JnK

## Reader check 2026-12-15

Read on claude/accuracy-20261214 at 5700802; quotecheck 12/12 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 5 cited pages, 0 unreadable; source page fetched again 15 Dec 2026 (HTTP 200). Links: the new source link resolves, the key hfs_fed_changes_medicare is already on main, and the internal links on the page all exist on main.

- Short answer: "If the contract is bought during the three months before the application (two for an application made from 1 January 2027), HFS counts it as exempt only from the month it was bought." Source: HFS federal-changes FAQ, under "When will H.R.1 changes begin impacting Medicaid members?": "Effective January 1, 2027, retroactive coverage will be decreased from 3 months to 2 months for all Illinois Medicaid customers." Also under "Limits to retroactive coverage. What is chaning and when?": "Beginning January 2027, Medicaid will only provide two months of retroactive coverage to eligible people at application instead of three months." The scope is the same: Illinois Medicaid, every group including people 65 and older, counted from the application from January 2027.
- New paragraph, "Why the month you buy it matters": "Effective January 1, 2027, retroactive coverage will be decreased from 3 months to 2 months for all Illinois Medicaid customers." This is quoted exactly from the same page and heading as above. The scope is the same: "all Illinois Medicaid customers" covers a parent applying for long-term care.
- New paragraph: "For an application made in 2027 or later, count on at most two earlier months, not three." Source: the "Limits to retroactive coverage" sentence above ("at application", "Beginning January 2027"). The scope is the same. The page gives the 5:00 p.m. 31 Dec 2026 cutoff only for ACA Adults, so the guide is right not to apply that cutoff to seniors.
- Unchanged sentence that the packet's table marks as corrected: "HFS also decides eligibility for the three months before the month of application." The source is changes.html, "Issue: Three Month Retroactivity", together with the FAQ sentence above. This is still a SCOPE DEFECT. The sentence states three months for every application, and the 2027 limit appears only in the next paragraph, not in the same sentence as the rule requires. Corrected sentence: "HFS also decides eligibility for the three months before the month of application (two for an application made from 1 January 2027)."
- Minor, not a scope defect: the label on the new source ("FAQ: Does this new law affect Medicare?") names a different question from the one quoted. The quoted sentence is under "When will H.R.1 changes begin impacting Medicaid members?". The key is shared with another guide, so either relabel it or give this guide its own key.

Reopened: the body sentence "HFS also decides eligibility for the three months before the month of application" still states three months for every application with no 2027 limit in the same sentence; correct it to "...(two for an application made from 1 January 2027)."

Reader: agent in cse_014eaiSewzuQHXk7kxRt2JnK
Corrections applied: claude/accuracy-20261214 f5dc502, 2026-12-15, cse_014eaiSewzuQHXk7kxRt2JnK (body sentence limited to 2027 in the same sentence; new source key hfs_fed_changes_retro labelled with its own FAQ heading)

## Reader check 2026-12-15

Read on claude/accuracy-20261214 at f5dc502; quotecheck 12/12 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 5 cited pages, 0 unreadable (short term "spend-down" not found is link text to a related guide, not a quotation, and is not in the changed sentences). FAQ page fetched again 15 Dec 2026 (HTTP 200). Links: the URL behind the new key hfs_fed_changes_retro is the same page already linked on main (origin/main build-guides.py); the changed sentences add no other links; build-guides.py and _dist carry the same text.

- Body, "Why the month you buy it matters": "HFS also decides eligibility for the three months before the month of application (two for an application made from 1 January 2027)." Source: changes.html, "Issue: Three Month Retroactivity" (three retroactive months, current rule), limited by the HFS federal-changes FAQ, under "When will H.R.1 changes begin impacting Medicaid members?": "Effective January 1, 2027, retroactive coverage will be decreased from 3 months to 2 months for all Illinois Medicaid customers." and under "Limits to retroactive coverage. What is chaning and when?": "Beginning January 2027, Medicaid will only provide two months of retroactive coverage to eligible people at application instead of three months." Same scope: Illinois Medicaid, all groups including adults 65 and older applying for long-term care, counted at application from January 2027; the 2027 limit is now in the same sentence. The next sentence's "all three of those months" describes the earlier rule and stays correct.
- Sources list label: "Illinois HFS — How will Federal changes impact Medicaid? (FAQ: When will H.R.1 changes begin impacting Medicaid members?)". The quoted sentence sits under that FAQ heading on the page as read today; the link resolves (HTTP 200). Same scope; the shared key hfs_fed_changes_medicare is left unchanged for the other guide.

Corrections verified
Reader: agent in cse_014eaiSewzuQHXk7kxRt2JnK
