# F765 Eli Schwartz, Product-Led SEO, against the Medicare guide (4 Dec 2026)

## Source
Read 4 Dec 2026 by a reader agent inside session cse_014eaiSan4WE9RXMDciSXgqz, through a fetch tool that returns a summary of each page (so wording below is paraphrase, not checked quotation): his TechCrunch column on algorithm updates (2021, mirrored on elischwartz.co), his TechRadar feature on product-led SEO, elischwartz.co "What is blue ocean SEO" (2023), elischwartz.co/book. Could not read: his Search Engine Land piece on query vs conversion intent (403); four productledseo.com posts (paywalled after the first paragraph).

## The idea
The searcher is the customer. Build each page around what the person is trying to get done, not a keyword list; give it at once without padding; lead to the outcome the business needs, not only traffic; judge each URL by clicks and outcomes, not impressions or rank.

## Us today
Medicare guide (main 8bf3790): title, H1 and short answer give the yes/no at once (passes). The searcher's next question once Medicare says no is "then how do we pay, and what does it cost here?", but the first call to action is the six-question care-type quiz; the Evanston cost guide, the payment navigator, the tour checklist and the tour ask sit about 70% of the way down. Search Console (Make read 2 Dec): 1239 impressions, 0 clicks, position 32.4, so few searchers ever reach the page; ranking explains the 0 clicks at least as much as the first screen.

## The gap
The first next step answers a different question from the one the reader has next.

## One test
Put "what it costs in Evanston" and "how families pay" directly under the short answer, ahead of the quiz link; metric: clicks from this guide to the cost guide and payment navigator per 100 landings (beacons), kill date 30 days after it goes live.

## Needs Joseph
Nothing.

## Not applied, and why
The guide's next-step block changed with #159 (merged 3 Dec), inside the 28-day rule (step 6e: never a second change to an element changed in the last 28 days; measure the first one), and PJ05 measures landing steps from 5 Dec. Applied only after that measurement.

## Verdict
WATCH. Reopens 2 Jan 2027 (28 days after #159) or earlier if PJ05's count shows the guide's landings never reach a cost or payment page.
