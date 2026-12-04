# F699 NerdWallet: what a free guide offers the reader who is not ready to act

PLAN: bottleneck is reach (S11). LEARN.md names "keeping visitors who are not ready yet" as a client-acquisition target, so this block checks what a reader who is not ready yet can do on our pages.

## Source
Walked 4 Dec 2026 with Playwright on an iPhone 13 (664 px viewport), listing every heading, button and next-step link with its height on the page:
- nerdwallet.com/finance/learn/how-to-budget ("How to Budget Money in 5 Steps").
- nerdwallet.com/insurance/life/learn/long-term-care-insurance ("Long-Term Care Insurance Explained").
- nerdwallet.com/l/nerdwallet-editorial-guidelines (reached; its text was not taken into this note).
For comparison: our live guide home-care-or-assisted-living-illinois, walked the same way (ref=walk-1204n), and main 8bf3790's _dist.

## The idea (what the pages do)
- Trust comes first, and it is short. Under the H1 sit the named authors, a "FACT CHECKED" button and a one-line disclosure: "Partners may compensate us, which can affect where products appear, but not our evaluation" (at 446 px).
- The reader who is not ready gets a tool at the moment of use. Directly under the disclosure is "Free Budget Spreadsheets and Tools". At the step where the article explains the 50/30/20 rule, the words link to the budget calculator (1,610 px). A free email course ("7-day financial reset", sign up for free) comes at 2,202 px. The app is offered only near the end (6,433 px).
- The reader who is ready gets the commercial step: on the long-term care page, "GET A QUOTE" buttons appear once, after the reader has met the explanation (6,301 px onward).

## Us today
- Byline, sourcing link and disclosure are already on our first screen (S07, L17). Nothing to change there.
- Our live cost guide offers one next step three times: the six-question assessment (3,213 px, 10,475 px, 12,214 px).
- We have a tool that answers a cost reader's next question: senior-care-cost-calculator (live, reviewed and verified: ACQ-298 to ACQ-300). On main 8bf3790 it is linked only under "Related guides" at the bottom of two pages (home-care-or-assisted-living-illinois at 19,087 of 20,454 characters, and assisted-living-cost-illinois) and from the guides index. It is never linked where a reader meets a cost.

## The gap
The tool exists but sits where only a reader who has finished the page finds it. NerdWallet's mechanism (the tool linked in the sentence where the number appears) is a fix for a tool hidden at the bottom of the page, not a choice between two versions to be measured.

## One test (applied)
- ACQ-600 (lane conversion, not before 5 Dec 11:00 UTC, because 4 Dec already has 8 review pull requests): one sentence in the home-care guide's "What the Illinois figures say" section linking the calculator, with no new figure. It is a small tested review pull request from main, and an independent reader checks it in the same session. The assisted living cost guide is left alone while #173 holds it.
- Before-number: 0 calculator links above Related guides on this page (main 8bf3790). Metric: genuine visits to /guides/senior-care-cost-calculator/ arriving from this page (referrer), read 4 weeks after it goes live.

## Needs Joseph
Nothing.

## Not applied, and why
- Email course and newsletter sign-up: it would collect new personal data, and there is no permission-reminder list yet (L07 is with Joseph).
- Quote buttons and partner-compensated placements: nothing commercial is placed on a guide, and we never rank or recommend communities.
- App download: there is no app.

Verdict: act.
