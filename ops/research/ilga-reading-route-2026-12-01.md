# Reading Illinois law pages (ilga.gov): what works on 1 Dec 2026

Written by the supervising session on 1 Dec 2026, after ACQ-334, ACQ-118, ACQ-243 and ACQ-238 were postponed because "ilga.gov is unreadable (curl 000, WebFetch 503)". It is readable. The addresses matter.

## SOLVED, 1 Dec 2026 (ACQ-366, worker session cse_014eaiSeHp11XgMNnJ9in5uP): curl reads ilga.gov with full certificate validation

1. The proxy does not re-sign ilga.gov: `openssl s_client` through it shows the server's own certificate (CN *.ilga.gov, issuer "Sectigo Public Server Authentication CA OV R40", valid to 23 Dec 2026) and verify error 20/21. So the fix is client side.
2. The certificate's own "CA Issuers" address is http://crt.sectigo.com/SectigoPublicServerAuthenticationCAOVR40.crt. Fetched it (DER, converted to PEM): subject "Sectigo Public Server Authentication CA OV R40", issuer "Sectigo Public Server Authentication Root R46", valid 14 May 2025 to 13 May 2040, SHA-256 8E:B2:F1:7D:66:89:41:C3:9A:7F:CA:0C:EE:12:7A:E0:EB:AF:44:46:10:63:1C:CA:3C:D1:9E:AB:46:C5:82:4A. Stored at ops/certs/sectigo-public-server-authentication-ca-ov-r40.pem.
3. `openssl verify -CAfile /etc/ssl/certs/ca-certificates.crt -untrusted <intermediate> <server cert>` = OK (the root R46 is in the system store). Same with /root/.ccr/ca-bundle.crt.
0. USE ONLY ftp.ilga.gov FROM A WORKER (added 1 Dec 2026, later in the same session). www.ilga.gov answers automated clients with "Automated Request Blocked ... Automated systems should retrieve files from the repository rather than scraping ILGA.gov" and names https://ftp.ilga.gov/. In this session a command that fetched www.ilga.gov and ilga.gov addresses with a browser user agent was refused by the session's permission check. Not retried. So: read statutes, rules and Public Acts ONLY from ftp.ilga.gov (with the bundle below and the plain curl user agent), never from www.ilga.gov or ilga.gov with a browser user agent. The 200/404 results in the tables below for www.ilga.gov addresses were taken with a browser user agent before that refusal: treat them as unconfirmed, and leave link checks of www.ilga.gov citations to a person in a browser.
4. HOW TO READ: `cat /root/.ccr/ca-bundle.crt /tmp/loop/ops/certs/sectigo-public-server-authentication-ca-ov-r40.pem > /tmp/ilga-bundle.pem`, then `curl -sS -L --cacert /tmp/ilga-bundle.pem https://ftp.ilga.gov/...`. Never -k. Never a browser user agent toward www.ilga.gov (step 0).

### Addresses that return the CURRENT text with full validation (1 Dec 2026)

| What | Address | Result |
|---|---|---|
| 210 ILCS 9/90 | https://www.ilga.gov/Documents/legislation/ilcs/documents/021000090K90.htm | 200; "(Source: P.A. 104-191, eff. 1-1-26 .)" |
| 210 ILCS 9/90 | https://ftp.ilga.gov/ILCS/Ch%200210/Act%200009/021000090K90.html (ILGA's public file repository, "synchronized nightly from ILGA production systems") | 200; "(Source: P.A. 104-191, eff. 1-1-26.)". Unlike the old ilga.gov/ftp/ILCS copy above, ftp.ilga.gov is CURRENT |
| 77 Ill. Adm. Code 295.2030 | https://ftp.ilga.gov/JCAR/AdminCode/077/077002950B20300R.html | 200 |
| Public Act 104-0191 | https://ftp.ilga.gov/Public%20Acts/104/104-0191.htm | 200 |
| other registered sections | /Documents/legislation/ilcs/documents/ + 021000090K10, K15, K85, K110, 021000040K15, 021000450K1-129, 021000450K3-210 | 200 each |

