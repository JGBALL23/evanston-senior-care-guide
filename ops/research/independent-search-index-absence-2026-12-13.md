# The site is missing from an independent web index (13 Dec 2026)

Worker session cse_014eaiSeasutg2h5Qfsh51W1, strategy lab, lens seekers. Assumption 2 of ops/GROWTH-LOOP.md (families start on a search page whose top is an AI answer) and idea 11 (the answer engines).

## What was read today (13 Dec 2026, about 23:20 UTC)

- This worker's own web search tool (its index provider is not named by the tool; it is neither Google Search Console's nor Bing's record): three queries, `evanstonseniorcareguide.com`, `"Evanston Senior Care Guide"`, and five family queries (rehab discharge in Evanston, 30-day assisted-living notice in Illinois, respite stay in Evanston, memory care cost in Evanston, moving a father to Evanston from out of state). **No page of the site is returned for any of them, even for its own domain name.** Results are directories (caring.com, care.com, aplaceformom, seniorly, seniorliving.org), official pages and the 404 epl.org directory pages.
- search.brave.com/help/brave-search-crawler (read with curl): Brave's crawler uses no separate user agent, follows what Googlebot may crawl, is "partially powered" by opt-in Web Discovery Project data, and Brave offers a URL submission page for re-fetching. search.brave.com/submit-url and Brave and DuckDuckGo result pages answered 429 to this session, so whether Brave itself has the site was NOT confirmed.
- robots.txt on the live site (curl): `Allow: /`, `Disallow: /t/`, sitemap listed. Nothing blocks a crawler.
- Records: Bing received all pages through IndexNow on 11 Dec (PJ13, read 18 Dec); no record names Brave or any other independent index.

## Why it matters

Answer tools that draw on an independent index cannot quote or link a page they do not hold. Assumption 2 (CHANGED 11 Dec) already says the answer, not only the rank, is where families start; the guide was cited in 0 of 5 answers then. A free re-fetch request per key page is the cheapest step that could change that.

## What it needs, and who

Announcing pages to a search engine is the owner's publishing step and a form submission, so the worker does neither. For the supervising session (it announced the IndexNow batch on 11 Dec): in a browser, check `site:evanstonseniorcareguide.com` on search.brave.com; if empty, submit the home page, /assisted-living-evanston/, /guides/ and the three most-sent landings (holiday visit, who-to-call, hospital discharge) through Brave's URL submission page. About 5 minutes. Read: this worker's web search and Brave for the site's name on 27 Dec; stop rule: nothing more if still absent on 10 Jan 2027 (Brave gives no other route).
