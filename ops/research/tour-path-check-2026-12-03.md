# Tour request path on a phone, 3 Dec 2026 (F349)

Walked by the ESCG worker on the live site (main 8bf3790, deployed 12:31Z) with Playwright, iPhone 13 emulation (390 x 664 CSS px), tag ref=walk-1203b (own test, not a visitor). Nothing was submitted.

## Result: works, nothing broken
- Every page on main that links the tour form (12: home, /assisted-living-evanston/ and 10 guides) was opened; on each, the first tour link was tapped and landed on /?tour=...#plan-visit with the form present, the ref tag carried, and no page errors.
- Taps from landing to the form: 1 on home and /assisted-living-evanston/ (link 0.9 and 1.0 screens down), 1.5 screens on independent-living-evanston; on the guides the tour line sits far down: assisted-living-cost-illinois 4.7 screens, senior-care-cost-calculator 7.9, evanston-respite-care 8.4, illinois-care-facility-complaint 9.7, evanston-who-to-call 13.0, nursing-homes-evanston 13.3, check-illinois-inspection-records 13.5, illinois-medicaid-estate-recovery 14.7, does-medicare-pay-for-senior-care 25.3. (The next-step lines added by #155 point to other steps, not to the form.)
- Landing: the page scrolls to the section heading "Ask Westminster Place about a tour"; the first field (first name) starts 855 px below the top of the screen, about 1.3 screens, after the disclosure paragraphs. The form's text is not the worker's to change.
- Load: /?tour=form 1.5 s to load on first visit; guide pages 0.3-0.8 s.
- Validation: tapping send with nothing filled sends nothing (no request to /api/) and the browser marks first name, last name and the consent box as required. Fields: first name, last name, phone, email, interest, consent box.
- Endpoint: GET /api/plan-visit answers 405 with JSON {"ok":false,"error":"Use POST."}: the function is deployed and answering. No POST was sent.
- Consent and privacy text: live app.js and privacy.html are byte-identical to main's _dist; the live home page differs only in Netlify's pretty-URL rewrite of the privacy link (/privacy.html served as /privacy).
- Last tour notification in the inbox: 5 Nov 2026 (4 in total). It turns 30 days old on 5 Dec 2026: per INSPECT.md the next package carries one line for Joseph to allow a marked end-to-end test.

## What this means
The path is not why tour-form views are zero: it loads, validates and the endpoint answers. On guides the tour line is 5 to 25 screens down, which is by design (the guide answers first); the first field is 1.3 screens below the landing point.
