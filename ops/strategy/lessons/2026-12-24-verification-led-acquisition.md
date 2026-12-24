# Ask them to check, then earn the place: what the outreach record teaches

Kept on the owner's words of 24 Dec 2026 (13:49 Chicago, in the supervising session's chat):

> "Our historical outreach data shows that genuine information-verification emails substantially outperform direct resource offers. I want you to study this finding deeply and develop it into a scalable acquisition strategy."
>
> "Investigate how we can ethically turn verification conversations into lasting relationships, resource placements, backlinks, newsletter inclusions and recurring family referrals."
>
> "Identify additional organizations whose information genuinely benefits our readers. Never manufacture a verification request or imply an endorsement."
>
> "Review previous successful conversations for appropriate opportunities to advance the relationship within existing communication safeguards."
>
> "Test different approaches, measure the entire journey from first contact to qualified visitor and inquiry, and independently scale what produces meaningful results."
>
> "Begin executing immediately within your existing authority. Preserve other productive acquisition channels and permanently retain the lessons learned."

And at 14:48 Chicago the same day:

> "Every verification request must have genuine editorial value. Never manufacture reasons to contact organizations, misrepresent relationships or imply endorsement."
>
> "Do not convert every lesson into another mandatory rule, restriction or checklist. Preserve adaptability, creativity and independent judgment."
>
> "Remember that Search Console’s external links report is incomplete. Zero displayed backlinks does not establish zero actual backlinks or prove the cause of our search rankings."

Everything below the quotations is the supervising session's reading and work, not his words. It is material for judgment. Nothing below is a gate, and no prepared step is held because of a table here. Any day, the count can be made again from the records: `python3 -I ops/operator/verify_funnel.py`.

## 1. The finding, counted again (ops/state.json, 24 Dec 2026: 592 emails = 477 first contacts and 115 follow-ups; 61 answers from people, from 52 organisations)

| What the first email did | Sent | Delivered | Answered by a person | In 100 |
|---|---|---|---|---|
| Asked the organisation to check one line about its own service on our live page | 40 | 39 | 18 | 46 |
| Asked whether a sentence was right before a new listing | 6 | 6 | 4 | 67 |
| Asked a question about the organisation's own page | 50 | 50 | 4 | 8 |
| Asked an open question about what its families ask, with no link | 135 | 129 | 8 | 6 |
| Offered a page, a sheet or a printable | 188 | 183 | 7 | 4 |
| Follow-up that offered something | 76 | 76 | 1 | 1 |

Half of the answers to a check came within five hours.

## 2. What the numbers say

