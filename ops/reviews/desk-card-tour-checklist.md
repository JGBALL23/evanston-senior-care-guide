# Reader review: desk-card-tour-checklist (branch claude/desk-card-tour-checklist, commit 3902818)

Reviewed 27 December 2026 by an independent reader in a clone at /tmp/reader-desk-card-tour-checklist. No file of the repository was changed.

What was reviewed:
- The new desk card _dist/downloads/desk-card-tour-checklist.pdf, built by tools/desk_cards.mjs (CARDS, name "tour-checklist"). It is one page.
- The two new pieces of text on /for-organizations/ (build-guides.py FOR_ORGS_SITUATIONS and build_for_orgs).
- The sheet the card exists to hand out, _dist/downloads/senior-living-tour-checklist.pdf. That file is byte-identical to main. I found no earlier review that scope-checked its printed facts, and the card says "Its questions follow the site's dated guides, each citing its official sources", so I checked its three printed facts and its two pointers to sources.

quotecheck:
- `python3 /tmp/loop/ops/quotecheck.py --site /tmp/reader-desk-card-tour-checklist --slug desk-card-tour-checklist` printed only "desk-card-tour-checklist: no built page at .../_dist/guides/desk-card-tour-checklist/index.html" and "SUMMARY: desk-card-tour-checklist ?/? found". The card is a PDF, not a guide page, so I read it with pdftotext. Neither the card nor the new text quotes a source in quotation marks.
- I also ran the checker on the guide the card opens, assisted-living-cost-illinois. Result: 0 quotations, 5 short terms (1 not found: "Evanston area", which the guide uses as a website's own label, not a quote of a cited page), 11 cited pages, 0 unreadable.

Sources read today (27 Dec 2026):
- CareScout 2025 Cost of Care Survey PDF (assets.carescout.com/x/5c90319b6a/298701.pdf).
- Medicare.gov, "Long-term care" (www.medicare.gov/coverage/long-term-care).
- IDPH, Assisted Living (dph.illinois.gov/topics-services/health-care-regulation/assisted-living.html).
- 210 ILCS 9/90 (ilga.gov). Plain curl failed certificate verification, so I fetched it with the checker's ILGA bundle (/tmp/quotecheck-cache/ilga-bundle.pem): HTTP 200.
- Public Act 104-0589 (ilga.gov, same bundle): HTTP 200.
- The built guides on this branch and on origin/main.

The card's QR code, rendered at 300 dpi, decodes with zxing-cpp to https://evanstonseniorcareguide.com/guides/assisted-living-cost-illinois/?ref=card-tour. That is the PDF's only link, and it returns 200 live.

## Table

| # | The guide's claim | The guide's scope | The source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | Card heading: "We're touring senior living. What do we ask?" | any family touring any senior living (independent living, assisted living, memory care, supportive living, a campus with nursing) | Checklist title "Senior Living Tour Checklist". Its questions cover every part of a campus ("What is each part of the campus licensed as?", assisted living, memory care, nursing) | same (but see row 12: one fact the checklist prints holds only for assisted living) |
| 2 | Card: "One page of questions to ask at every community you tour, with a column for each of up to three, so the answers can be compared side by side." | the checklist | Checklist: "Compare up to three communities, one column each." The columns are COMMUNITY 1, 2 and 3. "Ask every question on every tour." It is one page (pdfinfo) | same |
| 3 | Card: "It names no community and ranks none." | the checklist | Checklist footer: "It ranks no community: use it on every tour." The pdftotext output names no community. test_desk_cards_pdf.py checks for no employer and no tour link | same |
| 4 | Card: "Scan to open the guide and its current one-page sheet, or type evanstonseniorcareguide.com/guides/assisted-living-cost-illinois/" | the code and the printed address | The QR code decodes to that guide with ?ref=card-tour (200 live). The guide, on this branch, on main and live, carries "Download Free Tour Checklist ... A one-page PDF to print and take on every tour." (href /downloads/senior-living-tour-checklist.pdf) | same |
| 5 | Card: "Checked on 11 November 2026." | the checklist's contents | Checklist footer: "Checked November 2026." build-guides.py dates the PDF 2026-11-11 in its TOUR_CHECKLIST comment. PDF CreationDate is 11 Nov 2026. Its body text is unchanged since then (later commits changed only links and the footer, per 2039fffd). Note: the guide the card opens says "Last reviewed 4 November 2026", which is earlier. The card's date is when the sheet was made and approved, not a recorded fact check. Its three facts hold today (rows 10-12) | same (note only) |
| 6 | Card: "Good through 9 February 2027." | when to fetch a new copy | goodThrough(TOUR_CHECKED), sheet_dates.mjs, GOOD_DAYS 90. 11 Nov 2026 + 90 days = 9 Feb 2027 | same |
| 7 | Card: "The link opens the guide page, which always carries the current sheet." | the link | As row 4. The checklist link is TOUR_CHECKLIST, placed after "The four costs that surprise families" | same |
| 8 | Card, What this is: "Its questions follow the site's dated guides, each citing its official sources." | the checklist's lines | The costs questions follow assisted-living-cost-illinois ("The four costs that surprise families", the contract section). The licence and inspection lines and the dementia-care disclosure follow check-illinois-inspection-records. Both guides are dated and list sources | same |
| 9 | Card: "No sign-up needed." "Educational only, not legal or medical advice." Default disclosure line | the card | The guide's download note: "No email or sign-up." The card has one link, the guide. Same wording as the other three cards | same |
| 10 | Checklist: "$6,219 a month is the Illinois statewide assisted living median (CareScout 2025), not an Evanston figure." | Illinois, assisted living, 2025, statewide | CareScout 2025 PDF, table "Assisted Living Community", footnote "Cost of Care Survey, July through November 2025": "Illinois $74,628 $6,219 $204" (monthly = annual / 12). The guide: "CareScout publishes no separate median for Evanston itself." | same |
| 11 | Checklist: "Medicare does not pay for assisted living." | everyone with Medicare | Medicare.gov "Long-term care": "Medicare doesn't pay for long-term care ... You pay all costs for non-covered services, including most long-term care. Facility: You can get non-medical long-term care services at home, in the community, in an assisted living facility, or in a nursing home." Scope is all of Medicare. The page names Medicaid as the other route, and the checklist's row 5 names the Supportive Living Program (Medicaid) | same |
| 12 | Checklist: "Illinois law: the contract must state the base rate, extra-service fees and whether the community fee is refundable." | printed without limit, on a sheet the card hands to every family touring "senior living" | 210 ILCS 9/90, "Contents of service delivery contract" (Assisted Living and Shared Housing Act): "A contract between an establishment and a resident must be entitled "assisted living establishment contract" or "shared housing establishment contract" ..." Item (7): "the base rate to be paid by the resident and a description of the services to be provided as part of this rate". Item (8): "a description of any additional services to be provided for an additional fee". Item (20): "a statement outlining whether the establishment charges a community fee and, if so, the amount of the fee and whether it is refundable" (Source: P.A. 104-191, eff. 1-1-26). The rule covers only assisted living and shared housing establishments licensed under that Act. The guide's own sentence keeps that scope: "Before anyone moves into a licensed assisted living establishment ... The contract must state the base rate ...". The guide says nothing about independent living, a Supportive Living Program setting or a nursing home | SCOPE DEFECT, correction C1 |
| 13 | Checklist: "Nursing care: Medicare Care Compare. Assisted living: IDPH's online list." | where each record is | IDPH Assisted Living: "View the list of Assisted Living and Shared Housing establishments". check-illinois-inspection-records gives Care Compare for nursing homes | same |
| 14 | Checklist: "Memory care: written dementia-care disclosure given?" | memory care | check-illinois-inspection-records: "Illinois requires a facility with an Alzheimer's special care unit to set out certain facts in writing for a potential resident or their representative." The question is limited to memory care in the same line | same |
| 15 | /for-organizations/, "Which page to give a family": "We're touring senior living. What do we ask?" opens the guide "What assisted living actually costs in Evanston and Illinois" | a family touring | The guide carries the checklist (row 4). The checklist itself is not linked there, as check-guides.js requires. The guide's title says assisted living, so the reader can see its scope | same |
| 16 | /for-organizations/, desk cards paragraph: adds "Senior living tour checklist" linking /downloads/desk-card-tour-checklist.pdf | the card | The file is new in this commit and ships with the link | same |
| 17 | Links (rule d) | — | On origin/main: /guides/assisted-living-cost-illinois/ (it carries the checklist link), /downloads/senior-living-tour-checklist.pdf (byte-identical to this branch), /for-organizations/, and the three earlier desk cards. Live 200: the guide with ?ref=card-tour, the checklist PDF, /for-organizations/. /downloads/desk-card-tour-checklist.pdf is not on main; it is new in this commit | same |

## Required corrections

C1 (SCOPE DEFECT). Tour checklist, bottom band, third box (_dist/downloads/senior-living-tour-checklist.pdf; the file has no generator, so the fix is made in its content stream the way tools/checklist_footer_pdf.py edits the footer).
- Now: "Illinois law: the contract must state the base rate, extra-service fees and whether the community fee is refundable."
- Write: "Illinois law, for licensed assisted living: the contract must state the base rate, extra-service fees and whether the community fee is refundable." If space allows, "assisted living or shared housing" is more exact.
- Source: 210 ILCS 9/90, "Contents of service delivery contract": "A contract between an establishment and a resident must be entitled "assisted living establishment contract" or "shared housing establishment contract" as applicable ... and shall include at least the following elements: ... (7) the base rate to be paid by the resident and a description of the services to be provided as part of this rate; (8) a description of any additional services to be provided for an additional fee ...; ... (20) a statement outlining whether the establishment charges a community fee and, if so, the amount of the fee and whether it is refundable". The guide the card opens keeps this to "a licensed assisted living establishment".
- Why it matters now: this commit's card hands the checklist to every family touring "senior living". A family touring an independent living building, a Supportive Living Program community or a campus's nursing side would read the line as a promise about their contract, and this Act does not cover those settings. Neither the guide nor the sheet says which rule, if any, applies to them.
- Alternative if the PDF cannot be edited: narrow the card's question and the /for-organizations/ question to assisted living. That would misdescribe the checklist, which covers the whole campus, so C1 is the better fix.
- Tests to update with it: tools/test_checklist_pdf.py (compares every word outside the footer with main).

## Recommended additions (not defects; apply as Improve, to be verified later)

R1. Checklist, COSTS, "Second-person fee; community fee (refundable?)". Or, if space is short, the guide's contract section. The same statute item tells a family what to ask next when the fee is refundable. 210 ILCS 9/90(20): "if the fee is refundable, the contract must describe the conditions under which it is refundable and how the amount of the refund is determined." Scope: assisted living and shared housing establishment contracts in Illinois (as C1). For example: "If it is refundable, the contract must say when and how the refund is worked out (licensed assisted living)."

Quotations checked: 0. Claims scope-checked: 17. Scope defects: 1. Corrections required: 1.
Verdict: publish-ready after corrections

Reader: independent reader agent, 27 December 2026
Reader: agent in cse_014eaiSeGx9fkgA79Pr5YMAe

Corrections applied: claude/desk-card-tour-checklist 0435e94, 27 December 2026, cse_014eaiSeGx9fkgA79Pr5YMAe (C1 applied; R1 not applied: the band's box holds three lines and is full)
Note (cse_014eaiSeGx9fkgA79Pr5YMAe, 27 December 2026): row 5's citation of a build-guides.py comment was reworded to its date only, for the public-repository check (ops/tools/public_guard.py); the row's finding is unchanged.

## Reader check 27 December 2026

Independent reader, clone of claude/desk-card-tour-checklist at 0435e94 in /tmp/reader-desk-card-tour-checklist; no repository file changed. quotecheck printed only "no built page ... ?/? found" (the change is in a PDF; no quotation marks in it). pdftotext diff of the checklist against 0435e94^ shows one changed sentence and nothing else; the page renders as one page with the box inside the band, three lines, no overlap. The commit changes no link. 210 ILCS 9/90 read from the checker's ILGA cache fetched today 13:09 (direct ilga.gov fetch now returns 403/404 to this client).

- Checklist, bottom band, third box: "Illinois assisted living law: the contract must state the base rate, extra-service fees and whether the community fee is refundable." Source: 210 ILCS 9/90, "Contents of service delivery contract" (Assisted Living and Shared Housing Act): "A contract between an establishment and a resident must be entitled "assisted living establishment contract" or "shared housing establishment contract" as applicable ... (7) the base rate to be paid by the resident and a description of the services to be provided as part of this rate; (8) a description of any additional services to be provided for an additional fee ...; (20) a statement outlining whether the establishment charges a community fee and, if so, the amount of the fee and whether it is refundable" (Source: P.A. 104-191, eff. 1-1-26). Same scope: the sentence now names the assisted living law, so it no longer reads as a rule for independent living or nursing contracts; leaving out shared housing narrows it and makes nothing wrong. R1 (refund conditions) remains a recommended addition, not applied for lack of space; no bar.
Corrections verified
Reader: agent in cse_014eaiSeGx9fkgA79Pr5YMAe
