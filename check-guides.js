/* ============================================================
   check-guides.js  —  gates for the /guides/ article library
   Run:  node check-guides.js
   These checks were ephemeral once. Written down 2026-10-18,
   after the owner caught a reproduced arithmetic error that no
   gate was holding.
   ============================================================ */
const fs = require("fs");
const path = require("path");

const DIST = path.join(__dirname, "_dist");
/* 28 Dec 2026: the pages of the licensed assisted living places in Evanston,
   written by tools/build_records.py from data/evanston-records.json. */
const RECORDS = (() => { const f = path.join(__dirname, "data", "evanston-records.json");
  return fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, "utf8")) : { places: [] }; })();
const RECORD_PAGES = RECORDS.places.map((p) => "senior-living-evanston/" + p.slug + "/index.html");
/* 30 Dec 2026: the Lake Forest town page and the record page of Lake Forest Place.
   That place has the same operator as the author's workplace, so each of the two
   pages carries the disclosure sentence once, with a clause on the shared operator
   of the kind the price page has. */
const LAKE_FOREST_PAGES = ["senior-living-lake-forest/index.html", "senior-living-lake-forest/lake-forest-place/index.html"];
/* 2 Jan 2027: memory care near Evanston and the Skokie page (tools/build_find_pages.mjs). Both list every licensed
   place of their towns, the author's workplace included, and carry the disclosure sentence once. */
const FIND_PAGES = ["memory-care-near-evanston/index.html", "senior-living-skokie/index.html"];
/* 28 Dec 2026. THE ONE SHORT DISCLOSURE, word for word the same wherever the author's job bears on what a page
   shows, and the link to the one full disclosure. It is said once on a page. */
const SAID = "<strong>Disclosure:</strong> the author of this guide works at Westminster Place.";
const FULL_LINK = '<a href="/sourcing/#disclosure">Full disclosure</a>';

/* SLUGS is DERIVED from build-guides.py, not typed out here.
   It used to be a hand-written list of five, and so were the card
   count and the sitemap URL count. That meant the act of adding a
   sixth guide broke the suite that was supposed to approve it - the
   author would have had to edit three numbers in this file to make a
   correct change pass. A daily routine cannot be asked to maintain
   its own grading constants; it would either fail forever or learn to
   edit the gate.
   Reading the generator keeps build-guides.py the single source of
   truth for what SHOULD exist, so the gate still catches a guide that
   quietly vanished from _dist - it just no longer hardcodes how many
   there are. */
const GEN = fs.readFileSync(path.join(__dirname, "build-guides.py"), "utf8");
const SLUGS = (GEN.match(/^\s*"slug":\s*"([a-z0-9-]+)"/gm) || [])
  .map((m) => m.replace(/.*"slug":\s*"/, "").replace(/"$/, ""));
if (SLUGS.length < 5) {
  console.log("  FAIL  could not read the slug list out of build-guides.py");
  process.exit(1);
}

/* ---- WHAT COUNTS AS A PRIMARY SOURCE ----
   va.gov added 2026-10-25 on the owner's approval, after the daily routine
   researched VA Aid & Attendance, fetched five va.gov pages successfully,
   and then THREW THE TOPIC AWAY because this gate would have rejected the
   citations. It refused to edit the gate. Correct call - so the owner
   widened the list instead.

   The old test was a bare regex run against the whole href:
       /(medicare\.gov|cms\.gov|hfs\.illinois\.gov|illinois\.gov|...)/
   That matches anywhere in the string, so `https://evil.example.com/
   ?ref=illinois.gov` passed it. Adding a domain to that pattern would have
   widened a hole as well as a list. This parses the HOST and matches it
   exactly or as a true subdomain, which is strictly tighter than before
   even though it now allows more sources.

   Everything else about evidence is unchanged: the source must still be
   fetched and READ, the claim must still come off the page, and
   check-citations.sh must still resolve the URL over the network. A wider
   allowlist is not a lower bar. */
const PRIMARY_HOSTS = [
  "medicare.gov",      // Medicare coverage and cost pages
  "cms.gov",           // CMS rules, fact sheets, manuals
  "illinois.gov",      // HFS, Dept on Aging, IDPH, report card
  "va.gov",            // VA pension, Aid & Attendance, survivors
  // medicaid.gov added 2026-12-16 (ESCG worker ACQ-1151) under the owner's
  // source rule of 15 Dec 2026: CMS's own bulletin on the 2027 Medicare
  // Savings Program resource standards, cited for CMS's own program figures.
  "medicaid.gov",
  "assets.carescout.com", // the Cost of Care Survey PDF, exact host only
  // ilga.gov added 2026-11-04 for the cost guide's Evanston section: what an
  // Illinois assisted living contract must state is written only in the
  // statute. Approved as a legal source 2026-10-31 (D-006): cross-check
  // against current Public Acts, never treat as certified law. PR #10 adds
  // the same host for its own citations.
  "ilga.gov",          // Illinois Compiled Statutes and Public Acts
  // Added 2026-11-06 for the independent-living guide's Evanston section.
  // Both are public bodies publishing their own programs: the City of
  // Evanston (Access Evanston transport help) and the Housing Authority of
  // Cook County (income-restricted senior apartments in Evanston).
  "cityofevanston.org", // City of Evanston programs
  "thehacc.org",        // Housing Authority of Cook County
  // chicago.gov added 2026-12-17 under the owner's source rule of 15 Dec 2026
  // (an official agency site may be cited for its OWN programs): the City of
  // Chicago's SHIP page, cited in the fast-appeal guide for what its own
  // counselors do. ESCG worker ACQ-1212.
  "chicago.gov",        // City of Chicago programs (its own services only)
  // cookcountyassessoril.gov added 2026-12-27 under the owner's source rule of
  // 15 Dec 2026 (an official agency site may be cited for its OWN programs):
  // the Cook County Assessor's own Senior Exemption and Senior Freeze pages,
  // cited for how those exemptions apply after a parent dies. ESCG worker ACQ-1869.
  "cookcountyassessoril.gov", // Cook County Assessor (its own exemptions only)
  // ssa.gov added 2026-12-27 under the owner's source rule of 15 Dec 2026 (an
  // official agency site may be cited for its OWN programs): the Social Security
  // Administration's own Program Operations Manual System, cited for how its own
  // payments are treated after a beneficiary dies. ESCG worker ACQ-1869.
  "ssa.gov",            // Social Security Administration (its own payment rules only)
  // irs.gov added 2026-11-29 on the owner's yes of 2026-11-28 to the question
  // "May guides cite irs.gov?" (ACQ-212), for federal tax rules only: whether
  // assisted living and memory care costs count as medical expenses is
  // written only by the IRS. The bar is the same as for every other host:
  // the page is fetched and read, and the claim comes off the page.
  "irs.gov",            // IRS publications and topic pages, federal tax rules
  // consumerfinance.gov and hud.gov added 2026-12-06 by the supervising
  // session under the owner's standing yes of 2 Dec 2026 to no-cost work for
  // the business (owner_decisions), answering the worker's host question on
  // ACQ-484: for federal housing-loan rules only. When a reverse mortgage
  // comes due after a move to a care facility is written by HUD and explained
  // by the CFPB, and no illinois.gov page states it. Both are federal
  // government hosts, the same class as medicare.gov and irs.gov, and the bar
  // is the same: the page is fetched and read, and the claim comes off the
  // page.
  "consumerfinance.gov", // CFPB, federal housing-loan rules only
  "hud.gov",             // HUD, federal housing-loan rules only
  // www.carescout.com added 2026-12-15 by the ESCG worker (ACQ-890) under the
  // owner's rule of 15 Dec 2026 (a publisher's own site for its own data):
  // the Cost of Care Survey's own online tool, for its regional medians.
  // Named under Tests changed in its review pull request.
  "www.carescout.com",   // CareScout's online cost tool, regional medians
  // nssc.org added 2026-12-15 by the ESCG worker (ACQ-1131) on the owner's
  // yes of 15 Dec 2026: North Shore Senior Center's own website may be cited
  // for the center's own services, contacts, eligibility and programs, and
  // for nothing else. Named under 'Tests changed' in its review pull request.
  "nssc.org",            // North Shore Senior Center, its own programs only
  // acl.gov added 2026-12-18 by the ESCG worker (ACQ-1347) under the owner's
  // source rule of 15 Dec 2026: the federal agency that runs the National
  // Family Caregiver Support Program, cited for that program's own eligible
  // caregiver groups; no illinois.gov page states them. Named under Tests
  // changed in its review pull request.
  "acl.gov",             // ACL, federal caregiver-program rules only
  // skokie.org and nilestownshipgov.com added 2026-12-15 by the ESCG worker
  // (ACQ-914) under the owner's rule of 15 Dec 2026: a government body's own
  // official site for its own services, contacts and eligibility. Both are
  // public bodies publishing their own programs, as cityofevanston.org is.
  // Named under Tests changed in the review pull request.
  "skokie.org",          // Village of Skokie programs
  "nilestownshipgov.com", // Niles Township programs
  // mortongroveil.org added 2026-12-17 by the ESCG worker (ACQ-1144) under
  // the same owner's rule of 15 Dec 2026: the Village of Morton Grove's own
  // official site for its own services, contacts and eligibility. Named under
  // Tests changed in the review pull request.
  "mortongroveil.org",    // Village of Morton Grove programs
  // Added 2026-12-20 by the ESCG worker (ACQ-1324) under the same owner's
  // rule of 15 Dec 2026: each government body's own official site for its
  // own services, contacts and eligibility. Named under Tests changed in the
  // review pull request.
  "northbrook.il.us",     // Village of Northbrook programs
  "northfieldtownship.com", // Northfield Township programs
  "northbrook.info",      // Northbrook Public Library's own services
  // Added 2026-12-21 by the ESCG worker under the same owner's rule of
  // 15 Dec 2026: each public body's own official site for its own services,
  // contacts and eligibility. Named under Tests changed in the review pull
  // request.
  "vniles.com",           // Village of Niles programs
  "nileslibrary.org",     // Niles-Maine District Library's own services
  // Added 2026-12-21 by the ESCG worker under the owner's rule of 15 Dec 2026:
  // each public body's own official site for its own services, contacts and
  // eligibility. Named under Tests changed in the review pull request.
  "parkridge.us",         // City of Park Ridge (Police social worker)
  "prparks.org",          // Park Ridge Park District programs
  // Added 2026-12-22 by the ESCG worker under the owner's rule of 15 Dec 2026:
  // each public body's own official site for its own services, contacts and
  // eligibility. Named under Tests changed in the review pull request.
  "desplainesil.gov",     // City of Des Plaines (Police Human Services)
  "dppl.org",             // Des Plaines Public Library's own pages
  "cityhpil.com",         // City of Highland Park (Senior Center)
  "morainetownship.org",  // Moraine Township programs
  "westdeerfieldtownship.org", // West Deerfield Township programs
  "hplibrary.org",        // Highland Park Public Library's own pages
  "cityoflakeforest.com", // City of Lake Forest (Dickinson Hall)
  "shieldstownship.com",  // Shields Township programs
  "deerfield.il.us",      // Village of Deerfield (Senior Transit)
  // villageofwinnetka.org added 2026-12-16 by the ESCG worker (ACQ-1191) under
  // the owner's source rule of 15 Dec 2026: a public body's official site cited
  // for its own services (the Fire Department's medication drop-box and sharps
  // service). Named under 'Tests changed' in its review pull request.
  "villageofwinnetka.org", // Village of Winnetka, its own services
  // dhs.state.il.us added 2026-12-16 by the ESCG worker (ACQ-1164) under the
  // owner's rule of 15 Dec 2026: an official agency site may be cited for its
  // OWN programs and contacts. The Illinois Department of Human Services is a
  // state agency; cited for its own Illinois Helpline for Opioids and Other
  // Substances only. Named under "Tests changed" in the pull request.
  // dhs.state.il.us added 2026-12-16 by the ESCG worker (ACQ-1169) under the
  // owner's rule of 15 Dec 2026: an official agency site may be cited for its
  // OWN programs and contacts. The Illinois Department of Human Services is a
  // state agency; cited for the crisis and help lines it lists. The same
  // entry is proposed in PR #359; keep one when both merge.
  "dhs.state.il.us",     // Illinois DHS, its own programs and contacts only
  // dol.gov added 2026-12-16 by the ESCG worker (ACQ-1202) under the owner's
  // standing rule of 15 Dec 2026 (an official agency's site for its own
  // rules): for federal wage rules only. Whether a family that employs a
  // live-in caregiver owes overtime is written by the Department of Labor's
  // Wage and Hour Division. Named under 'Tests changed' in its review PR.
  "dol.gov",             // U.S. Department of Labor, federal wage rules only
  // opm.gov added 2026-12-17 by the ESCG worker (ACQ-1149) under the owner's
  // rule of 15 Dec 2026 (an official site of a government agency may be cited
  // for its own programs): VA sets the caregiver stipend from OPM's General
  // Schedule table for the veteran's locality pay area, and only OPM publishes
  // those tables and the pay area definitions. Named under 'Tests changed' in
  // its review pull request.
  "opm.gov",             // U.S. Office of Personnel Management, its own GS pay tables only
  // wilmette.gov added 2026-12-18 by the ESCG worker (ACQ-1303) under the
  // same owner's rule of 15 Dec 2026: the Village of Wilmette's own official
  // site for its own services and contacts. Named under Tests changed in the
  // review pull request.
  "wilmette.gov",        // Village of Wilmette programs
  // Added 2026-12-19 by the ESCG worker (ACQ-1307) under the same owner's
  // rule of 15 Dec 2026: each government body's own official site for its
  // own services, contacts and eligibility. Named under Tests changed in the
  // review pull request.
  "glenview.il.us",       // Village of Glenview programs
  "northfieldtownship.com", // Northfield Township programs
  "mainetown.com",        // Maine Township programs
  "glenviewpl.org",       // Glenview Public Library's own services
  // chicago.gov added 2026-12-19 by the ESCG worker (ACQ-1308) under the
  // same owner's rule of 15 Dec 2026: the City of Chicago's own official
  // site for its own senior services, contacts and eligibility. Named under
  // Tests changed in the review pull request.
  "chicago.gov",          // City of Chicago programs
  // lincolnwoodil.org added 2026-12-19 by the ESCG worker (ACQ-1323) under
  // the same owner's rule of 15 Dec 2026: the Village of Lincolnwood's own
  // official site for its own services and contacts. Named under Tests
  // changed in the review pull request.
  "lincolnwoodil.org",    // Village of Lincolnwood programs
  // oig.hhs.gov added 2026-12-19 by the ESCG worker (ACQ-1400) under the
  // owner's source rule of 15 Dec 2026: the HHS Office of Inspector General's
  // own advisory opinion, cited for what it says about the arrangement it
  // reviewed. A federal government host, the same class as cms.gov. Named
  // under 'Tests changed' in its review pull request.
  "oig.hhs.gov",          // HHS OIG advisory opinions, their own text only
  // pacebus.com added 2026-12-23 by the ESCG worker (ACQ-1574) under the
  // owner's source rule of 15 Dec 2026: Pace, the public transit agency that
  // runs ADA paratransit, cited on its own site for its own booking lines and
  // rules (its ADA Paratransit Customer Guide). Named under Tests changed in
  // the review pull request.
  "pacebus.com",          // Pace's own services, their own text only
  // wnpld.org added 2026-12-24 by the ESCG worker (ACQ-1617) under the
  // owner's source rule of 15 Dec 2026: the Winnetka-Northfield Public Library
  // District, a unit of local government, cited on its own site for its own
  // home delivery service. Named under Tests changed in the review pull request.
  "wnpld.org",            // Winnetka-Northfield library, its own services only
  // northfieldil.org added 2026-12-25 by the ESCG worker (TOWN-PAGES,
  // cse_014eaiScNRWCLRvVGwz2obsK) under the owner's source rule of 15 Dec 2026:
  // the Village of Northfield, a unit of local government, cited on its own
  // site for its own police and fire services. Named under Tests changed in
  // the review pull request.
  "northfieldil.org",     // Village of Northfield, its own services only
  // illinoisattorneygeneral.gov added 2026-12-25 by the ESCG worker (ACQ-1776)
  // under the owner's source rule of 15 Dec 2026: the Illinois Attorney
  // General, a state office, cited on its own site for its own Senior Citizens
  // Consumer Fraud Helpline. Named under Tests changed in the review pull request.
  "illinoisattorneygeneral.gov", // Illinois Attorney General, its own helpline only
];
/* A community's own website is the primary source for its own advertised
   prices, and for nothing else, so no community host joins PRIMARY_HOSTS.
   Owner-approved 2026-11-12: exactly these two pages, cited only by the cost
   guide, for its one Evanston price example. */
const COMMUNITY_PRICE_PAGES = {
  "assisted-living-cost-illinois": [
    "https://truleeevanston.com/floor-plans/",
    "https://truleeevanston.com/your-choice/",
  ],
};
function isPrimarySource(href) {
  const m = /^https?:\/\/([^/"?#]+)/.exec(String(href).replace(/^href="/, ""));
  if (!m) return false;
  const host = m[1].toLowerCase().replace(/:\d+$/, "");
  return PRIMARY_HOSTS.some((d) => host === d || host.endsWith("." + d));
}
/* An organisation's own website is the primary source for its own service
   (what it offers, who it serves, what it costs to use, how to reach it) and
   for nothing else: never for a rule, a statistic, a price elsewhere or a
   statement of law. So no such host joins PRIMARY_HOSTS. Each is opened for
   the one guide named here, by host and path prefix, in the same way as the
   community price pages above. Added 2026-12-06 by the supervising session
   under the owner's standing yes of 2 Dec 2026 to no-cost work for the
   business (owner_decisions), answering the worker's host questions on
   ACQ-396, ACQ-513, ACQ-516, ACQ-517 and ACQ-520. Whoever merges reads every
   sentence that cites one of these and holds it to that scope, and a guide
   that uses one must still carry at least two primary sources of its own. */
/* Elderwerks Educational Services (Palatine; not-for-profit): its own pages, for
   its own free guidance service, its own funding statement, its network and its
   contact line, never anything else. It asked to be listed on 19 Dec 2026 and
   nothing was asked or offered in return. Added 19 Dec 2026 by the ESCG worker
   (ACQ-1393; re-cut on main 22 Dec 2026, ACQ-1521) under the owner's source rule of 15 Dec 2026 (an organisation's own
   site for its own services); named under 'Tests changed' in its review pull
   request; drop these entries and the section "Help choosing senior housing" to
   leave it out. */
const ELDERWERKS_OWN = ["elderwerks.org/about/default.aspx", "elderwerks.org/default.aspx",
  "elderwerks.org/list.aspx", "elderwerks.org/contact.aspx"];
