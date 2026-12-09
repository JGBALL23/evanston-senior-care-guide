# Funnel baseline — how visitors are counted, and the first clean reading

Started 2026-10-31. One file, appended to, never rewritten: a row is a
measurement, and a measurement that was wrong stays in the record with a
note, so a later reader can see what was believed and when.

## What counts as what

The site has no analytics service, no cookie and no identifier. Each step a
visitor reaches requests one tiny file under `/t/`, and the host's request
log is where those requests are counted. That log classes every request by
user-agent category: `browser`, `tooling`, `crawler`, `ai-agent`,
`page-preview`, `other`.

Three kinds of number, never mixed:

- **RECORDED visitor event** — a request for `/t/landed.txt` (it only fires
  when the page's JavaScript ran, so a scanner that never runs the page does
  not send it) whose User-Agent is not our harness string and not classed
  `tooling`, `crawler` or `ai-agent`. This counts qualifying events, not
  people. It misses a person whose browser blocked the request, had
  JavaScript off, or left before the script ran, and it counts any
  automated client that runs JavaScript under an ordinary User-Agent.
  Nothing in it verifies that a human was present: a User-Agent is a
  self-description, and the filter only removes traffic that describes
  itself as a test or a bot.
- **RECORDED stage event** — the same filter applied to any later beacon
  (`assessment-started`, `assessment-completed`, `result-*`,
  `plan-visit-form-view`, `inquiry-submitted`, `pay-nav-*`). A stage count
  can never exceed the `landed` count for the same window; if it does, the
  window is contaminated and the row says so.
- **ESTIMATE** — page requests by `browser`-class agents. Scanners probing
  `/wp-admin/install.php` and `.env` paths are classed `browser` too, so
  this number is an upper bound on page views, not a count of people.

What zero means: a window with zero recorded `landed` events is a window in
which no qualifying visitor event was recorded. It is not proof that no real
person visited, and no row in this file may be read that way. The page
requests in the ESTIMATE column of the same row are the reminder: some of
them may have been people the beacon never saw.

What is never a business outcome: a beacon, a form view, a click to any
Westminster page. An inquiry is a stored record with consent. A tour is only
what Admissions confirms, by reference ID, and that is recorded elsewhere
(see the attribution proposal).

## Excluding our own test traffic

Every browser harness in this repository launches Chrome with one fixed
User-Agent, `ESCG-harness/1 (automated test; +https://evanstonseniorcareguide.com/)`,
and `test.js` fails if any harness drops it. Filter the log on that exact
string (the log's `UserAgent` filter is an exact match) and the harness
traffic disappears from every count. That is all the filter does: it
removes our own tests, which announce themselves. It does not verify that
what remains is human, and no reading may call traffic "human-verified" on
the strength of a User-Agent. Before 2026-10-31 the harnesses ran as
ordinary headless Chrome and were classed `tooling`; rows before that date
are excluded by category instead, which is coarser.

The three beacon files that nothing on the site fires any more
(`westminster-call-click`, `westminster-directions-click`,
`westminster-inquiry-form-click`) were removed the same day, because an
enumerating bot had fetched each of them once and they would have read as
visitors reaching a stage that no longer exists.

## Readings

| Window (UTC) | Recorded `landed` events | Recorded assessment started / completed | Recorded form views / inquiries | Estimate: homepage requests (browser class) | Notes |
| --- | --- | --- | --- | --- | --- |
| 2026-10-30 00:05 – 2026-10-31 00:05 | not usable | not usable | not usable | 67 | Contaminated: 1,496 of 1,949 requests were the test harnesses (classed `tooling`); the 27 completions and 31 form views are the harness runs. Recorded so nobody reads it as a day of visitors. |
| 2026-10-31 00:30 – 13:35 | **0** | 0 / 0 | 0 / 0 | 48 | First clean window since launch, no harness runs. 495 requests: 366 `browser` (84 were `/wp-admin/install.php` probes, a run of `.env` probes), 84 `other`, 32 `tooling`, 10 `crawler`, 3 `ai-agent`. No beacon request was recorded: zero qualifying visitor events, which is not proof that nobody came — the 48 homepage requests include scanners and may include people whose browser never ran the script. Two fetches of the levels guide were the only page reads beyond `/`. |

Proof the exclusion works: a tagged harness run against the live site at
14:17–14:19 UTC on 2026-10-31 produced 374 requests, every one carrying the
exact User-Agent above and nothing else in that window but a scanner; a
reading taken with the `UserAgent` filter set to that string drops all 374.
That shows the filter removes our tests. It shows nothing about what the
remaining traffic is.

The free hosting plan keeps 24 hours of log, so a row must be taken at least
daily or the window is lost. Until a scheduled snapshot exists (proposed,
not approved), rows are taken by hand during a working session.

## 2026-12-09: what three marks mean from now on, and one labelled test

A marked end-to-end test on the live site (one labelled submission, on the
owner's word) showed three counting faults. They are corrected in the same
change that added this section, so rows taken before and after it are not
comparable for these marks:

- `plan-visit-form-view` was requested when a result RENDERED, with the form
  two to four screens further down. Every row above therefore counts
  finished assessments (plus direct arrivals) in its "form views" column,
  not forms anyone saw. From this change it is requested once, when half of
  the form's first field is on screen below the fixed bar, or when a field
  is used. `direct-inquiry-form-view` follows the same rule and is a subset
  of it (arrivals by a tour link), so the two are never added together.
- `westminster-card-view` was requested when a matched result rendered. It
  is now requested when half of the card is on screen.
- `result-no_need` was never requested although its file existed; the
  no-need result is now counted like the other five.

The test itself, for anyone reading that day's log: 2026-12-09 02:04:55 to
02:06:15 UTC, twelve `browser`-class beacon requests whose tagged ones carry
`s=test-do-not-count`, one accepted POST to `/api/plan-visit` at 02:06:14,
and ten refused POSTs (400 and 422, sent on purpose with consent off) at
01:52 and 02:02 UTC. None of it is a visitor or an inquiry. The harness runs
of that night used the harness User-Agent and answered their own beacons
and POSTs inside the test browser, so they left page requests only.
