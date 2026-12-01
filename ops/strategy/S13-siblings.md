# S13: one family, several deciders (passing the guide to a sibling)

Worked 1 Dec 2026 by the ESCG worker (cse_014eaiScovS4XD9jwFboYvDL). Verdict: **watch** (the first build is small, but it adds a counted event, which only Joseph can ask for).

## Source
- acquisition.com/training/leads (read 1 Dec 2026): the free $100M Leads course lists a "Referral Playbook" lesson; only its title is readable from here. The idea used below is the course's general point that the cheapest new person is the one an existing one brings.

## The idea
The person who already found you is the best route to the next one, if passing you on is easy and feels like helping, not selling. For a parent's care, the "next one" is usually a brother or sister who has to agree.

## Us today (main 71be59e, read 1 Dec 2026)
- No page or tool has a way to pass it on: no share link, no mailto: or sms: link, no navigator.share call (searched app.js, nav.js and build-guides.py).
- What a daughter would want a brother to see: the cost calculator's result for their chosen care and years (the inputs are not in the URL); the tour checklist PDF (a plain URL, already easy to forward); a guide's short answer (a plain URL); the assessment result (deliberately never leaves the browser: its answers describe a parent's health and daily life, so it must never be put into a link).
- Use so far: 2 checklist opens, 1 assessment start, calculator no data (scoreboard 22-30 Nov).

## Which to build first
A "Send this page to a brother or sister" line under each guide's short answer that opens the reader's own mail or messaging app with a short prewritten message and the page's address carrying ?ref=sib (no form, nothing typed into the site, nothing stored). Counted only as arrivals with s=sib on the page they open, which the existing landed beacon already records; no new event is needed for that half. Counting the clicks themselves would add a new counted event, a change to what the site counts, which goes to Joseph as a "Look at these" item and is never proposed by the worker on its own.
Second: the calculator could put its inputs (care type, years, increase) into the URL so a sibling sees the same estimate; it holds no personal data, but it is a change to a live tool.

## One test (not started)
The share line on the five guides with the most Facebook and search arrivals. Metric: genuine arrivals with s=sib in 30 days. Kill: fewer than 3 in 30 days.
Why it waits: guide pages are built from build-guides.py's site-wide template, which the worker never edits on drafts; on main it is a change to every guide page, and with 34 genuine visitors in nine days the result could not be read inside 30 days. Reopen when guide arrivals reach about 100 a month.

## Needs Joseph
Nothing now. Later, only if click counting is wanted: a yes to one new counted event.

## Not applied, and why
Sharing the assessment result (personal health information in a URL); asking readers for a sibling's email (the site collects no contact details outside the tour form).

## Reopens when
Genuine guide arrivals reach about 100 a month (scoreboard), so a 30-day test can be read.
