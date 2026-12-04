# F781 NaCCRA: what the residents' association tells life plan buyers to check (4 Dec 2026)

## Source
Read 4 Dec 2026. naccra.com sits behind a firewall that refuses plain requests: curl to https://www.naccra.com/ answered 403 (from the site's load balancer, not our proxy). A web fetch tool could read pages addressed in the site's long form (content.aspx?...&club_id=526131):
- Home, https://www.naccra.com/content.aspx?page_id=0&club_id=526131 (navigation, featured documents).
- Consumer Guides, https://www.naccra.com/content.aspx?page_id=22&club_id=526131&module_id=321969 (lists the guides; gives no advice itself).
- Online Resources, https://www.naccra.com/content.aspx?page_id=22&club_id=526131&module_id=700964 (Nonprofit Explorer entry, resident council training).
- News list, https://www.naccra.com/content.aspx?page_id=3&club_id=526131.
- News post "Understand the Value Behind Your Life Plan Contract", 12 May 2025, https://www.naccra.com/content.aspx?page_id=5&club_id=526131&item_id=116465 (a summary of a consulting actuary's talk).
- Also read, nothing relevant: Mission (module_id=321958), Model Laws (module_id=321979: "Model laws will be found in the Document Library"), CCRC Finder (page_id=225).
- Could not be read (403): the residents' own Consumer's Guide PDF (docs.ashx?id=540534), the Model Bill of CCRC Resident Rights (id=465591), the Financial Soundness Handbook (id=794461), "For Your Lawyer to Read" (id=1032163), Fall 2026 LifeLine (id=1835682), the plain root URL and https://naccra.clubexpress.com/. naccra.net and naccrau.com answered 503; naccra.org is a parked domain. Residents Rights (module_id=321980) answered 404. The fetch tool returns pages through a summarizer; the sentences quoted below were requested word for word, but were not checked against raw HTML.

## The idea
The residents' association treats a life plan contract as something close to a mix of long-term care insurance, an annuity and housing, so the first thing a buyer should test is whether it is priced to last, not only whether the bank balance looks good. Its post sets out two questions for management: "What is the lifetime value of the contract?" and whether the fees are set to cover that value, the idea an actuary calls actuarial balance. It warns that refundable contracts can weaken the risk-sharing unless carefully funded. Its resource list points to the public tax filings (Form 990) of nonprofit communities to review trends over time, and to training for resident councils. Its fuller checklists (the residents' Consumer's Guide and the finance handbook) are in a member library we could not open.

## Us today
All from /tmp/site/_dist/guides/illinois-life-plan-contracts/index.html (source /tmp/site/build-guides.py, section "Ten questions to ask before you tour", line 12138 onward), read 4 Dec 2026:
- Already covered: the IDPH permit and how to confirm it; the financial disclosure statement and the annual audited statement; a sample contract and handbook; the Illinois refund notice and four refund questions; the five-year fee history; what happens when care needs change; what happens if the money runs out and whether nursing care accepts Medicaid; talking with residents; an elder-law attorney before signing; the 14-day cancel right; the warning that a refund "may be modified or nullified" on a sale or bankruptcy.
- Missing: any question on whether the fees are actuarially set to cover what the contract promises (no "actuar" on the page); any pointer to a nonprofit community's public Form 990; any question about a residents' council.

## The gap
Three items NaCCRA raises that the guide does not:
1. Actuarial soundness. NaCCRA post: "What is the lifetime value of the contract?" and "It's not enough to have healthy-looking bank accounts." The guide asks only for the disclosure statement and the audited statement, which show the bank balance side.
2. Public tax filings of a nonprofit community. NaCCRA Online Resources: "ProPublica Nonprofit Explorer provides the Federal 990 information for 501(c)3 organizations."
3. Residents' council. NaCCRA Online Resources: "The Florida state residents' association has launched a series of training modules for resident councils." (Weak as an instruction to buyers: it is a resource for residents, not advice to ask.)
Refunds: the guide already covers them more fully, from Illinois law; NaCCRA's warning that refundable contracts "can undermine the risk-sharing model if not carefully funded" (summarizer wording) adds nothing we can state as fact.

## Proposed change
On the live page /guides/illinois-life-plan-contracts/, list "Ask them to send these first", item 2. Source /tmp/site/build-guides.py lines 12143-12144; built /tmp/site/_dist/guides/illinois-life-plan-contracts/index.html line 141. Keeps the count at ten questions.

Old text (built HTML):
`<li>Your financial disclosure statement and your latest audited financial statement.</li>`

New text:
`<li>Your financial disclosure statement, your latest audited financial statement and, if you have one, your latest actuarial review. Ask whether the fees are set to cover what the contracts promise over residents&rsquo; lifetimes: a healthy bank balance alone does not show that.</li>`

Source sentences (NaCCRA, "Understand the Value Behind Your Life Plan Contract", 12 May 2025): "What is the lifetime value of the contract?"; "It's not enough to have healthy-looking bank accounts." The text states no rule and no figure; it adds a document request and a question. Add the NaCCRA post to the page's Sources list ("National Continuing Care Residents Association — Understand the Value Behind Your Life Plan Contract, 12 May 2025") and keep "Last reviewed" honest.

## One test
Metric: none that can separate this change from noise at today's traffic (the page has no logged arrivals worth counting); it is a completeness fix. Check instead: the claim audit (/tmp/site/check-citations.sh, claim-audit.mjs) passes with the new source, and the next search-console read lists the page for any query containing "actuarial" or "CCRC financial". Kill date 31 Mar 2027: if the page still has under 10 arrivals by then, stop adding to it and spend the effort elsewhere.

## Needs Joseph
Nothing.

## Not applied, and why
- Form 990 pointer: a good second item, but one change at a time; it also needs ProPublica's own page read first before the guide names it. Parked for the next pass on this page.
- Residents' council question: the readable NaCCRA sentence is about training councils, not advice to buyers; the guide's existing "talk with two residents" covers the spirit.
- The residents' Consumer's Guide, Bill of Rights and finance handbook: not readable (403, member library); no claims taken from them, and no third-party summaries used in their place.
- NaCCRA membership, forums, webinars: no new accounts.
- The CCRC Finder: a list of communities; we never rank or recommend communities.
- Market data in NaCCRA's news (entrance-fee vs rental occupancy): commercial figures, not for families' decisions here.

## Verdict
ACT: one list item on illinois-life-plan-contracts, ready for a review pull request within the day's live-page limit. Reopen the rest when NaCCRA's Consumer's Guide becomes readable (the WATCH part).