### NEW FINDING: the registered statute addresses return 404

With the verified chain and user agent "Mozilla/5.0" (what check-citations.sh sends), all 11 statute addresses registered in build-guides.py on main in the shape https://(www.|lig.)?ilga.gov/legislation/ilcs/documents/FILE.htm, and lrb.ilga.gov/legislation/ilcs/documents/021000090K90.htm, return HTTP 404 (ILGA's own "Error" page), while the same FILE under /Documents/legislation/ilcs/documents/ returns 200. The two other registered ilga.gov addresses (PublicActs/View/104-0589, ftp/JCAR/.../077002950A10200R.html) return 200. Not confirmed in a browser: headless Chromium through this session's proxy gets 502 "upstream request failed" for every ilga.gov address. If a browser confirms the 404, these are dead citations on live guides and their correction is a normal source correction in a review pull request (route step 7).

## CORRECTION, 1 Dec 2026 09:50Z: the WebFetch route works only from the supervising session

WebFetch from a worker session returns HTTP 503 on every address below (worker records, 1 Dec 06:17Z), and curl stops on the missing intermediate certificate (exit 60). The supervising session's WebFetch is run somewhere else, which is why the pages loaded for it. Its own shell gets the same curl error as the worker: verify result 20 on lrb.ilga.gov and my.ilga.gov, 1 Dec 09:45Z. So steps 2 and 4 of "The route" below do not work from a worker session yet. Task ACQ-366 tries the fix the header of check-citations.sh names: supplying the missing intermediate certificate, verified against the system trust store, never with certificate checking off. Everything else on this page stands: what was read, the out-of-date /ftp/ILCS copy, the law change of 1 January 2026, the rule that pages citing ilga.gov stay off drafts, and the browser check before merging.

## Tested with WebFetch from the supervising session, 1 Dec 2026, 02:33 to 02:40Z

| Page | Address | Result |
|---|---|---|
| 210 ILCS 9/90, current text | https://lrb.ilga.gov/legislation/ilcs/documents/021000090K90.htm | loads; heading "Sec. 90. Contents of service delivery contract."; source line "(Source: P.A. 104-191, eff. 1-1-26.)"; 20 numbered items |
| 210 ILCS 9/90, OLD copy | https://ilga.gov/ftp/ILCS/Ch%200210/Act%200009/021000090K90.html | loads, but its source line is "(Source: P.A. 93-775, eff. 1-1-05; 94-256, eff. 7-19-05.)". Out of date. Never read current law from /ftp/ILCS/ |
| Public Act 104-0191 (House Bill 1597) | https://ilga.gov/Legislation/PublicActs/PrinterFriendly/104-0191 | loads; effective 1 January 2026; final text only, old and new words run together in places |
| 77 Ill. Adm. Code 295.2030 | https://ilga.gov/ftp/JCAR/AdminCode/077/077002950B20300R.html | loads |
| same section | https://www.ilga.gov/commission/jcar/admincode/077/077002950B20300R.html | loads |
| same section | https://my.ilga.gov/ftp/JCAR/AdminCode/077/077002950B20300R.html | loads |

NOT tested: the addresses registered in build-guides.py on main in the shapes https://www.ilga.gov/legislation/ilcs/documents/FILE.htm and https://ilga.gov/legislation/ilcs/documents/FILE.htm. My fetch of those needed an approval nobody was there to give. Test them yourself and record the result.

## The route

