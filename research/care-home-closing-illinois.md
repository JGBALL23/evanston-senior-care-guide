# When a parent's nursing home or assisted living closes: page or no page?

Idea bank 9 of the growth loop ("when a home closes or changes hands"), worked as task ACQ-849. ESCG worker, 11 Dec 2026, session cse_014eaiSajKYNy78yZzUXbuUx.

## Why this family matters

A family told that a parent's home is closing must choose a new place within weeks. It has already decided on this level of care, it is near, and it tours at once. No family is closer to a tour request.

## Evidence (read 11 Dec 2026)

- **It happens near Evanston.** CBS News Chicago, 20 Aug 2025: Brookdale Lake View, 3121 N. Sheridan Rd., Chicago (about 6 miles south of Evanston), 256 units, told residents it was closing. Residency agreements were to end in as little as 60 days, and about half the residents had already found new housing. Residents described another downsizing, lost routines and friendships, and distress.
- **No closure is announced within ten miles today.** A web search on 11 Dec 2026 for 2026 closures in Evanston, Skokie, Wilmette, Glenview, Niles and the North Side of Chicago found none. HFSRB announcements searched the same day listed only hospital discontinuations.
- **No page covers it.** The build-guides.py files on main (dcd6d84) and drafts (816121e) mention a facility closing only as one clause in illinois-nursing-home-resident-rights, illinois-assisted-living-involuntary-move-out and illinois-medicaid-pending-nursing-home.
- **Search demand is small.** In Make's Search Console read of 9 Dec 2026, no query mentions a closure. The nearest pages are illinois-assisted-living-involuntary-move-out (12 impressions, position 15.0) and illinois-nursing-home-resident-rights (7 impressions, position 24.3).

## The rules, read today from their sources

| Rule | Who it applies to | Source |
|---|---|---|
| The administrator must give 60 days' notice before voluntarily closing a facility, or part of one if that part's closing requires moving more than 10% of residents. The notice goes to IDPH, the Office of State Long Term Care Ombudsman, each resident who must move, the resident's representative and, where practicable, a family member. It states the date and the reason. IDPH approves a closure plan, and the approved plan goes with the notice. The facility offers help finding another place. From the day the notice is submitted, a facility closing entirely admits no new residents. | Facilities licensed under the Illinois Nursing Home Care Act | 210 ILCS 45/3-423, ilga.gov (P.A. 98-834, eff. 1 Aug 2014) |
| Written notice of the closure and a relocation plan at least 60 days before closing. The notice goes to the state survey agency, the State Medicaid Agency, the State Long Term Care ombudsman, residents and their legal representatives or other responsible parties. No new admissions after the notice. Residents are to be moved to "the most appropriate facility or other setting in terms of quality, services, and location, taking into consideration the needs, choice, and best interests of each resident". | Nursing homes certified for Medicare (SNF) or Medicaid (NF) | CMS S&C: 11-18-NH, 1 April 2011, cms.gov |
| The owner gives 90 days' notice before voluntarily closing the establishment, or part of it if that part's closing ends residencies. The notice goes to IDPH, each resident whose residency must end, the resident's representative and, where practicable, a family member. It gives the date and the reason, and the establishment offers help finding another place. The resident rights list includes "the right to a minimum of 90 days' notice of a planned establishment closure". | Assisted living and shared housing establishments | 210 ILCS 9/100 and 9/95(13), ilga.gov |
| From 1 January 2027 the assisted living closure notice must also go to the Office of the State Long Term Care Ombudsman. | Assisted living and shared housing establishments | 210 ILCS 9/100 as amended by P.A. 104-509, eff. 1 Jan 2027, ilga.gov |
| The ombudsman contacts the administrator within 24 hours of a closure notice and visits within 48 hours. Ombudsmen tell residents their rights during a closure, "e.g., right to choose a new facility and to visit that facility before making a decision". They give visiting family members the program's contact details and visit residents again in their new homes. | Illinois Long-Term Care Ombudsman Program (nursing homes and assisted living) | IDoA, Ombudsman Policies and Procedures Manual, Chapter 1200 (07/2021), ilaging.illinois.gov |
| Long-Term Care Ombudsman Program: Senior HelpLine 1-800-252-8966 (711 TRS). | Illinois | ilaging.illinois.gov/programs/ltcombudsman.html |

## What stops the page on drafts today

The page's two central rules are statutes: 60 days for nursing homes under state law, and 90 days for assisted living. Both are printed only on ilga.gov.

- **Main allows ilga.gov.** Main's check-guides.js lists it in PRIMARY_HOSTS, with the note "ilga.gov added 2026-11-04 for the cost guide's Evanston section".
- **Drafts does not.** Drafts' check-guides.js still lists medicare.gov, cms.gov, illinois.gov, va.gov, assets.carescout.com and irs.gov.
- **No other permitted page states the 90-day rule.** No illinois.gov page found on 11 Dec 2026 does. Without it, an assisted living family would get no notice period at all, or a scope error such as the 30-day involuntary-termination notice applied to a closure.

The worker may not edit gates on drafts. Building the page without the statutes would leave out the fact these families need most.

## Recommendation

1. **The supervising session** brings drafts' check-guides.js PRIMARY_HOSTS into line with main (ilga.gov, as allowed on main since 4 Nov 2026). This is a gate file the worker may not touch. It unblocks every drafts guide that needs a statute, not only this one.
2. **Then build the guide on drafts** (task ACQ-849 is re-queued as waiting for that change). Working title: "Your parent's nursing home or assisted living is closing: what Illinois requires and what to do first". Its contents:
   - the notice and who gets it (60 or 90 days, by setting), and the 2027 ombudsman addition;
   - the closure plan and no new admissions;
   - the right to choose the new place and to visit it before deciding;
   - the ombudsman's role, and calling 1-800-252-8966 on day one;
   - comparing places, linking the live inspection-records, resident-rights and move-out guides.
3. **When a closure within ten miles is announced,** the operator is told the same day (FOR THE OPERATOR line), with the page if it is live. Naming the home is the owner's yes.
4. **The 1 January 2027 change** (ombudsman notice for assisted living closures) is a dated hook for the page's first post.

## Sources opened this session

- cbsnews.com/chicago/news/residents-forced-move-chicago-senior-living-community-is-closing (20 Aug 2025)
- ilga.gov 210 ILCS 45/3-423; 210 ILCS 9/80, 9/95, 9/100 (read 11 Dec 2026)
- cms.gov S&C: 11-18-NH (1 Apr 2011, PDF)
- hfs.illinois.gov provider notice of 22 Jan 2015 (closure rules for specialized mental health rehabilitation facilities: same 60-day state rule and federal ombudsman notice)
- ilaging.illinois.gov LTCOP Policies and Procedures Manual, Chapter 1200 (07/2021); ilaging.illinois.gov/programs/ltcombudsman.html
- drafts and main check-guides.js and build-guides.py
