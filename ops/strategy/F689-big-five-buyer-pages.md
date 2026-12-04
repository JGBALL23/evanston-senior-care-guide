# F689 Marcus Sheridan's Big 5 against the buyer pages (independent living, life plan, downsizing)

PLAN: bottleneck is reach (addendum CLIENT ACQUISITION FIRST, 3 Dec 2026: 5 search clicks in 28 days, no human reply to about 25 partner emails, no tour request). This block checks the buyer pages (lever 2) against the five topics buyers search before they ask for a visit.

Worked 4 Dec 2026 by the ESCG worker. Verdict: **act** (one live-page task proposed; one new page proposed for DEMAND.md).

## Source (all read 4 Dec 2026, curl)
- impactplus.com/learn/best-blog-topics-the-big-5-content-marketing-they-ask-you-answer: "What is The Big 5?", Marcus Sheridan's byline, read whole.
- impactplus.com/blog/the-big-5-how-to-write-great-problems-content: "3 Simple Steps for Creating Great 'Problems' Content", IMPACT trainer article, read whole.
- impactplus.com/blog/how-to-write-a-cost-article: IMPACT coach article on cost articles, read whole.
- riverpoolsandspas.com/blog/local/who-are-the-best-pool-builders-in-richmond-virginia-reviews-ratings: Sheridan's own company's local "best-of" page, read whole (the mechanism, not the wording).
- marcussheridan.com/blog/ and /blog/big-5-content-marketing: HTTP 404 today (as S04 found on 1 Dec).
- Ours: the live /guides/ index (67 guide links), drafts build-guides.py (62 slugs, raw.githubusercontent.com), the live pages /guides/independent-living-evanston/ and /guides/illinois-life-plan-contracts/ (headings and text), DEMAND.md on drafts, Google autocomplete (suggestqueries.google.com) for 19 buyer stems, and 24 CFR 100.305 (Cornell LII copy, as a pointer to the federal 55-and-older rule).

S04 (1 Dec) already applied the Big 5 to the whole site, mostly assisted living and payment. This note is the first to apply it to the buyer decisions the addendum names.

## The idea
Buyers read five kinds of answer before they contact anyone: cost, problems, comparisons, reviews, best-of. The two that most businesses avoid build the most trust: an honest list of the drawbacks, including "who this is not for", and a fair comparison that says openly which option the writer is tied to. A problems page lets the wrong-fit reader leave early and the right-fit reader arrive informed. Best-of, done honestly for a local market, is a plain list of who else exists, with no ranking. Cost pages work when they give the variables that move the price, even when no single figure exists.

## Us today
| Topic | Independent living | Life plan | Downsizing |
|---|---|---|---|
| Cost | live: "What it costs, and the figure this guide will not give you" (fee schedule, four items); PR #175 (staying home vs moving, ACQ-583) open | live: "What the two fees pay for", refund section | none, apart from PR #172 belongings guide (framed for assisted living) |
| Problems | scattered: "wrong setting" if care is needed, "easiest to choose too late", fee rises, extras billed on top; no section says "drawbacks" | live: refund delays, "if the money runs out", sale or bankruptcy warning | none |
| Comparisons | live: vs assisted living (one line); vs staying home in PR #175; nothing on 55-and-older or active adult housing | rental community outside the law (one line); contract types not covered (F603, watch on demand) | none |
| Reviews | live: "Who it tends to suit"; no state record exists (said plainly) | live: permit check, audited statement to IDPH, "a permit is not a rating" | none |
| Best-of | live in its allowed form: "Looking in Evanston: what the lists leave out" | none needed | n/a |

Search Console (Make read of 2 Dec, cloud.json) shows no independent living, life plan or downsizing query; /guides/independent-living-evanston/ had 1 impression. growth.json: one banked buyer post (P-LIFEPLAN-PAPERS, F680); no post has pointed at the independent living guide.

