# F683: Dan Kennedy, message-market-media: is the PJ08 email matched to one referrer and to the medium it is used in?

ESCG worker, 4 Dec 2026. Bottleneck (S11): reach. About 25 referrer emails sent since 18 Nov, no human reply (ops/strategy/inspect-log.md, 4 Dec; F634, F677, F682).

## Source

Read 4 Dec 2026 (curl, text extracted locally):
- Dan S. Kennedy, "The 3 Ms of Successful Direct Marketing Campaigns", excerpt from his book No B.S. Direct Marketing, published under his byline on Entrepreneur, 17 Jul 2018: https://www.entrepreneur.com/growing-a-business/the-3-ms-of-successful-direct-marketing-campaigns-new/313518 . Read in full: the triangle, then Markets, Message (bait) and Media.
- "The Message Mistake Costing You Sales", magneticmarketing.com (Kennedy's own company site; no personal byline), 13 Aug 2026: https://magneticmarketing.com/blog/the-message-mistake-costing-you-sales . Read in full.
- "Why Most Small Business Marketing Is a Complete Waste of Time", https://magneticmarketing.com/direct-marketing-strategies-for-small-businesses (company page in Kennedy's voice). Read the first half: what direct marketing is ("speak to one person", a reason to act, a measurable action).
- Also opened: https://magneticmarketing.com/direct-response-marketing-strategies . Not used: it is a sales page, and its advice on aggressive, urgent, exclusive offers is excluded here.
- A web search was used only to find these pages. The book itself was not read beyond the excerpt.

## The idea

- Marketing has three parts that only work together: a message, a market that receives it and a medium that carries it. The market is chosen first, and "who it isn't for" matters as much as who it is for.
- The message is bait, and the rule is "Match bait to critter": the same offer is strong for one kind of reader and useless for another. One message for everybody is weak. A message reads as strong when the reader sees at once that it is for them.
- The call to action must be the natural next step for someone with exactly that problem.
- The medium comes last and is chosen by how that market actually takes in information, not by what is convenient for the sender.
- When results are soft, change one thing at a time (headline, tighter segment), hold the rest, and count.

## Us today

- Market: PJ08 has written to about 15 referrer classes (townships, elder law, home care, move managers, congregations, veterans posts, friendly visiting, building managers, resource-list keepers...), capped at three each before a reply (growth.json ready; ops/research/pj08-north-shore-pool-2026-12-04b.md). Each ready email already opens with one line about that office (F416, F634). Kennedy's demand that the message is for one kind of reader is largely met in the opening lines.
- Bait: the who-to-call sheet is a printed page, meant to be handed over, kept at a desk, put in a packet. That is how these readers would use it.
- Medium: of the eight ready first contacts that offer the who-to-call sheet (growth.json ready, read 4 Dec), seven link the web guide page and only one links the PDF (em-1208x, aarp-illinois-who-to-call.md). For two readers the web page is the right medium: resource-list keepers who add a link (em-1203l Evanston Latinos, em-1207l Chicago Lighthouse). The other five ask for paper use but link the web page and then say "The printable is linked on that page": em-1204e (church senior ministry, "you can hand them one free page"), em-1205c (pastoral care team), em-1207m (Meals on Wheels office), em-1208c (building front desks), em-1209s (volunteer orientation).
- em-1204e is the clearest mismatch. Its text says the ministry can "hand them one free page". It offers a bulletin line, which is paper. The pending F682 close asks "will you keep three printed copies". But the link leads to a web article, and the page to print is one more click away.
- Results: 0 human replies; tagged visits are counted by ?ref (ops/cloud.json scoreboard). The PDF accepts ?ref and answers 200 (checked 4 Dec: /downloads/evanston-who-to-call.pdf?ref=em-1204e, application/pdf).

## The gap

The message and market are mostly matched; earlier studies fixed the opening (F634), the close (F682) and the follow-up (F677). The unexamined leg is the medium the reader uses. For a referrer who hands things out on paper, the offer is the page itself. Our emails ask them to read a web article first and then hunt for the printable. The call to action is not "the natural next step" for that reader. The one free item, em-1204e, is the cleanest place to test it. The other four paper-use items are arms of F574 (em-1208c, em-1209s test; em-1205c, em-1207m control) or F390 (em-1205c), so they stay as they are.

On send order: Kennedy's market-first rule argues for concentrating on the class that matches the bait best before spreading. PJ08 already caps each class at three before a reply and the pool is thin, so no reorder is proposed. Watch: once any class gets a reply, the next sends should go to more offices of that class first.

## One test

Edit for ops/proposals/evanston-church-of-god-senior-ministry.md (em-1204e). It is given to the supervising session in the F683 result and is not applied here. Two parts. (1) The link becomes the PDF itself, introduced as the page to print. (2) "The printable is linked on that page." becomes a pointer to the web page for the sources. The facts, the disclosure, the signature and the bulletin line (bu-1204e) are unchanged. Apply it after the F682 close edit: F682's old text contains the sentence that part (2) replaces, and its new text keeps that sentence.
- Metric: tagged PDF opens and page visits for em-1204e within 14 days of the send. Compare with the congregation sends that link the web page (em-1205c and the earlier St. Philip Lutheran send). A human reply is counted as well.
- Kill date 31 Dec 2026 (PJ08's). If em-1204e draws no tagged open of any kind, the link form is not what holds back response. Later items then keep the operator's wording. If it draws PDF opens where the web-page arms draw none, paper-use offers link the PDF first, starting with the next new contacts.

## Needs Joseph

Nothing.

## Not applied, and why

- Urgency, deadlines, "aggressive" offers, and appeals to "pain, fear" (Kennedy's Message section and the strategies page): our rules exclude invented urgency, fear and pressure, for referrers as for families.
- Renting lists and mailing to them (the chiropractor example), and more media (direct mail, SMS, voicemail drops, ads): no spending, no new personal data. The worker contacts no one, and only the operator sends, by email.
- "Use as many media as you can": the posting and sending limits stand.
- Changing the links of em-1205c, em-1207m, em-1208c and em-1209s: they are F574/F390 arms, so they stay as they are until those tests end.
- Reordering sends by class: see The gap (watch, reopened by the first reply in any class).

Verdict: act.
