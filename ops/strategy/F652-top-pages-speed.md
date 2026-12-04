# F652: mobile speed of the pages Google shows most (4 Dec 2026)

Question: are the three live pages with the most Search Console impressions (Make read of 2 Dec: /guides/does-medicare-pay-for-senior-care/ 1,239; /guides/va-caregiver-support-program/ 290; /guides/illinois-benefit-access-program/ 145) slow on a phone?

What was read, 4 Dec 2026:
- Google PageSpeed Insights API (mobile): refused with HTTP 429, the shared keyless daily quota was used up. Not readable today.
- A local Lighthouse run was refused by this environment's permission check; not retried.
- curl from this environment: HTML 38 KB, 21 KB and 17 KB; time to first byte 0.34 to 0.65 s; each page loads one stylesheet (/styles.css), one script (/nav.js), one image and Google Fonts with display=swap (text shows before the font arrives).

Result: watch. Nothing found suggests a slow first screen (small pages, one script, font swap), but Google's own lab numbers (LCP, CLS) could not be read today. Reopens when a PageSpeed read succeeds (another day's quota, or the supervising session's browser at pagespeed.web.dev): if LCP is over 2.5 s or CLS over 0.1 on any of the three, a small review PR.