1. **The check is answered, not the question.** A check of one line was answered 46 times in 100. An open question ("what do families ask you?") was answered 6 times in 100, about as rarely as an offer. When every organisation our pages named had been written to (13 Dec), the rounds moved to open questions: 185 emails at the yield of an offer. The check works because it is about them, it is small, they are the ones who know, and a wrong line about their service is their problem too.
2. **Six answers in ten made a page better.** Of the 18 answers to a first check, 8 added a step or a route families miss and 3 corrected us. On 24 Dec a State office confirmed the Medicaid rides passage and named the step families miss. No other source gives the guide that.
3. **An answer is not yet a place where families see us.** 52 organisations have answered (42 distinct mail domains: one domain can hold several offices). Two public pages list the guide. Eleven visits came from other sites in 28 days. No family has asked. Both listings came from a keeper already running a process of its own: staff who maintain a contacts page, and a directory with an application.
4. **What Search Console shows about links is not a count.** FACT: its links report displayed no external links on 24 Dec 2026, and the searches of a family choosing care near Evanston find the guide near position 75. FACT: the report is incomplete and lags, and two live pages are known to link to the guide, so the true number is not zero. HYPOTHESIS, not shown: that too few links explain the position. (Corrected the same day on the owner's word; the first wording here drew a conclusion the report cannot carry.)
5. **The supply is what our pages name.** A check needs a line. On 21 Dec the live pages named no organisation that had not been written to. The supply grows only when a page names a local service for its reader's sake.
6. **Who answers.** Programme offices, public agencies and nonprofits with a named service and a mailbox. Private firms and clubs rarely do. Congregations answered a question about their own care ministry on 23 Dec (four the same day).

## 3. What gives a check genuine editorial value

The rule is the owner's sentence quoted above. What follows is what the answered checks had in common: things to look for, not a checklist to pass.

1. **Reader first.** The sentence is on the page because a family reading that page is helped by it. It would be there if we could never write to the organisation.
2. **Theirs to know.** It says something about the organisation's own service that its staff know better than any page: whether a number, a rule or a programme is still current, how it applies in this town, the step families miss. The email says which.
3. **The answer is used.** The page is corrected or confirmed the same working day, from the organisation's own published page where one says it (an email is not a source the guide cites), and the organisation is told what the page says now.
4. **A second request has its own reason.** The same fact is worth asking about again when it or its source has changed.
5. **It reads the same to anyone.** Who we are, the address of the live page, the line that the guide is independent and takes no fees. Nothing else is asked in the same email.

Never, whatever the answer ("or imply an endorsement"):

- An answer is a fact confirmed or corrected. It is never called, shown or hinted at as approval, review, partnership or recommendation of the guide: not on a page, not in another email, not in a post. The one sentence about a public citation that the owner approved on 9 Dec stays as he set it.
- Nothing on our pages (a listing, a correction, a link) depends on anything an organisation does for us. Paid placements and reciprocal link arrangements are the owner's to approve (his word of 15 Dec).
- No organisation is named on a page in order to write to it.
- His rules stand unchanged: a no closes an organisation for good; one follow-up at most to one that has not answered; email only; nothing promised in his name; what names his employer is his to approve.

## 4. After the answer

First, always: **the loop is closed.** The page is right the same working day, and the organisation hears what it says now, with the page's address.

Then a next step that fits what the organisation keeps for the families it meets. A second question to everyone alike did not place us (nine offices asked, three answered, none of the nine pages names the guide). The table is a starting point for judgment: the steps already prepared go as dated.

| It keeps | The step that fits | Counted by |
|---|---|---|
| A resource page for its residents, patients or members | An accuracy note, only if a number or programme on ITS page is no longer what the primary source says: both readings, the source's address, nothing asked. The town's sheet is named as something it may adapt or link without asking. | its page read again (placement_watch.py); a reply |
| A directory or printed guide with a listing process | Apply by its process. | the listing |
| A newsletter | One question: does it take a short note from outside? If yes, sixty words about one free, timely thing, theirs to change or leave. | the issue; visits on its tag |
| A desk where staff hand a family something | The one-page sheet for their town or situation, with their own line as they confirmed it, and one question about what families ask that the sheet lacks. | fetches of the sheet on its tag; a reply |
| Nothing for families (a programme office) | The dated note of changes with its yes-or-no question, as prepared; a check again when its fact changes. | its answers |
| A business that meets families (home care, elder law, movers, a funeral home) | Kept warm like any answerer: something useful and dated with a yes-or-no question, and its own questions answered. It is the likeliest to send a family. Any arrangement (money, referrals in exchange, co-branding) is the owner's. | its answers; families it sends |

## 5. Where more organisations come from

Only from lines that help a reader. In order of what they open:

1. **Each town page names the town's own services** for an older resident and the family: the library's home delivery, the senior centre's or park district's programmes and rides, the village or township social worker, well-being checks and lock boxes, meals, benefits and Medicare counselling, equipment loans, tax help from January to April. First the offices among the 165 that had one email and never answered: their one follow-up can then be a check of their own line.
2. **Pages by need for the Evanston area** where two or more local services exist and no page of ours names them.
3. **The helpers at the moment of choosing** (hospital and rehabilitation social work, skilled nursing social services, care coordination units, parish nurses), named where the reader needs them. Many print no role mailbox: the check goes by their contact form (test X18).

Senior living communities are not part of this: those pages are the owner's to release, and no community is contacted.

## 6. The journey, and how each step is counted

| Step | Counted from | On 24 Dec 2026 |
|---|---|---|
| First email, by what it did | ops/state.json actions | 592 |
| Answer from a person, and hours to it | actions of type reply | 61 messages from 52 organisations (42 mail domains) |
| What the answer did to a page | the reply's record and its pull request | 12 of 24 answers to a check |
| Told what the page says now | our reply in the thread | 2 of 4 corrections were told after the change was live; 2 were told it was coming and not told again |
| One next step | ops/growth.json, ops/operator/answerers.md | 18 prepared, from 29 Dec |
| A public page that names or links us | ops/research/placement_watch.py | 2 |
| Links to the guide | pages read by placement_watch.py; Search Console's links report is an incomplete sample | 2 pages known; the report displayed 0 on 24 Dec |
| Visits from other sites; visits on a tag | `loopctl outcomes`; metrics.per_tag (totals only) | 11 in 28 days |
| Assessment starts and tour-form views | the same | 5 and 6 in 28 days, none tied to an email |
| A family's inquiry | the notification; a POST on the form | 0 |

Not countable yet: which channel a tour-form view came from. That is the owner's open decision (line C). No tracking is added for this.

## 7. Tests (ops/experiments.md)

X16: one next step chosen by what the organisation keeps. X17: the accuracy note to page keepers. X18: the check by contact form where no role mailbox is printed. Scale and stop conditions are in the ledger entries EMAIL-VERIFY-LINE, ANSWER-TO-PLACEMENT and KEEPER-ACCURACY-NOTE.

## 8. What was done, by class (kept current; newest first)

| Date | What | Class | Result |
|---|---|---|---|
| 24 Dec, later | A practitioner's comment on a live page acted on the same afternoon: the short answer of the prepaid-funeral guide rewritten as five short paragraphs, live, and she was told | launched | read at the next message in her thread |
| 24 Dec, later | Corrected on the owner's word: the links report is not a count; answers are 61 messages from 52 organisations; the points of section 3 are for judgment, not a gate; five prepared notes to businesses and two shifted dates restored after this file's own table had been read as a rule | implemented | all nineteen notes go as dated from 29 Dec |
| 24 Dec | Every email on record counted again by what it did; answers matched by thread address | researched | the table above; the open-question finding |
| 24 Dec | All 42 answering organisations reviewed: who wrote last, what was promised, whether it is live, what step is prepared | researched | no organisation is waiting on us; ten changes promised to organisations read on the live site, all there; one filing error corrected |
| 24 Dec | Search Console links report read | researched | external links 0: the baseline |
| 24 Dec | The journey script (ops/operator/verify_funnel.py) | implemented | one command gives the table and the journey's totals |
| 24 Dec | Ledger: EMAIL-VERIFY-LINE running again on the owner's word; KEEPER-ACCURACY-NOTE added; tests X16 to X18 registered | implemented | read at their dates |
| 24 Dec | Worker tasks: local service lines for the town pages with a check for each organisation named; the answerers' table and the accuracy audit; the prior-approval step a State office named; one town's follow-up | prepared | first sends Mon 28 Dec |
| 24 Dec | A State office's answer thanked within the hour | launched | the step it named goes onto the page from its own page |
