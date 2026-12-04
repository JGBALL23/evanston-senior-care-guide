# F634: SPIN (Rackham, Huthwaite): does the PJ08 offer speak to the referrer's problem or only ours?

ESCG worker, 4 Dec 2026. Bottleneck (S11): reach and referrers; about 25 referrer emails since 18 Nov, no human reply (ops/strategy/inspect-log.md, 4 Dec entry; ops/cloud.json scoreboard.totals: org_replies 0).

## Source

All read 4 Dec 2026 on Huthwaite International's own site (the firm Neil Rackham founded):
- "Exploring the power of SPIN Selling questions (with examples)", https://www.huthwaiteinternational.com/blog/spin-selling-questions (dated 21 Sep 2023).
- "SPIN Selling applies science to the art of selling", https://www.huthwaiteinternational.com/blog/spin-selling-applies-science-to-the-art-of-selling (dated 15 Mar 2016).
- "The science behind SPIN Selling" (whitepaper PDF), https://www.huthwaiteinternational.com/hubfs/Whitepapers%20-%202025/Whitepaper%20PDFs/The%20Science%20behind%20SPIN%20Selling.pdf (text extracted locally; sections on the research, the four phases of a call, the Buying Cycle and the success model).
- "Why SPIN Selling still works (even when your buyers know everything)", https://www.huthwaiteinternational.com/blog/why-spin-selling-still-works (dated 25 Jul 2025).
- "The sales hypothesis that lead to SPIN Selling", https://www.huthwaiteinternational.com/blog/neil-rackhams-spin-hypothesis (interview with Rackham, dated 12 Feb 2026): read, but it adds only that strong sellers seemed to explore the customer's situation rather than pitch.
Not read: the 1988 book itself (not reproduced; the pages above summarize it). All sources are the vendor's own; its research claims are not independently checked here.

## The idea

- A dissatisfaction the buyer merely has (an implied need) does not predict that they act; a need the buyer says in their own words (an explicit need) does. People live with problems for a long time.
- Successful sellers get there with four kinds of question: situation (few, and never about what research would show), problem, implication (what the problem costs elsewhere), and need-payoff (inviting the buyer to say what a fix would be worth).
- Describing benefits for a need the buyer has not voiced is, by Huthwaite's account, the easiest way to provoke objections; "Customers rarely object" to what they have just asked for.
- Don't push for the close: propose the smallest realistic next step (an "advance") the buyer can take.
- Timing: sellers who reached buyers while circumstances were changing or while the buyer was recognising a need did markedly better (the Buying Cycle section).
- The research is about large, spoken sales. A free printable offered by email is a small decision with no live conversation, so only the structure carries over: start from the reader's problem, show its cost mildly and truthfully, and let them name the need.

## Us today

- Offers sent or prepared (read 4 Dec): auaf-home-care-planner.md (em-1205h), niles-township-social-services-who-to-call.md (em-1203n, sent 3 Dec), followup-north-shore-senior-center.md, and the follow-ups em-1207n/p/c/e/r (growth.json ready). Each opens with one line of the office's situation (good: read from its own page), then names the family's question ("what comes next", "where to turn") and lists what is on the sheet. None names a problem the office itself has. F574 added one closing question to three of them, but it is a routing question ("Is there a better person on your team?"), not one that lets the reader say they need it.
- What the live sheet offers that answers an office's own problem (who-to-call PDF, 200 on 4 Dec 2026): one page, sorted by situation, every number read on the office's own page on 3 Dec 2026, sources listed. The planner PDF answers 404 (not merged).
- Results so far: 0 human replies, 2 automatic replies (inspect-log 4 Dec; ops/state.json outreach).

## The gap

Answer to the question: our emails speak to the family's problem and to our offer, not to the referrer's own problem. An office that refers families has its own problem: keeping a list of local services current. That problem is documented from the referrer's side: the United Hospital Fund's provider guide (read under F636) tells discharge staff to keep such a list and warns that an outdated one gets in the way. Our sheet's one real advantage, every number re-read on the office's own page with a date and a source, meets exactly that problem, and no email says so. The emails also never let the reader state the need.

## One test

Template written: ops/proposals/pj08-offer-template-spin.md (147-word body with the required disclosure and signature): situation line from the office's own page, the office's list-upkeep problem, one mild conditional implication, a need-payoff question ("Would it be useful at your front desk, or is something missing...?"). Use it on the next PJ08 first contacts from the referrer list (not on the F574/F592 test items, which keep their arms). Metric: human replies and ?ref= tagged visits per tag within 14 days, against the earlier offers. Kill date 31 Dec 2026 (PJ08's own kill date): if 5 sends of this form get no reply and no tagged visit, the form is not what holds replies back and the next study looks at the channel itself (F636).

## Needs Joseph

Nothing. The template keeps the disclosure exactly and his usual signature; the operator sends within the daily limits.

## Not applied, and why

- Asking problem and implication questions in a live conversation (a call or visit): the worker does not call or visit; a call would be Joseph's alone, and he is not asked.
- Implications about a family's safety or "what happens if you wait": no fear, urgency or guilt for families (README rules). The one implication used concerns an office's list going stale, stated as a condition, not as a claim about that office.
- Any wording that suggests a partnership with Westminster Place or asks for referrals to it.
- The planner variant: waits until /downloads/senior-living-planner.pdf answers 200.

## Verdict: act
The template that speaks to the referrer's own problem is written and ready for the operator's next PJ08 first contacts.
