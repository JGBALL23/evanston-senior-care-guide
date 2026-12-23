# Reader review: commit 8acf2f0 (Elderwerks listing, six who-to-call pages), 23 December 2026

Branch claude/elderwerks-listing-recut-20261223, commit 8acf2f0, cloned to /tmp/reader-who-to-call. Pages: evanston-who-to-call, skokie-who-to-call, morton-grove-who-to-call, wilmette-who-to-call, glenview-who-to-call, lincolnwood-who-to-call.

Scope of this review: the sentences commit 8acf2f0 changed. On every page that is (1) the new section "Help choosing senior housing" (one paragraph, identical on all six pages), (2) the four Elderwerks entries added to the sources list, (3) the figures footnote ("Every figure on this page was read ..."). On the Evanston page also (4) the short answer's last sentence and (5) the print box note.

Checker: `python3 /tmp/loop/ops/quotecheck.py --site /tmp/reader-who-to-call --slug <slug>` run for all six; whole output read. Both Elderwerks quotations FOUND on all six pages; 0 NEAR MATCH; 0 unreadable cited pages on any page. I also fetched the four Elderwerks pages myself on 23 December 2026 (all HTTP 200): https://www.elderwerks.org/about/default.aspx, https://www.elderwerks.org/default.aspx, https://www.elderwerks.org/list.aspx, https://www.elderwerks.org/contact.aspx.

Outside this review's scope (not sentences of 8acf2f0, unchanged by it, byte-identical to main): the checker reports NOT FOUND for older quotations: Skokie 8 (Niles Township: "Serving Skokie, Lincolnwood, Golf", General Assistance, $700 emergency assistance, 5-day eviction notice, once in 12 months, food pantry x2, senior legal help), Lincolnwood 4 (Niles Township food pantry x2, "a new, free, weekly program", senior legal help), Morton Grove 3 ("Morton Grove (East of Harlem Ave)", Niles Township food pantry, senior legal help), Glenview 1 ("Glenview (South of Central Ave)"). These need their own rereview of those pages' Niles Township and Maine Township passages; they are not counted below and do not bear on this commit's verdict.

## Table

Paragraph under review (all six pages): "Elderwerks Educational Services, a not-for-profit in Palatine, gives older adults and their families free guidance on senior housing, care and benefits: 855-462-0100. Its advisors use a parent's care needs, budget and preferred location to suggest senior living communities or help at home, and its site says an advisor "will meet you onsite to tour the community with you". It says its help is free to families "because we are funded by Grants, donations, fundraising, and the communities in our network"; communities join that network to be added to its senior housing referral database. Read on its own site on 22 December 2026."

