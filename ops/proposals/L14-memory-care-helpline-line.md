# Proposal (L14, 1 Dec 2026): a sourced "free help today" line on two memory care guides

Pages (live on main): /guides/illinois-memory-care-assisted-living/ and /guides/pay-for-memory-care-illinois/.
Where: in the section a family reads after the main answer (before the related-guide cards), as one short paragraph.

Proposed text (quotation copied from the source as read 1 Dec 2026 with curl):
The Alzheimer's Association says its 24/7 Helpline "is a free service offering support for people living with dementia, caregivers, families and the public," at 800.272.3900, and that its agents "can also help you register for free in-person and virtual Caregiver Support Groups and Education Programs."

Source: https://www.alz.org/help-support/resources/helpline (add to SRC; check the host is allowed by check-citations.sh, alz.org is already cited on main pages that list the Helpline).
Scope: national service, everyone (people with dementia, caregivers, families, public); no payer, setting or state limit in the source.
Rules: no schedules or named hosts; no claim about any community; tel link optional only if the guide template already uses tel links elsewhere.
Checks: build, the five suites, the quotation checker on both slugs; LIBRARY DATE rule ("listed") if reviewed dates change; independent reader verify-live task for the commit.

## Blocker found 1 Dec 2026 (ACQ-396)
alz.org is not in check-guides.js PRIMARY_HOSTS (medicare.gov, cms.gov, illinois.gov, va.gov, assets.carescout.com, ilga.gov, cityofevanston.org, thehacc.org, irs.gov), and ROUTINE.md lists the same allowed hosts. Tried: an allowed-host source for the Helpline (web search of illinois.gov: none; the City of Evanston Dementia Friendly page, an allowed host, answers 403 to curl from here and its text read through a fetch tool names the Association and ALZConnected but no Helpline sentence). Widening a gate is not the worker's to do. Decision for the package: "May guides cite alz.org's Helpline page (alz.org/help-support/resources/helpline), for the Helpline only, the way irs.gov was opened for tax rules?" A yes is a one-line host addition by the supervising session; then ACQ-396 runs as written.
