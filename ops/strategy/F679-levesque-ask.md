# F679: Ryan Levesque, the ASK Method: ask the one most important question before offering

Study block, ESCG worker, 4 Dec 2026. Verdict: **watch**. No proposal file written.

## Source (all read 2026-12-04, curl, HTTP 200)

- https://askmethod.com/ask-this-question-if-you-want-more-sales/ (the single open-ended question)
- https://askmethod.com/why-ask-method/ (Deep Dive Surveys, buckets, the method's own summary)
- https://askmethod.com/secret-quiz-questions/ (five question types, lead capture as the last step)
- https://askmethod.com/simple-market-research-that-works/ (narrow audience, ask what they need)
- https://askmethod.com/5-formulas-profitable-emails-posts/ (emails built from the audience's own feedback)
- https://ryanlevesque.net/ (home page; no Deep Dive Survey page there today: /deep-dive-survey/ and /blog/ return 404)

## The idea

Before you write an offer, ask the audience one open question about their single biggest challenge right now, and read the answers.
The answers give you their words, so the opening of a message reuses what they said instead of a slogan you invented. Levesque: the message is "in the mind of your customer".
Then sort people into a few buckets by what they answered and speak to each bucket about its own problem.
The Deep Dive Survey is the research step (open answers, before any offer); the quiz is the later step that sorts people and then asks for contact details.
Order matters: question first, offer second, and the offer framed in the words people used.

## Us today (records)

- Emails, question before offer: three PJ08 arms already ask. ops/proposals/pj08-discovery-question.md (F674) asks the office what it hands a family now; ops/proposals/pj08-advice-ask-grant.md (F672) leads with one question before the sheet; ops/proposals/pj08-offer-template-spin.md (F634) ends on a need-payoff question. pj08-discovery-question.md also holds H3 (what families ask first) for a follow-up, and its "what changes" section already reframes the offer by the answers, which is Levesque's bucket step.
- Families' own words, with no personal data: ops/cloud.json scoreboard.search_console_queries holds the aggregate queries. Most of the top 40 by impressions are one question in many forms: "does medicare cover assisted living" (140), "does medicare pay for assisted living" (71), "will medicare pay for assisted living" (21) and others.
- Posts that open in those words: ops/growth.json P-RP-1130 (shipped 30 Nov, hook sourced to that Search Console read) and P-WIL-1208 (ready, 8 Dec), which opens "will Medicare pay for assisted living?"
- The quiz: the site's six-question assessment works like a Levesque quiz (sorts people into a level of care and shows why) but asks for no name, email or phone. Posts that open with its question ("home care, assisted living or memory care?", P-LF-1215-AS, P-EVSK-1216-AS) use the best-measured hook so far: fb-wnk-1201 brought 7 genuine visitors (cloud.json metrics.per_tag).
- Result so far: fb-rp-1130, the post that opened with the most-searched question word for word, had 0 genuine visitors (cloud.json metrics.per_tag). growth.json notes that in 22 Nov-3 Dec, whether a post got visitors depended on whether the group showed it without an admin queue, not on its wording.

## The gap

We already do this. Both halves of Levesque's idea are already in the drafts: asking before offering (three email arms, one of them the practice question) and opening in the audience's own words (Search Console wording in P-RP-1130 and P-WIL-1208, the assessment question in the AS posts). Another question in the PJ08 emails would break the discovery template's one-question-mark rule and duplicate F674. Another rewording of a post opening would test copy when the record says reach is set by admin queues. One thing his method would flag: searchers and group members may be different buckets. The searched Medicare question did not travel in a group (fb-rp-1130: 0), and the assessment question did (fb-wnk-1201: 7). That is one pair of posts, not yet a finding.

## One test (no new work; reads records already planned)

- Metric: genuine visitors per tag, 14 days (cloud.json metrics.per_tag), for fb-wil-1208 (searched-words opening, Medicare) against fb-lf-1215 and fb-evsk-1216 (assessment-question opening), counted only for posts published without an admin queue. Also: discovery-question replies coded H1/H3 in outreach_watch.
- Decision: if the searched-words opening again draws 0 while an assessment opening in a queue-free group draws at least 3, record that search wording is for pages (SEO), not group openings, and open future group posts with the assessment question. If the Medicare opening draws at least 3, keep both.
- Kill date: 31 Dec 2026 (same as pj08-discovery-question.md). After it, stop comparing openings.

## Needs Joseph

Nothing.

## Not applied, and why

- A Deep Dive Survey of families (open "biggest challenge" question, a form or a comment-thread ask in a group): not allowed. It would collect new personal data, and in a public group it would invite people to post a parent's health details in front of everyone.
- Quiz lead capture (email, name, phone at the end): the assessment stays without it. No new personal data, and the "no name, no email" promise is part of the measured hook.
- A survey of referrer offices: the one-question discovery email (F674) already does this at the size the channel allows. A longer survey to strangers who have not replied would ask more of them for less.
- Levesque's selling material (high-ticket offers, the funnel, launches): not relevant. Nothing here is about money.

## Correction, 26 Dec 2026 (audit session)

'The best-measured hook so far: fb-wnk-1201 brought 7' rested on cloud.json metrics.per_tag, which missed November's posts. By the daily rows the tour checklist post fb-rp-1122 also brought 7 (23 Nov) and fb-lkf-1129 4 (29 Nov), with the only checklist open a post has brought; of fb-wnk-1201's 7, two may be the poster's own check. Which hook is best is not established. The tag record is ops/operator/tagrecord.py; ops/research/metrics-audit-2026-12-26.md has the audit.
