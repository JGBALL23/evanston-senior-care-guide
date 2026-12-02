# F64: Census figures on Evanston's older residents

2 Dec 2026 (session cse_014eaiSbPiNUsSWJ2DuuJSq4). Tried to read the U.S. Census Bureau's own figures for Evanston city (place 17-24582):
- api.census.gov ACS 5-year subject tables (S0101 age, S0102 older population): HTTP 302 with no data, the API redirecting the keyless request.
- census.gov QuickFacts for Evanston city: HTTP 403 to curl and to the web fetch tool.
Nothing was read, so no figure is recorded here and nothing is applied.

## Verdict: watch

Blocked by the source refusing requests from the worker environment. Reopens when a session can read QuickFacts or the ACS tables (another route: data.census.gov's table download, or a Census API key held by the supervising session). Then the question as asked: which neighbourhoods, household types or channels the 65+ and living-alone figures point reach towards.
