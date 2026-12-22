# Reader review: links-memory-care-evanston (commit 131db73, branch claude/links-memory-care-evanston)

Reviewed 22 Dec 2026 by an independent reader in /tmp/reader-links-memory-care-evanston. No repository file changed, nothing committed or pushed.

## What the commit changed

One sentence, added identically (via `local_mc_line()` in build-guides.py) just after the "Related guides" section of four pages: pay-for-memory-care-illinois, dementia-evaluation-parent-illinois, parent-with-dementia-wandering-missing-illinois, evanston-who-to-call. Each page carries it exactly once.

> Weighing memory care in Evanston? [Memory care in Evanston, IL: check, compare and pay](/guides/memory-care-evanston/) shows how Illinois licenses memory care, where to check an Evanston setting in the state's record and Care Compare, who pays, and whom to call.

The sentence has no quotation, figure, deadline or eligibility rule. It describes the page it links to.

## Checker run

`quotecheck.py` on the four slugs: pay-for-memory-care-illinois 20/20 FOUND, dementia-evaluation-parent-illinois 49/49 FOUND, parent-with-dementia-wandering-missing-illinois 10/10 FOUND, evanston-who-to-call 16/16 FOUND. No NEAR MATCH, no NOT FOUND, 0 unreadable cited pages, so I had no cited page to fetch myself. None of these 95 quotations is in a sentence this commit changed. They were not scope-reviewed here.

## Table

| # | Guide's claim | Guide's scope | Source's scope (heading on /guides/memory-care-evanston/ on main) | Result |
|---|---|---|---|---|
| 1 | Link /guides/memory-care-evanston/ | All four pages | The page is live on main (cec82649). Its library card on /guides/ links to the same href | same |
| 2 | Link text "Memory care in Evanston, IL: check, compare and pay" | The target page | H1 "Memory care in Evanston, IL: how to check, compare and pay". The /guides/ library card title is word for word the link text | same |
| 3 | "shows how Illinois licenses memory care" | Illinois | "What memory care means under Illinois rules": assisted living memory care areas (IDPH, Assisted Living and Shared Housing Act), SLP dementia care settings and Special Care Units | same |
| 4 | "where to check an Evanston setting in the state's record and Care Compare" | An Evanston setting | "Checking an Evanston assisted living establishment in the state's record" and "Checking a nursing home: Medicare Care Compare". The target page assigns each lookup to its own setting. The teaser names both without assigning them, but it only describes the page's contents and makes no rule, and the page itself sets the scope | same (descriptive, no rule) |
| 5 | "who pays" | Not stated (any payer) | "What it costs, and who pays" | same |
| 6 | "and whom to call" | Not stated | "Who to call for dementia support and a care consultation" | same |
| 7 | Reader framing "Weighing memory care in Evanston?" | Evanston readers only, as a condition | The target page is about Evanston. On the three statewide pages, the condition keeps non-Evanston readers out of scope | same |

Placement: the paragraph sits between the Related guides section and the "Not sure which level of care applies?" section, not inside either one. `.related__local` is styled on its own (styles.css line 2504), so it renders the same as the existing local assisted living line. Not a content issue.

## Required corrections

None.

## Recommended additions

None. The sentence is a navigational link and leaves out no option a source gives the reader.

Quotations checked: 0. Claims scope-checked: 7. Scope defects: 0. Corrections required: 0.
Verdict: publish-ready

Reader: agent in cse_014eaiSc6bVmYUCi96RU38Z4