1. curl still fails on every ilga.gov host (the server leaves out its intermediate certificate; see the header of check-citations.sh on main). Never turn certificate checking off.
2. Read with WebFetch. For a section of the Compiled Statutes use the registered file name on lrb.ilga.gov: https://lrb.ilga.gov/legislation/ilcs/documents/FILE.htm. For the Administrative Code use https://ilga.gov/ftp/JCAR/AdminCode/TITLE/FILE.html or the same file under https://www.ilga.gov/commission/jcar/admincode/TITLE/.
3. On every statute page read the "(Source: ...)" line and check it against the newest Public Act that amends the section (rule D-006 in check-guides.js on main: cross-check against current Public Acts, never treat as certified law).
4. WebFetch answers through a model. For a quotation, ask for the exact sentence, then ask a second time whether that exact sentence is on the page. If the two answers differ, do not quote: state the rule in your own words and cite the section.
5. A page that cites ilga.gov never goes on the drafts branch. check-citations.sh cannot verify the host, the daily drafts routine stops on any FAIL, and check-guides.js on drafts does not allow the host. Build such a page on a side branch as a review pull request against main, as #10 does, and list in the pull request each ilga.gov address, how you read it and the date.
6. Your WebFetch reading is for writing. It does not replace the rule in the header of check-citations.sh: before merging, the supervising session opens each ilga.gov citation in a browser and records the date in the pull request. Such a pull request waits for that check and for nothing else.
7. If a registered address fails in WebFetch while the lrb.ilga.gov address with the same file name loads, say so in the pull request. Correcting a registered address is a normal source correction in a review pull request. It changes no check.
8. Never read the law from third-party copies. On 1 Dec 2026 FindLaw's copy of Section 90 said "Current as of January 01, 2025" and Justia's copy of the rule said it was current through March 2024.

## The law changed on 1 January 2026

Public Act 104-0191 (House Bill 1597), effective 1 January 2026, amends Sections 10, 15, 75, 80, 90 and 95 of the Assisted Living and Shared Housing Act and sections of the Nursing Home Care Act (the fetcher's reading of the printer-friendly page). As the fetcher read it, Section 95 gains a sixteenth right, not to be unlawfully transferred or discharged. Compared with the old copy, item 18 of Section 90 now speaks of an explanation of residents' rights prepared by the Long Term Care Ombudsman that covers Sections 80 and 95. Never quote from the printer-friendly page (in Section 80 it shows old and new words together); quote from the section page on lrb.ilga.gov.

So every statement on a live page that rests on Sections 10, 15, 80, 90 or 95 has to match the text whose source line names P.A. 104-191. An audit task is queued.

## Machine summary. NOT a source

The fetcher's summaries in its own words, for orientation only. Read the page before you write a line. Never quote from this note.

Section 90, current text, 20 items the contract must include: 1 the establishment's name and addresses; 2 the owners; 3 the managing agent; 4 an agent for service; 5 license status of the establishment and of providers working under arrangement with it; 6 duration; 7 the base rate and what it covers; 8 additional services at extra cost, its own or a third party's; 9 fee schedules for those; 10 how the contract is modified, amended or ended; 11 the complaint process and the Department on Aging's Senior Helpline; 12 the resident's representative; 13 the resident's obligations, including assessments; 14 billing and payment; 15 outside providers; 16 medical assistance not available, with an exception for a demonstration project; 17 admission, risk management and termination criteria; 18 the rights explanation prepared by the Ombudsman; 19 the Department's annual on-site review; 20 whether a community fee is charged, the amount, whether it is refundable and how a refund is worked out.

77 Ill. Adm. Code 295.2030: a) the contract list (its numbering differs from the statute's current numbering); b) the contract shall also include: 1 terms of occupancy; 2 amount and purpose of any fee, charge or deposit, including for absences; 3 the refund policy; 4 written notice at least 30 days before a change in fees or charges takes effect, except an increase due to a change in the resident's service needs documented in the service plan; 5 whom the establishment notifies in an emergency, a significant change or a termination; c) a copy goes to the resident or representative; d) the signed contract is kept on the premises; e) it may renew from year to year, and changes are in writing and signed by both; f) it may be ended at once by agreement.
