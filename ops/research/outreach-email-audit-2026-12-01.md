# Outreach email audit, 1 Dec 2026

ESCG worker, task ACQ-379, session cse_014eaiSbjA9abjeV32bFu4CT. Read with the Gmail connector on 1 Dec 2026: every sent thread matching in:sent "evanstonseniorcareguide" (13 threads, each one message, no reply), each message in full (plain text, and the HTML of two), and the 8 unsent drafts. Organizations only: no address, name or message text of anyone is written here.

## Sent emails

| Organization | Sent | Identity that sent it | Visible text shows a google.com/url address | Tagged link |
|---|---|---|---|---|
| Evanston Senior Services (City of Evanston) | 18 Nov | other identity | yes | no tag at all (bare home page, wrapped) |
| North Shore Senior Center | 18 Nov | other identity | yes | no tag at all (bare home page, wrapped) |
| Northwestern University staff wellbeing (Senior and Adult Care) | 18 Nov | other identity | yes | no tag at all (bare home page, wrapped) |
| Evanston RoundTable letters desk (guest essay) | 18 Nov | other identity | yes | no tag at all (bare home page, wrapped); empty 'Phone (for verification only):' line |
| North Shore Village (NSV Network) | 18 Nov | other identity | yes | em-nsvn-1118, wrapped in the redirect |
| Family Service of Glencoe | 18 Nov | other identity | yes | em-fsg-1118, wrapped |
| City of Highland Park Senior Services | 18 Nov | other identity | yes | em-hp-1118, wrapped |
| City of Lake Forest, Dickinson Hall | 18 Nov | other identity | yes | em-lf-1118, wrapped |
| Evanston Public Library community directory | 18 Nov | other identity | yes | em-epl-1118, wrapped |
| Village of Morton Grove Family and Senior Services | 18 Nov | guide's own address | yes | em-1118j, wrapped |
| Village of Niles Senior Center | 20 Nov | guide's own address | yes | em-1120a#tour, wrapped |
| Open Communities | 25 Nov | guide's own address | yes (twice: site name and link) | em-1125a, wrapped |
| Village of Glenview Senior Services | 25 Nov | guide's own address | yes (twice: site name and link) | em-1125b#tour, wrapped |

Counts: 13 sent; 13 of 13 show a google.com/url redirect address as visible text; 0 of 13 have an intact tagged link (9 tags exist but sit inside the redirect, 4 emails carried no tag at all); 9 sent from the second identity (display name of an unrelated brand), 4 from the guide's own address. The redirects carry an expiry (ust) 24 hours after sending, so a recipient who clicks after a day gets Google's redirect warning page, if anything.

## Unsent drafts (8)

Every unsent draft in the account has the same defect: ACE Senior Care Navigators (em-1129c), Cornerstone Caregiving Northbrook (em-1201c), North Shore Senior Center follow-up (em-1130x), Morton Grove follow-up (em-1130w), Options for Aging (em-1129b), Edgewater Village Chicago (em-1129a, three links), City of Evanston Senior Services follow-up (em-1128c), and an old Open Communities draft (em-1122a, superseded by the 25 Nov send). The raw MIME of the ACE draft holds the redirect in both its plain-text and HTML parts, so this is what would be sent, not a display artefact.

## Root cause, tested

At 15:44Z on 1 Dec the worker created one test draft with no recipient through the Gmail connector's create_draft, holding a plain https link, an HTML anchor and a bare domain, read it back in RAW format and deleted it. All three were stored as https://www.google.com/url?q=...&source=gmail&ust=<creation time + 24 h>&sa=E (the anchor's visible text stayed clean, its href did not). So the connector rewrites every link at creation. Every Gmail draft made by a Claude session through this connector is broken, and making it again through the connector cannot fix it. The same pattern (ust = message time + 24 h) is in the sent emails of both identities.

## What follows

1. Do not send any draft made through the Gmail connector. Compose in Gmail's own window, from the guide's address, using the text in ops/proposals/ or growth.json (which holds plain links); after sending, open the sent copy and check that the visible text has no google.com/url.
2. The six follow-ups in ops/proposals/followup-*.md now work as corrected first emails: one clause saying the 18 Nov note had a broken link (and came from another address where true), then the site address and the tagged link as plain text.
3. The 0 replies and 0 em-* visitors (S11, scoreboard totals, PJ02, PJ07) are not a measurement of the email channel; they are annotated so.
4. The instruction in the task to "send the saved Gmail draft itself and never retype" is contradicted by the test above: the saved draft is the broken copy.
