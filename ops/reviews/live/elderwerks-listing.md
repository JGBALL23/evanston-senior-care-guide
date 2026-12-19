# Review: Elderwerks Educational Services listing (who-to-call pages)

Commit 844f78a on claude/elderwerks-listing-20261219. Pages: evanston-who-to-call, skokie-who-to-call, morton-grove-who-to-call, wilmette-who-to-call, glenview-who-to-call, lincolnwood-who-to-call. Each page gains the same section "Help choosing senior housing" (one paragraph), four source entries (elderwerks.org about, home, list, contact) and, on Evanston, Skokie, Morton Grove and Wilmette, a footnote exception "Elderwerks Educational Services', read on 19 December 2026". Glenview and Lincolnwood carry no exception because both were reviewed on 19 December 2026 and their footnote already reads "read ... on 19 December 2026". The _dist text matches build-guides.py on all six pages. check-guides.js changes: ELDERWERKS_OWN added to OWN_SERVICE_SOURCES for the six slugs; the footnote-exception pin now includes wilmette-who-to-call; the Skokie footnote pin re-pinned to three exceptions.

Independent reader, fresh clone at /tmp/reader-elderwerks. quotecheck results (whole output read):
- evanston-who-to-call: 21 quotations, 21 FOUND, 0 NEAR MATCH, 0 NOT FOUND; 27 cited pages, 0 unreadable
- skokie-who-to-call: 25/25 FOUND; 25 cited pages, 0 unreadable
- morton-grove-who-to-call: 21/21 FOUND; 1 short term (found); 16 cited pages, 0 unreadable
- wilmette-who-to-call: 30/30 FOUND; 15 cited pages, 0 unreadable
- glenview-who-to-call: 25/25 FOUND; 20 cited pages, 0 unreadable
- lincolnwood-who-to-call: 19/19 FOUND; 17 cited pages, 0 unreadable

The checker read every cited page, so no page needed fetching in its place. The reader also fetched all four Elderwerks pages on 19 Dec 2026 (all HTTP 200) and read the claims below against them.

The paragraph that changed (identical on all six pages):

> Elderwerks Educational Services, a not-for-profit in Palatine, gives older adults and their families free guidance on senior housing, care and benefits: 855-462-0100. Its advisors use a parent's care needs, budget and preferred location to suggest senior living communities or help at home, and its site says an advisor "will meet you onsite to tour the community with you". It says its help is free to families "because we are funded by Grants, donations, fundraising, and the communities in our network"; communities join that network to be added to its senior housing referral database. Read on its own site on 19 December 2026.

## Table

