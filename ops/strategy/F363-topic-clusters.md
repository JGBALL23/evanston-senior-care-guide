# F363 HubSpot: topic clusters and our Medicare hub

## Source
Read 3 Dec 2026: HubSpot blog, "Topic clusters: The next evolution of SEO" (Mimi An, updated 17 Jun 2026), whole page. Our own: main as of 3 Dec 2026 (_dist link graph, RELATED in build-guides.py); cloud.json scoreboard.search_console_pages (Make read 2 Dec, period 2-29 Nov).

## The idea
One broad pillar page answers the head question and links to every page that answers a narrower part; "Every cluster page links to the pillar". Descriptive anchors tell search engines how the pages relate. HubSpot itself warns that a cluster only beats loose pages when the content matches intent and earns authority.

## Us today
Plan: today's bottleneck is reach (S11); this block should move search visibility of the page that already holds half our impressions. /guides/does-medicare-pay-for-senior-care/ has 1239 impressions, 0 clicks, position 32.4. It links out to 12 related guides and 18 pages link to it. Three cluster guides that Search Console shows do not link to it at all: illinois-nursing-home-preadmission-screening (113 impressions), illinois-fide-snp-explained (68), nursing-homes-evanston (Medicare rehab coverage).

## The gap
Three missing spoke-to-hub links on pages Google already shows, on the query family ("does medicare pay for nursing home care") the hub answers.

## One test
ACQ-502 (ready 4 Dec 06:00Z, when the day's live-page limit resets): add the hub to RELATED on those three pages as one small review PR. Metric: the hub's average position in the next two Make reads; kill/keep at the read after 4 Jan 2027.

## Needs Joseph
Nothing beyond his usual package merge.

## Not applied, and why
Today: the day's three live-page changes are used (ACQ-501 held for the same reason). Rebuilding the hub's own content: it changed within 28 days (PJ01); measure that first.

Verdict: act (+1 task, ACQ-502).
