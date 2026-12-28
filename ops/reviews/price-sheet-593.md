# Reader review: price sheet of pull request #593 (key price-sheet-593)

Read on 28 December 2026 by an independent reader. Branch claude/price-sheet-20261228 at f8471d3 (f8471d315f3bab6d430c5ab23738f3346c236921), cloned into /tmp/reader-price-sheet-593. No file of the repository was changed. Nothing was committed, pushed or sent.

Read: `_dist/downloads/senior-living-prices-near-evanston.pdf` (pdftotext -layout and -raw, plus a 200 dpi render in grayscale and in hard black and white); `_dist/senior-living-prices/index.html` (it is the same as `senior-living-prices/index.html`); `tools/price_sheet.mjs`; `data/help-places.json`; `netlify/functions/help-answer.mjs`; `ops/operator/disclosure-policy.md`; and the 12 source pages linked from the 12 named places' cards, fetched today.

## The checker

`python3 /tmp/loop/ops/quotecheck.py --site /tmp/reader-price-sheet-593 --slug price-sheet-593` printed, in full:

    price-sheet-593: no built page at /tmp/reader-price-sheet-593/_dist/guides/price-sheet-593/index.html
    SUMMARY: price-sheet-593 ?/? found

The checker reads only `_dist/guides/<slug>/index.html`. This piece is a PDF, so the checker read nothing. I did every check below by hand, against the built price page and against the 12 cited pages, all fetched today (all 12 answered 200).

The PDF matches the generator. The words of the PDF text and the words of `html()` from `tools/price_sheet.mjs` are the same multiset, 550 words each. `python3 tools/test_price_sheet_pdf.py` gives 37 PASS and 0 failures.

## Table

