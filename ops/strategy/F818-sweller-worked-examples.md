# F818 Sweller's worked-example effect, applied to the buyer guides

PLAN: bottleneck is reach (8 clicks on 2461 impressions, 2-29 Nov; 0 tour requests). This block asks whether one labelled, step-by-step illustration lowers the load of a decision guide enough that a reader gets to the next step, and which live guide most lacks one.

## Source (read 4 Dec 2026)
- Sweller, van Merrienboer and Paas 2019, "Cognitive Architecture and Instructional Design: 20 Years Later", Educational Psychology Review 31 (open access), https://link.springer.com/article/10.1007/s10648-019-09465-5 (WebFetch, first 100,000 characters of 212,000 plus a focused second pass). Worked examples give a complete solution to study and steer attention to the problem states; means-ends search during problem solving is "exceptionally expensive of working memory capacity". The effect holds for novices and for material with high element interactivity (many elements that must be held together); with low-interactivity material it disappears or reverses, and for experts it fades (expertise reversal, guidance fading). Split attention: when text and figures must be integrated in the head, put them together physically. Self-explanation prompts and varied examples help if total load stays within capacity.
- NSW Centre for Education Statistics and Evaluation, "Cognitive load theory: Research that teachers really need to understand", Sept 2017, landing page https://education.nsw.gov.au/about-us/education-data-and-research/cese/publications/literature-reviews/cognitive-load-theory and full PDF .../cese/2017-cognitive-load-theory.pdf (curl, read whole). Defines a worked example as a problem already solved "with every step fully explained"; reports Cooper and Sweller 1987 (algebra; faster learning and better transfer) and a meta-analytic effect size of 0.52 (Crissman 2006); gives the expertise-reversal, redundancy and split-attention cautions; and records open questions: no direct measure of load, and doubts (de Jong 2010) that short lab studies generalise to real settings.
- Sweller 1988, Cognitive Science 12(2), https://onlinelibrary.wiley.com/doi/abs/10.1207/s15516709cog1202_4: HTTP 403 to both curl and WebFetch; not read. Its claim (means-ends analysis blocks schema learning) is taken only as restated in the 2019 paper above.
- Check of the life-plan rule's statute (ilga.gov 210 ILCS 40/5 and 77 IAC 396.50): HTTP 503 today. The rule text used below is the page's own, as verified in /tmp/loop/ops/reviews/illinois-life-plan-contracts.md row C15 (40/5(b); 396.50(b)).

## The idea
A novice facing a rule with several interacting parts spends working memory searching for how the parts fit, and has little left to learn the rule. Showing one case already solved, every step visible, frees that memory, so the reader can then apply the rule to their own case. It works when (a) the reader is new to the topic, (b) the rule really has interacting parts, (c) the example sits next to the rule rather than elsewhere, and (d) it adds no redundant material. A second, varied case helps the reader see which part decides the answer. Evidence is from learning tests in classrooms and labs, not from decisions or conversions; the 2017 review flags that gap itself.

## Us today
- Reach: Search Console 2-29 Nov, 2461 impressions, 8 clicks; tour requests ever: 0 (study brief; cloud.json scoreboard daily rows, no per-guide click split).
- The four guides (live check 4 Dec, /tmp/site/build-guides.py):
  - assisted-living-cost-illinois (live, 200): already carries one worked sum (TRULEE_EXAMPLE: advertised rent plus care program = combined starting figure, with the caveat that it is not comparable with the median) and a step list ("convert the first three to monthly amounts and add them up"). Any further example would need base-rate, extra-service or second-person figures the page does not have: community prices or invented numbers. Fails the rules.
  - independent-living-evanston (live, 200): the decision step is "set it beside what the house costs now", a list of the home's own bills with no figures. An example would need invented bills. Its only figures (Access Evanston $35,000 limit, $5 coupons, HACC 30% of income) belong to side programmes, not the buying decision. Fails.
  - selling-parents-house-illinois-medicaid: in main and in /tmp/site/sitemap.xml, but https://evanstonseniorcareguide.com/guides/selling-parents-house-illinois-medicaid/ returned 404 on 4 Dec. Highest element interactivity of the four (exempt while lived in or spouse stays; counted from the first of the next month; not counted at least six months while listed; cash after sale against $17,500; $162,660 spousal allowance), and it has no example. Not live, so not eligible today.
  - illinois-life-plan-contracts (live, 200, reviewed 4 Dec): many interacting timing rules (14-day clock started by the last of three events; refund clock started by the shorter of two conditions) and no example at all.
