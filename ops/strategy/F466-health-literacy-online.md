# F466: ODPHP, Health Literacy Online (3rd edition)

3 Dec 2026 (session cse_014eaiSdDjtvnBfn6i5iwhT6). Plan: bottleneck is reach; families arriving from a forwarded link are often tired and on a phone, so this block checks the page our outreach links most against the federal guide's rules, looking for a fault not already tracked (F28a byline, F445).

## Read (3 Dec 2026, curl; odphp.health.gov/healthliteracyonline)
- Contents (third edition: people-first design, accessibility, content governance); sections 4 "Create Actionable Content" and 5 "Design for Easy Scanning".
- 4.7 "Make it easy to share and print": "Many web users with limited literacy skills prefer to print pages from a website rather than read text on a computer screen. They may also want to share health information with family members or friends who don't have access to a computer"; "For pages meant to be printed ... prompt users with a print button. Make the print button or icon clearly visible on each page"; also a "copy link" or "share" button for content people will want to share.
- 5.3 "Use a readable font that's at least 16 pixels" (19 px suggested for older adults).
- Ours: live /guides/evanston-who-to-call/ on an iPhone 13 viewport (Playwright, ref=walk-1203f): long paragraphs at 16, 17.5 and 18 px; the only print/PDF link, "Print these numbers on one page", at 8,434 px of an 11,439 px page (about 13 screens down).

## Gap
The page our emails describe as a printable sheet hides its print link near the bottom. Font size meets the 16 px minimum. The byline fault is already F28a.

## Applied
ACQ-519 (distribution lane, effort 1): one plain link to the same PDF right after the Short answer box, in the same PR series as ACQ-510/511/516, measured by printable opens. Not applied: share buttons (the guide says to add them only where sharing is expected; F426 covers sharing in post texts first).

Verdict: act (+1 task).
