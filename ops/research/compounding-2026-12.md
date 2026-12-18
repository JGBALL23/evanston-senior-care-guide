# What earlier work still brings: 22 Nov to 18 Dec 2026

Task ACQ-1356, run cse_014eaiSdMeQ3pJxGPh5sBwvH, 18 Dec 2026. Written by `python3 ops/tools/compounding.py --site <clone of main> --until 2026-12-18 --md`.
Read-only on its inputs (ops/cloud.json, ops/state.json, the newest gsc-*-make.md, git history of main). Totals only.

Labels: **verified** = read from the source that counts it; **estimate** = derived by a rule that can be wrong; **incomplete** = the source cannot give the split asked for; **automated** = host totals that may include crawlers and the worker's own checks.

## (1) Search impressions and clicks: all pages by month, and older against younger pages

| period | pages | days or pages | impressions | clicks | label |
|---|---|---|---|---|---|
| 2026-11 | all pages | 9 | 1782 | 6 | verified (Search Console daily rows) |
| 2026-12 | all pages | 13 | 2778 | 14 | verified (Search Console daily rows) |
| 2026-11-16..2026-12-13 | live <=28 days at read end | 72 pages | 3358 | 13 | estimate (one 28-day page read split by first-live date; no per-page month rows) |
| 2026-11-16..2026-12-13 | live >28 days at read end | 16 pages | 2121 | 9 | estimate (one 28-day page read split by first-live date; no per-page month rows) |

Read 2026-12-16T19:11Z from research/gsc-2026-12-16-make.md; age cut = first live on or before 2026-11-15 (28 days before 2026-12-13). Search Console rows end 2026-12-13; days after it are incomplete.

## (2) Visits and tour-path steps from listings on other organisations' pages

| tag | live since | period | visitors/visits | tour-path steps | tour requests | label |
|---|---|---|---|---|---|---|
| em-1207q | 2026-12-07 | since live (no month split) | 0 | 0 | 0 | incomplete (per_tag holds totals only; visitors before 16 Dec, visits after; a link without referrer or tag is not counted) |
| ls-1205a | 2026-12-11 | since live (no month split) | 1 | 1 | 0 | incomplete (per_tag holds totals only; visitors before 16 Dec, visits after; a link without referrer or tag is not counted) |
| all referrals | 2026-11 | 9 days read, 0 unread | 0 | - | - | automated (host totals; from 16 Dec visits, crawlers with browser agents may count) |
| all referrals | 2026-12 | 17 days read, 1 unread | 11 | - | - | automated (host totals; from 16 Dec visits, crawlers with browser agents may count) |

Tour-path steps = checklist opens + assessment starts + tour-question views + tour-form views + tour requests.

## (3) Whole site per month, for scale (tour requests: verified from Gmail; 0 genuine to date)

| month | days | visitors/visits | search | facebook | referral | other | tour requests | label |
|---|---|---|---|---|---|---|---|---|
| 2026-11 (visitors) | 9 read, 0 unread | 34 | 3 | 22 | 0 | 9 | 0 | estimate (beacon visitors, rules of the time) |
| 2026-12 (visitors) | 14 read, 1 unread | 37 | 7 | 12 | 7 | 11 | 0 | estimate (beacon visitors, rules of the time) |
| 2026-12 (visits, from 16 Dec) | 3 read, 0 unread | 41 | 3 | 0 | 4 | 34 | 0 | automated (host totals) |

The series breaks on 16 Dec 2026 (scoreboard note): rows before count visitors, rows after count visits.

## What it says (each with its label)

- Older pages carry more search per page (estimate): the 16 pages live more than 28 days at the read's end drew 2,121 impressions (about 133 per page) and 9 clicks; the 72 younger pages drew 3,358 (about 47 per page) and 13 clicks. Search Console daily rows (verified) rose from 1,782 impressions and 6 clicks over 9 November days to 2,778 and 14 over 13 December days. This is the one series where finished work visibly keeps bringing more; the split is by first-live date of one 28-day read, so it cannot tell age from topic.
- Listings on other organisations' pages (incomplete): the office credit (live since 7 Dec) shows 0 tagged visits because its link carries no tag and no referrer; the 2-1-1 record (since 11 Dec) shows 1 visitor and 1 tour-question view. All referral traffic in December: 11 (automated). Neither listing can yet be said to bring or not bring visitors.
- Tour requests: 0 genuine in every month (verified from Gmail; the 16 Dec test is excluded).
- Gaps that keep this incomplete: no per-page Search Console rows by month (Make sends one 28-day page read); per_tag keeps totals, not dates; the visitor series breaks on 16 Dec. The proposal ops/improve/proposals/2026-12-18-compounding-headlines.md names what would close the first two.
