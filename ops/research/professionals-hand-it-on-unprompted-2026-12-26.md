# What would make a professional hand the guide on, unprompted and again (26 Dec 2026)

Written by the audit session on the owner's instruction of 26 Dec 2026, 08:12 Chicago (owner_decisions 2026-12-26T14:12Z).

FACT = read from the records or a source on the date given. READING = the audit's, untested. Nothing here is a rule. The lesson of 24 Dec (`ops/strategy/lessons/2026-12-24-verification-led-acquisition.md`) stands; this note adds to its section 4.

## What the records say (FACT, `ops/operator/answerers.md`, 24 Dec)

| | |
|---|---|
| Emails sent | 592 (477 first contacts, 115 follow-ups) |
| Answers from people | 61 |
| Organisations that answered and are not closed | 37 |
| Of them, keep a desk where staff hand a family something | 9 |
| keep a resource page | 7 |
| keep a newsletter | 7 |
| keep a directory | 2 |
| keep nothing for families | 11 (1 unreadable) |
| Visits on any answerer's tag | 0 |

Who the 37 are: mostly public agencies and offices whose line on a page was checked with them (a helpline, a township, libraries, ward and legislators' offices, a caregiver resource centre, service coordinators in senior buildings), a few businesses that meet families (home care, elder law, a move manager), congregations and clubs.

Who is almost absent: the people the owner names. No hospital or rehabilitation discharge planner has answered. One organisation that guides families on senior living answered and asked us to apply by its own process.

So the relationships are real and the distribution is not. An answer, a correction, even "will share or keep" has not yet put the guide in a family's hand in a way the records can see.

## What is known about the moment of choosing (FACT, as each source reports it)

- Interviews with 138 staff of 16 hospitals and 25 nursing homes and with 98 patients: most patients were handed only a list of nursing homes, and staff did not share quality information because they believed choice rules forbade it. Four of the 98 patients reported receiving any quality information. Tyler et al., Health Affairs, 2017. https://pmc.ncbi.nlm.nih.gov/articles/PMC5583521
- Patients chose mostly by nearness and by what they already knew, in a stressful move with little guidance. Gadbois et al., 2017. https://pmc.ncbi.nlm.nih.gov/articles/PMC5681373
- The federal rule now tells a hospital to help a patient choose "by using and sharing data" on quality, and not to limit the choice. 42 CFR 482.43(a)(8). https://www.law.cornell.edu/cfr/text/42/482.43

## Reading: why a page is handed on without a reminder

Hormozi's measure of an offer is its value to the person taking it: the result they want and how sure it is, set against how long it takes and what it costs them in effort. For a professional the result is a family that leaves with a next step and does not call back confused. The effort is anything they must remember, order, print, defend or explain. A page is handed on again and again when five things are true.

| What must be true | What it means for the sheets | State today |
|---|---|---|
| It answers a question they are asked daily and may not or cannot answer | Title each sheet as the family's question. The strongest: "Which place is good?" (they must not recommend), "Does Medicare pay?", "Who do I call?" | The second and third exist. The first is the task of today. For a discharge planner the full answer is the eight Evanston nursing homes with Medicare's ratings on one page, which is part of what the owner holds |
| Handing it on is safe for them | Every figure sourced and dated; no form, no sign-up, nothing sold; who writes it and where he works, in the approved words, on the sheet itself | Mostly true. The box that says so on each sheet is the task of today |
| It sits where the work happens | A card at the desk with a QR code, a page in the folder or packet, a line on their resource page: one decision, then no further effort | Sheets exist; nothing stands at a desk |
| It is partly theirs | Their own line as they confirmed it; their name on it if the owner allows co-branding | The first is the lesson's step for a desk. The second is the owner's |
| It renews itself | "Checked on" and "good through" dates; a link that always opens the current one | Not on the sheets yet |

What this changes in practice: the ask stops being "share our guides" and becomes one small decision, "stand this card at your desk", for a page that answers the question they were asked this morning.

## The test, with the relationships we have

Nothing extra is sent. The next message already prepared for each organisation that answered carries one fitted question and, where it keeps a desk, the offer of the card.

| Cell | Who | What it gets | Its one question | Counted |
|---|---|---|---|---|
| Desk | The 9 that keep a desk | The sheet for its town or situation with its own line, and the desk card | "When a family asks you where to start with senior living, what do you hand them or tell them today?" | A reply; fetches and visits on its tag by week |
| Business | Home care, elder law, the move manager | Something useful and dated, as the lesson says | "Is there anything that would keep you from putting a page like this in a client's folder?" | A reply; families it sends |
| Page or newsletter | The 14 that keep one | The lesson's step | The lesson's question | Its page read again; visits on its tag |

Four numbers, read weekly (`ops/operator/scorecard.py`, question B, once the scoreboard carries them):

1. **Adoption:** organisations that say the card or sheet is in use.
2. **Recurring distribution:** tags with a visit or a sheet fetch in two or more of the last four weeks.
3. **Qualified family visits:** visits on those tags that reach the Evanston page or the tour checklist.
4. **Inquiries** that carry a tag.

Today all four are 0 or unread. Five answers to the questions are enough to change the sheets.

## Independence and where the owner works

FACT: the default disclosure is on the site and the sheets. A professional who looks will find it.

READING: finding it on the sheet, in plain words, protects the professional; finding it later does not. So the approved wording goes on every sheet and card in full, and nothing else is written about it by a session.

The sharpest case is the hospital or rehabilitation discharge planner. The risk, and the owner's choices, are in the private table. Until he answers, nothing his rules of 22 and 24 Dec already allow is stopped, including a check of a hospital's own line by its contact form.

## What they told us

Kept here as answers come in: kind of organisation, what it hands a family today, what it lacks, what would stop it, in a few of its own words. No person is named.

| Day | Kind of organisation | Hands a family today | Lacks | Would stop it |
|---|---|---|---|---|
| 30 Dec 2026 | housing authority, senior services desk (asked the desk question, ans-0115) | not said | not said | not said; answered "thanks, will be shared" (the question itself not answered) |

## Why the report said zero (26 Dec 2026, on the owner's question)

He asked why none of the 26 organisations that keep something for families had brought a tagged visit, and whether the cause was adoption, distribution, tracking, time or the resource.

**The zero was a reporting fault.** `verify_funnel.py --by-organisation` summed `metrics.per_tag`, which holds the current monitoring window only, under a field name that window does not have. It printed 0 for every organisation, on any day. It now reads the daily rows.

What the daily rows show (FACT, 22 Nov to 25 Dec):

- Landings on the tags of 5 of the 37 organisations that answered. One of them, a caregiver resource centre that keeps a desk, on three days in two weeks.
- Landings on the 2-1-1 listing's tag on 8 and 9 Dec, and on the who-to-call sheet's own tag on 15, 16 and 20 Dec.
- Several of these visitors went on to the tour questions or the costs.

| His question | Finding | Weight |
|---|---|---|
| Tracking | The report was wrong, and is fixed. Three gaps remain: a guide page and a PDF fire no count of their own and are read from the host's totals; a phone app can drop the tag; and a tag on an email's link cannot tell the office that got the email from a family it was passed to | The main cause of the zero |
| Adoption | Two real placements: a State representative's resource page and the 2-1-1 record. The other 24 keep something for families and have not placed anything of ours | Real |
| Time | Answers came between 7 and 24 Dec. The steps fitted to what each keeps are dated 29 Dec to 11 Jan. Most were asked to check a line, not to hand anything on | Real |
| Distribution | Thin where a placement exists: two days on the listing's tag, one on the representative's page | Real, small numbers |
| The resource | Not shown to be the problem: those who came read on, and the sheet's own tag brought visits | No evidence against it |

What follows: a thing a family holds (a sheet, a card, a listed link) carries its own tag, different from the tag on the email to the office. Then a landing on it is a family's.
