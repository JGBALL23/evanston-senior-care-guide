# Reader review: tour-assisted-living-holiday-week-evanston (commit 84662d5, branch claude/share-holiday-week-tour-guide), 15 Dec 2026

Read in a clone at /tmp/reader-tour-assisted-living-holiday-week-evanston. Nothing in the repository was changed, committed or pushed.

What the commit changed: one added block in the answer box (generated from build-guides.py SHARE_GUIDES; the same line already appears on 5 other guides):
"Deciding with a brother or sister? Send them this page by email or text message. It opens your own app; this site sees nothing."
No quotation, figure, deadline, payer rule or eligibility rule was added or changed. The rest of the page is the same as main.

quotecheck.py output: 4 quotations, 4 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 6 cited pages, 0 unreadable. All 4 are in text this commit did not change. They are listed below for completeness.

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | "Deciding with a brother or sister? Send them this page by email or text message." | Any reader sharing this guide with a sibling | No external source. The links are mailto:/sms:. The subject decodes to "For us to read: Home for the holidays for a week: how to look at assisted living near Evanston before you fly back", which is the page's h1. The body URL is https://evanstonseniorcareguide.com/guides/tour-assisted-living-holiday-week-evanston/?ref=sib, which matches the canonical URL. The page is on main, and the live URL returns 200. | same |
| 2 | "It opens your own app" | The person sending | mailto:/sms: hrefs hand off to the device's mail or text app. No form and no input on the line. | same |
| 3 | "this site sees nothing" | The act of sending | In nav.js the only click handler that rewrites links returns early for any href that does not start with "/". It does not touch mailto:/sms:. Nothing on the line sends a beacon or fetch. (When the sibling opens the link, the site records the ?ref=sib tag the same way it records any other arrival tag. That is the arrival, not the sending, and the line does not claim otherwise.) | same |
| 4 | Q1 "Medicare doesn't pay for long-term care" (unchanged text) | Medicare in general; assisted living as a setting | medicare.gov/coverage/long-term-care, "Long-term care": applies to Medicare generally | same (FOUND) |
| 5 | Q2 "Although you're not eligible ... private long-term care insurance." (unchanged) | Medicare; Medicaid "in your state" | Same page, "Who's eligible": the guide then gives the Illinois limit in the same sentence | same (FOUND) |
| 6 | Q3 "is not available for payment for services provided in an establishment" (unchanged) | Illinois assisted living establishments, with the demonstration-project exception given | 210 ILCS 9/90(16), with the CCRSDP exception that follows | same (FOUND) |
| 7 | Q4 HelpLine 1-800-252-8966, Mon-Fri 8:30-5:00 (unchanged) | Illinois Senior HelpLine; the guide says the page does not address holidays | ilaging.illinois.gov helpline page, "How Can We Help" | same (FOUND) |

Links against main: the only new link target (the guide's own URL) exists on main and live. The mailto:/sms: links contain no other URL.

Advice a family would act on: the line only tells a reader how to send the page to a sibling. It involves no cost, deadline or person to call. It is right for the reader the guide addresses (an adult child home for the holidays).

Required corrections: none.

Recommended additions: none.

Quotations checked: 4. Claims scope-checked: 7. Scope defects: 0. Corrections required: 0.
Verdict: publish-ready
Reader: agent in cse_014eaiSbtFqoJ2sXHk2HuPkd
