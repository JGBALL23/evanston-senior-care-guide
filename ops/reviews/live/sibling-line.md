# Review: sibling share line, commit 0db278d (branch claude/sibling-line-shared-decisions-20261224)

Reader: independent reader, 24 Dec 2026. Clone: /tmp/reader-sibling at 0db278d. Diff: `git diff main...0db278d -- _dist/guides`. It touches 61 guides and build-guides.py (SHARE_CATEGORIES, SHARE_EXTRA, shares()).

## What changed
Each of the 61 guides gains one sentence, the same on every page. 29 pages also get a new `<aside class="bridge bridge--answer">` to hold it, placed after the Short answer:

> Deciding with a brother or sister? Send them this page by [email](mailto:?subject=For us to read: <H1>&body=I found this and thought it would help us talk it over: <H1> <URL>?ref=sib) or [text message](sms:?&body=<same>). It opens your own app; this site sees nothing.

No other sentence in the guides changed. The changed sentence has no quotation, figure, deadline, payer rule or eligibility rule.

## quotecheck runs (all 61 slugs, outputs read in full)
I ran 1148 quotations of four or more words. All 1148 come from text this commit did not change.
- 54 slugs: every quotation FOUND, no unreadable page.
- senior-living-adviser-who-pays-illinois: 1 NEAR MATCH. The guide has "anti-kickback" and the checker's text has "antikickback". I fetched AO-14-01.pdf myself: the word breaks at a line end ("anti-" / "kickback statute"), so the PDF line-end hyphen exception applies. It holds.
- illinois-medicare-savings-program and selling-parents-house-illinois-medicaid: medicaid.gov cib11242026.pdf returned 403 to the checker. I fetched it myself. Both sentences are there word for word in the CMCS bulletin of November 24, 2026: "Effective January 1, 2027, the resource standards for single and married QMBs, SLMBs, and QIs will be, respectively, $10,320 and $15,470." and "States must update their standards in accordance with this information for the changes that become effective on January 1, 2027." FOUND.
- home-care-or-assisted-living-illinois: DOL Fact Sheet 79B returned 403. I read it myself. All 7 phrases are on the page ("home health aides, personal care aides", "are exempt from the overtime pay requirement, although they must be paid at least the federal minimum wage...", "The worker may be entitled to a higher hourly wage under state law requirements.", "third party employers, such as home care agencies, may not claim the overtime exemption...", "(120 hours or more)", "five consecutive days or nights", "...interrupted by a call to duty..."). FOUND.
- life-insurance-pay-for-assisted-living-illinois: the ABE help page (EN-ACHelp.html) did not load for the checker (HTTP 000). Today it shows only "ABE and Manage My Case are temporarily unavailable", so I could not re-read its 2 quotations. The live packet life-insurance-pay-for-assisted-living-illinois.md (rows Q18, Q19) records them as read on that page, "Life Insurance" section, on 14 Dec 2026. The text is unchanged by this commit. Note only: re-read when ABE is back.
- illinois-medicaid-long-term-care (4 NOT FOUND) and illinois-medicaid-pending-nursing-home (1 NOT FOUND): these are quotations from the ABE application form, which the checker cannot read. The live packet illinois-medicaid-long-term-care.md (lines 74-76) records them as checked by hand against the application's "Approved Representative" and "Client Rights and Responsibilities" sections. Its scope defect S1 has since been fixed: the page now says "The application describes a representative your parent chooses and signs for; it does not say what applies when a parent cannot give that permission...". The text is unchanged by this commit, so this is outside this review.
- The 1-not-found short terms ("spend-down" and others) are notes only.

## Table: the changed sentence
| # | Guide's claim | Guide's scope | Source's scope / basis | Result |
|---|---|---|---|---|
| C1 | "Send them this page by email or text message" | any reader, all 61 pages | the link targets: mailto:?subject=...&body=... and sms:?&body=... | DEFECT on 12 pages: the subject and body carry the literal text `&rsquo;` (see R1). Correct on the other 49. |
| C2 | the link sends this page's own URL | each page | `https://evanstonseniorcareguide.com/guides/<slug>/?ref=sib`. All 61 slugs match their own page and exist on main (`git cat-file -e origin/main:_dist/guides/<slug>/index.html`). | same |
| C3 | the message names the page | each page | the subject and body equal the page's H1 on all 61 pages, apart from the entity in R1 | same, apart from R1 |
| C4 | "It opens your own app; this site sees nothing." | the act of sending | plain mailto:/sms: hrefs, with no click handler in nav.js, app.js or guides.js and no beacon or fetch. The same wording is already used on main (SHARE_GUIDES pages, app.js sib-share line). The ?ref=sib tag shows only when the sibling opens the link, and the sentence does not claim otherwise. | same |
| C5 | placement after the Short answer | 61 pages | sits in a bridge aside and does not interrupt quoted or sourced text (checked in the diff context) | same |

No payer, setting, place, person or year claims are made, so there is nothing to scope-check beyond C1-C5. No additions are recommended.

## Required corrections
R1. On 12 pages the email subject, the email body and the text-message body contain the literal characters `&rsquo;` instead of an apostrophe. Example, decoded: "For us to read: Your parent&rsquo;s nursing home or assisted living is closing: what Illinois requires and what to do first". The sibling would get that text as written. Pages: assisted-living-medication-help-illinois, assisted-living-money-runs-out-illinois, assisted-living-tax-deduction-parent, family-meeting-parent-care-siblings-illinois, illinois-assisted-living-rate-increase, illinois-medicaid-look-back-period, illinois-medicaid-prepaid-funeral, life-insurance-pay-for-assisted-living-illinois, parent-nursing-home-assisted-living-closing-illinois, parkinsons-assisted-living-or-nursing-home-illinois, reverse-mortgage-parent-assisted-living-nursing-home, selling-parents-house-illinois-medicaid. The page's own H1 reads "parent’s" with a real apostrophe. Cause: build-guides.py builds msg and subj from `strip_tags(g["h1"])` without unescaping. The JSON-LD code in the same file uses `unescape(strip_tags(g["h1"]))`. Fix: use `unescape(strip_tags(g["h1"]))` in both msg and subj. That also fixes the same defect already on main in illinois-medicaid-estate-recovery, a SHARE_GUIDES page this commit did not change. Check after the fix: no decoded share href contains "&" other than the `&body=` separator.

Quotations checked: 0 in the changed sentences (1148 on the 61 pages run through quotecheck, none changed by this commit). Claims scope-checked: 5. Scope defects: 0. Corrections required: 1.
Verdict: publish-ready after corrections (R1: the share message shows a literal "&rsquo;" on 12 pages)
Reader: agent in cse_014eaiSf3scpLm3ecZUYqzhj
