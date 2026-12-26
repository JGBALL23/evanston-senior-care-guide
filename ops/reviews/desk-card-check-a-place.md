# Reader review: desk-card-check-a-place (branch claude/desk-card-check-a-place-20261226, commit 62bde5f)

Reviewed 26 December 2026 by an independent reader, in a clone at /tmp/reader-desk-card-check-a-place. No file of the repository was changed.

What was reviewed: the new desk card _dist/downloads/desk-card-check-a-place.pdf (built by tools/desk_cards.mjs; one page, 306 x 396 pt), and the other text this commit adds. That is the Checked on / Good through / What this is box on _dist/downloads/check-a-place-yourself.pdf and on _dist/downloads/senior-living-evanston-where-to-look.pdf, the new download link on /guides/check-illinois-inspection-records/, and the two new lines on /for-organizations/. The sheets' body lines are unchanged by this commit (see reviews/check-a-place-yourself.md and reviews/evanston-where-to-look-sheet.md). I re-read only the one body line that comes from a different guide, the hotline.

quotecheck: `python3 /tmp/loop/ops/quotecheck.py --site /tmp/reader-desk-card-check-a-place --slug desk-card-check-a-place` printed only "desk-card-check-a-place: no built page at /tmp/reader-desk-card-check-a-place/_dist/guides/desk-card-check-a-place/index.html" and "SUMMARY: desk-card-check-a-place ?/? found". The card is a PDF, not a guide page, so I read it with pdftotext. The card and the new text quote no source in quotation marks. I also ran the checker on the guide the card opens: check-illinois-inspection-records gave 18/18 found, 0 NEAR MATCH, 0 NOT FOUND, 22 cited pages, 0 unreadable.

Sources read today (26 Dec 2026):
- IDPH Nursing Homes (dph.illinois.gov/topics-services/health-care-regulation/nursing-homes.html)
- HFS Supportive Living Program (hfs.illinois.gov/medicalprograms/slf.html)
- IDoA Report Abuse (ilaging.illinois.gov/protectionadvocacy/abuse-reporting.html)
- build-guides.py "reviewed" dates, and the built guide pages on this branch and on origin/main
- data/evanston-communities.json
- tools/sheet_dates.mjs

The card's QR code, rendered at 300 dpi, decodes with zxing-cpp to https://evanstonseniorcareguide.com/guides/check-illinois-inspection-records/?ref=card-check. tools/test_desk_cards_pdf.py: PASS, 0 failures.

## Table

