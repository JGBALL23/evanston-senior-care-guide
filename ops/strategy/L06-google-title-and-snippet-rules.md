# L06. What Google says decides the title and description it prints (1 Dec 2026)

## Source
Read 1 Dec 2026: Google Search Central, "Influencing your title links in Google Search" (developers.google.com/search/docs/appearance/title-link) and "Control your snippets in search results" (developers.google.com/search/docs/appearance/snippet). Our ten pages with the most impressions (Make Search Console read of 25 Nov) read from main's _dist the same day.

## The idea
Google prints a title from the title element first, but may rewrite it from the h1, og:title, other prominent text or link text when the title is half-empty, obsolete (a date that conflicts with the visible title), inaccurate, micro-boilerplate (near-identical across pages), or when no main title is clear. Titles: descriptive, concise, distinct per page, site name at the start or end after a delimiter; no length limit, Google truncates to the device. Snippets come mostly from the page text matched to the query; the meta description is used when it describes the page better; it should be unique, summarise the whole page and carry useful details; no length limit.

## Us today
All 10 pages: a distinct title ending " | Evanston Senior Care Guide"; og:title equals the title without the site name; no year in any title or h1; unique descriptions of 148-159 characters, each stating the answer and who it applies to; no duplicate title or description anywhere in _dist; no robots restriction. Five of the ten have a question h1 that differs from the keyword title (VA caregiver, estate recovery, pre-admission screening, advance directive, Medicare Savings), which Google's page treats as normal (it names the h1 as a source, not a conflict). Three of those titles changed 28-30 Nov and are under measurement.

## The gap
None against Google's stated rules. Nothing here explains 0 clicks: at average positions 32-53 for seven of the ten, the printed result is rarely seen (I05).

## One test
None. The next Search Console read after 28 Nov measures the three title changes already made.

## Needs Joseph
Nothing.

## Not applied, and why
Shortening titles to about 60 characters: Google sets no limit and truncation cuts our site name, not the question (I05). Aligning h1 and title: no rule asks for it, and the 28-day rule holds three of them.

Verdict: drop (nothing to apply). Reopens: a Search Console read showing a page in the top 10 with impressions and no clicks.
