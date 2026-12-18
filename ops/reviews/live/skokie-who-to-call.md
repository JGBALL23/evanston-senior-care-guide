# Reader review: skokie-who-to-call (commit c0aba24, branch claude/skokie-caregiver-line)

Reviewer: independent reader, 2026-12-18. Clone: /tmp/reader-skokie-who-to-call (branch tip 7ddd847, which only removes the .ilga-bundle.pem that c0aba24 had committed; that file is gone at the tip but stays in branch history, and it holds only public CA certificates).
Scope of this review: the sentences c0aba24 changed. These are the new "A break for the family caregiver" paragraph, the changed "Numbers and hours" sentence, and the new Sources entry. I also checked one unchanged sentence, the fine-print date line, because the change makes it wrong.
quotecheck: 20 quotations, 20 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 19 cited pages, 0 unreadable. I ran it a second time with an empty cache (--cache in my scratchpad) because the shared cache copy of nssc.org was from 16:06 today, before the commit. The fresh fetch also gave 20/20 FOUND. I read https://www.nssc.org/programs/caregiver-support/ in full from that fresh fetch. A plain curl without the browser user-agent gets a Cloudflare block.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | "reside in Evanston, or the townships of Maine, New Trier, Niles, or Northfield" (quotation) | the person cared for | the person cared for: the eligibility list under "Respite for the Caregiver" ("Must be age 60 or older or has a diagnosis of dementia...", "Must reside in Evanston, or the townships of Maine, New Trier, Niles, or Northfield") | FOUND; same |
| 2 | respite "can be in-home assistance, adult day service for people living with memory loss, or a brief stay in a nursing facility." (quotation) | NSSC's respite service | "Respite for the Caregiver" (the section that carries the eligibility list). The separate "Respite" section above it says only "adult day service", with no memory-loss limit | FOUND; same (the quote is taken from the section that has the conditions the guide cites) |
| 3 | "North Shore Senior Center offers respite for a caregiver looking after an older adult" | any caregiver of an older adult | "As the primary caregiver of an older adult who has physical and/or cognitive limitations, you may be eligible to receive respite services" ("Respite for the Caregiver"); also "Must reside with family caregiver or receives significant care from a family member" | SCOPE DEFECT: the source limits this to the primary (family) caregiver of an older adult with physical and/or cognitive limitations. Corrected sentence in Correction 1 |
| 4 | the person cared for must "have had a care coordination assessment with the center in the past 12 months" (paraphrase) | the person cared for | "Must be open to a NSSC care coordinator and have had a comprehensive care coordination assessment in the past 12 months" ("Respite for the Caregiver") | same: 12 months is correct, and "among its conditions" tells the reader the list is partial. Correction 1 restores "comprehensive" and "open to a NSSC care coordinator" |
| 5 | Caregiver Support line 847-784-6041, caregiversupport@nssc.org | anyone asking about caregiver help | "To learn more, email caregiversupport@nssc.org or call 847.784.6041" ("Respite for the Caregiver"); the top of the page also gives it as "our Caregiver Support line" | same; figure correct today |
| 6 | Residence rule applied to a Skokie reader | a Skokie parent | Niles Township FAQ (already cited on this page, "General-FAQs"): "Serving Skokie, Lincolnwood, Golf, Morton Grove (East of Harlem Ave)..." | same: a Skokie resident is in Niles Township and meets the residence condition. The paragraph does not say so itself (see Correction 1) |
| 7 | "Numbers and hours are as printed on each office's own page on 15 December 2026 (North Shore Senior Center's caregiver line on 18 December 2026)" | date each number was read | nssc.org page as fetched 18 Dec 2026 | same: the number is unchanged today |
| 8 | Fine print (unchanged): "Every figure on this page was read from the source listed above on 15 December 2026." | every figure on the page | the NSSC figures (12 months, the phone number) were read on 18 Dec 2026 | wrong date since c0aba24. Correction 2 |
| 9 | Sources link https://www.nssc.org/programs/caregiver-support/ | n/a | loads with HTTP 200 and the browser user-agent; title "Caregiver Help • North Shore Senior Center", h1 "Caregiver Support" | same |
| 10 | Link /guides/evanston-who-to-call/ | n/a | _dist/guides/evanston-who-to-call/index.html exists on origin/main | same |
| 11 | tel:+18477846041 | n/a | 847.784.6041 | same |

## Required corrections

