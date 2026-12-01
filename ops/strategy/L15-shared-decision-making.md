# L15. AHRQ's SHARE approach on the assisted living landing page: whose wishes does the page ask about? (1 Dec 2026)

## Source
Read 1 Dec 2026 on ahrq.gov: "The SHARE Approach Essential Steps of Shared Decision Making" (health-literacy/professional-training/shared-decision/tools/share-poster.html, last reviewed September 2020), the opening of "The SHARE Approach: Putting Shared Decisionmaking Into Practice: A User's Guide for Clinical Teams" (.../shared-decision/tool/resource-8.html, which notes that references to patients include caregivers and family members), the current programme page (sdm/share-approach/index.html, last reviewed February 2026) and its fact sheet PDF (October 2024). The training videos and the facilitator's guide were not read.

## The idea
A good decision about care has five parts: tell the person a choice exists and bring them into it (Seek); compare the options with their benefits and harms (Help); find out what matters most to the person (Assess); decide together and set a next step (Reach); come back later and check how it is working (Evaluate). AHRQ says the steps overlap and need not run in order.

## Us today
Read 1 Dec 2026 on main (a376f81), /assisted-living-evanston/, the page the assisted living searches land on and the only page with two tour asks:
- Seek: partly. "You do not have to choose a community today" says a choice exists; nothing brings the parent into it. Every step is addressed to the adult child.
- Help: yes. Levels of care compared, other types of care, cost with its limits.
- Assess: missing. "Describe the help your parent needs now" asks about needs; nothing asks what the parent wants or fears.
- Reach: yes. A shortlist, the tour questions, the tour request.
- Evaluate: partly, as tour questions about changing needs.
Measured 4 Nov-1 Dec (loopctl outcomes): 41 genuine visitors, 1 assessment start, 0 tour requests.

## The gap
The step AHRQ calls Assess, and the parent's own part in Seek, are absent from the page families meet just before the tour request. A family that tours without the parent's wishes in hand compares buildings, not fit.

## Applied today
Branch claude/al-evanston-what-matters, commit 19274e3 from main a376f81: one list item, "Ask your parent what matters most", first in "How to find and check Evanston communities": ask what they most want to keep and what worries them about a move, take those answers on every visit, bring the parent along when you can. No claim, no source needed, no form, consent or Westminster Place text touched. Build clean; test.js, check-guides.js, test_paying_nav, every tools/test_*, direct_inquiry_consistency pass; check-mobile-nav not run here (websockets missing). Today's three live-page slots are used (#131, #132, #134, #139), so the pull request is opened in the next slot by task ACQ-400 (key improve:al-evanston-what-matters).

## One test
Metric: tour-form views and tour requests from /assisted-living-evanston/ (ref carry) in the 28 days after merge against the 28 before. Kill date: 28 days after merge; take the line out only if a reader or a family says it gets in the way.

## Needs Joseph
nothing.

## Not applied, and why
Decision aids and teach-back are clinician tools for a conversation; the page is not one. A follow-up "check in after the move" (Evaluate) would need a contact or reminder the site does not collect: not applied.
