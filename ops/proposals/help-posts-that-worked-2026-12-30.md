# The posts that brought requests for help, and five more in their form (30 Dec 2026)

Prepared by the ESCG worker, session cse_014eaiSbsh7Pkb8An3aPpUA6, task ACQ-2072. NOTHING HERE IS POSTED BY THE WORKER. The operator posts, one group at a time, after reading that group's rules again on the day, inside the posting pace in ops/state.json (due.post_next: no post on 31 Dec and 1 Jan; back inside the pace from 2 Jan).

## 1. The posts that carried the /help/ link

Sources: ops/state.json posts[33..36] (texts, times, approvals); ops/state.json measurement_notes[4] (the page's first day, 29 Dec 15:30Z to 30 Dec 01:40Z, host totals, marked test left out); ops/state.json log of 30 Dec 18:22Z (one saved request through fb-rp-1230, matched by one notice in the mailbox); the host's totals read by this session for 29 Dec 18:44Z to 30 Dec 18:44Z (Netlify, browser class, the six marks /t/help-*.txt by their ?s= note; totals only, counts of requests, not of people).

| tag | where | went up (UTC) | seen by members from | loads of /help/ (first day / last 24 h) | form started (last 24 h) | saved (last 24 h) | text |
|---|---|---|---|---|---|---|---|
| fb-esn-1229 | Evanston/Skokie neighbours group, public, no rules section | 29 Dec 15:59Z, Tue 09:59 Chicago | at once | 4 / 3 | 2 | 2 (one family, two sends a minute apart) | 701 bytes, 114 words; first words "For Evanston and Skokie families looking at assisted living or memory care for a parent"; the three choices; "Nothing is ranked."; a separate privacy line |
| fb-rp-1230 | Rogers Park neighbourhood news group, admins approve, rule asks for sources | 30 Dec 16:09Z, Wed 10:09 Chicago | approved before 17:47Z | - / 3 | 1 | 1 (the second family, 17:32Z) | 999 bytes in the prepared text (1,155 bytes as posted, with a line naming the State's lookup); first words "Rogers Park families:"; says plainly it covers no Chicago places and that the 17 towns lie north of Howard Street; "No place is rated above another." |
| fb-nsw-1229 | North Shore events group, admins approve, promotion allowed | 29 Dec 15:47Z | approved between 29 Dec 22:12Z and 30 Dec 16:10Z | 1 / 0 | 0 | 0 | 903 bytes, 153 words, the longest of the 29 Dec texts; first words "For North Shore families starting to look at"; region, not a town |
| fb-pro-1229 | a personal profile, public | 29 Dec 16:05Z | at once | 2 / 0 | 0 | 0 | 691 bytes; first words "If you or someone you know"; asks to pass it on |

The one load of fb-nsw-1229 came while the post was still pending with the admins: the platform's or the admins' load, not a member's. A mail tag (em-help-123028, not a post) shows 2 loads and 1 start in the same 24 hours and no save; it is outside this table.

What differs between the two that brought a request and the two that did not: (a) both name the reader's own place in the first words (a town pair; a neighbourhood), the two others name a region or nobody; (b) both went to a neighbourhood group of residents, the two others to an events group and to a personal profile; (c) one was live at once and one approved within about 1.5 hours, while fb-nsw-1229 sat with its admins for most of a day; (d) the hour (about 10:00 Chicago on a weekday) was the same for all four, so it does not separate them; (e) length does not separate them either (701 and 999 bytes brought a request, 691 and 903 did not).

WHAT TWO REQUESTS CAN SHOW (fact): that a single neighbourhood-group post with this offer can bring a family to send a request within a day, twice in two groups. WHAT THEY CANNOT SHOW (unknown): which of (a) to (c) did it, if any; a rate per post or per member (the groups' sizes and how many members saw each post are not known); whether a second post in the same group would do it again; whether the families who asked will tour or move. HYPOTHESIS, to be tested by the posts below: a post in a residents' group of one town, with the town in its first words, live at once or approved within hours, brings a request more often than one in a regional or events group.

## 2. Five new texts in the form of fb-esn-1229 and fb-rp-1230

Form kept: the town in the first words (the operator writes the group's own town for <TOWN>, one of the 17 towns the page offers); the choices named (towns, kind of care, monthly range); what each place gets; nothing ranked; a separate short privacy line; the default line; the link last with its own tag. No community named, the employer not named, no tour link (disclosure-policy.md point 4: /help/ is a general link, the default line alone).

Facts read on the live page https://evanstonseniorcareguide.com/help/ on 30 Dec 2026 at about 18:50Z (GET /api/find-help answered open: true): five short questions and an email address; every licensed place that fits, with its phone number, the starting price it prints and the State's record; the answer on the page at once, or by email by the end of the next working day while its records are being read again; free; no name and no phone number; no calls; the request is passed to no community; every place that fits in alphabetical order, nothing ranked; 17 towns from Bannockburn to Winnetka; assisted living, memory care or not sure yet; a monthly range that the printed starting prices are set against; what is entered is deleted after 30 days. Re-read the live page on the day of use; if any of these has changed, do not use the text. MMDD = the day it goes up.

### H5-RES: a town's residents' group (tag fb-res-<town3>-MMDD, e.g. fb-res-wil-0105)

```
For <TOWN> families looking at assisted living or memory care for a parent: I made a free page where you pick the towns, the kind of care and a monthly range, and it lists every State-licensed place that fits, in alphabetical order, with its phone number, what the State's record shows and the starting price it prints on its own site. Nothing is ranked.

No name, no phone number and no calls: it asks for an email address only, and your request is passed to no community.

I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-res-TOWN-MMDD
```

### H5-CG: a family caregivers' group in or near the 17 towns (tag fb-cg-MMDD)

```
For <TOWN>-area caregivers whose parent may need more help than home can give: a free page sorts out the first round of looking. Choose the towns, assisted living or memory care (or not sure yet), and a monthly range, and you get every State-licensed place that fits, A to Z, each with its phone number, its State inspection record and, where it prints one, its lowest price, set against your range. No place is rated above another, and a starting price is not the whole bill.

It asks for an email address only: no name, no phone number, nobody calls, and no community is sent your request.

I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-cg-MMDD
```

### H5-FTH: a faith community's members' group, only where its rules allow members to share a resource (tag fb-fth-MMDD)

```
For <TOWN> families in our community who are starting to look at assisted living or memory care for a mom or dad: a free page lists every place the State licenses for that care in the towns you choose, in alphabetical order, with the same facts for each: its phone number, its State record and the starting price it prints. It ranks nothing and recommends nothing.

Free, with an email address as the only contact detail. No calls, and your request goes to no community.

I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-fth-MMDD
```

### H5-NBR: a neighbours' or block group, only where its rules allow a free resource to be shared (tag fb-nbr-MMDD). Not for gift-only groups (buy-nothing groups' own rules allow gifts and asks, not offers of a service: read the group's rules first)

```
<TOWN> neighbours: if you are helping a parent look at assisted living or memory care, a free page does the first search for you. Pick the towns (17 of them, <TOWN> among them), the kind of care and a monthly range, and it shows every State-licensed place that fits, alphabetically, with its phone number, the State's record and the starting price it prints. Nothing is ranked.

Only an email address is asked for: no name, no phone, no calls, and the request is passed to no community.

I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-nbr-MMDD
```

### H5-55: a group for people over 55 in one of the 17 towns (tag fb-55-MMDD)

```
For <TOWN> residents thinking ahead about assisted living or memory care, for yourself or someone close: a free page lists every State-licensed place that fits the towns, the kind of care and the monthly range you choose, in alphabetical order, each with its phone number, its State inspection record and the starting price it prints on its own site. It ranks nothing, and a starting price is not the total cost.

No name and no phone number: an email address only. Nobody calls, and your request is passed to no community.

I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-55-MMDD
```

Measure for each: loads of /help/, form starts and saved requests with its tag within 48 hours of the hour members can see it (not reactions). A post whose group holds it with the admins is counted from its approval. Read with the HYPOTHESIS in part 1: one post per kind before a second in any kind.

## 3. Groups in the 17 towns that can be read without an account

None could be read today. Facebook groups' member lists, rules and posts open only with an account, and the worker has none and makes none. One public news page (ABC7 Chicago) reports a Buy Nothing group in Evanston; buy-nothing groups are for gifts and asks, so H5-NBR is not for them unless their own rules say otherwise. The Buy Nothing Project's own directory and the local Freecycle pages were not opened as groups to post in. The operator looks in the browser: for each kind above, a group of one of the 17 towns whose rules allow sharing a free resource, and records its rules in ops/state.json venues before any text is used.
