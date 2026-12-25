# Never-asked organisations named on live pages: recheck (25 Dec 2026)

ESCG worker, session cse_014eaiSbypiARwefiSZhGc1h. `python3 ops/research/named_orgs.py /tmp/site/_dist /tmp/loop` on main as of 25 Dec 2026 19:0xZ: 155 pages, 100 outside domains, 64 written to, 4 prepared, 32 never asked. Of the 32, the local ones not already settled in ops/proposals/verify-never-asked-2026-12-24.md:

| Domain | Our line | Route on its own pages, read 25 Dec 2026 | Result |
|---|---|---|---|
| parkridge.us (City of Park Ridge Police, Social Services) | /guides/park-ridge-who-to-call/: social worker 847-384-2137, "Consultation and assistance is available to all residents at no cost." (holds on the page today) | No mailto on the page; the City's online forms are permits, banners and a community-calendar entry; the page gives a telephone number and one named staff member | No item: no role route (telephone is not an operator route) |
| villageofwinnetka.org, lincolnwoodil.org | town pages | the villages are already in threads under their mail domains (growth.json and state.json: Winnetka and Lincolnwood items) | Not in the pool |
| chicago.gov (DFSS), evanstonlibrary.bibliocommons.com | Rogers Park and Evanston pages | City-wide department; the library mails from its own domain, already written to | Not in the pool |

The rest of the 32 are federal or state sources (medicare.gov, ilga.gov, cms.gov, irs.gov, medicaid.gov, dol.gov, opm.gov, oig.hhs.gov, consumerfinance.gov, acl.gov), cost surveys, a court clerk and our own disclosure link: not organisations that keep a page for local families.

Town pages screened the same session (ledger TOWN-PAGES): Highwood (cityofhighwood.com reads, but has no senior page; fire and EMS by the Highland Park Fire Department; wholly in Moraine Township, already on the live Highland Park page) and Edgewater (covered by rogers-park-west-ridge and the city-wide DFSS) would be near-duplicates; Golf (villageofgolf.org 403) is walled.

Conclusion: the verify-our-line supply from live pages is used up until a newly merged page names a local service (re-run named_orgs.py after each package).
