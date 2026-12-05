# F926 — EDDM postcard to routes with many residents 65+

## Source (all read 5 Dec 2026)
- USPS, Every Door Direct Mail: https://www.usps.com/business/every-door-direct-mail.htm (read OK)
- USPS DMM 143 (EDDM-Retail standards): https://pe.usps.com/text/dmm300/143.htm (read OK)
- USPS EDDM FAQ: https://www.usps.com/business/every-door-direct-mail-faqs.htm and .../every-door-direct-mail-faq.htm (both HTTP 404, not read)
- USPS EDDM Online Tool itself (eddm.usps.com): not opened; its description comes from the USPS page above.
- Census API, https://api.census.gov/data/2023/acs/acs5/subject (S0101) and /acs/acs5 (B11001): redirected to "missing_key.html", so a key is now required. Not read, and no key was created.
- data.census.gov table ACSST5Y2023.S0101 for 860XX00US60201-3: the page rendered no data (it is a JavaScript app) and the table API returned 204. Not read.
- Fallback, a secondary source that republishes Census ACS: Census Reporter API, ACS 2024 5-year (2020-2024), tables B01001 and B11007: https://api.censusreporter.org/1.0/data/show/latest?table_ids=B01001,B11007&geo_ids=86000US60201,86000US60202,86000US60203 , plus the profile pages https://censusreporter.org/profiles/86000US60201-60201/ (same for 60202 and 60203). These are Census numbers, but they were not taken from a census.gov page.

### USPS facts (official)
- Postage: EDDM Retail flats "currently $0.26 per piece". EDDM BMEU "as low as $0.259 per piece".
- Retail volume: at least 200 pieces per mailing (or 50 lb) and at most 5,000 pieces per day per 5-digit ZIP. BMEU has no volume limit and allows several ZIPs.
- Size (DMM 143 2.5.1): the piece must be flat-sized, meaning longer than 10-1/2", higher than 6-1/8", or thicker than 1/4". It may weigh at most 3.3 oz. Pieces go in at the Post Office that serves the chosen routes, using simplified addressing. The USPS page sets bundles at 50-100 pieces, no taller than 6", and fixes where the indicia goes.
- Route tool: search by address or ZIP, then "Show Table" to filter carrier routes by Residential, Total, Age, Size and Income. Its demographics come from the Census. The page names no tool fee.

### Census ACS 2024 5-year, by ZCTA (via Census Reporter)
| ZIP | Population | 65+ | Share 65+ | Households | Households with a member 65+ |
|---|---|---|---|---|---|
| 60201 | 43,744 | 8,949 | 20.5% | 17,678 | 6,219 |
| 60202 | 32,341 | 5,204 | 16.1% | 14,027 | 3,795 |
| 60203 | 4,680 | 904 | 19.3% | 1,663 | 591 |
| Total | 80,765 | 15,057 | 18.6% | 33,368 | 10,605 (31.8%) |
65+ is the sum of the B01001 male and female age bands 65-66 through 85+. Margins of error were not added up.

## The idea
Use the USPS EDDM tool to pick a few Evanston carrier routes that skew older, using its Age filter. Mail one flat-sized card to every address on those routes, which needs no mailing list and collects no personal data. The card advertises the free printable checklist, which is the useful offer, and states plainly that the site is run by someone who works at Westminster Place. Each route gets its own printed URL, for example evanstonseniorcareguide.com/?ref=mail-r1 or a short path that redirects to it. Visits are counted by that ref in the existing analytics, and tour-form views and tour requests are counted against it as well. Nobody is identified.

## Us today
7 Nov-4 Dec 2026: 45 genuine visitors (29 from Facebook group posts, 4 from search), 1 tour-form view, 0 tour requests. Paid channels have never been tested. About 21 outreach emails are prepared but unsent because the operator stalled.

## The gap
- The outcome is tour requests, and the funnel has produced none from 45 visitors. Before the site gets more traffic, the problem is that the form does not convert, not that visitors are missing. Even a mailing that brought 5-10 visits (a guess, not a measured rate) would most likely still produce 0 tour requests, so the test could not tell "mail fails" apart from "the site does not convert".
- EDDM reaches every address on a route, not seniors. About 19% of residents and about 32% of households include someone 65+. Most cards would land in homes with no current need.
- Cost of a capped test: 1-2 routes of about 500 pieces (route sizes are only visible in the tool, which was not opened). Postage 500 x $0.26 = $130 (official). Printing a 6.25"x9"-11" card: ESTIMATE of about $40-$120 for 500, not from an official page. Total roughly $170-$250 plus a few hours to design, bundle and drop off.
- Free capacity is still unused: 21 prepared emails have not gone out, and Facebook posts already bring most traffic at no cost. Spending money while free work sits idle goes against the owner's rule.
- Trust and disclosure: a mailer from an "independent" site that also points to one community needs a clear disclosure on the card.

## One test
None now. If it is reopened, the smallest test is a single EDDM Retail route of about 200-500 pieces with the highest 65+ skew in 60201. Metric: visits with ref=mail-r1, checklist downloads, tour-form views and tour requests, all within 30 days of the drop. Kill date: 30 days after the drop. Stop if there are fewer than 5 tagged visits or no tour request. Spend cap: $250 (postage plus printing).

## Needs Joseph
Get the 21 prepared outreach emails sent (or reassigned) before any paid test is put to the owner.

## Not applied, and why
- No order, EDDM account, Census API key or printer quote. Research only, and spending needs the owner's approval.
- I did not open the EDDM tool's route table, so route sizes and age figures per route are unknown.
- I found no official USPS figure for response rates and none is used.
- The DMM text was read. The 404 FAQ pages and the census.gov data pages were not read.

Verdict: watch — reopen when the 21 emails have gone out and been measured and the site has produced at least one tour request from free channels (proof the form converts); until then a $170-$250 mailing would test traffic, not tour requests.
