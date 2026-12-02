# F37: W3C WAI on older web users

**Source** (read 2 Dec 2026): W3C WAI, "Older Users and Web Accessibility: Meeting the Needs of Ageing Web Users" (https://www.w3.org/WAI/older-users/); "Developing Websites for Older People: How WCAG 2.0 Applies" (https://www.w3.org/WAI/older-users/developing/); the overview of "Web Accessibility for Older Users: A Literature Review" (https://www.w3.org/WAI/older-users/literature/, a 2008 review W3C does not plan to update); the archived WAI-AGE project page.

**The idea.** Designing for older readers is mostly designing for disability: vision (contrast sensitivity, colour, near focus), dexterity ("click small targets"), hearing, and cognition (memory, "being easily distracted", following navigation). WAI maps each need to WCAG 2.0 criteria: text size 1.4.4, contrast 1.4.3 (4.5:1), clear links 2.4.4, consistent navigation 3.2.3, no movement or sound that distracts 2.2.2, help and error recovery 3.3.x. The review says an 80-year-old typically has much lower contrast sensitivity than a 20-year-old.

**Us today** (measured 2 Dec 2026 with Playwright on an iPhone 13 profile, on the live site): the top Search Console page (/guides/does-medicare-pay-for-senior-care/, 781 impressions in the 25 Nov read), /guides/va-caregiver-support-program/ and /assisted-living-evanston/. Body text is 18px with line height 22.7px. No tap target under 24px except inline links. No looping animation. Viewport allows zoom. **Contrast:** 9 to 17 text runs per page at 3.88:1. These are every 13.5px uppercase section label and the "Last reviewed" and "Written by" lines, all set in `--ink-faint` #6d8098 on #fbfaf7.

**The gap.** The section labels name each part of the page. A reader with low contrast sensitivity has the hardest time with exactly those labels, and they fail WCAG 1.4.3.

**Applied the same session.** Review PR #142 (claude/text-contrast-older-readers) changes one token, #6d8098 → #586a80 (same hue; 5.31:1 on paper, at least 4.65:1 on every site background). Measured on the built branch: 0 runs under 4.5:1 on all three pages. Every suite passes.

**One test.** Measure scroll depth and the clicks on the next step below the fold on the top guide for the 14 days after the deploy, against the 14 days before. Kill date: 14 days after the deploy, then keep the change or revert it.

**Needs Joseph:** nothing (the daily package carries the merge).

**Not applied, and why.** Larger default text: body text is already 18px. Fewer links per page: not measured as a fault. Target size: no fault found.
