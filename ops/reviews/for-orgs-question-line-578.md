# Reader check of #578 at 8770d3a4, 27 December 2026

Commit 8770d3a4 (one commit on claude/question-line-20261227, #576) adds one paragraph to /for-organizations/, under "Which page to give a family", in build-guides.py (build_for_orgs) and _dist/for-organizations/index.html. Its sentences, checked one by one:

1. "A family whose question is not answered on any of these pages can email it to hello@evanstonseniorcareguide.com, from the line at the end of each guide, and gets a free answer by email that points to the page of this guide or the public office that answers it." Describes ask_line (build-guides.py, "QUESTION LINE"), the aside.bridge--ask in _dist/guides/*/index.html: "Have a question this page did not answer? Email it to hello@evanstonseniorcareguide.com. You get a free answer by email that points you to the page of this guide or the public office that answers it." Same scope. All 161 built guides carry the line exactly once. It is the last block of the guide's own text, directly above "Sources" (after that come only Sources, Related guides and the site-wide blocks), so "at the end of each guide" holds. The address is plain text here, with no mail link. That matches privacy.html#questions, "If you email a question": "Each guide carries an invitation to email a question to hello@evanstonseniorcareguide.com. The link opens your own email app". The sentence sends the family to the guide's line and claims no link on this page. Minor and not wrong: "these pages" also covers three PDF downloads in the list. The sentence says the line is on the guides, which is true.
2. "No name, medical details or account numbers are needed, and it is not for emergencies." Describes the second paragraph of the guide line ("No name, medical details or account numbers are needed. ... so this is not for emergencies.") and privacy.html#questions ("No name, medical details or account numbers are needed, and none are asked for."). Same scope, same words. The line also says an answer is not a decision on eligibility, coverage or savings and not a diagnosis. The paragraph leaves that out. This is a narrower statement, not a contradiction.
3. "How an emailed question is handled." (link to /privacy.html#questions) Describes privacy.html, h3 id="questions" "If you email a question". The id appears once there. This is the same link text and target the guide line uses. Same scope.

## (2) Built page _dist/for-organizations/index.html
- The paragraph appears once, in the section "Which page to give a family", directly after the list (ul.related__list) and before that section's </section>.
- No new mailto link. `git show 8770d3a4 -- _dist/for-organizations/index.html` adds 0 lines with mailto. The page has 2 mailto links, both already in the parent commit.
- The paragraph and the commit name no senior living community, link no tour request (#tour, ?tour=, #plan-visit) and do not mention AI tools. The page does have two "/#tour" ("Tour questions") links in the site navigation. Those were already in the parent commit and were not touched by this change.

## (3) Build and tests
- python3 build-guides.py: "sitemap.xml regenerated with 167 URLs". After it, `git status --porcelain` is empty.
- node test.js: "866/866 passed".
- node check-guides.js: "12820 passed, 0 failed   (12820 checks)".

## (4) Rendering (Playwright Chromium, local static server over _dist)
- 390 px: scrollWidth 390 = clientWidth 390. No element extends past the right edge. The paragraph is 343 px wide.
- 1280 px: scrollWidth 1280 = clientWidth 1280. No element extends past the right edge. The paragraph is 680 px wide.
- At both widths, clicking the link goes to /privacy.html#questions. After the smooth scroll the heading "If you email a question" sits about 20 px below the top of the viewport. The privacy page does not overflow at either width.

Corrections verified
Reader: agent in cse_014eaiSc2qXwuceBnybbNvx2
