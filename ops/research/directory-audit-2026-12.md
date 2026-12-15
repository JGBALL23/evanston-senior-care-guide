# Directory audit of live contacts, December 2026 (ACQ-1132)

One-time audit (owner, 15 Dec 2026: "Apply it to relevant existing guides without creating unnecessary recurring work."). Not a sweep.

**Scope and method.** Every phone number printed on main's built guides and printables (`_dist/guides/*/index.html`, `_dist/index.html`, `_dist/downloads/*.pdf`; 67 distinct numbers, read 15 Dec 2026) was classified from its sentence and cited source. A number is "directory-taken" when the guide gives it from a page of a body other than the one that runs the service (a State list, another agency's booklet or page, a county flyer). Each directory-taken number was checked on the running organisation's own page that day (sub-agents for the first reads; every page used for a fix re-read by the worker). Addresses and emails that sit beside those numbers were checked with them. The other numbers come from the running body's own page (federal and state hotlines on their own agency's site, City of Evanston offices on cityofevanston.org, Legal Aid Chicago, Habitat Health, the Probate Division, SWALCO, the AG's hotlines, VA Lovell, ILHousingSearch) and need no change under this rule.

The North Shore Senior Center entries (847-864-3721, 847-784-6000) are handled separately in review PR #343 (ACQ-1126 to ACQ-1134). Printables print only numbers that their guide prints.

## Directory-taken contacts and verdicts (read 15 Dec 2026)

| # | Number on the site | Guide | Taken from | Running organisation's own page | Verdict |
|---|---|---|---|---|---|
| 1 | 1-800-226-0768, TTY 1-866-214-8325 (HFS) | assisted-living-money-runs-out-illinois | Department on Aging booklet | hfs.illinois.gov/medicalclients/medicaidguide/contacts.html: "Phone (toll-free):1-800-226-0768 TTY: 1-877-204-1012" | **Differs (TTY).** Fixed: HFS's own page, TTY 1-877-204-1012 |
| 2 | 217-782-0545 / 844-528-8444 (HFS Bureau of Long-Term Care) | assisted-living-money-runs-out-illinois | HFS fact sheet | hfs.illinois.gov/medicalclients/hcbs/slf.html | Agrees |
| 3 | 1-877-805-5312, TTY 1-877-204-1012 (HFS Health Benefits Hotline) | illinois-fide-snp-explained | HFS page (own) | HFS federal-changes FAQ | Agrees (HFS's own pages give different numbers under this name; no change) |
| 4 | IDHS Customer Help Line 1-800-843-6154, TTY 1-877-734-7429 | illinois-fide-snp-explained | HFS page | IDHS Contact page (dhs.illinois.gov item 29757): "Customer Help Line: 1-800-843-6154 · 1-866-324-5553 TTY" | **Differs (TTY: 1-877-734-7429 is the hearings TTY).** Fixed: IDHS's own page |
| 5 | "DHS Help Line" 1-800-842-1461 | younger-onset-dementia-care-illinois | HFS AABD page | IDHS Contact page: 1-800-843-6154, TTY 1-866-324-5553; 842-1461 on no IDHS page | **Differs.** Fixed: IDHS's own page |
| 6 | 1-800-435-0774, TTY 1-877-734-7429 (IDHS hearings) | illinois-medicaid-estate-recovery; illinois-medicare-savings-program | HFS/IDHS forms and pages | dhs.state.il.us item 32119 | Agrees |
| 7 | 708-383-0258 and 1-800-699-9043 (AgeOptions) | illinois-family-caregiver-support-program, illinois-who-to-call, noticed-changes-in-parent-holiday-visit, parent-living-alone-lonely-illinois | State lists (crc2, AAA list) | ageoptions.org: both numbers present on the home page (web fetch refused; presence only) | Agrees (weak read; no change) |
| 8 | 312-744-4016 (Chicago DFSS) | illinois-who-to-call; noticed-changes | State crc2 list | chicago.gov refused fetches (403); search extracts of DFSS's own pages give 312-744-4016 | Unreadable; leave |
| 9 | 312-746-5682 (Chicago DFSS as Area Agency on Aging) | noticed-changes-in-parent-holiday-visit | State AAA list | chicago.gov refused fetches; number not found in DFSS extracts | Unverified; leave (the guide already gives 312-744-4016 beside it). Recheck when chicago.gov is readable |
| 10 | 1-847-448-8696 (Evanston LTC Ombudsman) | assisted-living-come-and-go-illinois | Department on Aging brochure | cityofevanston.org ombudsman unit page: "847-448-8696" | Agrees |
| 11 | 1-888-401-8200 (Regional ombudsman, rest of Area 13) | assisted-living-come-and-go-illinois | Department on Aging brochure | Program runs at Legal Aid Chicago; its site has no ombudsman page. State public contact list gives "(888) 401-8200" | No own page; leave |
| 12 | 312-744-3060 (Chicago Goose Island household chemicals) | parent-belongings-moving-assisted-living-evanston | Illinois EPA list | chicago.gov refused fetches; county flyers give the same | Unreadable; leave |
| 13 | 800-537-2632 (Equip for Equality) | illinois-nursing-home-resident-rights | Department on Aging brochure | equipforequality.org nursing-homes resource page | Agrees |
| 14 | 217-522-7985 (IATP) | parent-keeps-falling-at-home-illinois | Department on Aging page | iltech.org/contact: "Voice: (217) 522-7985" | Agrees |
| 15 | 217-524-2396 (IDPH hearing instruments) | parent-hearing-loss-hearing-aids-illinois | Hearing commission page | dph.illinois.gov/contact-us: "Hearing Instrument Program 217-524-2396" | Agrees |
| 16 | 1-866-445-5364 (Dept of Insurance consumer hotline) | parent-hearing-loss-hearing-aids-illinois | Hearing commission page | idoi.illinois.gov contact page | Agrees |
| 17 | 877-725-0569 (Transdev NETSPAP) | illinois-supportive-living-program | HFS page | transdevhealthsolutions.com/netspap: "Patients: 877-725-0569" | Agrees |
| 18 | 1-888-286-2447 (DentaQuest) | parent-dental-dentures-medicare-medicaid-illinois | HFS page | dentaquest.com Illinois HFS members page: "Member Services: 888-286-2447" | Agrees |

## Result

Three differences, all State-agency lines given from another agency's page, fixed in one review pull request against main from claude/directory-audit-20261215 (items 1, 4, 5; sources: HFS's own contacts page and IDHS's own Contact page, both on illinois.gov hosts already in PRIMARY_HOSTS, so no test changed). Three Chicago entries (8, 9, 12) could not be read on chicago.gov from this environment and stay as the directory gives them; the guide already pairs item 9 with item 8. One regional ombudsman line (11) has no page of its own and stays.

Lesson: an agency's TTY numbers differ by line (IDHS Help Line 1-866-324-5553; IDHS hearings 1-877-734-7429; HFS 1-877-204-1012). Take a TTY only from the page of the line it belongs to.
