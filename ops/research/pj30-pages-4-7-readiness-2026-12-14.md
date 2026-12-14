# PJ30 pages 4 to 7: what may change on 15 Dec (read 14 Dec 2026)

Lens local-seo, Strategy Lab sprint, session cse_014eaiSeCtKnVc554pgHciQ7. Prepared so the 15 Dec session can open the day's PJ30 pull requests without re-reading, and without breaking the 28-day rule (ANNEX keep e: never plan a second change to an element changed in the last 28 days; measure the first one).

## Last title or description change, from main's git history (build-guides.py, read 14 Dec)

| Page (PJ30 order) | Title/description last changed | 28 days end | 15 Dec: title/description |
|---|---|---|---|
| 4 illinois-care-facility-complaint | 5 Dec 2026, commit 366d682 (PR #198, seven guides' titles) | 2 Jan 2027 | NOT allowed; measure #198 first |
| 5 illinois-nursing-home-preadmission-screening | 26 Nov 2026, commit a5f47a5 (ACQ-005 / PR #92) | 24 Dec 2026 | NOT allowed before 24 Dec |
| 6 illinois-assisted-living-involuntary-move-out | unchanged since publish, 23 Nov 2026 (ae266a5) | passed | allowed |
| 7 illinois-benefit-access-program | 5 Dec 2026, commit 366d682 (PR #198) | 2 Jan 2027 | NOT allowed |

Other elements on 4 and 6 changed 12-13 Dec (named next step under the short answer, commits 705a6e8 and 3bd9b59; Evanston ombudsman hotline c05bf16, 7481cb1). PR #319 (open) changes page 4's body. So on 15 Dec page 6 is the only page where PJ30's full recipe (title, description, first sentences) is allowed; on 4, 5 and 7 only true inbound links from high-impression guides remain, and only where that link list was not changed in 28 days.

## Page 6: today's results pages (WebSearch, 14 Dec 2026; title lists, not a live Google page)

Queries: "can an assisted living evict you illinois"; "illinois assisted living involuntary discharge notice"; "assisted living 30 day notice illinois". Our site appears in none.
- Top results are official or legal text: IDPH's Involuntary Termination of Residency form (idph.illinois.gov/forms/ohcr/ITR_Termination.pdf), 77 Ill. Adm. Code 295.2010 (Justia, ilga.gov), 210 ILCS 9/80, the supportive-living discharge rule (89 Ill. Adm. Code 146.255), and Illinois Legal Aid Online's general eviction pages; one national consumer page (Caring.com, "Can Assisted Living Kick You Out?").
- Words in the titles: "termination of residency", "discharge", "involuntary"; "evict/eviction" only on the legal-aid pages; nobody's title gives the answer (30 days' written notice, appeal, stay until the decision).
- Current title: "Can an Illinois Assisted Living Make Your Parent Move Out?" (no query word: evict, discharge, notice, 30 days).

## Proposed change for page 6 (to be built, checked and reader-verified on 15 Dec; no fact changes)

- Title, query words plus the answer, about 60 characters before the suffix, e.g.: "Illinois Assisted Living Eviction: 30 Days' Notice and Appeal". Wording must stay true to the page: the page says the facility ends a stay only through the formal termination process; "eviction" is the family's word, used in the title, while the body keeps the state's term.
- Description: lead with "30 days' written notice" and "the right to appeal and stay until a decision", both already sourced on the page to IDPH's form; add "discharge" once.
- First sentence of the short answer: already answers; consider naming "involuntary termination of residency (discharge)" so the state's term and the family's word meet.
- Inbound links: 13 guides already link it; add none unless a high-impression guide (Medicare guide first) has a true place for it.
- Every touched fact re-read at IDPH's form and 210 ILCS 9/80 the same day; independent reader on every changed sentence; suites as usual.

## Next pages instead of 4, 5, 7 on 15 Dec

Measured, not rebuilt: 4 and 7 at the first Search Console read after 2 Jan, 5 after 24 Dec. The day's remaining PJ30 room can go to the next page in the order with no title change in 28 days.

## Built the same evening (14 Dec)

Branch claude/near-page-one-move-out, commit f447bca, from main: title "Illinois Assisted Living Eviction: 30 Days' Notice and Appeal"; description "Can an Illinois assisted living evict a resident? Only by formal notice: 30 days in writing except in an emergency, and a right to appeal and stay." (147 characters; the first draft said "Only with 30 days'", which the page's own emergency waiver makes false, so it was changed before checks). No fact or body sentence changed. Checks: test.js 821/821, check-guides 8521 passed 0 failed, simple_first 381/381. Independent reader (fresh agent, IDPH ITR form read today; 210 ILCS 9/80 via FindLaw mirror, ilga.gov 403 to it): Verdict holds; notes: "eviction" is the family's word, not the sources' (court process in Illinois law generally), and the stay starts once a hearing is requested. No pull request tonight: the day's live-page allowance is used; the 15 Dec session opens it as the day's first PJ30 PR from this branch, rebased if main moved.

Page 5's allowed element, built the same evening: branch claude/near-page-one-preadmission-link, commit 3958149: one true inbound link to illinois-nursing-home-preadmission-screening from illinois-medicaid-long-term-care's "How to apply" paragraph (text unchanged since 15 Nov), "The guide to Illinois's nursing home pre-admission screening explains that screening." Other candidate places were changed inside 28 days (Medicare guide short answer 5 Dec; assisted-living-money-runs-out paragraph 2 Dec) and were left alone. Suites pass (821/821; 8521/0; 381/381). Independent reader: Verdict holds (the linked guide explains the DON needs screening and HFS 3191's rule). PR on 15 Dec, after page 6's, within that day's allowance.