| # | Guide's claim | Guide's scope | Source's scope (page, heading) | Result |
|---|---|---|---|---|
| Q1 | "will meet you onsite to tour the community with you" | Elderwerks advisors, for a family touring a senior living community | default.aspx, "Step 2 - Take the tour": "Tour with your advisor or your family. The advisor will meet you onsite to tour the community with you and to make sure all the things important to you are seen and made note of." No payer, place or year limit. Contact page footer, every page: "For your complimentary, person-centered assistance or help touring a senior community, call an Elderwerks Advisor today at 855-462-0100." | FOUND, same scope. The guide says "its site says", which matches what the source says. The source puts the advisor's tour next to touring with family. See Recommended additions. |
| Q2 | "because we are funded by Grants, donations, fundraising, and the communities in our network" | Why Elderwerks' help is free to families | about/default.aspx, "About Us": "The information and assistance is free to you. ... We can provide these services to you for free, because we are funded by Grants, donations, fundraising, and the communities in our network." | FOUND (exact, capital G as in source), same scope |
| C1 | Not-for-profit | The organisation | default.aspx: "Elderwerks Educational Services is a not-for-profit 501(c)3 organization"; About Us: "Elderwerks is a complimentary, not-for-profit organization" | Same |
| C2 | In Palatine | The organisation's address | contact.aspx, "Address": "251 E. Northwest Hwy. Palatine, IL 60067" | Same |
| C3 | Free guidance on senior housing, care and benefits for older adults and their families | Older adults and families (the guide's readers) | About Us: "offering older adults, seniors, caregivers, and families information, referrals, and guidance for all types of senior housing , care, benefits, and services"; default.aspx, "Why Choose Elderwerks?": "100% Free to Families: Our expert advisory services are provided at no cost to you." | Same. No payer, setting or place limit in the source. |
| C4 | Phone 855-462-0100 | Anyone calling | contact.aspx "Phone 855-462-0100"; header of all four pages | Same; tel:+18554620100 matches |
| C5 | Advisors use a parent's care needs, budget and preferred location to suggest senior living communities or help at home | Families choosing housing or home help for a parent | About Us: "Using the information you provide; medical conditions, amenities sought, budget, location requirements, etc. Elderwerks Senior Advisor will be help you find the services and/or community that best suits your needs."; "Our person-centered referrals help older adults and seniors find services needed to remain in their home or successfully transition from one home to another." default.aspx, "Search Tools": "information on communities and home care providers" | Same (fair paraphrase; "medical conditions" is rendered as "care needs") |
| C6 | Help is free to families | Families | Q2 and C3 sources | Same |
| C7 | Communities join that network to be added to its senior housing referral database | Senior living communities (providers) | list.aspx, "Promote Your Community": "Join the Elderwerks network and we will add your community to our senior housing referral database." | Same. The guide does not say whether joining costs money, and neither does the source. Together with Q2 ("funded by ... the communities in our network"), the guide tells the family that communities fund it, which is the conflict of interest a family needs to know about. |
| C8 | "Read on its own site on 19 December 2026." | Date the facts were read | The reader re-read all four pages on 19 Dec 2026; every fact above holds today | Same |
| C9 | Footnote: "... except ... Elderwerks Educational Services', read on 19 December 2026" (Evanston, Skokie, Morton Grove, Wilmette); Glenview and Lincolnwood: "Every figure on this page was read ... on 19 December 2026" | The date of the only figure in the paragraph (the phone number) | As in C4, read today | Same. All six footnotes date the 855 number correctly. |
| L1 | Source links: elderwerks.org/about/default.aspx, /default.aspx, /list.aspx, /contact.aspx | The paragraph's sources, listed on each of the six pages | All four HTTP 200 on 19 Dec 2026. Each supports the claims it is cited for: about (C1, C3, C5, Q2), home (C1, C3, Q1), list (C7), contact (C2, C4). | Same. These links are new and none is on main. The new paragraph adds no internal link, so no internal link needs checking against main. |
| A1 | Advice a family acts on: call 855-462-0100 for free help choosing senior housing or home help | A family of a parent in Evanston, Skokie, Morton Grove, Wilmette, Glenview or Lincolnwood | The source does not limit the service by payer, setting or place, and states no service area. Its site calls itself an "Illinois Senior Directory" and "Assisted Living Illinois". | Same. The guide adds no limit the source lacks and leaves none out. The cost to the family ("free") and the funding by network communities are both stated. |

The paragraph is the same on all six pages and each page's results are identical to the table, so the table applies to each page.

## Required corrections

None.

## Recommended additions (Improve; not a defect, no bar to publish-ready)

1. Before calling a referral service, a family will want to know whether its details are passed on. Contact page, "Contact Elderwerks": "We do not share your information with other organizations without prior permission from you, and we do not plant cookies on your computer." Scope: anyone who contacts Elderwerks. A possible sentence, cited to contact.aspx: "Its contact page says it does not share your information with other organizations without your prior permission."
2. On default.aspx, under "Step 2 - Take the tour", the source sentence before the quotation is "Tour with your advisor or your family." Scope: every family using the service. The onsite advisor is offered as one way to tour. A possible wording: "its site says you can tour with your advisor or your family, and that the advisor 'will meet you onsite to tour the community with you'."

Quotations checked: 12. Claims scope-checked: 66. Scope defects: 0. Corrections required: 0.
(Counted per page: 2 quotations and 11 claims or links (C1-C9, L1, A1) on each of the six pages.)

Reader: independent agent, fresh clone /tmp/reader-elderwerks, 19 Dec 2026
Verdict: publish-ready
Reader: agent in cse_014eaiSax3Gp3Wa9aTQuo76Z