- F619 (ops/strategy) rejected "a worked example of a family's path" as invented proof. That concerned testimonials; what is proposed here is a labelled illustration of a rule, not a claim about a real family.

## The gap
The live guide that most lacks a worked example is illinois-life-plan-contracts. Its 14-day rule asks the reader to hold three events, their order and a "first full calendar day after" offset at once: exactly the high-interactivity, novice case where the effect is strongest. The rule sits in a long bullet under "What Illinois law protects"; a reader planning a visit has to work out their own dates alone. It is answerable with the page's own rule and no money figures at all.

## One test
Add the one illustration below. Metric: the page's own visits and the next-step events (assessment starts and tour-form views that follow a visit to /guides/illinois-life-plan-contracts/) over four weeks, against the four weeks before. Kill date 8 Jan 2027: remove if any reader report or review finds it misleading. At current traffic the test will almost surely be inconclusive on conversion; it is kept because it is cheap, accurate and helps the readers who do arrive. It does not move reach.

## Needs Joseph
Nothing.

## Not applied, and why
- No example on assisted-living-cost-illinois or independent-living-evanston: either would need community prices or invented household figures.
- The house-sale guide is the strongest case on theory, but it is not live (404); reopen when it is.
- No conversion claim: the research measures learning, not decisions, and our traffic cannot show one.
- No second worked example on the same page (the refund clock): one example plus a one-line variation stays within the redundancy limit.

## Verdict: act
One labelled illustration on illinois-life-plan-contracts, built only from the page's own 14-day rule; reopen the house-sale guide when its URL returns 200.

### Candidate task
- Slug: illinois-life-plan-contracts. Place: section "What Illinois law protects, and what it leaves to you", a new paragraph immediately after the closing `</ul>` of the "The law and IDPH's rules require" list and before `<p><strong>The law leaves to your contract:</strong></p>` (/tmp/site/build-guides.py, life plan entry). That keeps it next to the 14-day bullet without editing the bullet.
- Text (HTML as it goes in the build string):
  `<p><strong>An illustration, not a real family.</strong> Say a family pays an application fee on a Monday, receives the financial disclosure statement on the Wednesday, and their parent signs the contract on the Friday. Signing is the last of the three events, so the 14 days begin on the Saturday, the first full calendar day after it. Counting that Saturday as day one, the fourteenth day is the Friday two weeks after signing. Until the 14 days end, the parent can cancel without penalty and get back everything paid, and no one can require them to move in. If the first deposit were paid the following Tuesday instead, that payment would be the last event, and the 14 days would begin on the Wednesday. Write down the date of each event as it happens.</p>`
- Backing for each element (all already on the page, sources lcfa_5 = 210 ILCS 40/5 and iac_lc_396_50 = 77 Ill. Adm. Code 396.50, review C15): "three events: signing the contract, paying a first deposit or application fee, or receiving the financial disclosure statement"; "The 14 days begin on the first full calendar day after the last of three events"; "A 14-day right to cancel without penalty, with everything you paid fully refunded"; "No one can be required to move in before the 14 days end". The weekdays are illustrative; "the Friday two weeks after signing" is arithmetic on the page's rule. No price, average or community appears. Confirm the 40/5(b) wording once ilga.gov answers (503 on 4 Dec).
