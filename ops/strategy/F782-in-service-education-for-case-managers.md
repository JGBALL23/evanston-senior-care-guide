# F782 The in-service / lunch-and-learn for hospital case managers (4 Dec 2026)

ESCG worker, cse_014eaiSeGXc5V9qpr9uQEtHK. PRACTICE study.

## Source
Read with curl on 4 Dec 2026 (all HTTP 200):
- VITAS Healthcare, page for case managers, discharge planners, care coordinators and nurse navigators: https://vitas.com/for-healthcare-professionals/benefits-of-hospice-and-palliative-care/case-management (lists the case manager's own metrics it helps with, and "monthly complimentary, CCMC-accredited, continuing education presentations" for case managers).
- VITAS, free CE/CME webinars: https://vitas.com/for-healthcare-professionals/education-and-training/earn-continuing-education-credits-for-training-in-end-of-life-care (one-hour webinar, 9 Dec, credit for nurses, social workers and certified case managers; "nearly 70" customizable presentations through the local representative).
- VITAS, previous webinar materials: https://vitas.com/for-healthcare-professionals/education-and-training/access-previous-continuing-education-webinar-materials (summaries and slides kept open for review at any time).
- Commission for Case Manager Certification (CCMC), Guide for Pre-Approval, Jan 2026 PDF: https://yourcommission.org/sites/commish/files/images/CEAP%20Guide%201.2026%20-%20FINAL%20FOR%20WEB.pdf (approval requirements; in-service category; learning outcomes "in objective, observable terms"; content "free from any commercial bias"; vendor fairs and product-based programs not approved; minimum 30 minutes; review fee $125 per program; content domains incl. transitions of care, community-based agencies, public benefit programs).
- California Association for Health Services at Home (CAHSAH), 2026 conference session "Ethical Marketing in Hospice" (24 Jun 2026) deck: https://www.cahsah.org/file/secure/h600-ethical.pdf (the lunch-and-learn scenario; what makes education compliant; "Building referral relationships: provide education, deliver consistent service, communicate outcomes, focus on partnership, not incentives").

Could not be read on 4 Dec 2026: cmsa.org (403; F725 already found its Standards behind a login); iadvanceseniorcare.com article on hospital referral sources (403, Cloudflare); AxisCare tip sheet on referral sources (403); Relias Media articles (403); Florida Hospice association "muffin marketing" session page (404). Read but empty of guidance: AAPC/Eli's "In-Service" item (only audioconference listings); acmaweb.org home (no vendor-education policy found on it).

## The idea
Hospice and home-health liaisons get time with hospital case managers by teaching, not pitching: a short session on something the case manager is measured on or must explain to families (readmissions, eligibility, transitions of care, benefits). What makes the case manager accept it, in the practitioners' own guidance: it is free and open to the whole team, it states beforehand what the attendee will be able to do afterwards, its content sits inside the case manager's own practice domains, it is free of promotion and of any expectation of referrals, and it is short (CCMC counts from 30 minutes; meals and introductions do not count). Accredited credit is the strongest hook but costs a fee and an application per program. VITAS also keeps the material available afterwards, so the session outlives the hour. CAHSAH's test for the meal is value and intent: "The issue isn't the lunch" but whether something of value is given to influence referrals.

