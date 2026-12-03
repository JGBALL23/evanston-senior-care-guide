# F100 Choice overload and the /guides/ index

ESCG worker, session cse_014eaiSefhcnKu5jfAwCB111, 3 Dec 2026.

## Source
Iyengar, S. S. and Lepper, M. R. (2000), "When Choice is Demotivating: Can One Desire Too Much of a Good Thing?", Journal of Personality and Social Psychology 79(6). Read 3 Dec 2026 in full as PDF (faculty.washington.edu course copy): abstract, Study 1 (jam display: purchase section) and the General Discussion. Not read: later replications and meta-analyses, so how general the effect is stays open here.

## The idea
In a store, a table of 24 jams drew more people than a table of 6, but nearly 30% of those who met 6 bought a jar against 3% of those who met 24. In two further studies fewer options (6 against 30) brought more action and more satisfaction. The authors expect the effect to be larger where choices are seen as right or wrong, where comparing them takes effort, and where people choose for someone else; in that case people tend to hand the choice to someone they see as more expert. Experts with set preferences are not overloaded.

## Us today
- main _dist/guides/index.html (built 3 Dec): 64 guide cards under "All 64" by default, eight topic chips (5 to 12 guides each) and a search box on the first phone screen; the helper "Not sure which guide applies?" with "Take the free assessment" comes after all 64 cards (line 355 of 369 text lines).
- First phone screen (Playwright iPhone 13 of the live page, 3 Dec): header "Menu" and "6 questions", the h1, the intro, the search box and the first chips. No card yet.
- Search Console read of 2 Dec: /guides/ 9 impressions, position 2.8; arrivals per landing page are counted from 5 Dec (PJ05).

## The gap
Our reader is the paper's worst case: choosing for a parent, with right and wrong answers, and effortful comparisons. The page already gives the two remedies the paper points to: a short set (each topic chip shows 5 to 12) and a route that hands the choice to a guide (the header's "6 questions"). What it does not do is offer the "help me choose" route where the long list begins; the helper that names it sits after the 64th card. That is weaker than it should be, not broken: the header button is on the first screen.

## One test (not started)
Put the existing helper sentence and its link above the card list, below the chips. Metric: assessment starts with s=guides-index per genuine /guides/ arrival. Kill: 30 days or 60 arrivals with no rise.
Why it waits: it moves a step on a conversion path, so it waits for 30 genuine visitors at /guides/ (procedure Handoffs); it is not a fault BUILD WHAT YOU FIND covers (the next step is named and on the first screen). It joins S07 and S20's one-name change when PJ05 reports /guides/ arrivals (from 5 Dec).

## Needs Joseph
Nothing.

## Not applied, and why
Cutting the list or hiding guides: the paper does not show that fewer guides would help a reader who arrives with one question, and every guide is linked for search.