Autocomplete read today, the buyer stems that return suggestions: "disadvantages of independent living", "pros and cons of independent living", "independent living vs active adult", "independent living vs 55+ communities", "independent living vs apartment", "ccrc reviews complaints", "are ccrc worth it", "bridge loan for senior living". Grep of drafts build-guides.py and both live buyer pages: "55+", "55 and older", "active adult", "bridge loan", "drawback", "downside", "pros and cons" appear nowhere.

## The gap
For independent living and life plan, four of the five topics already have a live answer and best-of has its allowed form. Two gaps remain:
1. **Problems, independent living.** The drawbacks are all on the page, but scattered across five sections and never under the words people search ("disadvantages", "pros and cons"). Sheridan's mechanism is to gather them in one plainly titled place. For a guide whose writer works at a life plan community, that one section is also the strongest honesty signal the page can give.
2. **Comparisons, independent living vs 55-and-older housing.** Searched (two autocomplete suggestions) and answered by no page. A federal rule defines 55-and-older housing (24 CFR 100.305: at least 80 percent of occupied units with one person 55 or older). It is the comparison a still-independent North Shore owner meets when downsizing.

Downsizing as a topic has no page beyond belongings. "Bridge loan for senior living" is a financing product. A page on it would be about lending terms, which the guide cannot source from .gov, so it is not proposed.

## Applied this session
- **Task proposal** ops/proposals/F689-independent-living-drawbacks-section.md: one section, "The drawbacks, stated plainly", for /guides/independent-living-evanston/. It repeats only claims the live page and the live life plan guide already carry with their sources (no new section id link from the short answer: check-guides.js allows that on no other guide, F35). It goes into the next pull request on that page after PR #175, together with ACQ-517, never stacked. Measure: impressions for queries containing "disadvantages", "pros and cons" or "independent living" on that page in the next two Search Console reads.
- **One page proposed** (for the operator to add to DEMAND.md Open on drafts, not done here): "Independent living or a 55-and-older community in Illinois: what is the difference?". Evidence: search autocomplete, search engine, 2026-12-04 ("independent living vs" gives "independent living vs active adult" and "independent living vs 55+ communities"). Not covered by: independent-living-evanston (housing with services, no age-restricted housing), and no live or drafts guide mentions 55-and-older housing. Sources to use: the federal Fair Housing Act housing-for-older-persons rule (24 CFR 100.304-100.305 on ecfr.gov) and HUD's own pages. No community named, no prices, no ranking. Duplicate check: the live /guides/ index (67) and drafts (62 slugs) carry no such title.

## One test
After the section is live: Search Console impressions for drawback and pros-and-cons queries on the page, and onward clicks from the page to the tour section or the assessment (cloud.json). Kill: no such impressions after two reads (about 60 days after merge).

## Needs Joseph
Nothing. The section touches no form, no consent text and no description of Westminster Place.

## Not applied, and why
- Best-of lists of communities, and any version that names Westminster Place among "the best": the guide never ranks or recommends communities. IMPACT's newer advice to include yourself on best-of lists is excluded outright.
- Review content about named communities, and collecting reviews: excluded (judging care, how Westminster Place is presented).
- Cost ranges for independent living or entrance fees: the site's source reports no Illinois independent living median, and community prices are never recorded. The live "variables, not a number" section is already Sheridan's fallback.
- A bridge-loan or house-sale financing page: lending terms are not on any .gov source the guide uses, and the drafts guide on selling a parent's house covers the Medicaid side.
- Calls to action from the cost article ("direct and softer next step"): the page already offers both (assessment, optional tour request).

## The ONE thing most likely to bring a tour request sooner
Reach comes first, and this note adds no visitors by itself. Of the two items, the sooner one is the drawbacks section. A family that reads the honest list and stays is the family that tours. Joined to the next PR on the independent living page, it costs no new page slot. The 55-and-older page waits behind the drafts routine.
