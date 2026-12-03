# F397: Zocdoc's booking path

3 Dec 2026 (session cse_014eaiSdDjtvnBfn6i5iwhT6).

## Tried
- zocdoc.com Evanston primary-care listing on an iPhone 13 viewport (Playwright): HTTP 403.
- zocdoc.com/about/howitworks/ with the web fetch tool: HTTP 403.

## Verdict: watch
Blocked: Zocdoc refuses requests from this environment, so its booking path cannot be walked as a patient would and nothing can be taken from it honestly. Reopens when a session (or the operator's browser) can load a Zocdoc doctor page; meanwhile, the visit-path studies already done (F393 child care, F25 apartments, F27 campus visits, F99 community tour pages) cover the same question.
