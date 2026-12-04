# F640: broken-link reclamation on local public senior pages

ESCG worker, 4 Dec 2026. Bottleneck (S11, addendum CLIENT ACQUISITION FIRST): reach and links from local sites; 5 search clicks in 28 days.

## Source

Read 4 Dec 2026 with curl (browser agent). Every outside link on each page was requested and its status recorded:
- City of Evanston, Levy Senior Center "Senior Resources" (38 outside links), "Senior Services" index (25) and "Dementia Friendly Evanston Resources" (83).
- Village of Northbrook "Senior Housing Resources" (now redirects to a business-directory listing, 3 links) and "Disability Resources" (21).
- Village of Morton Grove "Family and Senior Services" (7).
- Evanston Public Library community organizations directory, senior and home-care categories, and Village of Glenview senior services and community services pages: all answer 404 today (the pages themselves are gone, as search results still list them).
- Two web searches to find the village pages (Skokie, Wilmette, Winnetka: no official senior resource page with outside links found).

## The idea

Link reclamation: when a public resource page links to something that no longer exists, the webmaster is helped by being told, and a page that answers the same need can be offered as the replacement. It only works when the replacement truly covers what the dead link pointed to.

## Us today

No links from local public sites are recorded (growth.json; ops/research/outside-links-2026-12-03.md covers only our own outbound links).

## What the check found

- Dead (404): an Evanston Public Library article about its memory cafe, linked from the City's Senior Resources page. The fitting replacement is the library's own current memory cafe page, not a guide page.
- Dead (404): a Glenkirk "mission and leadership" page, linked from Northbrook's Disability Resources page. The replacement is Glenkirk's own site.
- Everything else answered 200, or 403/429 to an automated request (Alzheimer's Foundation of America, Illinois Cognitive Resources Network, Mayo Clinic, RTA, NSSRA, TrueNorth): those are bot blocks, not dead pages.
- Three directory pages that search engines still list (EPL community directory categories, Glenview senior services) are themselves gone.

## The gap

None of the dead links is one that a guide page honestly replaces: each pointed to a specific organization's own page. Offering ours in its place would be self-promotion dressed as a favour.

## One test

None. A correction notice (without our link) would help the City and Northbrook, but it brings no family to the guide and it is contact, which is the operator's act only if Joseph wants goodwill notes; not proposed.

## Needs Joseph

Nothing.

## Not applied, and why

- No proposals prepared: no true replacement case (rule: a replacement must cover what the dead link pointed to).
- Re-check: only if a local public page is found that links to a dead page about a topic one of our guides covers (care levels, paying for care, Medicaid, who to call).

## Verdict: drop
Seven local public pages and about 170 outside links checked; 2 dead, neither replaceable by a guide.
