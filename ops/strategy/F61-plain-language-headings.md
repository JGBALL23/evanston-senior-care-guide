# F61: federal plain-language heading guidance applied to /guides/

2 Dec 2026 (session cse_014eaiSbPiNUsSWJ2DuuJSq4). plainlanguage.gov's checklist now redirects to digital.gov/guides/plain-language, which was read with its "Design for understanding" page and the "Headings" page under it.

Read: "Question headings are useful if you know what questions your audience will ask." "If you know those questions, use them as headings." "Statement headings are the next best choice because they are still very specific, but bold and direct." "Topic headings ... sometimes they're so vague that they aren't helpful." The Design page adds: "Create logically structured pages with key information at the top."

## Applied to the /guides/ index on main (63 cards)

- Card headings (the h2 a family scans) are already questions for about three in four guides ("Does Medicare pay for assisted living or nursing home care?", "Can an assisted living make your parent move out?"). The rest are specific statement headings ("Respite care in Evanston", "Memory care in Illinois assisted living"), which digital.gov calls the next best choice. Rewriting them would change the live guides' titles, which the search lane changes only on Search Console evidence.
- The filter chips are short topic labels (Costs, Medicare, Paying with Medicaid, ...). They are filters, not headings to read. One is vague in digital.gov's sense: "Getting oriented". It is a CATEGORIES value in build-guides.py, and every page waiting in publish batches and on drafts names its category. Renaming it on main would make the next port of a page with that category fail the build ("uses the category ..., which is not in CATEGORIES").

## Verdict: watch, nothing applied now

The rule that blocks the one fix is the closed CATEGORIES list shared with pending ports. Reopens when no page with "Getting oriented" is waiting to be ported (check drafts' CARDS and the open publish batch). Then one review PR renames the chip to a direct label such as "Which care fits?" in CATEGORIES and every card that uses it, in one commit.
