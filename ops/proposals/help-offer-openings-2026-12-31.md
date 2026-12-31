# Three openings of the same offer, each with its own arrival note (31 Dec 2026)

Prepared by the ESCG worker, session cse_014eaiSdq4R73u4TE7JhcJZg, task ACQ-2088. NOTHING HERE IS POSTED BY THE WORKER. The operator posts, one group at a time, after reading that group's rules again on the day and inside the posting pace in ops/state.json (no post on 31 Dec and 1 Jan). MMDD = the day it goes up.

THE OFFER (unchanged in all three): the request page https://evanstonseniorcareguide.com/help/, free, an email address only, the request passed to no community, every place that fits in alphabetical order, nothing ranked. Only the opening differs:

- OPENING A: the form in use (H5-RES of ops/proposals/help-posts-that-worked-2026-12-30.md, the town in the first words).
- OPENING B: what places print as a price, from the summary of the price page /senior-living-prices/.
- OPENING C: the State's record: a visit count is not a score; the report is 'View 2567'.

## Facts and their read dates

- /help/ read 31 Dec 2026 about 01:20Z (GET /api/find-help answered open: true): five short questions and an email address; every licensed place that fits, with its phone number, the starting price it prints and the State's record; free; no name and no phone number; no calls; passed to no community; alphabetical, nothing ranked; 17 towns from Bannockburn to Winnetka; each place's last yearly State inspection and 'every State visit, and how to open each report'.
- /senior-living-prices/ read 31 Dec 2026 about 01:20Z; its summary says 'Read on December 28, 2026': assisted living, 8 of 19 places print a starting price, from $4,800 to $7,875 a month; memory care, 9 of 19 print one, from $6,999 to $11,750 a month; 'A starting price is not the total cost. It is the lowest price a place prints, usually for its smallest apartment and often before care.'
- /senior-living-evanston/the-mather/ and /guides/check-illinois-inspection-records/ read 31 Dec 2026: in the State's lookup, the Surveys tab; 'View 2567' is the State's report; 'A report either says the place was in compliance on that visit or sets out each rule it did not meet.' /help/: 'Illinois calls for one every year'.
- RE-READ ON THE DAY OF USE: /help/ (open: true) and the price page's summary. If a figure has changed, write the new figure and its read date, or do not use opening B.

## Checks

Every text below: ops/operator/disclosure_check.py check, --kind fb for a group and --kind page for the Page: PASS (18 of 18). Words, link included: shown with each text (110 at most). No community is named; no tour link; the employer is not named (disclosure-policy.md point 4: /help/ is a general link, the default line alone).

## Measure

Each arrival note counted in ops/cloud.json scoreboard.help_by_source (loads of /help/, form starts, saved requests, families). One post per opening before a second of any opening in the same kind of venue. NOTHING IS SAID ABOUT A RATE before ten families have come through one opening.

## OPENING A: the form in use

### fb-res-evn-a-MMDD: Evanston residents' group (86 words; check fb: PASS)

```
For Evanston families looking at assisted living or memory care for a parent: a free page lists every State-licensed place that fits the towns, care and monthly range you choose, A to Z, with its phone number, its State record and the starting price it prints. Nothing is ranked.

Only an email address is asked for: no name, no calls, and your request goes to no community.

I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-res-evn-a-MMDD
```

### fb-res-wil-a-MMDD: Wilmette residents' group (86 words; check fb: PASS)

```
For Wilmette families looking at assisted living or memory care for a parent: a free page lists every State-licensed place that fits the towns, care and monthly range you choose, A to Z, with its phone number, its State record and the starting price it prints. Nothing is ranked.

Only an email address is asked for: no name, no calls, and your request goes to no community.

I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-res-wil-a-MMDD
```

### fb-res-win-a-MMDD: Winnetka residents' group (86 words; check fb: PASS)

```
For Winnetka families looking at assisted living or memory care for a parent: a free page lists every State-licensed place that fits the towns, care and monthly range you choose, A to Z, with its phone number, its State record and the starting price it prints. Nothing is ranked.

Only an email address is asked for: no name, no calls, and your request goes to no community.

I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-res-win-a-MMDD
```

