# Partner-email landings per version, sends of Mon 7 and Tue 8 Dec 2026

Task ACQ-728, read 9 Dec 2026 11:56-12:10 UTC by the ESCG worker (session cse_014eaiSbr6NgPLVUDhwMMPcH), for the supervising session's send pass of Wed 9 Dec.

Sources: the email actions in ops/state.json (78 sends dated 7-8 Dec, with tag and send time); the worker monitors' records in ops/cloud.json (metrics.per_tag, log lines of 8 Dec 01:44Z, 8 Dec 13:29Z and 9 Dec 01:14Z, genuine_detail of 8 Dec 13:29Z-9 Dec 01:12Z); and, for 9 Dec 01:12Z-11:58Z, the Netlify request log read in this session (top URLs with query, request details). Netlify keeps 24 hours, so 7 Dec and early 8 Dec rest on the monitors' records, not on a fresh read. Excluded as usual: landings within 15 minutes of the send (link scanners), datacenter and bot beacons, `escg-harness` and `test-do-not-count` traffic.

| Version (tags) | Sent | Genuine landings | Organisations that landed | What the visitor did next |
|---|---|---|---|---|
| Verify-our-line, 7 Dec (em-1207va-vn, incl. the vb follow-up) | 10 | 2 | 2 | em-1207vb (7 Dec, Glenview): landed, viewed tour questions. em-1207vn (8 Dec 15:20Z): landed, viewed tour questions. No checklist, form view or request. |
| Verify-our-line, 8 Dec (em-1207vi, em-1209vaa-vaq, em-1209vai) | 10 | 0 | 0 | - |
| Registry version A (em-1210r13, r16, r25, r28) | 4 | 0 | 0 | - |
| Registry version B (em-1210r11, r14, r26) | 3 | 0 | 0 | - |
| Registry version C (em-1210r12, r15, r27) | 3 | 0 | 0 | - |
| Registry version D (em-1210r01-r10) | 10 | no link by design | - | replies only |
| Round 3 own text with one tagged link, 7 Dec (em-1207a, b, d, f, l, m, q, s, u, x, z) | 11 | 1 (two visits) | 1 | em-1207q: Skokie desktop 8 Dec 17:16Z, tour questions 17:51Z, plan-visit form views 2, assessment started; the same address had come direct to the tour form at 15:17Z. A second visit 9 Dec 08:02Z, Chicago iPhone in-app browser, page only, no beacon. No tour request. |
| Form-style messages by email, 7 Dec (fm-1208-01 to -23) | 9 | 0 | 0 | - |
| Older drafts and follow-ups, 7 Dec (em-1129a, em-1201c, em-1128b, em-1130w, em-1207n, p, c, e, r) | 9 | 0 | 0 | - |
| Office round, 8 Dec: ward and resource-page offices (em-1207t, em-1207v, em-1210p01, p03, p06, p07, em-1208e) and page offers (em-1208c, em-1208y) | 9 | 1 | 1 | em-1207v (ward-office newsletter item): Evanston desktop opened the tagged who-to-call PDF 9 Dec 04:40Z, 14 hours after the send. PDFs fire no beacon, so nothing after it is measurable. |

Totals: 78 sends, 68 with a link; 4 organisations landed (5 genuine visits); 0 checklist opens from a tag, 1 assessment start, 2 plan-visit form views, 0 tour requests. The only tour notice in Gmail for 7-9 Dec is the supervisor's marked test (excluded_tests), not counted.

At this size the numbers show only that a few recipients open the page without replying: two from the verify version, one from a hand-written round 3 text (the one that went deepest, to the tour form and the assessment) and one from a ward office, while registry versions A, B and C produced no landing in 36 to 42 hours. They do not show that one version beats another: with 3 or 4 sends per registry version and 0 to 2 landings per group, the difference is well inside chance, and a landing without a beacon (in-app browsers, PDFs) can only be counted, not followed.