## Us today
- PJ08 written offer to case managers: the by-situation block (nine family questions, one free page each) in ops/proposals/for-professionals-by-situation.md; the call script for the two Evanston hospitals, phone only, Joseph's, in ops/proposals/hospital-case-management-call.md (rewritten 4 Dec by F767 to ask a question first).
- About 25 cold referrer emails, no human reply (growth.json ready list and the 4 Dec addendum cited in ops/strategy/F774-dietrich-peso-earned-media.md); 32 email drafts ready, so the ready_stock_hold limit (15+) forbids a new email draft or roster proposal (ops/growth.json, limits/ready_stock_hold).
- CE credit as an offer: F655 (ops/strategy/F655-social-work-ce.md) could not read the Illinois rule; watch.
- Academic detailing (in-person, asking first) already studied: ops/strategy/F767-academic-detailing.md.
- Planner PDF still 404 live (checked 4 Dec 2026: https://evanstonseniorcareguide.com/downloads/senior-living-planner.pdf); who-to-call PDF 200.
- The who-to-call PDF already sorts three separate safety hotlines by where the parent lives (community, nursing facility, Supportive Living) (live PDF read 4 Dec 2026).

## The gap
Our written offer hands a case manager nine links but never says what the team will be able to do after ten minutes with them, never names the case manager's own work (transitions of care, benefits, community agencies, which are CCMC domains) and never says plainly that no referral is expected and the whole team may use it. That is the part of an in-service that makes it acceptable to a case management department; the lunch, the presenter and the credit are not ours to give.

## Proposed change
File: /tmp/loop/ops/proposals/for-professionals-by-situation.md (existing; not an email draft). Insert a new section directly before the line `## Why`.

Old text (exact):
```
## Why
```
New text (exact):
```
## For a team meeting (added 4 Dec 2026, F782)
Optional paragraph after the block, for case management, social work or intake teams only, and only where the email's own word limit allows (not in the SPIN template). Liaisons offer case managers short in-service sessions; the published norms ask for outcomes stated in advance, content inside the case manager's own work, no promotion, no expectation of referrals, and the whole team welcome (CCMC Guide for Pre-Approval 2026; CAHSAH "Ethical Marketing in Hospice" 2026; VITAS case management pages; all read 4 Dec 2026, ops/strategy/F782). The written version, with no presenter and no meal:

> If it helps a team huddle: the list above takes about ten minutes to walk through. Afterwards anyone on the team should be able to (1) say which Illinois hotline takes a safety worry for a parent at home, in a nursing facility, or in Supportive Living; (2) explain why time under observation does not count toward Medicare's three inpatient days for a rehab stay; (3) tell a family what Medicare pays toward assisted living ($0) and where to ask about Medicaid instead. Each answer is on the page linked, with its source. No referral is expected, no community is named or ranked, and it carries no continuing education credit.

Facts checked 4 Dec 2026: (1) live who-to-call PDF (APS 1-866-800-1409 community; IDPH 1-800-252-4343 nursing facility; HFS 1-844-528-8444 Supportive Living); (2) guides/hospital-discharge-not-safe-to-go-home and guides/nursing-homes-evanston (Medicare.gov SNF page); (3) guides/does-medicare-pay-for-senior-care ("Medicare pays $0 toward assisted living") and guides/illinois-medicaid-long-term-care.

## Why
```

## One test
Metric: human replies from case management, social work or intake teams that mention a team, huddle or meeting, and genuine visits on the send's tag, for sends that carry the paragraph against those that do not (operator records which sends carried it in growth.json). Kill date 31 Jan 2027: if five sends with the paragraph draw no reply and no tagged visit, remove the section.

## Needs Joseph
Nothing now. A real lunch-and-learn or in-service at Saint Francis or Endeavor Evanston would be his alone (in person, his time, and any food is spending); not proposed. If a case manager asks for one, the outline is the paragraph above.

## Not applied, and why
- CCMC or social work CE credit: an application and a $125 review fee per program (spending, and an account); F655's Illinois rule still unread.
- Lunch, coffee or any item of value: spending, and CAHSAH's whole point is that value given to referral sources is where compliance risk lives.
- Recurring monthly sessions and liaison visits: in person, Joseph's; the one-follow-up rule stands.
- Talking about any community or Westminster Place in the session: excluded by rule; the disclosure line stays on every email.

## Verdict
ACT: one small change to an existing proposal file (the written in-service paragraph), test to 31 Jan 2027. Not added to the ready list, so the ready_stock_hold limit is untouched.