### fb-res-glv-a-MMDD: Glenview residents' group (86 words; check fb: PASS)

```
For Glenview families looking at assisted living or memory care for a parent: a free page lists every State-licensed place that fits the towns, care and monthly range you choose, A to Z, with its phone number, its State record and the starting price it prints. Nothing is ranked.

Only an email address is asked for: no name, no calls, and your request goes to no community.

I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-res-glv-a-MMDD
```

### fb-res-lkf-a-MMDD: Lake Forest residents' group (87 words; check fb: PASS)

```
For Lake Forest families looking at assisted living or memory care for a parent: a free page lists every State-licensed place that fits the towns, care and monthly range you choose, A to Z, with its phone number, its State record and the starting price it prints. Nothing is ranked.

Only an email address is asked for: no name, no calls, and your request goes to no community.

I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-res-lkf-a-MMDD
```

### fb-page-a-MMDD: the guide's own Facebook Page (caption) (96 words; check page: PASS)

```
Looking at assisted living or memory care for a parent near Evanston? A free page lists every State-licensed place that fits the towns (17, Bannockburn to Winnetka), the kind of care and the monthly range you choose, in alphabetical order, with its phone number, its State record and the starting price it prints. Nothing is ranked.

It asks for an email address only: no name, no phone number, no calls, and your request is passed to no community.

Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-page-a-MMDD
```

## OPENING B: what places print as a price

### fb-res-evn-b-MMDD: Evanston residents' group (103 words; check fb: PASS)

```
For Evanston families looking at assisted living or memory care for a parent: on the guide's price page, 8 of 19 places near Evanston print a starting price for assisted living ($4,800 to $7,875 a month) and 9 of 19 for memory care ($6,999 to $11,750), as read on 28 Dec 2026. A starting price is not the whole bill. A free page sets each place's price against your range, A to Z, nothing ranked.

Email address only; no calls; passed to no community.

I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-res-evn-b-MMDD
```

### fb-res-wil-b-MMDD: Wilmette residents' group (103 words; check fb: PASS)

```
For Wilmette families looking at assisted living or memory care for a parent: on the guide's price page, 8 of 19 places near Evanston print a starting price for assisted living ($4,800 to $7,875 a month) and 9 of 19 for memory care ($6,999 to $11,750), as read on 28 Dec 2026. A starting price is not the whole bill. A free page sets each place's price against your range, A to Z, nothing ranked.

Email address only; no calls; passed to no community.

I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-res-wil-b-MMDD
```

### fb-res-win-b-MMDD: Winnetka residents' group (103 words; check fb: PASS)

```
For Winnetka families looking at assisted living or memory care for a parent: on the guide's price page, 8 of 19 places near Evanston print a starting price for assisted living ($4,800 to $7,875 a month) and 9 of 19 for memory care ($6,999 to $11,750), as read on 28 Dec 2026. A starting price is not the whole bill. A free page sets each place's price against your range, A to Z, nothing ranked.

Email address only; no calls; passed to no community.

I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-res-win-b-MMDD
```

### fb-res-glv-b-MMDD: Glenview residents' group (103 words; check fb: PASS)

```
For Glenview families looking at assisted living or memory care for a parent: on the guide's price page, 8 of 19 places near Evanston print a starting price for assisted living ($4,800 to $7,875 a month) and 9 of 19 for memory care ($6,999 to $11,750), as read on 28 Dec 2026. A starting price is not the whole bill. A free page sets each place's price against your range, A to Z, nothing ranked.

Email address only; no calls; passed to no community.

I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-res-glv-b-MMDD
```

### fb-res-lkf-b-MMDD: Lake Forest residents' group (104 words; check fb: PASS)

```
For Lake Forest families looking at assisted living or memory care for a parent: on the guide's price page, 8 of 19 places near Evanston print a starting price for assisted living ($4,800 to $7,875 a month) and 9 of 19 for memory care ($6,999 to $11,750), as read on 28 Dec 2026. A starting price is not the whole bill. A free page sets each place's price against your range, A to Z, nothing ranked.

Email address only; no calls; passed to no community.

I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-res-lkf-b-MMDD
```