| # | The guide's claim | The guide's scope | The source's scope (heading) | Result |
|---|---|---|---|---|
| 1 | Card heading: "Which place is good?" | a family choosing a place | /for-organizations/, "How to check a nursing home or assisted living yourself" entry: "For the family that asks which place is good". The new "Which page to give a family" line sends that question to the inspection-records guide and this sheet | same |
| 2 | Card: "Where each kind of place's public record is in Illinois and how to read it, on one free page." | every kind of place (any senior living or care setting) in Illinois | Sheet title: "How to check a nursing home or assisted living yourself, from public records". It gives a record location only for a nursing home and for IDPH-licensed assisted living (memory care: "check that record as above"). For supportive living it says only "is not licensed under that law and will not be on that list". For independent living: "it has no state inspection record of this kind" | SCOPE DEFECT, correction C1 |
| 3 | Card: "It names no place and recommends none." | the sheet | Sheet lead: "It names no place and recommends none." The sheet names only State and federal agencies | same |
| 4 | Card: "Scan to open the guide and its current one-page sheet, or type evanstonseniorcareguide.com/guides/check-illinois-inspection-records/" | the code and the printed address | The decoded QR code is the same guide URL with ?ref=card-check. It returns 200 live. On this branch the guide links /downloads/check-a-place-yourself.pdf ("Print these steps on one page") | same |
| 5 | Card and sheet: "Checked on 3 December 2026." | the sheet's contents | check_a_place_sheet.mjs REVIEWED: check-illinois-inspection-records "3 December 2026", nursing-homes-evanston "13 December 2026". These match build-guides.py ("2026-12-03", "2026-12-13") and the built pages ("Last reviewed 3 December 2026.", "Last reviewed 13 December 2026."). The oldest is 3 Dec | same |
| 6 | Card and sheet: "Good through 3 March 2027." | when a desk should fetch a new copy | sheet_dates.mjs: oldest check + GOOD_DAYS (90, a proposal for the owner). 3 Dec 2026 + 90 days = 3 Mar 2027 | same |
| 7 | Card and sheet: "The link opens the guide page, which always carries the current sheet." | the printed link and the QR code | The card's and the sheet's links open /guides/check-illinois-inspection-records/. On this branch that page carries the sheet link. On main it does not yet; this commit adds the link, so it ships with the card | same |
| 8 | Card, What this is: "Every line is taken from one of the site's dated guides, each citing its official sources." | the sheet's lines | check_a_place_sheet.mjs SENTENCES: 27 from check-illinois-inspection-records and 1 (the hotline) from nursing-homes-evanston. Both guides are dated and have Sources sections | same |
| 9 | Card and sheet: "No sign-up needed." | the card and the sheet | The card's only link is the guide URL. The sheet's only link is the guide URL with ?ref=sheet-check. Neither PDF has a tour line or links a form | same |
| 10 | Card and sheet: "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions." | every printable | disclosure-policy.md section 1, "The default line": the same words. The card names no community (section 2.1) | same |
| 11 | Card: "Educational only, not legal or medical advice." Sheet: "Educational only, not medical, legal or financial advice." | the printable | the wording of the existing cards and sheets | same |
| 12 | Sheet: "What this is. Every line is from one of the site's dated guides, each citing its official sources." | the sheet's lines | as row 8 | same |
| 13 | Sheet footer: "Free, no sign-up." removed, and "No sign-up needed." now sits in the box | the sheet | — | same |
| 14 | Body line (re-read because its source is the other guide): "The Department's Nursing Home Hotline, 800-252-4343, runs 24 hours a day." | under A NURSING HOME | IDPH Nursing Homes, today: "The Department's 24-hour a day Nursing Home Hotline (800-252-4343) receives nearly 19,000 calls and, as a result, staff respond to more than 5,000 complaints." | same (number and hours hold today; scope nursing homes) |
| 15 | New download link on /guides/check-illinois-inspection-records/: "Print these steps on one page" / "A one-page PDF of where each record is and how to read it, from this page. No email or sign-up." | the sheet's lines, said to come from this page | As row 8: the hotline line is from nursing-homes-evanston. The number 800-252-4343 does not appear on check-illinois-inspection-records (grep: 0) | Correction C2 (not a scope defect: the sheet's provenance is misstated) |
| 16 | /for-organizations/, desk cards paragraph: adds "How to check a place yourself" linking /downloads/desk-card-check-a-place.pdf | the card | The file exists on this branch, which ships with the link | same |
| 17 | /for-organizations/, "Which page to give a family": "Which place is good?" goes to the inspection-records guide (sheet: "How to check a nursing home or assisted living yourself") | a family choosing a place | The sheet title gives the scope (nursing home or assisted living) in the same line | same |
| 18 | Evanston sheet: "Checked on 19 December 2026. Good through 19 March 2027." | the sheet's counts | data/evanston-communities.json read.idph "19 December 2026", read.cms "25 December 2026". The page /senior-living-evanston/ prints "The State's record read 19 December 2026; Medicare's data read 25 December". Oldest 19 Dec + 90 days = 19 Mar 2027 | same |
| 19 | Evanston sheet: "The link opens the guide page, which always carries the current sheet." | the link | The sheet links https://evanstonseniorcareguide.com/senior-living-evanston/?ref=sheet-evanston (200 live). On both main and this branch that page links /downloads/senior-living-evanston-where-to-look.pdf | same |
| 20 | Evanston sheet: "What this is. Every count is from the public list named with it, read on the date it gives." | the three counts | "4 on the State's list ... (read 19 December 2026)", "3 Evanston establishments (read 19 December 2026)", "8 nursing homes ... (read 25 December 2026)". Each names its list (IDPH facility lookup, Medicare Care Compare) | same |
| 21 | Evanston sheet: no desk card is built for /senior-living-evanston/ (owner's decision) | — | desk_cards.mjs CARDS has three entries, none for that page. The test checks this | same |
| 22 | Links (rule d) | — | All return 200 live today: the guide URL with ?ref=card-check; /senior-living-evanston/; /for-organizations/; /privacy/; www.medicare.gov/care-compare/; the IDPH violator-quarterly-reports and assisted-living pages; llcs.dph.illinois.gov/s/facility-lookup. The guide and /senior-living-evanston/ exist on main. /downloads/desk-card-check-a-place.pdf is new in this commit | same |

## Required corrections

C1 (SCOPE DEFECT). Card, "what" line (tools/desk_cards.mjs, CARDS, name "check-a-place", field what).
- Now: "Where each kind of place's public record is in Illinois and how to read it, on one free page. It names no place and recommends none."
- Write: "Where an Illinois nursing home's or assisted living's public record is and how to read it, on one free page. It names no place and recommends none."
- Source: the sheet's title, "How to check a nursing home or assisted living yourself, from public records". The sheet gives no record location for a supportive living community, only that it "is not licensed under that law and will not be on that list; the Illinois Department of Healthcare and Family Services runs the Supportive Living Program". For independent living it gives none: "This site found no Illinois care license for it, so it has no state inspection record of this kind."
- Why it matters: under "Which place is good?", a family whose parent is in, or headed to, a Medicaid supportive living community (or home care or adult day) would expect this sheet to tell them where that record is, and it does not.
- The /for-organizations/ entry for the sheet uses the same phrase ("where each kind of place's public record is"). It predates this commit; fix it in the same pass if the owner agrees.

C2. New download link on /guides/check-illinois-inspection-records/ (build-guides.py, CHECK_A_PLACE_SHEET).
- Now: "A one-page PDF of where each record is and how to read it, from this page. No email or sign-up."
- Write: "A one-page PDF of where each record is and how to read it, from this page and the site's nursing home guide. No email or sign-up." Or: "...in this site's own words."
- Source: tools/check_a_place_sheet.mjs, SENTENCES: ["The Department's Nursing Home Hotline, 800-252-4343, runs 24 hours a day.", N], where N = "nursing-homes-evanston". The number 800-252-4343 is not on check-illinois-inspection-records.
- The sheet's lead ("From this guide's page ...") has the same gap. It predates this commit and was accepted in reviews/check-a-place-yourself.md; fix it in the same pass if the owner agrees.

## Recommended additions (not defects; apply as Improve, to be verified later)

R1. Sheet, ASSISTED LIVING, after the supportive living sentence: a place to turn for a family whose parent is in a supportive living community, which the card's question reaches. IDoA, "Report Abuse": "For residents who live in Supportive Living Program (SLP) settings , call the Illinois Department of Healthcare and Family Services' SLP Complaint Hotline : 1-844-528-8444". Scope: residents of Illinois Supportive Living Program settings, complaints, not inspection records. The line must say so, for example: "For a supportive living community, the Illinois Department of Healthcare and Family Services' SLP Complaint Hotline is 1-844-528-8444." The sheet's test requires each sentence to appear on a guide, so the guide needs the sentence first.

Quotations checked: 0. Claims scope-checked: 22. Scope defects: 1. Corrections required: 2.
Verdict: publish-ready after corrections

Reader: agent in cse_014eaiSbBvxBM78zqZKUdxHV

Corrections applied: claude/desk-card-check-a-place-20261226 59886ce, 26 December 2026, cse_014eaiSbBvxBM78zqZKUdxHV (C1, C2; R1 not applied: the sheet prints only sentences of live guides, so the line would first need a guide that prints it)

## Reader check 26 December 2026

Checked in a fresh clone of claude/desk-card-check-a-place-20261226 at 59886ce (/tmp/reader-desk-card-check-a-place); no file of the repository changed. quotecheck --slug desk-card-check-a-place again printed only "no built page ... ?/? found" (the card is a PDF; read with pdftotext). On the guide the card opens, check-illinois-inspection-records: 18/18 found. The rebuilt card PDF prints the new tools/desk_cards.mjs text; the built guide page prints the new build-guides.py note.

- C1, card: "Where an Illinois nursing home's or assisted living's public record is and how to read it, on one free page. It names no place and recommends none." Source: the sheet's title, "How to check a nursing home or assisted living yourself, from public records", and its sections A NURSING HOME and ASSISTED LIVING (memory care: "check that record as above"; independent living: no state inspection record; supportive living: "not licensed under that law and will not be on that list"). Same scope: the card now claims only nursing homes and assisted living in Illinois, which is what the sheet covers.
- C2, guide download note on /guides/check-illinois-inspection-records/: "A one-page PDF of where each record is and how to read it, from this page and the site's nursing home guide. No email or sign-up." Source: tools/check_a_place_sheet.mjs SENTENCES, 27 lines from check-illinois-inspection-records and one, "The Department's Nursing Home Hotline, 800-252-4343, runs 24 hours a day.", from nursing-homes-evanston ("Nursing Homes and Short-Term Rehab in Evanston, IL", last reviewed 13 December 2026), where it appears once. IDPH Nursing Homes, today: "The Department's 24-hour a day Nursing Home Hotline (800-252-4343) receives nearly 19,000 calls ...". Same scope: provenance is now stated correctly. Nit, not a defect: the site has about 19 guides on nursing homes, so "the site's Evanston nursing homes guide" would name it more exactly.
- Links (rule d): /downloads/check-a-place-yourself.pdf, /guides/check-illinois-inspection-records/ and /guides/nursing-homes-evanston/ exist on main; the guide URL with ?ref=card-check returns 200 live.
- R1 was not applied, and the worker gave a reason (the sheet prints only sentences from live guides). It is still open as an Improve item and does not block publication.

Corrections verified
Reader: agent in cse_014eaiSbBvxBM78zqZKUdxHV
