# Local-need pages: screening of ACQ-1776's candidates (25 Dec 2026)

ESCG worker, session cse_014eaiSdindUWXQ3LzjxsLSA. Test for each page: worth publishing for families
if no email were ever sent; at least five organisations never written to, each with a line that
can be read on its own page; public bodies, nonprofits, congregations' public programmes and
hospital systems only; no senior living community. "Never written" = domain and its first-16-hex
sha256 absent from ops/growth.json and ops/state.json (25 Dec).

| # | Candidate | Live page already covering it | Never-written orgs with a checkable line | Result |
|---|---|---|---|---|
| 1 | Borrowing a wheelchair, walker or bed near Evanston | none as one page; Skokie, Morton Grove, Glenview, Highland Park and Lake Forest who-to-call pages already quote their lending closets | 0 of 8 found (Skokie, Morton Grove, Niles Senior Center, Glenview, North Shore Senior Center, St. Gertrude Parish, Les Turner ALS Foundation, Illinois Assistive Technology Program: all written to before). City of Evanston pages read show no equipment loan; Niles, New Trier townships unreadable from here | DROP on the supply ground (family value stands; reopen if a page for families alone is wanted) |
| 2 | Home-delivered meals and group dining, local | illinois-home-delivered-meals; evanston-who-to-call and the town pages name the local providers | not screened further: the page would duplicate live text | DROP: improve the live pages instead |
| 3 | Memory evaluation near Evanston | dementia-evaluation-parent-illinois, medicare-guide-model-dementia-care | not screened | DROP: covered |
| 4 | Senior centres near Evanston | every who-to-call town page (Evanston, Skokie, Wilmette, Glenview, Niles, ...) | not screened | DROP: covered |
| 5 | Memory cafes, dementia-friendly programmes | caregiver-support-groups-evanston, evanston-respite-care | of 12 candidate domains, 6 already written (alz.org, the area's libraries) | DROP: covered, pool thin |
| 6 | Free and low-cost legal help for an older adult in Cook County | none: legal aid is a paragraph on the Medicaid and town pages | 6: CARPLS, Chicago Volunteer Legal Services, Chicago Bar Association Lawyer Referral Service, Illinois Legal Aid Online, Illinois Guardianship and Advocacy Commission, Illinois Attorney General (Legal Aid Chicago and CDEL also on the page, written before) | BUILD: branch claude/legal-help-older-parent-cook-county, commit 60d06f0 |
| 7 | Who helps with a long-term care Medicaid application in Cook County | illinois-medicaid-long-term-care has a "free and low-cost help" paragraph (Legal Aid Chicago, ISBA) | 1 (Catholic Charities' care coordination: benefits assistance, Medicaid not named). Own pages read 25 Dec: CJE SeniorLife benefits specialists (free, 60+, apply for Medicaid among others) and North Shore Senior Center benefits counseling, both written to before; HFS applying page; JCFS and Metropolitan Family Services offer no such service here; AgeOptions, Heartland Alliance, the DHS office finder unreadable; ABE shows 'System Offline' | DROP on supply; RECOMMENDED: improve the live Medicaid long-term care guide's help paragraph with CJE's free benefits assistance (its own page) |
| 8 | Towns dropped on search grounds (Highwood, Golf, Edgewater) | n/a | Highwood: Moraine Township (written before), Highwood Library home delivery and City of Highwood (no senior service found; 2 never written); Golf: the Village refers residents to Niles Township (1 never written), Glenview Park District senior centre (written); Edgewater: Chicago DFSS satellite senior centre and 311 well-being checks (chicago.gov, written) | DROP all three on supply (fewer than five never-written organisations with a checkable line); reasons unchanged on search grounds |

Sources: the organisations' own pages read 25 Dec 2026 by curl or web fetch (list in the build commit
for #6); directories (Elderwerks, loanclosets.org) used as leads only.
