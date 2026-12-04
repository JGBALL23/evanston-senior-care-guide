# F680 The Admiral at the Lake: a lakefront life plan community's visit path (4 Dec 2026, ESCG worker cse_014eaiSasC51P6gzsUWTDysD)

Verdict: **act** (one post text, proposal below).

## Source
Read 4 Dec 2026 with Playwright (emulated iPhone 13) and curl, public pages only; no form was filled or submitted. The company is named for what its own pages do; nothing here judges its care, staff or prices, and no price is recorded.
- Home: https://theadmiral.org/
- Contact (where every tour button lands): https://theadmiral.org/contact-us/
- Independent living: https://theadmiral.org/independent-living/
- Lifecare: https://theadmiral.org/lifecare/
- Events and webinars: https://theadmiral.org/events/ , https://theadmiral.org/webinars/
- Blog: https://theadmiral.org/blog/
- Priority program: https://theadmiral.org/independent-living/priority-program/

## What a family meets, in order
1. Home, first screen: a lifestyle headline about place and luxury, then a welcome paragraph naming it a not-for-profit life plan community. Lifestyle (city, dining, wellness, residences) comes before the contract and care.
2. Further down the home page: the contract type is named (Type A lifecare) with links to explain it and to health services; then a "Schedule a Tour" section; then a ten-question FAQ; then a priority-membership teaser; then blog and news; then a form.
3. The visit step is called "Schedule a Tour" (also "SCHEDULE A TOUR TODAY" on the independent-living page; the footer form is headed "Schedule a Tour or Learn More"). In-person or virtual is offered.
4. What it promises happens on the visit: see apartments, talk with residents and staff, have questions answered. What happens after a request is not stated: the form gives no reply time or channel; the contact page says the sales line is staffed weekdays 9 to 5 and will call back after a message.
5. The tour is not its own form. One shared form asks for name, email and phone, then "Nature of Your Inquiry" with seven choices (learn about living options, learn about lifecare, schedule a tour, meet a residency counselor, request pricing, media, staff). So the reader picks the size of the ask, but every size costs the same contact details. The contact page adds an optional box to receive information by post.
6. For someone not ready: a lifecare guide download behind a form, recorded webinars on lifecare, downsizing and resident panels (the newest listed is dated October 2024), a blog (life plan explainers, independent vs assisted living), news, and a priority membership for people planning a later move. No email newsletter sign-up was found on the pages read.

## The idea
A life plan buyer is usually early: well, comparing, unsure of the contract. This site leads with lifestyle, then lets the reader say what they want to learn, and uses education (webinars, a guide, an FAQ) as the step before the tour. Every small step still asks for contact details. The contract questions a family most needs answered sit behind the visit or the form.

## Us today
- /guides/illinois-life-plan-contracts/ (live, 200 on 4 Dec; /tmp/site/_dist/guides/illinois-life-plan-contracts/index.html): Illinois law in plain words, and "Ten questions to ask before you tour" split into five documents to ask for before the visit, four questions on the visit and one step before signing. Its only offered step is the six-question assessment, which the page itself says cannot answer the contract question. No contact-free takeaway on the page; the tour checklist PDF is not linked from it (and that PDF, /tmp/site/_dist/downloads/senior-living-tour-checklist.pdf, is about assisted living, not life care contracts).
- /guides/independent-living-evanston/ (live, 200; /tmp/site/_dist/guides/independent-living-evanston/index.html): already offers steps of three sizes (assessment with no contact details, checklist PDF with no sign-up, tour request with "How a request is handled"). F586 and F603 found the same.
- /tmp/loop/ops/growth.json "ready": 32 post_text items; none points to either guide (grep on 4 Dec for life-plan and independent-living found none). Neither guide has had any distribution.

## The gap
On the page side we already do the useful part better: graded steps that ask for nothing, and a stated "how a request is handled". The gap is reach: the guide that answers what a life plan community's site leaves to the visit (permit, disclosure statement, 14-day cancellation, refund notice) has never been put in front of a family. The Admiral's path shows families meet the tour first; our guide's strength is being the step before it.

## One test
Post the text in ops/proposals/F680-life-plan-before-the-tour-post.md once, in one North Shore group on the posting plan, tag fb-<group>-<MMDD>.
Metric: genuine visitors with that tag on /guides/illinois-life-plan-contracts/ and onward clicks to the independent-living guide or the tour section, 14 days after posting (cloud.json per_tag).
Kill: 0 genuine visitors in 14 days after posting, or not posted by 31 Jan 2027; then no second life plan post until a Search Console query on life plan contracts appears.

## Needs Joseph
Nothing beyond posting it in a slot he already uses (same disclosure as every post).

## Not applied, and why
- A shared "what would you like?" form with a choice of inquiry: our tour form and anything about Westminster Place are outside what this worker may change, and our contact-free steps are already the smaller asks.
- A gated guide download, a postal-mail box, a priority membership: they collect personal data or involve money; our steps stay contact-free.
- Webinars or recorded talks: only Joseph could present; needs his voice and time.
- A life care section in the tour checklist PDF: a new download, outside this block; reopen if the post draws life plan readers.
- A sentence change on the life-plan guide: no evidence yet that anyone reaches it; reach comes first (S11).
