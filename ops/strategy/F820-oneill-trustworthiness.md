# F820 Onora O'Neill: trust should follow trustworthiness, and claims should be assessable

PLAN: bottleneck is reach (8 clicks from 2461 impressions, 2-29 Nov; 0 tour requests). This block asks which page asks a family to trust a figure without a way to check it, and names the one change that makes it checkable.

## Source (read 4 Dec 2026)
- BBC Radio 4 programme page, The Reith Lectures, "Onora O'Neill - A Question of Trust" (bbc.co.uk/programmes/p00ghvd8, curl 200): the series page; WebFetch was refused for bbc.co.uk, and the old reith2002 lecture page (bbc.co.uk/radio4/reith2002/lecture1.shtml) returned 403.
- BBC transcript, Lecture 1 "Spreading Suspicion" (downloads.bbc.co.uk/rmhttp/radio4/transcripts/20020403_reith.pdf, read in full): suspicion is aimed at, among others, the new ideal of transparency, which she doubts will restore trust.
- BBC transcript, Lecture 3 "Called to Account" (…/20020417_reith.pdf, read in full): asks for "intelligent accountability": those called to account give an account of what they did to people with time and experience to assess it, not a heap of stock indicators.
- BBC transcript, Lecture 5 "Licence to Deceive" (…/20020501_reith.pdf, read in full): public communication must be accessible and also assessable; to restore trust we need trustworthy people and institutions and assessable reasons for trusting. Lecture 4 PDF (20020424) returned 404; Lecture 2 not read.
- TED, "What we don't understand about trust" (2013), transcript page ted.com/talks/onora_o_neill_what_we_don_t_understand_about_trust/transcript (curl; transcript text in the page): judge competence, honesty and reliability; "trustworthiness before trust"; give people adequate, useful and simple evidence that you are trustworthy.

## The idea
More trust is not the aim; well-placed trust is. A reader should be able to judge whether a claim deserves trust, and that needs evidence they can use, not just more disclosure. Transparency (publishing everything) is not the same as assessability (a reader can follow, test and check the claim). The practical test for a page: for each claim a family is asked to rely on, can they see where it came from, when it was read, and how it was checked, in a form a non-expert can follow?

## Us today
- Guides already meet this. /guides/independent-living-evanston/ and /guides/does-medicare-pay-for-senior-care/ (live, 4 Dec) each list sources, say "Every figure on this page was read from the source listed above on" a dated day (6 Nov and 26 Nov 2026), show "Last reviewed", carry a byline, and link /sourcing/ ("How these guides are sourced and checked"), which states the method (official pages opened and read, quotes matched word for word, links opened before publication, re-checks change the review date).
- Home page (live, 4 Dec; /tmp/site/index.html line 724): prints the three CareScout medians ($6,219, $8,304, $9,216), Medicare's $217 and HFS's $874, lists sources, then ends "Figures and links last verified October 2026." Month only, no method, and the home page has no link to /sourcing/ (grep count 0 in /tmp/site/index.html). It is the page most visitors see first.
- The same three CareScout medians were read again on 30 Nov 2026 on /guides/senior-care-cost-calculator/ ("Every figure on this page was read from the source listed above on 30 November 2026", sources: CareScout 2025 Cost of Care Survey and its methodology; /tmp/site/_dist/guides/senior-care-cost-calculator/index.html).
- F464 (3 Dec, ops/strategy/F464-stanford-web-credibility.md) already noted the home page's October date is older than the guides' dates; no change followed.
- The about/disclosure text (home "About this guide", footer) discloses the employer and how the form works; out of bounds here and not judged.

## The gap
The home page asks a family to trust its figures on a month-old, method-free line; the guides give the day and the method. The home page is the one page where a reader cannot follow a figure to a dated reading or to the checking method.

## One test
None as a reach test: the site has 8 clicks a month, too few to see an effect of one line. It is a correctness-of-evidence change, judged by whether the line is true and checkable (a reader can open the calculator and /sourcing/ and see the dates and the method).

## Needs Joseph
Nothing.

## Not applied, and why
- No new "last verified" date for the whole home page: no record shows every home figure and link re-read on one day, so a newer date would say more than the records.
- No public contact or error-report address (Stanford guideline 5, L17a): Joseph's decision.
- Tour form, consent text, privacy notice and how Westminster Place is presented: out of bounds.
- Worker is read-only here; the change goes to a review pull request within the day's live-page limit.

## Verdict: act
One true, already-supported sentence on the home page turns a bare "verified October 2026" into a dated reading a family can open and a method they can read.