### fb-page-b-MMDD: the guide's own Facebook Page (caption) (109 words; check page: PASS)

```
What do places near Evanston print as a price? On our price page, 8 of 19 places print a starting price for assisted living, from $4,800 to $7,875 a month, and 9 of 19 for memory care, from $6,999 to $11,750 (read on 28 Dec 2026). A starting price is not the total cost: it is usually the smallest apartment, often before care.

A free page sets each place's printed price against the monthly range you choose, alphabetically, nothing ranked. Email address only; no calls; your request goes to no community.

Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-page-b-MMDD
```

## OPENING C: the State's record

### fb-res-evn-c-MMDD: Evanston residents' group (108 words; check fb: PASS)

```
For Evanston families looking at assisted living or memory care for a parent: Illinois calls for a yearly State inspection of every licensed place, and how many visits a place has had is not a score. Each visit's report, "View 2567" in the State's lookup, says what was found. A free page lists every licensed place that fits your towns, care and range, A to Z, with its last yearly inspection and how to open each report. Nothing is ranked.

Email address only; no calls; passed to no community.

I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-res-evn-c-MMDD
```

### fb-res-wil-c-MMDD: Wilmette residents' group (108 words; check fb: PASS)

```
For Wilmette families looking at assisted living or memory care for a parent: Illinois calls for a yearly State inspection of every licensed place, and how many visits a place has had is not a score. Each visit's report, "View 2567" in the State's lookup, says what was found. A free page lists every licensed place that fits your towns, care and range, A to Z, with its last yearly inspection and how to open each report. Nothing is ranked.

Email address only; no calls; passed to no community.

I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-res-wil-c-MMDD
```

### fb-res-win-c-MMDD: Winnetka residents' group (108 words; check fb: PASS)

```
For Winnetka families looking at assisted living or memory care for a parent: Illinois calls for a yearly State inspection of every licensed place, and how many visits a place has had is not a score. Each visit's report, "View 2567" in the State's lookup, says what was found. A free page lists every licensed place that fits your towns, care and range, A to Z, with its last yearly inspection and how to open each report. Nothing is ranked.

Email address only; no calls; passed to no community.

I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-res-win-c-MMDD
```

### fb-res-glv-c-MMDD: Glenview residents' group (108 words; check fb: PASS)

```
For Glenview families looking at assisted living or memory care for a parent: Illinois calls for a yearly State inspection of every licensed place, and how many visits a place has had is not a score. Each visit's report, "View 2567" in the State's lookup, says what was found. A free page lists every licensed place that fits your towns, care and range, A to Z, with its last yearly inspection and how to open each report. Nothing is ranked.

Email address only; no calls; passed to no community.

I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-res-glv-c-MMDD
```

### fb-res-lkf-c-MMDD: Lake Forest residents' group (109 words; check fb: PASS)

```
For Lake Forest families looking at assisted living or memory care for a parent: Illinois calls for a yearly State inspection of every licensed place, and how many visits a place has had is not a score. Each visit's report, "View 2567" in the State's lookup, says what was found. A free page lists every licensed place that fits your towns, care and range, A to Z, with its last yearly inspection and how to open each report. Nothing is ranked.

Email address only; no calls; passed to no community.

I run Evanston Senior Care Guide, an independent educational resource; it currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-res-lkf-c-MMDD
```

### fb-page-c-MMDD: the guide's own Facebook Page (caption) (113 words; check page: PASS)

```
The number of State visits a place has had is not a score. Illinois calls for a yearly inspection of every licensed assisted living place, and each State visit's report ("View 2567" in the State's lookup) says whether the place met the rules on that visit or which rules it did not meet.

A free page lists every licensed place that fits your towns, kind of care and monthly range, A to Z, with its last yearly inspection and how to open each report. Email address only; no calls; your request goes to no community.

Evanston Senior Care Guide is an independent educational resource and currently receives no referral fees or commissions.

https://evanstonseniorcareguide.com/help/?ref=fb-page-c-MMDD
```
