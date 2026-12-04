# F687: Suburban newspapers beyond the RoundTable and Evanston Now (4 Dec 2026)

## Source
Each paper's own pages, read 4 Dec 2026 (curl, desktop user agent; nothing submitted):
- Daily Herald: dailyherald.com/contact-us/, /submit-article/ (from /share/), /submit-press-release/, /submit-letter-to-editor/, /submit-a-news-tip/, /ask-question/, /events/, /about-us/, /opinion/letters-to-the-editor/, the Evanston location page, and /author/contributed-content/ pages 1-6 (18 Nov to 2 Dec 2026).
- Chicago Tribune and its suburban (former Pioneer Press) pages: chicagotribune.com/contact-us/, /contact-suburban-pubs/, /2024/01/01/submit-a-letter-to-the-editor/ (letters criteria), /opinion/letters-to-the-editor/, /events/, the Evanston location page.
- Journal & Topics: journal-topics.com home and /contact-us/.
- North Shore Weekend: northshoreweekend.com now redirects to jwcmedia.com; jwcmedia.com/contact-us/.
- The Record North Shore: therecordnorthshore.org home, /contact-us/, /faq/.
- The Daily Northwestern: dailynorthwestern.com/contact/ (desk inboxes decoded from the page), /category/city/ (via WebFetch).
- Ours: ops/growth.json (em-1128a shipped, em-1128b ready, its "third and last proposal in this class" line); the PDF evanston-who-to-call.pdf (200, one page, read today).

## The idea
A suburban paper can carry a free resource only through a published general route that takes outside material: a contributed-content inbox, a press-release or desk inbox, or a calendar. Letters pages want opinion, not notices, and the Tribune's says it does not want "self-serving advocacy pieces". The item must reach Evanston readers to be worth an operator send.

## What each paper takes

| Paper | Coverage of Evanston / North Shore | Route (general, from its own page) | Rules | Verdict |
|---|---|---|---|---|
| Daily Herald | Northwest and west suburbs (Arlington Heights base). Evanston page shows staff and wire stories only; in 6 pages of contributed content (18 Nov-2 Dec) no Evanston item, 2 Glenview, 1 Northbrook. Publishes outside groups' notices daily (e.g. Hanover Township holiday meal boxes, 2 Dec). | Press release or story: usercontent at dailyherald.com (Submit an Article). Letters: fencepost at dailyherald.com. Tips and questions: onlineeditors at dailyherald.com. Events: /events/ page (listing tool not readable without scripts). | Press release must include full name, organization, email and a valid phone number; may be edited; no guarantee. Letters: 300 words max, full name, email, town, phone; none anonymous. | WATCH: a real free route, but its readers are not in Evanston and the sheet is Evanston-only; it also needs a phone number (Joseph's to give) and would exceed the press-class limit. Reopens if the guide has a north-suburbs who-to-call sheet, or contributed content starts showing Evanston/North Shore items. |
| Chicago Tribune, suburban pages (Pioneer Press titles folded in) | Strong: an Evanston staff writer files several stories a week (Evanston page, 27 Nov-3 Dec). | Letters: letters at chicagotribune.com or the form on the criteria page. Events: /events/. Evanston news: only a named local news editor's address on the suburban contacts page; no general suburban newsroom inbox. | Letters: 400 words max, typed in the email (no attachments), full name, city, state, phone; "not looking for" self-serving advocacy pieces or open letters. | DROP for now: the Evanston route is a named person's address (excluded); a letter about our own sheet is the self-serving piece the criteria refuse; the guide holds no event. Reopens if the Tribune publishes a general suburban news or community inbox. |
| Journal & Topics | Des Plaines, Park Ridge, Niles, Glenview, Mount Prospect, Arlington Heights and other northwest towns; not Evanston. | News tips, press releases, photos: journalnews at journal-topics.info. Event calendar page. Letters: a named editor's address (excluded). | Letters need a phone number for verification; no other rules on the page. | DROP: no Evanston coverage; the sheet is Evanston-only. Reopens with a Niles Township or Glenview version of the sheet. |
| North Shore Weekend (JWC Media) | North Shore, Barrington, Hinsdale lifestyle and society. | None: the contact page lists only named editors and a newsletter sign-up. | n/a | DROP: luxury lifestyle titles, no general submission route. |
| The Record North Shore (nonprofit) | Glencoe, Highland Park, Highwood, Kenilworth, Northfield, Skokie, Wilmette, Winnetka; not Evanston. | General questions and news tips: newsroom at therecordns.org, or the contact form. | FAQ: "We do not" accept op-eds or letters; tips welcome to guide reporting; business sponsorship is paid. | WATCH: no letters, no listings, no Evanston. Reopens with a Skokie/Wilmette version of the sheet. |
| The Daily Northwestern | Evanston city desk (City section: Woman's Club of Evanston bazaar, 2 Dec; Evanston older adults story, 27 Oct, cited in F532). Readers mostly students; prints in academic weeks, online all year. | News tips, press releases, story ideas: managing at dailynorthwestern.com or the desk inboxes; City Desk: city at dailynorthwestern.com. Letters and guest columns: opinion at dailynorthwestern.com. | None stated for tips. | ACT: the one paper here with a general inbox for press releases and an Evanston desk. Proposal np-1209a. |

## Us today
- Press-class tips: em-1128a (RoundTable, shipped 3 Dec), em-1128b (RoundTable, ready, not before 6 Dec); em-1128b's record allows "at most one more" before a response is seen (ops/growth.json, ops/proposals/em-1128b-roundtable-tip.md).
- Earlier verdicts: F280 Patch watch; F314 senior press drop; F399 WBEZ drop; F407 named the Daily Herald and Journal & Topics without reading their pages (this note reads them); F639 public access watch.
- No outlet in this note appears in growth.json or state.json (grep, 4 Dec).

## The gap
No paper outside Evanston's own two carries Evanston notices, and the sheet is Evanston-only, so the regional papers' working routes (Daily Herald, Journal & Topics) reach the wrong readers. The one unused Evanston newsroom with a general inbox is The Daily Northwestern's City desk.

## One test
np-1209a: send the sheet to the City desk (operator, email, from 9 Dec, after em-1128b). Metric: visits on ref=np-1209a and any Daily Northwestern mention of the sheet or guide by 15 Jan 2027. Kill: no reply, no mention and under 3 visits by 15 Jan 2027; then no further Daily Northwestern contact on this topic.

## Needs Joseph
Nothing for np-1209a (it goes out in his name like em-1128b). The Daily Herald route would need his phone number; not asked for now (WATCH).

## Not applied, and why
- Paid routes (Daily Herald and Tribune classifieds, Tribune paid partner content, The Record sponsorships): spending.
- Named editors' addresses (Tribune suburban Evanston editor, Journal & Topics letters editor, JWC editors, The Record's editor in chief): personal addresses are excluded.
- Letters to any paper about our own sheet: self-promotion by the letters pages' own criteria (Tribune) or not accepted (The Record).
- Event calendars: the guide holds no event.

Verdict: act (np-1209a prepared; its ready item for growth.json is in the F687 result JSON for the supervisor to merge; Daily Herald and The Record on watch).
