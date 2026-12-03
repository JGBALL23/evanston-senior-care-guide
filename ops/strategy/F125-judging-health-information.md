# F125 The questions health agencies teach families to ask of a website (3 Dec 2026)

## Source
Read 3 Dec 2026: MedlinePlus "Evaluating Health Information" (medlineplus.gov/evaluatinghealthinformation.html, last updated 26 Feb 2024), section "How can I evaluate health information on the Internet?": "Who runs the site?" (and a way to contact the owners), "Who pays for the site?", ads "clearly marked as advertisements", "Is the health information high quality?" (where it comes from, how it is reviewed), "Is the information up to date?" (pages should show when written, reviewed or updated), "How does the website use your personal information?". The NIA page on online health information refused the request (HTTP 405) from here; MedlinePlus's tutorial page (medlineplus.gov/webeval/, updated 30 Sep 2024) was opened but its questions sit in a PDF.

## Us today (live guide does-medicare-pay-for-senior-care, read 3 Dec 2026)
- Who runs it: answered on the first screen ("Written by Joseph Gonzales", byline linked to /sourcing/).
- Where the information comes from and how it is reviewed: answered (byline line plus /sourcing/).
- Ads: none.
- Who pays for it: answered only in the footer ("Independently developed by an employee of Westminster Place ... I receive no referral fees").
- When reviewed: answered only at the foot of the page ("Last reviewed 26 November 2026").
- Privacy: footer link to the privacy notice; the assessment states its own privacy on the first screen.
- A way to contact the owner: none on the guide, the footer or /sourcing/.

## Verdict: watch
The one fix that is ours to make (put "Last reviewed <date>" into the byline line on the first screen, in the guide template of build-guides.py) is blocked by the 28-day rule: the byline was added by 8c020a0 on 1 Dec 2026 and is measured until 29 Dec 2026. Moving the Westminster Place disclosure up is not ours: ROLE AND LIMITS forbids changing how Westminster Place is presented. A contact route needs an address only Joseph can choose (a fact only he knows): candidate for one lettered line at the next package cut ("Should the guides show a contact address for corrections? If yes, which address?").

## Reopens
29 Dec 2026: the byline review-date fix as one small review PR from current main, with the before-number (arrivals and onward clicks on guide pages over 28 days).

## Needs Joseph
Only the contact address question above, at the next cut.
