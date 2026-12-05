# F924 — Capped Google search-ad test (Evanston / North Shore)

## Source (all read 5 Dec 2026)
- https://support.google.com/google-ads/answer/2453995 — location targeting, presence vs interest (read)
- https://support.google.com/google-ads/answer/1722043 — geographic and radius targeting (read)
- https://support.google.com/google-ads/answer/2375454 — daily budget (read)
- https://support.google.com/google-ads/answer/7337243 — Keyword Planner (read)
- https://support.google.com/adspolicy/answer/176031 — Healthcare and medicines policy (read)
- https://support.google.com/adspolicy/answer/143465 — Restricted targeting in personalized advertising (read)
- https://support.google.com/adspolicy/answer/16701755 — Housing in personalized advertising (read)
- https://support.google.com/adspolicy/answer/9703665 — Advertiser verification (read)
- Web searches "assisted living Evanston IL" and "memory care North Shore Chicago Evanston Skokie Wilmette" (results list only)
- https://www.aplaceformom.com/assisted-living/illinois/evanston — read first 100k chars for paid-listing labels
- https://www.caring.com/senior-living/assisted-living/illinois/evanston — refused to load (HTTP 403); content not known

## The idea
Pay Google to show a text ad when people near Evanston search decision-stage terms
("assisted living Evanston", "memory care Evanston"). We already get impressions
for these topics organically (2,461 in GSC) but sit around page 3-4, so almost
nobody clicks. A small capped search campaign would buy a handful of visitors
with clear intent and tell us whether the guide-to-tour path converts at all,
before anyone invests more in ranking or outreach.

## Us today
- 7 Nov–4 Dec: 45 genuine visitors (29 Facebook groups, 4 search, 12 other); 1 tour-form view; 0 tour requests.
- GSC 2–29 Nov: 2,461 impressions, 8 clicks, average position 32.3.
- Paid search never tried; no Google Ads account known.

## The gap
- Facts from Google's own pages:
  - Radius targeting minimum is 1 km; very small areas may serve intermittently. Default location option uses both physical presence and "interest", so presence-only should be chosen for a local test.
  - Average daily budget: can spend up to 2x on a single day, but monthly charges never exceed 30.4 x daily budget (e.g. $10/day → max $304/month). No minimum budget stated.
  - Keyword Planner sits inside Google Ads and needs completed account setup including billing info — so search volumes and bid estimates cannot be checked without the owner first creating an account.
  - Housing policy (US/Canada) explicitly lists "retirement residential communities" as housing. Housing ads may NOT use ZIP-code, age, gender, parental- or marital-status targeting; radius, city and country targeting are allowed. So the test must use radius/city, not ZIPs, and no age targeting.
  - Healthcare and medicines policy requires certification for pharma, addiction services, health insurance etc.; it does not name senior living/assisted living. No certification found as required for this test.
  - Advertiser verification: all advertisers will eventually have to verify; ad disclosures show the advertiser's name and location publicly (Ads Transparency Center). That is compatible with honest disclosure of the site's link to Westminster Place.
- Search results: I cannot see Google's ad slots through the search tool, so I cannot say whether paid ads appear on these queries. What is visible: organic results are dominated by national directories (seniorliving.org, Caring.com, A Place for Mom, Seniorly). A Place for Mom's page states it is paid by participating communities and labels some figures as from "partner communities"; no "sponsored" label seen in the part read. Caring.com refused to load.
- Unknown until an account exists: real local search volume and cost per click for these terms.

## One test
- Campaign: one Google Search campaign, search network only (no display partners), presence-only location.
- Location: radius ~10 km around central Evanston (covers Evanston, Skokie, Wilmette, Rogers Park edge) or city targets Evanston + Skokie + Wilmette + Winnetka. No ZIP, no age targeting (housing rule).
- Keywords (phrase/exact match, ~8): assisted living evanston, memory care evanston, senior living evanston, independent living evanston, assisted living north shore il, memory care skokie, memory care wilmette, senior living near evanston. Negatives: jobs, careers, salary, cna, nursing jobs.
- Ad text: plain description of the guide as an independent overview, stating it is run by a Westminster Place staff member; no claims about other providers.
- Landing page: the guide's main Evanston comparison/decision page (not the tour form), with the Westminster Place disclosure and the optional tour link visible.
- Cap: $10/day average for 14 days; Google's own rule caps any one day at $20; set a hard stop at $150 total and end the campaign on the kill date.
- Metric: paid clicks, tour-form views and tour requests from paid visitors (UTM-tagged). Pass bar: ≥1 tour request, or ≥3 tour-form views. Fail: 0 tour-form views after ~$140 spent.
- Kill date: 14 days after launch (if started after owner approval, e.g. by 31 Jan 2027 at the latest).

## Needs Joseph
Approval of up to $150, plus a Google Ads account with his payment method and his ability to complete advertiser verification in his own/organisation's name.

## Not applied, and why
- ZIP-code and age targeting: Google housing policy forbids it for retirement residential communities in the US.
- Display/Performance Max/remarketing: wider, non-intent traffic; not "smallest honest test".
- Keyword volumes and bid estimates: Keyword Planner requires an account with billing, which needs the owner.
- Judgments about directories or competitors' care or prices: out of scope.

Verdict: watch — demand exists (2,461 impressions) and a $150-capped radius test is policy-feasible, but the owner wants free capacity used first and ~21 prepared outreach emails still sit unsent; reopen as one costed yes/no once those emails are sent and logged (or the operator stall is resolved).
