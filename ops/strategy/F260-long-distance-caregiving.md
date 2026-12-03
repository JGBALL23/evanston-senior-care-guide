# F260: NIA on long-distance caregiving

**Source** (read 3 Dec 2026): nia.nih.gov, "Long-distance caregiving" (topic page) and "What Is Long-Distance Caregiving?" (content reviewed 12 Oct 2023). The URL named in the question ("Getting Started with Long-Distance Caregiving") now returns 404; the topic page replaced it.

**The idea.** NIA defines a long-distance caregiver as someone who lives an hour or more away. It lists what can be done from far away (finances, arranging in-home care, paperwork, advance care planning, researching long-term care options such as assisted living), tools to stay connected (a shared contact list, a shared calendar, joining telehealth visits and video meetings with an assisted living team, with permission), how to use a short visit (agree priorities beforehand with the parent and the primary caregiver, do what can only be done in town, still make time just to be together), and supporting the sibling who lives closest, including choosing a facility together and coordinating a move.

**Us today.** No live page, draft or queued task mentions long-distance caregiving (grep of build-guides.py on main b7e3a41 and drafts, DEMAND.md, the loop queue, 3 Dec 2026). The nearest page is noticed-changes-in-parent-holiday-visit (live since 27 Nov), whose readers are often visiting from out of town.

**The gap.** A child who lives far away and is home for the holidays is the reader the holiday guide addresses, but nothing tells them what to settle before they leave, or that the trip they are on is the easy moment to see a community.

**One test.** Not run today. The only source read is on nia.nih.gov, which is not an allowed citation host (ROUTINE.md "Allowed citation hosts", enforced by check-guides.js); medicare.gov caregiver pages checked today (two URLs) returned 404. A section quoting NIA cannot pass the gate, and the gate is not the worker's to change. The live-page limit for the Chicago day of 3 Dec (3) is already used by PRs #160, #161, #162 and #164.

**Needs Joseph.** Nothing.

**Not applied, and why.** Any NIA quotation or figure on a page: citation-host gate. Adding the tour checklist download to the holiday guide: the checklist's placements are an owner-approved list in build-guides.py (TOUR_CHECKLIST comment).

**Verdict.** watch. Reopens when an allowed host (medicare.gov, cms.gov, *.illinois.gov, *.va.gov) publishes long-distance caregiving guidance, or when Joseph opens nih.gov as a citation host.
