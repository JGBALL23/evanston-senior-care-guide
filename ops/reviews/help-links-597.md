# Reader review: help-links (commit de7ece1, branch claude/help-links-20261229)

Reviewed 29 December 2026 by an independent reader. Clone: /tmp/reader-help-links at de7ece13. main: baabf6b1 (#596).
Pages: senior-living-adviser-who-pays-illinois; the 20 guides of the Costs category (one shared "next step" line); /assisted-living-evanston/; /for-organizations/.
Checker: `python3 /tmp/loop/ops/quotecheck.py --site /tmp/reader-help-links --slug senior-living-adviser-who-pays-illinois` -> 16 quotations, 15 FOUND, 1 NEAR MATCH, 0 NOT FOUND, 4 cited pages, 0 unreadable. All output read.

NEAR MATCH (#6, "anti-kickback"): I fetched AO-14-01.pdf myself. `pdftotext -layout` lines 207-208 read "inherently problematic under the anti-" / "kickback statute". The hyphen falls at a PDF line end, so rule (a)'s exception applies and the quotation counts as FOUND. No correction needed. This sentence was not changed by de7ece1.

The sources for the changed sentences are this site's own pages on main: /help/ (_dist/help/index.html, help.js, netlify/functions/find-help.mjs) and /senior-living-prices/ (_dist/senior-living-prices/index.html). The commit adds no quotation, figure or date.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading) | Result |
|---|---|---|---|---|
| Q1 | "receives a fee for every new resident ... through the Placement Agency" | one arrangement OIG reviewed in 2014 | AO-14-01 sec. B, Placement at the Participating Communities | same |
| Q2 | "is calculated based on a percentage ... (or initial two months)." | same arrangement | AO-14-01 sec. B | same |
| Q3 | "an independent placement agency for senior housing ..." | the agency in AO 14-01 | AO-14-01 sec. B | same |
| Q4 | "promote their available housing" | two of the provider's communities | AO-14-01 sec. B | same |
| Q5 | "place new residents with them." | same | AO-14-01 sec. B | same |
| Q6 | "Percentage compensation arrangements are inherently problematic under the anti-kickback statute ..." | OIG's analysis of this case | AO-14-01 Analysis (PDF lines 207-208, line-end hyphen) | same; FOUND under the line-end exception |
| Q7 | "The fee calculation does not include any charges billed to Federal health care programs" | this arrangement | AO-14-01 sec. B | same |
| Q8 | "known to rely, in whole or in part, on Medicaid, Medicare, or other state or Federal funding sources" | this arrangement's contracts | AO-14-01 sec. B | same |
| Q9 | "is issued only to" | the requestor | AO-14-01 IV. Limitations | same |
| Q10 | "has no application to, and cannot be relied upon by, any other individual or entity." | anyone else | AO-14-01 IV. Limitations | same |
| Q11 | HelpLine staff "can help you locate services ..." | Illinois Department on Aging HelpLine, 1-800-252-8966, Mon-Fri 8:30-5:00 | ilaging HelpLine, "How Can We Help" | same |
| Q12 | "individuals aged 60 and older and their caregivers" | who the HelpLine links | ilaging HelpLine, "Information" | same |
| Q13 | "The Services Provided are Free of Charge" | Illinois LTC Ombudsman Program | ilaging LTC Ombudsman, heading of the same name | same |
| Q14 | "Individuals and families who are considering long-term care facility placement ..." | those served | same heading | same |
| Q15 | "To seek information about long-term care facilities" | City of Evanston Ombudsman | cityofevanston.org Ombudsman, "About" | same |
| Q16 | "you will be referred to the Ombudsman office in the correct jurisdiction." | a nursing home outside Evanston | cityofevanston.org: "a nursing home that is NOT located in Evanston" | same |
| C1 | Adviser guide, new paragraph: "On the request for help you say which towns, what kind of care and what monthly range, and see every licensed place that fits ..." | anyone choosing senior living through a helper, with no limit on town, kind of care or payer. The guide's own question 4 raises Medicaid | /help/: only 17 towns near Evanston; kind of care is assisted living, memory care or not sure. Fine print: "On the list: every place in the towns you chose that the State licenses for assisted living or shared housing, or for sheltered care only. Not on it: nursing homes, supportive living (Medicaid's program) and independent living without care." | SCOPE DEFECT (correction 1) |
| C2 | Adviser guide: "It is free, asks for no name and no phone number, and your request is passed to no community." | the request | /help/ lead: "Free. No name and no phone number. No calls. Your request is passed to no community." | same (see recommended addition B) |
| C3 | Adviser guide: the request is listed under "Help that no community pays for" | this site | /sourcing/#disclosure: "The guide currently receives no referral fees or commissions, and no community pays to be listed." | same (see recommended addition A) |
| C4 | /for-organizations/: "For a family that is choosing a senior living community, use .../help/: they say which towns ... and see every licensed place that fits ..." | any family choosing any senior living community, including a nursing home or Medicaid supportive living | /help/: assisted living or memory care in 17 towns; nursing homes and supportive living are not on it (same fine print as C1) | SCOPE DEFECT (correction 2) |
| C5 | /for-organizations/: "Free, no name, no calls." | the request | /help/ lead | same |
| C6 | /assisted-living-evanston/: "To see every licensed place that fits your towns, kind of care and monthly range, with what the State's record shows and the starting price each one prints: see the places that fit." | readers of the assisted living page (assisted living in Evanston) | /help/: assisted living and memory care, places licensed for assisted living, shared housing or sheltered care | same |
| C7 | /assisted-living-evanston/: "Free, no name, no calls." | the request | /help/ lead | same |
| C8 | /assisted-living-evanston/ #cost: "what senior living costs near Evanston shows the starting price each place prints on its own site, with the day it was read. A starting price is not the total cost." | assisted living readers | /senior-living-prices/ lead: "The starting price each place prints on its own site, with the day it was read ... A starting price is not the total cost." Read December 28, 2026 | same |
| C9 | All 20 Costs guides, next-step line: "Pricing a place near Evanston? See the starting price each place prints, with the day it was read" -> /senior-living-prices/ | any "place". That includes the reader of nursing-home-charges-notice-refund-after-death (a nursing home), reverse-mortgage-parent-assisted-living-nursing-home and senior-care-cost-calculator (nursing home, home care) | /senior-living-prices/, "Which places are on this page": "Not on it: nursing homes, supportive living (Medicaid's program) and independent living without care." It covers assisted living, memory care, and independent living only where offered alongside licensed care | SCOPE DEFECT (correction 3) |
| L1 | Links /help/ and /senior-living-prices/ | - | Both exist on main at baabf6b1 (help/index.html, _dist/help/index.html, senior-living-prices/index.html, _dist/senior-living-prices/index.html). The find_line change keeps HUB_HREF+anchor for every other category | same |

## Required corrections

1. senior-living-adviser-who-pays-illinois (build-guides.py, "This guide's request for help" paragraph). Scope: no limit on town, kind of care or payer.
   Source (/help/, "What this list cannot tell you"): "On the list: every place in the towns you chose that the State licenses for assisted living or shared housing, or for sheltered care only. Not on it: nursing homes, supportive living (Medicaid's program) and independent living without care." The towns list is 17 towns near Evanston, and the kinds of care are "Assisted living", "Memory care" and "Not sure yet".
   Corrected sentence: "On <a href="/help/">the request for help</a> you say which towns near Evanston, whether assisted living or memory care, and what monthly range, and see every place there that the State licenses for assisted living, shared housing or sheltered care, with what the State&rsquo;s record shows and the starting price each one prints; nursing homes and supportive living (Medicaid&rsquo;s program) are not on it."

2. /for-organizations/ (build_for_orgs in build-guides.py; _dist/for-organizations/index.html). Scope: "a family that is choosing a senior living community".
   Source: same /help/ sentences as correction 1.
   Corrected sentence: "For a family that is choosing assisted living or memory care in Evanston or a nearby North Shore town, use https://evanstonseniorcareguide.com/help/: they say which towns, what kind of care and what monthly range, and see every place there that the State licenses for assisted living, shared housing or sheltered care, with what the State&rsquo;s record shows and the starting price each one prints. Nursing homes and supportive living (Medicaid&rsquo;s program) are not on it. Free, no name, no calls."

3. The Costs next-step line (FIND_BY_CATEGORY["Costs"] in build-guides.py; all 20 Costs guides). Scope: "a place", which on the nursing home, reverse mortgage and cost calculator guides includes a nursing home.
   Source (/senior-living-prices/, "Which places are on this page"): "Not on it: nursing homes, supportive living (Medicaid's program) and independent living without care."
   Corrected line: "Pricing assisted living or memory care near Evanston? <a href="/senior-living-prices/">See the starting price each place prints, with the day it was read</a>." A second line or another Costs lead for nursing homes would also do, for example the earlier link to /senior-living-evanston/#nursing-homes.

## Recommended additions (Improve; verify in a later session)

A. Adviser guide, request paragraph. This guide tells families to "ask any helper how they are paid" and asks "will you tell us about places that do not pay you?", so the family it addresses should get the request page's own disclosure in the same paragraph. Source: /help/ "Disclosure: the author of this guide works at Westminster Place." and /sourcing/#disclosure "This site can pass on a tour request for one community, Westminster Place." Scope: this site and its author.

B. Adviser guide (and, if wanted, /for-organizations/ and /assisted-living-evanston/). The guide's advice is about which details to give a helper, and the request does ask for an email address. Source: /help/ field "Your email address", and "What you enter is used to answer you and for nothing else. It is passed to no community. The site deletes it after 30 days." Scope: every request. Suggested: "...asks for no name and no phone number, only an email address the site deletes after 30 days, and your request is passed to no community."

C. "the starting price each one prints" (C1, C4, C6, C8, C9). Many places print none. Source: /senior-living-prices/ "Assisted living 8 of 19 places print a starting price" and "8 of the other 25 places print no amount at all". In the /help/ example, 3 of 4 Evanston places show "Starting price it prints: none". Suggested: "the starting price each one prints, where it prints one".

D. The request can be closed. help.js hides the form and shows "Requests are paused right now. Nothing you enter here would be answered, so the form is closed. The records stay open: the places in Evanston and the State's own list." whenever /api/find-help returns open:false (find-help.mjs opens only when FIND_HELP_ENABLED is "true" and every place's record reads twice). The new sentences promise the result without condition. Publishing note: on 29 Dec 2026, https://evanstonseniorcareguide.com/help/, /senior-living-prices/ and /api/find-help return 404 on the live site, though all exist on main. This commit's links must not go live before #596 is deployed, and someone should confirm the form is open once it is.

Quotations checked: 16. Claims scope-checked: 25. Scope defects: 3. Corrections required: 3.
Verdict: publish-ready after corrections. Three scope defects are open: the request's description on the adviser guide and on /for-organizations/, and the Costs next-step line, leave out that nursing homes and supportive living are not on the linked pages.

Reader: agent in cse_014eaiSeCG8E1RHNZucTyWCH

## Reader check 2026-12-29

Commit d31268e on claude/help-links-20261229, read in a new clone at /tmp/reader2-help-links. main: baabf6b1 (#596). Checker rerun: `python3 /tmp/loop/ops/quotecheck.py --site /tmp/reader2-help-links --slug senior-living-adviser-who-pays-illinois` -> 16 quotations, 15 FOUND, 1 NEAR MATCH (#6, "anti-kickback"; the PDF breaks "anti-" / "kickback" at a line end, so rule (a)'s exception applies, as the first review found), 0 NOT FOUND, 4 cited pages, 0 unreadable. d31268e changes no quotation. Sources for the changed sentences are main's _dist/help/index.html, help.js and _dist/senior-living-prices/index.html. Live on 29 Dec 2026: /help/, /senior-living-prices/ and the adviser guide return 200, and /api/find-help returns {"open":true}, so note D's 404s and closed form no longer hold.

- Adviser guide (correction 1): "On the request for help you say which towns near Evanston, whether assisted living or memory care, and what monthly range, and see every place there that the State licenses for assisted living, shared housing or sheltered care, with what the State's record shows and the starting price each one prints, where it prints one; nursing homes and supportive living (Medicaid's program) are not on it." Source, /help/ "What this list cannot tell you" and "Which places are on the list": "On the list: every place in the towns you chose that the State licenses for assisted living or shared housing, or for sheltered care only. Not on it: nursing homes, supportive living (Medicaid's program) and independent living without care." The town list is 17 towns near Evanston. The kinds of care are "Assisted living", "Memory care" and "Not sure yet". Same scope.
- Adviser guide (addition B): "It is free, asks for no name and no phone number, only an email address the site deletes after 30 days, and your request is passed to no community." Source, /help/ lead: "Free. No name and no phone number. No calls. Your request is passed to no community." Field "Your email address" (help.js rejects a request without a full address). Under the form: "What you enter is used to answer you and for nothing else. It is passed to no community. The site deletes it after 30 days." Same scope.
- /for-organizations/ (correction 2): "For a family that is choosing assisted living or memory care in Evanston or a nearby North Shore town, use .../help/: they say which towns, what kind of care and what monthly range, and see every place there that the State licenses for assisted living, shared housing or sheltered care, with what the State's record shows and the starting price each one prints, where it prints one. Nursing homes and supportive living (Medicaid's program) are not on it. Free, no name, no calls." Source: the same /help/ sentences, plus the page's own tagline "Evanston and the North Shore" and its 17 towns. Same scope.
- /assisted-living-evanston/ (addition C): "To see every licensed place that fits your towns, kind of care and monthly range, with what the State's record shows and the starting price each one prints, where it prints one: see the places that fit." Source, /senior-living-prices/ "Starting prices in short": "Assisted living 8 of 19 places print a starting price" and "8 of the other 25 places print no amount at all". Same scope. The page is about assisted living, which matches /help/.
- /assisted-living-evanston/ #cost (addition C): "what senior living costs near Evanston shows the starting price each place prints on its own site, where it prints one, with the day it was read. A starting price is not the total cost." Source: /senior-living-prices/ "Starting prices as its own site prints them, read December 28, 2026", and "Assisted living: no price printed" on many entries. Same scope.
- All 20 Costs guides (correction 3): "Pricing assisted living or memory care near Evanston? See the starting price each place prints, with the day it was read" -> /senior-living-prices/. Source, /senior-living-prices/ "Which places are on this page": "Not on it: nursing homes, supportive living (Medicaid's program) and independent living without care". The page prints assisted living and memory care ranges ("Memory care 9 of 19 print one"). Same scope. The line is in all 20 Costs guides, and the old "Pricing a place" wording appears nowhere in _dist or build-guides.py.
- Links against main: /help/ and /senior-living-prices/ exist on main (source and _dist). The root and _dist copies of /assisted-living-evanston/ match.
- Still open, recommended only (not a bar): addition A. The adviser guide's request paragraph still does not say that the author works at Westminster Place. /help/: "Disclosure: the author of this guide works at Westminster Place." The guide links only the footer "Disclosure" (/sourcing/#disclosure).

Quotations checked: 16. Claims scope-checked: 6 changed sentences. Scope defects: 0. Corrections required: 0.
Corrections verified

Reader: agent in cse_014eaiSeCG8E1RHNZucTyWCH
