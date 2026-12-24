# Reader review: titles-query-words (commit a309600, branch claude/titles-query-words-20261224)

Independent reader, 24 December 2026. Read in a fresh clone at /tmp/reader-titles; no repository file changed. Sources were read on 24 December 2026.

What the commit changes (no body text changes): the `<title>`, og:title and JSON-LD headline on skokie-who-to-call and senior-transportation-evanston; the meta, og and JSON-LD description on assisted-living-medication-help-illinois, assisted-living-come-and-go-illinois and what-illinois-assisted-living-must-provide. None of the changed sentences contains a quotation or a link.

## Quotecheck runs (whole pages, read in full)

- skokie-who-to-call: 25 quotations, 17 FOUND, 8 NOT FOUND. The checker says "0 unreadable", but that is wrong. Every nilestownshipgov.com page (162/Food-Pantry, 167/Social-Services-Office, 170/Programs-Assistance, 205/Legal-Assistance, 237/FAQs) returns an Anubis "Just a moment... Checking your browser" challenge page (HTTP 200, about 5.2 KB) instead of the township's text. I could not read them by curl or WebFetch, and the permission system blocked an archive lookup. The 8 NOT FOUND quotations (items 16 to 23, all Niles Township) are in body text that this commit did not change. They remain unverified. See "Open item outside this commit".
- senior-transportation-evanston: 50 quotations, 49 FOUND, 1 NEAR MATCH. Item 16, "late-canceled": the Pace 2026 ADA Paratransit Customer Guide PDF (revised 10-27-26) prints "late-" at the end of a line and "canceled trip." on the next (pdftotext -layout, lines 301 to 302). That is the line-end hyphen exception, so the guide's spelling stands.
- assisted-living-medication-help-illinois: 14/14 FOUND.
- assisted-living-come-and-go-illinois: 32/32 FOUND.
- what-illinois-assisted-living-must-provide: 33/33 FOUND.

## Table: changed sentences, claim by claim

| # | Guide's claim (changed sentence) | Guide's scope | Source's scope, with heading | Result |
|---|---|---|---|---|
| 1 | Title "Skokie Senior Services: Who to Call When a Parent Needs Help" (skokie-who-to-call) | Families with an older parent in Skokie; public offices | Page body: Village of Skokie Human Services / Senior and Disability Services, Niles Township, Senior HelpLine, APS, ombudsman, IDPH (pages under skokie.org/1534, /1544, ilaging.illinois.gov) | same. The title describes the page's contents and does not name an agency. The body names the Village's own unit ("Senior and Disability Services") correctly. |
| 2 | Title "Senior Transportation in Evanston: Rides When a Parent Stops Driving" (senior-transportation-evanston) | Evanston parent who no longer drives | Page body: Pace ADA paratransit (regional), Medicaid rides, Access Evanston, reduced fares, Medicare cases | same |
| 3 | "It depends on the community: Illinois makes medication help an optional service in assisted living." (assisted-living-medication-help-illinois) | Every "assisted living" in Illinois | 210 ILCS 9/70 "Service requirements": "An establishment must provide all mandatory services and may provide optional services, including medication reminders, supervision of self-administered medication and medication administration". Under 210 ILCS 9/10 "establishment" means a licensed assisted living or shared housing establishment and "does not mean ... (12) A supportive living facility as described in Section 5-5.01a of the Illinois Public Aid Code". The page body says the same ("These rules apply to assisted living establishments licensed under the Assisted Living and Shared Housing Act ... if your parent lives in a supportive living facility, this guide does not cover what applies there") | SCOPE DEFECT. The Act's optional-service rule covers only licensed establishments. The description drops "licensed", so it also covers Supportive Living communities, which many families call assisted living and which the Act excludes. The other two descriptions in this commit say "licensed". Corrected sentence: see Correction 1. |
| 4 | "Who may give medications, the insulin rule, and what to ask." | Pointer to page sections | Sections "Who may give the medications" and "Insulin" (9/70, 9/75) | same |
| 5 | "In licensed Illinois assisted living, a resident keeps the right to 24-hour access" (assisted-living-come-and-go-illinois) | Residents of licensed Illinois assisted living | 210 ILCS 9/95 "Resident rights": "nor shall a resident forfeit any of the following rights: ... (12) the right to 24 hours access to the establishment". Also 77 Ill. Adm. Code 295.6000 "The right to 24 hour access to the establishment and all common areas of the establishment" | same. The Act also covers shared housing; the description's scope is narrower, never wider. |
| 6 | "...and to privacy with visitors" | Same | 9/95(5) "the right to privacy with regard to mail, phone calls, and visitors" | same |
| 7 | "cars and signing out are set by each contract." | Same | 9/95 and 295.6000 do not mention cars or signing out. 295.2030(b) "The establishment contract shall also include: 1) Terms of occupancy, including resident responsibilities and obligations" | same. This matches the body text this commit did not change ("Neither list mentions cars, parking, signing out ... Those are set by each community in its contract"). |
| 8 | "Every licensed Illinois assisted living must provide..." (what-illinois-assisted-living-must-provide) | Every licensed Illinois assisted living | 9/70: "An establishment must provide all mandatory services ... whether provided directly by the establishment or by another entity arranged for by the establishment". 295.4020 "Mandatory Services": "Each establishment shall provide or arrange for the following mandatory services" | same. The Act's own verb is "provide". The body says "provide or arrange". |
| 9 | "3 meals a day" | Same | 9/10 "Mandatory services": "(1) 3 meals per day available to the residents prepared by the establishment or an outside contractor"; 295.4020(a) | same (figure 3 confirmed today) |
| 10 | "housekeeping, laundry" | Same | 9/10 (2) housekeeping "including, but not limited to, vacuuming, dusting, and cleaning the resident's unit"; (3) "personal laundry and linen services available to the residents provided or arranged for by the establishment" | same |
| 11 | "24-hour security" | Same | 9/10 (4) "security provided 24 hours each day including, but not limited to, locked entrances or building or contract security personnel" | same |
| 12 | "an emergency call system" | Same | 9/10 (5) "an emergency communication response system, which is a procedure in place 24 hours each day by which a resident can notify building management, an emergency response vendor, or others able to respond to his or her need for assistance" | same. "Call system" is a paraphrase of a required procedure, not of a required device. The answer text (not changed) uses the same words and quotes the full definition, and the tour questions ask how it works. Acceptable. |
| 13 | "and daily-living help." | Same | 9/10 (6) "assistance with activities of daily living as required by each resident" | same |

