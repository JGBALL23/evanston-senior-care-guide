# Counting interest in communities without counting people (design of 19 Dec 2026; NOT BUILT)

The owner, 19 Dec 2026, 18:25 Chicago: "Develop a privacy-conscious measurement strategy for community interest and outbound tour clicks. Distinguish clicks, inquiries, tours and confirmed move-ins."

Status: a design for his decision. Nothing here is live. His words of 16 Dec stand: "Do not expand tracking, collect additional personal information, or change existing privacy safeguards." No step below is added without his yes.

## Five things that are not the same

| What | What it means | Who can know it | How it is known here |
|---|---|---|---|
| Interest | a community's card or record page was opened | this site | the host's totals for the page (already in the privacy notice); nothing new |
| Click | a reader followed this site's link to the community's own site | this site, only if the step is counted | today for two destinations only: /t/westminster-website-click.txt and /t/state-directory-click.txt |
| Inquiry | the family asked the community something | whoever receives it | only through this guide's own form, which serves Westminster Place (inquiry-submitted and the notification email). For every other community this site cannot know |
| Tour | a visit took place | the community and the family | only as "confirmed by the community" or "confirmed by the family", with the date. Never inferred |
| Move-in | a resident moved in | the community and the family | the same rule as a tour |

A click is written as a click everywhere: never "lead", "referral", "tour" or "inquiry".

## The one addition proposed

The site already counts steps with empty files under /t/ (app.js, FUNNEL): no cookie, no visitor ID, a count of actions and not of people. The addition uses the same mechanism and nothing else.

- /t/hub-view.txt: the page of all communities was opened.
- /t/community-click-<slug>.txt: a reader followed the link to that community's own site. One empty file per community, written by the build from the register, so the host's totals match an exact path. It carries the same one-word arrival note (?s=) as every other step.
- The link itself keeps the community's real address, so the reader sees where it leads. No redirect through this site.
- Westminster Place keeps the steps it has (form view, submitted, saved, inquiry-submitted, website click). Nothing about its form changes.
- Not proposed: counting which filter was chosen, how far a page was scrolled, or anything per visitor.

## What is never collected

No cookie, no identifier, no fingerprint, no use of an IP address, no order of steps for one visitor, nothing the reader typed. Nothing is sent to a community beyond what any link sends.

## Small numbers

Counts are kept by week. A community's count under 5 in a week is written "under 5". No note is made on a single click, and no two counts are joined to describe one visit (the owner's rule of 16 Dec).

## Where the numbers are kept

ops/cloud.json is public: it gets one total, clicks to all communities' own sites together. Counts per community describe businesses and are kept only in the private table.

## The referring site

The site's headers send strict-origin-when-cross-origin: another site sees this site's name and never the page. Pull request #439 sets no-referrer on its page, which hides the name as well. Which of the two the page of communities uses is the owner's choice; this design assumes the site's existing header and adds no tag to outside links.

## The privacy notice

test.js holds the notice and the code together, so the notice changes in the same commit. One line for his approval, in the list "What exactly is counted?": "Following a link from this site to a community's own website, counted for that community and never for you".

## What it will show, and what it cannot

It will show whether the page of communities is used, which kinds of care readers go on to, and how many follow a link for each hundred who open the page. It cannot show an inquiry, a tour or a move-in at any community except through this guide's own form.

## The even-treatment check

Each week, Westminster Place's share of all next steps taken from the page (its form opened, its site followed) stands beside every other community's share. If the one community with a form on this site takes most of the next steps, the page is working as that community's entrance, and that is for the owner to weigh.

## Needs his yes before anything is built

1. The two new steps. 2. The line in the privacy notice. 3. The referring-site choice. 4. Per-community counts kept only in the private table.

## Later, each its own decision

- The family's own word: one optional question to people who used this guide's form (new personal information: his rule of 16 Dec).
- A community's confirmation: needs a relationship with that community, which he deferred on 19 Dec.
