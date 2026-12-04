# F684 Cleveland Clinic: from a health article to the appointment step (4 Dec 2026, ESCG worker)

## Source
Read 4 Dec 2026 with curl and an iPhone (Safari 17) user agent, each page's HTML as served (not rendered, so positions are given as word order, not screen numbers). Public pages only; no form was opened past its landing page and nothing was filled or sent.
- my.clevelandclinic.org/health/diseases/9164-alzheimers-disease (Health Library article, "Alzheimer's Disease").
- health.clevelandclinic.org/holiday-depression-and-stress (Health Essentials article, "How To Handle Holiday Depression"), reached from the health.clevelandclinic.org home page.
- my.clevelandclinic.org/patients/information/access (the "Appointments" page both articles link to).
- my.clevelandclinic.org/online-services/virtual-second-opinions (the offer linked in every page footer).
- my.clevelandclinic.org/webappointment/what-to-expect redirects to /webappointment, a script-built request page; its served HTML shows only site navigation. Not read further, by rule.
Ours: evanstonseniorcareguide.com/guides/does-medicare-pay-for-senior-care/, curled 4 Dec 2026 (same user agent). Search Console: ops/cloud.json scoreboard, Make read of 2 Dec (period 2-29 Nov).

## The idea (what their pages do)
- The Health Library article keeps two kinds of next step apart. Inside the article, a section on when to see a healthcare provider tells the reader to see one (any provider, anywhere) and lists questions to bring. Separately, a box headed with the institution's own name ("Care at Cleveland Clinic") holds the treatment page, a find-a-doctor link and "Make an Appointment". The box sits right after the two-sentence summary (about 83 words in), again after the treatment section, and at the end, where it adds one sentence and a department phone line.
- The Health Essentials article has no appointment box in its body. Its last advice is to talk to a therapist if you have one, or think about finding one. The appointment link is only in the site header, then comes a newsletter sign-up.
- The Appointments page splits by place: phone numbers by state (Ohio, Florida, Nevada), a heading for other locations (Abu Dhabi, Canada, Florida, London, Nevada), virtual visits, and a virtual second opinion.
- For a reader who will never travel there, the offer is the virtual second opinion. Its page names the states where it is and is not offered, says insurance and Medicare do not usually cover it, and gives the price. So a reader can tell in one read whether the offer applies to them.
In short: the step that works anywhere is written into the article; the institution's own step is labelled with its name, and its pages say plainly who it is for.

## Us today
- Reach: the page has 1,239 of the site's 2,461 impressions and 0 clicks at position 32.4. Almost all its queries are national ("does medicare cover assisted living" 140; one names Florida, 11 impressions). Only 12 impressions name Illinois (Make read of 2 Dec, ops/cloud.json).
- The page, read live today: the step that works anywhere is "Which care fits? 6 questions" (about 110 words in, again mid-page, and at the end). Our own step is labelled with its place and with who I am: "Visiting Westminster Place in Evanston, where I work? Ask about a tour here." It comes about 3,000 of 4,000 words in, under "So who does pay for assisted living?". Both match the pattern above.
- The gap is the reader who is not in Illinois. "So who does pay for assisted living?" lists private funds, long-term care insurance and "Illinois Medicaid, through the Supportive Living Program". It links Illinois costs, then the checklist and the Evanston tour line. The only routes outside Illinois are 1-800-MEDICARE, inside the plan-change section (about 2,575 words in), and Medicare.gov's long-term care quote that Medicaid depends on "eligibility requirements in your state".
- Earlier studies: L05, F251 and F252 found the content complete. F599 queued a "How much does Medicare pay" heading once #167 has been live 28 days. F541 used medicare.gov/talk-to-someone for a new guide (ACQ-538), not for this page. F42 found the end-of-page links clear. None proposed a step for a reader outside Illinois.

## The gap
Our page labels its local step as clearly as their box does. But at the point where a national reader learns Medicare will not pay, the only payment route we name is Illinois's. Their article gives every reader a step they can take where they live. Ours gives a reader in Florida an Illinois programme and an Evanston tour. A reader outside Illinois has no step of their own. Having one would also mark the tour line as clearly meant for local readers.

## One test
One added line, in its own review PR, at the end of the first paragraph of "So who does pay for assisted living?" (after "...which does pay for care in approved settings."):
"Not in Illinois? Medicaid eligibility is set by your own state. Medicare.gov's Talk to someone page tells you to contact your state about applying for Medicaid and points to your state's free SHIP counselling for Medicare questions."
Link "Talk to someone" to https://www.medicare.gov/talk-to-someone (read 4 Dec: "Contact your state to: ... Get information about how to apply for Medicaid", "Find your state office", and SHIPs "help people with Medicare and their families"). Add it to the Sources list. This changes no heading, no tour line, no form, consent or privacy text. Metric: outbound clicks to medicare.gov/talk-to-someone are not measured. So the test is Search Console clicks on the page and onward guide visits from it (Netlify log), compared before and after. Kill date: 28 days after it is live. Remove the line if the page still has 0 clicks and the line has shown no use.

## Why watch, not act
- With 0 clicks in the period, no reader reaches the body yet, so a body line cannot be measured now.
- The page is under measurement: the title, description and short answer since 28 Nov (#96, PJ01), headings in #167, and the Evanston related link since 3 Dec. F363 and F374 held back changes to this page's content for the same reason.
- F599's heading test is first in line for this page.
Reopen when the first of these happens: a Search Console read shows clicks on this page, or F599's heading test has been judged (after #167 has been live 28 days, around 31 Dec). Then the line above goes in as its own review PR.

## Needs Joseph
Nothing.

## Not applied, and why
- Putting the tour box near the top, as their institution box sits after the summary: it would be a conversion change held by the 30-visitor rule. It would also push our own offer at national readers it cannot serve, which is pressure, not help.
- A paid or remote service for readers who are not local: we have none, and we promise nothing for Westminster Place.
- Their state availability lists and price lines: they belong to their service; we state no prices.
- A newsletter sign-up after the article: we collect no personal data.