Links (d): the changed sentences contain no links. Canonical URLs are unchanged. All five pages exist on origin/main, and the branch is origin/main plus this one commit. The old titles appear nowhere else in _dist or the build sources, so nothing else goes stale.

Advice (e): titles and descriptions give no instruction about whom to call, by when or at what cost. The one piece of advice a family could act on is "it depends on the community" in row 3, and it holds once that description says "licensed". Recommended additions: none.

## Required corrections

1. assisted-living-medication-help-illinois, `desc` in build-guides.py (and the rebuilt meta, og and JSON-LD description). Replace with:
   "It depends on the community: Illinois makes medication help optional in licensed assisted living. Who may give medications, the insulin rule, and what to ask." (158 characters; check-guides.js allows 60 to 160)
   Source sentences: 210 ILCS 9/70 "An establishment must provide all mandatory services and may provide optional services, including medication reminders, supervision of self-administered medication and medication administration"; 210 ILCS 9/10 "establishment" "does not mean any of the following: ... (12) A supportive living facility as described in Section 5-5.01a of the Illinois Public Aid Code."

## Open item outside this commit (not a correction to a309600)

skokie-who-to-call has 8 Niles Township quotations (quotecheck items 16 to 23) that nobody could verify today, because nilestownshipgov.com serves a bot-check page to automated readers. quotecheck.py counted that page as readable ("0 unreadable"), so its summary hides the problem. Under rule (a) the quotations stand unverified until someone reads them on the township's own pages. This body text is already on main and this commit did not change it, so it does not decide this commit's verdict. Queue it: rereview:skokie-who-to-call, by a reader who can open nilestownshipgov.com in a browser.

Quotations in the changed sentences: 0. Quotecheck results on the five pages: 154, of which 145 FOUND, 1 NEAR MATCH accepted (line-end hyphen) and 8 NOT FOUND (unchanged Skokie body text, source unreadable).
Quotations checked: 154. Claims scope-checked: 13. Scope defects: 1. Corrections required: 1.
Verdict: publish-ready after corrections. One scope defect: the medication-page description must say "licensed" assisted living, because Section 70 covers only establishments licensed under the Act and supportive living is excluded. The other four changed sentences hold. The unverified Niles Township quotations on skokie-who-to-call are pre-existing body text and go to rereview:skokie-who-to-call.
Reader: agent in cse_014eaiSf3scpLm3ecZUYqzhj

## Reader check 2026-12-24

Commit 96d07b7 on claude/titles-query-words-20261224, read in a fresh clone at /tmp/reader-titles-2 (no repository file changed). quotecheck.py on assisted-living-medication-help-illinois: 14 quotations, 14 FOUND, 0 NEAR MATCH, 0 NOT FOUND, 5 cited pages, 0 unreadable; read in full. The changed sentence holds no quotation and no link. 210 ILCS 9/70 and 9/10 were fetched again today (not from cache): Section 70 source line "(Source: P.A. 103-886, eff. 8-9-24; 104-589, eff. 7-24-26.)", wording unchanged.

- Changed sentence (meta description, og:description and JSON-LD description in _dist, and `desc` in build-guides.py, all three copies identical, 158 characters): "It depends on the community: Illinois makes medication help optional in licensed assisted living. Who may give medications, the insulin rule, and what to ask." Source: 210 ILCS 9/70, heading "Sec. 70. Service requirements.": "An establishment must provide all mandatory services and may provide optional services, including medication reminders, supervision of self-administered medication and medication administration"; 210 ILCS 9/10, heading "Sec. 10. Definitions.", "Assisted living establishment" or "establishment" "does not mean any of the following: ... (12) A supportive living facility as described in Section 5-5.01a of the Illinois Public Aid Code." Same scope: the sentence now limits the optional-service rule to licensed assisted living (Illinois, state law, any payer), which is what Section 70 covers, and it matches the page body ("These rules apply to assisted living establishments licensed under the Assisted Living and Shared Housing Act ... if your parent lives in a supportive living facility, this guide does not cover what applies there"). The Act also covers shared housing, so the sentence is narrower than the source, never wider. Correction 1 is applied word for word.
- Second sentence of the description, "Who may give medications, the insulin rule, and what to ask.": unchanged by 96d07b7; points to the sections "Who may give the medications" and "Insulin" (9/70, 9/75). Same scope.
- Links (d): the canonical URL is unchanged and the page exists on origin/main. The old wording "optional service in assisted living" appears nowhere else in the branch (_dist, build-guides.py). No other file carries the description.
- Advice (e): "it depends on the community" is right for a family touring licensed assisted living; supportive living families are told in the body that the guide does not cover them. Recommended additions: none.

Quotations checked: 14. Claims scope-checked: 2. Scope defects: 0. Corrections required: 0.
Corrections verified
Reader: agent in cse_014eaiSf3scpLm3ecZUYqzhj
