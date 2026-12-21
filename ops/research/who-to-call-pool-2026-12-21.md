# Who-to-call pool count, 21 Dec 2026 (play EMAIL-VERIFY-LINE)

Session cse_014eaiSbVQupSyD6sctZbqvw. Next step asked by the ledger (21 Dec 21:59Z): from the nine live who-to-call pages, count the named services never written to.

## Method (FACT)
- Pages: main's built `_dist/guides/*-who-to-call/index.html` (clone of main read 21 Dec 22:30Z): Evanston, Glenview, Illinois (statewide), Lincolnwood, Morton Grove, Northbrook, Rogers Park/West Ridge, Skokie, Wilmette.
- Every outbound link's domain was hashed (first 16 hex of sha256) and checked against every `*sha256*` field and the plain text of ops/state.json and ops/growth.json. Script: ops/research/who_to_call_pool.py.
- The bold service names of each page were listed to see whether a service is named without a link.

## Result (FACT)
- 22 distinct outside domains; 2 are font hosts. Of the 20 organisation domains, 19 are already in the record (written to, screened or closed). The 20th is webapps.illinois.gov, a state web application (the IDPH facility lookup), not an office that can be written to.
- Services named without a link are departments of offices already written to (village senior services, townships, the Senior HelpLine, North Shore Senior Center). Writing to them again would be the risk the play names: an organisation asked twice.
- So the pool on live pages is 0, not the 100 to 200 the play's ten_times estimated. That estimate assumed each page names 15 to 25 distinct organisations; in fact each page links 1 to 8, and most are shared between pages (Niles Township on 4, North Shore Senior Center on 8, the state's Department on Aging on 9).

## What this means (HYPOTHESIS)
- The play's pool now grows only with a page naming organisations not yet in the record: a new town page (entry TOWN-PAGES) or a new guide that names a local service. TOWN-PAGES waits on the Search Console reads of 23 and 30 Dec for its own measure (clicks), but its scale_when already counts "a town page brings a listing from an office named on it": a town page is worth its slot for the emails it opens even before it ranks. Whether that is enough to use guide slots before 30 Dec is a recommendation for the owner, not a rule.
- Candidate towns not yet covered (from ops/research/town-coverage-2026-12-13.md): Niles, Park Ridge, Des Plaines, Winnetka/Kenilworth, Glencoe, Highland Park, Deerfield, Edgewater. Their offices' domains are not checked here.