1. SCOPE DEFECT (row 3). The guide says NSSC "offers respite for a caregiver looking after an older adult". The source gives it only to the primary caregiver of an older adult with physical and/or cognitive limitations.
   Source, under "Respite for the Caregiver": "As the primary caregiver of an older adult who has physical and/or cognitive limitations, you may be eligible to receive respite services—temporary relief from your caregiver responsibilities." The eligibility list adds: "Must reside with family caregiver or receives significant care from a family member" and "Must be open to a NSSC care coordinator and have had a comprehensive care coordination assessment in the past 12 months".
   Corrected sentence: "North Shore Senior Center says the primary caregiver of an older adult with physical or cognitive limitations may be eligible for respite; among its conditions, the person cared for must &ldquo;reside in Evanston, or the townships of Maine, New Trier, Niles, or Northfield&rdquo; (Skokie is in Niles Township) and must be open to one of the center's care coordinators, with a comprehensive care coordination assessment in the past 12 months."
   The same sentence is also live on morton-grove-who-to-call (main). That page is outside this review, but the same correction applies there.
2. DATE (row 8). The unchanged fine print "Every figure on this page was read from the source listed above on 15 December 2026." is no longer true, because the NSSC figures were read on 18 December 2026.
   Corrected: "Every figure on this page was read from the source listed above on 15 December 2026, except North Shore Senior Center's, read on 18 December 2026."

## Recommended additions (not defects; apply as Improve, verify later)

- Cost. The NSSC page says nothing about what respite costs. The only funding line is "Funds in whole or in part for our programs are provided by AgeOptions." (page footer). A family needs to know this, so suggest: "The center's page does not say what respite costs; ask when you call."
- Parent living with dementia. Source, under "GUIDE Program: Support for Living Well With Dementia": "Some caregivers qualify for respite services. GUIDE is a free program through Medicare." Scope: people living with dementia, through Medicare. The NSSC page does not say which Medicare (Original Medicare or a Medicare Advantage plan). Any sentence the guide adds must say that, or cite CMS's own GUIDE Model page for who qualifies.

## Counts and verdict

Quotations checked: 2 changed (20 on the page, all FOUND). Claims scope-checked: 11. Scope defects: 1. Corrections required: 2.
Verdict: publish-ready after corrections

Corrections applied: claude/skokie-caregiver-line 4840c4b, 2026-12-18, cse_014eaiScjHNKwz4Pu9cdu7ef (both required corrections; footnote via figures_except; check-guides.js re-pinned)

## Reader check 2026-12-18

Checked: commit 4840c4b on claude/skokie-caregiver-line, read in /tmp/reader-skokie-who-to-call (tip 76f9715, whose later commit touches only morton-grove-who-to-call). quotecheck run with an empty cache: skokie-who-to-call 20/20 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 19 cited pages, 0 unreadable. I read https://www.nssc.org/programs/caregiver-support/ in full from that fresh fetch, and it returns HTTP 200 today.

- Sentence: "North Shore Senior Center says the primary caregiver of an older adult with physical or cognitive limitations may be eligible for respite; among its conditions, the person cared for must "reside in Evanston, or the townships of Maine, New Trier, Niles, or Northfield" (Skokie is in Niles Township) and must be open to one of the center's care coordinators, with a comprehensive care coordination assessment in the past 12 months." Sources: nssc.org, under "Respite for the Caregiver": "As the primary caregiver of an older adult who has physical and/or cognitive limitations, you may be eligible to receive respite services"; "Must reside in Evanston, or the townships of Maine, New Trier, Niles, or Northfield"; "Must be open to a NSSC care coordinator and have had a comprehensive care coordination assessment in the past 12 months". For the parenthesis, the Niles Township FAQ cited on the page says "Serving Skokie, Lincolnwood, Golf...". Result: same scope. The quotation is FOUND word for word. The paraphrase names the primary caregiver and the limitations condition, and "among its conditions" covers the conditions it leaves out ("Must be age 60 or older or has a diagnosis of dementia...", "Must reside with family caregiver...", "There is some indication of caregiver stress"). The 12 months is correct today. Correction 1 is applied.
- Sentence (unchanged, checked against the corrected one): "The center says respite "can be in-home assistance, adult day service for people living with memory loss, or a brief stay in a nursing facility."" Source: same section, "Respite for the Caregiver", word for word. Result: same scope, because it comes from the section that carries the eligibility conditions the guide cites.
- Sentence (fine print): "Every figure on this page was read from the source listed above on 15 December 2026, except North Shore Senior Center's, read on 18 December 2026." Source: the NSSC figures (12 months and 847.784.6041, "To learn more, email caregiversupport@nssc.org or call 847.784.6041", "Respite for the Caregiver") are as on the page fetched today, 18 Dec 2026. It agrees with the "Numbers and hours" sentence ("North Shore Senior Center's caregiver line on 18 December 2026"). Result: same. Correction 2 is applied.
- Links: tel:+18477846041 matches 847.784.6041. https://www.nssc.org/programs/caregiver-support/ returns 200. /guides/evanston-who-to-call/ exists on origin/main. Result: same.
- Recommended additions from the review (the cost line and the Medicare GUIDE program, with scope) are not applied yet. They are not defects and do not block publish-ready, but they are still open as Improve items.
Corrections verified

Reader: agent in cse_014eaiScjHNKwz4Pu9cdu7ef