| # | The sheet's claim | The sheet's scope | The source's scope, with heading | Result |
|---|---|---|---|---|
| 1 | "As each place prints them on its own site, read on 28 December 2026." | The 12 named places | Price page lead: "Read on December 28, 2026." Every card says "read December 28, 2026". `data/help-places.json` gives read 2026-12-28 for all 12 | same |
| 2 | "A starting price is not the total cost. It is the lowest price a place prints, usually for its smallest apartment and often before care." (word for word, `NOT_TOTAL`) | Every price on the sheet | Price page lead, the same characters. Scope: every price on the page | same |
| 3 | "Nothing here is ranked or recommended, and no place pays to be listed." | The sheet | Price page, "What this page cannot tell you", the same characters | same |
| 4 | Weinberg Community. Assisted living: from $7,875 (one bedroom); Memory care: no price printed; "Its page does not say “a month”." | Deerfield, AL and MC | Card: the same. weinbergcommunity.net/floor-plans/, "Assisted Living Floor Plans": "One-Bedroom Starting at $7,875". No memory care price and no "month" on the page | same |
| 5 | Trulee Evanston. AL: from $7,575 (studio) | Evanston, AL | Card: the same. truleeevanston.com/floor-plans/, "Assisted Living Floor Plans": "Studio Prices starting at $7,575" | same |
| 6 | Trulee Evanston. MC: from $11,750 (studio, care included). No "a month" | Evanston, MC | Card: the same. Under "Memory Care Floor Plans": "Rates listed include the cost of care for each memory care floor plan. Private Studio Prices starting at $11,750". No "month" | same |
| 7 | Arbor Terrace Glenview. AL: from $6,145 a month | Glenview, AL | Card: the same. arborcompany.com …/glenview: "Assisted Living … Apartments starting at $6,145". "Monthly" is not beside the figure, but the page says "a transparent monthly rental model" and "a month-to-month rental community" | same (note: the page's rule takes this as monthly, without the "a month" note, because the site calls it a monthly rental) |
| 8 | Arbor Terrace Glenview. MC: from $8,800 a month (a program for early memory loss from $7,040) | Glenview, MC | Same page: "Memory Care … Apartments starting at $8,800". "Bridges Program … for seniors in the early stages of memory loss or dementia. Apartments starting at $7,040" | same |
| 9 | Emerald Place. MC: from $6,999 a month | Glenview, MC | Card: the same. anthemmemorycare.com …/emerald-place: "Suites from $6,999/month" | same |
| 10 | Arbor Terrace Highland Park. AL: from $5,245 a month | Highland Park, AL | Card: the same. arborcompany.com …/highland-park: "Apartments starting at $5,245". The page also says "paid as one monthly payment" | same (note as row 7) |
| 11 | Arbor Terrace Highland Park. MC: from $9,450 a month (a program for early memory loss from $6,130) | Highland Park, MC | Same page: Memory Care "Apartments starting at $9,450", Bridges Program "starting at $6,130" | same |
| 12 | Sunrise of Highland Park. AL: from $4,900 a month (studio) | Highland Park, AL | Card: the same. sunriseseniorliving.com …/sunrise-of-highland-park, "Assisted Living": "Studio $4,900+ Per Month" | same |
| 13 | Sunrise of Highland Park. MC: from $8,400 a month (shared suite; studio from $10,300) | Highland Park, MC | Card: the same. Same page, "Memory Care": "Companion Suite $8,400+ Per Month", "Studio $10,300+ Per Month". "Shared suite" is the guide's own words for a companion suite and is not in quotation marks | same |
| 14 | Modena Green Oaks. AL: from $7,450 (one bedroom) | Lake Bluff, AL | Card: the same. modenagreenoaks.com/floor-plans/, "Assisted Living Floor Plans": "1 Bedroom Willow A … Prices starting at $7,450" | same |
| 15 | Modena Green Oaks. MC: from $7,200 (shared room; studio from $8,725). No "a month" | Lake Bluff, MC | Card: the same. Under "Memory Care Floor Plans": "Shared Bedroom Maple A … $7,200" and "Studio Magnolia A … $8,725". No "month" | same |
| 16 | The Carrington at Lincolnwood. AL: from $7,100 a month (studio; care options and rates vary based on individual needs) | Lincolnwood, AL | Card: the same. srgseniorliving.com …/floor-plans-and-pricing/: "Murphy – From $7,100/mo.* Assisted Living Studio" and "*Assisted Living Care Options and Rates Vary Based on Individual Needs" | same |
| 17 | The Carrington. MC: from $9,100 a month (shared studio; private from $11,500) | Lincolnwood, MC | Same page: "Holabird – From $9,100/mo. Memory Care Shared Studio" and "Adler I – From $11,500/mo. Memory Care Studio" | same |
| 18 | The Carrington. Community service fee: $6,000 for assisted living and memory care | Lincolnwood, AL and MC | Card: the same. Same page: "Assisted Living & Memory Care Community Service Fee: $6,000." | same |
| 19 | Lincolnwood Place. AL: no price printed; Without naming the kind: rates starting at $3,800. No "a month" | Lincolnwood | Card: the same. seniorlifestyle.com …/lincolnwood-place: "Premium Floor Plans Rates starting at $3,800* Azalea Studio Rose One Bedroom". The page does not say which kind of living this is, and has no "month" | same |
| 20 | Montclair Senior Living and Memory Care. AL: from $4,800 a month (studio; a community fee of $5,500) | Morton Grove, AL | Card: the same. montclairalmc.com/pricing/, "Assisted Living": "Community Fee $5,500 All-Inclusive Studio $4,800 Per month" | same (see Recommended additions) |
| 21 | Montclair. MC: from $7,700 a month (studio; a community fee of $5,500) | Morton Grove, MC | Same page, memory care: "Community Fee $5,500 Studio $7,700 Per month" | same |
| 22 | North Shore Place. AL and MC: no price printed; Without naming the kind: rates starting at $10,104. No "a month" | Northbrook | Card: the same. seniorlifestyle.com …/north-shore-place: "Premium Floor Plans Rates starting at $10,104*". Kind not named, no "month" | same |
| 23 | Artis Senior Living of Wilmette. MC: from $10,995 (studio). No "a month" | Wilmette, MC | Card: the same. artisseniorliving.com …/pricing/, "Pricing & What's Included, Memory Care": "Studio Suite $10,995.00". "Month" appears only in a cost calculator ("Total Monthly Expenses") | same |
| 24 | The short term “a month” in "Its page does not say “a month”." (6 rows) | Weinberg, Trulee, Modena, Lincolnwood Place, North Shore Place, Artis | None of the 6 pages says "a month", "per month" or "/mo" beside the price | same |
| 25 | "11 other licensed places in these towns print no assisted living or memory care price. They are named, with the page each was looked for on, at evanstonseniorcareguide.com/senior-living-prices." | Licensed places in the sheet's ten town headings, other than the 12 named. "Other" says that the 12 named places do print an AL or MC price | Price page cards and `data/help-places.json` (23 licensed places; 23 − 12 = 11). The 11 are The Mather, Three Crowns Park, Westminster Place, Belmont Village, Vi at The Glen, Lake Forest Place, The Wellshire, Arden Courts, Covenant Living, Inspirations, Northbrook Inn. (a) Lake Forest Place is in Lake Forest, which is not one of the sheet's towns. (b) Lincolnwood Place and North Shore Place are named on the sheet, but their cards say "Assisted living: no price printed" (and North Shore Place "Memory care: no price printed"). Their only price does not name the kind | **SCOPE DEFECT** (place, in (a), and which places, in (b)). The number 11 is right. Corrected sentence below |
| 26 | Four questions, "FROM A STARTING PRICE TO THE TOTAL COST" (Care. … / A larger apartment … / One-time fees. … / The next increase. …) | Any of the sheet's prices | Price page, "From a starting price to the total cost". All four have the same characters. The page's fifth item, on entrance fees, is left out. That is right, because the sheet prints no entrance fee | same |
| 27 | "Ask each place for the total in writing." | All places | Price page, same section, the same characters | same |
| 28 | "Every licensed place in 17 towns that fits the kind of care, the town and the monthly range a family gives, with the State's record and the starting price each prints. Free." | The /help/ answer | `help-answer.mjs`: TOWNS has 17 towns, and the answer says "the 17 towns this guide covers" | same |
| 29 | "Checked on 28 December 2026. Good through 28 January 2027: prices change without notice; ask for the next sheet." | The sheet | The read date of all 12 rows is 2026-12-28. Good through is one month later, as work order P3 asks. The price page says "places change prices without notice" | same |
| 30 | The default line: "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions." | The sheet | Disclosure policy, section 1, "The default line", the same characters | same |
| 31 | The sheet names no place it may not name | The sheet | Section 1 of the policy names no place. The places that may not be named on a general printable are the author's workplace (Westminster Place) and the places with its operator (Lake Forest Place, Ten Twenty Grove): section 0, points 1, 4 and 6. None of the three is in the PDF text. `NOT_NAMED` in the generator holds those three | same (note: the PR body and the head of `tools/price_sheet.mjs` cite "section 1" for this list, but the list is in section 0. This does not change the sheet) |
| 32 | The link and the QR code open /help/?ref=sheet-prices | The sheet | The PDF's only link annotation is `https://evanstonseniorcareguide.com/help/?ref=sheet-prices`. The QR code, decoded with jsQR from the 200 dpi render, from the grayscale render and from a hard black and white threshold, gives the same URL. The tag matches the PR body ("/help/?ref=sheet-prices") | same |
| 33 | Links against main | The sheet | `help/index.html` and `senior-living-prices/index.html` are not on origin/main. The live site answers 404 for /help/ and /senior-living-prices/. Both arrive with #581, which this PR carries ("Merging this also merges #581") | same once #581 and this PR are deployed. The sheet must not be handed out before then |
| 34 | One printed page, readable in black and white | The sheet | pdfinfo: Pages 1, 612 x 792 pts (letter). In grayscale every line is readable: the amber town headings and the grey "Its page does not say" notes come out as mid grey on white. The QR code decodes even after a hard black and white threshold | same |

## Required corrections

1. **Row 25: the count sentence (scope defect in place and in which places).** The sheet now reads: "11 other licensed places in these towns print no assisted living or memory care price."
   - One of the 11, Lake Forest Place, is in Lake Forest, and Lake Forest is not one of the sheet's town headings.
   - "Other" makes the 12 named places the ones that print an AL or MC price. But Lincolnwood Place and North Shore Place print neither. Each prints only a price that does not name the kind of living.

   The sources behind this:
   - Price page card, Lake Forest Place: "Lake Forest / Lake Forest Place / 1101 Pembridge Dr, Lake Forest / Assisted living: no price printed / Memory care: no price printed".
   - Price page card, Lincolnwood Place: "Assisted living: no price printed … Without naming the kind: rates starting at $3,800".
   - Price page card, North Shore Place: "Assisted living: no price printed / Memory care: no price printed / Without naming the kind: rates starting at $10,104".
   - Price page, "Which places are on this page": "The State's lookup shows no licensed place in Bannockburn, Glencoe, Highwood, Kenilworth, Northfield, Skokie and Winnetka."

   Corrected sentence. It keeps the count and does not name Lake Forest Place:

   > "The other 11 licensed places in the 17 towns this guide covers print no price for assisted living or memory care, and none without naming the kind. They are named, with the page each was looked for on, at evanstonseniorcareguide.com/senior-living-prices."

   In `tools/price_sheet.mjs`, change the sentence after the table. Then rebuild the PDF and run `tools/test_price_sheet_pdf.py`.

## Recommended additions

1. **Montclair, assisted living (Morton Grove, AL only).** Its pricing page calls the plan "All-Inclusive": "Assisted Living … Community Fee $5,500 All-Inclusive Studio $4,800 Per month". The card and the sheet say only "(studio; a community fee of $5,500)". A family comparing $4,800 with other assisted living prices would need to know that the place calls this rate all-inclusive, and to ask whether care is in it. Trulee's memory care line already says "care included", from its own page.
   - Add to the card (in `tools/build_prices.mjs` or `data/help-places.json`), and so to the sheet: "(all-inclusive studio, as the page calls it; a community fee of $5,500)".
   - The sheet copies the page, so the page changes first. Apply this as an Improve and verify it in a later session.

## Counts

Quotations checked: 9. Claims scope-checked: 34. Scope defects: 1. Corrections required: 1.

The 9 quotations are the short term “a month”, and 8 sentences the sheet copies word for word: the not-the-total sentences, "Nothing here is ranked…", the four questions, "Ask each place for the total in writing." and the default line.

Verdict: publish-ready after corrections. The count sentence (row 25) must name the right towns and must not suggest that Lincolnwood Place and North Shore Place print an assisted living or memory care price. Every price line, both dates, the question wording, the default line, the link and the QR code hold. The sheet must not be handed out before #581 and this PR are live, because /help/ and /senior-living-prices/ are 404 today.

Reader: agent in cse_014eaiSbXJGWfE9fgJPgjFk3
Corrections applied: claude/price-sheet-20261228 a3cf2b2 (the reader's count sentence word for word) and f86501f (back to one page), 28 Dec 2026, cse_014eaiSbXJGWfE9fgJPgjFk3. Recommended addition (Montclair "All-Inclusive Studio") not applied: the price page changes first.