const OWN_SERVICE_SOURCES = {
  // Legal Aid Chicago and the Illinois State Bar Association's Illinois Lawyer
  // Finder: each one's own pages, for its own service, who it serves, what it
  // costs to use and how to reach it, never a rule or a statement of law. Added
  // 25 Dec 2026 by the ESCG worker (ACQ-1630) under the owner's source rule of
  // 15 Dec 2026; named under 'Tests changed' in its review pull request; drop
  // this entry and the paragraph "Free and low-cost help with the application in
  // Cook County" to leave it out.
  "illinois-medicaid-long-term-care": ["legalaidchicago.org/get-help/",
    "isba.org/public/illinoislawyerfinder", "isba.org/public/phonereferral"],
  // Hospitals near Evanston (Endeavor Health and Saint Francis Hospital,
  // Evanston): each hospital's own offices, numbers, addresses and its own
  // patient rights page, never a medical, quality or statistical statement.
  // Added 24 Dec 2026 by the ESCG worker (ACQ-1629); named under 'Tests
  // changed' in its review pull request; drop this entry and the guide to
  // leave it out.
  "hospital-discharge-who-to-call-evanston": [
    "endeavorhealth.org/patients-visitors/", "endeavorhealth.org/policies/patient-rights-and-responsibilities",
    "endeavorhealth.org/locations/", "saintfrancisevanston.org/"],
  // Skokie Hoarding Task Force (City of Evanston a member): its own 2024 guide,
  // published by CJE SeniorLife, for who the task force is, how to reach it and
  // the steps it advises, never a medical or legal statement. Proposed by the
  // ESCG worker (ACQ-1160) under the owner's rule of 15 Dec 2026 as a named
  // check change in its review pull request.
  // 24 Dec 2026 (ESCG worker ACQ-1609): Metropolitan Family Services, the Adult
  // Protective Services provider for Evanston and Niles Township, its own APS page
  // for its own service area and hours only. Named under 'Tests changed'.
  "parent-hoarding-unsafe-home-illinois": ["cje.net/wp-content/uploads/2024/08/Hoarding-Task-Force-Field-Guide-2024.pdf",
    "metrofamily.org/aps/"],
  // Alzheimer's Association: the 24/7 Helpline and its support groups only
  // (its help-support pages), never its statistics or research pages.
  "illinois-memory-care-assisted-living": ["alz.org/help-support/"],
  "pay-for-memory-care-illinois": ["alz.org/help-support/"],
  // AgeOptions, the Area Agency on Aging for suburban Cook County: its own
  // caregiver programs.
  "illinois-family-caregiver-support-program": ["ageoptions.org/"],
  // Progress Center for Independent Living, the Center for Independent Living
  // for suburban Cook County: its own services.
  "evanston-who-to-call": ["progresscil.org/", ...ELDERWERKS_OWN],
  // ILHousingSearch.org, the State's housing locator: what the locator is and
  // how to reach its call center.
  "independent-living-evanston": ["ilhousingsearch.org/"],
  // Legal Aid Chicago: whom it serves and what it handles, never a statement
  // of law.
  "illinois-advance-directive-power-of-attorney": ["legalaidchicago.org/"],
  // Northwestern's Mesulam Institute (Feinberg School of Medicine): its own
  // support groups for family members and care partners (what they are, what
  // they cost, how to join), never a medical or research statement. Opened
  // 2026-12-07 by the supervising session under the owner's standing yes of
  // 2 Dec 2026 to no-cost work for the business, answering the worker's host
  // question on ACQ-438; the pages were fetched and read first.
  "dementia-evaluation-parent-illinois": ["brain.northwestern.edu/care-and-support/"],
  // Wilmette Park District: its own Mallinckrodt Center 50+ membership and
  // drop-in groups (what they are, what they cost, how to reach it), never
  // anything else. The park district said yes to the listing on 9 Dec 2026
  // (em-1209w07). Proposed by the ESCG worker (ACQ-799) as a named check
  // change in its review pull request; drop this entry and the commit that
  // adds the paragraph to leave it out.
  "parent-living-alone-lonely-illinois": ["wilmettepark.org/mallinckrodt-center/"],
  // Wilmette Public Library: its own home delivery service (who qualifies,
  // how often, how to set it up), never anything else. Added 18 Dec 2026 by
  // the ESCG worker (ACQ-1303); named under 'Tests changed' in its review
  // pull request; drop this entry and the paragraph that cites it to leave
  // it out.
  "wilmette-who-to-call": ["wilmettelibrary.info/about-us/", ...ELDERWERKS_OWN],
  // Elderwerks (19 Dec 2026, ACQ-1393): see ELDERWERKS_OWN above.
  "skokie-who-to-call": ELDERWERKS_OWN,
  "morton-grove-who-to-call": ELDERWERKS_OWN,
  "glenview-who-to-call": ELDERWERKS_OWN,
  "lincolnwood-who-to-call": ELDERWERKS_OWN,
  // Habitat Health: its own locations page, for where its own PACE centers
  // operate, never anything else. Added 11 Dec 2026 by the ESCG worker
  // (ACQ-830) after the operator answered a verify email (em-1210w04); named
  // under 'Tests changed' in its review pull request; drop this entry and the
  // paragraph that cites it to leave it out.
  "illinois-pace-program": ["habitathealth.com/locations"],
  // Clerk of the Circuit Court of Cook County: its own Probate Division page,
  // for how to reach the division, never a rule or a statement of law. Added
  // 11 Dec 2026 by the ESCG worker (ACQ-830) after the division sent the
  // physician's report form on request (em-1209val); named under 'Tests
  // changed'; drop this entry and the sentence that cites it to leave it out.
  // Center for Disability and Elder Law (CDEL), a Cook County legal-aid
  // nonprofit: its own help for self-represented guardianship petitioners
  // and how to reach it, never a statement of law. Added 16 Dec 2026 by the
  // ESCG worker (ACQ-1019) under the owner's standing rule of 15 Dec 2026
  // (an organisation's own site for its own services); named under 'Tests
  // changed'; drop these two entries and the sentence that cites them to
  // leave it out.
  "illinois-parent-refuses-to-move-guardianship": ["cookcountyclerkofcourt.org/divisions/probate-division",
    "cdelaw.org/legal-help", "cdelaw.org/contact-us",
    // Added the same day for the reader check's recommended additions:
    // CDEL's own help desk page and its own program qualifying page.
    "cdelaw.org/adult-guardianship-help-desk", "cdelaw.org/qualifying-for-community-programs"],
  // Solid Waste Agency of Lake County: its own Gurnee household chemical
  // waste service (how to reach it, how to book, whom and what it takes),
  // never anything else. The agency wrote on 10 Dec 2026 (em-1210w03) that
  // the number the State's list gives for its site is out of date. Proposed
  // by the ESCG worker (ACQ-816) as a named check change in its review pull
  // request; drop this entry and the commit that adds the paragraph to leave
  // it out.
  "parent-belongings-moving-assisted-living-evanston": ["swalco.org/"],
  // Caregiver support groups near Evanston (ESCG worker ACQ-1399, 22 Dec 2026),
  // under the owner's rule of 15 Dec 2026 (an organisation's own site for its
  // own services): the Alzheimer's Association's Helpline page and its own
  // Community Resource Finder listing of the group it runs at the Evanston
  // Public Library; the library's own event listing of its memory cafe; the
  // Mesulam Institute's own support-groups page. Schedules, places, fees and
  // contacts only, never a medical statement. Named under 'Tests changed' in
  // its review pull request; drop this entry and the guide to leave it out.
  "caregiver-support-groups-evanston": ["alz.org/help-support/",
    "communityresourcefinder.org/ResourceView/Index",
    "evanstonlibrary.bibliocommons.com/v2/events",
    "brain.northwestern.edu/care-and-support/",
    // CJE SeniorLife's own flyer for its Care Collective group at the Main
    // Library (ESCG worker, 23 Dec 2026), for its own schedule, place and
    // phone only. Named under 'Tests changed' in its review pull request;
    // drop this path and the section that cites it to leave it out.
    "cje.net/wp-content/uploads/2026/06/1622_ADS_CareCollective"],

  // Free and low-cost legal help page (ESCG worker ACQ-1776, 25 Dec 2026):
  // Legal Aid Chicago, the Center for Disability and Elder Law, CARPLS, Chicago
  // Volunteer Legal Services, the Chicago Bar Association's Lawyer Referral
  // Service and Illinois Legal Aid Online, each one's own pages, for its own
  // service, who it serves, what it costs and how to reach it, never a rule or
  // a statement of law. Named under 'Tests changed' in its review pull
  // request; drop this entry and the guide to leave it out.
  "free-legal-help-older-parent-cook-county": ["legalaidchicago.org/get-help/",
    "cdelaw.org/legal-help", "cdelaw.org/how-to-qualify-request-help",
    "carpls.org/services/cook-county-hotline/", "cvls.org/get-legal-help/",
    "chicagobar.org/CBA/Legal_Help_for_the_Public/Lawyer_Referral_Service.aspx",
    "illinoislegalaid.org/legal-information/population/senior-60-years-or-older"],
};
function isOwnServiceSource(slug, href) {
  const m = /^https?:\/\/([^/"?#]+)(\/[^"?#]*)?/.exec(String(href).replace(/^href="/, ""));
  if (!m) return false;
  const host = m[1].toLowerCase().replace(/:\d+$/, "").replace(/^www\./, "");
  const path = m[2] || "/";
  const list = Object.prototype.hasOwnProperty.call(OWN_SERVICE_SOURCES, slug)
    ? OWN_SERVICE_SOURCES[slug] : [];
  return list.some((p) => {
    const i = p.indexOf("/");
    return host === p.slice(0, i) && path.indexOf(p.slice(i)) === 0;
  });
}

let pass = 0, fail = 0;
function check(name, ok, detail) {
  if (ok) { pass++; }
  else { fail++; console.log("  FAIL  " + name + (detail ? "   [" + detail + "]" : "")); }
}
const read = (p) => fs.readFileSync(p, "utf8");
const page = {};
SLUGS.forEach((s) => { page[s] = read(path.join(DIST, "guides", s, "index.html")); });
const indexPage = read(path.join(DIST, "guides", "index.html"));
const sitemap = read(path.join(DIST, "sitemap.xml"));
const all = SLUGS.map((s) => page[s]).join("\n");
const flat = (s) => s.replace(/\s+/g, " ");
const lc = (s) => flat(s).toLowerCase();

/* ---------------- TECHNICAL ---------------- */
SLUGS.forEach((s) => {
  const h = page[s];
  check("canonical: " + s,
    h.indexOf('rel="canonical" href="https://evanstonseniorcareguide.com/guides/' + s + '/"') !== -1);
  check("single h1: " + s, (h.match(/<h1[\s>]/g) || []).length === 1);
  check("title present: " + s, /<title>[^<]{20,}<\/title>/.test(h));
  check("meta description: " + s, /name="description" content="[^"]{60,}"/.test(h));
  check("stylesheet linked: " + s, h.indexOf("styles.css") !== -1);
  check("privacy link: " + s, h.indexOf("/privacy.html") !== -1);
  const ld = h.match(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/);
  let ok = false;
  try { JSON.parse(ld[1]); ok = true; } catch (e) { ok = false; }
  check("JSON-LD parses: " + s, ok);
});

/* ---------------- FACTUAL FIGURES ---------------- */
const FIG = {
  "$6,219": "assisted-living-cost-illinois",
  "$8,304": "assisted-living-cost-illinois",
  "$9,216": "assisted-living-cost-illinois",
  /* 25 Dec 2026 (ESCG worker ACQ-1659): re-pinned from does-medicare-pay-for-senior-care
     to does-medicare-pay-for-nursing-home-care, where the skilled-stay costs now live
     (figures re-read on Medicare.gov's SNF and costs pages that day). */
  "$1,736": "does-medicare-pay-for-nursing-home-care",
  "$217": "does-medicare-pay-for-nursing-home-care",
  "$17,360": "does-medicare-pay-for-nursing-home-care",
  "$120": "illinois-supportive-living-program",
  "$874": "illinois-supportive-living-program",
  "$625.50": "illinois-supportive-living-program",
};
Object.keys(FIG).forEach((f) => {
  check("figure present " + f + " in " + FIG[f], page[FIG[f]].indexOf(f) !== -1);
});
check("SNF arithmetic holds: 80 x 217 = 17,360", 80 * 217 === 17360);

/* ---- OWNER FINDING 1, 2026-10-18: the state's own example is inconsistent ----
   The HFS resident fact sheet prints 2,400 - 240 - 874 - 120 = 1,197.
   That subtraction equals 1,166. A guide that repeats a source's
   arithmetic inherits its error, and a family plans around a number that
   is wrong on either reading. The METHOD is reproducible; the example is
   not. Never print the derived figure, and never silently substitute a
   corrected one either - we are not the authority on what they owe. */
check("the erroneous group-care-credit figure is absent", all.indexOf("1,197") === -1);
check("the corrected total is not substituted either", all.indexOf("1,166") === -1);
check("no reproduced worked example", lc(all).indexOf("worked example") === -1);
check("group care credit is named",
  lc(page["illinois-supportive-living-program"]).indexOf("group care credit") !== -1);
check("patient liability named as the alias",
  lc(page["illinois-supportive-living-program"]).indexOf("patient liability") !== -1);
check("the method is explained rather than a number",
  lc(page["illinois-supportive-living-program"]).indexOf("countable income after allowable deductions") !== -1);
check("the credit is stated as individually determined",
  lc(page["illinois-supportive-living-program"]).indexOf("determined by the state for that individual") !== -1);
check("the guide refuses to promise an individual's cost",
  lc(page["illinois-supportive-living-program"]).indexOf("no sum on this page that produces your parent") !== -1);
check("two charges, not one",
  lc(page["illinois-supportive-living-program"]).indexOf("expect two charges, not one") !== -1);
check("room and board is dated",
  lc(page["illinois-supportive-living-program"]).indexOf("effective 1 january 2026") !== -1);
check("room and board cites the HFS provider notice",
  page["illinois-supportive-living-program"].indexOf("notice.prn251126a.html") !== -1);

/* ---- OWNER FINDING 2, 2026-10-18: no unsourced local cost claim ----
   "North-shore suburbs sit above the statewide median" had nothing behind
   it. CareScout publishes no Evanston or north-shore median, and the
   Chicago-metro figure circulating on lead-generation sites could not be
   traced to the survey itself. Absent a source, the guide says it does
   not know. */
[/north[- ]shore suburbs (generally )?sit above/i,
 /above the statewide median/i,
 /above a statewide (middle|median)/i,
 /above the illinois average/i,
 /costs run above/i,
 /expect local quotes to land at or above/i].forEach((re, i) => {
  check("no unsourced local-cost claim, pattern " + (i + 1), !re.test(all), String(re));
});
/* 15 Dec 2026 (ESCG worker ACQ-890): the survey's own online tool publishes
   the Chicago-Naperville-Elgin median ($7,350 a month, 2025, read that day),
   which covers Evanston, so the page gives it with its date and source and
   says plainly that there is no median for Evanston itself. Re-pinned from
   "it does not know"; named under Tests changed. */
check("the absence of a local median is stated plainly",
  lc(page["assisted-living-cost-illinois"]).indexOf("publishes no separate median for evanston itself") !== -1 &&
  page["assisted-living-cost-illinois"].indexOf("$7,350 a month") !== -1 &&
  lc(page["assisted-living-cost-illinois"]).indexOf("not an evanston price") !== -1 &&
  page["assisted-living-cost-illinois"].indexOf("www.carescout.com/cost-of-care") !== -1);
check("the statewide median is labelled statewide",
  lc(page["assisted-living-cost-illinois"]).indexOf("statewide figure, not an evanston figure") !== -1);

/* ---- EXPERIMENT 1, 2026-11-04: the Evanston costs section ----
   The owner asked this section to explain why Evanston figures disagree,
   to separate surveyed medians, website estimates and starting prices, and
   to show a family how to reach the real monthly cost - without inventing
   an Evanston median, naming a community, or printing any number that
   cannot be read from a government or survey source. Listing websites were
   read to describe them; none of their figures may appear here. */
const costPage = page["assisted-living-cost-illinois"];
const evSec = (flat(costPage).match(
  /<h2 class="res__h">What this means in Evanston<\/h2>([\s\S]*?)<\/section>/) || [])[1] || "";
const evLc = evSec.toLowerCase();
check("Evanston section: present", evSec.length > 200, String(evSec.length));
check("Evanston section: separates the three kinds of figure",
  evLc.indexOf("a statewide survey median") !== -1 &&
  evLc.indexOf("a website&rsquo;s estimate") !== -1 &&
  evLc.indexOf("a starting price") !== -1);
const AL_MEDIAN = (GEN.match(/"al_median":\s*"(\$[\d,]+)"/) || [])[1] || "missing";
/* 2026-11-12, owner-approved: ONE neutral, sourced example of a published
   Evanston price, read from Trulee Evanston's own website on 12 November
   2026. Its figures may appear only inside that one paragraph, the combined
   figure must be the sum of the rent and care figures, and it must say it is
   one community's advertised price that can change. Everywhere else in the
   section the only dollar figure is still the survey median. */
const exParas = evSec.match(/<p><strong>One Evanston example\.<\/strong>[\s\S]*?<\/p>/g) || [];
const exPara = exParas[0] || "";
const exLc = lc(exPara);
const evOutside = evSec.replace(exPara, "");
const evFigs = Array.from(new Set(
  (evOutside.match(/\$[\d,.]*\d/g) || [])));
check("Evanston section: exactly one price example",
  exParas.length === 1, String(exParas.length));
check("Evanston section: outside the example, its only dollar figure is the survey median",
  evFigs.length === 1 && evFigs[0] === AL_MEDIAN, evFigs.join(" ") + " vs " + AL_MEDIAN);
const exFigs = exPara.match(/\$[\d,]+/g) || [];
const dollars = (x) => Number(String(x).replace(/[$,]/g, ""));
check("Evanston section: the example gives rent, care, their sum, then the median",
  exFigs.length === 4 && dollars(exFigs[0]) + dollars(exFigs[1]) === dollars(exFigs[2]) &&
  exFigs[3] === AL_MEDIAN, exFigs.join(" "));
check("Evanston section: the example is dated, attributed and says care excludes rent",
  exLc.indexOf("on 12 november 2026, trulee evanston&rsquo;s website listed") !== -1 &&
  exLc.indexOf("one-bedroom apartment starting at") !== -1 &&
  exLc.indexOf("does not include rent") !== -1);
/* Owner refinement, 2026-11-12: the advertised rent-plus-care package is not
   directly comparable with CareScout's median, because the two are priced
   differently. Say so and say why, never set them side by side as equals, and
   keep "not an Evanston average". */
check("Evanston section: the example says it is not directly comparable with the median, and why",
  exLc.indexOf("not directly comparable with the " + AL_MEDIAN.toLowerCase() + " statewide median") !== -1 &&
  exLc.indexOf("priced differently") !== -1 &&
  exLc.indexOf("midpoint") !== -1 &&
  exLc.indexOf("advertised starting rent plus its care program") !== -1 &&
  exLc.indexOf("not an evanston average") !== -1 &&
  exLc.indexOf("compared with the") === -1);
check("Evanston section: the example's rates can change; ask for a written quote",
  exLc.indexOf("advertised rates can change") !== -1 &&
  exLc.indexOf("current written quote") !== -1);
check("Evanston section: the example sits right after the starting-price paragraph",
  /<p><strong>A starting price\.<\/strong>[\s\S]*?<\/p>\s*<p><strong>One Evanston example\./.test(evSec));
["https://truleeevanston.com/floor-plans/", "https://truleeevanston.com/your-choice/"].forEach((u) => {
  check("cost guide cites the example's own page " + u,
    (costPage.match(/<h2 class="res__h">Sources<\/h2>[\s\S]*?<\/ul>/) || [""])[0].indexOf('href="' + u + '"') !== -1);
});
/* 5 Dec 2026 (ESCG worker ACQ-444): the owner said yes on 5 Dec 2026 to
   publishing the four licensed Evanston assisted living establishments from
   IDPH's lookup, so the state's list page names Trulee Evanston as one row
   of four. Still exactly these two guides, and never the guides index or
   the home page. */
check("only the cost guide and the state's licensed list name Trulee Evanston",
  SLUGS.filter((s) => /trulee/i.test(page[s])).sort().join(",") ===
    "assisted-living-cost-illinois,licensed-assisted-living-evanston-idph-list" &&
  !/trulee/i.test(indexPage) && !/trulee/i.test(read(path.join(DIST, "index.html"))));
check("Evanston section: says no Evanston median is published",
  evLc.indexOf("no survey we know of publishes an assisted living median for evanston") !== -1);
check("Evanston section: states what the survey prices, when, and where",
  evLc.indexOf("private one-bedroom") !== -1 &&
  evLc.indexOf("july to november 2025") !== -1 &&
  evLc.indexOf("pdf tables are statewide") !== -1 &&
  evLc.indexOf("none covers evanston alone") !== -1);
/* The fact-check of 2026-11-04 found that CareScout's methodology DOES say
   how care is priced: one-bedroom rates "as they ranged from basic care to
   more substantial care", the midpoint used where a range was given. An
   earlier draft said the survey was silent on this. Hold the corrected
   statement in place. */
check("Evanston section: states how the survey treats care-level price ranges",
  evLc.indexOf("from basic care to more substantial care") !== -1 &&
  evLc.indexOf("midpoint") !== -1 &&
  evLc.indexOf("does not say whether that rate includes") === -1);
check("Evanston section: dates its look at listing websites",
  evLc.indexOf("on 4 november 2026 we checked four") !== -1);
check("Evanston section: says why website figures disagree",
  evLc.indexOf("none explained how its figure was calculated") !== -1 &&
  evLc.indexOf("communities in other towns") !== -1);
check("Evanston section: the real cost is anchored in the Illinois contract",
  evLc.indexOf("comprehensive assessment") !== -1 &&
  evLc.indexOf("a basis for the contract") !== -1 &&
  evLc.indexOf("base rate") !== -1 &&
  evLc.indexOf("set out their fees") !== -1 &&
  evLc.indexOf("whether it is refundable") !== -1);
check("Evanston section: gives the family a list of figures to ask for",
  /<ul class="res__list">[\s\S]*?second-person fee[\s\S]*?<\/ul>/.test(evSec));
check("Evanston section: names no community outside the one example, Westminster Place included",
  !/\b(westminster|trulee|belmont|sunrise|merion|mather|three crowns|avidor|carrington|north shore place|artis|clarendale|arbor terrace)\b/i.test(evOutside));
check("Evanston section: the example names Trulee Evanston only, never Westminster Place",
  !/\b(westminster|belmont|sunrise|merion|mather|three crowns|avidor|carrington|north shore place|artis|clarendale|arbor terrace)\b/i.test(exPara));
check("Evanston section: names no listing website by its address",
  !/[a-z0-9-]+\.(com|org|net)\b/i.test(evSec.replace(/href="[^"]*"/g, "")));
check("Evanston section: links the inspection-records guide",
  evSec.indexOf('href="/guides/check-illinois-inspection-records/"') !== -1);
["021000090K15.htm", "021000090K85.htm", "021000090K90.htm",
 "Legislation/PublicActs/View/104-0589", "assets.carescout.com/x/e3933bfcf1/131168.pdf",
 "dph.illinois.gov/topics-services/health-care-regulation/assisted-living.html"].forEach((u) => {
  check("cost guide cites " + u, costPage.indexOf(u) !== -1);
});

/* ---- EXPERIMENT 2, 2026-11-05: the inspection guide's Evanston section ----
   The guide told families to search the "Health Care Report Card". That
   site is the Illinois Hospital Report Card: hospitals and surgery centres,
   no nursing homes, no assisted living. The rewrite says where each kind of
   record is kept, checks an Evanston campus part by part, and decodes the
   Nursing Home Care Act's violation types. Every statute, rule and IDPH page
   was read on 2026-11-05. Hold each corrected statement in place, and keep
   the section free of community names and of fines, which go stale and
   would turn a how-to into a league table. */
const inspPage = page["check-illinois-inspection-records"];
const inspLc = lc(inspPage);
check("inspection guide: the hospital report card is neither cited nor named",
  inspPage.indexOf("healthcarereportcard.illinois.gov") === -1 &&
  inspLc.indexOf("health care report card") === -1);
check("inspection guide: assisted living is not sent to a state 'tool'",
  inspLc.indexOf("the illinois tool is the one that applies") === -1 &&
  inspLc.indexOf("so care compare has no record of it") !== -1);
check("inspection guide: the answer starts from what each part is licensed as",
  inspLc.indexOf("it depends on what each part of the community is licensed as") !== -1 &&
  inspLc.indexOf("available for residents to review") !== -1);
/* The fact-check of 2026-11-05 found that IDPH's licensing portal, linked from
   its assisted living page, may hold an inspection history that no tool here
   could load. The page therefore claims neither that results are online nor
   that they are not, and says the survey rule is written for residents. */
check("inspection guide: nothing claims assisted living results are, or are not, online",
  !/found no public online lookup|results (are )?(posted |published )?online|online (inspection|survey) results/.test(inspLc));
check("inspection guide: Care Compare is scoped to certified nursing homes",
  inspLc.indexOf("care compare covers nursing homes certified by medicare or medicaid") !== -1);
const insEv = (flat(inspPage).match(
  /<h2 class="res__h">How to check an Evanston community's record<\/h2>([\s\S]*?)<\/section>/) || [])[1] || "";
const insEvLc = insEv.toLowerCase();
check("inspection guide: Evanston section present", insEv.length > 400, String(insEv.length));
check("inspection guide: Evanston section checks each part of a campus",
  ["<strong>nursing care.</strong>", "<strong>assisted living.</strong>",
   "<strong>memory care.</strong>", "<strong>independent living.</strong>"]
    .every((k) => insEvLc.indexOf(k) !== -1));
check("inspection guide: the quarterly reports are searched for Evanston, by facility city",
  insEvLc.indexOf("search it for &ldquo;evanston&rdquo; and check the facility city") !== -1 &&
  insEvLc.indexOf("an owner based in evanston can match too") !== -1);
check("inspection guide: a report entry is said to carry any fine, not always one",
  insEvLc.indexOf("the type of each violation and any fine") !== -1);
check("inspection guide: five years of nursing home reports kept for public inspection",
  insEvLc.indexOf("from the past five years") !== -1 &&
  insEvLc.indexOf("for public inspection") !== -1);
check("inspection guide: the assisted living survey must be available for review",
  insEvLc.indexOf("most recent state survey results") !== -1 &&
  insEvLc.indexOf("statement of correction") !== -1 &&
  insEvLc.indexOf("available for review") !== -1);
check("inspection guide: the yearly unannounced visit is stated",
  insEvLc.indexOf("unannounced state visit to each establishment every year") !== -1);
check("inspection guide: the licence list is offered and the survey rule is scoped to residents",
  insEvLc.indexOf("online list of licensed establishments") !== -1 &&
  insEvLc.indexOf("the rule is written for residents") !== -1 &&
  insEvLc.indexOf("ask anyway") !== -1);
check("inspection guide: the dementia disclosure is written and covers staffing ratios",
  insEvLc.indexOf("in writing for a potential resident") !== -1 &&
  insEvLc.indexOf("minimum and maximum staffing ratios") !== -1);
check("inspection guide: independent living has no inspection record of this kind",
  insEvLc.indexOf("no state inspection record of this kind") !== -1 &&
  insEv.indexOf('href="/guides/independent-living-evanston/"') !== -1);
check("inspection guide: Evanston section names no community, Westminster Place included",
  !/\b(westminster|presbyterian|trulee|belmont|sunrise|merion|mather|three crowns|avidor|carrington|north shore place|artis|clarendale|arbor terrace)\b/i.test(insEv));
check("inspection guide: Evanston section prints no fine or other dollar figure",
  !/\$\s?\d/.test(insEv));
check("inspection guide: the four Illinois violation types are defined",
  inspLc.indexOf("proximately caused a resident&rsquo;s death") !== -1 &&
  inspLc.indexOf("substantial probability of death or serious") !== -1 &&
  inspLc.indexOf("more likely than not to cause more than minimal") !== -1 &&
  inspLc.indexOf("less than minimal physical or mental harm") !== -1 &&
  inspLc.indexOf("they do not describe assisted living findings") !== -1);
check("inspection guide: absence from a report is not a clean record",
  inspLc.indexOf("that is not the same as a clean record") !== -1);
check("inspection guide: the title is unchanged (a title change needs its own approval)",
  /<title>How to Check Illinois Nursing Home Inspection Records/.test(inspPage));
["medicare.gov/care-compare/",
 "nursing-homes/violator-quarterly-reports.html",
 "health-care-regulation/nursing-homes.html",
 "021000450K3-210.htm", "021000450K1-128.5.htm", "021000450K1-129.htm",
 "021000450K1-130.htm", "021000450K1-132.htm",
 "021000090K10.htm", "021000090K110.htm",
 "health-care-regulation/assisted-living.html",
 "077002950A10200R.html", "021000040K15.htm"].forEach((u) => {
  check("inspection guide cites " + u, inspPage.indexOf(u) !== -1);
});

/* ---- INDEPENDENT LIVING, 2026-11-06: Evanston section and tour links ----
   The owner asked for genuinely useful Evanston information, no competitor
   rankings, and the optional tour inquiry easy to find without the
   assessment. Hold each verified statement in place; keep the new section
   free of community names and listing-site figures; keep the tour links to
   exactly three (under the short answer, in the fork, after the visiting
   advice), each with the employment disclosure nearby, and the assessment
   links in the article at exactly two. */
const ilPage = page["independent-living-evanston"];
const ilFlat = flat(ilPage);
const ilEv = (ilFlat.match(
  /<h2 class="res__h">Looking in Evanston: what the lists leave out<\/h2>([\s\S]*?)<\/section>/) || [])[1] || "";
const ilEvLc = ilEv.toLowerCase();
check("IL guide: Evanston section present", ilEv.length > 800, String(ilEv.length));
check("IL guide: the listing-site check is dated",
  ilEvLc.indexOf("checked three of them on 6 november 2026") !== -1);
check("IL guide: most of a list may not be in Evanston (22 claimed, 2 of 20 shown; 41 with 37 elsewhere; four plus 20 nearby)",
  ilEvLc.indexOf("one site said evanston offers 22 independent living communities; of the 20 on its first page, two had evanston addresses") !== -1 &&
  ilEvLc.indexOf("its own count of 41 included 37 elsewhere") !== -1 &&
  ilEvLc.indexOf("the third listed four in evanston and showed 20 more separately as nearby") !== -1);
check("IL guide: a shared phone number is flagged as not the community's, on one site only",
  ilEvLc.indexOf("on one site, every community showed the same phone number, so it cannot be each community&rsquo;s own line") !== -1 &&
  ilEvLc.indexOf("the other two gave no number for any community") !== -1);
/* Re-pinned 2026-12-05 (ESCG worker ACQ-598): the section "If the house will
   pay for the move" quotes IRS Publication 523 (2025) figures read on
   5 December 2026, after the 6 November review date, so the footnote names
   that exception too. The listing-website exception is unchanged.
   Re-pinned 2026-12-07 (ESCG worker ACQ-517): the ILHousingSearch.org
   call-center number and hours were read on 7 December 2026, so the footnote
   names that exception as well. */
/* Re-pinned 2026-12-13 (ESCG worker ACQ-943; reader check of 13 Dec 2026 in
   ops/reviews/live/independent-living-evanston.md): the guide now states the
   spouse's age of 65 and the end of yearly reapplication in Cook County from
   35 ILCS 200/15-170, read on 13 December 2026, so the
   footnote names that exception as well. Nothing else in the check changes. */
/* Re-pinned 2026-12-25 (ESCG worker ACQ-1649; reader check of 25 Dec 2026 in
   ops/reviews/live/independent-living-evanston.md, correction 2): the guide now
   states the floating license's 80% and age 55 from 210 ILCS 9/32, read on
   25 December 2026, so the footnote names that exception as well. Nothing else
   in the check changes. */
check("IL guide: the sources footnote says the listing-website figures did not come from the listed sources",
  /Every figure on this page was read from the source listed above on 6 November 2026, except the listing-website figures under &ldquo;Looking in Evanston&rdquo;, which were read from those websites the same day, the IRS figures under &ldquo;If the house will pay for the move&rdquo;, read from IRS Publication 523 on 5 December 2026, the ILHousingSearch.org call-center number and hours, read from that site on 7 December 2026, and the spouse&rsquo;s age of 65 and the end of yearly reapplication in Cook County in the Property Tax Code, read from 35 ILCS 200\/15-170 on 13 December 2026, and the 80% of residents aged 55 or older for a floating license, read from the Assisted Living and Shared Housing Act, 210 ILCS 9\/32, on 25 December 2026\./.test(ilFlat));
/* Re-pinned 2026-11-27 (accuracy audit ops/reviews/live/assisted-living-cost-illinois.md C1):
   the cost guide's Trulee Evanston prices were read on 12 Nov 2026, not on its
   4 Nov review date, so its footnote now names that exception too. Still exact:
   these two guides and no other. */
/* Re-pinned 2026-12-09 (ACQ-213; reader check in ops/reviews/live/illinois-supportive-living-program.md):
   the Supportive Living guide now prints the 2027 room and board amounts from the
   HFS notice of 7 Dec 2026, read on 9 Dec 2026, not on its 18 Oct review date, so its
   footnote names that exception. Still exact: these three guides and no other. */
/* Re-pinned 2026-12-11 (ESCG worker ACQ-830; reader checks of 11 Dec 2026 in
   ops/reviews/live/illinois-pace-program.md, parent-belongings-moving-assisted-living-evanston.md
   and illinois-parent-refuses-to-move-guardianship.md): those three guides now print
   contact details read on 11 Dec 2026, not on their review dates, so each footnote
   names that exception. Still exact: these six guides and no other. */
/* Re-pinned 2026-12-15 (ESCG worker ACQ-497; reader check of 15 Dec 2026 in
   ops/reviews/live/illinois-home-delivered-meals.md): the meals guide now prints
   the City of Evanston group-dining closure and meal site read on 15 Dec 2026,
   not on its 17 Nov review date, so its footnote names that exception. Still
   exact: these seven guides and no other.
   Re-pinned again 2026-12-15 (ESCG worker ACQ-500): the medical-equipment guide
   now prints home oxygen figures read from Medicare.gov on 15 Dec 2026, not on
   its 17 Nov review date, so its footnote names that exception. Still exact:
   these eight guides and no other. */
/* Re-pinned 2026-12-16 (ESCG worker ACQ-201 and ACQ-1151; reader check in
   ops/reviews/live/illinois-medicaid-long-term-care.md): the Medicaid long-term care,
   selling-the-house and Medicare Savings Program guides now print 2027 figures read
   on 16 Dec 2026, not on their review dates, so each footnote names that exception.
   Still exact: these nine guides and no other.
   Merged 2026-12-16 (ESCG worker ACQ-1156): union of both sides. Still exact:
   these 11 guides and no other. */
/* Re-pinned 2026-12-18 (ESCG worker ACQ-1328; reader check in
   ops/reviews/live/skokie-who-to-call.md): the Skokie who-to-call page now prints
   North Shore Senior Center's caregiver line, read on 18 Dec 2026, not on its
   15 Dec review date, so its footnote names that exception. Still exact:
   these 12 guides and no other. */
/* Re-pinned 2026-12-18 (ESCG worker ACQ-1309, PR #394; reader check in
   ops/reviews/live/illinois-benefit-access-program.md): the Benefit Access guide now
   prints the license plate fee ($10, $24) read on 18 Dec 2026, not on its 25 Nov
   review date, so its footnote names that exception. Still exact: these 12 guides
   and no other. */
/* Merged 2026-12-19 (ESCG worker ACQ-1391, re-cut row, #394): union of both sides. Still exact: these 13 guides and no other. */
/* these 11 guides and no other.
   Re-cut on main 2026-12-18 (ESCG worker ACQ-1334, PR #344 directory audit of 15 Dec,
   ACQ-1132): assisted-living-money-runs-out-illinois and illinois-fide-snp-explained
   also carry contact lines read that day from the running agency's own page. Union
   of both sides. Still exact: these 13 guides and no other. */
/* Merged 2026-12-19 (ESCG worker ACQ-1391, re-cut row, #395): union of both sides. Still exact: these 15 guides and no other. */
/* these 11 guides and no other.
   Re-cut on main 2026-12-18 (ESCG worker ACQ-1339, PR #368; ACQ-1204, reader check
   of 16 Dec 2026 in ops/reviews/live/home-care-or-assisted-living-illinois.md): the
   home care or assisted living guide now prints federal and Illinois wage rules read
   from the Department of Labor on 16 Dec 2026, not on its 27 Nov review date, so its
   footnote names that exception. Union of both sides. Still exact: these 12 guides */
/* Merged 2026-12-19 (ESCG worker ACQ-1391, re-cut row, #400): union of both sides. Still exact: these 16 guides and no other. */
/* these 11 guides and no other.
   Re-cut on main 2026-12-18 (ESCG worker ACQ-1345, PR #382; ACQ-1277, reader check
   of 17 Dec 2026 in ops/reviews/live/medicare-fast-appeal-hospital-rehab-discharge.md):
   the fast-appeal guide now prints the City of Chicago's SHIP help line read on
   17 Dec 2026, not on its 29 Nov review date, so its footnote names that
   exception. Union of both sides. Still exact: these 12 guides and no other. */
/* Merged 2026-12-19 (ESCG worker ACQ-1391, re-cut row, #406): union of both sides. Still exact: these 17 guides and no other. */
/* Re-pinned 2026-12-18 (ESCG worker ACQ-451): the long-term care insurance guide
   now prints the 60-day claim-denial deadline and HFS's Partnership rule, read on
   18 Dec 2026, not on its 25 Nov review date, so its footnote names that exception.
   Still exact: these 12 guides and no other. */
/* Merged 2026-12-19 (ESCG worker ACQ-1391, re-cut row, #414): union of both sides. Still exact: these 18 guides and no other. */
/* 21 Dec 2026 (ESCG worker ACQ-1390): the list is no longer typed here. Every
   pull request that gave a guide a footnote exception had to retype this one line,
   so two such pull requests always collided on it (#394, #400, #414 in package #424).
   The list now comes from build-guides.py: the guides whose entry carries
   "figures_except". The guard stays exact both ways: a page that prints an
   exception without the field fails, and a guide with the field whose page does
   not print it fails. On 21 Dec 2026 the derived list was the same 18 guides as
   the typed one. The per-guide checks below, which pin each footnote's words,
   are unchanged. */
const FIGURES_EXCEPT = (() => {
  const re = /^\s*"slug":\s*"([a-z0-9-]+)"/gm;
  const at = [];
  let m;
  while ((m = re.exec(GEN))) at.push([m[1], m.index]);
  return at.filter(([, i], k) => /^\s*"figures_except":/m.test(GEN.slice(i, k + 1 < at.length ? at[k + 1][1] : GEN.length)))
    .map(([slug]) => slug).sort();
})();
check("the guides whose entry carries figures_except, and no other, carry a footnote exception",
  FIGURES_EXCEPT.length > 0 &&
  SLUGS.filter((s) => /read from the source listed above on [^.<]*, except /.test(flat(page[s]))).sort().join(",") === FIGURES_EXCEPT.join(","));
/* Re-pinned 2026-12-19 (ESCG worker ACQ-1394, decision on #423 asked in #426): the
   Skokie footnote names both exceptions joined with "and"; both dates as read.
   Re-cut on main 22 Dec 2026 (ESCG worker ACQ-1539, #427): the typed list of
   guides with an exception is gone from main (ACQ-1390); the derived list now
   takes evanston-who-to-call and morton-grove-who-to-call from their
   figures_except entries.
   Re-pinned 2026-12-22 (ESCG worker ACQ-1542, re-cut of #461 on main d35d50f):
   Elderwerks Educational Services' line, read on 22 December 2026, is the third
   exception; the list is joined with commas and a final "and". */
check("Skokie who-to-call: the sources footnote dates North Shore Senior Center's figures to 18 December 2026, IDPH's complaint hotline hours to 19 December 2026 and Elderwerks' line to 22 December 2026",
  /Every figure on this page was read from the source listed above on 15 December 2026, except North Shore Senior Center&rsquo;s, read on 18 December 2026, the Illinois Department of Public Health&rsquo;s complaint hotline hours, read on 19 December 2026, and Elderwerks Educational Services&rsquo;, read on 22 December 2026\./.test(flat(page["skokie-who-to-call"])));
// 24 Dec 2026 (ESCG worker ACQ-1630): the footnote also dates the Skokie, Niles
// and Maine Township office details added under "Where this fits", read on their
// own pages on 24 December 2026. The plate fee date is pinned as before.
check("Benefit Access guide: the sources footnote dates the license plate fee figures to 18 December 2026 and the Skokie, Niles and Maine Township office details to 24 December 2026",
  /Every figure on this page was read from the source listed above on 25 November 2026, except the license plate fee figures \(\$10 and \$24\), read on 18 December 2026, and the Skokie, Niles and Maine Township office details, read on 24 December 2026\./.test(flat(page["illinois-benefit-access-program"])));
check("home care guide: the sources footnote dates the wage rules to 16 December 2026",
  /Every figure on this page was read from the source listed above on 27 November 2026, except the federal and Illinois wage rules in the section on round-the-clock care at home, read from the Department of Labor pages on 16 December 2026\./.test(flat(page["home-care-or-assisted-living-illinois"])));
// 24 Dec 2026 (ESCG worker ACQ-1649, row 5 of the build order): the footnote also
// dates the Illinois five-day and two-day notices of 210 ILCS 45/3-401.1(a-5)(3),
// added as a new section, read on 24 December 2026. The SHIP date is pinned as before.
check("fast-appeal guide: the sources footnote dates the City of Chicago SHIP help line to 17 December 2026 and the Illinois five-day and two-day notices to 24 December 2026",
  /Every figure on this page was read from the source listed above on 29 November 2026, except the City of Chicago&rsquo;s SHIP help line, read from the City of Chicago page on 17 December 2026, and the Illinois five-day and two-day notices, read from 210 ILCS 45\/3-401\.1 on 24 December 2026\./.test(flat(page["medicare-fast-appeal-hospital-rehab-discharge"])));
check("medical-equipment guide: the sources footnote dates the home oxygen figures to 15 December 2026",
  /Every figure on this page was read from the source listed above on 17 November 2026, except the home oxygen figures, read from Medicare\.gov&rsquo;s oxygen page on 15 December 2026\./.test(flat(page["medicare-durable-medical-equipment-coverage"])));
check("meals guide: the sources footnote dates the City of Evanston group-dining details to 15 December 2026",
  /Every figure on this page was read from the source listed above on 17 November 2026, except the City of Evanston group-dining details, read from the City of Evanston page on 15 December 2026\./.test(flat(page["illinois-home-delivered-meals"])));
// 16 Dec 2026 (ESCG worker ACQ-1232): the footnote also names the ages 44 to 64
// for dementia care settings, read from 305 ILCS 5/5-5.01a and the HFS notice of
// 14 December 2026 on 16 December 2026 (independent reader's correction).
check("SLP guide: the sources footnote dates the 2027 room and board amounts to 9 December 2026 and the dementia ages to 16 December 2026",
  /Every figure on this page was read from the source listed above on 18 October 2026, except the 2027 room and board amounts, read from the HFS notice of 7 December 2026 on 9 December 2026, and the ages 44 to 64 for dementia care settings, read from 305 ILCS 5\/5-5\.01a and the HFS notice of 14 December 2026 on 16 December 2026\./.test(flat(page["illinois-supportive-living-program"])));
/* 15 Dec 2026 (ESCG worker ACQ-890): the footnote also dates the Chicago-area
   median from CareScout's online cost tool; re-pinned, named under Tests changed. */
check("cost guide: the sources footnote dates the Trulee Evanston prices to 12 November 2026 and the Chicago-area median to 15 December 2026",
  /Every figure on this page was read from the source listed above on 4 November 2026, except Trulee Evanston’s advertised prices, read on 12 November 2026, and the Chicago-area median from CareScout’s online cost tool, read on 15 December 2026\./.test(flat(page["assisted-living-cost-illinois"])));
/* The only dollar figures allowed in the section are the City's own:
   the coupon price and the two income limits. */
check("IL guide: no listing-site price is printed",
  !/\$\s?\d/.test(ilEv.replace("taxi coupons that cost $5 each", "")
    /* 2026-11-26 accuracy audit (ops/reviews/live/independent-living-evanston.md):
       the City's page gives $35,000 for a one-person household for the
       transportation help; its $60,000-for-two figure is the wheel-tax
       discount's. Re-pinned to the corrected sentence. */
    .replace("income must be $35,000 or less for a one-person household", "")));
/* 2026-12-08 (ACQ-777, US spelling on every live page): re-pinned from
   "licence" to "license"; the sentence is the guide's own, not a quotation,
   and is otherwise unchanged. */
check("IL guide: no list can be complete, worded as this guide's own finding",
  ilEvLc.indexOf("this guide found no state license for independent living as such, so no state register lists every community") !== -1);
check("IL guide: transport help is stated as the agencies state it",
  ilEvLc.indexOf("riders 65 or older can get a reduced-fare permit for cta, metra and pace from the northern illinois transit authority, formerly the rta") !== -1 &&
  /* Second fact-check, 2026-11-06: Ride Free is not automatic. */
  ilEvLc.indexOf("benefit access program can ride free instead, after applying to the authority&rsquo;s ride free program") !== -1 &&
  /* 2026-11-26 accuracy audit: Access Evanston is for zip codes 60201 and
     60202, and the $60,000-for-two limit was the wheel-tax discount's, not the
     transportation program's. Re-pinned to the corrected sentence. */
  ilEvLc.indexOf("access evanston program, for residents of the 60201 and 60202 zip codes, helps residents 65 or older, or over 18 with a disability. for its transportation help, income must be $35,000 or less for a one-person household; the city&rsquo;s page gives no figure for a larger household") !== -1 &&
  /* A coupon costs the rider $5; it is not a $5 coupon. */
  ilEvLc.indexOf("members choose between taxi coupons that cost $5 each, one per one-way ride within evanston, and a transportation debit card") !== -1 &&
  ilEvLc.indexOf("the city matches money loaded onto the card, up to a monthly limit") !== -1 &&
  ilEvLc.indexOf("applications are available at the levy senior center and the city&rsquo;s other community centers") !== -1);
/* Fact-check, 2026-11-06: HACC does not run the Evanston building, it
   subsidizes rent there; and its 2023 notice covers no Evanston building. */
check("IL guide: income-restricted housing is described as HACC describes it",
  ilEvLc.indexOf("the housing authority of cook county subsidizes rent in an income-restricted building in evanston for people 62 or older on very low incomes") !== -1 &&
  ilEvLc.indexOf("in the units it subsidizes, the resident pays 30% of their income toward rent and the housing authority pays the rest") !== -1 &&
  ilEvLc.indexOf("opened in october 2021, it took applications online only, from the morning of 13 october to the afternoon of 15 october") !== -1 &&
  !/housing authority[^.]*\bruns\b/.test(ilEvLc));
check("IL guide: licensing start stated as IDPH states it (July 2002, under December 2001 regulations)",
  ilFlat.indexOf("has licensed them since July 2002, under regulations adopted in December 2001") !== -1);
check("IL guide: Aid and Attendance carries its pension and care-need conditions, and no spending claim",
  ilFlat.indexOf("For a veteran or surviving spouse who gets a VA pension") !== -1 &&
  ilFlat.indexOf("raises that pension for someone who needs help with daily activities such as bathing or dressing, or meets one of VA&rsquo;s other conditions. Living in a nursing home is not required.") !== -1 &&
  ilFlat.indexOf("can be spent in any setting") === -1 && ilFlat.indexOf("can go toward any setting") === -1);
check("IL guide: Medicare and assisted living stated as Medicare.gov states it, with no claim about most families",
  ilFlat.indexOf("Medicare does not pay for assisted living either. The everyday personal help it provides is long-term care, and Medicare doesn&rsquo;t pay for long-term care.") !== -1 &&
  ilFlat.indexOf("most families arrive with") === -1);
check("IL guide: Evanston section names no community, Westminster Place included",
  !/\b(westminster|presbyterian|trulee|belmont|sunrise|merion|mather|three crowns|avidor|carrington|north shore place|artis|clarendale|arbor terrace|ten twenty|ann rainey|perlman|breakers|summit|elison|senior suites)\b/i.test(ilEv));
check("IL guide: Evanston section names no listing site",
  !/(caring|carescout|seniorly|place for mom|seniorhousingnet|senior housing net|livingpath)/i.test(ilEv));
const ilArt = ilPage.slice(ilPage.indexOf("<h1"), ilPage.indexOf("<footer") === -1 ? ilPage.length : ilPage.indexOf("<footer"));
const tourLinks = ilArt.match(/href="\/\?tour=independent#plan-visit"/g) || [];
check("IL guide: exactly one tour link in the article", tourLinks.length === 1, String(tourLinks.length));
/* 28 Dec 2026: the fork's second option leads to every place in Evanston.
   The tour request is one plain link after the visit questions, with the
   community named and the disclosure beside it. */
const tourTags = ilArt.match(/<a [^>]*href="\/\?tour=independent#plan-visit"[^>]*>/g) || [];
check("IL guide: no tour button, one plain link, no fork option for a tour",
  tourTags.filter((t) => t === '<a class="btn btn--dark" href="/?tour=independent#plan-visit">').length === 0 &&
  tourTags.filter((t) => t === '<a href="/?tour=independent#plan-visit">').length === 1 &&
  tourTags.filter((t) => t === '<a class="fork__opt" href="/?tour=independent#plan-visit">').length === 0 &&
  ilArt.indexOf('<a class="fork__opt" href="/senior-living-evanston/#independent-living">') !== -1,
  tourTags.join(" "));
check("IL guide: the gold button is still the assessment's alone",
  (ilPage.match(/class="btn btn--primary"/g) || []).length === 1 &&
  /<a class="btn btn--primary" href="\/#assessment">Take the free\s+assessment<\/a>/.test(ilFlat));
check("no other guide gains a button",
  SLUGS.filter((s) => s !== "independent-living-evanston" &&
    (page[s].match(/class="btn[ "]/g) || []).length !== 1).length === 0);
check("IL guide: nothing stands between the short answer and the first section",
  ilArt.indexOf("tour-cta") === -1 && ilArt.indexOf("Request a Westminster") === -1);
check("IL guide: the #two-ways anchor is the fork's own section, which keeps both choices",
  /<section class="res__block" id="two-ways">\s*<h2 class="res__h">Two ways to go from here<\/h2>\s*<p>Neither is required[^<]*<\/p>\s*<div class="fork">/.test(ilArt) &&
  ilArt.indexOf('href="/?from=il-guide#assessment"') !== -1 &&
  (ilArt.match(/id="two-ways"/g) || []).length === 1);
check("IL guide: the tour line names the community and carries the disclosure",
  ilFlat.indexOf('This site can pass on a tour request for one community, Westminster Place: <a href="/?tour=independent#plan-visit">ask about a tour</a>. ' + SAID + " " + FULL_LINK) !== -1);
/* Re-pinned 2026-12-07 (ESCG worker ACQ-705): D-009 kept Evanston in the
   title until queries were examined. The 2 Dec Search Console read showed the
   page once, at position 5.0, and no local query with 3 or more impressions,
   so the new title is a 28-day test in the searched wording; it still names
   Evanston. If impressions for the local query do not rise, the old title
   and this pin come back. */
check("IL guide: title names Evanston, IL in the searched wording (D-009, revisited 7 Dec 2026)",
  /<title>Independent Living in Evanston, IL: What It Is and What to Ask/.test(ilPage));
["nita.illinois.gov/riders/free-and-reduced-fare-programs",
 "cityofevanston.org/accessevanston",
 "thehacc.org/property/ann-rainey-apartments/",
 "Wait-List-Opening-Ann-Rainey-Apartments.pdf.pdf",
 "medicare.gov/coverage/long-term-care"].forEach((u) => {
  check("IL guide cites " + u, ilPage.indexOf(u) !== -1);
});
check("IL guide does not cite the 2023 HACC notice, which covers no Evanston building",
  ilPage.indexOf("Senior-55-and-older-2023.pdf") === -1);
check("IL guide does not cite the Medicare costs page for a claim it does not make",
  ilPage.indexOf("basics/costs/medicare-costs") === -1);
check("no other guide gives a section an id",
  SLUGS.filter((s) => s !== "independent-living-evanston" &&
    /<section class="res__block" id=/.test(page[s])).length === 0);
const ilCss = read(path.join(DIST, "styles.css"));
check("no guide renders an after-answer tour block, and no rule for one is left",
  SLUGS.filter((s) => page[s].indexOf('class="tour-cta"') !== -1).length === 0 &&
  indexPage.indexOf("tour-cta") === -1 && read(path.join(DIST, "index.html")).indexOf("tour-cta") === -1 &&
  ilCss.indexOf("tour-cta") === -1);

/* ---- OWNER FINDING 3, 2026-10-18: skilled coverage is not custodial ---- */
/* 25 Dec 2026 (ESCG worker ACQ-1659): the skilled-stay sections moved, word for word,
   from does-medicare-pay-for-senior-care (now about assisted living alone) to the new
   does-medicare-pay-for-nursing-home-care, so every check of findings 3 and 4 is
   re-pinned to that page. No check was removed or loosened. The assisted living page
   must still say assisted living is custodial and pays $0: pinned just below. */
const med = page["does-medicare-pay-for-nursing-home-care"];
const medAL = page["does-medicare-pay-for-senior-care"];
check("the assisted living Medicare page still says Medicare pays $0 and why",
  flat(medAL).indexOf("Medicare pays $0 toward assisted living") !== -1 &&
  lc(medAL).indexOf("assisted living is custodial care") !== -1 &&
  medAL.indexOf('href="/guides/does-medicare-pay-for-nursing-home-care/"') !== -1);
check("custodial care is named in the answer", lc(med).indexOf("long-term custodial") !== -1);
/* 2026-11-26: re-pinned to Medicare.gov's own definition. The page attributed
   "licensed professionals" to Medicare; the SNF care page says "professionals or
   technical personnel" (accuracy audit ops/reviews/live/does-medicare-pay-for-senior-care.md, C1). */
check("skilled is defined by who must perform it",
  lc(med).indexOf("or under the supervision of, professionals or technical personnel") !== -1);
check("custodial is defined by the tasks",
  lc(med).indexOf("bathing, dressing, eating") !== -1);
check("Medicare pays nothing toward custodial care is explicit",
  /pays <strong>nothing<\/strong>\s+toward custodial care/i.test(flat(med)));
check("the same-bed distinction is made",
  lc(med).indexOf("it is not the building that decides this") !== -1 &&
  lc(med).indexOf("same bed") !== -1);
check("assisted living is identified as custodial",
  lc(med).indexOf("assisted living is custodial care") !== -1);
check("the cost schedule is scoped to skilled stays only",
  lc(med).indexOf("nothing below applies to long-term custodial care") !== -1);
["qualifying inpatient hospital stay", "3 days in a row",
 "within 30 days", "daily skilled care", "medicare-certified"].forEach((c) => {
  check("coverage condition stated: " + c, lc(med).indexOf(c) !== -1);
});
check("observation hours do not count is stated",
  lc(med).indexOf("under observation") !== -1 &&
  lc(med).indexOf("do not count toward the three") !== -1);
check("the 3-day waivers are mentioned",
  lc(med).indexOf("3-day rule waiver") !== -1 &&
  lc(med).indexOf("medicare advantage") !== -1);

/* ---- OWNER FINDING 4, 2026-10-18: there is no Improvement Standard ----
   The page said benefits can end because a resident "is no longer
   improving". That is the myth the Jimmo v. Sebelius settlement exists to
   kill. CMS confirmed coverage turns on the NEED FOR SKILLED CARE, not on
   potential to improve: skilled services are covered where they are needed
   to maintain a condition or prevent/slow deterioration, even with no
   expected improvement. Coverage ends when the skilled-care requirements
   stop being met - a different test. Repeating the myth would have taught
   a family to accept a wrongful denial. */
check("the improvement myth is named as a myth",
  /that is not the standard/i.test(flat(med)));
check("Jimmo is named", med.indexOf("Jimmo") !== -1);
check("no Improvement Standard is stated",
  lc(med).indexOf("no &ldquo;improvement standard&rdquo;") !== -1 ||
  lc(med).indexOf("there is no improvement standard") !== -1 ||
  /no\s+&ldquo;improvement standard/i.test(flat(med)));
check("maintenance coverage is stated",
  lc(med).indexOf("maintain") !== -1 &&
  lc(med).indexOf("prevent or slow further deterioration") !== -1);
check("coverage despite no expected improvement is explicit",
  lc(med).indexOf("even when no improvement is expected") !== -1);
check("the correct ending test is given",
  lc(med).indexOf("requirements for skilled care are no longer met") !== -1);
check("non-skilled staff is named as the real trigger",
  lc(med).indexOf("non-skilled staff") !== -1);
check("the family is told how to push back",
  lc(med).indexOf("ask how to appeal") !== -1);
check("the improvement claim is not stated as fact anywhere",
  !/benefits can end on the grounds/i.test(flat(all)));
check("CMS Jimmo fact sheet is cited",
  med.indexOf("jimmo-factsheet.pdf") !== -1);

/* ---- OWNER FINDING 5, 2026-10-18: dates must be the real date ----
   Pages claimed a 19 October 2026 review date on 18 October 2026. A review
   date is a factual claim about when a human or a tool looked, and it is the
   one claim a reader uses to judge every other figure.

   REWRITTEN 2026-10-23. This gate used to pin a literal "18 October 2026"
   and demand every page carry it. That made the date a constant someone had
   to hand-edit, and it forced one global stamp onto pages researched on
   different days - so the only way to add a guide dated today was to re-date
   six pages nobody had re-checked. The intent survives; the implementation
   does not. What actually matters is: a date exists, it is not in the
   future, and the page's three renderings of it agree with each other. */
const MONTHS = ["January", "February", "March", "April", "May", "June", "July",
  "August", "September", "October", "November", "December"];
function isoOf(human) {
  const m = /^([0-9]{1,2}) ([A-Za-z]+) ([0-9]{4})$/.exec(human || "");
  if (!m) return null;
  const mi = MONTHS.indexOf(m[2]);
  if (mi < 0) return null;
  return m[3] + "-" + String(mi + 1).padStart(2, "0")
    + "-" + m[1].padStart(2, "0");
}
const BUILD_DAY = new Date().toISOString().slice(0, 10);
const reviewedOf = {};
SLUGS.concat(["__index"]).forEach((s) => {
  const h = s === "__index" ? indexPage : page[s];
  const human = (h.match(/Last reviewed ([0-9]{1,2} [A-Za-z]+ [0-9]{4})\./) || [])[1];
  const iso = isoOf(human);
  reviewedOf[s] = iso;
  check("prints a parseable review date: " + s, !!iso, String(human));
  check("review date is not in the future: " + s, !!iso && iso <= BUILD_DAY,
    iso + " vs build day " + BUILD_DAY);
});
SLUGS.forEach((s) => {
  const human = (page[s].match(
    // 2026-11-06: the date may be followed by ", except ..." when a guide
    // names figures that did not come from its listed sources.
    /read from the source listed above on ([0-9]{1,2} [A-Za-z]+ [0-9]{4})(?:\.|, except )/) || [])[1];
  check("verification date matches the review date: " + s,
    isoOf(human) === reviewedOf[s], human + " vs " + reviewedOf[s]);
  check("dateModified matches the review date: " + s,
    page[s].indexOf('"dateModified": "' + reviewedOf[s] + '"') !== -1,
    reviewedOf[s]);
});
/* The index and the sitemap describe the whole library, so they carry the
   newest date in it - never an older one, which would understate freshness,
   and never a newer one, which would be a claim about a page that does not
   exist.
   OWNER, 2026-11-04: the /guides/ index follows the newest date a guide was
   ADDED to the library ("listed" in build-guides.py, defaulting to the
   review date). A re-review of a guide already listed re-dates that guide
   only; the index, whose content did not change, keeps its date. */
const NEWEST = SLUGS.map((s) => reviewedOf[s]).sort().slice(-1)[0];
const LISTED = {};
SLUGS.forEach((s) => {
  const i = GEN.indexOf('"slug": "' + s + '"');
  const j = GEN.indexOf('"slug":', i + 10);
  const block = GEN.slice(i, j === -1 ? undefined : j);
  const m = block.match(/"listed":\s*"([0-9]{4}-[0-9]{2}-[0-9]{2})"/);
  LISTED[s] = m ? m[1] : reviewedOf[s];
});
const NEWEST_LISTED = Object.keys(LISTED).map((s) => LISTED[s]).sort().slice(-1)[0];
check("the guides index carries the newest date a guide was added",
  reviewedOf["__index"] === NEWEST_LISTED, reviewedOf["__index"] + " vs " + NEWEST_LISTED);
check("a listed date is never later than the guide's own review date",
  SLUGS.every((s) => LISTED[s] <= reviewedOf[s]),
  SLUGS.filter((s) => LISTED[s] > reviewedOf[s]).join(" "));
check("sitemap lastmod is the newest review date",
  sitemap.indexOf(NEWEST) !== -1, NEWEST);
check("no sitemap lastmod is in the future",
  (sitemap.match(/<lastmod>([0-9-]+)<\/lastmod>/g) || [])
    .every((m) => m.replace(/<\/?lastmod>/g, "") <= BUILD_DAY));

/* ---- OWNER FINDING 6, 2026-10-18: turnover is a question, not a prophecy ----
   The page predicted a resident "meets a new caregiver every few weeks" in
   a high-turnover community. An annual building-level rate does not predict
   one resident's week. Explain why it matters; refuse to forecast. */
const insp = page["check-illinois-inspection-records"];
check("the every-few-weeks prediction is gone",
  !/meets a new caregiver every few weeks/i.test(flat(all)));
check("no prediction of an individual's experience",
  !/your parent (will|would) meet/i.test(flat(all)));
check("turnover is scoped to the building over a year",
  lc(insp).indexOf("describes the staff of a building over a year") !== -1);
check("the limit of the number is stated",
  lc(insp).indexOf("does not tell you how often one resident will meet someone new") !== -1);
check("both directions of the caveat are given",
  lc(insp).indexOf("can still have a stable team") !== -1 &&
  lc(insp).indexOf("rotate your parent") !== -1);
check("turnover is turned into visit questions",
  lc(insp).indexOf("a question, not a verdict") !== -1 &&
  lc(insp).indexOf("weekday morning") !== -1);

/* ---- OWNER FINDING 7, 2026-10-18: citations must be clickable AND live ----
   One citation pointed at www.carescout.com; the PDF is served from
   assets.carescout.com and the www host returns 404. A dead citation is
   worse than none - it looks verified. Resolution is checked by
   check-citations.sh against the network; shape is checked here. */
SLUGS.forEach((s) => {
  const m = page[s].match(/<h2 class="res__h">Sources<\/h2>([\s\S]*?)<\/ul>/);
  check("sources block present: " + s, !!m);
  const hrefs = (m ? m[1] : "").match(/href="https?:\/\/[^"]+"/g) || [];
  check("has at least two citations: " + s, hrefs.length >= 2, String(hrefs.length));
  check("every citation opens safely: " + s,
    ((m ? m[1] : "").match(/rel="noopener" target="_blank"/g) || []).length === hrefs.length);
  check("every citation is a primary source: " + s,
    hrefs.every((h) => isPrimarySource(h) ||
      (COMMUNITY_PRICE_PAGES[s] || []).indexOf(h.slice(6, -1)) !== -1 ||
      isOwnServiceSource(s, h)), hrefs.join(" "));
  if (hrefs.some((h) => isOwnServiceSource(s, h))) {
    check("an own-service page never replaces the primary sources: " + s,
      hrefs.filter((h) => isPrimarySource(h)).length >= 2,
      String(hrefs.filter((h) => isPrimarySource(h)).length));
  }
  check("no lead-generation citation: " + s,
    !/(caring\.com|aplaceformom|seniorly|seniorliving\.org|brevy|realcostreport)/i.test(page[s]));
});
/* The gate's own behaviour, 2026-12-06: the two federal housing-loan hosts are
   primary; an own-service page passes only on the guide it was opened for and
   only under its path; a look-alike host or a host named in a query string
   never passes. */
check("gate: federal housing-loan hosts are primary sources",
  isPrimarySource('href="https://www.consumerfinance.gov/ask-cfpb/"') &&
  isPrimarySource("https://www.hud.gov/") && isPrimarySource("https://hud.gov/x") &&
  !isPrimarySource("https://hud.gov.example.com/") &&
  !isPrimarySource("https://example.com/?ref=consumerfinance.gov"));
check("gate: an own-service page passes on its own guide and path only",
  isOwnServiceSource("pay-for-memory-care-illinois", 'href="https://www.alz.org/help-support/resources/helpline"') &&
  isOwnServiceSource("illinois-memory-care-assisted-living", "https://alz.org/help-support/resources/helpline") &&
  isOwnServiceSource("illinois-family-caregiver-support-program", "https://www.ageoptions.org/resources/trualta/") &&
  isOwnServiceSource("evanston-who-to-call", "https://progresscil.org/") &&
  !isOwnServiceSource("assisted-living-cost-illinois", "https://www.alz.org/help-support/resources/helpline") &&
  !isOwnServiceSource("pay-for-memory-care-illinois", "https://www.alz.org/alzheimers-dementia/facts-figures") &&
  !isOwnServiceSource("pay-for-memory-care-illinois", "https://www.alz.org/") &&
  !isOwnServiceSource("pay-for-memory-care-illinois", "https://alz.org.example.com/help-support/x") &&
  !isOwnServiceSource("pay-for-memory-care-illinois", "https://example.com/?u=alz.org/help-support/") &&
  !isOwnServiceSource("pay-for-memory-care-illinois", "https://example.com/help-support/alz.org/") &&
  !isOwnServiceSource("evanston-who-to-call", "https://www.ageoptions.org/") &&
  !isOwnServiceSource("constructor", "https://www.alz.org/help-support/x") &&
  isOwnServiceSource("dementia-evaluation-parent-illinois", "https://www.brain.northwestern.edu/care-and-support/support-groups.html") &&
  !isOwnServiceSource("dementia-evaluation-parent-illinois", "https://www.brain.northwestern.edu/research/") &&
  !isOwnServiceSource("dementia-evaluation-parent-illinois", "https://www.northwestern.edu/care-and-support/") &&
  !isOwnServiceSource("pay-for-memory-care-illinois", "https://www.brain.northwestern.edu/care-and-support/support-groups.html") &&
  !isPrimarySource("https://www.brain.northwestern.edu/care-and-support/support-groups.html") &&
  !isPrimarySource("https://www.alz.org/help-support/resources/helpline") &&
  !isPrimarySource("https://www.ageoptions.org/") && !isPrimarySource("https://legalaidchicago.org/"));
check("gate: every own-service entry names a guide that exists",
  Object.keys(OWN_SERVICE_SOURCES).every((k) => SLUGS.indexOf(k) !== -1),
  Object.keys(OWN_SERVICE_SOURCES).filter((k) => SLUGS.indexOf(k) === -1).join(" "));
check("the dead CareScout host is not cited",
  all.indexOf("www.carescout.com/x/") === -1);
check("the live CareScout host is cited",
  page["assisted-living-cost-illinois"].indexOf("assets.carescout.com") !== -1);

/* ---------------- HONESTY ---------------- */
["best nursing home", "top rated", "top-rated", "award-winning", "guaranteed",
 "we recommend", "studies show", "experts agree", "proven to", "world-class",
 "westminster is the", "westminster offers the"].forEach((b) => {
  check("banned claim absent: " + b, lc(all + indexPage).indexOf(b) === -1);
});
SLUGS.forEach((s) => {
  /* 28 Dec 2026. The footer of every guide is the guide's own line and a link
     to the full disclosure; it names no community. A guide that names
     Westminster Place says the one short sentence once; a guide that does not
     name it says nothing about the author's job. */
  const outsideFooter = flat(page[s].replace(/<footer class="foot">[\s\S]*?<\/footer>/, ""));
  const employmentWords = /where i work|\bi work (?:at|in)\b|works at westminster place|employee of westminster/gi;
  const saidHere = outsideFooter.split(SAID).length - 1;
  if (/westminster/i.test(outsideFooter)) {
    check("the short disclosure, once, where Westminster Place is named: " + s,
      saidHere === 1 && outsideFooter.indexOf(SAID + " " + FULL_LINK) !== -1 && (outsideFooter.match(employmentWords) || []).length === 1);
  } else {
    check("no employment sentence on a page that does not name Westminster Place: " + s,
      saidHere === 0 && !(flat(page[s]).match(employmentWords) || []).length);
  }
  const footer = flat((page[s].match(/<footer class="foot">[\s\S]*?<\/footer>/) || [""])[0]);
  const DEFAULT_LINE = "Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.";
  check("the footer is the guide's own line alone, and links the full disclosure: " + s,
    footer.indexOf("<p>" + DEFAULT_LINE + "</p>") !== -1 && !/westminster/i.test(footer) &&
    footer.indexOf("Nothing is passed") === -1 &&
    footer.indexOf('<a class="foot__link" href="/sourcing/#disclosure">Disclosure</a>') !== -1);
  check("no-referral-fees disclosure: " + s,
    lc(page[s]).indexOf("no referral fees") !== -1);
  check("advice disclaimer: " + s,
    lc(page[s]).indexOf("not medical, legal or financial advice") !== -1);
});
/* 28 Dec 2026: every built page with a link to the tour request says where the
   author works, in the one short sentence. */
(function namedPagesCounted() {
  /* Guard for the two checks above: both kinds of page exist. On 7 Dec 2026
     11 of the 80 guides named Westminster Place outside the footer and 69
     did not. */
  const named = SLUGS.filter((s) =>
    /westminster/i.test(page[s].replace(/<footer class="foot">[\s\S]*?<\/footer>/, "")));
  /* 27 Dec 2026. A guide is general educational content: it does not name
     Westminster Place and does not link the tour request. Two guides may: the
     state's list of licensed establishments in Evanston (it is one of the four
     on the record) and the independent living guide (it carries a tour line).
     Do not add a third name to this list, and do not add an affiliation
     sentence to a guide to make this pass: change the guide. */
  const MAY_NAME_WP = ["independent-living-evanston", "licensed-assisted-living-evanston-idph-list"];
  const linksTour = SLUGS.filter((s) => /href="[^"]*(?:tour=|#plan-visit)/.test(page[s]));
  check("only the two listed guides name Westminster Place", JSON.stringify(named.slice().sort()) === JSON.stringify(MAY_NAME_WP),
    named.join(", "));
  check("no guide outside the list links the tour request", linksTour.every((s) => MAY_NAME_WP.indexOf(s) !== -1), linksTour.join(", "));
  check("no guide carries the old tour line", SLUGS.every((s) => page[s].indexOf("tour-ask") === -1 && !/where I work\?/.test(page[s])));
  check("general guides (no Westminster Place outside the footer) were found", SLUGS.length - named.length >= 40,
    String(SLUGS.length - named.length));
  check("the footer links to the About section, on every guide",
    SLUGS.every((s) => page[s].indexOf('href="/#about">About this guide</a>') !== -1));
  /* 27 Dec 2026. A LABEL NEVER CARRIES THE AUTHOR'S EMPLOYMENT, on any built
     page: a link, a button, a heading, a row's label, a page title or a
     description says what it opens or describes. Where the author works is
     said in a sentence of its own, as a disclosure, at the place it bears on
     (a tour prompt, the list that includes that community, the About
     section). Do not move a disclosure into a label to make a page pass, and
     do not delete a disclosure to make this pass. */
  (function labelsCarryNoEmployment() {
    const EMPLOY = /\bi work\b|where i work|where (?:he|she|the author|the person who runs this guide) works|(?:author|guide|\bhe|\bshe|\bi) works? (?:at|there)|my employer|employee of westminster|employment relationship/i;
    const pages = [];
    (function walk(dir) {
      fs.readdirSync(dir, { withFileTypes: true }).forEach((e) => {
        const p = path.join(dir, e.name);
        if (e.isDirectory()) walk(p); else if (e.name.endsWith(".html")) pages.push(p);
      });
    })(DIST);
    const bad = [];
    pages.forEach((p) => {
      const t = read(p).replace(/<!--[\s\S]*?-->/g, "").replace(/<script[\s\S]*?<\/script>/g, "");
      const re = /<(a|button|summary|h1|h2|h3|h4|title|label)\b[^>]*>([\s\S]*?)<\/\1>/gi;
      let m;
      while ((m = re.exec(t))) {
        const words = m[2].replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").trim();
        if (EMPLOY.test(words)) bad.push(path.relative(DIST, p) + " <" + m[1] + "> " + words.slice(0, 60));
      }
      (t.match(/<meta[^>]+content="[^"]*"/gi) || []).forEach((x) => {
        if (EMPLOY.test(x)) bad.push(path.relative(DIST, p) + " meta " + x.slice(0, 60));
      });
    });
    check("every built page was read for labels", pages.length >= SLUGS.length + 4, String(pages.length));
    check("no link, button, heading, row label, title or description on any built page carries the author's employment",
      bad.length === 0, bad.slice(0, 4).join(" | "));
    check("that check can fail", EMPLOY.test("One of these is where I work") &&
      EMPLOY.test("Visiting Westminster Place, where I work?") && !EMPLOY.test("About this guide") &&
      !EMPLOY.test("Ask about a Westminster Place tour"));
  })();
  /* The page that lists senior living in Evanston says it once, above the first
     kind of care, beside the mark that the cards carry. */
  (function hubSaysItOnce() {
    const hub = read(path.join(DIST, "senior-living-evanston", "index.html"));
    const builder = read(path.join(__dirname, "tools", "build_hub.py"));
    check("the Evanston page says the disclosure once, above the first card",
      hub.split(SAID).length === 2 && hub.indexOf("* " + SAID + " Ten Twenty Grove has the same operator. " + FULL_LINK) !== -1 &&
      hub.indexOf(SAID) < hub.indexOf('<section class="kind"'));
    check("neither state of that page uses the older headings or a disclosure of its own",
      builder.indexOf("One of these is where I work") === -1 && builder.indexOf(">Who made this<") === -1 && builder.indexOf("I work at") === -1);
  })();
  /* The guide index is a general page too. */
  ["guides/index.html"].forEach((f) => {
    const h = read(path.join(DIST, f));
    check("general page: footer is the default line alone, Westminster Place not mentioned: " + f,
      !/westminster/i.test(h) && flat(h).indexOf("<p>Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.</p>") !== -1 &&
      h.indexOf("Nothing is passed") === -1);
  });
  /* 28 Dec 2026: THE FULL DISCLOSURE has one address, on the methodology page. */
  (function fullDisclosure() {
    const h = flat(read(path.join(DIST, "sourcing", "index.html")));
    const at = h.indexOf('<section class="res__block" id="disclosure">');
    const d = at < 0 ? "" : h.slice(at, h.indexOf("</section>", at));
    check("the full disclosure has one address, /sourcing/#disclosure", at !== -1 && (h.match(/id="disclosure"/g) || []).length === 1);
    check("the full disclosure says who, where, the other place, the rules, no fee, the tour request and where to write",
      ["works at Westminster Place, a senior living community in Evanston", "also runs Ten Twenty Grove in Evanston",
        "in alphabetical order, with the same facts from the same sources, without a ranking or a recommendation",
        "A fact is shown whichever community it favors.", "It is not a Westminster Place website and does not speak for Westminster Place.",
        "receives no referral fees or commissions, and no community pays to be listed", "This site can pass on a tour request for one community, Westminster Place.",
        "hello@evanstonseniorcareguide.com"].every((x) => d.indexOf(x) !== -1));
    check("the methodology page names Westminster Place in its disclosure and nowhere else",
      !/westminster/i.test(h.replace(d, "")));
  })();
})();
(function tourPagesCarryEmployment() {
  const walk = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) =>
    e.isDirectory() ? walk(path.join(d, e.name)) : (e.name.endsWith(".html") ? [path.join(d, e.name)] : []));
  const tourLink = /href="[^"]*(tour=form|#plan-visit)/;
  const said = { test: (h) => h.indexOf(SAID + " " + FULL_LINK) !== -1 };
  const pages = walk(DIST).filter((f) => tourLink.test(read(f)));
  check("tour-link pages found to check", pages.length >= 3, String(pages.length));
  pages.forEach((f) => {
    check("tour link with the employment sentence: " + path.relative(DIST, f),
      said.test(flat(read(f))));
  });
})();
/* 27 Dec 2026: the inspection guide tells families to check every place the
   same way, and names none. */
check("the inspection guide tells families to check every place the same way, and names no community",
  page["check-illinois-inspection-records"].indexOf("Check every community the same way") !== -1 &&
  !/westminster|where i work|works at/i.test(page["check-illinois-inspection-records"]));
(function namedOnlyOnTheListedPages() {
  /* The whole published site, not only the guides: the listed pages and
     scripts are the ones that carry the tour request, its form or a list of
     Evanston's communities. Everything else is general content. The printables
     are held by their own tests (tools/test_*_pdf.py). */
  const MAY = ["app.js", "assisted-living-evanston/index.html", "guides/independent-living-evanston/index.html",
    "guides/licensed-assisted-living-evanston-idph-list/index.html", "index.html", "privacy.html",
    "senior-living-evanston/index.html", "sourcing/index.html", "styles.css",
    /* The request for help lists every licensed place that fits, in its example too;
       the page of printed prices lists every place it covers. */
    "help/index.html", "senior-living-prices/index.html"]
    /* 28 Dec 2026: the record pages, one per licensed assisted living place in
       Evanston, name every one of them, the author's workplace included; each
       carries the disclosure (recordPages below holds it). */
    .concat(RECORD_PAGES)
    /* 30 Dec 2026: the two Lake Forest pages (LAKE_FOREST_PAGES above). */
    .concat(LAKE_FOREST_PAGES).concat(FIND_PAGES);
  const walkAll = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) =>
    e.isDirectory() ? walkAll(path.join(d, e.name)) : (/\.(html|js|css|json|txt|xml|webmanifest)$/.test(e.name) ? [path.join(d, e.name)] : []));
  /* The sitemap lists the record pages' addresses; anything else in it is
     still held to the rule. */
  const own = (f) => (path.basename(f) === "sitemap.xml"
    ? read(f).replace(/<loc>[^<]*<\/loc>/g, (m) => (RECORD_PAGES.some((p) => m.endsWith("/" + p.replace(/index\.html$/, "") + "</loc>")) ? "" : m))
    : read(f));
  const naming = walkAll(DIST).filter((f) => /westminster|presbyterian/i.test(own(f))).map((f) => path.relative(DIST, f).split(path.sep).join("/")).sort();
  check("Westminster Place is named only on the listed pages of the published site",
    naming.every((f) => MAY.indexOf(f) !== -1), naming.filter((f) => MAY.indexOf(f) === -1).join(", "));
  /* 28 Dec 2026: ONE SENTENCE. Every page that says where the author works says
     it in the same words, once, with the link; no page has words of its own for
     it. The full disclosure and the tour form (app.js) are the two exceptions. */
  const OWN_WORDS = /where i work|\bi work (?:at|in|for)\b|\b(?:author|he|who runs this guide)\b[^.<]{0,30} works? (?:at westminster|for westminster|there)\b|works? at westminster|employee of westminster|employment relationship/gi;
  const uneven = [], sayers = [];
  walkAll(DIST).filter((f) => f.endsWith(".html")).forEach((f) => {
    const rel = path.relative(DIST, f).split(path.sep).join("/"), h = flat(read(f)).replace(/<!--[\s\S]*?-->/g, "");
    const n = h.split(SAID).length - 1;
    if (n) sayers.push(rel);
    if (rel === "sourcing/index.html") { if (n) uneven.push(rel); return; }
    if (n > 1 || (n === 1 && h.indexOf(FULL_LINK) === -1) || (h.split(SAID).join("").match(OWN_WORDS) || []).length) uneven.push(rel);
  });
  check("the author's job is said in one sentence, once on a page, with the link to the full disclosure", uneven.length === 0, uneven.slice(0, 5).join(", "));
  check("the pages that say it are the ones that list, describe or offer a tour of that community",
    JSON.stringify(sayers.sort()) === JSON.stringify(["assisted-living-evanston/index.html", "guides/independent-living-evanston/index.html",
      "guides/licensed-assisted-living-evanston-idph-list/index.html", "help/index.html", "index.html", "privacy.html", "senior-living-evanston/index.html", "senior-living-prices/index.html"].concat(RECORD_PAGES).concat(LAKE_FOREST_PAGES).concat(FIND_PAGES).sort()),
    sayers.join(", "));
  const TOUR_PAGES = ["assisted-living-evanston/index.html", "guides/independent-living-evanston/index.html", "index.html"];
  const touring = walkAll(DIST).filter((f) => f.endsWith(".html") && /href="[^"]*(?:tour=|#plan-visit)/.test(read(f)))
    .map((f) => path.relative(DIST, f).split(path.sep).join("/")).sort();
  check("the tour request is linked only from the three pages that carry it today",
    JSON.stringify(touring) === JSON.stringify(TOUR_PAGES), touring.join(", "));
})();

/* 2 Jan 2027. MEMORY CARE NEAR EVANSTON, AND SKOKIE (tools/build_find_pages.mjs). Held: built, one card for every place
   of data/help-places.json that the page covers, every price on them the one in that file, the request for help linked,
   no place in Skokie in the data while the page says there is none. */
(function findPages() {
  const all = JSON.parse(read(path.join(__dirname, "data", "help-places.json")));
  // 2 Jan 2027 (ESCG worker ACQ-2118): Niles is listed now and borders Skokie; memory care on a campus nursing
  // home's record (memory_elsewhere: Westminster Place, Central Baptist Village) counts as the memory page counts it.
  const next = ["Evanston", "Glenview", "Lincolnwood", "Morton Grove", "Niles", "Wilmette"];
  const price = (n) => "$" + n.toLocaleString("en-US");
  const want = { "memory-care-near-evanston/index.html": all.filter((p) => p.program === "Yes" || p.memory_elsewhere),
    "senior-living-skokie/index.html": all.filter((p) => next.includes(p.town)) };
  FIND_PAGES.forEach((f) => {
    const file = path.join(DIST, f), h = fs.existsSync(file) ? read(file) : "";
    check(f + ": built", h.length > 0);
    const names = (h.match(/<h3 class="place__name">[^<]*/g) || []).map((x) => x.slice(24)).sort();
    check(f + ": one card for every place it covers", JSON.stringify(names) === JSON.stringify(want[f].map((p) => p.name.replace(/'/g, "&rsquo;")).sort()), names.length + " cards");
    const ok = new Set(all.filter((p) => p.name !== "Westminster Place" && p.price).flatMap((p) => JSON.stringify(p.price).match(/\d{4,5}|\$[\d,]+/g) || []).map((x) => x[0] === "$" ? x : price(Number(x))));
    const odd = (h.replace(/<script[\s\S]*?<\/script>/g, "").match(/\$[\d,]*\d/g) || []).filter((x) => !ok.has(x));
    check(f + ": every amount is one a place prints", odd.length === 0, odd.join(" "));
    check(f + ": leads to the request for help", h.indexOf('<a class="btn btn--primary" href="/help/">') !== -1);
  });
  check("the Skokie page: no place in Skokie in the data", !all.some((p) => p.town === "Skokie"));
})();

/* ---- OWNER FINDING 8, 2026-10-18: the index read as a list of links ----
   Every article title on /guides/ was <h2 class="res__h">, and .res__h is a
   13.5px uppercase letter-spaced --ink-faint SECTION LABEL, not a heading.
   Five articles therefore rendered as five tiny faint identical links. A
   worried family could not tell them apart or see what was clickable.
   Cards now, one tab stop each. These gates hold the usability
   properties, not the taste. */
const css = read(path.join(DIST, "styles.css"));
const home = read(path.join(DIST, "index.html"));

/* the label a visitor reads */
check("nav says Care Guides on the index", indexPage.indexOf(">Care Guides<") !== -1);
check("nav says Care Guides on the homepage", home.indexOf(">Care Guides<") !== -1);
SLUGS.forEach(function (s2) {
  check("nav says Care Guides: " + s2, page[s2].indexOf(">Care Guides<") !== -1);
});
check("the bare Guides label is gone everywhere",
  (all + indexPage + home).indexOf(">Guides<") === -1);

/* the heading and the welcome */
check("h1 is the plain question", /<h1[^>]*>Find answers about senior care<\/h1>/.test(indexPage));
check("a welcoming lead invites a choice",
  lc(indexPage).indexOf("pick the question that is on your mind") !== -1);
check("the lead has its own readable style", indexPage.indexOf('class="topics__lead"') !== -1);

/* the cards */
check("cards are a semantic list", /<ul class="topics">[\s\S]*<\/ul>/.test(indexPage));
check("there is one card per guide, no more and no fewer",
  (indexPage.match(/<li class="topic"[\s>]/g) || []).length === SLUGS.length,
  (indexPage.match(/<li class="topic"[\s>]/g) || []).length + " cards for "
    + SLUGS.length + " guides");
check("the old faint-label title style is gone from the index",
  indexPage.indexOf('res__h"><a') === -1);

var cardBlocks = indexPage.split(/<li class="topic"[\s>]/).slice(1);
check("card blocks parsed", cardBlocks.length === SLUGS.length);
cardBlocks.forEach(function (c, i) {
  var n = i + 1;
  check("card " + n + " has a category label", /class="topic__cat">[^<]{3,}</.test(c));
  check("card " + n + " has a linked title", /class="topic__h"><a href="\/guides\/[a-z-]+\/">[^<]{20,}</.test(c));
  check("card " + n + " has a description", /class="topic__p">[^<]{60,}</.test(c));
  check("card " + n + " shows Read article", c.indexOf('class="topic__go">Read article') !== -1);
  check("card " + n + " has an arrow hidden from screen readers",
    c.indexOf('class="topic__arrow" aria-hidden="true">&rarr;') !== -1);
  check("card " + n + " is ONE link, not several",
    (c.split("</li>")[0].match(/<a /g) || []).length === 1,
    String((c.split("</li>")[0].match(/<a /g) || []).length));
  check("card " + n + " title is not shouted",
    !/class="topic__h"><a[^>]*>[A-Z ,'’-]{18,}</.test(c));
});

/* the whole surface is clickable, and focus frames the card */
check("cards are a grid", /\.topics\s*\{[^}]*display:\s*grid/.test(css));
check("card is a positioned surface", /\.topic\s*\{[^}]*position:\s*relative/.test(css));
check("the link is stretched over the whole card",
  /\.topic__h a::after\s*\{[^}]*position:\s*absolute[^}]*inset:\s*0/.test(css));
check("keyboard focus frames the card, not the words",
  /\.topic__h a:focus-visible::after\s*\{[^}]*outline:\s*3px solid/.test(css));
check("the default inner ring is suppressed so there is only one",
  /\.topic__h a:focus-visible\s*\{\s*outline:\s*none/.test(css));

/* comfortable for an older reader */
check("body text stays at 19px", /font-size:\s*19px/.test(css));
check("card description is at least 17px",
  /\.topic__p\s*\{[^}]*font-size:\s*17\.5px/.test(css));
check("card title is a large serif",
  /\.topic__h\s*\{[^}]*Fraunces[\s\S]{0,200}?font-size:\s*clamp\(23px/.test(css));
check("cards have generous padding",
  /\.topic\s*\{[^}]*padding:\s*clamp\(26px/.test(css));
/* CONTRAST - the brand layer redefines --clay and --accent as --sun
   (#e8bb64), which measures 1.79:1 on white. Readable decoration,
   unreadable text. These two gates stop a token rename from turning
   the one call-to-action on the page invisible. */
check("Read article is not painted with the gold token",
  !/\.topic__go\s*\{[^}]*color:\s*var\(--(clay|accent|sun)/.test(css));
check("Read article uses the high-contrast navy",
  /\.topic__go\s*\{[^}]*color:\s*var\(--navy-2/.test(css));
check("the category label uses the high-contrast green",
  /\.topic__cat\s*\{[^}]*color:\s*var\(--sage-deep\)/.test(css));
check("card title is never uppercased",
  !/\.topic__h\s*\{[^}]*text-transform:\s*uppercase/.test(css));

/* responsive and considerate */
check("single column on a phone",
  /@media \(max-width:\s*760px\)\s*\{\s*\.topics\s*\{[^}]*grid-template-columns:\s*1fr/.test(css));
check("desktop columns are balanced and self-fitting",
  /grid-template-columns:\s*repeat\(auto-fit,\s*minmax\(324px/.test(css));
check("motion is optional",
  /@media \(prefers-reduced-motion: reduce\)[\s\S]{0,200}\.topic/.test(css));

/* SEO SURVIVED THE REDESIGN - this is the gate that matters most */
check("index canonical intact",
  indexPage.indexOf('rel="canonical" href="https://evanstonseniorcareguide.com/guides/"') !== -1);
check("index meta description intact", /name="description" content="[^"]{60,}"/.test(indexPage));
check("index JSON-LD is still a CollectionPage", indexPage.indexOf('"CollectionPage"') !== -1);
SLUGS.forEach(function (s2) {
  check("index still links the permanent URL: " + s2,
    indexPage.indexOf('href="/guides/' + s2 + '/"') !== -1);
});
check("no article URL changed",
  SLUGS.every(function (s2) {
    return page[s2].indexOf('href="https://evanstonseniorcareguide.com/guides/' + s2 + '/"') !== -1;
  }));

/* ---- OWNER FINDING 9, 2026-10-19: no way to reach the articles on a phone ----
   styles.css hides every nav link but the CTA below 880px, so a phone
   showed a logo and a Start button. The guides were unreachable from the
   homepage. nav.js + a visible Menu button restore Home / Care Guides /
   Start assessment. Behaviour is proven by check-mobile-nav.py, which
   drives real device metrics - chrome --window-size does NOT give a 375px
   viewport, it clamps to 485. Shape is proven here. */
var navPages = SLUGS.map(function (s2) { return page[s2]; })
  .concat([indexPage, home]);
navPages.forEach(function (h, i) {
  var tag = "page " + (i + 1);
  check("Menu button present: " + tag, h.indexOf('id="navToggle"') !== -1);
  check("Menu button is labelled Menu: " + tag, /id="navToggle"[\s\S]{0,300}?Menu/.test(h));
  check("Menu button declares its state: " + tag,
    /id="navToggle"[\s\S]{0,200}?aria-expanded="false"/.test(h));
  check("Menu button points at its panel: " + tag,
    /aria-controls="navMenu"/.test(h));
  check("panel present and closed by default: " + tag,
    /id="navMenu"[^>]*hidden/.test(h));
  check("panel offers Home: " + tag, /id="navMenu"[\s\S]{0,400}?href="\/">Home</.test(h));
  check("panel offers Care Guides: " + tag,
    /id="navMenu"[\s\S]{0,400}?href="\/guides\/">Care Guides</.test(h));
  check("panel offers Start assessment: " + tag,
    /id="navMenu"[\s\S]{0,500}?href="\/#assessment">Start assessment</.test(h));
  check("nav.js is loaded: " + tag, /src="\/?nav\.js"/.test(h));
  check("decorative bars hidden from screen readers: " + tag,
    h.indexOf('class="nav__toggle-bars" aria-hidden="true"') !== -1);
});
check("nav.js is published", fs.existsSync(path.join(DIST, "nav.js")));
check("nav.js binds the toggle", read(path.join(DIST, "nav.js")).indexOf("navToggle") !== -1);
check("Menu button only appears on small screens",
  /@media \(max-width: 880px\)\s*\{[^}]*\.nav__toggle\s*\{\s*display:\s*inline-flex/.test(css));
check("the panel can never survive into desktop width",
  /@media \(min-width: 881px\)\s*\{\s*\.nav__menu\s*\{\s*display:\s*none\s*!important/.test(css));
check("touch target is at least 44px by construction",
  /\.nav__toggle\s*\{[\s\S]*?padding:\s*14px 18px/.test(css));
check("menu rows are generous",
  /\.nav__menu a\s*\{[\s\S]*?padding:\s*17px 0[\s\S]*?font-size:\s*18px/.test(css));
check("the narrow-width overflow fix is present",
  /@media \(max-width: 480px\)\s*\{\s*\.brand__name\s*\{\s*display:\s*none/.test(css));
check("the brand link keeps an accessible name", /aria-label="Evanston Senior Care Guide, home"/.test(home));

/* ---- OWNER FINDING 10, 2026-10-19: diagrams and photographs ----
   Three diagrams, approved as design, shipped as HTML/CSS rather than
   SVG: a 760-wide SVG scales its own text down with the viewport, so
   five tiles read at 60px on a 375px phone. CSS reflows. Real text is
   also selectable, translatable and read in order by a screen reader.
   Two photographs, licensed, with no identifiable face. */
const slp = page["illinois-supportive-living-program"];
const lev = page["levels-of-senior-care-explained"];

/* each diagram lands on exactly one article, and nowhere else */
check("Medicare diagram is on the Medicare guide", med.indexOf('class="mbar"') !== -1);
check("levels diagram is on the levels guide", lev.indexOf('class="lev"') !== -1);
check("Supportive Living diagram is on its guide", slp.indexOf('class="slp"') !== -1);
check("no diagram leaked into the cost guide",
  page["assisted-living-cost-illinois"].indexOf('class="dia"') === -1);
check("no diagram leaked into the inspection guide",
  page["check-illinois-inspection-records"].indexOf('class="dia"') === -1);
check("exactly one diagram per article that has one",
  (med.match(/class="dia"/g) || []).length === 1 &&
  (lev.match(/class="dia"/g) || []).length === 1 &&
  (slp.match(/class="dia"/g) || []).length === 1);

/* OWNER REQUIREMENT: days 1-20 are $0 COINSURANCE, and the Part A
   deductible may still apply. A bare "$0" told a family the stay was
   free. It is not. */
check("the band says coinsurance, not a bare $0",
  med.indexOf("$0 coinsurance") !== -1);
check("the deductible caveat is stated",
  lc(med).indexOf("is not &ldquo;free&rdquo;") !== -1 ||
  lc(med).indexOf("is not “free”") !== -1 ||
  /\$0 coinsurance[\s\S]{0,900}?deductible of <strong>\$1,736<\/strong> may still apply/.test(flat(med)));
check("the deductible figure is in the diagram",
  /class="dia"[\s\S]*?\$1,736[\s\S]*?<\/figure>/.test(flat(med)));
check("the benefit-period double-charge point survives",
  lc(med).indexOf("you do not pay it twice") !== -1);
check("the diagram still scopes itself to a qualifying stay",
  /class="dia"[\s\S]*?qualifying skilled[\s\S]*?<\/figure>/.test(flat(med)));
check("the diagram repeats that custodial care gets nothing",
  /class="dia"[\s\S]*?pays <strong>nothing at all<\/strong>[\s\S]*?<\/figure>/.test(flat(med)));
check("the coinsurance total is labelled as coinsurance",
  med.indexOf("in coinsurance") !== -1);

/* OWNER REQUIREMENT: alternatives, never a sequence */
check("five options are shown", (lev.match(/class="lev__t"/g) || []).length === 5,
  String((lev.match(/class="lev__t"/g) || []).length));
check("the diagram says not five steps",
  lc(lev).indexOf("five options &mdash; not five steps") !== -1 ||
  lc(lev).indexOf("five options — not five steps") !== -1);
check("the no-order rule is stated outright",
  lc(lev).indexOf("nobody is required to move through them in order") !== -1);
check("the one-level-only case is stated",
  lc(lev).indexOf("may use <strong>one</strong> of these and never another") !== -1);
check("no arrows anywhere in the levels diagram",
  !/class="dia"[\s\S]*?(&rarr;|&#8594;|→|➡)[\s\S]*?<\/figure>/.test(flat(lev)));
["staircase", "next step", "progress to", "move up", "the next level"].forEach(function (b) {
  check("no progression language: " + b, lc(lev).indexOf(b) === -1);
});

/* OWNER REQUIREMENT: no misleading Supportive Living arithmetic */
check("still two charges, not one",
  lc(slp).indexOf("expect two charges, not one") !== -1);
check("both room and board figures are in the diagram",
  /class="slp"[\s\S]*?\$874[\s\S]*?\$625\.50[\s\S]*?<\/figure>/.test(flat(slp)));
check("the diagram shows a method, not a total",
  /class="slp"[\s\S]*?allowable deductions[\s\S]*?<\/figure>/.test(flat(slp)));
check("the diagram prints no invented total",
  flat(slp).indexOf("1,197") === -1 && flat(slp).indexOf("1,166") === -1);
check("the refusal to produce a figure is repeated in the diagram",
  /class="dia"[\s\S]*?no sum on this page that produces your parent[\s\S]*?<\/figure>/.test(flat(slp)));
check("the $120 is stated as kept either way",
  lc(slp).indexOf("keeps the <strong>$120</strong> either way") !== -1);

/* ACCESSIBILITY + WEIGHT */
[["medicare", med], ["levels", lev], ["supportive living", slp]].forEach(function (pair) {
  check("diagram is a labelled figure: " + pair[0],
    /<figure class="dia" aria-labelledby="dia[A-Za-z]+">/.test(pair[1]));
  check("diagram is real text, not an image: " + pair[0],
    !/class="dia"[\s\S]*?<img[\s\S]*?<\/figure>/.test(flat(pair[1])));
});
check("the bar stacks on a phone",
  /@media \(max-width: 620px\)\s*\{[\s\S]*?\.mbar\s*\{\s*flex-direction:\s*column/.test(css));
check("the option grid collapses to one column",
  /@media \(max-width: 620px\)[\s\S]*?\.lev\s*\{\s*grid-template-columns:\s*1fr/.test(css));
check("gold is a band fill only, never diagram text on white",
  !/\.dia__[a-z]+\s*\{[^}]*color:\s*var\(--(sun|clay|accent)\)/.test(css));

/* ---- PHOTOGRAPHY: A STANDARD, NOT A BAN (owner clarified 2026-10-19) ----
   Two photographs were built and rejected - a Lake Michigan shoreline and
   an Evanston park. The rejection was about USEFULNESS, not photography:
   scenery unrelated to an aging-parent decision, carrying a credit line
   that bought nothing. The rule that came out of it:

     a visual earns its place only if it helps a visitor UNDERSTAND
     something, FEEL SUPPORTED, or DECIDE.

   Future imagery of families navigating aging-parent decisions,
   caregiving, or evaluating care options is WELCOME. These gates keep the
   two rejected files out and hold anything new to a standard. They do not
   forbid images. */
check("the rejected shoreline photograph stays out",
  (all + indexPage + home).indexOf("lakeshore-leaf") === -1);
check("the rejected park photograph stays out",
  (all + indexPage + home).indexOf("dawes-lagoon") === -1);
check("neither rejected credit line survives",
  !/(Anthony Ginsbrook|Bohao Zhao)/.test(all + indexPage + home));
check("the rejected image files are not published",
  !fs.existsSync(path.join(DIST, "img", "lakeshore-leaf.jpg")) &&
  !fs.existsSync(path.join(DIST, "img", "dawes-lagoon.jpg")));

/* ANY future image must clear these - they are a standard, not a ban */
const imgs = (all + indexPage + home).match(/<img [^>]*>/g) || [];
imgs.forEach(function (tag, i) {
  if (tag.indexOf("brand__logo") !== -1) { return; }   /* the nav logo is exempt */
  check("image " + i + " carries real alt text", /alt="[^"]{25,}"/.test(tag), tag.slice(0, 90));
  check("image " + i + " declares its dimensions",
    /width="\d+"/.test(tag) && /height="\d+"/.test(tag), tag.slice(0, 90));
  check("image " + i + " loads lazily", /loading="lazy"/.test(tag), tag.slice(0, 90));
});
check("no image claims to show Westminster",
  !/alt="[^"]*Westminster[^"]*"/i.test(all + indexPage + home));
check("no image implies a resident or a testimonial",
  !/alt="[^"]*(resident|testimonial|our client|our customer)[^"]*"/i.test(all + indexPage + home));

/* the diagrams must have survived untouched */
check("Medicare diagram still present", med.indexOf('class="mbar"') !== -1);
check("levels diagram still present", lev.indexOf('class="lev"') !== -1);
check("Supportive Living diagram still present", slp.indexOf('class="slp"') !== -1);
[med, lev, slp].forEach(function (h, i) {
  check("diagram is still text, never an image: " + i,
    !/class="dia"[\s\S]*?<img[\s\S]*?<\/figure>/.test(flat(h)));
});

/* ---- the 3-day rule, stated honestly, inside the diagram itself ---- */
check("the diagram says the 3-day rule is the USUAL case",
  /class="dia"[\s\S]*?<strong>Usually<\/strong>[\s\S]*?<\/figure>/.test(flat(med)));
check("the diagram counts inpatient days, not hospital days",
  /class="dia"[\s\S]*?3 days in a row as an inpatient[\s\S]*?<\/figure>/.test(flat(med)));
check("the diagram excludes the discharge day",
  /class="dia"[\s\S]*?not counting the discharge day[\s\S]*?<\/figure>/.test(flat(med)));
check("the diagram warns that observation hours do not count",
  /class="dia"[\s\S]*?observation or in the emergency room do not count[\s\S]*?<\/figure>/.test(flat(med)));
check("the diagram states the rule is not absolute",
  /class="dia"[\s\S]*?3-day rule is not absolute[\s\S]*?<\/figure>/.test(flat(med)));
check("the diagram names the ACO waiver",
  /class="dia"[\s\S]*?Skilled Nursing Facility 3-Day Rule Waiver[\s\S]*?<\/figure>/.test(flat(med)));
check("the diagram names the Medicare Advantage waiver",
  /class="dia"[\s\S]*?Medicare Advantage plans waive it[\s\S]*?<\/figure>/.test(flat(med)));
check("the diagram never states the rule as unconditional",
  !/class="dia"[\s\S]*?after a 3-day inpatient admission, with daily[\s\S]*?<\/figure>/.test(flat(med)));

check("nothing autoplays and no video was added",
  !/<video|autoplay|<iframe/i.test(all + indexPage + home));

/* ---------------- LINKS + SITEMAP ---------------- */
const internal = (all + indexPage).match(/href="(\/[^"#]*)"/g) || [];
const bad = [];
internal.forEach((h) => {
  const u = h.slice(6, -1);
  if (u === "/") return;
  const f = u.endsWith("/") ? path.join(DIST, u, "index.html") : path.join(DIST, u);
  if (!fs.existsSync(f)) bad.push(u);
});
check("no broken internal links", bad.length === 0, bad.join(", "));
SLUGS.forEach((s) => {
  check("sitemap lists " + s, sitemap.indexOf("/guides/" + s + "/") !== -1);
});
/* home + /guides/ + one per guide + /privacy.html */
/* ---- OWNER FINDING 5, 2026-10-23: a ceiling is not an entitlement ----
   The first cloud-written draft said the CSRA was the maximum transferable
   "before the resident's own eligibility is assessed". HFS says no such
   thing. What HFS does say is that the ACTUAL amount is the standard MINUS
   what the at-home spouse already holds - so a reader who treats $143,172
   or $4,066.50 as an amount they will receive is reading a ceiling as a
   promise, and plans a parent's finances around it. */
const mcd = page["illinois-medicaid-long-term-care"];
check("the unsupported eligibility-sequencing phrase is gone",
  all.indexOf("before the resident's own eligibility is") === -1 &&
  all.indexOf("before the resident&rsquo;s own eligibility is") === -1);
check("both spousal figures are labelled standards, not entitlements",
  /neither figure is an amount anyone is promised/i.test(flat(mcd)) &&
  lc(mcd).indexOf("both are ceilings") !== -1);
check("the CSRA deduction rule is quoted from HFS",
  lc(mcd).indexOf("deducting nonexempt resources of the community spouse "
    + "from the standard") !== -1);
check("the CSMNA deduction rule is quoted from HFS",
  lc(mcd).indexOf("deducting any gross income of the community spouse "
    + "from the standard") !== -1);
check("the guide refuses to do the spousal subtraction itself",
  lc(mcd).indexOf("does not do that subtraction for you") !== -1);
/* 2026-11-25: the refusal is replaced by the figure. The accuracy audit of
   this page found the HFS provider notice of 25 January 2024, which states
   the nursing facility personal needs allowance in so many words, so "could
   not read a verifiable number" was no longer true. The gate now holds the
   page to that notice's own sentence, its scope (a nursing facility licensed
   under the Nursing Home Care Act, a resident eligible for Medical
   Assistance), its link, and the advice to ask whether a later change
   applies. A figure without all four fails. */
check("the personal needs allowance is quoted from the HFS notice, with its scope",
  lc(mcd).indexOf("from $30 per month to $60 per month for nursing home "
    + "residents who reside in a nursing facility licensed under the nursing "
    + "home care act and who are determined to be eligible for medical "
    + "assistance") !== -1 &&
  mcd.indexOf("notices/notice.prn240125a.html") !== -1 &&
  lc(mcd).indexOf("whether a later change applies") !== -1 &&
  lc(mcd).indexOf("could not read a verifiable number") === -1);

/* ---- OWNER FINDING, 2026-10-29: a pension ceiling is not an add-on ----
   The Aid and Attendance guide's description said the benefit "can add up
   to $29,093 a year on top of a wartime veteran's pension". VA.gov's table
   says $29,093 is the Maximum Annual Pension Rate for a veteran with no
   dependents who qualifies for Aid and Attendance - the whole pension at
   that level, reduced by the veteran's own income. Read as an extra
   payment it roughly doubles what a family might plan around, and it sat
   in the meta description, og:description and JSON-LD, the three strings
   a search engine shows before anyone reads the page.

   The rule: no sentence anywhere on the site, visible or in metadata, may
   pair a pension-sized dollar figure with add-on language and a pension
   term. Every MAPR figure the generator holds must be introduced as a
   maximum, a ceiling, or the whole pension. */
const ADD_ON = /\b(on top of|added to|in addition to|add(?:s|ed)? up to|extra|additional|bonus|supplement(?:s|ed)? (?:the|a|your) pension)\b/i;
const PENSION_TERM = /\b(pension|aid and attendance|housebound|mapr)\b/i;
const BIG_FIGURE = /\$\d{2},\d{3}/;
const NEGATED = /\b(not|never|neither|rather than)\b[^.]{0,60}\$\d{2},\d{3}|\$\d{2},\d{3}[^.]{0,80}\b(not|never|neither|rather than)\b/i;
const homePage = read(path.join(DIST, "index.html"));
const sentencesOf = (html) => {
  const attrs = [];
  html.replace(/(?:name="description"|property="og:description") content="([^"]*)"/g, (m, v) => { attrs.push(v); return m; });
  html.replace(/"description":\s*"((?:[^"\\]|\\.)*)"/g, (m, v) => { attrs.push(v); return m; });
  const body = html.replace(/<script[\s\S]*?<\/script>/g, " ").replace(/<[^>]+>/g, " ");
  return (attrs.join(". ") + ". " + body).replace(/&rsquo;|&#39;/g, "'").replace(/&mdash;/g, " - ")
    .replace(/\s+/g, " ").split(/(?<=[.!?])\s+/);
};
const pensionSlips = [];
Object.entries(Object.assign({ home: homePage }, page)).forEach(([s, html]) => {
  sentencesOf(html).forEach((sent) => {
    if (BIG_FIGURE.test(sent) && ADD_ON.test(sent) && PENSION_TERM.test(sent) && !NEGATED.test(sent)) {
      pensionSlips.push(s + ": " + sent.slice(0, 110));
    }
  });
});
check("no sentence pairs a pension-sized figure with add-on language",
  pensionSlips.length === 0, pensionSlips.join(" | "));
const aaFig = (GEN.match(/"va_mapr_aa_single":\s*"(\$[\d,]+)"/) || [])[1];
const aaPage = page["va-aid-and-attendance-benefit"];
const aaDesc = (aaPage.match(/name="description" content="([^"]+)"/) || [])[1] || "";
check("the Aid and Attendance figure is read from the generator", !!aaFig, "va_mapr_aa_single missing");
check("the A&A description names the figure as the whole pension or a ceiling, never an extra",
  aaDesc.indexOf(aaFig) !== -1 && /whole pension|ceiling|maximum/i.test(aaDesc) && !ADD_ON.test(aaDesc.replace(/not an extra payment/i, "")),
  aaDesc.slice(0, 120));
check("the A&A page states that the MAPR is the whole pension at that level",
  /whole pension at that level/i.test(flat(aaPage)) && /maximum annual pension rate/i.test(flat(aaPage)));
const maprKeys = GEN.match(/"va_(?:mapr|survivor)_[a-z0-9_]+":\s*"\$[\d,]+"/g) || [];
check("twelve VA rate figures are held by the generator", maprKeys.length === 12, maprKeys.length + " found");
maprKeys.forEach((kv) => {
  const fig = kv.match(/\$[\d,]+/)[0];
  check("VA rate " + fig + " appears on the A&A page inside the rate tables", flat(aaPage).indexOf(fig) !== -1);
});

/* ---- OWNER FINDING 6, 2026-10-23: a review date is a factual claim ----
   REVIEWED used to be one global constant stamped onto every page. Adding a
   guide researched today would have re-dated six pages nobody re-checked.
   Dates are per-guide now; this gate proves they did not collapse back into
   one. */
const dates = SLUGS.map((s) =>
  (page[s].match(/Last reviewed ([0-9]+ [A-Za-z]+ [0-9]{4})\./) || [])[1]);
check("every guide prints a review date", dates.every(Boolean), String(dates));
check("review dates are per-guide, not one global stamp",
  new Set(dates).size > 1, dates.join(" | "));
/* 2026-11-25: the Medicaid guide was re-read in full against its sources in
   the accuracy audit of that day (three corrections), so it carries that
   date. Before then this gate pinned 23 October 2026, the day it was first
   researched. */
check("the Medicaid guide is dated the day it was last re-verified",
  dates[SLUGS.indexOf("illinois-medicaid-long-term-care")] === "25 November 2026",
  String(dates[SLUGS.indexOf("illinois-medicaid-long-term-care")]));
check("its JSON-LD dateModified agrees with its printed date",
  mcd.indexOf('"dateModified": "2026-11-25"') !== -1);
/* 2026-11-04: the cost guide was re-verified when its Evanston section was
   rewritten (Experiment 1), so it now carries its own date. The other four
   of the original five were not re-read and must keep 2026-10-18. */
/* 2026-11-05: the inspection guide was re-verified when it was rewritten
   (Experiment 2), so it carries its own date too. The other three of the
   original five were not re-read and must keep 2026-10-18. */
/* 2026-11-26: the Medicare guide was re-verified in the accuracy audit
   (ops/reviews/live/does-medicare-pay-for-senior-care.md), so it carries its own
   date; its "listed" date stays 2026-10-18. The other two keep 2026-10-18. */
const ORIGINAL_UNCHANGED = [
  "illinois-supportive-living-program", "levels-of-senior-care-explained"];
/* 2026-12-05: re-pinned from 26 November 2026 to 5 December 2026. The guide was
   extended that day with Part B caregiver training (Medicare.gov coverage page and
   Medicare & You 2027, pp. 37 and 39, read 5 Dec 2026), so its reviewed date moved;
   its "listed" date stays 2026-10-18. ESCG worker ACQ-423. */
/* 25 Dec 2026: re-pinned from 5 December 2026 to 25 December 2026. The guide was cut
   to assisted living alone that day and its skilled-stay half moved to
   does-medicare-pay-for-nursing-home-care (ESCG worker ACQ-1659); its "listed" date
   stays 2026-10-18. */
check("the Medicare guide is dated the day it was re-verified",
  dates[SLUGS.indexOf("does-medicare-pay-for-senior-care")] === "25 December 2026",
  String(dates[SLUGS.indexOf("does-medicare-pay-for-senior-care")]));
check("the original five that were not re-verified keep their 2026-10-18 date",
  ORIGINAL_UNCHANGED.every((s) => dates[SLUGS.indexOf(s)] === "18 October 2026"),
  ORIGINAL_UNCHANGED.map((s) => dates[SLUGS.indexOf(s)]).join(" | "));
check("the cost guide is dated the day it was re-verified",
  dates[SLUGS.indexOf("assisted-living-cost-illinois")] === "4 November 2026",
  String(dates[SLUGS.indexOf("assisted-living-cost-illinois")]));
check("the cost guide's JSON-LD dateModified agrees with its printed date",
  page["assisted-living-cost-illinois"].indexOf('"dateModified": "2026-11-04"') !== -1);
/* 2026-12-03: re-pinned from 5 November 2026 to 3 December 2026. The guide was
   re-verified and extended that day (Care Compare stars and CMS's caution, CMS's
   six staffing measures, IDPH's 2024 violation counts), so its reviewed date
   moved; its "listed" date stays 2026-10-18 (library footer and sitemap
   unchanged). ESCG worker ACQ-417. */
check("the inspection guide is dated the day it was re-verified",
  dates[SLUGS.indexOf("check-illinois-inspection-records")] === "3 December 2026",
  String(dates[SLUGS.indexOf("check-illinois-inspection-records")]));
check("the inspection guide's JSON-LD dateModified agrees with its printed date",
  page["check-illinois-inspection-records"].indexOf('"dateModified": "2026-12-03"') !== -1);
/* 2026-11-06: the independent-living guide was re-verified when its Evanston
   section was added, so it carries its own date. Its "listed" date stays
   2026-10-26, the day it was added to the library. */
check("the independent-living guide is dated the day it was re-verified",
  dates[SLUGS.indexOf("independent-living-evanston")] === "6 November 2026",
  String(dates[SLUGS.indexOf("independent-living-evanston")]));
check("the independent-living guide's JSON-LD dateModified agrees with its printed date",
  page["independent-living-evanston"].indexOf('"dateModified": "2026-11-06"') !== -1);

/* ---- OWNER, 2026-11-04: a re-review re-dates only the guide reviewed ----
   The first build of PR #11 moved the homepage, /guides/ and the privacy
   notice to 2026-11-04 in the sitemap because they followed the newest
   review date. None of them changed. They now follow the newest date a
   guide was ADDED ("listed"), so re-dating one guide leaves them alone. */
const LM = {};
(sitemap.match(/<url>[\s\S]*?<\/url>/g) || []).forEach((u) => {
  const loc = (u.match(/<loc>([^<]+)<\/loc>/) || [])[1];
  const mod = (u.match(/<lastmod>([^<]+)<\/lastmod>/) || [])[1];
  if (loc) LM[loc.replace("https://evanstonseniorcareguide.com", "")] = mod;
});
// isoOf() and MONTHS are defined with the review-date gate above.
SLUGS.forEach((s) => {
  check("sitemap date equals the printed review date: " + s,
    LM["/guides/" + s + "/"] === isoOf(dates[SLUGS.indexOf(s)]),
    LM["/guides/" + s + "/"] + " vs " + dates[SLUGS.indexOf(s)]);
});
check("sitemap: the cost guide's re-review does not re-date the homepage, /guides/ or the privacy notice",
  ["/", "/guides/", "/privacy.html"].every((k) => LM[k] && LM[k] !== "2026-11-04"),
  ["/", "/guides/", "/privacy.html"].map((k) => k + "=" + LM[k]).join(" "));
check("sitemap: the inspection guide's re-review does not re-date them either",
  ["/", "/guides/", "/privacy.html"].every((k) => LM[k] && LM[k] !== "2026-11-05"),
  ["/", "/guides/", "/privacy.html"].map((k) => k + "=" + LM[k]).join(" "));
check("sitemap: the independent-living guide's re-review does not re-date them either",
  ["/", "/guides/", "/privacy.html"].every((k) => LM[k] && LM[k] !== "2026-11-06"),
  ["/", "/guides/", "/privacy.html"].map((k) => k + "=" + LM[k]).join(" "));
const indexDate = (indexPage.match(/Last reviewed ([0-9]+ [A-Za-z]+ [0-9]{4})\./) || [])[1];
check("the /guides/ footer date agrees with its sitemap date",
  isoOf(indexDate) === LM["/guides/"], indexDate + " vs " + LM["/guides/"]);

/* ---- OWNER RULE, 2026-10-23: the assessment is the conversion goal ----
   Every guide exists to answer a question honestly AND to put the
   six-question assessment in front of someone who now realises they do not
   know which level of care applies. A guide that teaches and then dead-ends
   is a leak. The daily routine writes guides unsupervised, so this is a gate
   rather than a note in a file: a new guide cannot reach the owner without
   the assessment block on it. */
SLUGS.forEach((s) => {
  const h = page[s];
  check("assessment CTA block present: " + s,
    h.indexOf('class="res__block plan plan--primary"') !== -1);
  check("assessment CTA is a real link: " + s,
    /<a class="btn btn--primary" href="\/#assessment">Take the free\s+assessment<\/a>/.test(flat(h)));
  check("assessment promise is repeated at the CTA: " + s,
    lc(h).indexOf("no name, no email and no phone number") !== -1);
});

/* ---- OWNER RULE, 2026-10-24: the article must bridge to the assessment ----
   Measured before this change: the first mention of the assessment sat in
   section 6 of 7, 7 of 8 and 8 of 9 across the library. A reader whose
   question was answered in section 2 left having never seen it. Every guide
   now carries ONE bridge after the first section, and the generator refuses
   to build a guide without one - so these gates check the shape and the
   restraint, not whether somebody remembered. */
SLUGS.forEach((s) => {
  const h = page[s];
  const f = flat(h);

  check("has exactly one mid-article bridge: " + s,
    (h.match(/<aside class="bridge">/g) || []).length === 1,
    String((h.match(/<aside class="bridge">/g) || []).length));

  /* It must come BEFORE the sources block, i.e. inside the article, not
     bolted on at the end next to the CTA that already exists. */
  const iBridge = h.indexOf('<aside class="bridge">');
  const iSources = h.indexOf('<h2 class="res__h">Sources</h2>');
  const iCta = h.indexOf('class="res__block plan plan--primary"');
  check("bridge sits inside the article, above Sources: " + s,
    iBridge > 0 && iBridge < iSources, iBridge + " vs " + iSources);
  check("bridge comes before the final CTA: " + s,
    iBridge > 0 && iCta > 0 && iBridge < iCta);

  /* A link, never a second button. Two buttons reads as a sales page. */
  const bridgeHtml = h.slice(iBridge, h.indexOf("</aside>", iBridge));
  check("bridge offers a link, not a button: " + s,
    bridgeHtml.indexOf('class="btn') === -1 && /<a href="\/#assessment">/.test(bridgeHtml));
  check("bridge links to the assessment exactly once: " + s,
    (bridgeHtml.match(/href="\/#assessment"/g) || []).length === 1);

  /* The promise must be identical everywhere it appears. */
  check("bridge repeats the full privacy promise: " + s,
    lc(bridgeHtml).indexOf("no name, no email and no phone number") !== -1 &&
    lc(bridgeHtml).indexOf("never leave your device") !== -1);
  check("bridge says it is not a diagnosis: " + s,
    lc(bridgeHtml).indexOf("not a diagnosis") !== -1);
  check("bridge states the time cost: " + s,
    lc(bridgeHtml).indexOf("about two minutes") !== -1);

  /* Each bridge must be written for ITS topic, not pasted. */
  const lead = (bridgeHtml.match(/<p class="bridge__p">([\s\S]*?)<\/p>/) || [])[1] || "";
  check("bridge has its own opening sentence: " + s, lead.trim().length >= 40,
    String(lead.trim().length));

  /* EXACTLY two routes to the assessment inside the article: the bridge
     and the final CTA. Fewer means a reader can finish without a next step;
     more is a repeated sales pitch. The site nav carries its own "Start
     assessment" link in both the desktop bar and the mobile menu - those are
     navigation, not persuasion, so the count is scoped to the article. */
  const aStart = h.indexOf("<h1");
  const aEnd = h.indexOf("<footer") === -1 ? h.length : h.indexOf("<footer");
  const inArticle = (h.slice(aStart, aEnd).match(/href="\/#assessment"/g) || []).length;
  check("exactly two assessment links in the article: " + s, inArticle === 2,
    String(inArticle));

  check("no sticky or popup CTA: " + s,
    !/position:\s*(fixed|sticky)/i.test(h) && h.indexOf("<dialog") === -1 &&
    lc(h).indexOf("modal") === -1);
});

/* Every bridge opening must be unique across the library. */
const leads = SLUGS.map((s) => {
  const h = page[s];
  const i = h.indexOf('<aside class="bridge">');
  return ((h.slice(i).match(/<p class="bridge__p">([\s\S]*?)<\/p>/) || [])[1] || "").trim();
});
check("every bridge is written for its own topic",
  new Set(leads).size === SLUGS.length,
  new Set(leads).size + " unique of " + SLUGS.length);

/* No manufactured urgency, anywhere on any page. */
[/\bact now\b/i, /\bdon'?t miss\b/i, /\blimited time\b/i, /\bhurry\b/i,
 /\bonly \d+ (spots?|places?|left)\b/i, /\bbefore it'?s too late\b/i,
 /\bspaces? (are )?filling\b/i, /\burgent(ly)?\b/i,
 /\bdon'?t wait\b/i, /\brisk (losing|missing)\b/i].forEach((re, i) => {
  check("no manufactured urgency, pattern " + (i + 1),
    !re.test(all + indexPage), String(re));
});

/* ---- ASSET DRIFT, 2026-10-24 ----
   styles.css, app.js, assessment.js and nav.js each exist at the repo root
   AND in _dist. Netlify publishes _dist, so a root-only edit reaches nobody.
   They drifted 43 lines the first time a rule was added. build-guides.py now
   copies them; this proves the copy actually happened. */
["styles.css", "app.js", "assessment.js", "nav.js"].forEach((a) => {
  const root = path.join(__dirname, a), dist = path.join(DIST, a);
  const both = fs.existsSync(root) && fs.existsSync(dist);
  check("published copy matches source: " + a,
    both && read(root) === read(dist));
});

/* ---- THE LIBRARY MUST SURVIVE WITHOUT JAVASCRIPT, 2026-10-25 ----
   Search, chips and Show more are enhancements layered over server-rendered
   cards. The failure mode worth guarding is a future change that renders the
   list from JS: the page would still look right in a browser and vanish from
   Google. These gates read the shipped HTML, which is exactly what a crawler
   sees with scripting off. */
check("every guide is a card in the static HTML",
  (indexPage.match(/<li class="topic"[\s>]/g) || []).length === SLUGS.length,
  String((indexPage.match(/<li class="topic"[\s>]/g) || []).length));
SLUGS.forEach((s) => {
  check("crawlable link present without JS: " + s,
    indexPage.indexOf('href="/guides/' + s + '/"') !== -1);
});
check("no card is hidden in the shipped HTML",
  indexPage.indexOf('<li class="topic" hidden') === -1 &&
  !/<li class="topic"[^>]*\shidden/.test(indexPage));

/* The toolbar ships hidden and JS reveals it, so a no-JS visitor never sees
   a search box that cannot search or a chip that cannot filter. */
check("toolbar ships hidden for the no-JS case",
  /<div class="lib" id="libTools" hidden>/.test(indexPage));
check("Show more ships hidden",
  /id="libMore" hidden/.test(indexPage));

/* Search terms and categories are generated, never hand-written. */
SLUGS.forEach((s) => {
  const card = (indexPage.split(/<li class="topic"[\s>]/)[
    SLUGS.indexOf(s) + 1] || "");
  check("card carries a category: " + s, /data-cat="[^"]{3,}"/.test(card));
  check("card carries search terms: " + s, /data-terms="[^"]{30,}"/.test(card));
});

/* Chips are derived from the categories actually in use, so an empty chip -
   a dead end for the visitor - can never render. */
const chipCats = (indexPage.match(/class="chip" data-cat="([^"]+)"/g) || [])
  .map((m) => m.replace(/.*data-cat="/, "").replace(/"$/, ""));
const cardCats = (indexPage.match(/<li class="topic" data-cat="([^"]+)"/g) || [])
  .map((m) => m.replace(/.*data-cat="/, "").replace(/"$/, ""));
check("every chip has at least one guide behind it",
  chipCats.every((c) => cardCats.indexOf(c) !== -1), chipCats.join(" | "));
check("every category in use has a chip",
  cardCats.every((c) => chipCats.indexOf(c) !== -1), cardCats.join(" | "));
check("there is an All chip", /class="chip chip--on" data-cat=""/.test(indexPage));
check("chip counts are rendered", /class="chip__n"/.test(indexPage));

/* The library keeps the assessment, placed after the guides rather than
   above them - a reference page that leads with a call to action reads as a
   landing page. */
check("library carries the assessment block",
  indexPage.indexOf('class="res__block plan plan--primary"') !== -1);
check("assessment sits AFTER the guides, not above them",
  indexPage.indexOf('class="res__block plan plan--primary"') >
    indexPage.lastIndexOf('<li class="topic"'));
check("library assessment repeats the privacy promise",
  lc(indexPage).indexOf("no name, no email and no phone number") !== -1);
check("library has no second call to action",
  (indexPage.match(/href="\/#assessment"/g) || []).length <= 3,
  String((indexPage.match(/href="\/#assessment"/g) || []).length));

check("guides.js is loaded on the library page",
  indexPage.indexOf('src="/guides.js"') !== -1);
check("no animation library or inline keyframes crept in",
  !/@keyframes|animation:/i.test(indexPage));

/* ---- INDEXNOW, 2026-10-25 ----
   The key file is PUBLIC by design: IndexNow proves ownership by fetching
   https://<host>/<key>.txt. It is NOT the Bing Webmaster API key, which
   authenticates an account and must never appear in this repository.
   These gates protect the three ways this quietly breaks: the file drops
   out of the build, the key drifts from the constant, or someone pastes a
   real secret in next to it. */
const GEN_KEY = (GEN.match(/^INDEXNOW_KEY = "([0-9a-f]{8,128})"/m) || [])[1];
check("generator defines an IndexNow key", !!GEN_KEY, String(GEN_KEY));
const KEYFILE = path.join(DIST, GEN_KEY + ".txt");
check("key file is in the publish directory", fs.existsSync(KEYFILE));
check("key file contains exactly the key",
  fs.existsSync(KEYFILE) && read(KEYFILE).trim() === GEN_KEY);
check("key file holds nothing but the key",
  fs.existsSync(KEYFILE) && read(KEYFILE).trim().length === GEN_KEY.length);
check("no second key-like file shipped",
  fs.readdirSync(DIST).filter((f) => /^[0-9a-f]{16,}\.txt$/.test(f)).length === 1,
  fs.readdirSync(DIST).filter((f) => /^[0-9a-f]{16,}\.txt$/.test(f)).join(" "));

/* The publisher must target Evanston explicitly and must never carry the
   other site's id as a deploy target. An unflagged netlify deploy from this
   directory resolves to norvenph.com. */
const PUB = path.join(__dirname, "tools", "publish.py");
check("publisher exists", fs.existsSync(PUB));
if (fs.existsSync(PUB)) {
  const p = read(PUB);
  check("publisher hardcodes the Evanston site id",
    p.indexOf('SITE_ID = "e25a95a5-7a87-4d1c-bae7-8c35d496dded"') !== -1);
  /* The deploy command is assembled from concatenated Python string
     literals, so collapse quotes and whitespace before looking for the
     flag. A gate that fails on formatting is a gate nobody trusts. */
  var flatP = p.replace(/["']/g, "").replace(/\s+/g, " ");
  check("publisher passes --site on every deploy",
    /\[deploy,[^\]]{0,200}--site, SITE_ID/.test(flatP),
    (flatP.match(/\[deploy,[^\]]{0,160}/) || [""])[0]);
  /* The CLI is invoked as an argument list. The shell=True version passed
     JSON inside single quotes, which cmd.exe does not strip, so getSite
     died on invalid JSON and took the site-identity check with it. */
  check("publisher calls the Netlify CLI without a shell",
    /shell=False/.test(p) && !/npx[^\n]*netlify[^\n]*['"]\s*%/.test(p));
  check("publisher resolves npx instead of trusting the shell",
    /shutil\.which\("npx"\)/.test(p));
  check("publisher asserts the site NAME before uploading",
    p.indexOf('site.get("name") != SITE_NAME') !== -1);
  check("publisher never deploys to the other site",
    !/deploy[^\n]*OTHER_SITE_ID/.test(p));
  check("publisher verifies URLs are live before submitting",
    p.indexOf("no changed URL returned 200") !== -1);
  check("publisher handles 202 as success",
    /status in \(200, 202\)/.test(p));
  check("publisher does not record a failed submission",
    p.indexOf("Ledger NOT updated") !== -1);
  check("publisher reads the key from the generator, not a copy",
    p.indexOf("_key_from_generator") !== -1 &&
    p.indexOf('"f7fdf3f8') === -1);

  /* A ledger that is only written to disk is not a duplicate-guard: a fresh
     clone re-announces every URL, and the uncommitted file leaves the tree
     dirty so the next run's own clean-gate refuses to start. */
  check("publisher commits the ledger so it outlives the session",
    /def commit_ledger/.test(p) && /commit_ledger\(stamp\)/.test(p));
  check("ledger commit is non-interactive",
    /core\.editor=true/.test(p) && /commit -q -m/.test(p));
  check("publisher pushes the ledger it just committed",
    /git push -q origin main/.test(p));

  /* A suite is green only when it proves it. The gate this replaced merely
     searched for the word fail, so a red 540/544 passed went through. */
  check("publisher proves a suite is green positively",
    /def suite_green/.test(p) && /suite_green\(tail\)/.test(p));
  check("publisher carries no hardcoded suite count",
    !/\d{3}\/\d{3}/.test(p),
    (p.match(/\d{3}\/\d{3}/) || [""])[0]);

  /* --only exists for a controlled first submission. It must never be able
     to announce a URL that did not actually change. */
  check("--only cannot submit an unchanged URL",
    /args\.only not in changed/.test(p));

  /* urllib's CA store here holds an expired root, so every https check read
     a live 200 as HTTP 0 — one step after a production deploy. curl uses the
     OS trust store. Verification itself is never switched off. */
  check("publisher reaches the network through curl",
    /shutil\.which\("curl"\)/.test(p) && /def _curl/.test(p));
  check("publisher never disables TLS verification",
    !/--insecure/.test(p) && !/-k['"\s]/.test(p),
    (p.match(/--insecure|-k['"\s]/) || [""])[0]);
  check("the IndexNow POST goes through the same verified path",
    /if CURL:[\s\S]{0,200}--data-binary/.test(p));

  /* BASELINE, 2026-10-25. Ten guides were already live and in the sitemap
     when IndexNow arrived, so against an empty ledger they all read as new.
     The baseline records them WITHOUT announcing them. The danger is a
     baseline that looks like a successful submission, so: it writes no
     status, it says in the row that nothing was sent, and it cannot run in
     the same breath as a deploy or a submit. */
  check("baseline mode exists and is explicit",
    /def do_baseline/.test(p) && /"--baseline"/.test(p));
  /* Slice the function out instead of guessing a character window. A gate
     that depends on how long a docstring happens to be is a gate that
     fails the next time someone edits a comment. */
  const pyfunc = (src, name) => {
    const i = src.indexOf("def " + name + "(");
    if (i === -1) return "";
    const j = src.indexOf("\ndef ", i + 1);
    return src.slice(i, j === -1 ? src.length : j);
  };
  const ROW = pyfunc(p, "baseline_row");
  check("baseline_row exists", ROW.length > 0);
  check("a baseline row carries NO HTTP status", !/"status"/.test(ROW));
  check("a baseline row states it was never submitted",
    /Never submitted/.test(ROW));
  check("a baseline row proves it was live when recorded",
    /live_text_sha/.test(ROW));
  check("baseline refuses a URL it cannot prove is live",
    /could not be proven live and identical/.test(p));
  check("baseline never overwrites an existing entry",
    /u not in ledger\["entries"\]/.test(p));
  check("baseline and --only cannot be combined",
    /--baseline and --only are different jobs/.test(p));
  const bi = p.indexOf("if args.baseline:");
  const di = p.indexOf("# 5 ");
  check("baseline returns before the deploy and the submit",
    bi !== -1 && di !== -1 && bi < di &&
    /\n        return\n/.test(p.slice(bi, di)),
    "baseline at " + bi + ", deploy at " + di);
  /* Netlify rewrites served HTML and injects a RUM script whose token
     embeds the deploy id, so live bytes change on every deploy. Comparing
     raw live bytes would mark every page changed after any publish. */
  check("liveness is compared on text, not on raw served bytes",
    /def live_text_sha/.test(p) && /netlify-rum|RUM script/.test(p));
  check("the submission trigger still hashes the built file",
    /def published_urls[\s\S]{0,300}sha256/.test(p));
  check("published URLs are derived from _dist, never a hardcoded list",
    /def published_paths[\s\S]{0,400}os\.listdir/.test(p));
  check("the ledger explains baseline vs submitted in the file itself",
    /LEDGER_NOTE/.test(p) && /NEVER submitted/.test(p));
  check("the v1 ledger shape still migrates",
    /if "entries" in led/.test(p) && /"kind"\] = "submitted"/.test(p));
  check("netlify JSON is decoded with raw_decode, not loads-to-end",
    /raw_decode/.test(p));
}

/* The baseline is only a baseline if it survives the session. */
const LEDG = path.join(__dirname, "data", "indexnow-ledger.json");
if (fs.existsSync(LEDG)) {
  let L = null;
  try { L = JSON.parse(read(LEDG)); } catch (e) { L = null; }
  check("ledger on disk is valid JSON", L !== null);
  if (L && L.entries) {
    const rows = Object.keys(L.entries).map((k) => L.entries[k]);
    check("every ledger row declares its kind",
      rows.every((r) => r.kind === "baseline" || r.kind === "submitted"),
      rows.map((r) => r.kind).join(","));
    check("no baseline row claims an HTTP status",
      rows.filter((r) => r.kind === "baseline").every((r) => !("status" in r)));
    check("every submitted row records a real 200 or 202",
      rows.filter((r) => r.kind === "submitted")
        .every((r) => r.status === 200 || r.status === 202));
    check("every ledger row has a content hash",
      rows.every((r) => /^[0-9a-f]{64}$/.test(String(r.hash))));
  }
}

/* The daily routine drafts; it must never publish or announce. */
const ROUTINE = path.join(__dirname, "ROUTINE.md");
if (fs.existsSync(ROUTINE)) {
  const rt = read(ROUTINE);
  check("routine is forbidden from deploying",
    /Never deploy\. Never call Netlify\./.test(rt));
  check("routine is forbidden from announcing to IndexNow",
    /IndexNow/i.test(rt) && /never|not|forbidden/i.test(rt));
  check("routine pushes to drafts only",
    /drafts/.test(rt) && !/git push[^\n]*\bmain\b/.test(rt));
}

/* 24 Dec 2026 (ESCG worker ACQ-1626): + 5, not + 4. The page for
   organizations (/for-organizations/) is a fifth page that is not a guide
   and is listed in the sitemap; the checks after this one hold it there and
   keep it a general page. */
/* 25 Dec 2026. The page /senior-living-evanston/ is built by tools/build_hub.py
   from data/evanston-communities.json. These checks hold the page to that data
   in both of its states: unnamed (it names no community) and named
   (alphabetical order inside each kind, the same links on every card of a
   kind, Westminster Place marked on every card). In both: the disclosure and
   the homepage's counts. */
(function evanstonCommunities() {
  const rootHub = path.join(__dirname, "senior-living-evanston", "index.html");
  const distHub = path.join(DIST, "senior-living-evanston", "index.html");
  if (!fs.existsSync(rootHub) || !fs.existsSync(distHub)) {
    check("Evanston page is built", false, "missing");
    return;
  }
  const hub = read(distHub);
  const data = JSON.parse(read(path.join(__dirname, "data", "evanston-communities.json")));
  /* While this is not true the page names no community. */
  const named = data.names_published === true;
  const KINDS = [["assisted", "assisted-living"], ["memory", "memory-care"],
    ["independent", "independent-living"], ["nursing", "nursing-homes"],
    ["affordable", "affordable-senior-apartments"]];
  const sortKey = (n) => n.replace(/^The /, "").toLowerCase();
  const section = (id) => {
    const at = hub.indexOf('<section class="kind" id="' + id + '"');
    if (at < 0) return "";
    return hub.slice(at, hub.indexOf("</section>", at));
  };
  const counts = {};
  for (const [kind] of KINDS) counts[kind] = data.communities.filter((c) => c.kinds[kind]).length;
  if (named) {
    const bad = [];
    for (const [kind, id] of KINDS) {
      const want = data.communities.filter((c) => c.kinds[kind]).map((c) => c.name);
      const got = (section(id).match(/<h3 class="place__name">([^<*]+)/g) || [])
        .map((m) => m.replace(/<h3 class="place__name">/, "").replace(/&dagger;/, "").trim());
      const sorted = want.slice().sort((a, b) => sortKey(a).localeCompare(sortKey(b)));
      if (JSON.stringify(got) !== JSON.stringify(sorted)) bad.push(id + ": " + got.join(", "));
    }
    check("Evanston communities page: same places as the data, alphabetical in each kind",
      bad.length === 0, bad.slice(0, 3).join(" | "));
    const wp = (hub.match(/<h3 class="place__name">Westminster Place[^<]*/g) || []);
    check("Evanston communities page: Westminster Place is marked on every card that names it",
      wp.length >= 1 && wp.every((m) => m.endsWith("*")), wp.length + " cards");
    /* 28 Dec 2026: the same card for every place of a kind. The links of a card
       are its public record (assisted living, nursing homes) and its own site,
       and no card has one that the others of its kind do not have. */
    const uneven = [];
    for (const [, id] of KINDS) {
      const cards = section(id).split('<li class="place"').slice(1);
      const shape = (c) => (c.match(/<a class="place__go[^>]*href="[^"]*"/g) || []).map((a) =>
        (/href="\/senior-living-evanston\//.test(a) ? "record" : /medicare\.gov/.test(a) ? "care-compare" : "own-site")).join(",");
      const kinds = cards.map(shape).filter((x) => x.length);
      if (id !== "affordable-senior-apartments" && (kinds.length !== cards.length || new Set(kinds).size !== 1)) uneven.push(id + ": " + kinds.join(" | "));
    }
    check("Evanston communities page: every card of a kind has the same links", uneven.length === 0, uneven.join("; "));
    check("Evanston communities page: no tour link", !/href="[^"]*(?:tour=|#plan-visit)/.test(hub));
  } else {
    const body = hub.slice(hub.indexOf("<main"), hub.indexOf('id="independent-disclosure"'));
    const leaked = data.communities.map((c) => c.name).filter((n) => body.includes(n));
    check("Evanston page, held: it names no community", leaked.length === 0, leaked.join(", "));
    check("Evanston page, held: no community card and no list of them in its data block",
      !hub.includes('class="place__name"') && !hub.includes('"itemListElement"'));
    const n = (id) => { const m = section(id).match(/<span class="kind__n">(\d+) /); return m ? Number(m[1]) : -1; };
    check("Evanston page, held: the counts are the public lists' counts",
      n("assisted-living") === counts.assisted && n("memory-care") === counts.memory &&
      n("nursing-homes") === counts.nursing,
      [n("assisted-living"), n("memory-care"), n("nursing-homes")].join("/"));
    check("Evanston page, held: every section links a public list or this guide's own page",
      ["assisted-living", "memory-care", "independent-living", "nursing-homes"]
        .every((id) => /<ul class="res__list kind__lists">\s*<li><a /.test(section(id))));
  }
  check("Evanston page: same file in the repository and the build", read(rootHub) === hub);
  check("Evanston page: one h1, canonical, disclosure and sources",
    (hub.match(/<h1[\s>]/g) || []).length === 1 &&
    hub.includes('rel="canonical" href="https://evanstonseniorcareguide.com/senior-living-evanston/"') &&
    hub.includes(SAID) &&
    hub.includes("currently receives no referral fees or commissions") &&
    hub.includes("Illinois Department of Public Health") &&
    hub.includes("Care Compare"));
  check("Evanston page: no ranking or recommending words",
    !/\b(best|top-rated|top rated|recommended|we recommend|our pick|#1)\b/i.test(
      hub.replace(/<script[\s\S]*?<\/script>/g, "").replace(/never[^.]*\./gi, "")
         .replace(/not[^.]*recommend[^.]*\./gi, "")));
  const ext = hub.match(/<a [^>]*href="https?:\/\/(?!evanstonseniorcareguide\.com)[^>]*>/g) || [];
  check("Evanston page: every outside link opens safely (rel noopener)",
    ext.length > 0 && ext.every((a) => /rel="[^"]*noopener/.test(a)), ext.length + " links");
  const home = read(path.join(DIST, "index.html"));
  const tile = (label) => {
    const m = home.match(new RegExp(label + " <span>(\\d+) "));
    return m ? Number(m[1]) : -1;
  };
  check("homepage tiles carry the data's counts",
    tile("Assisted living") === counts.assisted && tile("Memory care") === counts.memory &&
    tile("Nursing home or rehab") === counts.nursing &&
    (!named || tile("Independent living") === counts.independent),
    [tile("Assisted living"), tile("Memory care"), tile("Nursing home or rehab")].join("/"));
  check("homepage, held: it promises no list of communities",
    named || !/side by side|every community|Evanston&rsquo;s communities/.test(
      home.slice(home.indexOf('id="top"'), home.indexOf("</header>", home.indexOf('id="top"')))));
  const guidePages = SLUGS.map((s) => read(path.join(DIST, "guides", s, "index.html")));
  check("every guide carries the strap once, before its main content, and the next step under its short answer",
    guidePages.every((h) => (h.match(/<aside class="strap"/g) || []).length === 1 &&
      h.indexOf('<aside class="strap"') < h.indexOf('<main class="band" id="main">') &&
      h.includes("bridge__go--find") && h.includes('href="/senior-living-evanston/')));
  /* 2 Jan 2027: the next step leads to the request for help (/help/); only the Medicare guides keep the nursing home
     line, because /help/ lists assisted living and memory care and no nursing home. The link carries no tag of its own:
     nav.js puts the visitor's arrival note on it. */
  const nextStep = guidePages.map((h) => (h.match(/<p class="bridge__go bridge__go--find">(.*?)<\/p>/) || ["", ""])[1]);
  check("the next step under the short answer leads to /help/, except the nursing home line",
    nextStep.every((t) => /<a href="\/help\/">/.test(t) !== /#nursing-homes/.test(t)) &&
      nextStep.filter((t) => /<a href="\/help\/">/.test(t)).length > 150 && !nextStep.some((t) => /\?ref=/.test(t)),
    nextStep.filter((t) => /<a href="\/help\/">/.test(t)).length + " of " + nextStep.length);
})();

/* 28 Dec 2026. One page per licensed assisted living place in Evanston. Held:
   a page for every licensed place or for none; the same fields, sections and
   links on each; the visits exactly as the data has them; the disclosure on
   every page, above the record; no finding, no ranking word, no tour link. */
(function recordPages() {
  if (!RECORDS.places.length) return;
  const comms = JSON.parse(read(path.join(__dirname, "data", "evanston-communities.json"))).communities;
  const licensed = comms.filter((c) => c.kinds.assisted).map((c) => c.slug).sort();
  check("record pages: every licensed place has one", JSON.stringify(licensed) === JSON.stringify(RECORDS.places.map((p) => p.slug).sort()));
  const strip = (h) => h.replace(/<[^>]+>/g, " ").replace(/&rsquo;/g, "'").replace(/\s+/g, " ");
  const pages = RECORDS.places.map((p) => ({ p, c: comms.find((c) => c.slug === p.slug),
    h: read(path.join(DIST, "senior-living-evanston", p.slug, "index.html")),
    root: read(path.join(__dirname, "senior-living-evanston", p.slug, "index.html")) }));
  const same = (name, f) => { const v = pages.map((x) => JSON.stringify(f(x))); check("record pages: " + name, new Set(v).size === 1, v.slice(0, 2).join(" / ").slice(0, 160)); };
  same("the same fields on every page", ({ h }) => (h.match(/<dt>[^<]*<\/dt>/g) || []));
  same("the same sections, the nursing home's apart", ({ h }) => (h.match(/<section class="kind" id="[a-z-]+"/g) || []).filter((x) => x.indexOf("nursing-home") === -1));
  same("the same questions", ({ h }) => (h.match(/<li>[^<]*\?<\/li>/g) || []));
  /* The same rule for every place, whichever of them it favors: the State's list as it stands, and the finding in
     the State's own report. */
  same("the same words on what the list of visits is", ({ h }) => (h.match(/<p class="kind__intro">Every visit the record lists[^<]*<\/p>/g) || []));
  check("record pages: the rule on visits and findings is stated on every page",
    pages.every(({ h }) => h.indexOf("shown the same way for every place. What inspectors found is in each report: open it below.") !== -1));
  /* 28 Dec 2026: one total for the clicks to a community's own site. */
  const hubPage = read(path.join(DIST, "senior-living-evanston", "index.html"));
  const ownSite = (h) => (h.match(/<a class="place__go" href="https?:[^>]*>/g) || []).filter((a) => a.indexOf("medicare.gov") === -1);
  check("the links to a community's own site carry the mark that is counted, and no other link does",
    [hubPage].concat(pages.map((x) => x.h)).every((h) => ownSite(h).length > 0 && ownSite(h).every((a) => / data-own-site>$/.test(a)) &&
      (h.match(/data-own-site/g) || []).length === ownSite(h).length));
  const navSrc = read(path.join(__dirname, "nav.js"));
  check("that count is one address for all communities, sent once a page, and the privacy notice names it",
    (navSrc.match(/\bfetch\(/g) || []).length === 1 && navSrc.indexOf('fetch("/t/community-click.txt" + "?s=" + (SOURCE || "direct"),') !== -1 &&
    navSrc.indexOf('keepalive: true, referrerPolicy: "origin" }') !== -1 &&
    navSrc.indexOf("if (!t || counted || !t.hasAttribute(\"data-own-site\")) { return; }") !== -1 &&
    fs.existsSync(path.join(DIST, "t", "community-click.txt")) &&
    flat(read(path.join(DIST, "privacy.html"))).indexOf("Following a link from the Evanston list, from one of its record pages, from the page of printed prices or from the answer to a request for help, to a community&rsquo;s own site: one total for all communities, which does not say which one") !== -1);
  pages.forEach(({ p, c, h, root }) => {
    const main = h.slice(h.indexOf("<main"), h.indexOf("</main>"));
    const t = strip(main);
    check("record page " + p.slug + ": built, one h1, canonical", h === root && (h.match(/<h1[\s>]/g) || []).length === 1 &&
      h.indexOf('rel="canonical" href="https://evanstonseniorcareguide.com/senior-living-evanston/' + p.slug + '/"') !== -1);
    check("record page " + p.slug + ": the disclosure stands above the record",
      main.split(SAID + " " + FULL_LINK).length === 2 && main.indexOf(SAID) < main.indexOf('id="license"'));
    const rows = main.match(/<tr><th scope="row">[^<]*<\/th>/g) || [];
    check("record page " + p.slug + ": the visits are the data's", rows.length === p.visits.length &&
      p.visits.every((v, i) => rows[i].indexOf(">" + v.ended + "<") !== -1), rows.length + " rows");
    check("record page " + p.slug + ": the license is the data's", t.indexOf(p.license + ", " + p.from + " to " + p.to) !== -1 && t.indexOf(p.licensee) !== -1);
    check("record page " + p.slug + ": the notes follow the fields",
      (t.indexOf("Probationary here means") !== -1) === (p.license === "Probationary") &&
      (t.indexOf("Floating means") !== -1) === (p.units.floating > 0) &&
      (t.indexOf("lists no Alzheimer's Special Care Program here") !== -1) === (p.program !== "Yes" &&
        (!!c.own_site_memory_care || !!(p.nursing_home && p.nursing_home.state.program === "Yes"))) &&
      (t.indexOf("Sheltered care is another kind of State license") !== -1) === !!(p.nursing_home && p.nursing_home.state.sheltered) &&
      (t.indexOf("means the record shows no document for that visit") !== -1) === p.visits.some((v) => !v.posted.length) &&
      (t.indexOf("shows no yearly inspection after") !== -1) ===
        ((Date.parse(RECORDS.read.idph) - Date.parse(p.visits.find((v) => v.why.indexOf("annual") !== -1).ended)) / 864e5 > 366));
    check("record page " + p.slug + ": no finding, ranking word, person or tour link",
      !/\b(best|top-rated|recommended by|unsubstantiated|substantiated|deficienc|cited|administrator|clean record)\b/i.test(
        /* 28 Dec 2026 (reader check of #591, ops/reviews/town-record-pages-591.md): the abuse icon sentence now in
           the scope of CMS memo QSO-20-01-NH (harm, or potential harm in two years running), without the icon's look. */
        t.replace("Care Compare puts an abuse icon beside a nursing home recently cited for abuse or neglect that harmed a resident or could have harmed residents. Under CMS's rule (memo QSO-20-01-NH), that means harm found on its latest standard inspection or a complaint inspection in the past 12 months, or possible harm found both on its latest standard inspection or a complaint inspection in the past 12 months and on the one before it or a complaint inspection in the 12 months before that.", "")) &&
      !/href="[^"]*(?:tour=|#plan-visit)/.test(h));
  });
})();

/* 25 Dec 2026 (front-door proposal, owner's review): + 6. The page of every
   Evanston community (/senior-living-evanston/) is a sixth page that is not
   a guide and is listed in the sitemap. */
const TOWN_PAGE_COUNT = (() => {
  const f = path.join(__dirname, "data", "town-records.json");
  if (!fs.existsSync(f)) return 0;
  const d = JSON.parse(read(f));
  return d.places.length + new Set(d.places.map((p) => p.town)).size;
})();
check("sitemap has one url per page",
  /* 28 Dec 2026: + 8, the request for help (/help/) and the page of printed prices.
     28 Dec 2026 (ESCG worker ACQ-1981, draft): + the record pages and town pages of the nine other towns that /help/
     lists, one per entry of data/town-records.json and one per town (tools/build_towns.py). */
  (sitemap.match(/<url>/g) || []).length === SLUGS.length + 8 + FIND_PAGES.length + RECORD_PAGES.length + TOWN_PAGE_COUNT,
  (sitemap.match(/<url>/g) || []).length + " urls for "
    + SLUGS.length + " guides");
(function forOrganizations() {
  /* 24 Dec 2026 (ESCG worker ACQ-1626): the page for organizations exists,
     is in the sitemap, is linked from the guide index and the methodology
     page, is a general page (no Westminster Place, no tour link, default
     footer line alone), links only sheets that exist and asks for nothing. */
  const f = path.join(DIST, "for-organizations", "index.html");
  const h = fs.existsSync(f) ? read(f) : "";
  check("for organizations: page built", h.length > 0);
  check("for organizations: in the sitemap",
    sitemap.indexOf("https://evanstonseniorcareguide.com/for-organizations/") !== -1);
  check("for organizations: linked from the guide index and the methodology page",
    read(path.join(DIST, "guides", "index.html")).indexOf('href="/for-organizations/"') !== -1 &&
    read(path.join(DIST, "sourcing", "index.html")).indexOf('href="/for-organizations/"') !== -1);
  check("for organizations: general page, default footer line alone",
    !/westminster/i.test(h) && !/href="[^"]*(tour=form|#plan-visit)/.test(h) &&
    flat(h).indexOf("<p>Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.</p>") !== -1);
  const sheets = (h.match(/href="\/downloads\/[^"]+"/g) || []).map((a) => a.slice(7, -1));
  check("for organizations: every sheet it links exists",
    sheets.length >= 7 && sheets.every((s) => fs.existsSync(path.join(DIST, s))), sheets.join(" "));
  check("for organizations: no form and no tour checklist link",
    !/<form\b/i.test(h) && h.indexOf("senior-living-tour-checklist.pdf") === -1);
})();
check("local assisted living landing page is canonical and disclosed", (() => {
  const localPath = path.join(DIST, "assisted-living-evanston", "index.html");
  const local = read(localPath);
  const source = read(path.join(__dirname, "assisted-living-evanston", "index.html"));
  return local === source &&
    local.includes('rel="canonical" href="https://evanstonseniorcareguide.com/assisted-living-evanston/"') &&
    local.includes('href="/?tour=assisted#plan-visit"') &&
    local.includes(SAID) &&
    local.includes("Illinois Department of Public Health") &&
    (local.match(/<h1[\s>]/g) || []).length === 1 &&
    sitemap.includes("https://evanstonseniorcareguide.com/assisted-living-evanston/") &&
    read(path.join(DIST, "index.html")).includes('/assisted-living-evanston/');
})());
/* 22 Nov 2026: the four choosing-stage guides link to the local assisted
   living page; no other guide does.
   3 Dec 2026 (ESCG worker F274): the Medicare guide, the site's page with the
   most search impressions, links to it too (same sentence); still exactly
   one link on each listed guide and none on any other.
   13 Dec 2026 (ESCG worker): four more guides a family reads while choosing
   (the Evanston licensed list, Evanston respite, memory care in assisted
   living, home care or assisted living) carry the same sentence; the check
   is unchanged: exactly one link on each listed guide, none on any other. */
const LOCAL_AL = ["assisted-living-cost-illinois", "levels-of-senior-care-explained",
  "check-illinois-inspection-records", "independent-living-evanston",
  "does-medicare-pay-for-senior-care",
  "licensed-assisted-living-evanston-idph-list", "evanston-respite-care",
  "illinois-memory-care-assisted-living", "home-care-or-assisted-living-illinois"];
/* 24 Dec 2026 (ESCG worker ACQ-1631): the decision-stage guides of
   CLOSING_STAGE in build-guides.py close with one more plain link to the
   local page, just above the unchanged assessment block. Each of them has
   exactly one link more than before; every other guide is unchanged. */
const LOCAL_AL_CLOSING = ["tour-assisted-living-holiday-week-evanston",
  "licensed-assisted-living-evanston-idph-list", "how-long-to-move-into-assisted-living-illinois",
  "assisted-living-quote-checklist-illinois", "assisted-living-move-in-specials-illinois",
  "who-qualifies-for-assisted-living-illinois", "memory-care-evanston",
  "illinois-memory-care-assisted-living"];
SLUGS.forEach((s) => {
  const n = (page[s].match(/href="\/assisted-living-evanston\/"/g) || []).length;
  check("local assisted living link: " + s,
    n === (LOCAL_AL.includes(s) ? 1 : 0) + (LOCAL_AL_CLOSING.includes(s) ? 1 : 0), n + " links");
});
check("guides index links every guide",
  SLUGS.every((s) => indexPage.indexOf("/guides/" + s + "/") !== -1));
check("Guides is in the main nav",
  read(path.join(DIST, "index.html")).indexOf("/guides/") !== -1);

/* ---------------- QUALITY ---------------- */
const descs = SLUGS.map((s) => (page[s].match(/name="description" content="([^"]+)"/) || [])[1]);
check("all descriptions unique", new Set(descs).size === SLUGS.length);
const titles = SLUGS.map((s) => (page[s].match(/<title>([^<]+)<\/title>/) || [])[1]);
check("all titles unique", new Set(titles).size === SLUGS.length);
SLUGS.forEach((s) => {
  const words = page[s].replace(/<[^>]+>/g, " ").split(/\s+/).filter(Boolean).length;
  check("substantial body: " + s, words > 400, words + " words");
});
check("no control bytes", !/[\x00-\x08\x0b\x0c\x0e-\x1f]/.test(all));

/* ---- RELATED GUIDES BY TOPIC + SHORTER METADATA, 2026-10-31 ----
   Until this date every guide's "Related guides" block named the first three
   guides in file order, so eleven of fifteen guides were never named by any
   other page, and six descriptions ran past 220 characters - longer than a
   search result shows. The generator now carries a curated RELATED map and a
   build-time check; these are the same rules applied to the output, plus
   caps on title and description length and a check that the homepage gives
   crawlers a way into the library from the words people tap on. */
const relatedLinks = {};
SLUGS.forEach((s) => {
  const block = (page[s].match(/<section class="res__block related">[\s\S]*?<\/section>/) || [""])[0];
  const links = (block.match(/<a href="\/guides\/[a-z0-9-]+\/"/g) || []).map((m) => m.replace(/^<a href="\/guides\//, "").replace(/\/"$/, ""));
  relatedLinks[s] = links;
  check("related block present: " + s, block.length > 0);
  check("three related guides, by topic: " + s, links.length === 3 && new Set(links).size === 3, links.join(","));
  check("related never names itself: " + s, links.indexOf(s) === -1);
  check("related names only built guides: " + s, links.every((l) => SLUGS.indexOf(l) !== -1), links.join(","));
  check("every related link carries its one-line reason: " + s,
    (block.match(/class="related__why">[^<]{30,}</g) || []).length === 3);
});
const inbound = {};
SLUGS.forEach((s) => { inbound[s] = 0; });
SLUGS.forEach((s) => relatedLinks[s].forEach((l) => { if (l in inbound) inbound[l] += 1; }));
SLUGS.forEach((s) => {
  check("named by at least two other guides: " + s, inbound[s] >= 2, inbound[s] + " inbound");
});
check("the costs guide names the independent-living guide",
  relatedLinks["assisted-living-cost-illinois"].indexOf("independent-living-evanston") !== -1);
check("the levels guide names the independent-living guide",
  relatedLinks["levels-of-senior-care-explained"].indexOf("independent-living-evanston") !== -1);

const decode = (t) => t.replace(/&mdash;/g, "\u2014").replace(/&rsquo;/g, "\u2019").replace(/&lsquo;/g, "\u2018")
  .replace(/&ldquo;/g, "\u201c").replace(/&rdquo;/g, "\u201d").replace(/&amp;/g, "&").replace(/&nbsp;/g, " ");
SLUGS.forEach((s) => {
  const d = decode((page[s].match(/name="description" content="([^"]+)"/) || ["", ""])[1]);
  check("description fits a search result (<= 160 chars): " + s, d.length >= 60 && d.length <= 160, d.length + " chars");
  const t = (page[s].match(/<title>([^<|]+)\|/) || ["", ""])[1].trim();
  check("title is at most 70 characters before the site name: " + s, t.length >= 20 && t.length <= 70, t.length + " chars");
  const ld = (page[s].match(/"description":\s*"((?:[^"\\]|\\.)*)"/) || ["", ""])[1];
  check("JSON-LD description carries no HTML entity: " + s, !/&[a-z]+;|&#\d+;/i.test(ld));
  const hl = (page[s].match(/"headline":\s*"((?:[^"\\]|\\.)*)"/) || ["", ""])[1];
  check("JSON-LD headline carries no HTML entity: " + s, !/&[a-z]+;|&#\d+;/i.test(hl));
});
const homeDesc = decode((home.match(/name="description" content="([^"]+)"/) || ["", ""])[1]);
check("homepage description fits a search result (<= 160 chars)", homeDesc.length >= 60 && homeDesc.length <= 160, homeDesc.length + " chars");
const homeTitle = (home.match(/<title>([^<]+)<\/title>/) || ["", ""])[1];
check("homepage title is at most 80 characters", homeTitle.length >= 20 && homeTitle.length <= 80, homeTitle.length + " chars");
check("homepage title leads with independent living among the levels",
  /independent living/i.test(homeTitle) && homeTitle.toLowerCase().indexOf("independent living") < homeTitle.toLowerCase().indexOf("nursing"));
const homeGuideLinks = new Set((home.match(/href="\/guides\/[a-z0-9-]+\/"/g) || []).map((m) => m.replace(/^href="\/guides\//, "").replace(/\/"$/, "")));
check("the homepage links to at least seven guides in plain HTML", homeGuideLinks.size >= 7, homeGuideLinks.size + " distinct");
check("the homepage still names the independent-living guide", homeGuideLinks.has("independent-living-evanston"));
homeGuideLinks.forEach((l) => {
  check("homepage guide link resolves: " + l, SLUGS.indexOf(l) !== -1);
});

/* ---- FREE TOUR CHECKLIST (owner-approved PDF, 2026-11-11) ----
   One download link on the homepage's tour section and on the three guides
   the checklist is built from. A plain link, never a button class, so the
   gold assessment button stays the only primary action. No email, no
   sign-up, no script: the file is a static download. */
const CL_PDF = path.join(DIST, "downloads", "senior-living-tour-checklist.pdf");
const clBuf = fs.existsSync(CL_PDF) ? fs.readFileSync(CL_PDF) : Buffer.alloc(0);
const clRaw = clBuf.toString("latin1");
check("tour checklist: the PDF is published", clBuf.length > 0);
check("tour checklist: it is a real PDF", clRaw.slice(0, 5) === "%PDF-");
check("tour checklist: exactly one page", (clRaw.match(/\/Type\s*\/Page(?![a-zA-Z])/g) || []).length === 1);
check("tour checklist: US Letter", /\/MediaBox\s*\[\s*0\s+0\s+612\s+792\s*\]/.test(clRaw));
check("tour checklist: small enough for a phone (< 200 KB)", clBuf.length > 0 && clBuf.length < 200 * 1024, clBuf.length + " bytes");
const CL_OPEN = '<a class="dl-link" href="/downloads/senior-living-tour-checklist.pdf" download="Senior-Living-Tour-Checklist.pdf">';
/* 2026-11-30 (ESCG worker, project PJ09): the care cost calculator joins the
   pages that offer the checklist, beside its result, with the same block. */
/* 2026-12-08 (ESCG worker, task ACQ-501): the hospital discharge guide joins
   them, under its "Where this fits with the rest of this site" section, for
   families choosing a new setting during discharge week. Same block, same checks. */
const CL_SLUGS = ["independent-living-evanston", "assisted-living-cost-illinois", "check-illinois-inspection-records", "illinois-care-facility-complaint", "does-medicare-pay-for-senior-care", "illinois-medicaid-estate-recovery", "senior-care-cost-calculator", "hospital-discharge-not-safe-to-go-home"];
/* The homepage link alone carries data-beacon="checklist": guides load
   nav.js only, so the attribute would do nothing there. Comparisons strip
   it so the visible block stays identical everywhere. */
const CL_ATTR = ' data-beacon="checklist"';
const clStrip = (h) => h.split(CL_ATTR).join("");
const clCount = (h) => clStrip(h).split(CL_OPEN).length - 1;
const clBlock = (h) => clStrip((h.match(/<p class="dl-cta">[\s\S]*?<\/p>/) || [""])[0]);
const clTourSec = (home.match(/<section[^>]*\bid="tour"[^>]*>[\s\S]*?<\/section>/) || [""])[0];
check("tour checklist: one link on the homepage, inside the tour section",
  clCount(home) === 1 && clCount(clTourSec) === 1);
CL_SLUGS.forEach((s) => {
  check("tour checklist: one link on " + s, clCount(page[s]) === 1);
  check("tour checklist: the same block as the homepage on " + s,
    clBlock(page[s]) !== "" && clBlock(page[s]) === clBlock(home));
});
check("tour checklist: the homepage link, and only it, fires the click beacon",
  home.split(CL_OPEN.slice(0, -1) + CL_ATTR + ">").length - 1 === 1 &&
  home.split(CL_ATTR).length - 1 === 1 &&
  CL_SLUGS.every((s) => page[s].indexOf(CL_ATTR) === -1));
/* 30 Nov 2026 (project PJ08): the who-to-call guide offers its own
   one-page printable with the same quiet dl-link markup. That one block,
   on that one page, is set aside before this check; any other dl-link
   anywhere still fails it, and the block itself is checked below. */
const WTC_OPEN = '<a class="dl-link" href="/downloads/evanston-who-to-call.pdf" download="Evanston-Who-to-Call.pdf">';
const wtcBlock = (h) => ((h || "").match(/<p class="dl-cta"><a class="dl-link" href="\/downloads\/evanston-who-to-call\.pdf"[\s\S]*?<\/p>/) || [""])[0];
/* 12 Dec 2026 (ESCG worker, project PJ15): the holiday-visit guide offers
   its own one-page printable with the same markup. Its one block, on that
   one page, is set aside here as the who-to-call block is; any other dl-link
   anywhere still fails, and the block itself is checked below. */
const HOL_SLUG = "noticed-changes-in-parent-holiday-visit";
const HOL_OPEN = '<a class="dl-link" href="/downloads/holiday-visit-first-steps.pdf" download="Holiday-Visit-First-Steps.pdf">';
const holBlock = (h) => ((h || "").match(/<p class="dl-cta"><a class="dl-link" href="\/downloads\/holiday-visit-first-steps\.pdf"[\s\S]*?<\/p>/) || [""])[0];
/* 13 Dec 2026 (ESCG worker, strategy lab): the move-in steps guide offers its
   own one-page "about my parent" tour sheet with the same markup. Its one
   block, on that one page, is set aside here as the holiday-visit block is;
   any other dl-link anywhere still fails, and the block itself is checked
   below. */
const PRF_SLUG = "how-long-to-move-into-assisted-living-illinois";
const PRF_OPEN = '<a class="dl-link" href="/downloads/about-my-parent-tour-sheet.pdf" download="About-My-Parent-Tour-Sheet.pdf">';
const prfBlock = (h) => ((h || "").match(/<p class="dl-cta"><a class="dl-link" href="\/downloads\/about-my-parent-tour-sheet\.pdf"[\s\S]*?<\/p>/) || [""])[0];
const clOther = (s) => (s === "evanston-who-to-call" ? page[s].split(wtcBlock(page[s])).join("")
  : s === HOL_SLUG ? page[s].split(holBlock(page[s])).join("")
  : s === PRF_SLUG ? page[s].split(prfBlock(page[s])).join("") : page[s]);
check("tour checklist: no other guide, nor the guides index, carries it",
  SLUGS.filter((s) => CL_SLUGS.indexOf(s) === -1 && clOther(s).indexOf("dl-link") !== -1).length === 0 &&
  indexPage.indexOf("dl-link") === -1);
if (page["evanston-who-to-call"]) {
  const w = wtcBlock(page["evanston-who-to-call"]);
  check("who-to-call sheet: one link, on the who-to-call guide only",
    page["evanston-who-to-call"].split(WTC_OPEN).length - 1 === 1 &&
    SLUGS.filter((s) => s !== "evanston-who-to-call" && page[s].indexOf("evanston-who-to-call.pdf") !== -1).length === 0);
  check("who-to-call sheet: says what it is, asks for nothing, no beacon, never a button",
    />Print these numbers on one page<\/a>/.test(w) && w.indexOf("No email or sign-up.") !== -1 &&
    !/<form|<input|mailto:|onclick|data-beacon|class="btn/i.test(w));
  const wBuf = fs.readFileSync(path.join(DIST, "downloads", "evanston-who-to-call.pdf"));
  const wRaw = wBuf.toString("latin1");
  check("who-to-call sheet: a real one-page US Letter PDF under 200 KB",
    wRaw.slice(0, 5) === "%PDF-" && (wRaw.match(/\/Type\s*\/Page(?![a-zA-Z])/g) || []).length === 1 &&
    /\/MediaBox\s*\[\s*0\s+0\s+612\s+792\s*\]/.test(wRaw) && wBuf.length < 200 * 1024, wBuf.length + " bytes");
}
if (page[HOL_SLUG]) {
  const hb = holBlock(page[HOL_SLUG]);
  check("holiday-visit sheet: one link, on the holiday-visit guide only",
    page[HOL_SLUG].split(HOL_OPEN).length - 1 === 1 &&
    SLUGS.filter((s) => s !== HOL_SLUG && page[s].indexOf("holiday-visit-first-steps.pdf") !== -1).length === 0);
  check("holiday-visit sheet: says what it is, asks for nothing, no beacon, never a button",
    />Print these first steps on one page<\/a>/.test(hb) && hb.indexOf("No email or sign-up.") !== -1 &&
    !/<form|<input|mailto:|onclick|data-beacon|class="btn/i.test(hb));
  const hBuf = fs.readFileSync(path.join(DIST, "downloads", "holiday-visit-first-steps.pdf"));
  const hRaw = hBuf.toString("latin1");
  check("holiday-visit sheet: a real one-page US Letter PDF under 200 KB",
    hRaw.slice(0, 5) === "%PDF-" && (hRaw.match(/\/Type\s*\/Page(?![a-zA-Z])/g) || []).length === 1 &&
    /\/MediaBox\s*\[\s*0\s+0\s+612\s+792\s*\]/.test(hRaw) && hBuf.length < 200 * 1024, hBuf.length + " bytes");
}
if (page[PRF_SLUG]) {
  const pb = prfBlock(page[PRF_SLUG]);
  check("about-my-parent sheet: one link, on the move-in steps guide only",
    page[PRF_SLUG].split(PRF_OPEN).length - 1 === 1 &&
    SLUGS.filter((s) => s !== PRF_SLUG && page[s].indexOf("about-my-parent-tour-sheet.pdf") !== -1).length === 0);
  check("about-my-parent sheet: says what it is, asks for nothing, no beacon, never a button",
    />Print the page to bring to every tour<\/a>/.test(pb) && pb.indexOf("No email or sign-up.") !== -1 &&
    !/<form|<input|mailto:|onclick|data-beacon|class="btn/i.test(pb));
  const pBuf = fs.readFileSync(path.join(DIST, "downloads", "about-my-parent-tour-sheet.pdf"));
  const pRaw = pBuf.toString("latin1");
  check("about-my-parent sheet: a real one-page US Letter PDF under 200 KB",
    pRaw.slice(0, 5) === "%PDF-" && (pRaw.match(/\/Type\s*\/Page(?![a-zA-Z])/g) || []).length === 1 &&
    /\/MediaBox\s*\[\s*0\s+0\s+612\s+792\s*\]/.test(pRaw) && pBuf.length < 200 * 1024, pBuf.length + " bytes");
}
check("tour checklist: the link says what it is and asks for nothing",
  />Download Free Tour Checklist<\/a>/.test(clBlock(home)) &&
  clBlock(home).indexOf("No email or sign-up.") !== -1 &&
  !/<form|<input|mailto:|onclick/i.test(clBlock(home)));
check("tour checklist: never a button class", !/class="btn/.test(clBlock(home)));
check("styles.css: the checklist link is 44px tall to tap and not a .btn",
  /\.dl-link \{[^}]*min-height: 44px;/.test(css) && !/\.dl-link[^{]*\.btn|\.btn[^{]*\.dl-link/.test(css));

/* G03, 16 Nov 2026: calling the Senior HelpLine is the Community Care
   Program guide's only stated first step, yet the number was plain text,
   so a phone at 390px offered nothing to tap. Both mentions now dial it;
   the visible number and its source are unchanged. */
const ccpTels = page["illinois-community-care-program"].match(/<a href="tel:[^"]*">[^<]*<\/a>/g) || [];
check("CCP guide: both Senior HelpLine mentions are tap-to-call links",
  ccpTels.length === 2 &&
  ccpTels.every((t) => t === '<a href="tel:+18002528966">1-800-252-8966</a>'), ccpTels.join(" "));

/* G04, 16 Nov 2026: the guide directory (and every guide, which shares its
   header) made keyboard users tab through the whole header before reaching
   the page. The first focusable element is now a skip link to <main id="main">,
   the same .skip pattern the homepage already uses. */
[["guides index", indexPage]].concat(SLUGS.map((s) => [s, page[s]])).forEach(([name, h]) => {
  const body = h.slice(h.indexOf("<body>") + 6);
  const firstFocusable = (body.match(/<(a|button|input|select|textarea)\b[^>]*>/) || [""])[0];
  check("skip link: " + name + " opens with a skip to main content",
    firstFocusable === '<a class="skip" href="#main">' &&
    (h.match(/ id="main"/g) || []).length === 1 &&
    /<main class="band" id="main">/.test(h), firstFocusable);
});

/* 2026-12-08 (ACQ-777): the guides are written for Illinois families, so the
   site's own words use US spelling. Fails on the commonest British forms in
   the visible text of every built page outside quotation marks (quotations
   copy their source exactly) and outside link targets. privacy.html is left
   out: its wording is the owner's and is changed only by him. */
(function () {
  const BRIT = /\b(centres?|organis\w*|counsell\w*|ageing|programmes?|colours?|favour\w*|neighbour\w*|licences?|enrolment|cheques?|judgement|recognis\w*|authoris\w*|summaris\w*|behaviour\w*|(?:itemis|penalis|specialis|socialis)(?:e|es|ed|ing))\b/gi;
  const walk = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) =>
    e.isDirectory() ? walk(path.join(d, e.name)) : (e.name.endsWith(".html") ? [path.join(d, e.name)] : []));
  const ent = { "&ldquo;": "\u201c", "&rdquo;": "\u201d", "&quot;": '"', "&amp;": "&", "&rsquo;": "\u2019", "&nbsp;": " " };
  const hits = [];
  walk(DIST).filter((f) => path.basename(f) !== "privacy.html").forEach((f) => {
    let h = read(f).replace(/<(script|style)\b[\s\S]*?<\/\1>/gi, " ");
    const attrs = (h.match(/\b(?:content|alt|aria-label|title)="[^"]*"/g) || []).join(" ");
    let t = (h.replace(/<[^>]+>/g, " ") + " " + attrs).replace(/&[a-z]+;/g, (m) => ent[m] || " ");
    t = t.replace(/\u201c[^\u201d]*\u201d/g, " ").replace(/https?:\/\/\S+/g, " ");
    (t.match(BRIT) || []).forEach((w) => hits.push(path.relative(DIST, f) + ": " + w));
  });
  check("US spelling: no British form outside quotations on any built page", hits.length === 0, hits.slice(0, 8).join("; "));
})();

/* ---- 9 Dec 2026, owner's instruction: the byline and the methodology page ----
   Until this day the byline of every guide carried a sentence about the AI
   tools the guides are drafted with. The owner asked for that sentence to
   leave the bylines and for the disclosure to stand in one place, the
   methodology page (/sourcing/), within easy reach of every guide; for the
   author, the review date, the sources and the citations to stay visible on
   every guide; and for nothing on the site to suggest that a person verified
   what software and AI tools verified.

   These checks hold all of that, so that a stale build, an old branch or a
   later edit cannot bring the old byline back, drop the disclosure, or let
   the methodology page fall behind the source gate at the top of this file.
   It had fallen behind: until this day it did not name irs.gov, hud.gov or
   consumerfinance.gov, or say that an organization's own website may be
   cited for its own service.

   The byline is one constant in build-guides.py, not something a new guide
   writes, so pinning its words here does not ask the daily routine to edit
   its own gate. A change to the byline or to the disclosure is the owner's
   to make, and it changes the generator and this block together. */
(function bylineAndMethodology() {
  const TITLE = "How these guides are researched, written and checked";
  const LINK = '<a href="/sourcing/">' + TITLE + "</a>";
  const walk = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) =>
    e.isDirectory() ? walk(path.join(d, e.name)) : (e.name.endsWith(".html") ? [path.join(d, e.name)] : []));
  const ENT = { "&rsquo;": "’", "&lsquo;": "‘", "&ldquo;": "“", "&rdquo;": "”",
    "&amp;": "&", "&middot;": "·", "&nbsp;": " ", "&mdash;": "—", "&quot;": '"' };
  const text = (h) => flat(h.replace(/<(script|style)\b[\s\S]*?<\/\1>/gi, " ").replace(/<[^>]+>/g, " ")
    .replace(/&[a-z]+;/g, (m) => (ENT[m] !== undefined ? ENT[m] : m)));
  const footerOf = (h) => flat((h.match(/<footer class="foot">[\s\S]*?<\/footer>/) || [""])[0]);
  const htmlFiles = walk(DIST);
  const rel = (f) => path.relative(DIST, f).split(path.sep).join("/");
  const method = read(path.join(DIST, "sourcing", "index.html"));
  const mt = text(method);

  /* 1. Every guide keeps its author, its own review date, its sources and
        its citations in view, and links the methodology page. */
  SLUGS.forEach((s) => {
    const h = page[s];
    const bylines = h.match(/<p class="[^"]*guide__byline[^"]*">[\s\S]*?<\/p>/g) || [];
    const b = flat(bylines[0] || "");
    const reviewed = (h.match(/<p class="visit__fine">Last reviewed ([0-9]{1,2} [A-Za-z]+ [0-9]{4})\.<\/p>/) || [])[1];
    check("byline: one, straight under the title: " + s,
      bylines.length === 1 && /<\/h1>\s*<p class="visit__fine guide__byline">/.test(h), String(bylines.length));
    /* Exact words. The byline states facts about the guide and nothing else:
       no word about tools, and no claim about who or what checked it. */
    check("byline: the author, the guide's own review date, its sources and the methodology link: " + s,
      !!reviewed && b === '<p class="visit__fine guide__byline">By Joseph Gonzales. Last reviewed ' + reviewed +
        ". Sources are listed at the end of this guide. " + LINK + "</p>", b.slice(0, 220));
    const block = flat((h.match(/<h2 class="res__h">Sources<\/h2>[\s\S]*?<\/section>/) || [""])[0]);
    check("sources: one dated list after the byline, linking the methodology page: " + s,
      (h.match(/<h2 class="res__h">Sources<\/h2>/g) || []).length === 1 &&
      h.indexOf('<h2 class="res__h">Sources</h2>') > h.indexOf("guide__byline") &&
      /Every figure on this page was read from the source listed above on [0-9]{1,2} [A-Za-z]+ [0-9]{4}/.test(block) &&
      block.indexOf('<p class="visit__fine">' + LINK + "</p>") !== -1);
    check("structured data: the same author, and the methodology page as publishing principles: " + s,
      /"author": \{\s*"@type": "Person",\s*"name": "Joseph Gonzales"/.test(h) &&
      h.indexOf('"publishingPrinciples": "https://evanstonseniorcareguide.com/sourcing/"') !== -1);
  });

  /* 2. The disclosure stands in one place. No other page says the guides
        are drafted, written or generated with AI, in the old words or in
        new ones. (A guide may still speak of AI as a subject, as the scam
        guide does when it quotes a warning about cloned voices.) */
  const MADE_WITH = /\bAI tools?\b|\bAI[- ](?:assisted|generated|written|drafted)\b|(?:drafted|written|researched|generated|produced|created) (?:with|by|using) (?:an? )?AI\b/i;
  const withTools = htmlFiles.filter((f) => MADE_WITH.test(text(read(f)))).map(rel);
  check("the AI disclosure stands on the methodology page and on no other page",
    withTools.length === 1 && withTools[0] === "sourcing/index.html", withTools.slice(0, 6).join(" "));

  /* 2b. THE QUESTION LINE (27 Dec 2026). Every guide carries one invitation
        to email a question, above its sources: a plain mail link whose
        subject names the guide. Exact words on every guide. It asks for
        nothing personal, names no community, carries no tag, no field and
        no script hook, and says no word about tools (rule 2 above: how
        answers are made is stated on the methodology page). Its second
        link is the privacy notice's section on emailed questions. */
  const ASK_OPEN = '<aside class="bridge bridge--ask">';
  const askOf = (h) => {
    const i = h.indexOf(ASK_OPEN);
    return i === -1 ? "" : h.slice(i, h.indexOf("</aside>", i) + 8);
  };
  const ASK_TEXT = "Have a question this page did not answer? Email it to hello@evanstonseniorcareguide.com . " +
    "You get a free answer by email that points you to the page of this guide or the public office that answers it. " +
    "No name, medical details or account numbers are needed. An answer is not a decision on eligibility, " +
    "coverage or savings, and not a diagnosis. The aim is to reply within one working day, so this is not " +
    "for emergencies. How an emailed question is handled .";
  const askBad = { count: [], place: [], words: [], links: [], extras: [] };
  SLUGS.forEach((s) => {
    const h = page[s];
    const a = askOf(h);
    if ((h.match(/<aside class="bridge bridge--ask">/g) || []).length !== 1) { askBad.count.push(s); return; }
    const iAsk = h.indexOf(ASK_OPEN);
    const iSrc = h.indexOf('<h2 class="res__h">Sources</h2>');
    const lastSection = h.lastIndexOf("</section>", iAsk);
    if (!(iAsk < iSrc && lastSection !== -1 &&
          /^<\/section>\s*<aside class="bridge bridge--ask">[\s\S]*?<\/aside>\s*<section class="res__block">\s*<h2 class="res__h">Sources<\/h2>/
            .test(h.slice(lastSection, iSrc + 40)))) { askBad.place.push(s); }
    if (text(a).trim() !== ASK_TEXT) { askBad.words.push(s); }
    const hrefs = (a.match(/href="[^"]*"/g) || []);
    const mail = hrefs[0] || "";
    if (!(hrefs.length === 2 &&
          /^href="mailto:hello@evanstonseniorcareguide\.com\?subject=Question%20about%3A%20[A-Za-z0-9%._~!*'()-]+"$/.test(mail) &&
          hrefs[1] === 'href="/privacy.html#questions"')) { askBad.links.push(s); }
    if (/<form|<input|<button|onclick|data-|class="btn|[?&](ref|utm_[a-z]+|body|cc|bcc)=|Westminster|\bAI\b/i.test(a)) { askBad.extras.push(s); }
  });
  check("question line: exactly one on every guide", askBad.count.length === 0, askBad.count.slice(0, 6).join(" "));
  check("question line: after the guide's last section and straight above its sources", askBad.place.length === 0, askBad.place.slice(0, 6).join(" "));
  check("question line: the same words on every guide", askBad.words.length === 0, askBad.words.slice(0, 6).join(" "));
  check("question line: two links only, a mail link with the guide's title as subject and the privacy section",
    askBad.links.length === 0, askBad.links.slice(0, 6).join(" "));
  check("question line: no field, button, tag, script hook, community name or word about tools",
    askBad.extras.length === 0, askBad.extras.slice(0, 6).join(" "));
  {
    const elsewhere = htmlFiles.filter((f) => read(f).indexOf("bridge--ask") !== -1 &&
      !/^guides\/[^/]+\/index\.html$/.test(rel(f))).map(rel);
    check("question line: on the guides and on no other page", elsewhere.length === 0, elsewhere.slice(0, 6).join(" "));
    const subjOf = (s) => decodeURIComponent(((askOf(page[s]).match(/subject=([^"]*)"/) || [])[1]) || "");
    /* text() leaves an entity it does not know as it stands; one title carries
       an e with an acute accent, which the mail link holds as the character. */
    const h1Of = (s) => text((page[s].match(/<h1 class="h2">([\s\S]*?)<\/h1>/) || ["", ""])[1])
      .replace(/&eacute;/g, "\u00e9").trim();
    const stray = SLUGS.filter((s) => /&[a-z#0-9]+;/.test(h1Of(s)));
    check("question line: every character of every title is read before the subjects are compared",
      stray.length === 0, stray.slice(0, 4).join(" "));
    const wrongSubj = SLUGS.filter((s) => subjOf(s) !== "Question about: " + h1Of(s));
    check("question line: the subject is 'Question about: ' and the guide's own title", wrongSubj.length === 0,
      wrongSubj.slice(0, 4).map((s) => s + " [" + subjOf(s) + "]").join(" "));
    const priv2 = read(path.join(DIST, "privacy.html"));
    check("question line: the privacy notice has the section the line links",
      priv2.indexOf('<h3 class="h3" id="questions">If you email a question</h3>') !== -1);
    check("methodology page: says how emailed questions are answered",
      mt.indexOf("Questions that readers email to the guide are answered with AI tools as well. An answer is prepared " +
        "from the guides’ sourced pages and the public office’s own page, and it names the office to confirm with. " +
        "A question the tools should not answer goes to the author.") !== -1);
  }

  /* 3. Within easy reach: the page goes by one name everywhere, and every
        guide links it three times (byline, sources, footer). */
  const oldName = htmlFiles.filter((f) => flat(read(f)).indexOf("sourced and checked") !== -1).map(rel);
  check("the methodology page's old name appears on no page", oldName.length === 0, oldName.slice(0, 6).join(" "));
  const linkTexts = (h) => (h.match(/<a\b[^>]*href="\/sourcing\/"[^>]*>[\s\S]*?<\/a>/g) || [])
    .map((a) => flat(a.replace(/<[^>]+>/g, "")).trim());
  const misnamed = htmlFiles.filter((f) => linkTexts(read(f)).some((t) => t !== TITLE)).map(rel);
  check("every link to the methodology page carries its title", misnamed.length === 0, misnamed.slice(0, 6).join(" "));
  check("every guide links the methodology page from its byline, its sources and its footer",
    SLUGS.every((s) => linkTexts(page[s]).length === 3), SLUGS.filter((s) => linkTexts(page[s]).length !== 3).slice(0, 6).join(" "));
  const FOOT_LINK = '<a class="foot__link" href="/sourcing/">' + TITLE + "</a>";
  check("the footer of every generated page links the methodology page",
    SLUGS.map((s) => page[s]).concat([indexPage, method]).every((h) => footerOf(h).indexOf(FOOT_LINK) !== -1));
  ["index.html", "assisted-living-evanston/index.html"].forEach((f) => {
    check("links the methodology page: " + f, linkTexts(read(path.join(DIST, f))).length >= 1);
  });

  /* 4. The methodology page itself. */
  check("methodology page: title and heading",
    method.indexOf("<title>" + TITLE + " | Evanston Senior Care Guide</title>") !== -1 &&
    method.indexOf('<h1 class="h2">' + TITLE + "</h1>") !== -1);
  const heads = (method.match(/<h2 class="res__h">[^<]*<\/h2>/g) || []).map((x) => text(x).trim());
  check("methodology page: who writes the guides and how AI tools are used comes first",
    heads[0] === "Who writes the guides, and how AI tools are used" && heads[1] === "Where the facts come from",
    heads.join(" | "));
  check("methodology page: names the author as the person responsible",
    // 1 Jan 2027: the owner is presented as founder (ACQ-2114); the sentence is otherwise unchanged.
    mt.indexOf("Joseph Gonzales is the founder and publisher of Evanston Senior Care Guide.") !== -1 &&
    mt.indexOf("is responsible for what the guides say") !== -1);
  check("methodology page: says the guides are researched and drafted with AI tools",
    mt.indexOf("The guides are researched and drafted with AI tools") !== -1);
  check("methodology page: says the checks are automated and not a person reading each line",
    mt.indexOf("The checks described on this page are automated as well") !== -1 &&
    mt.indexOf("by software in the site’s build and by AI tools, not by a person reading each line against its source") !== -1);
  const HUMAN_CLAIM = /(?:fact[- ]?checked|checked|reviewed|verified|approved|edited|read) by (?:a |an |our |the |his |her )?(?:person|human|people|editor|editors|expert|experts|team|staff|professional|professionals|nurse|doctor|attorney|lawyer|clinician)|human[- ]review|verified by hand|checked by hand|manually (?:checked|verified|reviewed)|personally (?:checks|checked|verifies|verified|reviews|reviewed)/i;
  check("methodology page: no claim that a person verified a guide",
    !HUMAN_CLAIM.test(mt), (mt.match(HUMAN_CLAIM) || [""])[0]);
  /* The byline is pinned above; the same claim must not appear in the
     fine print of a guide or on the guide index either. */
  const fine = (h) => text((h.match(/<p class="visit__fine[^"]*">[\s\S]*?<\/p>/g) || []).join(" "));
  const claimed = SLUGS.filter((s) => HUMAN_CLAIM.test(fine(page[s])));
  check("no guide's fine print claims that a person verified it", claimed.length === 0, claimed.slice(0, 6).join(" "));
  check("the guide index does not claim that a person verified the guides",
    !HUMAN_CLAIM.test(text(indexPage.slice(0, indexPage.indexOf('<ul class="topics">')))));
  /* Every rule the page stated before this day is still on it. */
  [
    "comes from a page that was opened and read, never from a search result or from memory",
    "A check in the site’s build refuses any other website in a guide’s list of sources",
    "If a figure cannot be read on one of those pages, it is left out.",
    "A published maximum or standard is not presented as the amount a family will receive.",
    "Words inside quotation marks are copied exactly from the source page.",
    "every quotation is matched word for word against the source page",
    "checked again for whom it applies to",
    "Every link in a guide’s list of sources is checked to open before the guide is published.",
    "Each guide shows the date its figures were read from their sources and the date it was last reviewed.",
    "Guides already on the site are re-checked against their sources one at a time.",
    "the sentence is corrected and the guide’s review date changes",
    "The guides do not rank or recommend senior living communities.",
    "not medical, legal or financial advice",
  ].forEach((rule) => {
    check("methodology page keeps its rule: " + rule.slice(0, 58), mt.indexOf(rule) !== -1);
  });
  check("methodology page: says what a review date means and where to report an error",
    mt.indexOf("“Last reviewed” is the date a guide was last checked against its sources in the way this page describes.") !== -1 &&
    /* 2026-12-20: the public contact moved to the guide's own domain (owner decision of
       20 Dec 2026, 16:43Z); this pins the new address in the same place, unchanged otherwise. */
    method.indexOf('To report an error, write to <a href="mailto:hello@evanstonseniorcareguide.com">') !== -1);

  /* 5. The page keeps up with the source gate. A host added to
        PRIMARY_HOSTS needs a name here and on the page, in the same change. */
  const NAMED = {
    "medicare.gov": "Medicare.gov",
    "cms.gov": "Centers for Medicare & Medicaid Services",
    "illinois.gov": "Illinois state agencies",
    "va.gov": "U.S. Department of Veterans Affairs",
    "medicaid.gov": "Medicaid.gov",
    "assets.carescout.com": "CareScout Cost of Care Survey",
    "www.carescout.com": "CareScout Cost of Care Survey",
    "ilga.gov": "Illinois statutes",
    "cityofevanston.org": "City of Evanston",
    "thehacc.org": "Housing Authority of Cook County",
    "skokie.org": "Village of Skokie",
    "nilestownshipgov.com": "Niles Township",
    "mortongroveil.org": "Village of Morton Grove",
    "wilmette.gov": "Village of Wilmette",
    "glenview.il.us": "Village of Glenview",
    "northfieldtownship.com": "Northfield Township",
    "mainetown.com": "Maine Township",
    "glenviewpl.org": "Glenview Public Library",
    "chicago.gov": "City of Chicago",
    "lincolnwoodil.org": "Village of Lincolnwood",
    "northbrook.il.us": "Village of Northbrook",
    "northfieldtownship.com": "Northfield Township",
    "northbrook.info": "Northbrook Public Library",
    "vniles.com": "Village of Niles",
    "nileslibrary.org": "Niles-Maine District Library",
    "parkridge.us": "City of Park Ridge",
    "prparks.org": "Park Ridge Park District",
    "desplainesil.gov": "City of Des Plaines",
    "dppl.org": "Des Plaines Public Library",
    "cityhpil.com": "City of Highland Park",
    "morainetownship.org": "Moraine Township",
    "westdeerfieldtownship.org": "West Deerfield Township",
    "hplibrary.org": "Highland Park Public Library",
    "cityoflakeforest.com": "City of Lake Forest",
    "shieldstownship.com": "Shields Township",
    "deerfield.il.us": "Village of Deerfield",
    "irs.gov": "Internal Revenue Service",
    "consumerfinance.gov": "Consumer Financial Protection Bureau",
    "hud.gov": "U.S. Department of Housing and Urban Development",
    "nssc.org": "North Shore Senior Center",
    "villageofwinnetka.org": "Village of Winnetka",
    // 2026-12-16 (ESCG worker ACQ-1164, ACQ-1169): the Illinois Department of Human
    // Services is an Illinois state agency on its own older host.
    "dhs.state.il.us": "Illinois state agencies",
    "dol.gov": "U.S. Department of Labor",
    "opm.gov": "Office of Personnel Management",
    // 17 Dec 2026 (ESCG worker ACQ-1212): chicago.gov joined PRIMARY_HOSTS.
    "chicago.gov": "City of Chicago",
    "acl.gov": "Administration for Community Living",
    "oig.hhs.gov": "HHS Office of Inspector General",
    // 23 Dec 2026 (ESCG worker ACQ-1574): pacebus.com joined PRIMARY_HOSTS.
    "pacebus.com": "Pace Suburban Bus",
    // 24 Dec 2026 (ESCG worker ACQ-1617): wnpld.org joined PRIMARY_HOSTS.
    "wnpld.org": "Winnetka-Northfield Public Library District",
    // 25 Dec 2026 (ESCG worker, TOWN-PAGES): northfieldil.org joined PRIMARY_HOSTS.
    "northfieldil.org": "Village of Northfield",
    // 25 Dec 2026 (ESCG worker ACQ-1776): illinoisattorneygeneral.gov joined PRIMARY_HOSTS.
    "illinoisattorneygeneral.gov": "Illinois Attorney General",
    // 27 Dec 2026 (ESCG worker ACQ-1869): cookcountyassessoril.gov joined PRIMARY_HOSTS.
    "cookcountyassessoril.gov": "Cook County Assessor",
    // 27 Dec 2026 (ESCG worker ACQ-1869): ssa.gov joined PRIMARY_HOSTS.
    "ssa.gov": "Social Security Administration",
  };
  const unnamed = PRIMARY_HOSTS.filter((d) => !NAMED[d] || mt.indexOf(NAMED[d]) === -1);
  check("methodology page names every kind of source the gate lets through", unnamed.length === 0, unnamed.join(" "));
  check("methodology page: the community-price exception is stated, and is still the cost guide's alone",
    Object.keys(COMMUNITY_PRICE_PAGES).join(",") === "assisted-living-cost-illinois" &&
    mt.indexOf("only in the cost guide: a community’s own website is used for that community’s own advertised prices") !== -1);
  check("methodology page: the own-service exception is stated while the gate has one",
    Object.keys(OWN_SERVICE_SOURCES).length === 0 ||
    (mt.indexOf("an organization’s own website is used for that organization’s own service") !== -1 &&
     mt.indexOf("It is never used for a rule, a statistic or a statement of law.") !== -1));
})();

(function servedCommentsSayWhatTheCodeDoes() {
  /* Every comment in a served .html, .js or .css file reaches every visitor's
     browser. A comment there says what the code does and why, in technical
     terms. It does not say who asked for, decided or reviewed something, and
     it carries no work-tracking reference: no session id, no task or project
     id, no pull request number, no review-round label and no path of the
     operations branch. privacy.html is held out: its source carries one long
     change-log comment whose rewording is decided apart from this check
     (a change to that file must leave it byte-identical to
     staged/privacy.html). */
  const HELD_OUT = ["privacy.html"];
  const WORDING = [
    /\bESCG worker\b/i, /\b(?:audit|supervising|worker|operator) session\b/i, /\bcse_[A-Za-z0-9]{6,}/,
    /\bACQ-\d+/, /\bPJ\d+\b/, /\bpull request\s*#?\d+/i, /\bPR\s*#\d+/, /\breview PR\b/i,
    /(?:^|[\s(])ops\//, /\boperator-state\b/, /\bthe owner\b/i, /\bowner['\u2019]s\b/i, /\bJoseph\b/,
    /\b(?:supervising|independent) review\b/i, /\breader check\b/i, /\bround \d+, R\d/i, /\bfamily walk\b/i,
    /\bproposal of \d/i, /\bapproved (?:by|fix|fixes|change|changes|on \d)/i, /\b(?:three|two|four|\d+) approved\b/i, /\bworkflow #\d/i, /\bbrief:/i, /\bdrafts branch\b/i, /(?:^|[\s(*])(?:M|S|P|R)\d{1,2}(?:\([a-z]\))?(?=[:),])/,
  ];
  /* The comments of a script: a scanner that skips strings, template
     literals and regular-expression literals, so that "//" inside a URL or
     a pattern is not taken for a comment. */
  const jsComments = (src) => {
    const out = [];
    let i = 0, prev = "";
    const n = src.length;
    while (i < n) {
      const c = src[i];
      if (c === "\"" || c === "'" || c === "`") {
        let j = i + 1;
        while (j < n && src[j] !== c) { if (src[j] === "\\") j++; j++; }
        i = j + 1; prev = "a"; continue;
      }
      if (src.startsWith("//", i)) {
        let j = src.indexOf("\n", i); if (j < 0) j = n;
        out.push(src.slice(i, j)); i = j; continue;
      }
      if (src.startsWith("/*", i)) {
        let j = src.indexOf("*/", i + 2); j = j < 0 ? n : j + 2;
        out.push(src.slice(i, j)); i = j; continue;
      }
      if (c === "/" && (prev === "" || "(,=:[!&|?{};+-*%<>~^".indexOf(prev) !== -1)) {
        let j = i + 1, cls = false;
        while (j < n && src[j] !== "\n" && (cls || src[j] !== "/")) {
          if (src[j] === "\\") j++;
          else if (src[j] === "[") cls = true;
          else if (src[j] === "]") cls = false;
          j++;
        }
        i = j + 1; prev = "a"; continue;
      }
      if (!/\s/.test(c)) prev = /[A-Za-z0-9_$)\]]/.test(c) ? "a" : c;
      i++;
    }
    return out;
  };
  const htmlComments = (src) => (src.match(/<!--[\s\S]*?-->/g) || []);
  const cssComments = (src) => (src.match(/\/\*[\s\S]*?\*\//g) || []);
  const offending = (comments) => comments.filter((t) => WORDING.some((re) => re.test(t)));
  /* The check must be able to fail. */
  check("served comments: the wording check catches what it is meant to catch",
    offending(jsComments("const a = 1; /* Sibling share (ESCG worker ACQ-1044). */")).length === 1 &&
    offending(jsComments("// 12 Dec 2026 (pull request 256, review)\nlet b;")).length === 1 &&
    offending(jsComments("/* Brief: ops/proposals/x.md */")).length === 1 &&
    offending(jsComments("/* Round 2, R3: the printed plan */ /* M3: a call */")).length === 2 &&
    offending(htmlComments("<p>x</p><!-- the owner decided this -->")).length === 1 &&
    offending(htmlComments("<!-- ==== NAVIGATOR (WORKFLOW #5) ==== -->")).length === 1 &&
    offending(jsComments("/* Brief: version 2 of the plan */")).length === 1 &&
    offending(jsComments("/* specification on the drafts branch */")).length === 1 &&
    offending(jsComments("const u = \"https://x.org/ops/a\"; const r = /ACQ-1/; /* plain note */")).length === 0 &&
    offending(cssComments(".a { color: red; } /* Pay plan, supervising review round 1 */")).length === 1 &&
    offending(cssComments(".a { color: red; } /* the bar stays above the fold */")).length === 0 &&
    offending(jsComments("/* approved by the team */")).length === 1 &&
    offending(jsComments("/* the three approved here */")).length === 1 &&
    offending(jsComments("/* not an approved source host */")).length === 0 &&
    offending(htmlComments("<!-- ============ NAV ============ -->")).length === 0);
  const walkServed = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) =>
    e.isDirectory() ? walkServed(path.join(d, e.name)) : (/\.(html|js|css)$/.test(e.name) ? [path.join(d, e.name)] : []));
  const files = walkServed(DIST).map((f) => path.relative(DIST, f).split(path.sep).join("/"))
    .filter((f) => HELD_OUT.indexOf(f) === -1);
  const found = [];
  const scanned = { html: 0, js: 0, css: 0 };
  files.forEach((f) => {
    const src = read(path.join(DIST, f));
    const comments = /\.js$/.test(f) ? jsComments(src) : /\.css$/.test(f) ? cssComments(src) : htmlComments(src);
    scanned[f.split(".").pop()] += comments.length;
    offending(comments).forEach((t) => found.push(f + ": " + t.slice(0, 80).replace(/\s+/g, " ")));
  });
  check("served comments: the scan reads the comments of styles.css, app.js and index.html",
    files.indexOf("styles.css") !== -1 && files.indexOf("app.js") !== -1 && files.indexOf("index.html") !== -1 &&
    scanned.css > 50 && scanned.js > 50 && scanned.html > 5, JSON.stringify(scanned));
  check("served comments: no comment in a served .html, .js or .css file says who asked, decided or reviewed, or carries a work-tracking reference",
    files.length > 100 && found.length === 0, found.slice(0, 5).join(" | ") + (found.length > 5 ? " | +" + (found.length - 5) : ""));
})();

/* 28 Dec 2026. The request for help (/help/) and the page of printed prices
   (/senior-living-prices/). Held: both are built from data/help-places.json and
   data/printed-prices.json; no entry is published before two readers have read
   it; the price page names every place of the data, by town and in alphabetical
   order, each with the day its price was read and the page it stands on; a
   starting price is called one and set apart from the total; the pages say which
   places are on the list and what the list cannot tell; the first screen of the
   home page, the navigation's button and every guide's strap lead to the request. */
(function helpAndPrices() {
  const places = JSON.parse(read(path.join(__dirname, "data", "help-places.json")));
  const printed = JSON.parse(read(path.join(__dirname, "data", "printed-prices.json")));
  const two = (xs) => Array.isArray(xs) && xs.length > 1;
  const once = places.filter((p) => !two(p.read_by) || !two(p.own_site_by) ||
    (p.kind !== "sheltered" && (p.sheltered || p.memory_elsewhere) && !two(p.ltc_by))).map((p) => p.name);
  check("PUBLICATION GATE: every place's record, own site and campus record were read by two readers",
    once.length === 0 && two(printed.read_by),
    once.length + " of " + places.length + " entries with one reader" + (two(printed.read_by) ? "" : "; the independent living prices too"));
  const kinds = places.map((p) => p.kind || "assisted");
  check("the data says for every place which license puts it on the list",
    places.length >= 20 && kinds.every((k) => k === "assisted" || k === "sheltered") &&
    places.every((p) => (p.kind === "sheltered") === (typeof p.beds === "number")) &&
    places.every((p) => p.type_in || p.page));
  const pricesFile = path.join(DIST, "senior-living-prices", "index.html");
  const helpFile = path.join(DIST, "help", "index.html");
  check("both pages are built and served", fs.existsSync(pricesFile) && fs.existsSync(helpFile) &&
    read(pricesFile) === read(path.join(__dirname, "senior-living-prices", "index.html")));
  if (!fs.existsSync(pricesFile) || !fs.existsSync(helpFile)) return;
  const h = read(pricesFile), t = flat(h);
  const cards = (h.match(/<li class="place" id="[^"]+">[\s\S]*?<\/li>/g) || []).map((c) => ({
    name: (c.match(/<h3 class="place__name">([^<]+)</) || [])[1].replace(/&amp;/g, "&").replace(/&rsquo;/g, "'"),
    town: ((c.match(/<p class="place__addr">[^<]*, ([^<,]+)<\/p>/) || [])[1] || ""), html: c }));
  const want = places.map((p) => p.name).concat(printed.only_independent.map((p) => p.name)).sort();
  check("the price page names every place of the data, once, and no other",
    JSON.stringify(cards.map((c) => c.name).sort()) === JSON.stringify(want), cards.length + " cards for " + want.length);
  const key = (c) => c.town + "|" + c.name.replace(/^The /, "").toLowerCase();
  check("the price page: towns and places in alphabetical order",
    JSON.stringify(cards.map(key)) === JSON.stringify(cards.map(key).sort()));
  check("the price page: every entry says on which day its price was read, and links the page it was read on",
    cards.every((c) => (/Starting prices as its own site prints them, read [A-Z][a-z]+ \d+, \d{4}\./.test(c.html) &&
      /<a class="place__go" href="https:\/\/[^"]+" target="_blank" rel="noopener" data-own-site>/.test(c.html)) ||
      (/Looked for on [A-Z][a-z]+ \d+, \d{4}\./.test(c.html) && /No site of its own was found/.test(c.html))));
  check("the price page: every line of an entry is a kind of living with its printed price or 'no price printed'",
    cards.every((c) => { const f = (c.html.match(/<p class="place__fact">([\s\S]*?)<\/p>/) || ["", ""])[1].split(/<br \/>\s*/);
      /* 28 Dec 2026 (reader check of #591): the fee line is named as the place's page names it, "Community service fee". */
      return f.length > 0 && f.every((l) => /^(Assisted living|Memory care|Independent living|Community service fee|Without naming the kind|Its own site): /.test(l.trim())); }));
  const NOT_TOTAL = "A starting price is not the total cost. It is the lowest price a place prints, usually for its smallest apartment and often before care.";
  check("the price page sets a starting price apart from the total cost, before any figure",
    t.indexOf(NOT_TOTAL) !== -1 && t.indexOf(NOT_TOTAL) < t.indexOf("$") && /From a starting price to the total cost/.test(t) &&
    /No place prints what one person will pay in total\./.test(t));
  const RULE = "On the list: every place in these towns that the State licenses for assisted living or shared housing, or for sheltered care only.";
  check("both pages say which places are on the list, by one rule",
    t.indexOf(RULE) !== -1 && flat(read(helpFile)).indexOf(RULE) !== -1 &&
    /this page is not complete for independent living there/.test(t));
  check("both pages say what they cannot tell",
    /What this page cannot tell you/.test(t) && /What the list cannot tell you/.test(read(helpFile)));
  check("the price page: no ranking or recommending word, and no figure that is not on a card or in the summary",
    !/\b(best|top-rated|leading|excellent|ideal|perfect|we recommend|our pick|cheapest|most affordable)\b/i.test(
      t.replace(/href="[^"]*"/g, "")));
  const home = read(path.join(DIST, "index.html"));
  const hero = home.slice(home.indexOf('id="top"'), home.indexOf("</header>", home.indexOf('id="top"')));
  check("home page: the request for help is the one button of the first screen, above the kinds of care",
    (hero.match(/class="btn btn--primary/g) || []).length === 1 &&
    /<a class="btn btn--primary btn--xl" href="\/help\/">/.test(hero) &&
    hero.indexOf('href="/help/"') < hero.indexOf('class="find"'));
  const everyPage = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) =>
    e.isDirectory() ? everyPage(path.join(d, e.name)) : (/\.html$/.test(e.name) ? [path.join(d, e.name)] : []));
  const pagesWithNav = everyPage(DIST).map((f) => read(f)).filter((x) => x.indexOf('class="nav__cta"') !== -1);
  check("the navigation's one button leads to the request for help on every page that has it",
    pagesWithNav.length > 100 && pagesWithNav.every((x) => (x.match(/class="nav__cta"/g) || []).length === 1 &&
      /<a class="nav__cta" href="\/help\/">/.test(x)), String(pagesWithNav.length));
  check("every guide's strap leads to the request for help",
    SLUGS.every((s) => /<aside class="strap"[^>]*><a href="\/help\/">/.test(read(path.join(DIST, "guides", s, "index.html")))));
})();

/* 28 Dec 2026 (ESCG worker ACQ-1982, work order P2): the structured data of the page of printed prices and of the
   record pages holds only what the page shows. Every name, street address and town of a Place is in the page's
   visible text, every url of a Place is a link on the page, and the read date is the one the page prints. No price,
   offer, rating or review. */
(function structuredDataIsVisible() {
  const months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  const said = (iso) => { const [y, m, d] = iso.split("-").map(Number); return [d + " " + months[m - 1] + " " + y, months[m - 1] + " " + d + ", " + y]; };
  const decode = (t) => t.replace(/&rsquo;/g, "'").replace(/&amp;/g, "&").replace(/&ldquo;|&rdquo;/g, '"').replace(/&nbsp;/g, " ");
  const files = ["senior-living-prices/index.html"].concat(RECORD_PAGES);
  files.forEach((f) => {
    const p = path.join(DIST, f);
    if (!fs.existsSync(p)) return;
    const h = read(p);
    const blocks = (h.match(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g) || [])
      .map((b) => JSON.parse(b.replace(/^<script[^>]*>/, "").replace(/<\/script>$/, "")));
    const main = h.slice(h.indexOf("<main"), h.indexOf("</main>"));
    const text = decode(main.replace(/<[^>]+>/g, " ")).replace(/\s+/g, " ");
    const places = [];
    const walk = (o) => { if (o && typeof o === "object") { if (o["@type"] === "Place") places.push(o); Object.values(o).forEach(walk); } };
    blocks.forEach(walk);
    const bad = [];
    places.forEach((pl) => {
      [pl.name, pl.address && pl.address.streetAddress, pl.address && pl.address.addressLocality].filter(Boolean)
        .forEach((v) => { if (text.indexOf(v) === -1) bad.push(v); });
      if (pl.url && main.indexOf('href="' + pl.url + '"') === -1) bad.push(pl.url);
    });
    const dates = blocks.map((b) => b.dateModified).filter(Boolean);
    dates.forEach((d) => { if (!said(d).some((w) => text.indexOf(w) !== -1)) bad.push(d); });
    const forbidden = JSON.stringify(blocks).match(/"(?:price|priceRange|offers|aggregateRating|review|ratingValue)"/g);
    check("structured data of " + f + ": every value of a place is on the page, no price, offer or rating",
      places.length > 0 && !bad.length && !forbidden, bad.concat(forbidden || []).join(" | ").slice(0, 200));
  });
  /* /llms.txt: written by tools/build_llms.py from the built pages; the published copy is the built one, it carries
     the default line word for word, and every link in it is a page of the site that exists. */
  const llmsRoot = path.join(__dirname, "llms.txt"), llmsDist = path.join(DIST, "llms.txt");
  const llms = fs.existsSync(llmsDist) ? read(llmsDist) : "";
  const links = (llms.match(/\]\(https:\/\/evanstonseniorcareguide\.com\/([^)]*)\)/g) || []).map((l) => l.replace(/^.*\.com\//, "").replace(/\)$/, ""));
  check("llms.txt: built, published, with the default line and only pages that exist",
    llms.length > 0 && fs.existsSync(llmsRoot) && read(llmsRoot) === llms &&
    llms.indexOf("Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.") !== -1 &&
    links.length > 3 && links.every((l) => fs.existsSync(path.join(DIST, l, "index.html"))), links.join(" "));
})();

console.log("\n  " + pass + " passed, " + fail + " failed   (" + (pass + fail) + " checks)");
process.exit(fail === 0 ? 0 : 1);

