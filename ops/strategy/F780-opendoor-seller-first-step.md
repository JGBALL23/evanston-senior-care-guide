# F780 Opendoor: the first step for a seller who is not sure yet (4 Dec 2026)

## Source
All read 4 Dec 2026 with curl (plain request, all answered 200); text taken from the served HTML.
- Home page, https://www.opendoor.com/ (first ask, the four steps, FAQ, the weekly neighbourhood report).
- How selling works, https://www.opendoor.com/how-it-works-sell (steps, what happens after each, FAQ on timing and cancelling).
- Home value estimator, https://www.opendoor.com/home-value-estimator (the step for someone only exploring).
- Illinois sell page, https://www.opendoor.com/sell/illinois_other (read for completeness; its market figures and cost percentages are Opendoor's and are not used here).
- Nothing refused.

## The idea
Opendoor makes the first step one field: the home's address, with "Takes 2 minutes" and "Your information stays private" beside it. Every later step is numbered and says what comes back and when: an estimated offer within 24 hours, a final offer within a few days, a closing date the seller picks. For someone not ready to sell it offers a lower rung: a free value range "without signing up or committing to sell", which says plainly what it is not (not an offer, not a guaranteed price) and that the offer is "a separate, optional step". Under it sits "Keep planning your next move": optional next tools (proceeds, timing) for the person still deciding. The seller can cancel without penalty any time before closing, and a free weekly report keeps a "just exploring" owner in touch without a sales step.

## Us today
- Our first rung already matches theirs: the six-question assessment is "about two minutes, no name, no email and no phone number" and answers "never leave your device" (/tmp/site/_dist/guides/independent-living-evanston/index.html and selling-parents-house-illinois-medicaid/index.html, assessment box).
- The independent-living page already has the ladder: "Two ways to go from here", one that asks nothing and one that asks how to reach you, each saying what it is; plus "Nothing obliges anyone to move" (/tmp/site/_dist/guides/independent-living-evanston/index.html).
- The tour form already says what it is not: "this form doesn't book anything", with a "Not sure yet" interest (/tmp/site/_dist/app.js).
- The independent-living page already has the "what does staying put cost" worksheet: "Set it beside what the house costs now" with a year of the house's bills and the Illinois senior property-tax exemptions and deferral (/tmp/site/_dist/guides/independent-living-evanston/index.html).
- The selling-the-house page is about Medicaid and care. Its only next steps are the estate-recovery guide and the assessment; it never links to the independent-living page, and the independent-living page never links to it (grep of both built pages, 4 Dec: 0 links either way; source /tmp/site/build-guides.py, about line 13633, "Where this fits with the rest of this site").

## The gap
The low-commitment ladder: we already do this. The one gap Opendoor's "Keep planning your next move" points to is a dead end for one family: a North Shore homeowner's child who searches about selling a parent's house but whose parent needs no care yet (the downsizing case). On our selling page every next step assumes care or Medicaid; the page that answers "less house, not care" is never offered.

## Proposed change
One added paragraph in "Where this fits with the rest of this site" on the live page /guides/selling-parents-house-illinois-medicaid/ (source /tmp/site/build-guides.py, line 13642, the list for that section), inserted after the paragraph that ends "and it does not cover whether your parent needs assisted living, memory care or skilled nursing in the first place.</p>" and before the assessment paragraph.

Old text (unchanged, the anchor):
`skilled nursing in the first place.</p>",`

New text:
`skilled nursing in the first place.</p>",
                "<p>If your parent needs no care yet and the question is simply "
                "less house, <a href=\"/guides/independent-living-evanston/\">Independent "
                "living in Evanston and the North Shore</a> sets out what to write "
                "down before comparing a monthly fee with staying put: a year of "
                "the house&rsquo;s own bills and the property-tax lines to check.</p>",`

No new factual claim: the sentence only describes what our own independent-living page already carries (its section "Set it beside what the house costs now", sourced there to the Illinois Department of Revenue). Pattern behind it: Opendoor's estimator page, "Keep planning your next move", offering an optional next tool to someone only exploring.

## One test
Metric: clicks from /guides/selling-parents-house-illinois-medicaid/ to /guides/independent-living-evanston/ (add ?from=sell-house to the link if the site's link tagging allows it), and tour-form views that follow, over 60 days. Kill date 28 Feb 2027: if the selling page has 20 or more arrivals in that time and the link gets no click, remove nothing but record that downsizing families do not land on that page.

## Needs Joseph
Nothing.

## Not applied, and why
- Cash offers, net-proceeds figures, Illinois closing-cost percentages and market medians: Opendoor's commercial figures, not a source we can cite for a family's money, and nothing on prices.
- The single-field, address-first ask: our first rung asks for nothing at all, which is already lower.
- The weekly neighbourhood report (a recurring email): the opt-in reminder list does not exist yet (L07); no new accounts or sending.
- Testimonials ("Hear from families"): no honest equivalent yet.
- "2x faster", time-pressure framing and "Homes in your neighborhood are moving fast": that is urgency, which we never use on families.

## Verdict
ACT (small): one internal-link paragraph, ready to apply by review pull request within the day's live-page limit. The rest of the idea: we already do this.
