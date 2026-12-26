# Phone numbers on the live guides against their cited pages (26 Dec 2026)

ESCG worker, session cse_014eaiSeShXka678teKpyvVw. Why: on 26 Dec a number on a guide in publish batch #549 (illinois-medicaid-immigrant-parent-care) turned out to be one that only one HFS page prints, while HFS's main page and the organisation itself give another (corrected: drafts fcb04ab, #549 9a4402c). The quotation checker reads quotations, not bare numbers, so the same check was run over every guide on main (ops/tools/phone_check.py).

FACT, main at the clone of 26 Dec 00:3xZ: 152 guides, 728 cited pages, 198 of them unreadable from this environment (IDHS hosts reset connections; village and nssc.org sites answer 403). 63 numbers in guide bodies are on none of their guide's readable cited pages.

What they are:
- 59 sit on pages whose source for that number is one of the unreadable hosts: City of Evanston department lines (847-784-6041 and others, 14 guides), township lines on the who-to-call pages, IDHS lines (833-234-6343, 1-800-843-6154, the DD-PLANS TTY, the Lincolnwood FCRC), the Des Plaines police human services line. Nothing can be said of them from here: a reader with a browser can check them.
- 2 (illinois-medicare-savings-program: 1-800-435-0774 and TTY 1-877-734-7429) come from HFS form 2378M, an XFA PDF with no extractable text. Unknown.
- 1 (caregiver-support-groups-evanston: 847-448-8620, Virtual Memory Café help line): the library's events list cuts the description at "For assistance call..."; the number is on each event's own page. Consistent, not checked to the digit.
- 1 (the IFRP number) was the case that started the check, and it is corrected.

Verdict: no defect established on a live page today. HYPOTHESIS: a browser read of the unreadable hosts would settle the 59; that is the operator's or the supervising session's to do if wanted (ops/operator/walled-sites.md lists the walled sites).

Also run 26 Dec 01:0xZ on drafts (90 guides, 0 leads) and on the branches of #552 and #553 (their new pages: 0 leads).
