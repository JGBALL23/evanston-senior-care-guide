# F30: What Google says gets a page indexed

## Source
Google Search Central, "In-depth guide to how Google Search works" (developers.google.com/search/docs/fundamentals/how-search-works) and Search Console Help, "Page indexing report" (support.google.com/webmasters/answer/7440203), both read 1 Dec 2026.

## The idea
Google "doesn't guarantee that it will crawl, index, or serve your page". A page must be "linked from a known page, or from a sitemap"; Google strongly recommends that the home page be indexed, from which comprehensive site navigation lets it reach the rest. "Discovered - currently not indexed" means found but not crawled yet; "Crawled - currently not indexed" means Google chose not to index it, which is common and not necessarily a fault. URL Inspection diagnoses a page and can request indexing.

## Us today
The home page is indexed (impressions in the 25 Nov read). The nine silent guides (I06) are each in the sitemap, in the /guides/ index, and linked from 6 to 23 pages, with no noindex and a self canonical. So everything the site itself can do, it already does.

## Applied today
No site change. Map item I06a now tells the operator exactly what to read in Search Console (each page's reason in the Page indexing report) before requesting indexing, so the next decision is made on Google's own answer.

## Not applied, and why
- Paying for faster crawling or "SEO services": Google says it accepts no payment for this, and spending is not allowed.