| # | Guide's claim | Guide's scope | Source's scope, with heading | Result |
|---|---|---|---|---|
| Q1 | "will meet you onsite to tour the community with you" (FOUND, 6 pages) | Attributed to "its site"; an advisor, a family touring a community | default.aspx, "Step 2 - Take the tour": "Tour with your advisor or your family. The advisor will meet you onsite to tour the community with you and to make sure all the things important to you are seen and made note of." Families using Elderwerks; no payer, place or year limit | Same. Characters exact. (Source also offers touring with family alone; see Recommended additions) |
| Q2 | "because we are funded by Grants, donations, fundraising, and the communities in our network" (FOUND, 6 pages) | Why the help is free to families | about/default.aspx, "About Us": "We can provide these services to you for free, because we are funded by Grants, donations, fundraising, and the communities in our network." "You" = older adults, caregivers, families | Same. Characters exact, capital "G" kept |
| C1 | Not-for-profit | Organisation | default.aspx: "Elderwerks Educational Services is a not-for-profit 501(c)3 organization"; About Us: "complimentary, not-for-profit organization" | Same |
| C2 | In Palatine | Organisation | contact.aspx, "Address": "251 E. Northwest Hwy. Palatine, IL 60067" | Same |
| C3 | Gives older adults and families free guidance on senior housing, care and benefits | Older adults and families; free | About Us: "offering older adults, seniors, caregivers, and families information, referrals, and guidance for all types of senior housing , care, benefits, and services"; default.aspx "Why Choose Elderwerks?": "100% Free to Families" | Same. No payer, setting or income limit in the source; the guide adds none |
| C4 | 855-462-0100 (tel:+18554620100) | Phone for families | contact.aspx "Phone 855-462-0100"; every page footer: "call an Elderwerks Advisor today at 855-462-0100" | Same; tel link digits match |
| C5 | Advisors use a parent's care needs, budget and preferred location to suggest senior living communities or help at home | Families of a parent | About Us: "Using the information you provide; medical conditions, amenities sought, budget, location requirements, etc. Elderwerks Senior Advisor will be help you find the services and/or community that best suits your needs"; "find services needed to remain in their home or successfully transition"; Search Tools: "communities and home care providers" | Same (paraphrase, not in quotation marks) |
| C6 | Communities join that network to be added to its senior housing referral database | Communities (providers) | list.aspx, "Promote Your Community" (addressed to providers): "Join the Elderwerks network and we will add your community to our senior housing referral database." | Same. Guide does not say whether communities pay; source does not say either on the cited pages; no claim beyond source |
| C7 | Read on its own site on 22 December 2026 | Date | Re-read 23 Dec 2026: every sentence above still on the pages | Same |
| C8 | Place: listed on six North Shore town pages | Families in Evanston, Skokie, Morton Grove, Wilmette, Glenview, Lincolnwood | Cited pages state no service area (titles say "Assisted Living Illinois", "Illinois Senior Directory"); guide does not claim a service area, and gives Palatine as location | Same: guide claims no more than source |
| C9 | Sources list: four Elderwerks entries, titles "About Us", "Home", "Promote Your Community", "Contact Us" | Links | Pages' own titles/headings match; all four HTTP 200 on 23 Dec 2026 | Same |
| F-Ev | Footnote: figures read 15 Dec 2026, except IDPH complaint hotline hours 19 Dec 2026, and Elderwerks' 22 Dec 2026 | Page figures | Matches the commit's own read date for Elderwerks; earlier dates unchanged from main | Same |
| F-Sk | Footnote: 15 Dec; North Shore Senior Center's 18 Dec; IDPH hours 19 Dec; Elderwerks' 22 Dec | Page figures | As above | Same; list grammar correct ("..., ..., and ...") |
| F-MG | Footnote: 17 Dec; IDPH hours 19 Dec; Elderwerks' 22 Dec | Page figures | As above | Same |
| F-Wi | Footnote: 18 Dec; Elderwerks' 22 Dec | Page figures | As above | Same |
| F-Gl | Footnote: 19 Dec; Elderwerks' 22 Dec | Page figures | As above | Same |
| F-Li | Footnote: 19 Dec; Elderwerks' 22 Dec | Page figures | As above | Same |
| E1 | Evanston short answer: "These numbers and the public offices' numbers below are on a one-page printable sheet." | The paragraph's numbers (City Senior Services, HelpLine, APS, IDPH, ombudsman) and the public offices below | /downloads/evanston-who-to-call.pdf (exists on main and branch, unchanged by the commit): titled "Public offices that handle each situation"; holds 847-866-2919, 1-800-252-8966, 1-866-800-1409, 1-800-252-4343, 847-448-8696 and the other offices; does not hold 855-462-0100 | Same. The sentence no longer claims Elderwerks' number is on the sheet |
| E2 | Evanston print box: "A one-page PDF of the public offices and numbers above, with their sources." | Sheet contents | Same PDF; one page; sources block present | Same. (Observation, not a defect: the sheet also carries two non-government organisations, Progress Center for Independent Living and North Shore Senior Center, under its own heading "Public offices"; the guide's wording follows the sheet's) |
| L | Links in changed sentences against main | tel:+18554620100; /downloads/evanston-who-to-call.pdf | PDF present on origin/main; no other internal links added | Same |

Advice a family would act on (e): call 855-462-0100 for free guidance; cost to the family stated as free, with the funding source (including communities in its network) disclosed in the same sentence. Right for the reader addressed; no deadline involved.

## Required corrections

None.

## Recommended additions (Improve; not defects, no bar to publish-ready)

1. Touring is not only with an advisor. Source, default.aspx, "Step 2 - Take the tour": "Tour with your advisor or your family." Scope: any family using Elderwerks. Suggested: "... and its site says you can tour with your advisor or your family, and that an advisor "will meet you onsite to tour the community with you"."
2. Privacy of what the family tells it. Source, contact.aspx, "Contact Elderwerks": "We do not share your information with other organizations without prior permission from you, and we do not plant cookies on your computer." Scope: people contacting Elderwerks. Relevant because the same paragraph says communities in its network help fund it; a family deciding whether to call would act on this.

Quotations checked: 12 (2 distinct quotations on each of 6 pages). Claims scope-checked: 75 (rows Q1-Q2 and C1-C9 on each of 6 pages, 6 footnotes, E1, E2, L). Scope defects: 0. Corrections required: 0.
Verdict: publish-ready
Reader: agent in cse_014eaiSdkfVJFMBTxKNSWNkd
