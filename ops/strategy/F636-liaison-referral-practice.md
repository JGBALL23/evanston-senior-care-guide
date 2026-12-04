# F636: how physician liaisons earn referrals, and what it changes about PJ08 follow-ups

ESCG worker, 4 Dec 2026. Bottleneck (S11): reach and referrers; about 25 referrer emails, no human reply (ops/strategy/inspect-log.md, 4 Dec; ops/cloud.json scoreboard.totals).

## Source

Read 4 Dec 2026:
- MGMA (Medical Group Management Association, a professional body), "Communication lays the groundwork for successful physician referral strategies", https://www.mgma.com/articles/communication-lays-the-groundwork-for-successful-physician-referral-strategies (dated 12 Mar 2020).
- VGM (healthcare member group), "Effective Physician Liaison Strategies for Sustainable Referral Growth", https://www.vgm.com/communities/opga/enhancing-referral-relationships-through-effective-physician-liaison-strategies/ (dated 19 Nov 2024).
- BD Emerson (practitioner consultancy), "Physician Liaison Programs That Actually Move Referrals", https://www.bdemerson.com/article/physician-liaison (dated 18 Aug 2026; read in two parts).
- United Hospital Fund, Next Step in Care, "Referring Patients and Family Caregivers to Community-Based Services: A Provider's Guide" (2013), served at https://www.capc.org/documents/download/1284 (PDF text extracted locally). This is the referrer's side: what discharge and social-work staff are told to do with outside resources.
- Not readable: McKnight's "Discharge planners just want to be your friend" (HTTP 403). Search results were used only to find pages.

## The idea

- Referrers send people to those they trust, and trust is built over repeated contact, in person first, then on a steady rhythm. Practitioners set the cadence by account value: VGM describes weekly updates and monthly visits; BD Emerson monthly for "split" accounts and quarterly for loyal ones. Nobody earns a referral from one cold contact.
- What a liaison brings is not a brochure but problem-solving for the office: a direct line, faster callbacks, simpler forms, fixing what went wrong, and listening for why the office sends people elsewhere. VGM says plainly that gifts and meals now count for less than real help.
- Target by fit and behaviour: MGMA sorts sources into loyal, split and never, and advises leaving the "nevers" alone. VGM: persist, but move on from offices that do not respond.
- The referrer's own job (UHF): keep a current list of local resources, follow up on whether families reached the service. An outdated list is "more of a barrier than a help".
- Measure what referrers do (referrals by source against a baseline), not how many visits were made.

## Us today

- Rules (ops/state.json outreach.rule): published general or role addresses only; at most one follow-up, after 7+ days, only if useful, none after a decline. The worker never calls or visits; phone-only offices go to Joseph's ONLY YOU list (state.json outreach.phone_only).
- Contacts: about 25 emails, 0 human replies, 2 auto-replies (inspect-log 4 Dec). Five follow-ups prepared for 7 Dec carrying the planner (F575, F592), which still answers 404 live.
- No record shows Joseph meeting any referrer office in person, and no list of which offices are "warm" (an auto-reply, a reply, a tagged visit) versus silent.
- What we can bring an office: the who-to-call sheet (live, numbers re-read 3 Dec 2026 with sources) and, once merged, the planner.

## The gap

1. Cadence: liaisons expect several touches, starting face to face. We allow one email and one follow-up, and nothing in person. Within the rules, email alone cannot reproduce the practice; only Joseph can add the in-person step.
2. What counts as value: liaison practice says to solve the office's problem. Our follow-ups bring a new page (good) but never offer to fix the office's own list, nor to tell them when a number on the sheet changes, which is the upkeep UHF says referrers struggle with.
3. Targeting: we spread one email across many classes. Practice says to concentrate on the few offices that already send families toward local resources, and to drop the silent.
4. Measurement: we count sends. Practice counts what the office does; our ?ref= tags already allow that (per_tag), so this one is in place.

## One test: recommended change to the PJ08 follow-up plan

For each office sent a first offer from now on (template ops/proposals/pj08-offer-template-spin.md, F634):

1. Day 0, operator (email, general or role address): first offer, the referrer's problem first, one need-payoff question.
2. Day 7 or later (meets the 7-day rule in state.json and the 4-day minimum), operator, the ONE follow-up, sent only if there is something new for that office: a real change to a number on the sheet since the first email (re-read on the office's own page), or the planner once it answers 200. It says what changed, in one or two lines, and offers to tell them if any number on the sheet changes again ("reply 'yes' and I will"). No new ask beyond that. If nothing new exists, no follow-up.
3. Then stop by email. Mark the office silent in the proposal file. No further contact by the worker.
4. Any reply, auto-reply naming a person's role, or a tagged visit from that office's tag: mark it warm. For warm offices only, the operator may answer replies and, if the office said yes, send one short note when a sheet number changes (that is a reply to their request, not a new contact).
5. JOSEPH ONLY (in person, his choice, not the worker's): for up to three warm Evanston offices, drop off a few printed sheets in person at a public front desk, or ask for 10 minutes at a staff meeting, as liaisons do. Not asked of him now; it becomes a question only once an office is warm.

Metric: human replies, "yes, tell me" answers, and per_tag visits per office within 14 days of each step. Kill date: 31 Dec 2026, together with PJ08's kill rule; if no office becomes warm, the email channel to offices is closed for this season and the effort moves to channels where families already gather (F633, PJ07).

## Needs Joseph

Nothing now. Step 5 (an in-person drop-off) would be his alone, and only after an office replies.

## Not applied, and why

- Phone calls, visits, meals or gifts by the worker: not allowed (phone and visits are Joseph's only; no spending).
- Weekly or monthly cadence: breaks the one-follow-up rule; only Joseph can change that rule, and 0 replies gives no evidence it would pay.
- Claims data, CRM tools and per-account revenue: no such data, no new accounts, and the repo is public (no money figures).
- Patient status updates and "closing the loop" on individual families: we never hold family data and must not.

## Verdict: act
A concrete, rule-compliant follow-up sequence for PJ08 is written above, with in-person steps marked JOSEPH ONLY and a kill date.
