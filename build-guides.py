#!/usr/bin/env python3
"""
BUILD-GUIDES  —  the article library, generated from one file.

Why a generator and not five hand-written pages: the owner asked for an
SEO foundation built once and maintained occasionally. Every page shares a
head, a nav, a footer, a sources block and a sitemap entry. Hand-editing
five copies of that is how a site drifts — one page keeps a stale figure,
another loses its canonical, and nobody notices for a year.

Here, each guide is a dict. Adding one means adding a dict. The sitemap,
the /guides/ index, the internal links and the "last reviewed" dates all
follow automatically.

EVERY FIGURE IN THIS FILE WAS READ FROM A PRIMARY SOURCE. The original five
guides were verified on 2026-10-18 against:
  - medicare.gov/basics/costs/medicare-costs        (Part A deductible, SNF)
  - medicare.gov/coverage/skilled-nursing-facility-snf-care
  - hfs.illinois.gov/medicalprograms/slf/residentfactsheet.html  (PNA, GCC)
  - CareScout 2025 Cost of Care Survey, published 2026 — the same PDF the
    assessment already cites, so the guides and the result pages can never
    disagree about a number.

Guides added later carry their own "reviewed" date and their own sources;
2026-10-23 added the Community Care Program and the Medicaid long-term-care
guide, the latter verified against four HFS pages including the 22 January
2026 spousal impoverishment notice.

2026-11-04 (Experiment 1): the cost guide was re-verified against the same
CareScout PDF, and its "What this means in Evanston" section was rewritten
from CareScout's 2025 methodology PDF, the Assisted Living and Shared
Housing Act (210 ILCS 9/15, 9/85 and 9/90 on ilga.gov, an approved legal
source, cross-checked against Public Act 104-0589) and IDPH's assisted
living page. Four listing websites were read only to describe what kind of
number they publish; no figure from any of them is printed. An independent
fact-check of the section ran before review.

Nothing here is from a lead-generation aggregator. If a figure cannot be
read from a government or survey primary source, it does not go on a page.

Run:  python build-guides.py
Writes: _dist/guides/*.html, _dist/guides/index.html, _dist/sitemap.xml
"""

import io, os, re, datetime
from urllib.parse import quote

SITE = "https://evanstonseniorcareguide.com"
OUT = "_dist/guides"

# REVIEWED is the date the ORIGINAL five were verified against their sources.
# It is the default, not a global stamp. A guide written later carries its own
# "reviewed" key and prints its own date.
#
# Why this is per-guide: the date on a page is a factual claim about when a
# human or a tool last read the source. Bumping one global constant because
# ONE new guide was researched today would silently re-date six pages that
# nobody re-checked - exactly the kind of quiet, confident falsehood the rest
# of this file exists to prevent. A daily routine adding a guide must stamp
# only the guide it actually researched.
REVIEWED = "2026-10-18"
REVIEWED_HUMAN = "18 October 2026"


def reviewed_iso(g):
    return g.get("reviewed", REVIEWED)


def reviewed_human(g):
    d = datetime.date(*[int(x) for x in reviewed_iso(g).split("-")])
    return "%d %s %d" % (d.day, d.strftime("%B"), d.year)


def listed_iso(g):
    """The date a guide joined the library: its review date, unless it was
    re-reviewed later, in which case "listed" keeps the original date."""
    return g.get("listed", reviewed_iso(g))


def newest_listed():
    """The /guides/ footer and the sitemap's library-level entries (homepage,
    /guides/, privacy notice) carry the most recent date a guide was ADDED.
    A re-review changes only that guide's own page, JSON-LD and sitemap entry:
    re-dating one guide must not tell crawlers that pages which did not change
    were rewritten that day (owner, 2026-11-04)."""
    return max(listed_iso(g) for g in GUIDES)

# --------------------------------------------------------------------------
# VERIFIED FIGURES — one definition each, reused everywhere.
# An annual refresh edits this block and nothing else.
# --------------------------------------------------------------------------
F = {
    "al_median": "$6,219",
    "nh_semi": "$8,304",
    "nh_private": "$9,216",
    "partA_deductible": "$1,736",
    "snf_coins": "$217",
    "snf_total_80": "$17,360",
    "pna": "$120",
    "hfs_room_board": "$874",
    "hfs_double": "$625.50",
    "ccp_assets": "$17,500",
    "ccp_line": "1-800-252-8966",
    "csra_2026": "$143,172",
    "csmna_2026": "$4,066.50",
    "hospice_zero": "$0",
    "hospice_rx_copay": "$5",
    "hospice_respite_coins": "5%",
    "va_mapr_basic_single": "$17,441",
    "va_mapr_hb_single": "$21,313",
    "va_mapr_aa_single": "$29,093",
    "va_mapr_basic_1dep": "$22,839",
    "va_mapr_hb_1dep": "$26,710",
    "va_mapr_aa_1dep": "$34,488",
    "va_networth_limit": "$163,699",
    "va_nh_medicaid_rate": "$90",
    "va_survivor_basic_single": "$11,699",
    "va_survivor_hb_single": "$14,298",
    "va_survivor_aa_single": "$18,697",
    "va_survivor_basic_1dep": "$15,311",
    "va_survivor_hb_1dep": "$17,902",
    "va_survivor_aa_1dep": "$22,304",
    # 2026 Part B deductible, Medicare.gov costs page, read 17 Nov 2026.
    "partB_deductible": "$283",
    # CareScout 2025 Cost of Care Survey, Illinois rows of the state tables
    # (PDF 298701), read 30 Nov 2026 for the care cost calculator (ESCG
    # worker, project PJ09): the annual medians and the bases the tables'
    # footnotes print. Assisted living and nursing home annuals are "Based on
    # 12 months of care"; in-home care "Based on 44 hours per week by 52
    # weeks" ($36 an hour as reported); adult day "Based on 5 days a week for
    # 52 weeks" ($91 a day as reported).
    "al_annual": "$74,628",
    "nh_semi_annual": "$99,645",
    "nh_private_annual": "$110,595",
    "inhome_annual": "$82,368",
    "inhome_hourly": "$36",
    "adult_day_annual": "$23,725",
    "adult_day_daily": "$91",
}

# DERIVED, never typed. VA publishes the Aid and Attendance rate annually; a
# family comparing it against a monthly care bill has to divide by twelve, and
# a hand-typed monthly figure is exactly the kind of number that drifts when
# the December COLA moves the annual one. Computed from the annual figure so
# the two can never disagree, and floored rather than rounded up so the
# comparison never overstates what VA pays.
F["va_mapr_aa_single_month"] = "$%s" % format(
    int(F["va_mapr_aa_single"].lstrip("$").replace(",", "")) // 12, ",")

SRC = {
    "medicare_nh_choosing": ('Medicare.gov — Your Guide to Choosing a Nursing Home or Other '
                             'Long-Term Services & Supports (publication 02174)',
                             'https://www.medicare.gov/care-compare/en/assets/resources/'
                             'nursing-home/02174-nursing-home-other-long-term-services.pdf'),
    "carescout": ('CareScout 2025 Cost of Care Survey, published 2026',
                  'https://assets.carescout.com/x/5c90319b6a/298701.pdf'),
    "mcosts": ('Medicare.gov — Medicare costs',
               'https://www.medicare.gov/basics/costs/medicare-costs'),
    "msnf": ('Medicare.gov — Skilled nursing facility (SNF) care',
             'https://www.medicare.gov/coverage/skilled-nursing-facility-snf-care'),
    "mstatus": ('Medicare.gov — Appealing a change in status during a hospital stay',
                'https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/original-medicare/denial-part-a-hospital-status'),
    "mstatusfast": ('Medicare.gov — Appeal when a hospital changes your status',
                    'https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/original-medicare/appeal-part-a-hospital-status-change'),
    "mltc": ('Medicare.gov — Long-term care',
             'https://www.medicare.gov/coverage/long-term-care'),
    "jimmo": ('CMS — Jimmo v. Sebelius Settlement Agreement Fact Sheet',
              'https://www.cms.gov/medicare/medicare-fee-for-service-payment/snfpps/downloads/jimmo-factsheet.pdf'),
    "mcompare": ('Medicare.gov — Care Compare',
                 'https://www.medicare.gov/care-compare/'),
    "hfs_slf": ('Illinois HFS — Supportive Living Program Resident Fact Sheet',
                'https://hfs.illinois.gov/medicalprograms/slf/residentfactsheet.html'),
    "hfs_hcbs": ('Illinois HFS — Home and Community Based Services waivers',
                 'https://hfs.illinois.gov/medicalclients/hcbs.html'),
    "hfs_rb": ('Illinois HFS Provider Notice, 26 November 2025 — Supportive Living room and board',
               'https://hfs.illinois.gov/medicalproviders/notices/notice.prn251126a.html'),
    "hfs_slp_rates": ('Illinois HFS — Supportive Living reimbursement',
                      'https://hfs.illinois.gov/medicalproviders/medicaidreimbursement/supportivelivinging.html'),
    "idph_al_div": ('Illinois Department of Public Health \u2014 Assisted Living',
                    'https://dph.illinois.gov/topics-services/health-care-regulation/assisted-living.html'),
    # 2026-11-06, the independent-living guide's Evanston section. Each page
    # was read that day. NITA is the RTA's new name; Reduced Fare covers
    # riders 65+, Ride Free covers Benefit Access enrollees. Access Evanston:
    # 65+ (or under 65 with a disability), income up to $35,000 for one person
    # (2026-11-26 audit: the $60,000-for-two figure on the City's page belongs to
    # the wheel-tax discount, not the transportation program; the program is for
    # zip codes 60201 and 60202), a choice of $5 one-way taxi coupons within Evanston
    # or a City-matched transportation debit card, applications at the City's
    # community centers. HACC does not run the Evanston building; it
    # subsidizes rent there (62+, very low income; the resident pays 30% of
    # income and HACC the rest). Its October 2021 waitlist for that building
    # was online only and open three days. HACC's November 2023 senior notice
    # was dropped after the fact-check: it covers no Evanston building.
    "nita_fares": ('Northern Illinois Transit Authority \u2014 free and reduced fare '
                   'programs',
                   'https://nita.illinois.gov/riders/free-and-reduced-fare-programs'),
    "evanston_access": ('City of Evanston \u2014 Access Evanston Program',
                        'https://www.cityofevanston.org/accessevanston'),
    "hacc_evanston": ('Housing Authority of Cook County \u2014 senior apartments in '
                      'Evanston',
                      'https://thehacc.org/property/ann-rainey-apartments/'),
    "hacc_waitlist_2021": ('Housing Authority of Cook County \u2014 Evanston senior '
                           'waitlist notice, October 2021',
                           'https://thehacc.org/app/uploads/2021/10/Project-Based-Voucher-'
                           'Wait-List-Opening-Ann-Rainey-Apartments.pdf.pdf'),
    "hacc_home": ('Housing Authority of Cook County \u2014 affordable housing waitlists',
                  'https://thehacc.org/'),
    "medicare_ltc": ('Medicare.gov \u2014 Long-term care coverage',
                     'https://www.medicare.gov/coverage/long-term-care'),
    # CareScout's own methodology for the 2025 survey (document 131168,
    # 03/02/26): one-bedroom private-pay rates "as they ranged from basic care
    # to more substantial care", the midpoint used where a range was given,
    # community or entrance fees recorded separately, 434 regions based on
    # 387 metropolitan areas. Read from the PDF on 2026-11-04.
    "carescout_method": ('CareScout 2025 Cost of Care Survey \u2014 Methodology',
                         'https://assets.carescout.com/x/e3933bfcf1/131168.pdf'),
    # The cost guide's one published Evanston example (owner-approved
    # 2026-11-12). Both pages are the community's own, read 12 November 2026.
    "trulee_plans": ('Trulee Evanston \u2014 Floor plans (assisted living prices, read 12 November 2026)',
                     'https://truleeevanston.com/floor-plans/'),
    "trulee_care": ('Trulee Evanston \u2014 Your Choice care program (read 12 November 2026)',
                    'https://truleeevanston.com/your-choice/'),
    # The Assisted Living and Shared Housing Act, read on ilga.gov 2026-11-04.
    # Section 15 was amended by P.A. 104-0589, and the compiled page has not
    # caught up, so both are cited. The sentences relied on here (assessment
    # before admission, at least yearly and after a significant change, the
    # service plan as a basis for the contract) read the same in that Act.
    # Sections 85 and 90 are unamended since 2005.
    "ilcs_al_15": ('Assisted Living and Shared Housing Act, 210 ILCS 9/15 \u2014 '
                   'assessment and service plan',
                   'https://www.ilga.gov/Documents/legislation/ilcs/documents/021000090K15.htm'),
    "pa_104_0589": ('Public Act 104-0589 \u2014 amends 210 ILCS 9/15',
                    'https://ilga.gov/Legislation/PublicActs/View/104-0589'),
    "ilcs_al_85": ('Assisted Living and Shared Housing Act, 210 ILCS 9/85 \u2014 '
                   'contract requirements',
                   'https://www.ilga.gov/Documents/legislation/ilcs/documents/021000090K85.htm'),
    "ilcs_al_90": ('Assisted Living and Shared Housing Act, 210 ILCS 9/90 \u2014 '
                   'contents of the contract',
                   'https://www.ilga.gov/Documents/legislation/ilcs/documents/021000090K90.htm'),
    # 2026-12-01 (ESCG worker ACQ-348): Section 90 as amended by P.A. 104-191
    # (eff. 1-1-26) and the IDPH contract rule, both read with curl from
    # ILGA's public file repository (ftp.ilga.gov, "synchronized nightly from
    # ILGA production systems"), full certificate validation, 1 December 2026.
    # Cited by the quote checklist only; the cost guide keeps ilcs_al_90.
    "ilcs_al_90_current": ('Assisted Living and Shared Housing Act, 210 ILCS 9/90 \u2014 '
                           'contents of the contract (as amended by P.A. 104-191, '
                           'effective 1 January 2026)',
                           'https://ftp.ilga.gov/ILCS/Ch%200210/Act%200009/021000090K90.html'),
    "iac_295_2030": ('Illinois Administrative Code, 77 Ill. Adm. Code 295.2030 \u2014 '
                     'Establishment Contracts (assisted living and shared housing)',
                     'https://ftp.ilga.gov/JCAR/AdminCode/077/077002950B20300R.html'),
    # 2026-12-02 (ESCG worker ACQ-377): the couples guide. Sections 10, 75 and
    # 150 of the Act and Sections 295.200 and 295.4010 of the IDPH rules, all
    # read with curl from ILGA's public file repository (ftp.ilga.gov), full
    # certificate validation, 2 December 2026.
    "ilcs_al_10_repo": ('Assisted Living and Shared Housing Act, 210 ILCS 9/10 \u2014 '
                        'definitions',
                        'https://ftp.ilga.gov/ILCS/Ch%200210/Act%200009/021000090K10.html'),
    "ilcs_al_75": ('Assisted Living and Shared Housing Act, 210 ILCS 9/75 \u2014 '
                   'residency requirements',
                   'https://ftp.ilga.gov/ILCS/Ch%200210/Act%200009/021000090K75.html'),
    "ilcs_al_150": ('Assisted Living and Shared Housing Act, 210 ILCS 9/150 \u2014 '
                    'Alzheimer and dementia programs',
                    'https://ftp.ilga.gov/ILCS/Ch%200210/Act%200009/021000090K150.html'),
    "iac_295_200": ('Illinois Administrative Code, 77 Ill. Adm. Code 295.200 \u2014 '
                    'Definitions (assisted living and shared housing)',
                    'https://ftp.ilga.gov/JCAR/AdminCode/077/077002950A02000R.html'),
    "ilcs_aoa_404": ('Illinois Act on Aging, 20 ILCS 105/4.04 \u2014 Long Term Care '
                     'Ombudsman Program',
                     'https://ftp.ilga.gov/ILCS/Ch%200020/Act%200105/002001050K4.04.html'),
    "iac_295_4010": ('Illinois Administrative Code, 77 Ill. Adm. Code 295.4010 \u2014 '
                     'Service Plan (assisted living and shared housing)',
                     'https://ftp.ilga.gov/JCAR/AdminCode/077/077002950D40100R.html'),
    # 2026-11-05: this site is the Illinois Hospital Report Card. It covers
    # hospitals and surgery centres only, not nursing homes or assisted living.
    # The inspection guide no longer cites it (Experiment 2).
    "idph": ('Illinois Department of Public Health — Health Care Report Card',
             'https://healthcarereportcard.illinois.gov/'),
    # Experiment 2, 2026-11-05: where each kind of Illinois inspection record is
    # kept. Every page below was read on 2026-11-05. The quarterly reports list
    # IDPH's actions under the Nursing Home Care Act, one entry per facility
    # with its name, address, survey date, violation types and fines. The
    # Type "AA" page was first cited on lig.ilga.gov; that host answered 404
    # on 2026-12-01, so it is cited at ILGA's /Documents/ address, which loads
    # directly. The other three types were read on ilga.gov.
    "idph_nh": ('Illinois Department of Public Health — Nursing Homes',
                'https://dph.illinois.gov/topics-services/health-care-regulation/nursing-homes.html'),
    "idph_nh_quarterly": ('Illinois Department of Public Health — Quarterly Reports '
                          'of Nursing Home Violators',
                          'https://dph.illinois.gov/topics-services/health-care-regulation/'
                          'nursing-homes/violator-quarterly-reports.html'),
    "ilcs_nh_3_210": ('Nursing Home Care Act, 210 ILCS 45/3-210 — records a facility '
                      'keeps for public inspection',
                      'https://www.ilga.gov/Documents/legislation/ilcs/documents/021000450K3-210.htm'),
    "ilcs_nh_aa": ('Nursing Home Care Act, 210 ILCS 45/1-128.5 — Type “AA” '
                   'violation',
                   'https://www.ilga.gov/Documents/legislation/ilcs/documents/021000450K1-128.5.htm'),
    "ilcs_nh_a": ('Nursing Home Care Act, 210 ILCS 45/1-129 — Type “A” violation',
                  'https://www.ilga.gov/Documents/legislation/ilcs/documents/021000450K1-129.htm'),
    "ilcs_nh_b": ('Nursing Home Care Act, 210 ILCS 45/1-130 — Type “B” violation',
                  'https://www.ilga.gov/Documents/legislation/ilcs/documents/021000450K1-130.htm'),
    "ilcs_nh_c": ('Nursing Home Care Act, 210 ILCS 45/1-132 — Type “C” violation',
                  'https://www.ilga.gov/Documents/legislation/ilcs/documents/021000450K1-132.htm'),
    # 9/10 excludes nursing homes from "assisted living establishment" but lets
    # a nursing home convert distinct parts, and a life care facility convert
    # sections, to assisted living: one campus, more than one licence.
    "ilcs_al_10": ('Assisted Living and Shared Housing Act, 210 ILCS 9/10 — '
                   'definitions',
                   'https://www.ilga.gov/Documents/legislation/ilcs/documents/021000090K10.htm'),
    "ilcs_al_110": ('Assisted Living and Shared Housing Act, 210 ILCS 9/110 — powers '
                    'and duties of the Department',
                    'https://www.ilga.gov/Documents/legislation/ilcs/documents/021000090K110.htm'),
    "iac_al_1020": ('Illinois Administrative Code, 77 Ill. Adm. Code 295.1020 — '
                    'information to be made available to the resident',
                    'https://ilga.gov/ftp/JCAR/AdminCode/077/077002950A10200R.html'),
    # 4/10 defines "facility" to include nursing homes, assisted living and
    # shared housing, life care facilities and supportive living.
    "ilcs_alz_15": ('Alzheimer’s Disease and Related Dementias Special Care '
                    'Disclosure Act, 210 ILCS 4/15 — disclosure requirements',
                    'https://www.ilga.gov/Documents/legislation/ilcs/documents/021000040K15.htm'),
    "idoa_legal": ('Illinois Department on Aging — Legal Assistance',
                   'https://ilaging.illinois.gov/programs/legalassistance.html'),
    "idoa_ccp": ('Illinois Department on Aging — Community Care Program',
                 'https://ilaging.illinois.gov/programs/ccp.html'),
    "idoa_homemaker": ('Illinois Department on Aging — In-Home Service',
                       'https://ilaging.illinois.gov/programs/homemaker.html'),
    "hfs_elderly": ('Illinois HFS — Persons who are Elderly waiver',
                    'https://hfs.illinois.gov/medicalclients/hcbs/elderly.html'),
    "hfs_ltc_clients": ('Illinois HFS — Long Term Care (for clients)',
                        'https://hfs.illinois.gov/medicalclients/ltc'),
    "hfs_ltc_providers": ('Illinois HFS — Long Term Care provider programs',
                          'https://hfs.illinois.gov/medicalproviders/providerprograms/longtermcare.html'),
    "hfs_spenddown": ('Illinois HFS — Spenddown brochure (HFS 591SP)',
                      'https://hfs.illinois.gov/info/brochures-and-forms/brochures/hfs591sp.html'),
    "hfs_spousal2026": ('Illinois HFS Provider Notice, 22 January 2026 — 2026 spousal impoverishment standards',
                        'https://hfs.illinois.gov/medicalproviders/notices/notice.prn260122a.html'),
    "hfs_pna2024": ('Illinois HFS Provider Notice, 25 January 2024 — Personal Needs Allowance increase in nursing facilities',
                    'https://hfs.illinois.gov/medicalproviders/notices/notice.prn240125a.html'),
    "idoa_ombudsman": ('Illinois Department on Aging — Long-Term Care Ombudsman Program',
                       'https://ilaging.illinois.gov/programs/ltcombudsman.html'),
    "idoa_ombudsman_contact": ('Illinois Department on Aging — Office of the State Long-Term Care Ombudsman, contact information',
                               'https://ilaging.illinois.gov/programs/ltcombudsman/contact-information--office-of-the-state-long-term-care-ombudsma.html'),
    "idph_ccr_form": ('Illinois Department of Public Health — Health Care Facility Complaint Form',
                      'https://dph.illinois.gov/content/dam/soi/en/web/idph/forms/topics-services/'
                      'health-care-regulation/complaints/healthcarefacilitycomplaintform20210625.pdf'),
    "idph_ccr": ('Illinois Department of Public Health — Health care facility complaints',
                'https://dph.illinois.gov/topics-services/health-care-regulation/complaints.html'),
    "hfs_estate_guide": ('Illinois HFS — Guide to the Medicaid Estate Recovery Program',
                        'https://hfs.illinois.gov/medicalclients/medicaidestaterecovery/guidetothemedicaidestaterecoveryprogram.html'),
    "hfs_estate_faq": ('Illinois HFS — Medicaid Estate Recovery, Frequently Asked Questions',
                       'https://hfs.illinois.gov/medicalclients/medicaidestaterecovery/faqs.html'),
    "hfs_hardship_app": ('Illinois HFS — Application for Hardship Waiver (PDF)',
        'https://hfs.illinois.gov/content/dam/soi/en/web/hfs/medicalclients/medicaidestaterecovery/hardshipwaiverenglish.pdf'),
    "hfs_hardship_page": ('Illinois HFS — Hardship Waiver Application',
        'https://hfs.illinois.gov/medicalclients/medicaidestaterecovery/hardshipwaiver.html'),
    "hfs_hardship_guide": ('Illinois HFS — Hardship Waiver Application: Short Guide for Completion (PDF)',
        'https://hfs.illinois.gov/content/dam/soi/en/web/hfs/medicalclients/medicaidestaterecovery/estaterecoveryhardshipwaiverguideenglish.pdf'),
    "hfs_estate_liens": ('Illinois HFS — Liens and Estate Recovery',
                        'https://hfs.illinois.gov/medicalclients/medicaidestaterecovery/liensandestaterecovery.html'),
    "mhospice": ('Medicare.gov — Hospice care',
                'https://www.medicare.gov/coverage/hospice-care'),
    "va_elig": ('VA.gov — Veterans Pension eligibility',
               'https://www.va.gov/pension/eligibility/'),
    "va_rates": ('VA.gov — Veterans Pension rates',
                'https://www.va.gov/pension/veterans-pension-rates/'),
    "va_aa": ('VA.gov — Aid and Attendance and Housebound benefits',
             'https://www.va.gov/pension/aid-attendance-housebound/'),
    "va_survivors": ('VA.gov — Survivors Pension',
                     'https://www.va.gov/pension/survivors-pension/'),
    "va_survivors_rates": ('VA.gov — Survivors Pension rates',
                           'https://www.va.gov/pension/survivors-pension-rates/'),
    "va_apply": ('VA.gov — How to apply for Veterans Pension benefits',
                'https://www.va.gov/pension/how-to-apply/'),
    "va_vdc": ('VA.gov — Veteran Directed Care',
              'https://www.va.gov/geriatrics/pages/veteran-directed_care.asp'),
    "va_cc_elig": ('VA.gov — Eligibility for community care outside VA',
                  'https://www.va.gov/resources/eligibility-for-community-care-outside-va/'),
    "va_health_apply": ('VA.gov — How to apply for VA health care benefits',
                        'https://www.va.gov/health-care/how-to-apply/'),
    "va_90": ('VA.gov — $90 VA pension rate in a Medicaid-covered nursing facility',
              'https://www.va.gov/resources/90-va-pension-rate-if-youre-in-a-medicaid-covered-nursing-facility/'),
    "idoa_caregiver": ('Illinois Department on Aging — Family Caregiver Support Program',
                       'https://ilaging.illinois.gov/programs/caregiver/program.html'),
    "idoa_crc": ('Illinois Department on Aging — Family and Caregiver Resource Centers',
                'https://ilaging.illinois.gov/programs/caregiver/crc.html'),
    "idoa_caregiver_links": ('Illinois Department on Aging — Family and Caregiver Services',
                             'https://ilaging.illinois.gov/programs/caregiver/caregiver-links.html'),
    "idoa_ship": ('Illinois Department on Aging — Senior Health Insurance Program (SHIP)',
                 'https://ilaging.illinois.gov/ship.html'),
    "idoa_ship_about": ('Illinois Department on Aging — About SHIP',
                        'https://ilaging.illinois.gov/ship/aboutship.html'),
    "mtools": ('Medicare.gov — Helpful tools',
              'https://www.medicare.gov/basics/get-started-with-medicare/using-medicare/helpful-tools'),
    "idoa_resident_rights_brochure": ('Illinois Department on Aging — "Residents’ Rights '
                                      'for People in Long-Term Care Facilities" (brochure, printed 9/25)',
                                      'https://ilaging.illinois.gov/content/dam/soi/en/web/aging/resources/'
                                      'newsandpublications/publications/documents/ltc-resrights.pdf'),
    "hfs_ltc_brochure": ('Illinois HFS — Long Term Care Services brochure (HFS 3191)',
                         'https://hfs.illinois.gov/info/brochures-and-forms/brochures/hfs3191.html'),
    "hfs_preadmission_notice": ('Illinois HFS Provider Notice, 4 April 2017 — '
                                'Pre-admission screening (PASRR and Determination of Need)',
                                'https://hfs.illinois.gov/medicalproviders/notices/notice.prn170404a.html'),
    "idoa_hco": ('Illinois Department on Aging — The Home Care Ombudsman Program',
                'https://ilaging.illinois.gov/programs/ltcombudsman/the-home-care-ombudsman-program.html'),
    "idph_adv_directives": ('Illinois Department of Public Health — Advance Directives',
                            'https://dph.illinois.gov/topics-services/health-care-regulation/nursing-homes/advance-directives.html'),
    "ilaging_adv_directives": ('Illinois Department on Aging — Advance Directives',
                               'https://ilaging.illinois.gov/aboutus/legal-adv-directives.html'),
    "ilaging_legal_assistance": ('Illinois Department on Aging — Legal Assistance',
                                 'https://ilaging.illinois.gov/programs/legalassistance.html'),
    "hfs_qmb": ('Illinois HFS — Qualified Medicare Beneficiary (QMB) Program brochure (HFS 3352)',
               'https://hfs.illinois.gov/info/brochures-and-forms/brochures/hfs3352.html'),
    "ilaging_msp_chart": ('Illinois Department on Aging — 2026 Medicare Savings Programs chart (QMB, SLMB, QI-1)',
                         'https://ilaging.illinois.gov/content/dam/soi/en/web/aging/ship/documents/medicare-savings-program-chart.pdf'),
    "mmsp": ('Medicare.gov — Medicare Savings Programs',
             'https://www.medicare.gov/medicare-savings-programs'),
    "hfs_pace": ('Illinois HFS — Program of All-Inclusive Care for the Elderly (PACE)',
                'https://hfs.illinois.gov/medicalproviders/pace.html'),
    "hfs_pace_orgs": ('Illinois HFS — Designated PACE Organizations',
                'https://hfs.illinois.gov/medicalproviders/pace/designatedpaceorganizations.html'),
    "hfs_pace_zip": ('Illinois HFS — PACE zip code search',
                'https://hfs.illinois.gov/medicalproviders/pace/zipsearch.html'),
    "mpace": ('Medicare.gov — PACE (Program of All-Inclusive Care for the Elderly)',
             'https://www.medicare.gov/health-drug-plans/health-plans/your-coverage-options/other-medicare-health-plans/PACE'),
    "mhha": ('Medicare.gov — Home health services',
             'https://www.medicare.gov/coverage/home-health-services'),
    "extra_help": ('Medicare.gov — Costs for prescription drug coverage (Extra Help)',
                   'https://www.medicare.gov/basics/costs/help/drug-costs'),
    "msp_extra_help_link": ('Medicare.gov — Medicare Savings Programs',
                            'https://www.medicare.gov/basics/costs/help/medicare-savings-programs'),
    "idoa_aaa": ('Illinois Department on Aging — Area Agencies on Aging',
                'https://ilaging.illinois.gov/forprofessionals/areaagenciesonaging.html'),
    "idoa_nutrition": ('Illinois Department on Aging — Senior Nutrition Program',
                       'https://ilaging.illinois.gov/programs/nutrition.html'),
    "idoa_aps_definitions": ('Illinois Department on Aging — APS Definitions',
                            'https://ilaging.illinois.gov/protectionadvocacy/aps-definitions.html'),
    "idoa_aps_program": ('Illinois Department on Aging — Adult Protective Services (APS)',
                        'https://ilaging.illinois.gov/programs/adult-protective-services-aps-.html'),
    "idoa_engage": ('Illinois Department on Aging — Engage2Change (what happens after a report)',
                    'https://ilaging.illinois.gov/engage.html'),
    "idoa_e2c_ombudsman": ('Illinois Department on Aging — Adult Protective Services and Ombudsman Program (#Engage2Change brochure, printed 1/21)',
                           'https://ilaging.illinois.gov/content/dam/soi/en/web/aging/resources/newsandpublications/publications/documents/engage2change-ombudsman.pdf'),
    "idoa_abuse_reporting": ('Illinois Department on Aging — Report Abuse, Neglect, Exploitation or Self-Neglect',
                             'https://ilaging.illinois.gov/protectionadvocacy/abuse-reporting.html'),
    "idoa_benefit_access": ('Illinois Department on Aging — Benefit Access Program',
                            'https://ilaging.illinois.gov/benefitsaccess.html'),
    "idoa_benefit_access_faq": ('Illinois Department on Aging — Benefit Access, Eligibility and Frequently Asked Questions',
                                'https://ilaging.illinois.gov/benefitsaccess/eligibility-20and-20frequently-asked-questions.html'),
    "idoa_benefit_access_ridefree": ('Illinois Department on Aging — Benefit Access, Ride Free Transit Benefit',
                                     'https://ilaging.illinois.gov/benefitsaccess/ride-free-transit-benefit.html'),
    "mdme_canes": ('Medicare.gov — Canes',
                  'https://www.medicare.gov/coverage/canes'),
    "mdme_commodes": ('Medicare.gov — Commode chairs',
                      'https://www.medicare.gov/coverage/commode-chairs'),
    "mdme_hospitalbeds": ('Medicare.gov — Hospital beds',
                         'https://www.medicare.gov/coverage/hospital-beds'),
    "mdme_walkers": ('Medicare.gov — Walkers',
                     'https://www.medicare.gov/coverage/walkers'),
    "mdme_pub11045": ('Medicare.gov — Medicare Coverage of Durable Medical Equipment & Other Devices (publication 11045)',
                      'https://www.medicare.gov/publications/11045-medicare-coverage-of-dme-and-other-devices.pdf'),
    "mdme_wheelchairs": ('Medicare.gov — Wheelchairs & scooters',
                        'https://www.medicare.gov/coverage/wheelchairs-scooters'),
    "idph_vet_homes": ("Illinois Department of Public Health — Veterans' Homes",
                       'https://dph.illinois.gov/topics-services/health-care-regulation/nursing-homes/veterans-homes.html'),
    "idva_homes": ('Illinois Department of Veterans’ Affairs — Illinois’ Veterans’ Homes',
        'https://veterans.illinois.gov/services-benefits/homes/homes.html'),
    "idva_homes_faq": ('Illinois Department of Veterans’ Affairs — Veterans Home FAQs',
        'https://veterans.illinois.gov/services-benefits/homes/homes-faq.html'),
    "idva_chicago_home": ('Illinois Department of Veterans’ Affairs — Veterans’ Home at Chicago',
        'https://veterans.illinois.gov/services-benefits/homes/chicago-veterans-home.html'),
    "va_clc": ('VA.gov — VA Community Living Centers',
              'https://www.va.gov/geriatrics/pages/VA_Community_Living_Centers.asp'),
    "va_ltc_new": ('VA.gov — Long-term care',
                   'https://www.va.gov/health-care/about-va-health-benefits/long-term-care/'),
    "va_ltc_overview": ('VA.gov — VA Long Term Care Services',
                        'https://www.va.gov/geriatrics/pages/VA_Long_Term_Care_Services.asp'),
    "va_respite": ('VA.gov — Respite Care',
                  'https://www.va.gov/geriatrics/pages/Respite_Care.asp'),
    "dph_hcwr": ('Illinois Department of Public Health — Health Care Worker Registry',
                'https://dph.illinois.gov/topics-services/health-care-regulation/health-care-worker-registry.html'),
    "dph_home_services": ('Illinois Department of Public Health — Home Services Agencies',
        'https://dph.illinois.gov/topics-services/health-care-regulation/health-care-facilities/home-services.html'),
    "dph_home_services_faq": ('Illinois Department of Public Health — Home Services Agency licensing FAQ',
                              'https://dph.illinois.gov/topics-services/health-care-regulation/health-care-facilities/home-services/faq.html'),
    "idoa_inhome": ('Illinois Department on Aging — In-Home Care for Seniors',
                    'https://ilaging.illinois.gov/programs/caregiver/in-home-care.html'),
    "va_csp_pgcss": ('VA Caregiver Support Program — Program of General Caregiver Support Services (PGCSS)',
        'https://www.caregiver.va.gov/care_caregivers.asp'),
    "va_pcafc": ('VA.gov — Program of Comprehensive Assistance for Family Caregivers',
                'https://www.va.gov/family-and-caregiver-benefits/health-and-disability/comprehensive-assistance-for-family-caregivers/'),
    "va_pcafc_stipend": ('VA Caregiver Support Program — PCAFC Monthly Stipend fact sheet (updated 5 November 2024)',
        'https://www.caregiver.va.gov/pdfs/FactSheets/Monthly-Caregiver-Stipend-Factsheet.pdf'),
    "va_pgcss_res": ('VA.gov — The Program of General Caregiver Support Services',
        'https://www.va.gov/resources/the-program-of-general-caregiver-support-services/'),
    # ESCG worker ACQ-425, 2 Dec 2026: VA's own locator and VA Lovell's
    # caregiver support page (the local step VA's PCAFC page sends families to).
    "va_caregiver_teams": ('VA.gov — Caregiver support teams',
        'https://www.va.gov/resources/caregiver-support-teams/'),
    "va_lovell_caregiver": ('VA Lovell health care — Caregiver support',
        'https://www.va.gov/lovell-federal-health-care-va/health-services/caregiver-support/'),
    "hfs_fide_enroll": ('Illinois HFS — How To Enroll in a FIDE SNP',
                        'https://hfs.illinois.gov/medicalproviders/cc/mmai/howtoenrollinafidesnp'),
    "hfs_fide_info": ('Illinois HFS — Fully Integrated Dual Eligible Special Needs Plans in Illinois',
                      'https://hfs.illinois.gov/medicalproviders/cc/mmai/fullyintegdesnpii.html'),
    "hfs_managedcare": ('Illinois HFS — Managed Care (for clients)',
                        'https://hfs.illinois.gov/medicalclients/managedcare.html'),
    "hfs_fed_changes_medicare": ('Illinois HFS — How will Federal changes impact Medicaid? (FAQ: Does this new law affect Medicare?)',
                                 'https://hfs.illinois.gov/info/fedresctr/faqshowwillfedchimpactmedicaid.html'),
    "hfs_mmai_end": ('Illinois HFS — Medicare Medicaid Alignment Initiative (MMAI) End Date',
                     'https://hfs.illinois.gov/medicalproviders/cc/mmai.html'),
    "hfs_slp_cook": ('Illinois HFS — Cook County Supportive Living Program sites',
                     'https://hfs.illinois.gov/medicalprograms/slf/cook.html'),
    "hfs_slp_resident": ('Illinois HFS — Supportive Living Program resident fact sheet',
                         'https://hfs.illinois.gov/medicalprograms/slf/residentfactsheet.html'),
    "idph_dementia_2025": ('Illinois Department of Public Health — Dementia Annual Report: Dementia Capability in Illinois 2025',
                           'https://dph.illinois.gov/content/dam/soi/en/web/idph/publications/idph/topics-and-services/diseases-and-conditions/alzheimers/dementia-capability-report-2025.pdf'),
    "idph_al_itr_form": ('Illinois Department of Public Health — Assisted Living and '
                         'Shared Housing Involuntary Termination of Residency, Appeal '
                         'and Facility Representative Disclosure forms',
                         'https://dph.illinois.gov/content/dam/soi/en/web/idph/files/'
                         'forms/itrformwithhearingrequestrevised20200221.pdf'),
    "idoa_ltc_rights_page": ('Illinois Department on Aging — Residents’ Rights in '
                             'Long-Term Care Facilities',
                             'https://ilaging.illinois.gov/programs/ltcombudsman/'
                             'residents-rights-in-long-term-care-facilities1.html'),
    "cms_qso2514_nh": ('CMS — QSO-25-14-NH, Revised Long-Term Care Surveyor Guidance '
                       '(Admission Agreements, §483.15(a)(3))',
                       'https://www.cms.gov/files/document/qso-25-14-nh.pdf'),
    "medicare_nh_guide": ('Medicare.gov — Your Guide to Living in a Nursing Home '
                          '(publication 12217)',
                          'https://www.medicare.gov/publications/'
                          '12217-your-guide-to-living-in-a-nursing-home'),
    "hfs_3191": ('Illinois HFS — HFS 3191, Long Term Services & Information for Couples (brochure)',
                 'https://hfs.illinois.gov/info/brochures-and-forms/brochures/hfs3191.html'),
    "hfs_fed_medicaid_faq": ('Illinois HFS — How will Federal changes impact Medicaid?',
                             'https://hfs.illinois.gov/info/fedresctr/faqshowwillfedchimpactmedicaid.html'),
    "hfs_abe_ltc_faq": ('Illinois HFS — Frequently Asked Questions About Medicaid Eligibility '
                        'for Long Term Supports and Services',
                        'https://hfs.illinois.gov/content/dam/soi/en/web/hfs/sitecollectiondocuments/'
                        'ltc_faq.pdf'),
    "hfs_pe_faq": ('Illinois HFS — Provisional Eligibility Process, Questions and Answers',
                   'https://hfs.illinois.gov/content/dam/soi/en/web/hfs/sitecollectiondocuments/'
                   'provisionaleligibilityfaq9122018.pdf'),
    "hfs_pe_notice_2023": ('Illinois HFS Provider Notice, 27 November 2023 — Long Term Care '
                           'facilities: Provisional Eligibility reimplemented',
                           'https://hfs.illinois.gov/medicalproviders/notices/notice.prn231127a.html'),
    "oag_ltc_2025": ('Illinois Auditor General — Performance Audit of Medicaid Eligibility '
                     'Determinations for Long-Term Care (July 2025)',
                     'https://www.auditor.illinois.gov/Audit-Reports/Performance-Special-Multi/'
                     'Performance-Audits/2025_Releases/25-Medicaid-LTC-Eligibility-Perf-Full.pdf'),
    "idoa_money_mgmt": ('Illinois Department on Aging — Money Management (Volunteer Money Management Program)',
                        'https://ilaging.illinois.gov/programs/money-mgmt.html'),
    "idoa_money_mgmt_sites": ('Illinois Department on Aging — Volunteer Money Management Program Site/Agency List (FY27, 22 October 2026)',
                              'https://ilaging.illinois.gov/content/dam/soi/en/web/aging/programs/documents/ivmmp-programsitelist.pdf'),
    "gac_fact_sheet": ('Illinois Guardianship and Advocacy Commission — Office of State Guardian, '
                       'Guardianship fact sheet',
                       'https://gac.illinois.gov/osg/guardianship-fact-sheet.html'),
    "gac_faq": ('Illinois Guardianship and Advocacy Commission — Frequently Asked Questions '
                'About Guardianship',
                'https://gac.illinois.gov/aboutus/guard-faq.html'),
    "medicare_discharge_checklist": ('Medicare.gov — Your discharge planning checklist '
                                     '(publication 11376)',
                                     'https://www.medicare.gov/publications/'
                                     '11376-your-discharge-planning-checklist.pdf'),
    "medicare_appeals_original": ('Medicare.gov — Appeals in Original Medicare',
                                  'https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/original-medicare'),
    "medicare_fast_appeals": ('Medicare.gov — Fast appeals',
                              'https://www.medicare.gov/providers-services/'
                              'claims-appeals-complaints/appeals/fast-appeals'),
    "va_caregiver_compare": ('VA.gov — Program of Comprehensive Assistance for Family Caregivers',
                'https://www.va.gov/family-and-caregiver-benefits/health-and-disability/'
                'comprehensive-assistance-for-family-caregivers/'),
    "va_hbpc": ('VA.gov — Home Based Primary Care',
               'https://www.va.gov/geriatrics/pages/Home_Based_Primary_Care.asp'),
    "va_hhha": ('VA.gov — Homemaker and Home Health Aide Care',
               'https://www.va.gov/geriatrics/pages/Homemaker_and_Home_Health_Aide_Care.asp'),
    "va_phcbs_notice": ('VA.gov — VHA Notice 2024-01, Purchased Home and Community-Based Services Programs',
                        'https://www.va.gov/vhapublications/ViewPublication.asp?pub_ID=11687'),
    "idoi_ltc": ('Illinois Department of Insurance — Long-Term Care Insurance',
                 'https://idoi.illinois.gov/consumers/consumerinsurance/lifeannuities/long-term-care.html'),
    "idoi_complaints": ('Illinois Department of Insurance — Understanding the Consumer Complaint Process',
                        'https://idoi.illinois.gov/consumers/understanding-complaint-process.html'),
    "ship_ltc_shoppers_guide": ('NAIC, A Shopper\u2019s Guide to Long-Term Care Insurance (revised 2019), '
                                'posted by the Illinois Department on Aging (SHIP)',
                                'https://ilaging.illinois.gov/content/dam/soi/en/web/aging/ship/documents/'
                                'shoppers-guide-ltc-insur.pdf'),
    "ship_ltc": ('Illinois Department on Aging — SHIP, Long-Term Care Insurance',
                 'https://ilaging.illinois.gov/ship/long-term-care-insurance.html'),
    "hfs_slp_complaint": ('Illinois HFS — Supportive Living Program (SLP) Complaint Process',
                          'https://hfs.illinois.gov/medicalprograms/slf/complaintprocess.html'),
    "hfs_slp": ('Illinois HFS — Supportive Living Program',
                'https://hfs.illinois.gov/medicalprograms/slf.html'),
    "idph_alz_plan": ('Illinois Department of Public Health \u2014 State of Illinois Alzheimer\u2019s Disease Plan 2026\u20132029',
                      'https://dph.illinois.gov/content/dam/soi/en/web/idph/publications/idph/topics-and-services/diseases-and-conditions/alzheimers/alzheimers-state-plan-20262029.pdf'),
    "medicare_awv": ('Medicare.gov — Yearly "Wellness" visits',
                     'https://www.medicare.gov/coverage/yearly-wellness-visits'),
    "medicare_cog": ('Medicare.gov — Cognitive assessment & care plan services',
                     'https://www.medicare.gov/coverage/cognitive-assessment-care-plan-services'),
    "idoa_helpline": ('Illinois Department on Aging — Senior HelpLine',
                      'https://ilaging.illinois.gov/resources/helpline-main.html'),
    "idoa_aaa_list": ('Illinois Department on Aging — Area Agencies on Aging list',
                      'https://ilaging.illinois.gov/forprofessionals/aaa-list.html'),
    "mjoin": ('Medicare.gov — Joining a plan (enrollment periods)',
              'https://www.medicare.gov/basics/get-started-with-medicare/get-more-coverage/joining-a-plan'),
    "msep": ('Medicare.gov — Special Enrollment Periods',
             'https://www.medicare.gov/basics/get-started-with-medicare/get-more-coverage/joining-a-plan/special-enrollment-periods'),
    "medicare_ltc_cov": ('Medicare.gov — Long-term care',
                         'https://www.medicare.gov/coverage/long-term-care'),
    "mpartb": ('Medicare.gov — What Part B covers',
               'https://www.medicare.gov/what-medicare-covers/what-part-b-covers'),
    "mparta": ('Medicare.gov — What Part A covers',
               'https://www.medicare.gov/what-medicare-covers/what-part-a-covers'),
    "mpartd": ("Medicare.gov — What's Medicare drug coverage (Part D)?",
               'https://www.medicare.gov/drug-coverage-part-d'),
    "cms_bp7_hh": ('CMS — Medicare Benefit Policy Manual, Chapter 7, Home Health Services (section 30.1.2, Patient\'s Place of Residence)',
                   'https://www.cms.gov/regulations-and-guidance/guidance/manuals/downloads/bp102c07.pdf'),
    "mcompare_ma": ('Medicare.gov — Compare Original Medicare & Medicare Advantage',
                    'https://www.medicare.gov/basics/get-started-with-medicare/get-more-coverage/your-coverage-options/compare-original-medicare-medicare-advantage'),
    "medicare_compare_om_ma": ('Medicare.gov — Compare Original Medicare & Medicare Advantage',
                               'https://www.medicare.gov/basics/get-started-with-medicare/get-more-coverage/your-coverage-options/compare-original-medicare-medicare-advantage'),
    "medicare_sep": ('Medicare.gov — Special Enrollment Periods',
                     'https://www.medicare.gov/basics/get-started-with-medicare/get-more-coverage/joining-a-plan/special-enrollment-periods'),
    "medigap_how": ('Medicare.gov — How does Medigap work?',
                    'https://www.medicare.gov/health-drug-plans/medigap/basics/how-medigap-works'),
    "medigap_switch": ('Medicare.gov — Can I switch or drop my Medigap policy?',
                       'https://www.medicare.gov/health-drug-plans/medigap/ready-to-buy/change-policies/switch-drop'),
    "medigap_guide_02110": ('Medicare.gov — Choosing a Medigap Policy (publication 02110)',
                            'https://www.medicare.gov/publications/02110-medigap-guide-health-insurance.pdf'),
    "medicare_address": ('Medicare.gov — How do I change my address with Medicare?',
                         'https://www.medicare.gov/basics/change-address'),
    "hfs_medicaid_intro": ('Illinois HFS — Introduction to Medicaid',
                           'https://hfs.illinois.gov/medicalclients/medicaidguide/introtomedicaid.html'),
    "cms_guide": ('CMS — Guiding an Improved Dementia Experience (GUIDE) Model',
                  'https://www.cms.gov/priorities/innovation/innovation-models/guide'),
    "cms_guide_faq": ('CMS — GUIDE Model Frequently Asked Questions',
                      'https://www.cms.gov/priorities/innovation/guide/faqs'),
    "cms_guide_patient_fs": ('CMS — GUIDE Model: information for patients and caregivers (PDF)',
                             'https://www.cms.gov/priorities/innovation/files/guide-model-patient-caregiver-fs.pdf'),
    "cms_guide_overview_fs": ('CMS — GUIDE Model overview fact sheet (PDF)',
                              'https://www.cms.gov/files/document/guide-model-overview-fs.pdf'),
    "cms_guide_payment": ('CMS — GUIDE Model payment methodology paper (PDF)',
                          'https://www.cms.gov/priorities/innovation/files/guide-payment-methodology-paper.pdf'),
    "cms_guide_list": ('CMS — GUIDE Model participant list (spreadsheet)',
                       'https://www.cms.gov/priorities/innovation/files/guide-participant-list.xlsx'),
    "idoa_poa_property": ('Illinois Department on Aging — Statutory Short Form Power of Attorney for Property (PDF)',
                          'https://ilaging.illinois.gov/content/dam/soi/en/web/aging/programs/documents/poa-property.pdf'),
    "gac_poa_property_law": ('Illinois Guardianship and Advocacy Commission — Statutory short form power of attorney for property, 755 ILCS 45/3-3 (PDF)',
                             'https://gac.illinois.gov/content/dam/soi/en/web/gac/forms/documents/poaproperty2015.pdf'),
    "ilgov_poa_property": ('State of Illinois — Short Form Power of Attorney-Property',
                           'https://www.illinois.gov/services/service.poa-property.html'),
    "gac_poa_property_2011": ('Illinois Guardianship and Advocacy Commission — Statutory Short Form Power of Attorney for Property, 2011 version linked from the State services page (PDF)',
                              'https://www.illinois.gov/content/dam/soi/en/web/gac/forms/documents/poa-property-july2011.pdf'),
    "idoa_aps_poa": ('Illinois Department on Aging — Adult Protective Services training: Powers of Attorney (PDF)',
                     'https://ilaging.illinois.gov/content/dam/soi/en/web/aging/protectionadvocacy/aps-toolkit/powers-of-attorney-presentation-slides.pdf'),
    # Nursing homes and short-term rehab in Evanston, 2026-11-29.
    "medicare_snf_hub": ('Medicare.gov — Skilled Nursing Facilities',
                         'https://www.medicare.gov/providers-services/original-medicare/skilled-nursing'),
    "idph_nh_selection": ('Illinois Department of Public Health — How to Select a Nursing Home',
                          'https://dph.illinois.gov/topics-services/health-care-regulation/nursing-homes/selection.html'),
    "evanston_ombudsman": ('City of Evanston — Long-Term Care Ombudsman',
                           'https://www.cityofevanston.org/departments/health_human_services/ombudsman_unit/index.php'),
    "idoa_ombudsman_regions": ('Illinois Department on Aging — Regional Long-Term Care Ombudsman Program contact list',
                               'https://ilaging.illinois.gov/programs/ltcombudsman/ltcop-regional-ombudsman-public-contact-list.html'),
    # Who to call in Evanston, 2026-11-29.
    "evanston_senior_services": ('City of Evanston — Senior Services',
                                 'https://www.cityofevanston.org/departments/prcs/facilities/levy_senior_center/senior_services/index.php'),
    "evanston_senior_resources": ('City of Evanston — Levy Senior Center, Senior Resources',
                                  'https://www.cityofevanston.org/departments/prcs/facilities/levy_senior_center/senior_resources.php'),
    "levy_center": ('City of Evanston — Levy Senior Center',
                    'https://www.cityofevanston.org/departments/prcs/facilities/levy_senior_center/index.php'),
    "evanston_dementia": ('City of Evanston — Dementia Friendly Evanston Resources',
                          'https://cityofevanston.org/departments/prcs/facilities/levy_senior_center/senior_services/dementia_friendly_evanston_resources.php'),
    # Respite care in Evanston, 2026-11-29.
    "idoa_crc2": ('Illinois Department on Aging — Family and Caregiver Resource Centers (Regions 7 to 13, including suburban Cook)',
                  'https://ilaging.illinois.gov/programs/caregiver/crc2.html'),
    "mambulance": ('Medicare.gov — Ambulance services',
                   'https://www.medicare.gov/coverage/ambulance-services'),
    "mpt": ('Medicare.gov — Physical therapy services',
            'https://www.medicare.gov/coverage/physical-therapy-services'),
    "mirf": ('Medicare.gov — Inpatient rehabilitation care',
             'https://www.medicare.gov/coverage/inpatient-rehabilitation-care'),
    "cms_awv_hcp": ('CMS — Annual Wellness Visit (guidance for health care providers)',
                    'https://www.cms.gov/medicare/coverage/preventive-services/medicare-wellness-visits/annual-wellness-visit'),
    "mappeal_status_change": ('Medicare.gov — Appeal a hospital status change (inpatient to observation)',
                             'https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/original-medicare/appeal-part-a-hospital-status-change'),
    "mappeal_status_past": ('Medicare.gov — Appeal a denial of Part A coverage after a past hospital status change',
                           'https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/original-medicare/denial-part-a-hospital-status'),
    "idoa_falls_2022": ('Illinois Department on Aging — press release, 19 September 2022: Illinois Department on Aging Marks Falls Prevention Awareness Week',
                        'https://ilaging.illinois.gov/press-release.25442.html'),
    "idoa_ehrs_2023": ('Illinois Department on Aging — press release, 18 September 2023: Department on Aging Announces Enhancements to Emergency Home Response Service',
                       'https://ilaging.illinois.gov/press-release.27028.html'),
    "cms_appendix_pp_232": ('CMS — State Operations Manual, Appendix PP: Guidance to Surveyors '
                            'for Long Term Care Facilities (Rev. 232, issued 07-23-25)',
                            'https://www.cms.gov/Regulations-and-Guidance/Guidance/Manuals/downloads/som107ap_pp_guidelines_ltcf.pdf'),
    "hfs_bedreserve_2012": ('Illinois HFS Provider Notice, 30 August 2012 — Bed Reserve Coverage '
                            'Changes Resulting from the SMART Act',
                            'https://hfs.illinois.gov/medicalproviders/notices/notice.prn120830b.html'),
    "idoa_alz_dementia": ('Illinois Department on Aging \u2014 Alzheimer\u2019s and Dementia',
                          'https://ilaging.illinois.gov/programs/alzheimersanddementia.html'),
    "idph_alz_programs": ('Illinois Department of Public Health \u2014 Alzheimer\u2019s Disease Programs and Services',
                          'https://dph.illinois.gov/topics-services/diseases-and-conditions/alzheimers/programs-services.html'),
    "idoi_viatical_adb": ('Illinois Department of Insurance \u2014 Viatical Settlements, Accelerated Death Benefits',
                          'https://idoi.illinois.gov/consumers/consumerinsurance/lifeannuities/viatical-settlements-accelerated-death-benefits.html'),
    "hfs_aabd_medical": ('Illinois HFS \u2014 Healthcare and Family Services Medical Benefits (AABD medical)',
                         'https://hfs.illinois.gov/medicalclients/health/benefitshfs.html'),
    "abe_help_life_ins": ('Illinois Application for Benefits Eligibility (ABE) \u2014 Help: Life Insurance',
                          'https://abe.illinois.gov/access/jsp/access/screener/EN-ACHelp.html'),
    # Fast-appeal guide, observation section, 2026-11-29.
    "medicare_obs_status_appeal": ('Medicare.gov — Appeal when a hospital changes your status from "inpatient" to "outpatient getting observation services"',
                                   'https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/original-medicare/appeal-part-a-hospital-status-change'),
    "medicare_obs_retro_appeal": ('Medicare.gov — Appealing a change in status during a hospital stay',
                                  'https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/original-medicare/denial-part-a-hospital-status'),
    "cms_bp_irf": ('CMS — Medicare Benefit Policy Manual, Chapter 1, section 110 '
                   '(Inpatient Rehabilitation Facility services)',
                   'https://www.cms.gov/Regulations-and-Guidance/Guidance/Manuals/downloads/bp102c01.pdf'),
    "cms_adultday_keymsg": ('CMS — Key Messages and Tips for Beneficiaries: Adult Day Care '
                           '(Medicaid Integrity Education, November 2015)',
                           'https://www.cms.gov/medicare-medicaid-coordination/fraud-prevention/'
                           'medicaid-integrity-education/downloads/'
                           'key-messages-adult-daycare-ben-%5Bapril-2016%5D.pdf'),
    "idoa_adult_day": ('Illinois Department on Aging — Adult Day Service',
                       'https://ilaging.illinois.gov/programs/adult-day.html'),
    "idoa_cacfp_2526": ('Illinois Department on Aging — Child and Adult Care Food Program, '
                        '2025–2026 Public Media Release for Pricing and Non-Pricing Programs',
                        'https://ilaging.illinois.gov/content/dam/soi/en/web/aging/forprofessionals/'
                        'documents/cacfp-2025-2026-public-media-release-for-sa-non-pricing-programs.pdf'),
    "va_adhc": ('VA.gov — Adult Day Health Care',
               'https://www.va.gov/geriatrics/pages/Adult_Day_Health_Care.asp'),
    "irs_p502": ('IRS \u2014 Publication 502 (2025), Medical and Dental Expenses',
                 'https://www.irs.gov/publications/p502'),
    "irs_tc502": ('IRS \u2014 Topic no. 502, Medical and dental expenses',
                  'https://www.irs.gov/taxtopics/tc502'),
    "irs_p501": ('IRS \u2014 Publication 501 (2025), Dependents, Standard Deduction, and Filing Information',
                 'https://www.irs.gov/publications/p501'),
    "idoa_state_federal_book": ('Illinois Department on Aging — State & Federal Programs for '
                                'Older Adults (booklet, Rev. 07/26)',
                                'https://ilaging.illinois.gov/content/dam/soi/en/web/aging/resources/'
                                'newsandpublications/publications/documents/state-federal_book.pdf'),
    # Life Plan contracts guide, 1 Dec 2026 (ESCG worker ACQ-243, rebuilt from
    # PR #10). Read from ILGA's public file repository (ftp.ilga.gov), which
    # ILGA names for automated access and which carries the current text:
    # Section 5.1 shows "(Source: P.A. 103-812, eff. 1-1-25.)" and Section
    # 396.50 shows "(Source: Amended at 50 Ill. Reg. 13936, effective
    # September 3, 2026)".
    "lcfa_2": ('Illinois General Assembly \u2014 Life Care Facilities Act, 210 ILCS 40/2 (definitions)',
               'https://ftp.ilga.gov/ILCS/Ch%200210/Act%200040/021000400K2.html'),
    "lcfa_5": ('Illinois General Assembly \u2014 Life Care Facilities Act, 210 ILCS 40/5 (financial disclosure and 14-day rescission)',
               'https://ftp.ilga.gov/ILCS/Ch%200210/Act%200040/021000400K5.html'),
    "lcfa_5_1": ('Illinois General Assembly \u2014 Life Care Facilities Act, 210 ILCS 40/5.1 (entry fee refund pre-sale disclosure)',
                 'https://ftp.ilga.gov/ILCS/Ch%200210/Act%200040/021000400K5.1.html'),
    "lcfa_5_2": ('Illinois General Assembly \u2014 Life Care Facilities Act, 210 ILCS 40/5.2 (living unit reappropriation)',
                 'https://ftp.ilga.gov/ILCS/Ch%200210/Act%200040/021000400K5.2.html'),
    "lcfa_6": ('Illinois General Assembly \u2014 Life Care Facilities Act, 210 ILCS 40/6 (permits)',
               'https://ftp.ilga.gov/ILCS/Ch%200210/Act%200040/021000400K6.html'),
    "lcfa_7": ('Illinois General Assembly \u2014 Life Care Facilities Act, 210 ILCS 40/7 (escrow and letter of credit)',
               'https://ftp.ilga.gov/ILCS/Ch%200210/Act%200040/021000400K7.html'),
    "lcfa_9": ('Illinois General Assembly \u2014 Life Care Facilities Act, 210 ILCS 40/9 (action through the Attorney General)',
               'https://ftp.ilga.gov/ILCS/Ch%200210/Act%200040/021000400K9.html'),
    "lcfa_12": ('Illinois General Assembly \u2014 Life Care Facilities Act, 210 ILCS 40/12 (penalty)',
                'https://ftp.ilga.gov/ILCS/Ch%200210/Act%200040/021000400K12.html'),
    "iac_lc_396_50": ('Illinois Administrative Code \u2014 77 Ill. Adm. Code 396.50, Provider Responsibilities (amended effective 3 September 2026)',
                      'https://ftp.ilga.gov/JCAR/AdminCode/077/077003960A00500R.html'),
    "idph_lifecare": ('Illinois Department of Public Health \u2014 Life Care Facilities Program',
                      'https://dph.illinois.gov/topics-services/health-care-regulation/life-care-facilities-program.html'),
    # Assisted living rate-increase guide, 1 Dec 2026 (ESCG worker ACQ-118).
    # Current texts read on ILGA's public file repository (ftp.ilga.gov):
    # 9/15 "(Source: P.A. 104-191, eff. 1-1-26; 104-589, eff. 7-24-26;
    # 104-641, eff. 7-24-26.)", 9/90 "(Source: P.A. 104-191, eff. 1-1-26.)".
    "ilcs_al_15_cur": ('Assisted Living and Shared Housing Act, 210 ILCS 9/15 \u2014 assessment and service plan (current text, ILGA file repository)',
                       'https://ftp.ilga.gov/ILCS/Ch%200210/Act%200009/021000090K15.html'),
    "ilcs_al_90_cur": ('Assisted Living and Shared Housing Act, 210 ILCS 9/90 \u2014 contents of the service delivery contract (current text, ILGA file repository)',
                       'https://ftp.ilga.gov/ILCS/Ch%200210/Act%200009/021000090K90.html'),
    "ilcs_al_10_cur": ('Assisted Living and Shared Housing Act, 210 ILCS 9/10 \u2014 definitions (current text, ILGA file repository)',
                       'https://ftp.ilga.gov/ILCS/Ch%200210/Act%200009/021000090K10.html'),
    "iac_al_4000": ('Illinois Administrative Code, 77 Ill. Adm. Code 295.4000 \u2014 physician\u2019s assessment',
                    'https://ftp.ilga.gov/JCAR/AdminCode/077/077002950D40000R.html'),
    "iac_al_2030": ('Illinois Administrative Code, 77 Ill. Adm. Code 295.2030 \u2014 establishment contracts',
                    'https://ftp.ilga.gov/JCAR/AdminCode/077/077002950B20300R.html'),
    # Move-out guide, 1 Dec 2026 (ESCG worker ACQ-350): the Act's own text on
    # involuntary termination, read on ftp.ilga.gov. Sections 80 and 95 show
    # "(Source: P.A. 104-191, eff. 1-1-26.)"; the Public Act marks what it
    # inserted (80(g) to (k), the no-service-cut words of 80(d), 95(14)'s
    # withdrawn-notice clause and 95(16)).
    "ilcs_al_75_cur": ('Assisted Living and Shared Housing Act, 210 ILCS 9/75 \u2014 residency requirements (current text, ILGA file repository)',
                       'https://ftp.ilga.gov/ILCS/Ch%200210/Act%200009/021000090K75.html'),
    "ilcs_al_80_cur": ('Assisted Living and Shared Housing Act, 210 ILCS 9/80 \u2014 involuntary termination of residency (current text, ILGA file repository)',
                       'https://ftp.ilga.gov/ILCS/Ch%200210/Act%200009/021000090K80.html'),
    "ilcs_al_95_cur": ('Assisted Living and Shared Housing Act, 210 ILCS 9/95 \u2014 resident rights (current text, ILGA file repository)',
                       'https://ftp.ilga.gov/ILCS/Ch%200210/Act%200009/021000090K95.html'),
    "pa_104_0191": ('Public Act 104-0191 (House Bill 1597), effective 1 January 2026 \u2014 amends 210 ILCS 9/80 and 9/95',
                    'https://ftp.ilga.gov/Public%20Acts/104/104-0191.htm'),
    # Parent's driving guide, 3 Dec 2026 (ESCG worker ACQ-469): current texts
    # read on ftp.ilga.gov. 6-911 shows "(Source: P.A. 104-169, eff. 7-1-26.)";
    # 1030.15 and 1030.16 show "Amended at 50 Ill. Reg. 9349, effective July
    # 1, 2026"; the Public Act marks family members and the renewal ages as
    # inserted text.
    "pa_104_0169": ('Public Act 104-0169 (House Bill 1226), effective 1 July 2026 \u2014 amends 625 ILCS 5/6-109, 6-207 and 6-911',
                    'https://ftp.ilga.gov/Public%20Acts/104/104-0169.htm'),
    "ilcs_ivc_6_911": ('Illinois Vehicle Code, 625 ILCS 5/6-911 \u2014 information submitted by medical practitioners, police, courts or immediate family members (current text, ILGA file repository)',
                       'https://ftp.ilga.gov/ILCS/Ch%200625/Act%200005/062500050K6-911.html'),
    "ilcs_ivc_6_109": ('Illinois Vehicle Code, 625 ILCS 5/6-109 \u2014 examination of applicants (current text, ILGA file repository)',
                       'https://ftp.ilga.gov/ILCS/Ch%200625/Act%200005/062500050K6-109.html'),
    "ilcs_ivc_6_115": ('Illinois Vehicle Code, 625 ILCS 5/6-115 \u2014 expiration of driver\u2019s license (current text, ILGA file repository)',
                       'https://ftp.ilga.gov/ILCS/Ch%200625/Act%200005/062500050K6-115.html'),
    "ilcs_ivc_6_116_5": ('Illinois Vehicle Code, 625 ILCS 5/6-116.5 \u2014 driver\u2019s duty to report medical condition (current text, ILGA file repository)',
                         'https://ftp.ilga.gov/ILCS/Ch%200625/Act%200005/062500050K6-116.5.html'),
    "iac_sos_1030_15": ('Illinois Administrative Code, 92 Ill. Adm. Code 1030.15 \u2014 cite for re-testing',
                        'https://ftp.ilga.gov/JCAR/AdminCode/092/092010300000150R.html'),
    "iac_sos_1030_16": ('Illinois Administrative Code, 92 Ill. Adm. Code 1030.16 \u2014 physical and mental evaluation',
                        'https://ftp.ilga.gov/JCAR/AdminCode/092/092010300000160R.html'),
}


def srcs(*keys):
    return [SRC[k] for k in keys]


# One published Evanston price example for the cost guide, approved by the
# owner on 2026-11-12: neutral, sourced, no ranking, and no Westminster
# Place price. Read from Trulee Evanston's own pages on 12 November 2026:
# assisted living one-bedroom "Prices starting at $9,475" (floor plans) and
# the Your Choice care program at "$1,850* per month", footnoted "*does not
# include monthly rental rate". Advertised rates change: the same care page
# read $1,700 earlier that day. Re-read both pages before changing a figure;
# the total is computed, never typed. Owner refinement the same day: say the
# rent-plus-care package is not directly comparable with the survey median,
# because the two are priced differently, rather than setting them side by
# side as if they were.
TRULEE = {"rent_1br": 9475, "care": 1850, "read": "12 November 2026"}
TRULEE_EXAMPLE = (
    "<p><strong>One Evanston example.</strong> On " + TRULEE["read"] + ", "
    "Trulee Evanston&rsquo;s website listed assisted living rent for a "
    "one-bedroom apartment starting at ${:,} a month, and its ".format(TRULEE["rent_1br"]) +
    "&ldquo;all-inclusive&rdquo; care program at ${:,} a month, which ".format(TRULEE["care"]) +
    "it says does not include rent. That is a combined starting figure of "
    "${:,} a month. It is not directly comparable with the ".format(TRULEE["rent_1br"] + TRULEE["care"]) +
    F["al_median"] + " statewide median, because the two are priced "
    "differently: the survey used a midpoint wherever a community quoted a "
    "range of care prices, while this is one community&rsquo;s advertised "
    "starting rent plus its care program. It is not an Evanston average "
    "either. Advertised rates can change at any time, so ask each community "
    "for a current written quote.</p>")


# The free tour checklist (owner-approved PDF, 2026-11-11): one quiet,
# tappable download link, never a button class, so the gold assessment
# button stays each page's only primary action. Shared by the homepage's
# tour section (index.html, same markup), the three guides whose
# advice the checklist is built from, the complaint guide (a family
# reporting a facility may be about to compare others), the Medicare guide
# and the estate-recovery guide (families weighing how long-term care gets
# paid for, often while choosing where). No email, no sign-up, no script.
TOUR_CHECKLIST = (
    '<p class="dl-cta"><a class="dl-link" '
    'href="/downloads/senior-living-tour-checklist.pdf" '
    'download="Senior-Living-Tour-Checklist.pdf">'
    '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" '
    'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
    'stroke-linejoin="round"><path d="M12 4v11"/><path d="m7 10 5 5 5-5"/>'
    '<path d="M5 20h14"/></svg>Download Free Tour Checklist</a>'
    '<span class="dl-cta__note">A one-page PDF to print and take on every '
    'tour. No email or sign-up.</span></p>')

# The one-page printable of the who-to-call guide (project PJ08, 30 Nov
# 2026): the same quiet download link as the tour checklist, for a family
# or an office that wants the numbers on paper. Built by
# tools/who_to_call_sheet.mjs; tools/test_who_to_call_pdf.py checks that
# every number on it is one this guide prints. No email, no sign-up.
WHO_TO_CALL_SHEET = (
    '<p class="dl-cta"><a class="dl-link" '
    'href="/downloads/evanston-who-to-call.pdf" '
    'download="Evanston-Who-to-Call.pdf">'
    '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" '
    'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
    'stroke-linejoin="round"><path d="M12 4v11"/><path d="m7 10 5 5 5-5"/>'
    '<path d="M5 20h14"/></svg>Print these numbers on one page</a>'
    '<span class="dl-cta__note">A one-page PDF of the offices and numbers '
    'above, with their sources. No email or sign-up.</span></p>')

# For a reader already planning visits, one quiet sentence under the
# checklist on the cost, inspection-record, complaint, Medicare and estate-recovery guides: the homepage's own
# "Ask about a tour" shortcut, with the affiliation stated in the sentence.
# A plain link, never a button; same form, same consent, nothing new counted.
# (The independent-living guide has its own tour block and does not use it.)
TOUR_ASK = ('<p class="narrow-p tour-ask">Visiting Westminster Place in Evanston, '
            'where I work? <a href="/?tour=form#plan-visit">Ask about a tour '
            'here</a>.</p>')


# The care cost calculator (ESCG worker, project PJ09, 2026-11-30;
# specification research/care-cost-calculator.md on drafts). Every figure is
# read from F; the static list below works without JavaScript, and calc.js
# reveals the controls (they ship hidden, like the library toolbar). Nothing
# entered is stored, sent or counted.
def _n(fig):
    return int(fig.lstrip("$").replace(",", ""))


def _money(v):
    return "${:,}".format(int(round(v)))


CALC_SRC_LINE = ("CareScout 2025 Cost of Care Survey, rates collected July to "
                 "November 2025. Not an Evanston figure; ask each provider for "
                 "a written quote.")

# (value, label, annual figure, basis shown with the result)
CALC_KINDS = [
    ("al", "Assisted living", F["al_annual"],
     "Illinois statewide median of private pay rates for assisted living (" +
     F["al_median"] + " a month, private one-bedroom). "),
    ("nhs", "Nursing home, semi-private room", F["nh_semi_annual"],
     "Illinois statewide median for a semi-private nursing home room (" +
     F["nh_semi"] + " a month; the survey&rsquo;s yearly figure is the daily "
     "rate times 365). "),
    ("nhp", "Nursing home, private room", F["nh_private_annual"],
     "Illinois statewide median for a private nursing home room (" +
     F["nh_private"] + " a month; the survey&rsquo;s yearly figure is the daily "
     "rate times 365). "),
    ("home", "A caregiver at home (non-medical)", F["inhome_annual"],
     "Illinois statewide median for a non-medical caregiver at home (" +
     F["inhome_hourly"] + " an hour; the survey&rsquo;s yearly figure is "
     "based on 44 hours a week for 52 weeks). "),
    ("day", "Adult day health care", F["adult_day_annual"],
     "Illinois statewide median for adult day health care, private pay or "
     "community subsidy rates, not government-subsidized rates (" +
     F["adult_day_daily"] + " a day; the survey&rsquo;s yearly figure is "
     "based on 5 days a week for 52 weeks). "),
]

CALC_FIGURES = (
    "<ul class=\"res__list\">" + "".join(
        "<li><strong>%s:</strong> %s a year; over three years with no "
        "increase, %s.</li>" % (label, fig, _money(_n(fig) * 3))
        for _v, label, fig, _b in CALC_KINDS) + "</ul>")

CALC_WIDGET = (
    '<div id="costCalc" hidden>'
    '<label class="plan__field plan__field--full"><span class="plan__label">'
    'Kind of care</span><select id="calcKind">' + "".join(
        '<option value="%s" data-annual="%d" data-basis="%s">%s</option>'
        % (v, _n(fig), (basis + CALC_SRC_LINE).replace("&rsquo;", "’"), label)
        for v, label, fig, basis in CALC_KINDS) + '</select></label>'
    '<label class="plan__field plan__field--full"><span class="plan__label">'
    'Number of years (1 to 10)</span><input id="calcYears" type="number" '
    'inputmode="numeric" min="1" max="10" step="1" value="3"></label>'
    '<div id="calcHoursWrap" hidden><label class="plan__field plan__field--full">'
    '<span class="plan__label">Hours of help a week</span><input id="calcHours" '
    'type="number" inputmode="numeric" min="1" max="168" step="1" value="44">'
    '</label></div>'
    '<div id="calcDaysWrap" hidden><label class="plan__field plan__field--full">'
    '<span class="plan__label">Days a week</span><input id="calcDays" '
    'type="number" inputmode="numeric" min="1" max="7" step="1" value="5">'
    '</label></div>'
    '<label class="plan__field plan__field--full"><span class="plan__label">'
    'Your own yearly increase, in percent (your assumption)</span>'
    '<input id="calcRise" type="number" inputmode="decimal" min="0" max="15" '
    'step="0.5" value="0"></label>'
    '<p class="narrow-p" id="calcOut" aria-live="polite"></p>'
    '</div>')


# --------------------------------------------------------------------------
# THE GUIDES
# --------------------------------------------------------------------------
GUIDES = [
    {
        "slug": "assisted-living-cost-illinois",
        # Accuracy audit 2026-11-27 (ops/reviews/live/assisted-living-cost-illinois.md
        # C1): the Trulee Evanston prices were read on 12 Nov 2026, not on the
        # review date, as the page's own example paragraph and source lines say.
        "figures_except": "Trulee Evanston’s advertised prices, read on 12 November 2026",
        "after_section": {"The four costs that surprise families": TOUR_CHECKLIST + TOUR_ASK},
        "bridge": ("A price only means something once you know which kind of care "
               "you are pricing. The same parent can be quoted wildly different "
               "monthly figures depending on the level of care a community "
               "assesses them into."),
        "title": "What Assisted Living Actually Costs in Evanston and Illinois",
        "h1": "What assisted living actually costs in Evanston and Illinois",
        "desc": ("Illinois assisted living runs a median of " + F["al_median"] +
                 " a month. Here is what that figure includes, what it leaves out, "
                 "and the costs that appear after you move in."),
        "intent": "cost research",
        "answer": ("The median cost of assisted living in Illinois is <strong>" +
                   F["al_median"] + " a month</strong>, according to the CareScout 2025 "
                   "Cost of Care Survey. That number is a starting point, not a quote. "
                   "What a family actually pays depends on the level of care assessed, "
                   "whether a second person is living in the apartment, and a one-time "
                   "community fee that the monthly figure never includes."),
        # Re-verified 2026-11-04 when the Evanston section was rewritten: the
        # three CareScout figures were read again from the PDF, so this guide
        # now carries its own date instead of the original five's default.
        "reviewed": "2026-11-04",
        # One of the original five: it joined the library on 2026-10-18. The
        # re-review moves this page's own date only (see newest_listed).
        "listed": "2026-10-18",
        "sources": srcs("carescout", "carescout_method", "idph_al_div",
                        "ilcs_al_15", "pa_104_0589", "ilcs_al_85", "ilcs_al_90",
                        "hfs_slf", "trulee_plans", "trulee_care"),
        "body": [
            ("What the median actually measures", [
                "<p>A median is the middle of a range. Half of Illinois communities "
                "charge more than " + F["al_median"] + " a month and half charge less. "
                "It is a statewide figure, not an Evanston figure. CareScout publishes no "
                "separate median for Evanston or for the north-shore suburbs, so this "
                "guide will not tell you how local prices compare — it does not know. "
                "Treat the statewide median as the number that tells you whether a quote "
                "is roughly normal, not as the number you will pay.</p>",
                "<p>For comparison, the same survey puts the Illinois nursing home "
                "median at <strong>" + F["nh_semi"] + " a month</strong> for a "
                "semi-private room and <strong>" + F["nh_private"] + "</strong> for a "
                "private room. Those are different levels of care, not different prices "
                "for the same thing.</p>",
                "<p>There is no Illinois median published for independent living, and "
                "this guide does not invent one. Where a reliable figure does not exist, "
                "saying so is more useful than filling the gap.</p>",
            ]),
            ("The four costs that surprise families", [
                "<p><strong>A community fee.</strong> A one-time charge at move-in, "
                "separate from rent. Ask for the amount in writing and ask whether any "
                "part of it is refundable if your parent leaves within a few months.</p>",
                "<p><strong>Care levels.</strong> Most communities assess a resident and "
                "assign a care tier that is billed on top of the base rate. The tier can "
                "change after a fall, a hospital stay, or a medication change. Ask what "
                "each tier costs, what moves someone between tiers, and who decides.</p>",
                "<p><strong>A second person.</strong> If both parents move in, there is "
                "almost always a second-occupant fee. It is rarely on the brochure.</p>",
                "<p><strong>The annual increase.</strong> Ask what the rate rose by in "
                "each of the last three years. A community that cannot answer that "
                "question has told you something.</p>",
            ]),
            # Rewritten 2026-11-04 for Experiment 1 (docs/PROJECT_STATUS.md,
            # Section 4). Only this section changed: title, description, short
            # answer, disclosures, assessment and inquiry are untouched. The one
            # figure here is the CareScout survey median. Listing-site figures
            # are described, never printed, and no community is named.
            # Simplified for phones on 2026-11-04 at the owner's request: shorter
            # sentences and paragraphs, with every fact, qualification, the
            # checklist and the citations kept.
            # 2026-11-12, owner-approved: one neutral, sourced example of a
            # published Evanston starting price (TRULEE_EXAMPLE) follows the
            # "starting price" paragraph. It is the only community named here,
            # and no Westminster Place price appears.
            ("What this means in Evanston", [
                "<p>No survey we know of publishes an assisted living median for "
                "Evanston itself. The figures you will find are usually one of three "
                "kinds. They disagree because they measure different things, and "
                "none of them is your parent&rsquo;s bill.</p>",
                "<p><strong>A statewide survey median.</strong> The " +
                F["al_median"] + " figure above is CareScout&rsquo;s 2025 median "
                "monthly assisted living rate for a private one-bedroom in Illinois, "
                "from rates collected July to November 2025. Where a community "
                "quoted a range, from basic care to more substantial care, CareScout "
                "used the midpoint. It noted separately whether a community charges "
                "a non-refundable community or entrance fee. Its PDF tables are "
                "statewide and its regional figures follow metropolitan areas, so "
                "none covers Evanston alone.</p>",
                "<p><strong>A website&rsquo;s estimate.</strong> Listing and referral "
                "websites publish their own &ldquo;Evanston&rdquo; figures. On "
                "4 November 2026 we checked four that come up in a web search for "
                "Evanston assisted living costs. None explained how its figure was "
                "calculated. All four counted communities in other towns, including "
                "Chicago, as Evanston results. One is run by CareScout, but its "
                "&ldquo;Evanston area&rdquo; average is not one of the "
                "survey&rsquo;s published figures.</p>",
                "<p><strong>A starting price.</strong> A &ldquo;from&rdquo; or "
                "&ldquo;starting at&rdquo; price is the lowest price shown, "
                "sometimes for one apartment type. It shows where prices begin, not "
                "what your parent&rsquo;s apartment and care will cost.</p>",
                TRULEE_EXAMPLE,
                "<p><strong>The figure that counts is in the contract.</strong> "
                "Before anyone moves into a licensed assisted living establishment, "
                "Illinois requires a comprehensive assessment. It is repeated at "
                "least once a year and after a significant change in condition. The "
                "service plan built from it is a basis for the contract.</p>",
                "<p>The contract must state the base rate and what it includes. It "
                "must describe the services that cost extra and set out their fees. "
                "It must also say whether there is a community fee, how much it is "
                "and whether it is refundable. The resident or their representative "
                "must get a complete copy, including later changes.</p>",
                "<p>Once the assessment is done and the community has proposed a "
                "service plan, ask it for these figures in writing:</p>",
                '<ul class="res__list">'
                "<li>the base rate for the apartment your parent would actually "
                "take</li>"
                "<li>the fee for each extra service your parent will use, including "
                "those in the service plan</li>"
                "<li>any second-person fee</li>"
                "<li>the community fee, and whether any of it is refundable</li>"
                "</ul>",
                "<p>Convert the first three to monthly amounts and add them up. That "
                "total is the figure to compare between communities. Ask when the "
                "community fee is due.</p>",
                "<p>The statewide median is only a rough check against that total. "
                "The survey used a midpoint wherever a community quoted a range of "
                "care prices, and it does not itemise charges.</p>",
                "<p>A listing website&rsquo;s results are not an official list. The "
                "Illinois Department of Public Health licenses assisted living and "
                "publishes a list of assisted living and shared housing "
                'establishments. <a href="/guides/check-illinois-inspection-records/">'
                "How to check an Illinois care community&rsquo;s inspection "
                "record</a> explains how to look up each one&rsquo;s record.</p>",
            ]),
            ("If paying privately is not realistic", [
                "<p>Illinois runs a Medicaid programme that pays for care in approved "
                "assisted-living-style settings, called the Supportive Living Program. "
                "It is not the same as private-pay assisted living and not every "
                "community participates. It is explained in detail in "
                '<a href="/guides/illinois-supportive-living-program/">Illinois '
                "Supportive Living Program, explained</a>.</p>",
                "<p>Medicare does not pay for assisted living. That surprises most "
                "families, and the reason is worth understanding before you plan around "
                'it — see <a href="/guides/does-medicare-pay-for-senior-care/">Does '
                "Medicare pay for assisted living or nursing home care?</a></p>",
            ]),
        ],
    },

    {
        "slug": "does-medicare-pay-for-senior-care",
        "reviewed": "2026-11-26",
        "listed": "2026-10-18",
        "after_section": {"So who does pay for assisted living?": TOUR_CHECKLIST + TOUR_ASK},
        "bridge": ("Knowing what Medicare covers is a different question from knowing "
               "what kind of care your parent actually needs. Coverage follows the "
               "care; it does not decide it."),
        "title": "Does Medicare Pay for Assisted Living or Nursing Home Care?",
        "h1": "Does Medicare pay for assisted living or nursing home care?",
        "desc": ("Medicare pays $0 toward assisted living but helps with medical care "
                 "there. In 2026, Original Medicare charges " + F["snf_coins"] + " a day "
                 "for skilled nursing days 21-100."),
        "intent": "coverage question",
        "answer": ("<strong>Medicare pays $0 toward assisted living</strong>, and it "
                   "does not pay for <strong>long-term custodial</strong> nursing home "
                   "care. It does still help pay for your parent&rsquo;s covered medical "
                   "care while they live there. For nursing home care, Original Medicare "
                   "pays only for short-term <em>skilled</em> nursing care after a "
                   "qualifying hospital stay: days 1&ndash;20 cost <strong>$0</strong> "
                   "after the Part A deductible (" + F["partA_deductible"] + " in 2026, "
                   "unless already paid in the same benefit period), days 21&ndash;100 "
                   "cost <strong>" + F["snf_coins"] + " each day</strong> in 2026, and "
                   "from day 101 you pay everything. A Medicare Advantage plan may charge "
                   "a copayment during the first 20 days, so check with the plan."),
        "sources": srcs("mcosts", "msnf", "jimmo", "mltc", "mstatus", "mstatusfast",
                        "mjoin", "msep", "mpartb", "mparta", "mpartd", "medigap_how", "mhha",
                        "mhospice", "medicare_cog", "mcompare_ma", "mpace", "hfs_slf",
                        "cms_bp7_hh", "hfs_pace_zip"),
        "body": [
            ("The distinction that decides everything", [
                "<p>Medicare divides care into <em>skilled</em> and <em>custodial</em>, "
                "and that single distinction decides whether it pays anything at all.</p>",
                "<p><strong>Skilled care</strong> is nursing or therapy that, in "
                "Medicare's words, can only be safely and effectively performed by, "
                "or under the supervision of, professionals or technical personnel — intravenous "
                "medication, wound care, physical therapy after a fracture. "
                "<strong>Custodial care</strong> is help with bathing, dressing, eating, "
                "getting to the toilet, medication reminders and supervision.</p>",
                "<p>Medicare pays for skilled care, short-term, under conditions listed "
                "below. It pays <strong>nothing</strong> toward custodial care, however "
                "much of it someone needs and however long they paid into the system. "
                "Assisted living is custodial care. That is the whole reason Medicare "
                "does not cover it.</p>",
                "<p><strong>It is not the building that decides this — it is the stay.</strong> "
                "The same nursing home room can be covered one month and not the next. "
                "A qualifying short-term rehabilitation stay in a Medicare-certified "
                "facility is covered. If that same resident stays on in that same bed "
                "because they can no longer live alone, the stay has become long-term "
                "custodial care and Medicare pays none of it. Families who were told "
                "\"Medicare is covering mom’s nursing home\" are almost always "
                "describing the first situation and planning for the second.</p>",
            ]),
            ("What Medicare still pays for if your parent lives in assisted living", [
                "<p>Medicare does not pay the assisted living bill. Medicare.gov&rsquo;s "
                "long-term care page says you pay all costs for non-covered services, "
                "&ldquo;including most long-term care&rdquo;, and that non-medical "
                "long-term care can be given &ldquo;in an assisted living facility&rdquo;. "
                "Your parent&rsquo;s medical care is a separate question. Under Original "
                "Medicare (Part A and Part B), and a Medicare drug plan if your parent has "
                "one, Medicare.gov lists:</p>",
                "<ul class=\"res__list\">"
                "<li><strong>Doctor visits and other medical care (Part B).</strong> "
                "Part B covers medically necessary services, meaning services or supplies "
                "that meet accepted standards of medical practice to diagnose or treat a "
                "medical condition, and preventive services. Its list also includes "
                "ambulance services, mental health care and physical therapy "
                "services.</li>"
                "<li><strong>Equipment (Part B).</strong> Durable medical equipment and "
                "oxygen equipment are on the same Part B list. Which items, and on what "
                "conditions, is in "
                '<a href="/guides/medicare-durable-medical-equipment-coverage/">Does '
                "Medicare pay for a wheelchair, walker or hospital bed at home?</a></li>"
                "<li><strong>Prescriptions (Part D).</strong> Medicare drug coverage "
                "&ldquo;helps pay for the brand-name and generic drugs you need.&rdquo; "
                "It is optional and offered by private companies approved by Medicare, "
                "and each plan decides which drugs and pharmacies it covers. With "
                "Original Medicare, your parent joins a separate Medicare drug plan; "
                "Medicare.gov says most Medicare Advantage plans include Part D.</li>"
                "<li><strong>Home health (Parts A and B).</strong> Part-time or "
                "intermittent skilled nursing and therapy for someone who is "
                "&ldquo;homebound&rdquo; in Medicare&rsquo;s sense. The same page says "
                "Medicare does not pay for &ldquo;Custodial or personal care that helps "
                "you with daily living activities (like bathing, dressing, or using the "
                "bathroom), when this is the only care you need&rdquo;. The conditions "
                "are in "
                '<a href="/guides/medicare-home-health-care/">Does Medicare pay for a '
                "home health aide or nurse at home?</a> Medicare.gov&rsquo;s page speaks "
                "of care at home. CMS&rsquo;s Medicare Benefit Policy Manual says Medicare "
                "will cover reasonable and necessary home health care for someone living "
                "in an assisted living facility that is not primarily engaged in providing "
                "medical or skilled nursing services, but it is not a substitute for "
                "services the facility is required to provide by law or that are included "
                "in its base contract. Under Original Medicare, Medicare.gov says you pay "
                "nothing for covered home health services; a parent in a Medicare "
                "Advantage plan should check with the plan.</li>"
                "<li><strong>Hospice (Part A).</strong> Medicare.gov says: &ldquo;You can "
                "usually get Medicare-approved hospice care in your home or other facility "
                "where you live, like an assisted living facility or a nursing "
                "home.&rdquo; It also says: &ldquo;You may have to pay for room and board "
                "if you live in a facility (like a nursing home) and choose to get hospice "
                "care.&rdquo; See "
                '<a href="/guides/medicare-hospice-benefit-explained/">Does Medicare pay '
                "for hospice care at home?</a></li>"
                "<li><strong>Hospital stays (Part A).</strong> Part A &ldquo;helps pay for "
                "inpatient care you get in hospitals, critical access hospitals, and "
                "skilled nursing facilities.&rdquo; Whether a nursing stay after the "
                "hospital is covered depends on the five conditions below.</li></ul>",
                "<p>If your parent is in a Medicare Advantage Plan or another Medicare "
                "health plan, Medicare.gov says on its Part B page that the plan "
                "&ldquo;may have different rules. But your plan must give you at least "
                "the same coverage as Original Medicare.&rdquo;</p>",
            ]),
            ("The five conditions, all of which must hold", [
                "<p>Medicare requires every one of these for a skilled nursing stay to "
                "be covered. One missing condition is enough to make the whole stay "
                "private-pay:</p>",
                "<ul class=\"res__list\">"
                "<li>A <strong>qualifying inpatient hospital stay</strong> — at least "
                "3 days in a row, counting from the day of inpatient admission and not "
                "counting the day of discharge</li>"
                "<li>Admission to the facility <strong>generally within 30 days</strong> "
                "of leaving the hospital</li>"
                "<li>A doctor&rsquo;s decision that <strong>daily skilled care</strong> "
                "is needed</li>"
                "<li>The care given in a <strong>Medicare-certified</strong> skilled "
                "nursing facility</li>"
                "<li>Skilled services for a condition treated during that hospital stay, "
                "or one that arose while being treated for it</li></ul>",
                "<p><strong>The trap inside the first condition.</strong> Hours spent "
                "under observation or in the emergency room do not count toward the three "
                "days, even if your parent was in a hospital bed overnight. A family can "
                "spend four days in a hospital and have zero qualifying days. Ask, out "
                "loud, on the first day: <em>has my parent been admitted as an inpatient, "
                "or are they under observation?</em> Then ask again, because the status "
                "can be changed.</p>",
                "<p>If your parent is in Original Medicare and the hospital changes the "
                "status from inpatient to outpatient observation, Medicare.gov says your "
                "parent can ask for a fast appeal while still in the hospital; "
                "patients currently in the hospital get a Medicare Change of Status "
                "Notice (CMS-10868). It also says why the change matters: Medicare will "
                "not cover a skilled nursing facility stay within 30 days of leaving the "
                "hospital after it. If the notice does not come, Medicare.gov says to "
                "ask for it. Medicare.gov also says it is best to appeal while still in "
                "the hospital, but your parent can still ask for an appeal after "
                "leaving: by following the instructions on the notice or, without the "
                "notice, through the local BFCC-QIO, the organization that decides "
                "these appeals.</p>",
                "<p>Two exceptions exist. A doctor in an Accountable Care Organization "
                "with a Skilled Nursing Facility 3-Day Rule Waiver may not need the three "
                "days, and Medicare Advantage plans may waive it too. Medicare.gov's "
                "advice is to always ask your doctor or hospital staff whether Medicare "
                "will cover the stay, and, if your parent is in a Medicare Advantage "
                "plan, to contact the plan.</p>",
                "<p>If your parent did not have a 3-day qualifying inpatient hospital "
                "stay and needs care after leaving the hospital, Medicare.gov says to "
                "ask whether care can be given in another setting, such as home health "
                "care, or whether another programme, such as Medicaid or veterans&rsquo; "
                "benefits, can cover the skilled nursing stay.</p>",
            ]),
            ("What a covered skilled nursing stay costs in 2026", [
                "<p>These are the costs of a <em>qualifying skilled</em> stay only. "
                "Nothing below applies to long-term custodial care, assisted living or "
                "memory care, where the Medicare share is zero. On a covered stay, Part A "
                "pays on this schedule:</p>",
                "<ul class=\"res__list\">"
                "<li><strong>Days 1&ndash;20:</strong> $0 coinsurance each day. The Part A "
                "deductible of " + F["partA_deductible"] + " may still apply for the "
                "benefit period &mdash; &ldquo;$0 coinsurance&rdquo; is not "
                "&ldquo;free&rdquo;</li>"
                "<li><strong>Days 21&ndash;100:</strong> " + F["snf_coins"] +
                " each day</li>"
                "<li><strong>Day 101 and beyond:</strong> you pay all costs</li></ul>",
                "<p>You do not pay the Part A deductible twice. If it was already paid "
                "during the hospital stay in the same benefit period, it is not charged "
                "again for the skilled nursing stay.</p>",
                "<p>Run the arithmetic before you rely on the 100 days. A full run of "
                "days 21 to 100 is <strong>" + F["snf_total_80"] + " out of pocket</strong>, "
                "and coverage stops entirely at day 101.</p>",
                "<p>If your parent has a Medicare Advantage plan rather than Original "
                "Medicare, the rules differ — some plans charge copayments during the "
                "first 20 days. Ask the plan directly, in writing.</p>",
            ]),
            ("Coverage can end early — but not just because someone stopped improving", [
                "<p>Coverage can stop before day 100, and you may be told the reason "
                "is that your parent <em>has stopped improving</em>. "
                "<strong>That is not the standard.</strong></p>",
                "<p>Under the <em>Jimmo v. Sebelius</em> settlement, CMS confirmed there "
                "is no &ldquo;Improvement Standard&rdquo;. Coverage does not turn on "
                "whether someone has potential to get better. It turns on whether they "
                "need skilled care. Skilled nursing and skilled therapy are covered "
                "where those services are needed to <strong>maintain</strong> the "
                "person&rsquo;s current condition, or to prevent or slow further "
                "deterioration, safely and effectively — even when no improvement "
                "is expected at all.</p>",
                "<p>Coverage <em>does</em> properly end when the requirements for skilled "
                "care are no longer met — for example, when the care a resident "
                "needs can be delivered safely and effectively by non-skilled staff, or "
                "when the 100 covered days in the benefit period run out. That is a "
                "different test, and it is the correct one.</p>",
                "<p>So the practical move is two sentences long. Ask the discharge "
                "planner on day one what length of covered stay is expected, and ask to "
                "be told in writing the moment that assessment changes. If the reason "
                "given is that your parent is no longer improving, say the word "
                "<em>Jimmo</em>, ask for the decision in writing, and ask how to appeal. "
                "A written notice is what gives you weeks instead of days.</p>",
            ]),
            ("Choosing or changing a Medicare plan when a move may be coming", [
                "<p>Medicare.gov sets the dates. During the Open Enrollment Period, "
                "15 October to 7 December each year, your parent can join, drop or "
                "switch Medicare Advantage plans and can &ldquo;Switch from Original "
                "Medicare to a Medicare Advantage Plan or from a Medicare Advantage "
                "Plan to Original Medicare.&rdquo; A change made then starts on "
                "&ldquo;January 1 of the next year (the plan must get your request "
                "to join by December 7)&rdquo;.</p>",
                "<p>From 1 January to 31 March there is a second window, the Medicare "
                "Advantage Open Enrollment Period, which Medicare.gov says is "
                "&ldquo;only if you&rsquo;re already in a Medicare Advantage "
                "Plan&rdquo;: your parent can switch to another Medicare Advantage "
                "plan, or &ldquo;Drop your Medicare Advantage Plan and return to "
                "Original Medicare.&rdquo; A parent who returns to Original Medicare "
                "this way can also join a separate Medicare drug plan. A parent in "
                "Original Medicare cannot use this window to join a plan.</p>",
                "<p>One caution before your parent drops a Medicare Advantage plan "
                "in either window: what happens to Medigap. For a parent who dropped "
                "a Medigap policy to join a Medicare Advantage Plan, Medicare.gov "
                "warns that on switching back to Original Medicare &ldquo;you may "
                "not be able to get the same policy back, or in some cases, any "
                "Medigap policy unless you leave your Medicare Advantage Plan during "
                "your trial right period.&rdquo; That trial right period is a single "
                "12 months, and Medicare.gov describes it for someone who drops a "
                "Medigap policy to join a Medicare Advantage Plan for the first time. "
                "For a parent who never had a Medigap policy, the same page says "
                "that one who joined a Medicare Advantage Plan when first eligible "
                "for Medicare Part A at 65 &ldquo;can buy certain Medigap policies "
                "sold by an insurance company in your state if you switch to "
                "Original Medicare within the first year of joining the Medicare "
                "Advantage Plan&rdquo;; it does not say what any other parent who "
                "never had a Medigap policy could buy. Before your parent "
                "drops a plan, ask the free Illinois counsellors in the guide linked "
                "at the end of this section what Medigap policy, if any, they could "
                "get.</p>",
                "<p>Some moves open their own window. Medicare.gov lists a Special "
                "Enrollment Period for someone who lives in, or recently moved out "
                "of, an institution such as a nursing home or rehabilitation "
                "hospital: &ldquo;Your chance to join, switch, or drop coverage lasts "
                "as long as you live in the institution and for 2 full months after "
                "the month you move out of the institution.&rdquo; A parent who moves "
                "to an address outside their Medicare Advantage plan&rsquo;s service "
                "area, for example to be near family in Evanston, can switch plans "
                "too; Medicare.gov says that chance &ldquo;begins when you move and "
                "continues for 2 full months after you move.&rdquo; If your parent "
                "tells the plan before the move, that chance begins the month before "
                "the month of the move. A parent who moves out of the plan&rsquo;s "
                "area can also go back to Original Medicare, and one who joins no "
                "new Medicare Advantage plan in that time is enrolled in Original "
                "Medicare when the old plan drops them. A move to a new address "
                "that is still in the plan&rsquo;s area but brings new plan options "
                "opens a window to switch as well.</p>",
                "<p>These address-move windows are for someone already in a plan. "
                "The pages cited here list no window tied to the move for a parent "
                "in Original Medicare with no plan who moves within the U.S. to "
                "somewhere that is not an institution, such as assisted living; for "
                "that parent, ask 1-800-MEDICARE or use the Open Enrollment Period. "
                "(A parent moving back to the U.S. after living abroad has 2 full "
                "months after the month of the move to join a plan.)</p>",
                "<p>A parent with Medicaid or Extra Help has one more option. For "
                "them, the Special Enrollment Periods page says: &ldquo;If you have "
                "Medicaid or get Extra Help, you can make changes to your coverage "
                "once a calendar month.&rdquo; The changes it lists are switching to "
                "a different Medicare drug plan, or dropping a Medicare Advantage "
                "plan with drug coverage and returning to Original Medicare by "
                "joining a stand-alone Medicare drug plan. Another listing of the same "
                "window on that page also allows joining a drug plan, and says "
                "&ldquo;The change will take effect on the first day of the next "
                "month.&rdquo; The page adds that this window is not open to someone "
                "identified as a &ldquo;potential at-risk beneficiary&rdquo; or "
                "&ldquo;at-risk beneficiary&rdquo; under a Part D drug management "
                "program; the plan sends a letter if so. A parent with Medicare and "
                "full Medicaid can also join or switch to an integrated Dual Eligible "
                "Special Needs Plan (D-SNP), where one is available, once a calendar "
                "month. The page adds: &ldquo;Remember, not all D-SNPs are "
                "integrated.&rdquo; It says to contact the D-SNP plan you are "
                "interested in, or 1-800-MEDICARE for a list of integrated D-SNPs. "
                "For how that works in Illinois, see "
                '<a href="/guides/illinois-fide-snp-explained/">the guide to FIDE '
                "SNPs</a>.</p>",
                "<p>Why it matters before a move: as the sections above say, the rules "
                "for a skilled nursing stay differ in a Medicare Advantage plan (a "
                "plan may waive the three-day hospital stay, and some plans charge "
                "copayments during the first 20 days), and the plan your parent holds "
                "when they need that stay is the one whose rules apply. For questions about enrollment "
                "changes, Medicare.gov gives 1-800-MEDICARE (1-800-633-4227). In "
                "Illinois, free one-to-one help comparing plans comes from the "
                "state&rsquo;s counsellors: see "
                '<a href="/guides/illinois-senior-health-insurance-program/">Who '
                "helps my parent choose a Medicare plan for free in Illinois?</a>.</p>",
            ]),
            ("So who does pay for assisted living?", [
                "<p>Three realistic sources. Private funds, including savings, pension "
                "income and the proceeds of a house. A long-term care insurance policy, "
                "if one was bought years ago. Or Illinois Medicaid, through the "
                '<a href="/guides/illinois-supportive-living-program/">Supportive Living '
                "Program</a>, which does pay for care in approved settings.</p>",
                "<p>For what private payment actually costs in this state, see "
                '<a href="/guides/assisted-living-cost-illinois/">What assisted living '
                "actually costs in Evanston and Illinois</a>.</p>",
            ]),
            ("Does Medicare Part B pay for assisted living?", [
                "<p>No. Part B is Medicare&rsquo;s medical insurance: it helps pay for the "
                "doctor visits, therapy, equipment and other medically necessary services "
                "listed above. Assisted living itself is long-term care, and "
                "Medicare.gov&rsquo;s long-term care page says Medicare doesn&rsquo;t pay "
                "for long-term care.</p>",
            ]),
            ("Does a Medicare Advantage plan pay for assisted living?", [
                "<p>Medicare.gov says Medicare Advantage plans must cover all medically "
                "necessary services that Original Medicare covers, and &ldquo;may also "
                "offer extra benefits that Original Medicare doesn't cover &ndash; like "
                "some vision, hearing and dental services.&rdquo; Its long-term care page "
                "says Medicare and most health insurance don&rsquo;t pay for long-term "
                "care services. Extra benefits differ from plan to plan, so ask your "
                "parent&rsquo;s plan, in writing, whether it offers anything toward help "
                "with daily activities and what it costs, before counting on it.</p>",
            ]),
            ("Does Medicare pay for memory care or assisted living for dementia?", [
                "<p>Not for the care itself. Memory care is help with daily living and "
                "supervision, which is long-term care, and the answer is the same as for "
                "assisted living. What Part B does cover is a "
                "separate visit to review a person&rsquo;s cognitive function: Medicare.gov "
                "says it covers a visit with a health care provider to &ldquo;establish or "
                "confirm a diagnosis like dementia or Alzheimer's disease, and develop a "
                "care plan.&rdquo; Under Original Medicare, Medicare.gov gives the cost as "
                "20% of the Medicare-approved amount, after the Part B deductible; a "
                "Medicare Advantage plan may have different out-of-pocket costs.</p>",
            ]),
            ("Does Medicare pay for assisted living in Illinois?", [
                "<p>No. Medicare.gov&rsquo;s long-term care page gives its answer with no "
                "state exception, and points instead to Medicaid, &ldquo;if you meet "
                "eligibility requirements in your state&rdquo;, or to private long-term "
                "care insurance. In Illinois, these are the programmes to look at:</p>",
                "<ul class=\"res__list\">"
                "<li><strong>Illinois Medicaid&rsquo;s Supportive Living Program</strong> "
                "is for people 65 or older, or 22 to 64 with a physical disability, who "
                "would otherwise need nursing facility care. HFS says every resident has a "
                "monthly room and board charge. A resident covered by Medicaid also has a "
                "patient liability (group care credit) toward the cost of care, worked out "
                "from their income, and Medicaid pays the remainder; a Medicaid-eligible "
                "resident keeps " + F["pna"] + " a month as a personal needs allowance. "
                "For a resident who pays privately, HFS says certified providers can "
                "charge a different rate. See "
                '<a href="/guides/illinois-supportive-living-program/">Illinois Supportive '
                "Living Program, explained</a></li>"
                "<li><strong>PACE</strong>, which Medicare.gov describes as a Medicare "
                "and/or Medicaid programme, available in some states, that helps eligible "
                "older adults who need nursing home-level care meet their health care "
                "needs in the community. Your parent must live in the service area of a "
                "PACE organisation, and HFS&rsquo;s PACE zip code list, read on 28 "
                "November 2026, includes none of Evanston&rsquo;s residential zip codes "
                "(60201, 60202, 60203, 60208), so a parent living in Evanston cannot "
                "join yet. See "
                '<a href="/guides/illinois-pace-program/">What is PACE, and can a parent '
                "in Evanston use it?</a></li>"
                "<li><strong>Illinois Medicaid long-term care</strong>, for a parent who "
                "needs nursing home care: "
                '<a href="/guides/illinois-medicaid-long-term-care/">How Illinois Medicaid '
                "pays for long-term care, and what spend-down means</a></li>"
                "<li><strong>VA care</strong>, for a parent who is a veteran: "
                '<a href="/guides/va-nursing-home-and-respite-care/">Can the VA provide '
                "nursing home care, or give a family caregiver a break?</a></li></ul>",
            ]),
        ],
    },

    {
        "slug": "illinois-supportive-living-program",
        "bridge": ("Supportive Living is one setting among several, and it only helps "
               "if it is the setting your parent needs. The programme cannot tell "
               "you whether it is."),
        "title": "Illinois Supportive Living Program Explained",
        "h1": "Illinois Supportive Living Program, explained",
        "desc": ("Illinois Medicaid pays for care, not room and board, in approved "
                 "Supportive Living facilities. Expect two charges, and a " + F["pna"] +
                 " monthly personal needs allowance."),
        "intent": "Illinois Medicaid programme",
        "answer": ("The Supportive Living Program is how Illinois Medicaid pays for "
                   "assisted-living-style care. It covers the <strong>cost of "
                   "services</strong> in an approved Supportive Living facility. The "
                   "resident pays a state-set room and board charge, plus a "
                   "<strong>group care credit</strong> calculated from their own income, "
                   "and keeps a personal needs allowance of <strong>" + F["pna"] +
                   " a month</strong>."),
        "sources": srcs("hfs_slf", "hfs_rb", "hfs_hcbs", "hfs_slp_rates", "hfs_slp_cook", "hfs_slp_resident", "idph_dementia_2025"),
        "body": [
            ("What it is, and what it is not", [
                "<p>A Supportive Living facility is not the same thing as a private-pay "
                "assisted living community, and it is not a nursing home. It is a "
                "separate category of setting, approved by the state, where Medicaid pays "
                "for the care a resident receives.</p>",
                "<p>HFS&rsquo;s resident fact sheet says the programme "
                "&ldquo;offers older persons (65 +) or persons with physical "
                "disabilities (ages 22-64) services to remain in a community "
                "setting.&rdquo; It adds that the aim is to serve &ldquo;persons "
                "who would otherwise need nursing facility care.&rdquo; Age "
                "alone does not make a parent a fit.</p>",
                "<p>Not every assisted living community in Illinois participates. A "
                "community can be excellent and still not be a Supportive Living "
                "facility. Ask directly, early, because it decides whether a place is "
                "financially possible at all.</p>",
            ]),
            ("How the money actually works", [
                "<p><strong>Expect two charges, not one.</strong> The first is room "
                "and board, which stays the resident's responsibility. Illinois sets it "
                "statewide and adjusts it each year with the Social Security "
                "cost-of-living increase: <strong>" + F["hfs_room_board"] + " a month"
                "</strong> for single occupancy and <strong>" + F["hfs_double"] +
                "</strong> for double occupancy, effective 1 January 2026.</p>",
                "<p>The second is the <strong>group care credit</strong>, also called "
                "patient liability. It is not a fixed price and it is not the same for "
                "two residents of the same building. The state calculates it from that "
                "resident's own countable income after allowable deductions — health "
                "insurance premiums, certain medical expenses, the room and board "
                "portion, and the " + F["pna"] + " personal needs allowance. Whatever "
                "remains is paid monthly toward the cost of care, and Medicaid covers "
                "the rest. Savings can count too: for a resident covered by "
                "Medicaid, the fact sheet says &ldquo;all excess resources will be "
                "counted towards the cost of care.&rdquo; It does not say which "
                "savings count as excess, so ask HFS before you assume your "
                "parent&rsquo;s savings are safe or spent.</p>",
                "<p>So there is no sum on this page that produces your parent's figure, "
                "and any site that offers you one is guessing. The amount owed is "
                "determined by the state for that individual, from documents you have "
                "not filed yet. What you can know in advance is the method, the two "
                "charges, and the one thing that is fixed: the <strong>" + F["pna"] +
                " personal needs allowance</strong> a resident keeps for everything "
                "personal — clothing, haircuts, a phone, gifts for grandchildren. Most "
                "residents owe both charges; a resident avoids the group care credit "
                "only when their income equals the SSI amount.</p>",
                "<p>That amount is also the floor. HFS says &ldquo;The minimum "
                "income that a SLP participant can have should be equal to the SSI "
                "amount. This is to ensure they can pay for the room and board "
                "amount and receive their PNA.&rdquo; Ask the facility or HFS how "
                "your parent&rsquo;s income compares before you count on this "
                "setting.</p>",
            ]),
            ("If your parent has dementia: dementia care settings", [
                "<p>Some Supportive Living facilities are certified as "
                "<strong>dementia care settings</strong>. HFS&rsquo;s Cook County "
                "list marks each one with the note &ldquo;Dementia care setting "
                "that serves residents age 65+&rdquo;. The Illinois Department of "
                "Public Health&rsquo;s 2025 dementia report says &ldquo;the DCS "
                "must provide three daily well-being checks and at least three "
                "daily scheduled activities,&rdquo; and that twenty Supportive "
                "Living sites are certified dementia care settings, with more "
                "than 520 apartments.</p>",
                "<p>Near Evanston the choice is narrow. HFS&rsquo;s Cook County "
                "list, read on 17 November 2026, shows no Supportive Living site "
                "in Evanston, Skokie, Wilmette, Niles, Morton Grove, "
                "Lincolnwood, Glenview or Park Ridge. It marks six Cook County "
                "sites as dementia care settings: the closest to Evanston is "
                "Asbury Court in Des Plaines, and the other five are on "
                "Chicago&rsquo;s far South Side or in the south suburbs. The "
                "Supportive Living sites it lists on Chicago&rsquo;s North Side "
                "are not marked as dementia care settings.</p>",
                "<p>Lists change, so confirm the current one before ruling a "
                "setting in or out. HFS&rsquo;s resident fact sheet points "
                "families to its Bureau of Long-Term Care: 217-782-0545, or "
                "844-528-8444 toll free.</p>",
            ]),
            ("Questions worth asking before you apply", [
                "<ul class=\"res__list\">"
                "<li>Is this specific community an approved Supportive Living facility?</li>"
                "<li>If my parent has dementia, is this a certified dementia care "
                "setting?</li>"
                "<li>Is there a waiting list, and how long is it in practice?</li>"
                "<li>What is the room and board amount at this facility?</li>"
                "<li>What happens if my parent's needs exceed what this setting "
                "provides?</li>"
                "<li>Who at the facility helps with the application, and what do we need "
                "to gather first?</li></ul>",
                "<p>Eligibility rules, income tests and asset limits change, and they "
                "are decided by the state rather than by any community. Confirm current "
                "figures with Illinois HFS or a benefits counsellor before making any "
                "financial decision. This guide explains how the programme works; it is "
                "not an eligibility determination.</p>",
            ]),
            ("How this fits the rest of the picture", [
                "<p>If you are comparing this against paying privately, "
                '<a href="/guides/assisted-living-cost-illinois/">What assisted living '
                "actually costs in Evanston and Illinois</a> has the private-pay "
                "medians.</p>",
                "<p>If you are hoping Medicare will cover some of it, read "
                '<a href="/guides/does-medicare-pay-for-senior-care/">Does Medicare pay '
                "for assisted living or nursing home care?</a> first. It does not, and "
                "planning around the belief that it might costs families months.</p>",
            ]),
        ],
    },

    {
        "slug": "check-illinois-inspection-records",
        "after_section": {"Check every community, including ours": TOUR_CHECKLIST + TOUR_ASK},
        "bridge": ("An inspection record tells you how well a community does its job. "
               "It cannot tell you whether that is the job your parent needs doing "
               "in the first place."),
        # Experiment 2, 2026-11-05. The page sent families to the "Health Care
        # Report Card", which is the Illinois Hospital Report Card: hospitals
        # and surgery centres only. Rewritten to say where each kind of record
        # is kept, with an Evanston section that checks a campus part by part.
        # The title is kept until Search Console shows the queries this page
        # earns; a title change needs its own approval.
        "reviewed": "2026-11-05",
        "listed": "2026-10-18",
        "title": "How to Check Illinois Nursing Home Inspection Records",
        "h1": "How to check an Illinois care community's inspection record",
        "desc": ("How to find Illinois nursing home and assisted living inspection "
                 "records, what the violation types mean, and what to ask an Evanston "
                 "community to show you."),
        "intent": "how-to / due diligence",
        "answer": ("It depends on what each part of the community is licensed as. For "
                   "a <strong>nursing home</strong>, <strong>Medicare Care "
                   "Compare</strong> publishes inspection, staffing and quality data. "
                   "The <strong>Illinois Department of Public Health</strong> "
                   "publishes quarterly reports of the nursing home violations it has "
                   "acted on. For <strong>assisted living</strong>, ask the community "
                   "to show you its most recent state survey. Illinois rules require it "
                   "to make the results available for residents to review, so ask "
                   "before your parent becomes one."),
        "sources": srcs("mcompare", "idph_nh", "idph_nh_quarterly", "ilcs_nh_3_210",
                        "ilcs_nh_aa", "ilcs_nh_a", "ilcs_nh_b", "ilcs_nh_c",
                        "ilcs_al_10", "idph_al_div", "ilcs_al_110", "iac_al_1020",
                        "ilcs_alz_15"),
        "body": [
            ("Start with what each part is licensed as", [
                "<p>Illinois licenses nursing homes and assisted living under "
                "different laws. Their records are kept in different places. One "
                "campus can hold more than one licence. So first ask what each part "
                "of a community is licensed as. The answer tells you where to "
                "look.</p>",
                "<p>What you are looking for is not a perfect record — almost nobody has "
                "one. You are looking for <em>patterns</em>. A single citation three "
                "years ago that was corrected is noise. The same category of problem "
                "appearing in consecutive inspections is a signal.</p>",
            ]),
            ("For a nursing home, check Medicare Care Compare", [
                "<p>Medicare Care Compare covers nursing homes certified by Medicare "
                "or Medicaid. "
                "Besides inspection results, it publishes reported staffing levels, "
                "including registered nurse hours per resident per day, and staff "
                "turnover.</p>",
                "<p>Staffing is the measure most closely tied to daily experience, "
                "and turnover is worth understanding rather than predicting. A turnover "
                "rate describes the staff of a building over a year. It does not tell "
                "you how often one resident will meet someone new, and this guide will "
                "not pretend otherwise — a high-turnover community can still have a "
                "stable team on one floor, and a low-turnover one can rotate your "
                "parent&rsquo;s aide weekly.</p>",
                "<p>What the number is genuinely useful for is as a question, not a "
                "verdict. Bring it to the visit. Ask who would be caring for your parent "
                "on a weekday morning, how long those specific people have worked there, "
                "how shifts are assigned, and how often agency staff fill in. Compare the "
                "answers to the published figure. A community whose answers match its "
                "data has told you something real; so has one where they do not.</p>",
                "<p>Note the scope limit honestly: Care Compare covers nursing homes "
                "certified by Medicare or Medicaid. "
                "Assisted living is licensed by the state rather than Medicare-certified, "
                "so Care Compare has no record of it. The Evanston section below shows "
                "where its record is.</p>",
            ]),
            ("How to check an Evanston community's record", [
                "<p>Ask each Evanston community you are considering what each part of "
                "it is licensed as. Then check each part where its record is kept.</p>",
                '<ul class="res__list">'
                "<li><strong>Nursing care.</strong> This means a nursing home, or the "
                "nursing part of a larger campus. Look it up on Medicare Care Compare. "
                "If it is not there, ask whether it is certified by Medicare or "
                "Medicaid. Then open the latest of the Illinois Department of Public "
                "Health&rsquo;s quarterly reports of nursing home violators. Search it "
                "for &ldquo;Evanston&rdquo; and check the facility city on each match, "
                "because an owner based in Evanston can match too. Each entry gives "
                "the facility&rsquo;s name and address, the survey date, the type of "
                "each violation and any fine. On your visit, ask to see the inspection "
                "reports. Illinois requires a nursing home to keep every state "
                "inspection report and every state or court order from the past five "
                "years for public inspection.</li>"
                "<li><strong>Assisted living.</strong> The Illinois Department of "
                "Public Health licenses it, and the law calls for an unannounced state "
                "visit to each establishment every year. Check that the community "
                "appears on the department&rsquo;s online list of licensed establishments, "
                "linked from its assisted living page. Then ask to see its most recent "
                "state survey results and any statement of correction still in "
                "effect. Illinois rules require it to make these available for review. "
                "The rule is written for residents, so a community may not have to "
                "show a family before move-in. Ask anyway, and ask how each finding "
                "was corrected.</li>"
                "<li><strong>Memory care.</strong> Ask which licence it operates under, "
                "and check that record as above. Then ask for the written dementia-care "
                "disclosure. Illinois requires a facility with an Alzheimer&rsquo;s "
                "special care unit to set out certain facts in writing for a potential "
                "resident or their representative. They include its admission and "
                "discharge procedures, its minimum and maximum staffing ratios, its "
                "activities, the family&rsquo;s role and its costs.</li>"
                "<li><strong>Independent living.</strong> This site found no Illinois "
                "care licence for it, so it has no state inspection record of this "
                "kind. If the campus also has assisted living or nursing care your "
                "parent might need later, check those records now. The "
                '<a href="/guides/independent-living-evanston/">independent living '
                "guide</a> explains why.</li>"
                "</ul>",
                "<p>The same steps work anywhere in Illinois. Only the town you search "
                "for changes.</p>",
            ]),
            ("What the Illinois nursing home violation types mean", [
                "<p>The quarterly reports label each violation with a type. The "
                "Nursing Home Care Act defines four:</p>",
                '<ul class="res__list">'
                "<li><strong>Type AA:</strong> a violation that proximately caused a "
                "resident&rsquo;s death.</li>"
                "<li><strong>Type A:</strong> one that created a substantial "
                "probability of death or serious physical or mental harm to a "
                "resident, or that caused actual physical or mental harm.</li>"
                "<li><strong>Type B:</strong> one more likely than not to cause more "
                "than minimal physical or mental harm.</li>"
                "<li><strong>Type C:</strong> one with a substantial probability of "
                "causing less than minimal physical or mental harm.</li>"
                "</ul>",
                "<p>These four types come from the nursing home law. They do not "
                "describe assisted living findings.</p>",
            ]),
            ("Reading a record without panicking", [
                "<ul class=\"res__list\">"
                "<li><strong>Check the date.</strong> A finding from four years ago under "
                "different management is weaker evidence than one from last quarter.</li>"
                "<li><strong>Check severity.</strong> Citations are scaled. A paperwork "
                "deficiency is not a resident-harm finding. For a nursing home, the "
                "violation type tells you which you are reading.</li>"
                "<li><strong>Check whether it recurred.</strong> Correction is normal. "
                "Repetition is the problem.</li>"
                "<li><strong>Read absence carefully.</strong> A community missing from "
                "one quarter&rsquo;s report had no state action listed that quarter. "
                "That is not the same as a clean record.</li>"
                "<li><strong>Take it with you.</strong> Print the record and ask the "
                "community about a specific finding on your visit. How they answer tells "
                "you as much as the finding did.</li></ul>",
            ]),
            ("Check every community, including ours", [
                "<p>This guide is written by someone who works at Westminster Place. "
                "That is exactly why this page exists and why it names the tools plainly: "
                "<strong>look Westminster Place up too.</strong> Run the same searches, "
                "read the same records, and ask the same questions there that you would "
                "ask anywhere else.</p>",
                "<p>A resource that tells you how to check everyone except the author's "
                "own employer would not be worth reading.</p>",
                "<p>For what to look at with your own eyes once you are inside a "
                'building, the <a href="/">free six-question assessment</a> ends with '
                "observations and questions specific to the level of care your parent may "
                "need.</p>",
            ]),
        ],
    },

    {
        "slug": "levels-of-senior-care-explained",
        "bridge": ("Definitions are the easy half. Working out which of these four "
               "describes your own parent, with their particular habits and recent "
               "changes, is the harder one."),
        "title": "Assisted Living vs. Memory Care vs. Skilled Nursing vs. Rehab",
        "h1": "Assisted living, memory care, skilled nursing and rehabilitation &mdash; what is the difference?",
        "desc": ("Four phrases used as if they mean the same thing. They do not. Here is "
                 "what each one provides, who it is for, and how to tell which your "
                 "parent may need."),
        "intent": "definitional comparison",
        "answer": ("<strong>Assisted living</strong> is daily help with bathing, dressing "
                   "and medication, in a resident's own apartment. <strong>Memory "
                   "care</strong> is a secured setting with dementia-trained staff, where "
                   "the question is safety rather than help. <strong>Skilled "
                   "nursing</strong> is licensed nursing care around the clock. "
                   "<strong>Short-term rehabilitation</strong> is therapy after a hospital "
                   "stay, measured in weeks, with going home as the goal."),
        "sources": srcs("carescout", "msnf", "idph"),
        "body": [
            ("Assisted living", [
                "<p>Hands-on help with the things that happen every day — bathing, "
                "dressing, medications — while someone keeps their own apartment and as "
                "much independence as possible. Services vary enormously between "
                "communities, which is why two places with the same label can be very "
                "different.</p>",
                "<p>Illinois median: <strong>" + F["al_median"] + " a month</strong>. "
                "Medicare does not cover it.</p>",
            ]),
            ("Memory care", [
                "<p>Structured support for significant memory or cognitive change, "
                "usually in a secured area with staff trained in dementia care. The "
                "deciding question is not how much help someone needs but whether they "
                "are safe — wandering, leaving the stove on, not recognising where they "
                "are.</p>",
                "<p>CareScout does not publish a separate Illinois memory care median, "
                "so this guide does not state one. In practice it is generally priced "
                "above assisted living in the same community; ask for the specific "
                "figure in writing.</p>",
            ]),
            ("Skilled nursing", [
                "<p>Licensed nursing available 24 hours a day, for medical and physical "
                "needs beyond what assisted living provides. A medical setting — usually "
                "a room rather than an apartment.</p>",
                "<p>Illinois median: <strong>" + F["nh_semi"] + " a month</strong> "
                "semi-private, <strong>" + F["nh_private"] + "</strong> private. Medicare "
                "covers a <em>short</em> skilled stay after a qualifying hospital "
                "admission, not long-term residence.</p>",
            ]),
            ("Short-term rehabilitation", [
                "<p>Physical, occupational and speech therapy after illness, surgery or "
                "a hospital stay. A stay measured in weeks, with going home as the goal. "
                "It is delivered in a skilled nursing setting, which is why the two get "
                "confused.</p>",
                "<p>This is the one Medicare may cover, under conditions. The schedule "
                "and the limits are set out in "
                '<a href="/guides/does-medicare-pay-for-senior-care/">Does Medicare pay '
                "for assisted living or nursing home care?</a></p>",
            ]),
            ("How to tell which one applies", [
                "<p>The honest answer is that it depends on specifics — what someone can "
                "still do alone, what has changed recently, whether there has been a "
                "hospital stay, and whether safety is the concern rather than help.</p>",
                "<p>The <a href=\"/\">free six-question assessment</a> on this site walks "
                "through those specifics and shows which level the answers point to, "
                "along with the reasoning and the exact answers that produced it. It asks "
                "for no name, no email and no phone number, and nothing you enter leaves "
                "your device.</p>",
                "<p>It is an educational starting point, not a diagnosis. A doctor, a "
                "hospital discharge planner or a geriatric care manager can assess things "
                "no website can.</p>",
            ]),
        ],
    },

    {
        "slug": "illinois-community-care-program",
        "bridge": ("This programme is built around staying at home, which is the right "
               "answer right up until it is not. The hard part is noticing which "
               "side of that line your parent is on."),
        # Researched on this date, not on the library's original review date.
        "reviewed": "2026-10-23",
        "title": "Can My Parent Get Paid Help at Home in Illinois?",
        "h1": "Can my parent get paid help at home in Illinois?",
        "desc": ("Illinois pays for homemaker help and adult day service for some "
                 "older adults who would otherwise need a nursing home. Who qualifies, "
                 "and how to start."),
        "intent": "staying at home",
        "answer": ("Possibly. Illinois runs the <strong>Community Care Program</strong>, "
                   "which the Department on Aging describes as helping older adults "
                   "&ldquo;who might otherwise need nursing home care to remain in their "
                   "homes.&rdquo; It is for people <strong>60 or older</strong> with "
                   "<strong>non-exempt assets of " + F["ccp_assets"] + " or less</strong> "
                   "and an assessed need for long-term care. A house, a car and personal "
                   "furnishings are exempt from that asset figure. You start by calling "
                   "the Senior HelpLine on <strong><a href=\"tel:+1" + F["ccp_line"][2:].replace("-", "") + "\">"
                   + F["ccp_line"] + "</a></strong>."),
        "sources": srcs("idoa_ccp", "hfs_elderly"),
        "body": [
            ("What the programme actually provides", [
                "<p>The Community Care Program was established in 1979 by Public Act "
                "81-202. The Illinois Department on Aging lists five services under it: "
                "comprehensive care coordination, in-home service, adult day service, "
                "emergency home response service, and automated medication dispenser "
                "service.</p>",
                "<p><strong>In-home service</strong> is the one most families are "
                "picturing. The state describes it as help with household tasks — "
                "cleaning, planning and preparing meals, laundry, shopping and errands — "
                "and says homecare aides also assist with personal care such as "
                "dressing, bathing, grooming and following special diets.</p>",
                "<p><strong>Adult day service</strong> is for someone who wants to stay "
                "in the community but cannot be home alone during the day. It also gives "
                "a family caregiver hours back, which matters if you are the one holding "
                "this together from a job.</p>",
                "<p><strong>Emergency home response</strong> is a 24-hour link to help "
                "outside the home, for people with documented health and safety needs "
                "and mobility limitations. <strong>Automated medication dispenser "
                "service</strong> dispenses or prompts non-liquid oral medication and "
                "notifies a responsible party about a missed dose.</p>",
            ]),
            ("Who qualifies", [
                "<p>The Department on Aging lists these requirements. A person must be "
                "60 years old or older; a resident of Illinois; either a U.S. citizen or "
                "an eligible non-citizen within the specific categories; have non-exempt "
                "assets of <strong>" + F["ccp_assets"] + " or less</strong>; have an "
                "assessed need for long-term care; and apply for Medicaid and enrol if "
                "eligible.</p>",
                "<p>The asset figure is narrower than it sounds. The state states "
                "plainly that a home, a car and personal furnishings are classified as "
                "<em>exempt</em> assets, so owning the house your parent lives in does "
                "not by itself put them over the line.</p>",
                "<p>The need test is run with a state tool called the Determination of "
                "Need, or DON, which measures whether someone is at risk of nursing "
                "facility placement. This guide does not publish a passing score. The "
                "threshold is set by the state and applied by an assessor, and a number "
                "copied off a website is not the number that will decide your parent's "
                "case. Ask the assessor what the current threshold is.</p>",
            ]),
            ("The part that confuses everyone: two agencies, one programme", [
                "<p>You will see this called the Community Care Program in one place and "
                "the <strong>Persons who are Elderly waiver</strong> in another. They are "
                "not two programmes. Illinois HFS — the state Medicaid agency — states "
                "that the Persons who are Elderly waiver &ldquo;is a component of the "
                "Community Care Program (CCP) provided through the Illinois Department on "
                "Aging.&rdquo; HFS administers and oversees it; the Department on Aging "
                "runs it day to day.</p>",
                "<p>HFS also names the target groups inside that waiver: people who are "
                "aged, 65 and older, and people who are physically disabled, ages 60 "
                "through 64. And it lists two conditions the Aging page does not — that "
                "the estimated cost to the state for home care is less than the estimated "
                "cost of institutional care, and that the person can be safely maintained "
                "at home with the services in the plan of care.</p>",
                "<p>Read that second condition carefully, because it is the honest limit "
                "of this programme. It pays for help at home while home is still safe. It "
                "is not a promise that home will always be the answer.</p>",
            ]),
            ("How to start", [
                "<p>Call the <strong>Senior HelpLine</strong> on <strong><a href=\"tel:+1"
                + F["ccp_line"][2:].replace("-", "") + "\">" + F["ccp_line"]
                + "</a></strong>. HFS instructs callers to choose a language "
                "and then press 4. Office hours are Monday to Friday, 8:30 to 5:00. For "
                "deaf and speech-impaired callers, Illinois Relay is <strong>711</strong>."
                "</p>",
                "<p>Assessments are carried out locally by organisations the state calls "
                "<strong>Care Coordination Units</strong>. The Department on Aging "
                "publishes a map tool for finding the one that covers your area, and that "
                "unit is who actually visits and scores the assessment. If your parent is "
                "already in a Medicaid managed care plan, HFS says to contact that plan's "
                "care coordinator about in-home services rather than going around them — "
                "and if you do call the local unit directly, tell them the plan name and "
                "have the identification number ready.</p>",
                "<p>One thing to know before you plan around any of this: HFS lists a "
                "proposed amendment to the waiver with an effective date of 1 January "
                "2027. Rules in this programme change. Confirm the current ones on the "
                "call rather than trusting a page — including this one.</p>",
            ]),
            ("When home help is not enough", [
                "<p>This programme and a move are not rivals, and plenty of families use "
                "one then the other. If the concern has shifted from <em>help</em> to "
                "<em>safety</em> — wandering, the stove, not recognising the house — "
                "homemaker hours are not the tool. "
                '<a href="/guides/levels-of-senior-care-explained/">Assisted living, '
                "memory care, skilled nursing and rehabilitation &mdash; what is the "
                "difference?</a> sets out what each setting actually provides.</p>",
                "<p>If the money is the obstacle rather than the care level, Illinois also "
                "pays for assisted-living-style care in approved buildings through a "
                "separate programme, explained in "
                '<a href="/guides/illinois-supportive-living-program/">Illinois '
                "Supportive Living Program, explained</a>.</p>",
                "<p>If you are not sure which of those two sentences describes your "
                'parent, the <a href="/">free six-question assessment</a> on this site '
                "walks through the specifics and shows you the reasoning behind its "
                "answer. It asks for no name, no email and no phone number to see your "
                "results.</p>",
            ]),
        ],
    },

    {
        "slug": "illinois-medicaid-long-term-care",
        "bridge": ("Working out who pays is a separate problem from working out what "
               "your parent needs paying for. Most families end up doing both, and "
               "the second one usually comes first."),
        # Researched and verified in the cloud routine's own run on 2026-10-23,
        # not on the library's original 2026-10-18 review date. Re-read in full
        # against its sources on 2026-11-25 (accuracy audit, packet
        # ops/reviews/live/illinois-medicaid-long-term-care.md on branch
        # ops/operator-state), when the personal needs allowance was added.
        "reviewed": "2026-11-25",
        # Joined the library on this date; re-read in full on the review date above
        # (accuracy audit, 25 Nov 2026). Keeps the library-level dates where they were.
        "listed": "2026-10-23",
        "title": "How Illinois Medicaid Pays for Long-Term Care and Spend-Down",
        "h1": "How Illinois Medicaid pays for long-term care, and what spend-down means",
        "desc": ("Illinois Medicaid can pay for nursing home and other long-term care. "
                 "What it covers, how to apply, and what &ldquo;spend-down&rdquo; means "
                 "if income or assets are too high."),
        "intent": "paying for care",
        "answer": ("Yes, through the state's Medical Assistance Program. Illinois HFS "
                   "states plainly that &ldquo;payment for long-term nursing home "
                   "services may be available from the state of Illinois.&rdquo; To get "
                   "it, you apply for medical benefits through the <strong>Department of "
                   "Human Services (DHS)</strong> and get a needs screening through the "
                   "<strong>Department on Aging</strong> or DHS. If your income or assets "
                   "are above the limit, you may still qualify through "
                   "<strong>spenddown</strong> &mdash; a program HFS describes as working "
                   "&ldquo;a little like an insurance deductible,&rdquo; where medical "
                   "bills above a set monthly amount count toward eligibility."),
        "sources": srcs("hfs_ltc_clients", "hfs_ltc_providers", "hfs_spenddown",
                        "hfs_spousal2026", "hfs_pna2024", "hfs_elderly", "hfs_fed_medicaid_faq"),
        "body": [
            ("What Illinois Medicaid actually pays for", [
                "<p>Medicaid is not one single long-term-care benefit. The Illinois "
                "Medical Assistance Program reimburses long-term care facilities for "
                "specific categories of service, which HFS lists as: skilled nursing "
                "facility services, intermediate care facility services, intermediate "
                "care for people with developmental disabilities (including specialized "
                "living centers), pediatric skilled nursing, and supportive living "
                "facility services.</p>",
                "<p>In plain terms, that spans a licensed nursing home at one end and the "
                "state's assisted-living-style Supportive Living Program at the other. "
                "They are not interchangeable, and not every building accepts every "
                "category. "
                '<a href="/guides/illinois-supportive-living-program/">Illinois '
                "Supportive Living Program, explained</a> covers that middle option in "
                "its own right, and Illinois also pays for care at home through the "
                '<a href="/guides/illinois-community-care-program/">Community Care '
                "Program and the Persons who are Elderly waiver</a> rather than in a "
                "facility at all.</p>",
            ]),
            ("How to apply", [
                "<p>HFS sets out two separate steps, and both have to happen. You "
                "<strong>apply for medical benefits through the Department of Human "
                "Services (DHS)</strong>, and you <strong>obtain a needs screening "
                "through the Department on Aging (DoA) or DHS</strong>. One is the "
                "financial side of eligibility; the other confirms the person actually "
                "needs the level of care being paid for. HFS points applicants to its "
                "HFS 3191 brochure for the detailed eligibility steps.</p>",
                "<p>This is a state process run by caseworkers, not an online form you "
                "fill in once and forget. Expect to provide income and asset "
                "documentation, and expect a caseworker, not a website, to tell you "
                "exactly what is required in your parent's case.</p>",
                "<p>Do not wait to apply. HFS says retroactive coverage lets medical "
                "care be paid for up to a certain amount of time before the application "
                "date, and that &ldquo;Effective January 1, 2027, retroactive coverage "
                "will be decreased from 3 months to 2 months for all Illinois Medicaid "
                "customers.&rdquo; If your parent is already in a nursing home while "
                "the application is decided, see "
                '<a href="/guides/illinois-medicaid-pending-nursing-home/">My parent is '
                "in an Illinois nursing home and Medicaid is still pending. What happens "
                "now?</a></p>",
            ]),
            ("What &ldquo;spend-down&rdquo; actually means", [
                "<p>Spend-down exists for people who would otherwise be turned away for "
                "having too much income or too many assets. HFS describes it this way: "
                "&ldquo;Spenddown works a little like an insurance deductible.&rdquo; "
                "Each month, you are responsible for the cost of medical care up to a "
                "set amount, based on your income and assets, before Medicaid coverage "
                "for that month applies.</p>",
                "<p>You do not necessarily have to pay that amount out of pocket in "
                "cash. HFS says a person can meet the monthly spenddown by showing a DHS "
                "caseworker <strong>unpaid medical bills</strong> &mdash; the bills "
                "themselves count toward the figure. Some recipients can also use "
                "&ldquo;pay-in&rdquo; spenddown, paying the amount directly to HFS "
                "instead of submitting bills; HFS describes this option as available to "
                "people enrolled in spenddown who are aged, blind, or have a disability "
                "and live in the community.</p>",
                "<p>HFS lists bills for nursing home services among the medical "
                "expenses that count toward spenddown. How spenddown and your "
                "parent's own income apply to a nursing home stay is worked out by "
                "the DHS caseworker; ask before assuming the facility's bill settles "
                "it.</p>",
            ]),
            ("Protecting a spouse who stays at home", [
                "<p>Federal and state rules exist specifically so that one spouse "
                "entering a nursing home does not force the other into poverty. Illinois "
                "HFS publishes updated dollar figures for this every year, and for 2026, "
                "effective 1 January 2026, it sets two of them.</p>",
                "<p><strong>Neither figure is an amount anyone is promised.</strong> "
                "Both are ceilings. HFS calls each one a <em>standard</em> and a "
                "<em>maximum</em>, and in both cases the amount that actually applies to "
                "a particular couple is worked out by subtracting what the at-home "
                "spouse already has.</p>",
                "<p>The <strong>Community Spouse Resource Allowance</strong> standard is "
                "<strong>" + F["csra_2026"] + "</strong>. HFS describes it as the "
                "maximum amount of resources a resident may transfer to a community "
                "spouse, or to another for that spouse's sole benefit, and states that "
                "<q>the actual amount a resident may transfer is determined by deducting "
                "nonexempt resources of the community spouse from the standard</q>. So a "
                "spouse who already holds countable resources of their own can transfer "
                "less than " + F["csra_2026"] + " &mdash; possibly much less.</p>",
                "<p>The <strong>Community Spouse Maintenance Needs Allowance</strong> "
                "standard is <strong>" + F["csmna_2026"] + " a month</strong>. HFS "
                "describes it as the maximum monthly income a resident may give to a "
                "community spouse, and states that <q>the actual amount a resident may "
                "give is determined by deducting any gross income of the community "
                "spouse from the standard</q>. A spouse with their own pension or Social "
                "Security therefore receives the difference, not the full "
                + F["csmna_2026"] + ".</p>",
                "<p>This guide deliberately does not do that subtraction for you. It "
                "depends on which of a household's resources and income the state counts "
                "and which it exempts, and that determination belongs to the DHS "
                "caseworker, not to a website.</p>",
                "<p>Both standards change every year, and HFS reissues the notice each "
                "time. Do not rely on a figure copied from any article, including this "
                "one, once a year has passed &mdash; check the current HFS notice or ask "
                "the DHS caseworker handling the case. One exception, in HFS's "
                "words: &ldquo;The CSRA determination only occurs once.&rdquo; If it "
                "was already determined at application, the amount is not updated "
                "when the standard rises.</p>",
            ]),
            ("The personal needs allowance", [
                "<p>Illinois law sets a monthly personal needs allowance for Medicaid "
                "nursing facility residents &mdash; a small amount of their own income "
                "protected for personal spending rather than put toward the cost of "
                "care. An HFS provider notice of 25 January 2024 states that, effective "
                "1 January 2024, the Personal Needs Allowance increased &ldquo;from $30 "
                "per month to $60 per month for nursing home residents who reside in a "
                "nursing facility licensed under the Nursing Home Care Act and who are "
                "determined to be eligible for Medical Assistance.&rdquo; Ask the "
                "nursing facility's business office or the DHS caseworker whether a "
                "later change applies before relying on that figure.</p>",
            ]),
            ("Where to go from here", [
                "<p>If the person you are helping is not yet in a facility and the "
                "question is whether they need to be, start with "
                '<a href="/guides/levels-of-senior-care-explained/">Assisted living, '
                "memory care, skilled nursing and rehabilitation &mdash; what is the "
                "difference?</a> If the question is what care costs before Medicaid "
                'enters the picture at all, see <a href="/guides/assisted-living-cost-illinois/">'
                "What assisted living actually costs in Evanston and Illinois</a> and "
                "Medicare's own limited role in "
                '<a href="/guides/does-medicare-pay-for-senior-care/">Does Medicare pay '
                "for senior care?</a></p>",
                "<p>If you are not sure which of those questions you are actually asking, "
                'the <a href="/">free six-question assessment</a> on this site walks '
                "through the specifics and shows the reasoning behind its answer. It "
                "asks for no name, no email and no phone number to see your results.</p>",
            ]),
        ],
    },

    {
        "slug": "illinois-care-facility-complaint",
        "after_section": {"Where this fits with the rest of this site": TOUR_CHECKLIST + TOUR_ASK},
        "bridge": ("Some concerns are a problem with the care being given. Others are a "
               "sign the setting itself no longer matches what your parent needs. "
               "Those two look alike from the outside."),
        "reviewed": "2026-11-25",
        "listed": "2026-10-23",
        "title": "How to Report a Problem at an Illinois Nursing Home or Assisted Living",
        "h1": "How to report a problem at an Illinois care facility",
        "desc": ("A concern about an Illinois nursing home or assisted living has two "
                 "channels: an advocate who works it with you, a regulator who "
                 "investigates. Which to call."),
        "intent": "how-to / advocacy",
        "answer": ("Two different state contacts, for two different jobs. The "
                   "<strong>Long-Term Care Ombudsman Program</strong>, run by the Illinois "
                   "Department on Aging, is a free, confidential, resident-directed "
                   "advocate &mdash; call the Senior HelpLine at <strong>1-800-252-8966 "
                   "(711 TRS)</strong>. The <strong>Illinois Department of Public Health's "
                   "Central Complaint Registry</strong> is the state regulator that "
                   "investigates facilities &mdash; call <strong>800-252-4343</strong>, "
                   "Monday&ndash;Friday 8:30 a.m. to 4:30 p.m. You do not have to choose "
                   "just one."),
        "sources": srcs("idoa_ombudsman", "idoa_ombudsman_contact", "idph_ccr", "idph_ccr_form", "hfs_slf", "idoa_aps_program"),
        "body": [
            ("Two kinds of help, and when to use each", [
                "<p>Families searching for how to complain about a care community "
                "usually find one of two very different state contacts, and the "
                "difference matters. One is an <strong>advocate</strong> who works for "
                "the resident and tries to resolve the problem informally. The other is "
                "a <strong>regulator</strong> who investigates and can act against the "
                "facility's licence. Neither replaces the other, and you can use both at "
                "once.</p>",
            ]),
            ("The Long-Term Care Ombudsman Program", [
                "<p>The Illinois Department on Aging describes its Long-Term Care "
                "Ombudsman Program as a &ldquo;resident-directed advocacy program,&rdquo; "
                "mandated by the federal Older Americans Act and the Illinois Act on "
                "Aging. Ombudsmen advocate for better care in Illinois long-term care "
                "facilities, help residents speak up for themselves, explain residents' "
                "rights, and investigate complaints to try to resolve them to the "
                "resident's satisfaction.</p>",
                "<p>Two things are worth knowing before you call. First, the program "
                "states plainly that its work is <em>directed by the resident</em> "
                "&mdash; it is not a service a family member sets in motion and then "
                "runs. Second, it keeps information confidential and will not disclose "
                "it without the individual's permission. The department's page lists "
                "current and former residents, their friends and relatives, facility "
                "staff, and anyone considering placement as people who may contact an "
                "ombudsman, and the service is free.</p>",
                "<p>To reach the program, call the Senior HelpLine at "
                "<strong>1-800-252-8966 (711 TRS)</strong> or email "
                "<strong>Aging.SLTCOProgram@illinois.gov</strong>. The department's "
                "contact page also lists direct numbers for the State Long-Term Care "
                "Ombudsman and deputy staff, but a family with a new concern should start "
                "with the HelpLine rather than guessing which named contact to use.</p>",
            ]),
            ("The Illinois Department of Public Health's Central Complaint Registry", [
                "<p>IDPH licenses and regulates health care facilities in Illinois, and "
                "its Central Complaint Registry is the channel for reporting a concern "
                "that may call for a state investigation rather than informal advocacy. "
                "The department's complaints page gives the hotline as "
                "<strong>800-252-4343</strong>, with hours of "
                "<strong>Monday&ndash;Friday 8:30 a.m. to 4:30 p.m.</strong></p>",
                "<p>The same page gives that number, for the department's Bureau of "
                "Long-Term Care, as the one to call to check the status of a long-term "
                "care complaint. For a written complaint, use IDPH's Health Care "
                "Facility Complaint Form, linked from that page: it lists &ldquo;nursing "
                "homes, skilled nursing homes, licensed facilities for individuals with "
                "intellectual disability, and assisted living facilities&rdquo; among the "
                "places it covers, and goes by fax to 217-524-8885, by e-mail to "
                "DPH.CCR@illinois.gov, or by mail to the Illinois Department of Public "
                "Health, Office of Health Care Regulation, Central Complaint Registry, "
                "525 W. Jefferson St., Ground Floor, Springfield, IL 62761-0001. The "
                "complaints page&rsquo;s own list of providers for complaints submitted "
                "through the site does not name nursing homes or assisted living, so "
                "for a care-facility concern use the phone line or the form.</p>",
                "<p>The form gives the hotline as &ldquo;Available 24 hours a day - 7 "
                "days per week,&rdquo; while the complaints page gives weekday hours, and "
                "the form adds: &ldquo;If a resident&rsquo;s immediate health and/or "
                "safety are at risk please call 800-252-4343 to speak with an IDPH "
                "representative.&rdquo; Forms sent after 4:30 p.m., it says, are not seen "
                "until the next business day.</p>",
                "<p>IDPH says your identity is not disclosed to the facility, and you "
                "may file anonymously or leave contact information to receive written "
                "notice of the outcome. Describing who, what, when, where and how gives "
                "investigators the most to work with.</p>",
            ]),
            ("If your parent is in a supportive living facility", [
                "<p>A supportive living facility under Illinois&rsquo;s Supportive "
                "Living Program has its own complaint line, run by the Department of "
                "Healthcare and Family Services rather than IDPH. The programme&rsquo;s "
                "resident fact sheet states: &ldquo;Complaints concerning a Supportive "
                "Living Program provider may be directed to the SLP complaint hotline: "
                "1-844-528-8444&rdquo;. "
                '<a href="/guides/illinois-supportive-living-program/">The Supportive '
                "Living Program guide</a> explains how these facilities differ from "
                "licensed assisted living.</p>",
            ]),
            ("The other number on the Ombudsman page", [
                "<p>The Ombudsman Program's own page also carries a navigation link "
                "reading &ldquo;Report Abuse: 1-866-800-1409.&rdquo; The Department on "
                "Aging's Adult Protective Services page identifies that number as "
                "&ldquo;the statewide, 24-hour Adult Protective Services Hotline,&rdquo; "
                "and Adult Protective Services covers adults living in the community, "
                "not residents of a care facility. For a parent who lives at home, see "
                '<a href="/guides/illinois-elder-abuse-reporting/">What to do about '
                "suspected elder abuse or neglect at home in Illinois</a>. For a concern "
                "inside a facility, use the two channels above.</p>",
            ]),
            ("If someone is in immediate danger", [
                "<p>None of the above is the right channel for an emergency. If a "
                "resident's life or safety is at risk right now, call 911 first and make "
                "the state reports afterward.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>Reporting a live concern is a different task from researching a "
                "community before you move in. For the latter, see "
                '<a href="/guides/check-illinois-inspection-records/">How to check an '
                "Illinois care community's inspection record</a>, which covers the public "
                "tools that publish a facility's inspection history before you need to "
                "report anything yourself.</p>",
            ]),
        ],
    },

    {
        "slug": "illinois-medicaid-estate-recovery",
        "after_section": {"Where this fits with the rest of this site": TOUR_CHECKLIST + TOUR_ASK},
        "bridge": ("Estate recovery is a question about money after the fact. It sits "
               "downstream of a more immediate one: what level of care your parent "
               "needs now."),
        "reviewed": "2026-11-30",
        # Joined the library on this date; re-read and corrected on the review date
        # above (accuracy audit, b73f29c, verified 26 Nov 2026). Keeps the
        # library-level dates where they were.
        "listed": "2026-10-24",
        "title": "Illinois Medicaid Estate Recovery: Is the House Safe?",
        "h1": "Will Illinois take my parent&rsquo;s house after Medicaid pays for care?",
        "desc": ("After a Medicaid recipient dies, Illinois can claim only against the "
                 "estate, never heirs' own money, and the first $25,000 is protected. "
                 "What it can reach."),
        "intent": "worry / paying for care",
        "answer": ("Not automatically, and never from your own pocket. Illinois HFS can "
                   "file a claim against a Medicaid recipient's <strong>estate</strong> "
                   "after death to recover what it paid for long-term care &mdash; "
                   "but it &ldquo;will never ask for more money than it paid for "
                   "services,&rdquo; it cannot touch the "
                   "<strong>first $25,000</strong> of any estate with a death on or "
                   "after 1 July 2022, and it does not pursue a claim at all while a "
                   "spouse, a child under 21, or a blind or disabled child of any age "
                   "survives. Heirs are "
                   "never required to pay a claim from their own money."),
        "sources": srcs("hfs_estate_guide", "hfs_estate_faq", "hfs_estate_liens",
                        "hfs_hardship_page", "hfs_hardship_app", "hfs_hardship_guide"),
        "body": [
            ("What estate recovery actually is", [
                "<p>Every state's Medicaid program is required to run an estate recovery "
                "program, and Illinois HFS describes why plainly: Medicaid is "
                "&ldquo;a State and Federally funded program,&rdquo; and after a "
                "recipient of long-term services and supports &mdash; care at home or in "
                "a long-term care facility &mdash; dies, the state asks their "
                "<strong>estate</strong> to repay what it spent. HFS's Bureau of "
                "Collections runs the program together with the Illinois Department of "
                "Human Services.</p>",
                "<p>One limit holds regardless of anything else: HFS states it "
                "&ldquo;will never ask for more money than it paid for services.&rdquo; "
                "A claim is always capped at what the state actually spent on that "
                "person's care &mdash; it is never a penalty, and it is never calculated "
                "any other way.</p>",
                "<p>The claim is against the <strong>estate</strong>, not against any "
                "living person. HFS is direct about this: family members &ldquo;are not "
                "required to pay from their own money.&rdquo; Nobody inherits a Medicaid "
                "bill.</p>",
            ]),
            ("The protections that apply automatically", [
                "<p>HFS lists several situations in which it will not seek recovery at "
                "all, without anyone having to ask:</p>",
                "<ul class=\"res__list\">"
                "<li>A <strong>surviving spouse</strong> is alive</li>"
                "<li>There is a <strong>child under 21</strong></li>"
                "<li>There is a <strong>child of any age</strong> who is blind or "
                "permanently and totally disabled under Social Security's rules</li>"
                "<li>The estate is worth <strong>$25,000 or less</strong></li>"
                "<li>Selling the property would <strong>cost more than it is "
                "worth</strong></li>"
                "<li>Recovery would cause the heirs <strong>undue hardship</strong></li>"
                "</ul>",
                "<p>On top of that list, a separate rule protects part of "
                "<em>every</em> estate, regardless of who survives. For deaths on or "
                "after <strong>1 July 2022</strong>, HFS will not collect against the "
                "first <strong>$25,000</strong> of estate value at all. HFS illustrates "
                "this with its own figures: a $40,000 estate exposes only the $15,000 "
                "above that threshold to a claim. If a claim is larger than the estate can "
                "cover, the unpaid balance simply stays open in case more assets turn up "
                "later &mdash; nobody is chased for the difference.</p>",
                "<p>Debts come out of the estate before a Medicaid claim does, too: HFS "
                "says funeral costs, legal costs and any mortgage on the home are paid "
                "first. And HFS does not offer instalments on what remains &mdash; "
                "its own FAQ states flatly, &ldquo;HFS does not allow payment "
                "plans.&rdquo;</p>",
            ]),
            ("What counts as the estate &mdash; and what does not", [
                "<p>HFS defines the estate as property &mdash; money, a house, other "
                "valuables &mdash; that a person leaves to heirs at death, which in "
                "practice means the <strong>probate</strong> estate. Anything that "
                "passes to a named beneficiary outside probate is outside the state's "
                "reach. HFS gives two examples directly: a life insurance policy that "
                "names who receives the payment, and a bank account that is payable on "
                "death to someone else. Its FAQ adds more of the same kind: IRAs, "
                "pension plans, jointly held accounts with survivorship rights, mutual "
                "funds and deferred compensation plans are generally outside the probate "
                "estate and outside a claim.</p>",
                "<p>Property anywhere counts, not just in Illinois &mdash; HFS says a "
                "claim can reach estate property regardless of location. And if the "
                "same person received Medicaid in more than one state, more than one "
                "state can file a claim; HFS says the probate court decides how the "
                "estate is divided between them.</p>",
            ]),
            ("Liens are a separate, narrower tool", [
                "<p>A <strong>lien</strong> is not the same thing as an estate claim. A "
                "lien attaches to real property &mdash; land and whatever is built on it "
                "&mdash; while someone is still alive, rather than after death. HFS "
                "describes two situations where one can be filed: cash assistance "
                "combined with medical assistance produces a lien equal to the cash "
                "assistance received, and people who receive AABD medical assistance "
                "only and live in a long-term care facility can face a lien, equal to "
                "all medical assistance paid before and during the stay, but only after "
                "<strong>120 consecutive calendar days</strong> in a medical institution. "
                "For that long-term care lien, no lien is filed if the home is occupied "
                "by a spouse, a child under 21, a child over 21 who is blind or disabled, "
                "or in some cases a sibling, and a lien is released if the resident is "
                "discharged home. For any lien, HFS says no action will be taken to "
                "enforce it when the person dies while one of those relatives lives in "
                "the home, and in that case &ldquo;No one will be asked to leave the "
                "property.&rdquo; HFS also says no action will be taken to force the "
                "sale of the property, and that if and when the property is sold, the "
                "lien is paid from the sale proceeds.</p>",
                "<p>A resident who receives medical assistance only and is notified of "
                "HFS's decision to file a lien after at least 120 consecutive calendar "
                "days in a medical institution can appeal it. HFS says to write a letter requesting a "
                "hearing or fill out an Appeal Request form (available at any local "
                "Department of Human Services office, where the caseworker will help), "
                "and to take or mail it to the local DHS office or the DHS Bureau of "
                "Administrative Hearings; an appeal can also be made by calling "
                "1-800-435-0774, Monday to Friday, 8:30 a.m. to 4:45 p.m.</p>",
                "<p>This tool has also been narrowed by law. HFS states that "
                "<strong>Public Act 102-1037</strong>, effective <strong>2 June "
                "2022</strong>, restricts the filing of <em>new</em> liens on real "
                "property as a collection method. Liens already filed before that date "
                "are still pursued &mdash; the change is forward-looking, not "
                "retroactive.</p>",
            ]),
            ("Will the home actually have to be sold?", [
                "<p>HFS says the state does not take physical possession of a home. But "
                "it is equally direct that the property &ldquo;may have to be sold in "
                "order to satisfy the HFS' claim&rdquo; once a claim is filed and no "
                "exemption applies. Heirs who want to keep the property can instead pay "
                "the claim from other funds. And as above, if selling would cost more "
                "than the property is worth, HFS will not pursue a sale at all.</p>",
            ]),
            ("The hardship waiver, and its 60-day deadline", [
                "<p>Heirs can ask HFS to waive a claim on grounds of undue hardship. Its "
                "guide gives examples of what that can look like: the property was a "
                "family business, farm or ranch that provided the heirs' main income for "
                "at least 12 months before death; paying the claim would mean the heirs "
                "need government financial help they do not currently need; or paying it "
                "would cause them to lose government help they currently receive. The "
                "application is available on the HFS site in six languages, and the "
                "heir must request the waiver and supply the proof HFS asks for.</p>",
                # Deadline (ESCG worker ACQ-317, 30 Nov 2026): HFS's own application and
                # its Short Guide state it; the earlier text said none could be found.
                "<p><strong>The deadline is short.</strong> HFS&rsquo;s "
                "Application for Hardship Waiver tells the applicant to return it "
                "with supporting documents &ldquo;no more than 60 calendar days "
                "from the date on the Notice of Right to Request Waiver or Estate "
                "Recovery accompanying this application,&rdquo; and says it "
                "&ldquo;will not be considered&rdquo; if the application or any "
                "supporting documentation is submitted later than that. If HFS "
                "asks for more information after a timely application, the "
                "documents &ldquo;must be returned within 45 calendar days from "
                "the date in which the information was requested.&rdquo; HFS&rsquo;s "
                "Short Guide for Completion adds that the decision comes by letter "
                "and, if the request is denied, &ldquo;the applicant has 60 "
                "calendar days to submit a written request for review of the "
                "denial.&rdquo; Each person asking for hardship consideration "
                "sends a separate application. Count the days from the date on "
                "the notice, not from the day it arrived.</p>",
                "<p>Who can ask: HFS&rsquo;s Short Guide says &ldquo;A hardship "
                "applicant cannot qualify for a hardship waiver if they are not an "
                "heir or legatee (named in the Will),&rdquo; and that &ldquo;An "
                "undue hardship does not exist solely because recovery would "
                "prevent applicants from receiving an inheritance.&rdquo; For the "
                "family-business ground it adds that the property must produce "
                "&ldquo;50% or more of their livelihood.&rdquo;</p>",
                "<p>Where to send it: HFS&rsquo;s Hardship Waiver page says the "
                "application, the supporting documents and any written request "
                "for review of a denial can be submitted through its secure "
                "Information Portal or mailed to the Illinois Department of "
                "Healthcare and Family Services, Bureau of Collections &ndash; "
                "Technical Recovery Section, P.O. Box 19174, Springfield, Illinois "
                "62794-9174. To ask for more time to send documents HFS requested, "
                "contact that office: the application gives 217-785-8711, while "
                "the Short Guide and the Hardship Waiver page give 217-785-2711, "
                "so if one does not answer, try the other. An elder law attorney "
                "can also help with the proof HFS asks for.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>Estate recovery is a question about what happens <em>after</em> "
                "Medicaid has already been paying for care, not about whether it will. "
                "For how Illinois Medicaid qualifies someone for long-term care in the "
                "first place, including what &ldquo;spend-down&rdquo; means, see "
                '<a href="/guides/illinois-medicaid-long-term-care/">How Illinois '
                "Medicaid pays for long-term care, and what spend-down means</a>.</p>",
                "<p>If you are still working out which level of care your parent "
                'actually needs, the <a href="/">free six-question assessment</a> on '
                "this site walks through that question and shows its reasoning. It asks "
                "for no name, no email and no phone number, and your answers never leave "
                "your device.</p>",
            ]),
        ],
    },

    {
        "slug": "medicare-hospice-benefit-explained",
        "bridge": ("Hospice rules say what is covered once a doctor certifies six months "
               "or less to live. They say nothing about which kind of care your parent "
               "needs before that point is reached."),
        "reviewed": "2026-11-26",
        "listed": "2026-10-25",
        "title": "Does Medicare Pay for Hospice Care at Home?",
        "h1": "Does Medicare pay for hospice care at home?",
        "desc": ("Your parent pays " + F["hospice_zero"] + " for covered care from a "
                 "Medicare-approved hospice once a doctor certifies six months or less "
                 "to live and comfort care is chosen over a cure."),
        "intent": "coverage question",
        "answer": ("<strong>Yes, for the hospice benefit itself.</strong> Your parent pays "
                   "<strong>" + F["hospice_zero"] + "</strong> for covered hospice care "
                   "from a Medicare-approved hospice provider once a hospice doctor and your parent&rsquo;s own doctor (if they have "
                   "one) certify a life expectancy of six months or less, and your parent "
                   "chooses comfort care instead of treatment to cure the illness. You may "
                   "still pay <strong>up to " + F["hospice_rx_copay"] + "</strong> per "
                   "prescription for pain and symptom drugs, and <strong>" +
                   F["hospice_respite_coins"] + "</strong> coinsurance for a short inpatient "
                   "respite stay. What Medicare does not pay is room and board if your parent "
                   "lives in a facility (a short inpatient or respite stay the hospice team "
                   "arranges is the exception), or anything meant to cure the terminal "
                   "illness."),
        "sources": srcs("mhospice", "mcosts"),
        "body": [
            ("What the hospice benefit actually pays for", [
                "<p>Medicare describes hospice as &ldquo;end-of-life care for people with "
                "illnesses that can&rsquo;t be cured&rdquo;, delivered under Part A. It is "
                "not a different, better version of regular treatment &mdash; it is a "
                "different goal. Once your parent elects hospice, the aim shifts from "
                "curing the terminal illness to managing pain and symptoms and being "
                "comfortable.</p>",
                "<p>For <strong>covered</strong> hospice care from a Medicare-approved "
                "hospice provider, your parent pays <strong>" + F["hospice_zero"] +
                "</strong>. That is the headline figure, and it is real &mdash; but "
                "&ldquo;covered hospice care&rdquo; is a narrower category than most "
                "families assume, and the next two sections set out exactly where its "
                "edges are.</p>",
            ]),
            ("The four things that must all be true", [
                "<p>Medicare lists conditions for electing the hospice benefit, and all of "
                "them have to hold:</p>",
                "<ul class=\"res__list\">"
                "<li>Your parent has <strong>Medicare Part A</strong></li>"
                "<li>A <strong>hospice doctor and your parent&rsquo;s own doctor</strong> "
                "(if they have one) certify a life expectancy of <strong>six months or "
                "less</strong> if the illness runs its normal course</li>"
                "<li>Your parent <strong>accepts comfort care</strong> &mdash; palliative "
                "care for the terminal illness &mdash; instead of care intended to cure "
                "it</li>"
                "<li>Your parent <strong>signs a Hospice Election Statement</strong>, "
                "which must be completed before any hospice services begin</li></ul>",
                "<p>Six months is not a deadline on the care itself. If your parent is "
                "still alive after six months, hospice continues as long as the hospice "
                "medical director or hospice doctor recertifies that your parent is still "
                "terminally ill, after a face-to-face meeting with the hospice doctor or "
                "hospice nurse practitioner. People do come off hospice &mdash; because they improve, or "
                "because they or their family decide to go back to curative treatment "
                "&mdash; and electing hospice does not forfeit that choice.</p>",
            ]),
            ("What stops being covered the moment hospice starts", [
                "<p>Electing hospice changes what Medicare will pay for related to the "
                "terminal illness. Medicare states plainly that once the hospice benefit "
                "starts, it will not cover any of the following for that illness unless "
                "the hospice team arranges it:</p>",
                "<ul class=\"res__list\">"
                "<li>Treatment intended to <strong>cure</strong> the terminal illness</li>"
                "<li>Prescription drugs meant to cure it, rather than to control pain or "
                "symptoms</li>"
                "<li>Care from a provider that was not arranged by the hospice team</li>"
                "<li><strong>Room and board</strong> &mdash; at home, in a nursing home, or "
                "in an inpatient hospice facility</li>"
                "<li>Hospital outpatient or inpatient care, or ambulance transport, unless "
                "the hospice team arranges it or it is unrelated to the terminal "
                "illness</li></ul>",
                "<p>That last condition cuts both ways. A health problem that has nothing "
                "to do with the terminal diagnosis is still covered under Medicare&rsquo;s "
                "ordinary rules, with its ordinary deductibles and coinsurance. Hospice "
                "replaces coverage for the terminal illness; it does not replace Medicare "
                "for everything else. Before any service outside what the hospice team has "
                "arranged, ask the hospice team first &mdash; Medicare is explicit that it "
                "will not pay for it otherwise.</p>",
                "<p><strong>If your parent is in a Medicare Advantage Plan</strong> or "
                "another Medicare health plan, Medicare says Original Medicare will cover "
                "everything related to the terminal illness once the hospice benefit "
                "starts, even if your parent stays in the plan. The plan must help your "
                "parent find a Medicare-approved hospice provider in the area, and it can "
                "still cover services that are not part of the terminal illness and "
                "related conditions. Your parent can stay in the plan as long as they keep "
                "paying its premiums, and what they pay for those other services depends "
                "on the plan and on following its coverage rules, such as using "
                "in-network providers.</p>",
            ]),
            ("What it costs", [
                "<p>Four cost lines, all from Medicare&rsquo;s own cost pages for the "
                "current year:</p>",
                "<ul class=\"res__list\">"
                "<li><strong>Covered hospice care itself:</strong> " + F["hospice_zero"] +
                "</li>"
                "<li><strong>Prescription drugs for pain and symptom control:</strong> a "
                "copayment of up to " + F["hospice_rx_copay"] + " per prescription</li>"
                "<li><strong>Inpatient respite care</strong> &mdash; a short stay that "
                "gives a family caregiver a break: <strong>" +
                F["hospice_respite_coins"] + "</strong> of the Medicare-approved amount"
                "</li>"
                "<li><strong>Room and board</strong> in a facility: not paid by the "
                "hospice benefit, except that Medicare covers the stay when the hospice "
                "team arranges short-term inpatient or respite care</li></ul>",
                "<p><strong>There is a ceiling on the respite copayment.</strong> "
                "Medicare states that for inpatient respite care, <q>your copayment "
                "can&rsquo;t be more than the inpatient deductible amount</q>. The Part A "
                "inpatient hospital deductible is <strong>" + F["partA_deductible"] +
                "</strong> for each benefit period, so that is the most 5% can add up to "
                "&mdash; not a figure most respite stays will come near, but a real limit "
                "rather than an open bill.</p>",
                "<p><strong>A figure this guide will not publish.</strong> Secondary sites "
                "describe the respite coinsurance as capped at a specific dollar amount "
                "<em>per day</em>. That is a different claim from the limit above, and the "
                "Medicare page this guide read states no daily figure, so none appears "
                "here. Ask the hospice provider what a respite stay will actually cost "
                "before agreeing to one.</p>",
            ]),
            ("Where care happens, and how long it can continue", [
                "<p>Hospice is a service, not a building. Medicare says it is usually "
                "provided at home or wherever your parent already lives &mdash; including "
                "an assisted living or nursing home &mdash; and that inpatient hospice "
                "facilities are available when certain conditions are met. The same idea "
                "applies here as with a skilled nursing stay: it is not the address that "
                "decides what is covered, it is whether the hospice benefit has been "
                "elected and the services were arranged by the hospice team.</p>",
                "<p>Benefit periods run in a fixed pattern: two 90-day periods, then an "
                "unlimited number of 60-day periods, with recertification required before "
                "each one past the first six months. Your parent can also change which "
                "hospice provider they use once per benefit period.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>Hospice answers a different question from the one in "
                '<a href="/guides/does-medicare-pay-for-senior-care/">Does Medicare pay '
                "for assisted living or nursing home care?</a> That guide covers short-term "
                "<em>skilled</em> care aimed at recovery after a hospital stay. Hospice is "
                "for when the goal has shifted from recovery to comfort, and it can be "
                "elected in any of the settings "
                '<a href="/guides/levels-of-senior-care-explained/">that guide to the '
                "levels of care</a> describes.</p>",
                "<p>If the question in your family right now is not yet about hospice, but "
                'about which level of care your parent needs, the <a href="/">free '
                "six-question assessment</a> on this site walks through that question and "
                "shows its reasoning. It asks for no name, no email and no phone number, "
                "and your answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "independent-living-evanston",
        "bridge": ("Independent living is the one option on this site that is not "
                   "care. That makes it the easiest to choose, and the easiest to "
                   "choose too late."),
        # 2026-11-06, owner's request: more useful for Evanston families
        # considering a move, and the optional tour inquiry easy to find
        # without the assessment. Adds an Evanston section (what three listing
        # sites showed on 6 November, local transport and housing help) and
        # two plain tour links, one under the short answer and one after the
        # visiting advice; the fork keeps the full explanation. No community
        # is named or ranked. Title and H1 unchanged (D-009).
        "reviewed": "2026-11-06",
        "listed": "2026-10-26",
        "title": "Independent Living in Evanston and the North Shore, Explained",
        "h1": "Independent living in Evanston and the North Shore, explained",
        "desc": ("Independent living is housing with services, not care. What the "
                 "monthly fee covers, what Evanston listing sites leave out, and "
                 "local transport and housing help."),
        # Owner, 2026-11-06 (D-024): a clear button under the short answer,
        # with a concise employment disclosure. It uses the existing dark
        # button; the gold "one action colour" stays with the assessment, and
        # the link is the existing tour pathway, so consent is unchanged.
        "after_answer": (
            '<div class="tour-cta">'
            '<p><a class="btn btn--dark" href="/?tour=independent#plan-visit">'
            # Non-breaking spaces keep the name together if the label wraps
            # on a narrow phone: "Request a / Westminster Place Tour".
            'Request a Westminster&nbsp;Place&nbsp;Tour</a></p>'
            '<p class="tour-cta__note">No assessment needed. The person who runs '
            'this guide works at Westminster Place. <a href="#two-ways">How a '
            'request is handled</a>.</p>'
            '</div>'),
        # The listing-website figures in "Looking in Evanston" were read from
        # those websites, which this guide deliberately does not link to, so
        # the sources footnote says so rather than claim every figure came
        # from the list above.
        "figures_except": ("the listing-website figures under &ldquo;Looking in "
                           "Evanston&rdquo;, which were read from those websites "
                           "the same day"),
        # The tour line's "how a request is handled" link lands here.
        "section_ids": {"Two ways to go from here": "two-ways"},
        "after_section": {"Visiting, and what a brochure cannot tell you": TOUR_CHECKLIST},
        "intent": "lifestyle question",
        "answer": ("<strong>Independent living is housing with services, not "
                   "care.</strong> A private apartment, cottage or townhouse, with "
                   "some combination of meals, housekeeping, grounds and transport "
                   "folded into one monthly fee. Generally <strong>no hands-on help "
                   "with bathing or dressing, and generally no nursing staff on the "
                   "floor</strong>. Nobody has to need anything to move in, which is "
                   "the point: most people who do it are well, and they do it while "
                   "they still get to choose."),
        # 2026-11-06: "mcosts" replaced by Medicare's long-term care page,
        # which is the one that says Medicare does not pay for it.
        "sources": srcs("idph_al_div", "medicare_ltc", "carescout", "nita_fares",
                        "evanston_access", "hacc_evanston", "hacc_waitlist_2021", "hacc_home"),
        "body": [
            ("What you are actually buying", [
                "<p>Three things, and it helps to price them separately.</p>"
                '<ul class="res__list">'
                "<li><strong>The home.</strong> An apartment, cottage or townhouse "
                "you live in on your own terms.</li>"
                "<li><strong>The work you stop doing.</strong> Cooking, cleaning, "
                "the roof, the gutters, the lawn, the snow, the driving. For most "
                "people this is the real purchase.</li>"
                "<li><strong>The people.</strong> A dining room, a calendar, and "
                "neighbours on the other side of the door. Easy to dismiss from a "
                "brochure, and the thing residents mention first.</li></ul>",
                "<p>What you are <em>not</em> buying is care. If someone needs help "
                "getting dressed, or medications handed to them, or a nurse within "
                "reach, independent living is the wrong setting, and a good "
                "community will say so rather than take the deposit.</p>"
            ]),
            ("How it differs from assisted living, in one line", [
                "<p>Assisted living is a <strong>licensed category in "
                "Illinois</strong>. Independent living is not.</p>",
                "<p>The Illinois Department of Public Health runs a Division of "
                "Assisted Living which, in its own words, &ldquo;is responsible for "
                "all state licensure and survey processes for Assisted Living and "
                "Shared Housing establishments&rdquo;, and has licensed them since "
                "July 2002, under regulations adopted in December 2001. IDPH "
                "publishes the list of licensed establishments.</p>",
                "<p><strong>Independent living does not appear on that licence list, "
                "and this guide found no state care-licence category for it in "
                "Illinois.</strong> That is not a loophole and not a warning &mdash; "
                "it follows from no personal care being provided. It does mean the "
                "state inspection records that exist for assisted living and nursing "
                "facilities do not exist in the same form here, so the usual way of "
                "checking a care community does not apply. Ask any community exactly "
                "what it is licensed as, and for which parts of its campus.</p>"
            ]),
            ("What it costs, and the figure this guide will not give you", [
                "<p>The CareScout Cost of Care Survey is the source this site uses "
                "for Illinois senior-living costs. It reports a statewide median for "
                "assisted living of <strong>" + F["al_median"] + " a month</strong>. "
                "<strong>It reports no Illinois median for independent "
                "living.</strong></p>",
                "<p>So there is no honest statewide number to print, and this guide "
                "will not invent one. Anyone quoting a precise Illinois "
                "independent-living average is working from something other than "
                "that survey.</p>",
                "<p>What moves the price is the shape of the contract. Ask for a "
                "<strong>written fee schedule</strong> that separates four things:</p>"
                '<ul class="res__list">'
                "<li>Any entrance fee or deposit &mdash; and exactly what is "
                "refundable, to whom, and when.</li>"
                "<li>The monthly fee, and which services sit inside it.</li>"
                "<li>What is billed on top: a second meal, a guest room, parking, "
                "transport beyond a set radius.</li>"
                "<li>How the monthly fee moved in each of the last five years. Ask "
                "for the history, not the policy.</li></ul>",
                "<p><strong>Medicare pays none of this.</strong> Medicare is health "
                "insurance; independent living is housing. Medicare does not pay "
                "for assisted living either. The everyday personal help it provides "
                "is long-term care, and Medicare doesn&rsquo;t pay for long-term "
                "care.</p>"
            ]),
            ("Two ways to go from here", [
                "<p>Neither is required to finish reading. One asks for "
                "nothing at all; the other asks how to reach you.</p>"
                '<div class="fork">'
                '<a class="fork__opt" href="/?from=il-guide#assessment">'
                '<span class="fork__h">Help me explore my options</span>'
                '<span class="fork__p">Six questions, about two minutes. It '
                'suggests which level of living fits and explains why. No '
                'name, no email, no phone number, and your answers never '
                'leave your device.</span></a>'
                '<a class="fork__opt" href="/?tour=independent#plan-visit">'
                '<span class="fork__h">I&rsquo;d like to explore a tour of '
                'Westminster Place</span>'
                '<span class="fork__p">Skip the questions entirely. This one '
                'asks for your name and one way to reach you, and sends '
                'nothing until you tick the box. It reaches the person who '
                'runs this guide, who reads every one himself. He works at '
                'Westminster Place and may pass your details to them to '
                'arrange a tour.</span></a>'
                '</div>',
            ]),
            ("Who it tends to suit", [
                "<p>There is no eligibility test to pass. Communities set their own "
                "minimum age and financial requirements, and some run a health "
                "screen to confirm a person does not need more care than the "
                "community is licensed to give. Those are the community&rsquo;s "
                "rules, not the state&rsquo;s.</p>",
                "<p>In practice it suits someone managing fine who has started "
                "resenting the building they live in &mdash; the maintenance, the "
                "stairs, the winter. If the honest answer to &ldquo;why now&rdquo; "
                "is the house rather than the health, this is the category that "
                "answers it.</p>",
                "<p>It also suits planning ahead. Many Evanston and North Shore "
                "campuses have assisted living and skilled nursing on the same site, "
                "which makes one question matter more than any amenity: "
                "<strong>what happens if care needs change?</strong> Ask whether a "
                "resident can stay, what triggers a move, who decides, whether a "
                "place in the care building is held for residents or waitlisted, and "
                "what the fee becomes. Get the answer in writing.</p>"
            ]),
            ("Looking in Evanston: what the lists leave out", [
                "<p>Search for independent living in Evanston and listing websites "
                "come up alongside the communities themselves. This guide checked "
                "three of them on 6 November 2026.</p>",
                '<ul class="res__list">'
                "<li><strong>Most of a list may not be in Evanston.</strong> One "
                "site said Evanston offers 22 independent living communities; of "
                "the 20 on its first page, two had Evanston addresses. Another "
                "promised the &ldquo;10 best&rdquo; in Evanston, and its own count "
                "of 41 included 37 elsewhere. The third listed four in Evanston and "
                "showed 20 more separately as nearby. Check the street address of "
                "anything on a list.</li>"
                "<li><strong>The phone number may not be the community&rsquo;s."
                "</strong> On one site, every community showed the same phone "
                "number, so it cannot be each community&rsquo;s own line. The other "
                "two gave no number for any community, only the site&rsquo;s own. "
                "To reach a community, use the number on its own website.</li>"
                "<li><strong>No price came with a method.</strong> One site gave an "
                "Evanston &ldquo;average&rdquo;, another a starting price for each "
                "community, and the third no price at all. Neither the average nor "
                "the starting prices came with an explanation on the page of how "
                "they were worked out. Ask each community for the written fee "
                "schedule described above.</li>"
                "<li><strong>No list can be complete.</strong> This guide found no "
                "state licence for independent living as such, so no state register "
                "lists every community.</li></ul>",
                "<p>Two kinds of local help are worth knowing about before a "
                "move.</p>"
                '<ul class="res__list">'
                "<li><strong>Getting around without the car.</strong> Riders 65 or "
                "older can get a reduced-fare permit for CTA, Metra and Pace from "
                "the Northern Illinois Transit Authority, formerly the RTA. Those "
                "enrolled in the state&rsquo;s Benefit Access program can ride free "
                "instead, after applying to the authority&rsquo;s Ride Free "
                "program. In Evanston, the City&rsquo;s Access Evanston program, "
                "for residents of the 60201 and 60202 zip codes, helps residents 65 "
                "or older, or over 18 with a disability. For its transportation help, "
                "income must be $35,000 or less for a one-person household; the "
                "City&rsquo;s page gives no figure for a larger household. Members choose between taxi coupons that cost $5 each, one "
                "per one-way ride within Evanston, and a transportation debit card. "
                "The City "
                "matches money loaded onto the card, up to a monthly limit. "
                "Applications are available at the Levy Senior Center and the "
                "City&rsquo;s other community centers.</li>"
                "<li><strong>If market-rate independent living is out of reach."
                "</strong> The Housing Authority of Cook County subsidizes rent in "
                "an income-restricted building in Evanston for people 62 or older on "
                "very low incomes. In the units it subsidizes, the resident pays 30% "
                "of their income toward rent and the Housing Authority pays the "
                "rest. When its waitlist for that building opened in October 2021, "
                "it took applications online only, from the morning of 13 October "
                "to the afternoon of 15 October. On 29 November 2026 the "
                "building&rsquo;s page showed no available units. The Housing "
                "Authority says its properties&rsquo; waitlists open periodically, "
                "and its website lets you sign up for waitlist alerts.</li></ul>",
            ]),
            ("Visiting, and what a brochure cannot tell you", [
                "<p>Go at a mealtime rather than a scheduled tour slot. The dining "
                "room answers more than the model apartment does.</p>"
                '<ul class="res__list">'
                "<li>Ask two residents whether they chose this or were moved here. "
                "The answers differ, and the difference is the culture.</li>"
                "<li>Check whether the activity calendar on the wall matches what is "
                "actually happening that afternoon.</li>"
                "<li>Notice whether anyone is eating alone, and whether anyone does "
                "anything about it.</li>"
                "<li>Ask what last year&rsquo;s turnover was, and where people "
                "went.</li></ul>",
                "<p>Visiting before you need to is the cheapest version of this "
                "decision. Nothing obliges anyone to move.</p>",
                "<p>If one of those visits is to Westminster Place, where the person "
                "who runs this guide works, you can "
                '<a href="/?tour=independent#plan-visit">ask about a tour</a> '
                "without the six questions.</p>"
            ]),
            ("Where this fits with the rest of this site", [
                "<p>If the question is whether someone needs help rather than wants "
                "less house, start with "
                "<a href=\"/guides/levels-of-senior-care-explained/\">the levels of "
                "care explained</a>. If the question is cost, "
                "<a href=\"/guides/assisted-living-cost-illinois/\">what assisted "
                "living actually costs in Illinois</a> carries the figures this page "
                "deliberately does not. For a veteran or surviving spouse who gets "
                "a VA pension, "
                "<a href=\"/guides/va-aid-and-attendance-benefit/\">VA Aid and "
                "Attendance</a> raises that pension for someone who needs help with "
                "daily activities such as bathing or dressing, or meets one of "
                "VA&rsquo;s other conditions. Living in a nursing home is not "
                "required.</p>",
                "<p>If a community asks for an entrance fee, "
                '<a href="/guides/illinois-life-plan-contracts/">Life Plan contracts '
                "and entrance fees in Illinois</a> explains what Illinois&rsquo; life "
                "care law requires, including the 14-day right to cancel and the "
                "refund notice. How an entrance fee interacts with Medicaid "
                "eligibility later is not answered on this site &mdash; ask a lawyer "
                "who practises elder law in Illinois before signing anything carrying "
                "an entrance fee.</p>"
            ])
        ]
    },
    {
        "slug": "va-aid-and-attendance-benefit",
        "bridge": ("Qualifying for a VA pension tells you that your parent can get help "
               "paying for care. It does not tell you which level of care their health "
               "actually calls for."),
        "reviewed": "2026-10-29",
        "title": "Does the VA Pay for Senior Care? Aid and Attendance, Explained",
        "h1": "Does the VA pay for senior care? Aid and Attendance, explained",
        "desc": ("A wartime veteran with no dependents can get at most "
                 + F["va_mapr_aa_single"] + " a year with Aid and Attendance &mdash; the "
                 "whole pension at that rate, less their income. Who qualifies."),
        "intent": "benefits question",
        "answer": ("<strong>Yes, for veterans and some surviving spouses who already "
                   "qualify for a VA pension.</strong> Aid and Attendance and Housebound "
                   "are not stand-alone benefits &mdash; they are increased monthly rates "
                   "added to the <strong>Veterans Pension</strong>, or to a surviving "
                   "spouse&rsquo;s <strong>Survivors Pension</strong>, for someone who "
                   "needs help with daily activities, is bedridden, is a nursing home "
                   "patient because of a disability, or has severely limited eyesight. "
                   "The published figure is a <strong>maximum annual rate for the whole "
                   "pension at that level</strong> &mdash; not an amount paid on top of "
                   "the pension, and not a flat cheque: VA pays the difference between "
                   "that ceiling and the person&rsquo;s own countable income, so this "
                   "guide will not calculate what any one family would actually "
                   "receive."),
        "sources": srcs("va_aa", "va_elig", "va_rates", "va_survivors",
                        "va_survivors_rates", "va_apply", "va_90"),
        "body": [
            ("What Aid and Attendance and Housebound actually are", [
                "<p>Many Evanston families have a veteran parent and no idea this exists, "
                "because VA.gov describes Aid and Attendance and Housebound as something "
                "you can only get <q>if you get a VA pension</q> &mdash; they sit on top "
                "of a pension, rather than standing on their own. Mixing the two up with "
                "the base pension is the most common way a real benefit gets missed.</p>",
                "<p>VA pays the <strong>Aid and Attendance</strong> rate to someone who "
                "meets at least one of these, quoted directly from VA.gov:</p>",
                "<ul class=\"res__list\">"
                "<li>&ldquo;You need another person to help you perform daily activities, "
                "like bathing, feeding, and dressing&rdquo;</li>"
                "<li>&ldquo;You have to stay in bed&mdash;or spend a large portion of the "
                "day in bed&mdash;because of illness&rdquo;</li>"
                "<li>&ldquo;You&rsquo;re a patient in a nursing home due to the loss of "
                "mental or physical abilities related to a disability&rdquo;</li>"
                "<li>&ldquo;Your eyesight is limited (even with glasses or contact lenses "
                "you have only 5/200 or less in both eyes; or concentric contraction of "
                "the visual field to 5 degrees or less)&rdquo;</li></ul>",
                "<p>The <strong>Housebound</strong> rate is separate: it is for someone "
                "who, in VA.gov&rsquo;s words, will &ldquo;spend most of your time in "
                "your home because of a permanent disability (a disability that "
                "doesn&rsquo;t go away).&rdquo; VA.gov is explicit that a person cannot receive both "
                "at the same time &mdash; it is one increased rate or the other, never "
                "both stacked together.</p>",
            ]),
            ("Who qualifies for the pension underneath it", [
                "<p>Before either add-on can apply, the veteran has to qualify for the "
                "Veterans Pension itself. Two things must both be true. The first is "
                "the discharge, and the bar is lower than most families assume: VA.gov "
                "requires only that the veteran &ldquo;didn&rsquo;t receive a "
                "dishonorable discharge&rdquo; &mdash; <strong>not</strong> that the "
                "discharge was honourable. An other-than-honorable or bad-conduct "
                "discharge may still make a claim ineligible, and VA.gov describes two "
                "routes in that case: asking for a discharge upgrade, or requesting a "
                "Character of Discharge review. Do not rule a parent out because the "
                "paperwork does not say &ldquo;honorable.&rdquo; The second is income "
                "and net worth within limits Congress sets.</p>",
                "<p>The service record then has to clear <strong>one</strong> of three "
                "bars, and which one depends on when active duty began:</p>"
                "<ul class=\"res__list\">"
                "<li><strong>Started before 8 September 1980:</strong> at least 90 days "
                "of active duty, with at least one day during a wartime period.</li>"
                "<li><strong>Enlisted, started after 7 September 1980:</strong> at least "
                "24 months, or the full period ordered, with at least one wartime "
                "day.</li>"
                "<li><strong>An officer who started after 16 October 1981:</strong> had "
                "not previously served at least 24 months on active duty.</li></ul>",
                "<p>The wartime periods VA recognises include:</p>"
                "<ul class=\"res__list\">"
                "<li>World War II &mdash; 7 December 1941 to 31 December 1946</li>"
                "<li>Korean conflict &mdash; 27 June 1950 to 31 January 1955</li>"
                "<li>Vietnam era &mdash; 1 November 1955 to 7 May 1975 for service in the "
                "Republic of Vietnam; 5 August 1964 to 7 May 1975 for service "
                "elsewhere</li>"
                "<li>Gulf War &mdash; 2 August 1990 through a future date to be set by "
                "law or presidential proclamation</li></ul>",
                "<p>Separately, the veteran must meet at least one of: aged 65 or older; a "
                "permanent and total disability; a long-term nursing home patient because "
                "of a disability; or already receiving Social Security Disability Insurance "
                "or Supplemental Security Income.</p>",
            ]),
            ("The published rate is a ceiling, not a cheque", [
                "<p>VA.gov&rsquo;s rate tables (current as of the cost-of-living increase "
                "effective 1 December 2025) give the <strong>Maximum Annual Pension "
                "Rate</strong>, or MAPR &mdash; the most a veteran with no dependents can "
                "be paid, before their own income is subtracted:</p>",
                "<ul class=\"res__list\">"
                "<li><strong>Pension alone:</strong> " + F["va_mapr_basic_single"] +
                " a year with no dependents, " + F["va_mapr_basic_1dep"] +
                " with one</li>"
                "<li><strong>Housebound:</strong> " + F["va_mapr_hb_single"] +
                " a year with no dependents, " + F["va_mapr_hb_1dep"] +
                " with one</li>"
                "<li><strong>Aid and Attendance:</strong> " + F["va_mapr_aa_single"] +
                " a year with no dependents, " + F["va_mapr_aa_1dep"] +
                " with one</li></ul>",
                "<p>That is a ceiling, not an entitlement. VA.gov is explicit that pension "
                "pays the gap between the MAPR and the veteran&rsquo;s own countable annual "
                "income, which it defines as including wages, Social Security benefits, "
                "investment income and a dependent&rsquo;s income. Unreimbursed medical "
                "expenses can reduce that countable income, but only the portion above 5% "
                "of the MAPR counts as deductible &mdash; VA.gov&rsquo;s own words are that "
                "these expenses &ldquo;may reduce your income for VA purposes.&rdquo; This "
                "guide will not do that subtraction for a hypothetical family; the real "
                "figure depends on income and medical expenses only VA can verify.</p>",
                "<p>Worth sizing honestly before you plan around it. The Aid and "
                "Attendance ceiling for a veteran with no dependents &mdash; " +
                F["va_mapr_aa_single"] + " a year, the whole pension at that level "
                "rather than a sum added to it &mdash; works out to roughly " +
                F["va_mapr_aa_single_month"] + " a month &mdash; against a median "
                "Illinois assisted living cost of " + F["al_median"] + " a month, from "
                "<a href=\"/guides/assisted-living-cost-illinois/\">this site&rsquo;s "
                "cost guide</a>. At the ceiling it covers a useful share of the bill, "
                "not the bill. Aid and Attendance is a contribution toward care costs, "
                "and it is not a programme that pays for assisted living.</p>",
                "<p>Net worth is capped separately, at <strong>" + F["va_networth_limit"] +
                "</strong> for the period running 1 December 2025 through 30 November "
                "2026, and it includes a spouse&rsquo;s net worth too. A house, a car and "
                "most home furnishings are excluded.</p>",
                "<p>One figure worth knowing even though it is not the MAPR: a veteran "
                "with no dependents who is already a patient in a Medicaid-covered nursing "
                "facility has their pension reduced to <strong>" +
                F["va_nh_medicaid_rate"] + " a month</strong>. VA.gov states that rate on "
                "its own page for that situation (&ldquo;if you&rsquo;re living in a "
                "Medicaid-covered nursing facility and you have no dependents&rdquo;), and "
                "it describes a different situation from the Aid and Attendance rate "
                "above &mdash; do not read the two as the same benefit.</p>",
            ]),
            ("Surviving spouses: the Survivors Pension and its own Aid and Attendance", [
                "<p>A surviving spouse who has not remarried, and who generally lived with "
                "the veteran from marriage until death (VA.gov allows exceptions for "
                "separations caused by health, work, or the veteran&rsquo;s misconduct), "
                "can claim a <strong>Survivors Pension</strong> if the veteran&rsquo;s "
                "service met the same wartime rules and income and net worth again fall "
                "within the limits Congress sets &mdash; the same " +
                F["va_networth_limit"] + " net worth limit applies.</p>",
                "<p>Its MAPR figures, for the same period, are lower than a veteran&rsquo;s "
                "own pension:</p>",
                "<ul class=\"res__list\">"
                "<li><strong>Basic Survivors Pension:</strong> " +
                F["va_survivor_basic_single"] + " a year with no dependents, " +
                F["va_survivor_basic_1dep"] + " with one child</li>"
                "<li><strong>Housebound:</strong> " + F["va_survivor_hb_single"] +
                " with no dependents, " + F["va_survivor_hb_1dep"] + " with one child</li>"
                "<li><strong>Aid and Attendance:</strong> " + F["va_survivor_aa_single"] +
                " with no dependents, " + F["va_survivor_aa_1dep"] + " with one child</li>"
                "</ul>",
                "<p>As with the veteran&rsquo;s own pension, these are ceilings reduced by "
                "the survivor&rsquo;s countable income, not flat payments.</p>",
            ]),
            ("How to apply", [
                "<p>VA.gov lists five ways to apply for the underlying pension:</p>"
                "<ul class=\"res__list\">"
                "<li>Apply online.</li>"
                "<li>Fill out VA Form 21P-527EZ and upload it through the QuickSubmit "
                "tool.</li>"
                "<li>Fill out VA Form 21P-527EZ and post it to: Department of Veterans "
                "Affairs, Pension Intake Center, PO Box 5365, Janesville, WI "
                "53547-5365.</li>"
                "<li>Bring the completed form to a VA regional office in person.</li>"
                "<li>Get help from an accredited attorney, claims agent, or Veterans "
                "Service Organization representative.</li></ul>",
                "<p>Aid and Attendance or Housebound specifically also needs VA Form "
                "21-2680, &ldquo;Examination for Housebound Status or Permanent Need for "
                "Regular Aid and Attendance,&rdquo; completed in part by a medical "
                "examiner. A veteran who already lives in a nursing home must also submit "
                "VA Form 21-0779, Request for Nursing Home Information in Connection with "
                "Claim for Aid and Attendance.</p>",
                "<p>Applying online while signed in with an identity-verified account sets "
                "the claim&rsquo;s effective date automatically. Applying by mailed form "
                "or an unverified account does not get that automatic date, so VA.gov "
                "suggests filing an intent to file first to protect it. Either way, be "
                "ready with a Social Security number, military and marital history, "
                "household income and asset figures, and unreimbursed medical "
                "expenses.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>A VA pension answers a different question from "
                '<a href="/guides/does-medicare-pay-for-senior-care/">Does Medicare pay '
                "for assisted living or nursing home care?</a> Medicare is federal health "
                "insurance and never pays for custodial assisted living; a VA pension is a "
                "needs-based cash benefit that a family can put toward any level of care, "
                "including assisted living. The two can apply to the same parent at the "
                "same time.</p>",
                "<p>This guide has not verified how a VA pension interacts with eligibility "
                "for <a href=\"/guides/illinois-medicaid-long-term-care/\">Illinois "
                "Medicaid&rsquo;s long-term care programme</a> &mdash; that depends on "
                "income counting rules this guide did not read, so it will not guess at "
                "the answer. Ask Illinois HFS directly if your parent may need both.</p>",
                "<p>If the open question in your family is which level of care your "
                'parent actually needs, rather than how to pay for it, the <a href="/">'
                "free six-question assessment</a> on this site walks through that "
                "separately. It asks for no name, no email and no phone number, and your "
                "answers never leave your device.</p>",
            ]),
        ],
    },

    {
        "slug": "va-veteran-directed-care-program",
        "bridge": ("Knowing that the VA will fund help at home answers how your "
               "veteran parent might pay for it. It does not answer whether help "
               "at home, rather than a higher level of care, is actually enough."),
        # Re-read in full against its sources on 2026-11-25 (accuracy audit,
        # packet ops/reviews/live/va-veteran-directed-care-program.md on branch
        # ops/operator-state).
        "reviewed": "2026-11-25",
        # Joined the library on this date; keeps the library-level dates where they were.
        "listed": "2026-10-27",
        "title": "Can a Veteran Get Paid In-Home Care Through the VA?",
        "h1": "Can a veteran get paid in-home care through the VA?",
        "desc": ("Veteran Directed Care lets an eligible veteran set a spending plan "
                 "and hire their own help at home, including family. Who qualifies, "
                 "how to start, per VA.gov."),
        "intent": "benefits question",
        "answer": ("<strong>Sometimes, through a programme called Veteran "
                   "Directed Care, which is separate from the VA pension this "
                   "site covers elsewhere.</strong> VA.gov describes it as giving "
                   "&ldquo;Veterans of all ages the opportunity to receive the "
                   "Home and Community Based Services they need in a "
                   "consumer-directed way.&rdquo; A veteran who qualifies gets a "
                   "budget and help building a spending plan, then hires their "
                   "own workers &mdash; who can include a family member or a "
                   "neighbour &mdash; rather than being assigned an agency "
                   "worker. It depends on clinical need, enrollment in VA health "
                   "care, and whether the local VA offers it at all."),
        "sources": srcs("va_vdc", "va_cc_elig", "va_health_apply", "va_aa"),
        "body": [
            ("What Veteran Directed Care actually is", [
                "<p>This is easy to miss because it sits inside VA.gov&rsquo;s "
                "Geriatrics and Extended Care pages rather than beside the "
                "pension material most families find first. VA.gov&rsquo;s own "
                "description: Veteran Directed Care &ldquo;gives Veterans of all "
                "ages the opportunity to receive the Home and Community Based "
                "Services&rdquo; they need &ldquo;in a consumer-directed "
                "way.&rdquo;</p>",
                "<p>&ldquo;Consumer-directed&rdquo; is the operative word. "
                "Instead of VA (or an agency VA contracts with) choosing and "
                "scheduling an aide, the veteran or their representative "
                "receives help developing a spending plan, then hires workers "
                "themselves &mdash; and VA.gov is explicit that this can include "
                "&ldquo;their own family member or neighbor&rdquo; &mdash; to "
                "help the veteran live independently in the community.</p>",
                "<p>VA.gov lists examples of the daily activities the hired help "
                "can cover: eating, getting dressed, personal grooming, bathing, "
                "using the bathroom, moving from one place to another, and "
                "grocery shopping. It also names who the programme is aimed at: "
                "veterans who need personal care and help with daily activities, "
                "and veterans who are isolated or whose caregiver is under "
                "strain.</p>",
            ]),
            ("Who qualifies, in VA.gov's own words", [
                "<p>VA.gov states the rule in one sentence: &ldquo;All enrolled "
                "Veterans are eligible for Veteran Directed Care if they are "
                "eligible for community care,&rdquo; &ldquo;meet the clinical "
                "criteria for the service, and it is available&rdquo; where they "
                "live. That is three separate gates, and the page is explicit "
                "that services vary by location &mdash; this is not a benefit "
                "every VA medical centre necessarily offers.</p>",
                "<p>The Veteran Directed Care page does not itself spell out what "
                "&ldquo;eligible for community care&rdquo; means, so this guide "
                "read VA.gov's own community care eligibility page rather than "
                "guess. That page sets two basic requirements that must both be "
                "true &mdash; &ldquo;you're enrolled in or eligible for VA health "
                "care&rdquo; and &ldquo;you have approval from your VA health "
                "care team before you get care from a community provider&rdquo; "
                "&mdash; plus at least one of several further conditions, such as "
                "needing a service VA does not provide at any VA health facility, "
                "living in a state or territory that has no full-service VA health "
                "facility at all, or VA being unable to provide the care within its "
                "own standards for drive and wait times. Living some distance from "
                "a VA facility is not, by itself, one of the conditions.</p>",
                "<p>This guide has not confirmed, on any VA.gov page, that the "
                "general community-care eligibility rules apply to Veteran "
                "Directed Care exactly as written for an outside specialist "
                "referral &mdash; the Veteran Directed Care page simply says "
                "&ldquo;eligible for community care&rdquo; without cross-linking "
                "the detail. Rather than assume the two pages mean exactly the "
                "same thing in every case, ask a VA social worker whether your "
                "veteran parent clears this gate before ruling the programme in "
                "or out.</p>",
            ]),
            ("This is not Aid and Attendance", [
                "<p>Families researching VA help with senior care usually find "
                '<a href="/guides/va-aid-and-attendance-benefit/">VA Aid and '
                "Attendance</a> first, and it is easy to assume Veteran Directed "
                "Care is the same thing under another name. It is not.</p>",
                "<p>Aid and Attendance is an increased rate added to the "
                "Veterans Pension or Survivors Pension &mdash; a cash benefit, "
                "administered on the benefits side of VA, that a family can put "
                "toward care in any setting. Veteran Directed Care is a health "
                "care service, administered through VA's geriatrics and "
                "extended-care programme, that pays for a defined package of "
                "in-home help rather than handing the veteran cash. One pays a "
                "monthly amount against the veteran's own countable income; the "
                "other funds a spending plan for specific hired help. This guide "
                "found no VA.gov page confirming whether a veteran can draw on "
                "both at once, so it will not guess &mdash; ask a VA social "
                "worker about your specific situation.</p>",
            ]),
            ("How to start", [
                "<p>VA.gov does not describe a separate application form for "
                "Veteran Directed Care itself. What it says instead is to use "
                "the Veteran Decision Aid for Care at Home or in the Community "
                "&ldquo;to help you figure out what home care services or long "
                "term care services may best meet your needs&rdquo; now or in "
                "the future, and then: &ldquo;If Veteran-Directed Care seems "
                "right for you, talk with your VA social worker and find out if "
                "it is available&rdquo; in your location.</p>",
                "<p>A veteran who is not yet enrolled in VA health care has to "
                "clear that step first, since enrollment is one of the stated "
                "gates above. VA.gov says a veteran can apply for VA health care "
                "online, or in four other ways: by phone at <strong>877-222-8387"
                "</strong> (Monday&ndash;Friday, 8:00 a.m. to 8:00 p.m. ET), by "
                "mailing a signed VA Form 10-10EZ to the Health Eligibility Center, "
                "PO Box 5207, Janesville, WI 53547-5207, in person at the nearest "
                "VA medical centre or clinic with the same signed form in hand, or "
                "with the help of an accredited attorney, claims agent or Veterans "
                "Service Organization representative.</p>",
            ]),
            ("A figure this guide will not guess at", [
                "<p>Families will want to know the size of the budget a veteran "
                "actually receives. This guide looked for that figure on VA.gov "
                "and did not find a published national amount &mdash; the page "
                "describes the spending plan as based on an individual "
                "assessment, not a fixed rate. Anything quoting a specific "
                "dollar figure for Veteran Directed Care is not working from a "
                "VA.gov page this guide could locate. Ask the VA social worker "
                "handling the case what the assessed budget would actually "
                "be.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>If the money question is the pension itself rather than this "
                'programme, see <a href="/guides/va-aid-and-attendance-benefit/">'
                "Does the VA pay for senior care? Aid and Attendance, "
                "explained</a>, which covers the " + F["va_mapr_aa_single"] +
                " ceiling &mdash; the whole pension at the Aid and Attendance rate, "
                "not an amount added to it &mdash; and who qualifies for the pension "
                "underneath it. "
                "Illinois runs its own, separate in-home programme funded "
                'through Medicaid rather than VA &mdash; see <a '
                'href="/guides/illinois-community-care-program/">Can my parent '
                "get paid help at home in Illinois?</a> A veteran parent could "
                "in principle have both a state and a federal route into paid "
                "help at home; this guide has not researched how the two "
                "interact and will not guess.</p>",
                "<p>If the open question is whether your parent needs help at "
                "home at all, rather than how any particular programme pays for "
                'it, the <a href="/">free six-question assessment</a> on this '
                "site walks through that separately. It asks for no name, no "
                "email and no phone number, and your answers never leave your "
                "device.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-family-caregiver-support-program",
        "bridge": ("Finding help for yourself as the caregiver is a different "
               "question from knowing whether your parent's needs have moved "
               "past what any amount of help at home can cover."),
        "reviewed": "2026-11-26",
        "listed": "2026-10-29",
        "title": "Illinois Family Caregiver Support Program, Explained",
        "h1": "Is there help for the caregiver, not just the parent, in Illinois?",
        "desc": ("Illinois&rsquo;s Family Caregiver Support Program serves the person "
                 "doing the caring: respite, counselling, training and a local "
                 "resource centre. What it covers."),
        "intent": "caregiver support",
        "answer": ("<strong>Yes &mdash; Illinois funds a Family Caregiver "
                   "Support Program aimed at the caregiver rather than the "
                   "older adult.</strong> The Illinois Department on Aging "
                   "describes a family caregiver as &ldquo;an adult family "
                   "member or another individual who is an informal provider "
                   "of in-home and community care&rdquo; to an older person, "
                   "and says the programme can connect that caregiver to "
                   "counselling, support groups, training, <strong>respite "
                   "care</strong> and limited supplemental services. It is "
                   "delivered locally through a network of Caregiver Resource "
                   "Centers and the 13 Area Agencies on Aging, not a single "
                   "statewide office &mdash; so the way in is the Senior "
                   "HelpLine, not a form."),
        "sources": srcs("idoa_caregiver", "idoa_crc", "idoa_caregiver_links"),
        "body": [
            ("What the programme actually is", [
                "<p>The Illinois Department on Aging says this programme grew "
                "out of 2000 amendments to the federal Older Americans Act, "
                "which created a National Family Caregiver Support Program; "
                "Illinois &ldquo;was given $4.7 million to develop&rdquo; its "
                "own version with the state&rsquo;s Area Agencies on Aging and "
                "local community-service providers. That is a historical "
                "development figure, not a per-family benefit amount, and this "
                "guide found no current statewide budget figure published "
                "anywhere on the Department&rsquo;s site.</p>",
                "<p>The Department&rsquo;s own definition of who counts as a "
                "&ldquo;family caregiver&rdquo; is broader than a spouse or "
                "adult child: it names &ldquo;an adult family member or "
                "another individual who is an informal provider of in-home "
                "and community care&rdquo; to an older person, and separately "
                "covers grandparents raising grandchildren. &ldquo;Informal "
                "caregiving,&rdquo; in the Department&rsquo;s words, means "
                "unpaid care and support given by family or friends to someone "
                "with a chronic illness or disability.</p>",
            ]),
            ("What it can connect you to", [
                "<p>The Department lists five things the programme does for a "
                "caregiver: provides information about available services; "
                "helps a caregiver get access to those services; connects a "
                "caregiver to individual counselling, support groups or "
                "caregiver training; connects a caregiver to <strong>respite "
                "care</strong>, so that caregivers can be &ldquo;temporarily "
                "relieved from their caregiving responsibilities&rdquo;; and "
                "provides supplemental services &ldquo;on a limited "
                "basis&rdquo; to complement the care a family already "
                "gives.</p>",
                "<p>A separate Department page on its Family and Caregiver "
                "Resource Centers adds detail to that list: each centre can "
                "help locate adult day service, home-delivered meals, "
                "housekeeping assistance, home modification and assistive "
                "device help, transportation, financial and legal "
                "information, caregiver training, case management assistance "
                "and employment programmes &mdash; on top of the counselling "
                "and respite already named.</p>",
            ]),
            ("Respite, in the Department's own words", [
                "<p>Respite is the service most caregivers are actually "
                "looking for, and the Department's Family and Caregiver "
                "Services page describes it plainly: &ldquo;Respite services "
                "are intended to provide caregivers with short-term "
                "relief.&rdquo; It says the length and setting vary &mdash; "
                "respite &ldquo;may be provided for an afternoon, several "
                "days, at home, or in a facility-based setting.&rdquo;</p>",
                "<p>The same page says Area Agencies on Aging assess a "
                "caregiver's own needs using an assessment tool it calls "
                "TCARE, and may refer a caregiver on from there to named "
                "programmes such as Savvy Caregiver or the Stress-Busting "
                "Program for Family Caregivers, as well as support groups, "
                "counselling and what it calls &ldquo;gap-filling "
                "services.&rdquo;</p>",
            ]),
            ("What this guide could not pin down", [
                "<p>None of the three Department pages this guide read states "
                "an income limit for the Family Caregiver Support Program, a "
                "cost to the caregiver, a cap on respite hours, or a formal "
                "application form. The Resource Centers page lists services "
                "and regional contacts and nothing about eligibility or fees "
                "at all. The Department&rsquo;s caregiver questions and answers "
                "send families, again and again, to the local Caregiver "
                "Resource Center or Area Agency on Aging; for help with "
                "assistive or home modification devices, for example, the "
                "answer is to &ldquo;Inquire at your local Caregiver Resource "
                "Center or your local Area Agency on Aging&rdquo;, and for help "
                "paying for services it points to the Community Care Program "
                "and the local Caregiver Resource Center.</p>",
                "<p>This guide will not guess at any of those figures on the "
                "Department's behalf. If a cost, an income test or a waiting "
                "list applies in your case, that answer lives with your local "
                "Area Agency on Aging or Caregiver Resource Center, not on a "
                "page written in Springfield.</p>",
            ]),
            ("How to start", [
                "<p>Call the <strong>Senior HelpLine</strong> on "
                "<strong>1-800-252-8966</strong> (711 TRS for deaf and "
                "speech-impaired callers). The Department also publishes a "
                "provider search tool for finding the Caregiver Resource "
                "Center or Area Agency on Aging that covers your parent's "
                "address, since services are organised locally rather than "
                "from one statewide office.</p>",
                "<p>If <em>you</em> live outside Illinois and your parent lives "
                "here, the Department's own guidance is to contact a "
                "Caregiver Resource Center near your parent's home, or the "
                "Senior HelpLine &mdash; the service follows the older "
                "adult's location.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>This programme supports the person doing the caring. It "
                "is not the same thing as Illinois paying for help at home "
                "for the older adult through the Community Care Program, which "
                "the Department describes as helping frail older people who "
                "might otherwise need nursing home care to remain in their "
                'own homes, covered in <a '
                'href="/guides/illinois-community-care-program/">Can my '
                "parent get paid help at home in Illinois?</a> A family can "
                "in principle use both at once; this guide found no "
                "Department page describing how the two interact, and will "
                "not guess.</p>",
                "<p>If the real question is whether home, with or without "
                "extra help, is still the right setting for your parent, the "
                '<a href="/">free six-question assessment</a> on this site '
                "walks through that separately. It asks for no name, no "
                "email and no phone number, and your answers never leave "
                "your device.</p>",
            ]),
        ],
    },

    {
        "slug": "illinois-senior-health-insurance-program",
        "bridge": ("Picking the right Medicare plan is a different question "
               "from knowing whether Medicare will ever pay for the kind of "
               "care your parent eventually needs."),
        "reviewed": "2026-10-29",
        "title": "Who Helps My Parent Choose a Medicare Plan for Free in Illinois?",
        "h1": "Who can help my parent choose a Medicare plan for free in Illinois?",
        "desc": ("SHIP is Illinois's free, unbiased Medicare counselling service. "
                 "What the Department on Aging says it does, what it does not say, "
                 "and how to reach a counsellor."),
        "intent": "how-to / free local help",
        "answer": ("<strong>Call the Illinois Senior Health Insurance Program "
                   "(SHIP) on 1-800-252-8966 (711 TRS).</strong> It is a free, "
                   "statewide counselling service for Medicare beneficiaries "
                   "and their caregivers, run by the Illinois Department on "
                   "Aging. SHIP is not affiliated with any insurance company, "
                   "and its counsellors do not sell or solicit insurance of "
                   "any kind &mdash; the advice is not trying to sell your "
                   "parent anything."),
        "sources": srcs("idoa_ship", "idoa_ship_about", "mtools"),
        "body": [
            ("A free, unbiased place to start", [
                "<p>The Illinois Department on Aging describes the Senior "
                "Health Insurance Program, SHIP, as &ldquo;a free statewide "
                "health insurance counseling service for Medicare "
                "beneficiaries and their caregivers.&rdquo; It moved to the "
                "Department on Aging from the Illinois Department of "
                "Insurance in April 2013, and the programme itself dates back "
                "to 1988.</p>",
                "<p>The Department states plainly that &ldquo;SHIP is not "
                "affiliated with any insurance company&rdquo; and that "
                "&ldquo;SHIP counselors do not sell or solicit any type of "
                "insurance.&rdquo; Medicare's own site makes the same point "
                "about the national SHIP network: &ldquo;SHIPs aren't "
                "connected to any insurance companies or health plans.&rdquo; "
                "That independence is the whole reason to call a SHIP "
                "counsellor before calling a plan's own sales line.</p>",
            ]),
            ("What a SHIP counsellor actually does", [
                "<p>The Department's SHIP pages describe volunteer counsellors "
                "as the programme's &ldquo;backbone,&rdquo; trained and "
                "supported by the Department, with local sponsoring "
                "organisations providing office space, and reached "
                "&ldquo;through the Area Agency on Aging network of offices "
                "throughout the state.&rdquo; What a counsellor can help "
                "with, in the Department's own words, includes: educating "
                "consumers and answering questions about Medicare, Medicare "
                "Supplement insurance, long-term care insurance, Medicare "
                "HMOs and other health insurance; analysing Medicare "
                "Supplement and long-term care policies; organising and "
                "assisting with Medicare and Medicare Supplement claims; and "
                "one-on-one confidential counselling, with advocacy and "
                "referrals where appropriate. The Department also publishes "
                "an annual Medicare Choices Guide.</p>",
                "<p>The SHIP page also lists related Department resources a "
                "counsellor can point a caller toward, without stating "
                "figures here: a Medicare Savings Programs chart, an Extra "
                "Help chart, and information on Medicaid income and asset "
                "limits. Ask the counsellor directly whether your parent's "
                "situation fits any of those &mdash; this guide is not going "
                "to estimate an income limit on the Department's behalf.</p>",
            ]),
            ("Medicare's own comparison tool, and where SHIP fits around it", [
                "<p>Medicare.gov's own &ldquo;Helpful tools&rdquo; page "
                "points to its plan-comparison tool at "
                "medicare.gov/plan-compare, where you can &ldquo;find and "
                "compare Medicare Advantage Plans (Part C),&rdquo; other "
                "Medicare health plans and Medicare drug plans, review costs "
                "and services, and enter a parent's actual prescriptions to "
                "estimate what each plan would cost. A separate tool at "
                "medicare.gov/medigap-supplemental-insurance-plans finds "
                "Medicare Supplement (Medigap) policies and premiums by ZIP "
                "code.</p>",
                "<p>The same Medicare.gov page names SHIP directly as the "
                "free, no-strings-attached help for using those tools: "
                "&ldquo;Get free personalized health insurance counseling. "
                "SHIPs aren't connected to any insurance companies or health "
                "plans,&rdquo; and says SHIP counsellors can help with "
                "comparing and joining plans. In other words, the self-serve "
                "comparison lives on Medicare.gov; the person who will sit "
                "with your parent and go through it is SHIP.</p>",
                "<p>Medicare.gov also lists 1-800-MEDICARE (1-800-633-4227, "
                "TTY 1-877-486-2048) as a federal line available around the "
                "clock except some holidays, and a live-chat option for "
                "finding local help. Neither replaces SHIP &mdash; they are "
                "simply other doors into the same federal programme.</p>",
            ]),
            ("What this guide could not pin down", [
                "<p>Neither Department on Aging SHIP page this guide read "
                "states the counselling programme's hours, a typical wait "
                "for an appointment, or a list of named local counsellors by "
                "address. The Department instead points callers to a "
                "&ldquo;Volunteers in Your Area by County&rdquo; listing and "
                "a service locator rather than publishing that detail on the "
                "page itself.</p>",
                "<p>This guide also will not quote a dollar figure for the "
                "Medicare Savings Programs or Extra Help, since doing so "
                "would mean reading it off a chart this guide did not open. "
                "Ask a SHIP counsellor directly whether either applies to "
                "your parent's income.</p>",
            ]),
            ("How to reach a counsellor", [
                "<p>Call the <strong>Senior HelpLine</strong> on "
                "<strong>1-800-252-8966</strong> (711 TRS for deaf and "
                "speech-impaired callers), or email "
                "<strong>Aging.SHIP@illinois.gov</strong>. That is the same "
                "statewide number the Department publishes for its other "
                "aging programmes, so one call can also raise anything else "
                "covered on this site, from home care to caregiver "
                "support.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>A SHIP counsellor can help your parent pick the right "
                "Medicare plan. It cannot tell you whether Medicare will pay "
                "for the care your parent eventually needs &mdash; for that "
                'distinction, see <a '
                'href="/guides/does-medicare-pay-for-senior-care/">Does '
                "Medicare pay for assisted living or nursing home care?</a></p>",
                "<p>If the real question is what level of care fits your "
                'parent at all, the <a href="/">free six-question '
                "assessment</a> on this site walks through that separately. "
                "It asks for no name, no email and no phone number, and your "
                "answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-nursing-home-resident-rights",
        "bridge": ("Knowing what rights your parent has on paper is a "
               "different question from knowing whether the facility "
               "they are in is still the right level of care for them."),
        "reviewed": "2026-11-26",
        "listed": "2026-11-17",
        "title": "What Rights Does Your Parent Have in an Illinois Care Facility?",
        "h1": "What rights does your parent have in an Illinois nursing home or care facility?",
        "desc": ("What an Illinois nursing home cannot take away: your parent&rsquo;s "
                 "rights on money, privacy, contracts, discharge and appeals, "
                 "from the state&rsquo;s own brochure."),
        "intent": "informational / advocacy",
        "answer": ("Illinois residents of nursing homes and other long-term "
                   "care facilities keep legal rights that the facility cannot "
                   "override: a say in their own care, privacy, control of "
                   "their own money, a written contract, and a written notice "
                   "and a right to appeal if the facility asks them to leave. "
                   "The Illinois Department on Aging sets these out in a "
                   "brochure called <em>Residents&rsquo; Rights for People in "
                   "Long-Term Care Facilities</em>. It is a summary, not the "
                   "full statute &mdash; the brochure itself says to ask your "
                   "ombudsman for the complete list. It speaks of long-term care "
                   "facilities and does not say which of these rights apply in "
                   "assisted living, so ask the ombudsman about that too."),
        "sources": srcs("idoa_resident_rights_brochure", "idoa_ombudsman"),
        "body": [
            ("Where this list comes from", [
                "<p>Every nursing home and long-term care facility resident "
                "in Illinois keeps rights the facility cannot take away "
                "simply because they now live there. The Illinois Department "
                "on Aging publishes a brochure, <em>Residents&rsquo; Rights "
                "for People in Long-Term Care Facilities</em>, that sets out "
                "what those rights are in plain language, grouped under "
                "headings such as safety and good care, participating in "
                "your own care, privacy, money management, contract "
                "information, Medicaid and Medicare information, and the "
                "right to stay in the facility. This guide reports what that "
                "document says, heading by heading.</p>",
                "<p>One limit stated plainly on the brochure's own back "
                "page: &ldquo;For a full list of rights, talk to your "
                "ombudsman.&rdquo; This guide will not claim to be the "
                "complete statutory list &mdash; it reports what the "
                "Department on Aging's own summary document says, and no "
                "more.</p>",
            ]),
            ("Safety, dignity and a say in your own care", [
                "<p>The brochure states a resident &ldquo;must not be abused "
                "by anyone &mdash; physically, verbally, mentally, "
                "financially, or sexually.&rdquo; On care itself, the "
                "facility &ldquo;must develop a written care plan that "
                "states all the services it provides&rdquo; and &ldquo;must "
                "make reasonable arrangements to meet your needs and "
                "choices.&rdquo; A resident has the right to choose their "
                "own doctor, to receive information about their medical "
                "condition and treatment in a language they understand, and "
                "to see their medical records within 24 hours of asking. The "
                "brochure also lists the right to make a Durable Power of "
                "Attorney for Health Care, a Living Will, a Declaration for "
                "Mental Health, and a Do Not Resuscitate order.</p>",
                "<p>On privacy, the brochure says medical and personal care "
                "information is private, staff must knock before entering a "
                "resident's room, and the facility may not give information "
                "about a resident or their care to an unauthorized person "
                "without permission. Visits and phone calls "
                "are private unless a doctor has ordered limited visits for "
                "medical reasons, and a married couple has the right to "
                "share a room if one is available.</p>",
            ]),
            ("Money, contracts and what the facility cannot do with either", [
                "<p>A resident has the right to manage their own money, and "
                "the brochure says the facility &ldquo;may not become your "
                "money manager nor your Social Security representative "
                "payee without your permission.&rdquo; A resident may see "
                "their own financial record at any time, and the facility "
                "&ldquo;must give you an itemized statement at least once "
                "every 3 months.&rdquo;</p>",
                "<p>On contracts, a resident must be given a document "
                "stating what services are provided and how much they cost, "
                "and the facility &ldquo;must not require anyone else to "
                "sign an agreement stating they will pay for your bill "
                "unless they are your court appointed guardian.&rdquo; On "
                "Medicaid and Medicare, a resident has the right to apply "
                "for either, the facility must give information on how to "
                "apply &mdash; including for spousal impoverishment "
                "protections &mdash; and, the brochure states, &ldquo;if you "
                "receive Medicaid, the facility cannot make you pay for "
                "anything for which Medicaid pays.&rdquo;</p>",
            ]),
            ("Being asked to leave: the reasons the brochure lists, and the right to appeal", [
                "<p>The brochure states a resident has the right to keep "
                "living in their facility, and that it &ldquo;can force you "
                "to leave&rdquo; because the bill has not been paid, "
                "the resident is dangerous to themselves or others, their "
                "medical needs cannot be met there, or the facility closes. "
                "The brochure is a summary and does not say that these are "
                "the only reasons the law allows; if a notice gives a "
                "reason, ask the ombudsman whether it is one the law "
                "allows. "
                "A written notice is required, and it must state why the "
                "resident is being asked to move, how to appeal, and include "
                "a self-addressed envelope to the Illinois Department of "
                "Public Health. A resident has the right to appeal a "
                "discharge within <strong>10 days</strong>, and the brochure "
                "directs anyone needing help with an involuntary discharge "
                "notice to call the Illinois Department on Aging at "
                "<strong>1-800-252-8966</strong>.</p>",
                "<p>On returning after a hospital stay, the brochure says "
                "that in most cases a Medicaid resident must be allowed to "
                "return to the facility after a hospital stay, even with a "
                "written discharge notice already issued, and that if a "
                "hospital stay lasts more than 10 days, the facility must "
                "let the resident return when it has a bed available. A private-pay "
                "resident, the brochure says, must be told in writing what "
                "they need to do to hold their bed while hospitalized. A "
                "resident also has the right to be told in advance if their "
                "room or roommate is changing.</p>",
            ]),
            ("Rights that do not disappear at the door", [
                "<p>The brochure is explicit that a resident keeps their "
                "rights as a citizen of Illinois and the United States. It "
                "lists the right to vote, to take part in social and "
                "community activities, to participate in the facility's "
                "Resident Council, and to meet with the Long-Term Care "
                "Ombudsman, community organisations, legal advocates and "
                "members of the public who visit. A resident has the right "
                "to present grievances and get a prompt response, and the "
                "brochure states the facility &ldquo;may not threaten or "
                "punish you in any way for asserting your rights or "
                "presenting grievances.&rdquo;</p>",
            ]),
            ("If a right is not being respected", [
                "<p>The brochure's own suggested order is: write down what "
                "happened, with dates, times and who was involved; raise it "
                "with facility staff through the grievance procedure; bring "
                "it to the Resident Council; and contact the Illinois "
                "Long-Term Care Ombudsman Program, which the Department on "
                "Aging describes elsewhere as a free, confidential, "
                "<strong>resident-directed</strong> advocate &mdash; reach it "
                "through the Senior HelpLine at <strong>1-800-252-8966 (711 "
                "TRS)</strong>. If the problem concerns a person with a "
                "developmental disability or mental illness, the brochure "
                "adds that you may ask Equip for Equality for help at "
                "<strong>800-537-2632</strong>. The brochure separately names the Central "
                "Complaint Registry, <strong>800-252-4343</strong>, as the "
                "Illinois Department of Public Health's channel for a formal "
                "complaint. A full walk-through of both channels, including "
                "hours and how to file in writing, is in "
                '<a href="/guides/illinois-care-facility-complaint/">How to '
                "report a problem at an Illinois care facility</a>.</p>",
                "<p>One Evanston-specific detail from the brochure's own "
                "contact page: the Ombudsman region covering the city "
                "lists a direct number for <strong>City of Evanston: "
                "1-847-448-8696</strong>, separate from the number listed "
                "for the rest of that region.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>Rights on paper are a different question from whether a "
                "specific facility is the right setting at all. The "
                '<a href="/">free six-question assessment</a> on this site '
                "walks through that separately, asking for no name, no "
                "email and no phone number, with answers that never leave "
                "your device.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-nursing-home-preadmission-screening",
        "bridge": ("Knowing that a screening is required is a different "
               "question from knowing whether a nursing home is even the "
               "setting your parent actually needs."),
        "reviewed": "2026-11-25",
        # Joined the library on this date; re-read in full on the review date above
        # (accuracy audit, 25 Nov 2026). Keeps the library-level dates where they were.
        "listed": "2026-11-17",
        "title": "Illinois Nursing Home Pre-Admission Screening (DON, PASRR)",
        "h1": "Does my parent need to be screened before moving into an Illinois nursing home?",
        "desc": ("Yes: Illinois screens adults before any nursing home admission, "
                 "private pay included. The DON and PASRR checks, who does them, and "
                 "what if one is skipped."),
        "intent": "how-to / process",
        "answer": ("<strong>Yes.</strong> An Illinois HFS provider notice states that "
                   "&ldquo;state statutes require that all persons age 18 or older "
                   "seeking admission to a nursing facility must be screened,&rdquo; and "
                   "says this applies regardless of income, assets, or funding source "
                   "&mdash; a private-pay admission is not exempt. Two separate checks "
                   "are involved: a <strong>Determination of Need (DON)</strong> "
                   "assessment of the functional need for nursing-facility-level care, "
                   "and, at a Medicaid-certified nursing facility, a <strong>PASRR "
                   "Level I screen</strong> for serious mental "
                   "illness or an intellectual/developmental disability. Both must be "
                   "completed before admission."),
        "sources": srcs("hfs_preadmission_notice", "hfs_ltc_brochure", "idoa_ccp"),
        "body": [
            ("Two different checks, not one", [
                "<p>Families researching this usually find the word "
                "&ldquo;screening&rdquo; used loosely, as if it were one step. The "
                "Illinois Department of Healthcare and Family Services (HFS) provider "
                "notice this guide read describes two separate checks that both apply "
                "before a nursing facility admission.</p>",
                "<p>The first is a <strong>Determination of Need (DON)</strong> "
                "assessment &mdash; a functional evaluation of whether the person "
                "actually needs the level of care a nursing facility provides. The "
                "second is a <strong>PASRR Level I screen</strong> (sometimes called an "
                "OBRA Level I screen), which checks for serious mental illness or an "
                "intellectual/developmental disability. The notice states that this "
                "preliminary screen applies to &ldquo;all applicants to "
                "Medicaid-certified nursing facilities&rdquo;. Someone flagged at Level "
                "I is referred on for a more detailed Level II evaluation.</p>",
            ]),
            ("Who actually does the screening", [
                "<p>The notice names several different screeners, depending on what "
                "is being assessed. <strong>Care Coordination Units (CCUs)</strong> "
                "&mdash; local organizations that the Illinois Department on "
                "Aging&rsquo;s Community Care Program page describes as part of its "
                "&ldquo;Aging Network&rdquo; &mdash; conduct the majority of Level "
                "I screens, and they and DHS Division of Rehabilitation Services "
                "staff carry out the DON assessment.</p>",
                "<p>Hospital discharge planning staff can also carry out an OBRA "
                "Level I screen directly. For someone with a serious mental illness "
                "or a developmental disability, the notice says the level-of-care "
                "decision is made by a DHS Mental Health PASRR agent or an "
                "Independent Service Coordination entity of the Division of "
                "Developmental Disabilities, using a different tool from the "
                "DON.</p>",
                "<p>None of this is a single office or a single phone call. Which "
                "screener is the right one depends on where your parent is &mdash; "
                "still at home, or already in hospital awaiting discharge &mdash; and "
                "that is worth confirming with a hospital social worker or the local CCU "
                "rather than guessing from this list.</p>",
            ]),
            ("Private pay does not exempt you from the screening itself", [
                "<p>This is the detail that most surprises families who intend to pay "
                "privately and assume Medicaid rules do not apply to them. The "
                "screening requirement is a state statute covering <strong>every</strong> "
                "nursing facility admission &mdash; the HFS notice is explicit that it "
                "applies &ldquo;regardless of income, assets or funding source&rdquo;. "
                "Paying the full bill out of pocket does not remove the requirement to "
                "be screened before moving in.</p>",
                "<p>HFS's own consumer brochure on long-term care frames the same rule "
                "from the other direction, for someone applying for Medicaid: "
                "&ldquo;the screening must show that you need nursing home care or the "
                "state will not pay for it.&rdquo; So the screening does two different "
                "jobs depending on who is asking &mdash; a legal precondition to "
                "admission for everyone, and a payment precondition specifically for "
                "Medicaid.</p>",
                "<p>One reassurance worth knowing: the brochure also states that a "
                "person has the right to enter or remain in a nursing home as long "
                "as they are able to pay for their care, <strong>even if the state "
                "finds they could live safely in the community</strong>. So a "
                "screening result that points to home-based care does not, by "
                "itself, stop a private-pay admission; it mainly decides whether "
                "Medicaid will pay, and it is also the moment a care coordinator "
                "may raise home and community-based alternatives worth hearing out "
                "before deciding.</p>",
            ]),
            ("Timing, and what happens if it is skipped", [
                "<p>Both screens have to happen <strong>before</strong> admission to the "
                "nursing facility, not afterward as paperwork to catch up on. The HFS "
                "notice sets out minimum timelines for the hospital-discharge case: "
                "discharge planners must contact the CCU &ldquo;at least 24 hours in "
                "advance of a pending discharge,&rdquo; and the notice states that, "
                "since 1 January 2017, &ldquo;CCUs must complete the screening within "
                "one day of the request.&rdquo; This guide is reading a 2017 notice to "
                "providers, not a page that states today's timeline, so treat those two "
                "figures as the rule as written then and confirm the current turnaround "
                "with the CCU rather than assuming nothing has changed since.</p>",
                "<p>The consequence of skipping it is stated plainly: the notice says "
                "the state &ldquo;will continue to reject claims for reimbursement of "
                "LTC services provided prior to the completion&rdquo; of the required "
                "screenings, and that Medicaid payment authorization is not allowable "
                "until pre-admission screening is complete. For a family counting on "
                "Medicaid to eventually cover a stay that starts as private pay, an "
                "admission that happened without the screening is not a detail to sort "
                "out later.</p>",
            ]),
            ("If your parent is already living in the nursing home", [
                "<p>The process is different for someone who is already a resident and "
                "only now applying for medical benefits. HFS's brochure states that if "
                "you already live in a nursing home when you apply for medical "
                "benefits, and you entered the facility on or after 1 July 1996, "
                "&ldquo;a special needs screening is completed by Healthcare and Family "
                "Services (HFS)&rdquo; itself, rather than by a CCU before admission. "
                "That is a different screening route from everything described above, "
                "run by a different state agency, for a different situation.</p>",
            ]),
            ("What this guide could not verify", [
                "<p>The state's own screening-results form (HFS 2536, the Interagency "
                "Certification of Screening Results) is the document that would state "
                "how long a completed screening remains valid before a new one is "
                "needed. This guide opened that form and could not read a verifiable "
                "figure off it &mdash; the document did not render as text this guide "
                "could confirm, as opposed to a page it could read directly. Rather than "
                "repeat a number picked up secondhand, this guide will not publish a "
                "validity period. Ask the local CCU or the admitting facility's "
                "admissions office how long your parent's specific screening result is "
                "good for before it needs to be redone.</p>",
            ]),
            ("How to start", [
                "<p>If your parent is still at home, the Illinois Department on Aging's "
                "Community Care Program page describes CCUs as the local point of "
                "contact and directs families to its own map tool to find the right "
                "one &mdash; the same CCU that performs the DON assessment also "
                "coordinates in-home services, covered in full in "
                '<a href="/guides/illinois-community-care-program/">Can my parent get '
                "paid help at home in Illinois?</a> If your parent is currently in "
                "hospital and a nursing home admission is being discussed as part "
                "of discharge planning, HFS&rsquo;s brochure says to ask the nurse "
                "to have someone from the hospital&rsquo;s social service "
                "department come to the room; that person arranges the "
                "screening.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>If the open question is whether a nursing home is even the right "
                "level of care, rather than how to clear the paperwork to get into one, "
                "see "
                '<a href="/guides/levels-of-senior-care-explained/">Assisted living, '
                "memory care, skilled nursing and rehabilitation &mdash; what is the "
                "difference?</a> If the question is how Medicaid pays once admission is "
                "settled, including what spend-down means, see "
                '<a href="/guides/illinois-medicaid-long-term-care/">How Illinois '
                "Medicaid pays for long-term care, and what spend-down means</a>.</p>",
                "<p>If you are not sure which of those questions you are actually "
                'asking, the <a href="/">free six-question assessment</a> on this site '
                "walks through the specifics and shows the reasoning behind its answer. "
                "It asks for no name, no email and no phone number to see your results, "
                "and your answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-medicaid-look-back-period",
        "bridge": ("Whether a past gift still counts against your parent today is "
               "a different question from whether assisted living, memory care "
               "or skilled nursing is the right fit for them now."),
        "reviewed": "2026-12-02",
        "listed": "2026-11-17",
        "title": "Illinois Medicaid's Five-Year Look-Back and Transfer Penalties",
        "h1": "Will giving money away affect my parent&rsquo;s Illinois Medicaid eligibility?",
        "desc": ("Illinois Medicaid looks back five years for gifts and below-value "
                 "sales before paying for care. What triggers a penalty, "
                 "what does not, and when it starts."),
        "intent": "worry / paying for care",
        "answer": ("<strong>It can.</strong> Illinois HFS reviews the "
                   "<strong>60 months (five years)</strong> before your parent "
                   "applies for nursing home, Supportive Living, or Department on "
                   "Aging in-home waiver services, and a gift or a sale for less "
                   "than something was worth during that window can trigger a "
                   "<strong>penalty period</strong> &mdash; a stretch of time "
                   "Medicaid will not pay toward long-term care. Not every transfer "
                   "counts: HFS says a small gift consistent with your parent&rsquo;s "
                   "past giving will not trigger one, and a parent going into a "
                   "nursing home may transfer property to a spouse up to a limit, "
                   "which HFS raises each year and the caseworker works out once, "
                   "when your parent applies or when long-term care eligibility "
                   "is decided."),
        "sources": srcs("hfs_ltc_brochure", "hfs_ltc_clients", "hfs_spousal2026",
                        "idoa_legal"),
        "body": [
            ("The 60-month look-back, and what it looks back at", [
                "<p>Illinois HFS's own brochure for long-term care applicants, "
                "&ldquo;Long Term Services &amp; Information for Couples&rdquo; "
                "(HFS 3191), states that transfers made &ldquo;within 60 months "
                "(5 years) of the date you apply for medical coverage&rdquo; can "
                "affect eligibility for three kinds of Medicaid-paid long-term "
                "care: a <strong>nursing home</strong>, a "
                '<a href="/guides/illinois-supportive-living-program/">Supportive '
                "Living Facility</a>, and the Department on Aging&rsquo;s in-home "
                "waiver services. The brochure also states that this window used "
                "to be shorter &mdash; 36 months &mdash; until the 60-month rule "
                "took effect on 1 January 2012.</p>",
                "<p>The look-back is not a separate application your parent has to "
                "make. It is something a caseworker checks as part of the same "
                "eligibility process covered in "
                '<a href="/guides/illinois-medicaid-long-term-care/">How Illinois '
                "Medicaid pays for long-term care, and what spend-down "
                "means</a> &mdash; so a transfer made years before anyone was "
                "thinking about a nursing home can still surface the first time "
                "your parent applies.</p>",
            ]),
            ("What counts as a penalised transfer", [
                "<p>HFS states plainly that &ldquo;giving away or selling your resources for less than what they are worth may affect your eligibility,&rdquo; and that the penalty period is &ldquo;the length of time the state will not pay for your long term care services in a nursing home, SLF or home and community-based services.&rdquo; "
                "The brochure illustrates this with an example: Joe gave $80,000 "
                "to his grandchildren for college within the 60-month window, and "
                "&ldquo;may have a penalty period based on the transfers.&rdquo; "
                "The point of the example is not the dollar figure &mdash; it is "
                "that a gift made with good intentions, and no thought of Medicaid "
                "at all, is treated the same as any other transfer for less than "
                "fair value.</p>",
            ]),
            ("Transfers that do not trigger a penalty", [
                "<p>HFS carves out specific exceptions, rather than leaving the "
                "question to judgment call:</p>",
                "<ul class=\"res__list\">"
                "<li><strong>Small, consistent gifts.</strong> The brochure's own "
                "example: Martha's $15 birthday gift was not penalised because it "
                "was &ldquo;a minimal amount consistent with her past "
                "behavior.&rdquo; A pattern of modest giving kept up over years "
                "reads differently from a gift that appears only once, near an "
                "application.</li>"
                "<li><strong>Transfers to a spouse, up to a limit.</strong> When a parent goes into a nursing home, HFS states the spouse may keep the home, the car and the household furnishings, and that &ldquo;You may transfer this other property to your spouse or to someone else for the sole benefit of your spouse.&rdquo; The same paragraph limits it: &ldquo;Depending on how much property your spouse already has (not counting things like the house and the car), you may give your spouse property&rdquo; up to an amount HFS raises each year, and &ldquo;Your FCRC caseworker will tell you the actual amount you may give to your spouse.&rdquo;</li>"
                "<li><strong>Returning the property.</strong> HFS states a "
                "penalty can be eliminated by getting the transferred property "
                "back.</li></ul>",
                "<p>The brochure&rsquo;s own figure for that limit is out of date; "
                "where to find the current one is below.</p>",
            ]),
            ("When the penalty starts, and how long it lasts", [
                "<p>HFS sets the start date as &ldquo;the month of application "
                "or the month you transferred the resources, whichever is "
                "later.&rdquo; A transfer made long before anyone applies does "
                "not start a clock running early; the penalty only begins once "
                "your parent has actually applied.</p>",
                "<p>The length is tied to what the transfer would have bought: "
                "HFS states the penalty lasts while &ldquo;the uncompensated "
                "value of the transferred property would meet the monthly cost "
                "of nursing care at the private rate.&rdquo; If a second, "
                "separate transfer is found and penalised while an earlier "
                "penalty is still running, HFS states the new penalty &ldquo;begins with the month following the month the previous penalty period ends&rdquo; rather than running at the same time. HFS also states: &ldquo;You will still be entitled to other medical services during the penalty period, if you are eligible&rdquo; "
                "&mdash; it is specifically long-term-care payment that stops, "
                "not all of Medicaid. Your local Family Community Resource Center "
                "(FCRC) &mdash; the same office handling the application &mdash; "
                "is who tells you the actual length in a given case; this guide "
                "deliberately does not attempt that calculation.</p>",
            ]),
            ("A hardship option if the penalty would leave your parent without care", [
                "<p>HFS states your parent can apply for a hardship exception if "
                "a penalty would leave them without &ldquo;food, shelter, "
                "clothing or necessary medical care.&rdquo; The brochure does not "
                "set out the hardship application process in the same page this "
                "guide read, so ask the FCRC handling the application how to "
                "request one rather than assuming the process works the same way "
                "as the separate hardship waiver that exists for "
                '<a href="/guides/illinois-medicaid-estate-recovery/">estate '
                "recovery</a> after death &mdash; that is a different request, to "
                "a different part of HFS.</p>",
            ]),
            ("Figures this guide will not publish", [
                "<p>The HFS 3191 brochure itself illustrates the spousal transfer "
                "exception and a related income-diversion rule with dollar "
                "figures &mdash; but the copy this guide read dates those figures "
                "to 2015, and the brochure says of the spousal limit, &ldquo;The amount may increase each year.&rdquo; Eleven years on, this guide has no way "
                "to confirm those 2015 numbers still apply, so it will not repeat "
                "them. For the amount a spouse at home can currently keep, see "
                "the Community Spouse Resource Allowance and Community Spouse "
                "Maintenance Needs Allowance figures in "
                '<a href="/guides/illinois-medicaid-long-term-care/">How Illinois '
                "Medicaid pays for long-term care</a>, which this library "
                "verified against HFS's current 2026 notice. That notice describes "
                "the resource allowance as the maximum amount of resources a "
                "resident may transfer to a community spouse, less the "
                "spouse&rsquo;s own nonexempt resources, so the 2026 figure is "
                "the ceiling on the spousal transfer above for a couple whose "
                "allowance is worked out in 2026. HFS adds that the "
                "determination &ldquo;only occurs once&rdquo;: an amount already "
                "set at an earlier application or long-term care determination is "
                "not updated. The FCRC confirms "
                "the amount for a specific couple.</p>",
            ]),
            ("Getting legal advice before anything is moved", [
                "<p>The simplest time to ask for legal advice is before a gift, "
                "a sale or a change in who owns the home is made, not after an "
                "application has been filed. The Illinois Department on Aging "
                "states that it &ldquo;provides funding to local Area Agencies on "
                "Aging (AAA) to contract with legal aid representatives throughout "
                "the State,&rdquo; and that &ldquo;Legal aid representatives may "
                "help with a wide variety of civil law issues.&rdquo; Its page "
                "does not say who qualifies &mdash; whether your parent or you, "
                "the family member helping, can be the client &mdash; or which "
                "questions a given office takes on, so ask: "
                "&ldquo;To learn what is available in your area, contact your "
                "local AAA&rdquo; &mdash; the Department&rsquo;s map tool on the "
                "same page finds it. Among its related resources the same page "
                "also lists &ldquo;Illinois Attorney General &ndash; Legal "
                "Assistance Referrals&rdquo; and the &ldquo;Illinois State Bar "
                "Association&rdquo;. A private elder law attorney is the other "
                "route; this site does not recommend one.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>This page only covers whether a past transfer can delay "
                "Medicaid paying for care &mdash; not whether your parent needs "
                "that level of care yet, and not what happens to a home after a "
                "Medicaid recipient dies. For the first question, see "
                '<a href="/guides/levels-of-senior-care-explained/">Assisted '
                "living, memory care, skilled nursing and rehabilitation &mdash; "
                "what is the difference?</a> For the second, "
                '<a href="/guides/illinois-medicaid-estate-recovery/">Will '
                "Illinois take my parent's house after Medicaid pays for "
                "care?</a> covers that separately.</p>",
                "<p>If you are not yet sure which level of care applies, the "
                '<a href="/">free six-question assessment</a> on this site walks '
                "through that question and shows its reasoning. It asks for no "
                "name, no email and no phone number, and your answers never "
                "leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-home-care-ombudsman-program",
        "bridge": ("Knowing who to call when a paid home-care plan is going wrong "
               "is a different question from knowing whether your parent should "
               "still be living at home at all."),
        "reviewed": "2026-11-17",
        "title": "Illinois Home Care Ombudsman: Help When Home Care Isn't Working",
        "h1": "What to do when your parent's in-home care isn't working in Illinois",
        "desc": ("Illinois has an ombudsman for people getting paid help at home "
                 "through Medicaid, not only in a facility. Who it serves, what it "
                 "does, how to reach it."),
        "intent": "how-to / advocacy",
        "answer": ("If your parent is enrolled in a Dual Eligible Special Needs "
                   "Plan (D-SNP) and gets services from its managed care "
                   "organisation, or gets home care through one of four Home and Community "
                   "Based Services waivers &mdash; Persons who are Elderly, Persons "
                   "with Disabilities, Persons with Brain Injury, or Persons with "
                   "HIV or AIDS &mdash; the Illinois Department on Aging's "
                   "<strong>Home Care Ombudsman Program</strong> is an advocate for exactly this situation: a denial or "
                   "termination letter, an unresponsive care coordinator, or a "
                   "service that is not being delivered as promised. Call the "
                   "Senior HelpLine at <strong>1-800-252-8966 (711 TRS)</strong>, "
                   "press 4 for &ldquo;other services,&rdquo; and ask for a Home "
                   "Care Ombudsman."),
        "sources": srcs("idoa_hco", "idoa_ombudsman"),
        "body": [
            ("An ombudsman for people who never left home", [
                "<p>Most families who search for an Illinois &ldquo;ombudsman&rdquo; "
                "find the Long-Term Care Ombudsman Program, which advocates for "
                "residents of nursing homes and other care facilities &mdash; "
                "covered in "
                '<a href="/guides/illinois-care-facility-complaint/">How to report '
                "a problem at an Illinois care facility</a>. Fewer families know "
                "there is a separate, parallel program for people who get paid "
                "care at home instead: the Illinois Department on Aging's "
                "<strong>Home Care Ombudsman Program</strong>. The department's "
                "page on it states that in 2013 the Illinois Act on Aging authorized the Ombudsman Program to provide &ldquo;advocacy services outside of the long-term care setting,&rdquo; and that the program began "
                "providing that advocacy and assistance in 2014.</p>",
            ]),
            ("Who it actually serves", [
                "<p>This program is not for every family paying for help at home "
                "&mdash; its page describes two specific routes in. The first is "
                "anyone enrolled in a <strong>Dual Eligible Special Needs Plan "
                "(D-SNP)</strong> and receiving services through a managed care "
                "organisation. The second is anyone receiving services through "
                "one of four Illinois Home and Community Based Services (HCBS) "
                "Waiver Programs: <strong>Persons who are Elderly</strong>, "
                "<strong>Persons with Disabilities</strong>, <strong>Persons with "
                "Brain Injury</strong>, or <strong>Persons with HIV or AIDS</strong>. "
                "If your parent's home care is arranged through one of those "
                "routes, this program is built for exactly their situation.</p>",
            ]),
            ("What it can actually do for you", [
                "<p>The department describes home care ombudsmen as people who "
                "answer questions about services, help when a family has received "
                "a letter denying or terminating in-home services, and step in "
                "when a care coordinator cannot be reached. Where a provider has "
                "violated a person's rights, the program states it will "
                "&ldquo;assist in filing a grievance&rdquo; and &ldquo;work to "
                "resolve complaints.&rdquo; That makes it a place to start before "
                "a problem has become a crisis &mdash; a missed visit, a "
                "confusing notice, or a care plan that no longer matches what "
                "your parent actually needs.</p>",
            ]),
            ("How to reach one", [
                "<p>Call the Illinois Department on Aging's Senior HelpLine at "
                "<strong>1-800-252-8966</strong> (711 TRS), press 4 for &ldquo;other "
                "services,&rdquo; and ask for a Home Care Ombudsman. The "
                "department's page also lists a direct email, "
                "<strong>Aging.HCOProgram@illinois.gov</strong>, for the program "
                "itself.</p>",
            ]),
            ("What this program is not", [
                "<p>Three limits are worth knowing before you call. It is built "
                "around the two eligibility routes above &mdash; a caregiver you "
                "found and pay directly, outside Medicaid or a waiver, is a "
                "different situation. It advocates "
                "and helps resolve a problem; it does not replace an emergency "
                "response &mdash; if your parent is in immediate danger, call "
                "911 first. And it is a different program, with a different "
                "phone script, from the Long-Term Care Ombudsman Program that "
                "covers facility residents, so naming the right one when you "
                "call the Senior HelpLine gets you to the right advocate "
                "faster.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>An unresponsive care coordinator is a service problem. It is "
                "worth asking, separately, whether the underlying level of care "
                "is still the right one &mdash; see "
                '<a href="/guides/illinois-community-care-program/">Can my parent '
                "get paid help at home in Illinois?</a> for how that paid help is "
                "arranged in the first place, or take the "
                '<a href="/">free six-question assessment</a> on this site, which '
                "asks for no name, no email and no phone number, and keeps your "
                "answers on your device.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-advance-directive-power-of-attorney",
        "bridge": ("Naming who decides your parent&rsquo;s medical care is a "
               "different question from knowing what kind of care they "
               "actually need right now."),
        "reviewed": "2026-11-17",
        "title": "Illinois Advance Directive Forms and Health Care Power of Attorney",
        "h1": "Does my parent need a power of attorney for health care in Illinois?",
        "desc": ("Illinois&rsquo;s four advance directives, where to get the free "
                 "state forms, and who decides your parent&rsquo;s care if no "
                 "health care power of attorney is signed."),
        "intent": "legal planning question",
        "answer": ("<strong>No Illinois law requires one</strong>, but if your "
                   "parent never signs a Power of Attorney for Health Care, "
                   "Illinois law still appoints someone to decide for them "
                   "&mdash; in a fixed order you do not get to pick, running from "
                   "a court-appointed guardian through a spouse, adult children, "
                   "parents, siblings and grandchildren before it ever reaches a "
                   "close friend. A Power of Attorney for Health Care lets your "
                   "parent name that person themselves, while they still can."),
        "sources": srcs("idph_adv_directives", "ilaging_adv_directives",
                        "ilaging_legal_assistance"),
        "body": [
            ("The four advance directives Illinois recognises", [
                "<p>The Illinois Department of Public Health describes four "
                "separate documents, each answering a different question, and "
                "each with its own state law behind it:</p>",
                "<ul class=\"res__list\">"
                "<li><strong>Power of Attorney for Health Care</strong> &mdash; "
                "names an agent to make health care decisions when your parent "
                "cannot (Illinois Power of Attorney Act)</li>"
                "<li><strong>Living Will Declaration</strong> &mdash; states, in "
                "advance, whether to withhold or withdraw death-delaying "
                "procedures if your parent has a terminal condition and cannot "
                "say so themselves (Illinois Living Will Act)</li>"
                "<li><strong>Mental Health Treatment Preference Declaration</strong> "
                "&mdash; records consent to, or refusal of, specific mental health "
                "treatments in advance (Mental Health Treatment Preference "
                "Declaration Act)</li>"
                "<li><strong>Practitioner Orders for Life-Sustaining Treatment "
                "(POLST)</strong> &mdash; a medical order, signed by your parent "
                "(or an authorised representative) and by their attending "
                "practitioner, setting out which life-sustaining "
                "treatments to use or withhold</li>"
                "</ul>",
                "<p>None of the four is required. The Illinois Department of "
                "Public Health states plainly that &ldquo;no health care facility, health care professional or insurer can make you execute an advance directive as a condition of providing treatment or insurance.&rdquo; In its words: &ldquo;It is entirely your decision.&rdquo;</p>",
            ]),
            ("What a Power of Attorney for Health Care actually does", [
                "<p>Your parent (the <strong>principal</strong>) names an "
                "<strong>agent</strong> to make personal and health care "
                "decisions on their behalf, under the Illinois Power of Attorney "
                "Act. The Illinois Department of Public Health sets out what that "
                "agent can and cannot do:</p>",
                "<ul class=\"res__list\">"
                "<li>The agent must follow your parent&rsquo;s specific "
                "instructions, including on life-sustaining treatment and "
                "anatomical gifts</li>"
                "<li>The agent <strong>cannot be your parent&rsquo;s own health "
                "care professional or other health care provider</strong></li>"
                "<li>Unless your parent sets a time limit, the power lasts from "
                "signing until death</li>"
                "<li>Your parent can name a backup agent, and can cancel the "
                "document at any time &mdash; changes must be made in "
                "writing</li>"
                "<li>Someone other than the agent should witness the "
                "signing</li>"
                "<li>Illinois accepts an electronic copy if the signed original "
                "is unavailable</li></ul>",
                "<p>Free standard forms, including a &ldquo;Power of Attorney for Health Care&rdquo;, are published by both the Illinois Department of Public Health (which also offers Spanish versions) and the Illinois Department on Aging.</p>",
            ]),
            ("If there is no Power of Attorney, Illinois still picks someone "
             "&mdash; just not who your family might choose", [
                "<p>This is the part most families never learn until they need "
                "it. If your parent has no Power of Attorney for Health Care and "
                "loses the ability to decide, Illinois does not leave the "
                "decision to whichever relative is in the room. Under the "
                "Health Care Surrogate Act, <strong>two doctors must first "
                "certify</strong> that your parent cannot make their own "
                "decisions. Only then is a surrogate decision-maker identified "
                "&mdash; and the law picks that person from a fixed order, not "
                "from family agreement:</p>",
                "<ol class=\"res__list\">"
                "<li>Guardian of the person</li>"
                "<li>Spouse</li>"
                "<li>Adult children</li>"
                "<li>Either parent</li>"
                "<li>Adult siblings</li>"
                "<li>Adult grandchildren</li>"
                "<li>A close friend</li>"
                "<li>Guardian of the estate</li></ol>",
                "<p>That order has real limits built into it, too. A surrogate <strong>cannot</strong> tell your parent&rsquo;s health care professional to withdraw or withhold life-sustaining treatment unless your parent has a qualifying condition &mdash; a terminal condition, permanent unconsciousness, or an incurable or irreversible condition. A surrogate other than a court-appointed guardian also cannot consent to electroconvulsive therapy, psychotropic medication, or admission to a mental health facility; a surrogate may petition a court for those. A Power of Attorney for Health Care is what lets your parent choose their own decision-maker instead of relying on this default order.</p>",
            ]),
            ("The living will and the POLST answer narrower questions", [
                "<p>A <strong>Living Will</strong> only applies if your parent "
                "has a terminal condition <em>and</em> cannot state their own "
                "wishes &mdash; it does nothing before then. Illinois requires "
                "two witnesses, neither of whom can be your parent&rsquo;s own "
                "health care professional, and the Illinois Department of Public "
                "Health states that food and water cannot be withdrawn under a "
                "living will if doing so would be the only cause of death. It "
                "also does not take effect if your parent is pregnant and the "
                "treating provider believes a live birth is possible. If your "
                "parent has both a living will and a Power of Attorney for "
                "Health Care, the named agent decides &mdash; the living will "
                "only governs if that agent is unavailable.</p>",
                "<p>A <strong>POLST</strong> is different in kind, not just in "
                "name: it is a medical order, not only a statement of wishes. It "
                "needs your parent&rsquo;s signature (or an authorised "
                "representative&rsquo;s) <em>and</em> the attending "
                "practitioner&rsquo;s, and the Illinois Department of Public "
                "Health states it will not be entered into the medical record "
                "without every required signature. It can record, among other "
                "things, that cardiopulmonary resuscitation should not be "
                "attempted if your parent&rsquo;s heart or breathing stops.</p>",
            ]),
            ("What a nursing home or hospital must do — and must never do", [
                "<p>The Illinois Department of Public Health says information about the right to make an advance directive is given &ldquo;upon admission to a facility or when provision of care begins.&rdquo; No health care facility can make signing one a condition of treating your parent.</p>",
                "<p>If a facility objects to following your parent&rsquo;s "
                "directive, the Illinois "
                "Department of Public Health states it must say so and must "
                "keep providing care until your parent can be transferred to a "
                "provider who will follow it. It cannot simply stop caring for "
                "your parent while that objection stands.</p>",
            ]),
            ("Where to get the forms, and free help filling them out", [
                "<p>The Illinois Department on Aging and the Illinois Department "
                "of Public Health both publish free forms for a Power of "
                "Attorney for Health Care, a Living Will, a Mental Health "
                "Treatment Preference Declaration and a POLST. The POLST form is "
                "available in English, Arabic, Simplified and Traditional "
                "Chinese, French, Hindi, Korean, Polish and Spanish.</p>",
                "<p>Filling one out does not have to mean hiring a lawyer. The "
                "Illinois Department on Aging funds local Area Agencies on "
                "Aging to contract with legal aid representatives who, in the "
                "Department&rsquo;s own words, &ldquo;may help with a wide "
                "variety of civil law issues.&rdquo; Find the agency covering "
                "Evanston through the Department&rsquo;s AAA map tool or its "
                "provider Service Locator, or call the Senior HelpLine on "
                "<strong>" + F["ccp_line"] + "</strong> (711 TRS) to ask where to "
                "start.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>None of this decides what kind of care is right for your "
                "parent &mdash; it only decides who gets to make that call, and "
                "under what rules, once a decision has to be made. For the "
                "differences between the levels of care those decisions are "
                "actually about, see "
                '<a href="/guides/levels-of-senior-care-explained/">Assisted '
                "living, memory care, skilled nursing and rehabilitation "
                "&mdash; what is the difference?</a></p>",
                "<p>If the open question in your family is what level of care "
                'your parent needs in the first place, the <a href="/">free '
                "six-question assessment</a> on this site walks through that "
                "separately. It asks for no name, no email and no phone number, "
                "and your answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-medicare-savings-program",
        "bridge": ("Qualifying for help with a Medicare premium says nothing "
               "about what kind of care your parent actually needs, or "
               "whether assisted living is even the right next step."),
        "reviewed": "2026-11-17",
        "title": "Illinois Medicare Savings Programs: QMB, SLMB and QI Explained",
        "h1": "Can Illinois help pay my parent's Medicare premium? QMB, SLMB and QI, explained",
        "desc": ("Three Illinois programs (QMB, SLMB, QI) use Medicaid to pay "
                 "Medicare premiums. What each covers, the 2026 income and asset "
                 "limits, and how to apply."),
        "intent": "how-to / eligibility",
        "answer": ("<strong>Illinois runs three Medicare Savings Programs &mdash; QMB, "
                   "SLMB and QI &mdash; that use Medicaid to pay part or all of a "
                   "Medicare beneficiary's premium, and QMB also pays Medicare's "
                   "deductibles and coinsurance.</strong> A caseworker decides which "
                   "of the three a person qualifies for, against income and asset "
                   "limits the state republishes every April. Medicare.gov's own "
                   "advice to anyone unsure: &ldquo;Even if you don&rsquo;t think you qualify, you should still apply.&rdquo;"),
        "sources": srcs("mmsp", "ilaging_msp_chart", "hfs_qmb"),
        "body": [
            ("Three programmes that pay Medicare costs through Medicaid", [
                "<p>The Illinois Department on Aging's own chart describes the "
                "Medicare Savings Program plainly: it &ldquo;is a State Medicaid program that can help to pay Medicare premiums&rdquo; and, depending on the program, deductibles and coinsurance for Medicare beneficiaries who qualify. It is not a separate pension or a "
                "new Medicare benefit &mdash; it is Medicaid money covering part of "
                "what Medicare already charges.</p>",
                "<p>Medicare.gov describes three tiers a state runs: the "
                "<strong>Qualified Medicare Beneficiary (QMB)</strong> programme, "
                "the <strong>Specified Low-Income Medicare Beneficiary (SLMB)</strong> "
                "programme, and the <strong>Qualifying Individual (QI)</strong> "
                "programme. QMB has the widest coverage and the lowest income limit; "
                "SLMB and QI pay for less but allow higher income. Medicare.gov also "
                "lists a fourth, narrower programme called Qualified Disabled and "
                "Working Individual (QDWI), limited to a specific group of people "
                "with disabilities who returned to work and lost premium-free Part "
                "A. The Illinois chart this guide relied on for state figures does "
                "not cover QDWI, so neither does this guide.</p>",
            ]),
            ("What each programme actually pays for", [
                "<p>Illinois's own QMB brochure states that the programme covers "
                "&ldquo;payment of Medicare Part A monthly premiums when "
                "applicable,&rdquo; the Part A deductible and coinsurance, the Part "
                "B monthly premium and annual deductible, and the Part B 20 percent "
                "coinsurance. Medicare.gov adds a practical consequence for people in QMB: &ldquo;Medicare providers aren&rsquo;t allowed to bill you for services and items Medicare covers, including deductibles, coinsurance, and copayments.&rdquo;</p>",
                "<p>SLMB and QI are narrower &mdash; both pay the Part B premium "
                "only, nothing toward deductibles or coinsurance. The difference "
                "between them is mainly procedural: Medicare.gov describes QI as "
                "&ldquo;only available for people who don't qualify for any other "
                "Medicaid coverage or benefits,&rdquo; and says it requires a fresh "
                "application every year, approved first-come, first-served, with "
                "priority given to people who received it the previous year. SLMB "
                "carries no such annual reapplication requirement on the Medicare.gov "
                "page.</p>",
            ]),
            ("Illinois's income and asset limits for 2026", [
                "<p>The Department on Aging's 2026 chart gives these monthly income "
                "and resource limits: <strong>QMB</strong>, set at 100% of the "
                "federal poverty level, is <strong>$1,330 a month for one person or "
                "$1,803 for a couple</strong>, with an asset limit of $9,950 for one "
                "person or $14,910 for a couple. <strong>SLMB</strong>, at 120% FPL, "
                "is <strong>$1,596 for one person or $2,164 for a couple</strong>, "
                "same asset limits. <strong>QI</strong>, at 135% FPL, is "
                "<strong>$1,796 for one person or $2,435 for a couple</strong>, same "
                "asset limits again.</p>",
                "<p>The chart adds three notes worth repeating rather than "
                "smoothing over: the figures are &ldquo;estimates based on the "
                "Federal Poverty Level percentages,&rdquo; with the exact figures "
                "posted by the Illinois Department of Human Services each &ldquo;Early "
                "April&rdquo;; Illinois automatically disregards $25 of income (the chart&rsquo;s note: &ldquo;Add $25 to incomes because Illinois automatically disregards $25&rdquo;), so the first $25 a month is not counted against the limits above; and the asset limits shown &ldquo;do not include an additional $1,500/$3000 burial allowance deduction.&rdquo;</p>",
            ]),
            ("A set of figures this guide will not use", [
                "<p>Illinois's own QMB brochure (HFS 3352) states a monthly income "
                "limit of $1,073 for one person or $1,452 for a couple, and an asset "
                "limit of $7,970 or $11,960 with dependents &mdash; figures well "
                "below the Department on Aging's dated 2026 chart above. The "
                "brochure says these limits &ldquo;change every April&rdquo; but "
                "never states which year its own numbers reflect, which, set "
                "against a chart that is both dated and self-described as the "
                "current year's estimate, reads as an older page left live rather "
                "than a second current figure. This guide uses the dated chart and "
                "leaves the undated brochure numbers out. Confirm your parent's "
                "exact current limits when you apply, rather than relying on either "
                "number once more time has passed.</p>",
            ]),
            ("The extra benefit that comes bundled in: Extra Help", [
                "<p>Medicare.gov says people in QMB, SLMB or QI also get <strong>Extra Help</strong>, the "
                "federal programme that caps what a beneficiary pays toward Part D "
                "prescription drug costs. For 2026, Medicare.gov gives that cap as "
                "<strong>no more than $12.65 for each covered drug</strong>. So a parent approved for one of the three also gets help with prescription drug costs.</p>",
            ]),
            ("How to apply", [
                "<p>Illinois's QMB brochure directs applicants to their nearest "
                "Illinois Department of Human Services <strong>Family Community "
                "Resource Center (FCRC)</strong>, where a caseworker can help "
                "complete the application; bring a Medicare card, or a letter "
                "stating Medicare eligibility, and the FCRC will notify you in "
                "writing whether you qualify. Questions can go to the DHS Helpline "
                "on <strong>1-800-843-6154</strong> (TTY 1-866-324-5553, relay 11), "
                "Monday&ndash;Friday 8:30 a.m. to 5:00 p.m., excluding state "
                "holidays.</p>",
                "<p>The Department on Aging's 2026 chart names a second route: it "
                "tells applicants &ldquo;you can apply at: "
                "https://abe.illinois.gov/,&rdquo; the state's online Application "
                "for Benefits Eligibility portal. This guide did not independently "
                "open that site to describe what the application screens look like, "
                "so treat it as a name and address to go to, not a description this "
                "guide can vouch for beyond what the chart itself says.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>A Medicare Savings Program only ever touches a Medicare "
                "premium, deductible or coinsurance &mdash; it has nothing to do "
                "with paying for assisted living, memory care or a nursing home. "
                "For that much larger kind of Medicaid help, see "
                '<a href="/guides/illinois-medicaid-long-term-care/">How Illinois '
                "Medicaid pays for long-term care</a>, and for what Medicare itself "
                "will and will not cover, see "
                '<a href="/guides/does-medicare-pay-for-senior-care/">Does Medicare '
                "pay for assisted living or nursing home care?</a></p>",
                "<p>If the real question is what level of care your parent needs in "
                'the first place, the <a href="/">free six-question assessment</a> '
                "on this site walks through that separately. It asks for no name, "
                "no email and no phone number, and your answers never leave your "
                "device.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-pace-program",
        "bridge": ("PACE is worth understanding even where it does not yet reach, "
               "because the question it answers &mdash; can my parent get full "
               "medical and personal care without leaving home &mdash; is the "
               "same question every setting on this site is trying to answer."),
        "reviewed": "2026-11-25",
        # Joined the library on this date; re-read in full on the review date above
        # (accuracy audit, 25 Nov 2026). Keeps the library-level dates where they were.
        "listed": "2026-11-17",
        "title": "What Is PACE, and Can a Parent in Evanston Use It?",
        "h1": "What is PACE, and can a parent in Evanston use it?",
        "desc": ("PACE coordinates full medical and personal care so an older adult "
                 "can stay at home. Illinois runs it in five regions so far; "
                 "Evanston isn&rsquo;t one yet."),
        "intent": "benefits availability question",
        "answer": ("<strong>Not yet, if the question is Evanston specifically.</strong> "
                   "PACE &mdash; the <strong>Program of All-Inclusive Care for the "
                   "Elderly</strong> &mdash; is a joint Medicare and Medicaid programme "
                   "that pays for full medical care, prescription drugs, adult day "
                   "service and more so that an older adult who would otherwise need a "
                   "nursing home can stay in the community. Illinois HFS runs it in five "
                   "regions, and its own zip-code tool for finding a local PACE "
                   "organisation does not list any of Evanston's residential zip codes "
                   "(60201, 60202, 60203, 60208) as of this review. The programme is "
                   "still rolling out, so this guide shows where it operates today and "
                   "how to check again yourself."),
        "sources": srcs("hfs_pace", "hfs_pace_zip", "hfs_pace_orgs", "mpace"),
        "body": [
            ("What PACE actually is", [
                "<p>Illinois HFS describes PACE as &ldquo;comprehensive health "
                "services for seniors living in the community&rdquo; who &ldquo;would "
                "otherwise qualify to live in a nursing facility.&rdquo; Medicare.gov "
                "sets out four conditions a person has to meet: be <strong>at least "
                "55</strong>; live in the service area of a PACE organisation, since "
                "PACE is only available in some states that offer it under Medicaid, "
                "and then only in the specific local areas a PACE organisation actually "
                "covers; need a <strong>nursing-home level of care</strong>, which the "
                "state certifies; and be able to <strong>live safely in the "
                "community</strong> with PACE's help.</p>",
                "<p>Each PACE organisation runs a physical centre &mdash; HFS describes "
                "a primary care clinic together with space for recreation, therapy, "
                "socialising, personal care and dining &mdash; and is responsible for "
                "coordinating a participant's care everywhere it happens: at that "
                "centre, at home, or in a hospital or long-term care admission when one "
                "is needed. That round-the-clock coordination, not any single service on "
                "the list, is what makes PACE different from the home-care and "
                "day-service programmes this site already covers.</p>",
            ]),
            ("What it covers, and what it costs", [
                "<p>Medicare.gov says PACE covers all Medicare- and Medicaid-covered "
                "care, plus anything else a participant's own PACE care team decides "
                "they need. The page names prescription drugs, adult day primary care (including meals and recreational therapy), and transportation to the PACE centre "
                "and to medical appointments among the services included.</p>",
                "<p>Cost depends on what the participant already has. With Medicaid, there is <strong>no monthly premium</strong> for PACE. With Medicare but no Medicaid, a participant pays a monthly premium for the long-term-care part of the benefit plus a premium for Part D drugs. "
                "With neither, a person can pay the PACE organisation's premium "
                "directly. Whichever of those applies, Medicare.gov states that "
                "<strong>no participant pays a deductible, copayment or coinsurance</strong> "
                "for any drug, service or care their PACE team approves.</p>",
                "<p>One trade-off worth knowing before applying: PACE replaces other "
                "Medicare drug coverage rather than sitting alongside it. Medicare.gov "
                "says that enrolling in a separate Medicare drug plan while in PACE gets "
                "a participant disenrolled from PACE &mdash; the two cannot run "
                "together.</p>",
            ]),
            ("Where PACE operates in Illinois today", [
                "<p>HFS names five Illinois regions: <strong>West Chicago, South "
                "Chicago, Southern Cook County, Peoria and East St. Louis</strong>. Its "
                "own page says PACE services &ldquo;began becoming available in some "
                "regions beginning mid-2024&rdquo; &mdash; this is a recent, rolling "
                "launch, not a programme that has covered the whole state for years.</p>",
                "<p>HFS's designated-organisations page names who runs each region: "
                "Kinship PACE of Illinois, LLC and Lawndale Christian Health Center for "
                "West Side Chicago; Habitat Health at Annie's Place and Esperanza "
                "Health Centers for South Side Chicago; BoldAge PACE Illinois for "
                "Southern Cook County; OSF HealthCare System for Peoria; and Habitat "
                "Health at Stella's Place for East St. Louis. The page describes Kinship specifically as &ldquo;a "
                "new entrant into the Illinois health care delivery system&rdquo; "
                "&mdash; so a family calling any of these should ask directly whether it "
                "is actually taking participants yet, rather than assume active service "
                "from being named on the list.</p>",
                "<p>HFS's own zip-code search is how the state tells a family whether "
                "PACE reaches them, and the tool itself warns up front that PACE "
                "&ldquo;may not be available in your area.&rdquo; This guide checked it "
                "directly: none of Evanston's residential zip codes &mdash; 60201, "
                "60202, 60203 and 60208 &mdash; appear on that list. Southern Cook County is the nearest named region, and none of the zip codes on the state&rsquo;s list is an Evanston one.</p>",
            ]),
            ("A figure this guide will not guess at", [
                "<p>Families will want to know what the Medicare-only premium actually "
                "costs. Medicare.gov says a Medicare-only participant pays a monthly premium for the long-term-care part plus a Part D premium, but gives no dollar figure or formula for either one. A premium that varies by "
                "organisation and by an individual's own Medicare status is not a "
                "number this guide can publish responsibly, so it will not estimate "
                "one. Ask the specific PACE organisation "
                "covering your area, before assuming a cost in either direction.</p>",
            ]),
            ("If PACE is not reachable from Evanston yet", [
                "<p>Because the zip-code tool above is literally how the state keeps "
                "this current, and the programme is explicitly still expanding region "
                "by region, it is worth re-checking that page yourself every so often "
                "rather than treating today's answer as permanent &mdash; a page "
                "written this month can be out of date by next year in a way a static "
                "fact rarely is.</p>",
                "<p>In the meantime, two Illinois programmes already reach Evanston. "
                "For paid help at home &mdash; homemaker service, adult day service, "
                "emergency response &mdash; see "
                '<a href="/guides/illinois-community-care-program/">Can my parent get '
                "paid help at home in Illinois?</a> For Medicaid-funded care in an "
                "assisted-living-style setting, which is not limited to PACE's five "
                "regions, see "
                '<a href="/guides/illinois-supportive-living-program/">Illinois '
                "Supportive Living Program, explained</a>. Neither one coordinates care "
                "as tightly as PACE is designed to, but both are available to an "
                "Evanston family now rather than on a future expansion.</p>",
                "<p>If the open question in your family is which of these settings "
                'actually fits your parent, the <a href="/">free six-question '
                "assessment</a> on this site walks through that separately. It asks "
                "for no name, no email and no phone number, and your answers never "
                "leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "medicare-home-health-care",
        "bridge": ("Qualifying for Medicare&rsquo;s home health benefit turns on a "
               "doctor&rsquo;s definition of &ldquo;skilled&rdquo; and "
               "&ldquo;homebound&rdquo; &mdash; not on whether your parent is safe "
               "to leave alone, which is usually the real question a family is "
               "asking."),
        "reviewed": "2026-12-01",
        "listed": "2026-11-17",
        "title": "Does Medicare Pay for a Home Health Aide or Nurse at Home?",
        "h1": "Does Medicare pay for a home health aide or nurse at home?",
        "desc": ("With Original Medicare, your parent pays $0 for covered home health "
                 "visits, only for skilled care while homebound. A home health aide "
                 "alone is not covered."),
        "intent": "coverage question",
        "answer": ("<strong>Only for skilled care, and only while your parent is "
                   "homebound.</strong> With Original Medicare, your parent pays "
                   "<strong>$0</strong> for a covered home health visit from a "
                   "Medicare-certified agency (in a Medicare Advantage or other "
                   "Medicare health plan, check with the plan), but Medicare "
                   "covers one only when a doctor or other health care provider (like "
                   "a nurse practitioner) who has seen your parent in person orders <em>intermittent, skilled</em> nursing or therapy "
                   "and confirms your parent is homebound. A home health aide for "
                   "bathing, feeding or help walking is covered only alongside that "
                   "skilled care &mdash; Medicare does not pay for an aide, or for "
                   "ongoing personal care, by itself."),
        "sources": srcs("mhha", "mcosts", "medicare_fast_appeals", "medicare_appeals_original"),
        "body": [
            ("What the home health benefit actually covers", [
                "<p>Medicare.gov describes home health as a defined set of services "
                "delivered at home by a <strong>Medicare-certified home health "
                "agency</strong>, not a general-purpose way to pay for help at home. "
                "What is covered:</p>",
                "<ul class=\"res__list\">"
                "<li><strong>Skilled nursing care</strong> &mdash; &ldquo;medically "
                "necessary part-time or intermittent skilled nursing care,&rdquo; such "
                "as wound care, injections, IV or nutrition therapy, and monitoring an "
                "unstable health condition</li>"
                "<li><strong>Physical, occupational and speech-language therapy</strong> "
                "&mdash; if certain conditions are met</li>"
                "<li><strong>Medical social services</strong></li>"
                "<li><strong>Home health aide services</strong> &mdash; part-time or "
                "intermittent, and, in Medicare.gov&rsquo;s words, <strong>&ldquo;only if you&rsquo;re also getting skilled nursing care, physical therapy, speech-language pathology services, or occupational therapy at the same time&rdquo;</strong>. Examples given are bathing or grooming, feeding and help with walking</li>"
                "<li><strong>Injectable osteoporosis drugs</strong> for women who meet "
                "certain criteria</li>"
                "<li><strong>Durable medical equipment and medical supplies</strong> "
                "for use at home</li></ul>",
                "<p>Read that aide line again: aide help is covered <strong>only alongside</strong> skilled care. The next two sections explain why that one condition decides so much of what follows.</p>",
            ]),
            ("The test that decides it: skilled need and homebound, both at once", [
                "<p>Medicare.gov sets out conditions that all have to hold before a "
                "home health visit is covered:</p>",
                "<ul class=\"res__list\">"
                "<li><strong>A skilled need.</strong> Your parent needs part-time or "
                "intermittent skilled nursing or therapy &mdash; not an ongoing, "
                "open-ended need for help</li>"
                "<li><strong>Homebound status, both parts at once.</strong> Leaving "
                "home is not recommended, or your parent has trouble leaving without "
                "help, because of an illness or injury; <strong>and</strong> your "
                "parent is normally unable to leave home, and leaving takes a lot of effort. Leaving for medical treatment, or for short, infrequent non-medical reasons, is allowed, and so is attending adult day care</li>"
                "<li><strong>A face-to-face encounter.</strong> A doctor or health care provider (like a nurse practitioner) &ldquo;must see you in person and confirm you need home health care&rdquo;</li>"
                "<li><strong>A doctor&rsquo;s order</strong>, carried out by a "
                "Medicare-certified home health agency</li></ul>",
                "<p>Occupational therapy has its own rule worth knowing: a doctor or health care provider must first order it along with nursing care, physical therapy or speech-language pathology, and after that, Medicare.gov says, &ldquo;you can keep getting occupational therapy on its own.&rdquo;</p>",
            ]),
            ("What it has never covered, however much the need", [
                "<p>Medicare.gov lists this explicitly as not covered by the home "
                "health benefit:</p>",
                "<ul class=\"res__list\">"
                "<li><strong>24-hour-a-day care</strong> at home</li>"
                "<li><strong>Home meal delivery</strong></li>"
                "<li><strong>Homemaker services</strong> &mdash; shopping, cleaning "
                "&mdash; that are unrelated to the care plan</li>"
                "<li><strong>Custodial or personal care, such as help with bathing or "
                "dressing, when that is the only care needed</strong></li></ul>",
                "<p>That last line is the one families run into. A home health aide is "
                "part of this benefit only as long as skilled nursing or therapy is "
                "also underway. The moment the skilled need ends &mdash; a wound heals, "
                "a therapy goal is met &mdash; the aide visits built around it generally "
                "end too, even if the bathing or dressing help your parent needs has "
                "not gone anywhere. Ongoing, non-medical personal care at home in "
                "Illinois is a different programme with a different eligibility test: "
                'see <a href="/guides/illinois-community-care-program/">Can my parent '
                "get paid help at home in Illinois?</a></p>",
            ]),
            ("What it costs", [
                "<p>Medicare.gov states the cost of the core benefit in five words: "
                "&ldquo;You pay nothing for covered home health services.&rdquo; That "
                "is $0 coinsurance and $0 copayment for a qualifying visit &mdash; not "
                "a reduced rate.</p>",
                "<p>The exception is equipment, not care. For Medicare-covered durable "
                "medical equipment supplied as part of home health, you pay <strong>20% "
                "of the Medicare-approved amount</strong> after you meet the Part B "
                "deductible, which is <strong>" + F["partB_deductible"] +
                "</strong> for 2026.</p>",
                "<p>Before giving your parent a service Medicare won&rsquo;t cover, the agency should give an Advance Beneficiary Notice (ABN) saying so. Ask for it in writing before agreeing to "
                "anything the agency describes as extra.</p>",
                "<p>These are the terms of Original Medicare. If your parent gets "
                "Medicare through a Medicare Advantage plan or another Medicare health "
                "plan, Medicare.gov says to check with the plan about its home health "
                "benefits.</p>",
            ]),
            ("How much care, and how often", [
                "<p>If your parent qualifies, Medicare.gov says visits are "
                "<strong>unlimited</strong> &mdash; there is no cap on the number of "
                "home health visits over time, only on the intensity of any single "
                "period of care.</p>",
                "<p>That intensity cap: skilled nursing and home health aide services "
                "combined generally run up to <strong>8 hours a day and 28 hours a "
                "week</strong>. A short-term increase &mdash; under 8 hours a day, up "
                "to 35 hours a week &mdash; is allowed if your parent&rsquo;s provider "
                "decides it is necessary. Both figures explain the line above about "
                "24-hour care: this benefit is built around scheduled, intermittent "
                "visits, not a presence in the home around the clock, at any "
                "funding level.</p>",
            ]),
            ("If the agency says Medicare home health visits are ending", [
                "<p>When a home health agency plans to stop covered visits, "
                "Medicare.gov lists the home health agency among the providers "
                "where a fast appeal applies. Your parent should be given a "
                "written notice, the &ldquo;Notice of Medicare Non-Coverage,&rdquo; "
                "and Medicare.gov states you should get it &ldquo;at least 2 days "
                "before covered services end.&rdquo; Its instruction: &ldquo;If "
                "you don&rsquo;t get this notice, ask for it.&rdquo;</p>",
                "<p>To appeal, follow the instructions on the Notice of Medicare "
                "Non-Coverage &ldquo;no later than noon the day before the "
                "termination date listed on the notice.&rdquo; The appeal goes to "
                "the independent reviewer named on the notice (the BFCC-QIO). If "
                "the reviewer agrees the visits are ending too soon, Medicare.gov "
                "states: &ldquo;Depending on your care needs, Medicare may continue "
                "to cover&rdquo; them, &ldquo;except for applicable coinsurance or "
                "deductibles.&rdquo; If "
                "the reviewer agrees the visits should end, Medicare.gov states: "
                "&ldquo;You won&rsquo;t be responsible for paying for any SNF, "
                "HHA, CORF, or hospice services provided before the coverage end "
                "date on the &lsquo;Notice of Medicare Non-Coverage.&rsquo; If you "
                "continue to get services after the coverage end date, you may "
                "have to pay for those services.&rdquo;</p>",
                "<p>If the noon deadline is missed and your parent is in a "
                "Medicare health plan, such as a Medicare Advantage Plan, "
                "Medicare.gov states &ldquo;you can request a fast reconsideration "
                "from your plan, but services will only be covered if there&rsquo;s "
                "a decision issued in your favor.&rdquo; The Fast appeals page does "
                "not say what applies after a missed deadline with Original "
                "Medicare. Medicare.gov&rsquo;s page on appeals in Original "
                "Medicare describes the standard appeal of a claim: start from the "
                "Medicare Summary Notice (MSN), and &ldquo;You must file your "
                "appeal by the date in the MSN.&rdquo; It adds, for that MSN date "
                "(not the noon fast-appeal deadline): &ldquo;If you miss "
                "the deadline for appealing, you may still file an appeal and get a "
                "decision if you can show good cause for missing the "
                "deadline&rdquo;. The Fast appeals page also says: &ldquo;You may "
                "need to start a separate appeals process for any items or services "
                "you get after the decision to end services.&rdquo; If the noon "
                "deadline has passed, call the reviewer named on the notice, or "
                "1-800-MEDICARE, straight away. "
                "For the whole process, who to call and what happens after you "
                "call, see <a href=\"/guides/medicare-fast-appeal-hospital-rehab-discharge/\">"
                "how a Medicare fast appeal works</a>.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>This site now covers three different ways Medicare pays for care, "
                "and they answer three different questions. "
                '<a href="/guides/does-medicare-pay-for-senior-care/">Does Medicare pay '
                "for assisted living or nursing home care?</a> covers a short-term "
                "skilled stay <em>inside a facility</em> after a qualifying hospital "
                "stay. "
                '<a href="/guides/medicare-hospice-benefit-explained/">Does Medicare pay '
                "for hospice care at home?</a> covers comfort care once a doctor "
                "certifies six months or less to live. This guide is the third: skilled "
                "nursing or therapy visits <em>at home</em>, for a parent who is "
                "homebound but not terminally ill and not in a facility.</p>",
                "<p>If what your parent actually needs is ongoing help with bathing, "
                "meals or supervision &mdash; rather than a nurse or therapist &mdash; "
                "none of Medicare&rsquo;s coverage answers that. The "
                '<a href="/">free six-question assessment</a> on this site asks about '
                "that kind of need directly. It asks for no name, no email and no phone "
                "number, and your answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "medicare-extra-help-prescription-drug-costs",
        "bridge": ("Paying less for a parent's prescriptions says nothing "
                   "about whether assisted living, home care or a nursing "
                   "home is the level of care they actually need."),
        "reviewed": "2026-11-25",
        "listed": "2026-11-17",
        "title": "Medicare Extra Help: Lowering a Parent's Prescription Drug Costs",
        "h1": "Does your parent qualify for Extra Help with Medicare drug costs?",
        "desc": ("Extra Help lowers Medicare Part D costs for people with limited "
                 "income. Who qualifies automatically, the 2026 limits, 2027 "
                 "copays, and how to apply."),
        "intent": "eligibility / how-to",
        "answer": ("<strong>Extra Help is a Medicare program that pays some or "
                   "all of a Part D prescription drug plan's premium, "
                   "deductible and copays for someone with limited income and "
                   "resources.</strong> Medicare.gov states that &ldquo;some "
                   "people qualify for Extra Help automatically, and other "
                   "people have to apply&rdquo; &mdash; automatic qualification "
                   "comes with full Medicaid, a Medicare Savings Program, or "
                   "Supplemental Security Income (SSI). Anyone else is compared "
                   "against an income and resource limit the page restates "
                   "every year."),
        "sources": srcs("extra_help", "msp_extra_help_link"),
        "body": [
            ("What Extra Help actually pays for", [
                "<p>Medicare.gov describes &ldquo;Extra Help&rdquo; as "
                "&ldquo;a Medicare program to help people with limited income "
                "and resources pay Medicare drug coverage (Part D)&rdquo; "
                "costs, specifically premiums, deductibles, coinsurance and "
                "other costs. It is not a separate drug plan &mdash; it "
                "reduces what a parent already owes on whatever Part D plan "
                "they are enrolled in, and someone receiving it does not pay "
                "the Part D late enrollment penalty that otherwise applies to "
                "people who delay signing up.</p>",
            ]),
            ("Who qualifies automatically, and who has to apply", [
                "<p>The page states plainly: &ldquo;Some people qualify for "
                "Extra Help automatically, and other people have to "
                "apply.&rdquo; Automatic qualification comes from any one of "
                "three things: full-benefit Medicaid, state help paying a "
                "Part B premium through a Medicare Savings Program (QMB, SLMB "
                "or QI &mdash; see "
                '<a href="/guides/illinois-medicare-savings-program/">Can '
                "Illinois help pay my parent's Medicare premium?</a>), or "
                "Supplemental Security Income (SSI). If none of those apply, "
                "Medicare.gov is direct about the alternative: &ldquo;In most "
                "cases, to qualify for Extra Help, you must have income and "
                "resources below a certain limit.&rdquo;</p>",
                "<p>Medicare.gov's own page on Medicare Savings Programs "
                "confirms the link from the other direction: under each of "
                "QMB, SLMB and QI it states, &ldquo;You'll also get Extra "
                "Help paying for your prescription drugs,&rdquo; framed as "
                "something that comes with qualifying for the premium "
                "programme rather than a second application to fill out.</p>",
            ]),
            ("The 2026 income and resource limits", [
                "<p>For someone applying on income and resources rather than "
                "qualifying automatically, Medicare.gov's 2026 figures are: "
                "for one person, an income limit of <strong>$23,940</strong> "
                "and a resource limit of <strong>$18,090</strong>; for a "
                "married couple, an income limit of <strong>$32,460</strong> "
                "and a resource limit of <strong>$36,100</strong>. The page asks separately about Alaska and Hawaii without giving figures for them, and links out to its own "
                "definitions of what counts as income and what counts as a "
                "resource &mdash; this guide did not open those linked pages, "
                "so treat the categories, not just the totals, as worth "
                "checking directly before assuming a parent is over or under "
                "the line.</p>",
            ]),
            ("What it actually costs once you qualify, for 2027", [
                "<p>Medicare.gov lists these as the costs under Extra Help "
                "for 2027: a plan premium of <strong>$0</strong>, a plan "
                "deductible of <strong>$0</strong>, and at a plan's "
                "participating pharmacies, <strong>up to $5.80 for each "
                "generic drug</strong> and <strong>up to $14.40 for each "
                "brand-name drug</strong>. Once total drug costs &mdash; "
                "including certain payments made on a person's behalf, such "
                "as through Extra Help itself &mdash; reach "
                "<strong>$2,400</strong>, the page states a parent will "
                "&ldquo;pay $0 for each covered drug&rdquo; for the rest of "
                "the year. Someone who also has full Medicaid coverage and is "
                "enrolled in the Qualified Medicare Beneficiary (QMB) program "
                "pays even less: the page gives that figure as <strong>no "
                "more than $4.90 for each covered drug</strong>.</p>",
                "<p>These are the figures as published for 2027; the income "
                "and resource limits above are the ones the same page "
                "currently states for 2026. Confirm both against the live "
                "page before relying on either, since Medicare republishes "
                "both sets of numbers on its own schedule.</p>",
            ]),
            ("How to apply, and what happens once you do", [
                "<p>Medicare.gov is specific about the route: &ldquo;If you "
                "don't get Extra Help automatically, you can apply for "
                "it&rdquo; through Social Security, and the page's own "
                "application link points to ssa.gov. This guide did not "
                "independently open the Social Security site to verify what "
                "the application screens look like, so treat "
                "ssa.gov/medicare/part-d-extra-help as a name and address to "
                "go to, not a page this guide can describe first-hand. "
                "Illinois's own "
                '<a href="/guides/illinois-senior-health-insurance-program/">'
                "Senior Health Insurance Program</a> is that program here: Medicare.gov says you can also contact your local State Health Insurance Assistance Program (SHIP) to get free help applying.</p>",
                "<p>Applying for Extra Help and a Medicare Savings Program "
                "can happen at the same time: the page states that Social "
                "Security &ldquo;will send information to your state to "
                "initiate an MSP application&rdquo; unless the applicant says "
                "not to on the Extra Help form itself. Once approved, Extra Help runs through 31 December even if income changes mid-year, and someone who still meets the limits keeps it into the next year; if no notice comes from Medicare or Social Security, Extra Help and the same plan simply continue. Anyone can reapply at any time if "
                "income or resources change.</p>",
                "<p>If a parent who qualifies has no Medicare drug plan yet, "
                "Medicare.gov says it will enroll them in one automatically, "
                "and they can pick a different plan if they want. It also "
                "says that while most people can switch plans only at certain "
                "times of the year, someone who has Medicaid or gets Extra "
                "Help may be able to change drug coverage once per month.</p>",
            ]),
            ("If a pharmacy charges the wrong amount, or there is a gap before coverage starts", [
                "<p>Medicare.gov's advice if a pharmacy charges more than the "
                "Extra Help amount is to contact the drug plan directly, "
                "which may ask for proof of Extra Help, and to tell the plan "
                "how many days of medication are left on hand; "
                "1-800-MEDICARE (1-800-633-4227, TTY 1-877-486-2048) is the "
                "number the page gives if the plan does not resolve it.</p>",
                "<p>For the gap between qualifying and actually being "
                "enrolled in a Part D plan, the page describes Medicare's "
                "Limited Income Newly Eligible Transition (LI NET) Program as "
                "giving &ldquo;temporary Medicare Part D drug coverage to "
                "people who qualify for Extra Help or Medicaid but who "
                "aren't enrolled in a Medicare drug plan yet,&rdquo; and says "
                "a person may be able to get some money back for covered "
                "Part D drugs paid for after qualifying for LI NET, if the "
                "receipts are kept. The number given for "
                "LI NET is <strong>1-800-783-1307</strong> (TTY 711), "
                "8 a.m. to 7 p.m. Eastern.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>Extra Help only ever touches a Part D drug plan's "
                "premium and copays &mdash; it has nothing to do with paying "
                "for assisted living, home care or a nursing home. For help "
                "with a Medicare premium itself, see "
                '<a href="/guides/illinois-medicare-savings-program/">Can '
                "Illinois help pay my parent's Medicare premium? QMB, SLMB "
                "and QI, explained</a>, and for the much larger question of "
                "Medicaid paying for long-term care, see "
                '<a href="/guides/illinois-medicaid-long-term-care/">How '
                "Illinois Medicaid pays for long-term care</a>.</p>",
                "<p>If the real question is what level of care your parent "
                'needs in the first place, the <a href="/">free six-question '
                "assessment</a> on this site walks through that separately. "
                "It asks for no name, no email and no phone number, and your "
                "answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-home-delivered-meals",
        "bridge": ("Knowing your parent can get a meal delivered to the door is a "
               "different question from knowing whether living alone, even "
               "well-fed, is still safe."),
        "reviewed": "2026-11-17",
        "title": "Can My Parent Get Home-Delivered Meals in Illinois?",
        "h1": "Can my parent get home-delivered meals in Illinois?",
        "desc": ("Illinois funds home-delivered meals and group dining for adults "
                 "60 and over. What the program provides, what its page does not "
                 "say, and how to reach it."),
        "intent": "staying at home",
        "answer": ("Likely yes. The Illinois Department on Aging funds a "
                   "<strong>Senior Nutrition Program</strong> that pays local "
                   "providers to deliver meals to the homes of older adults, "
                   "alongside group dining at community sites. The "
                   "department's own page states this is for "
                   "<strong>older adults age 60 and up</strong> &mdash; it does "
                   "not publish an income limit or a fee for the service. You "
                   "do not apply to the state directly; you contact your local "
                   "<strong>Area Agency on Aging</strong> or a nutrition "
                   "provider in your area; the department&rsquo;s map tool finds both, and its Senior HelpLine is listed on the same page."),
        "sources": srcs("idoa_nutrition", "idoa_aaa"),
        "body": [
            ("What the Senior Nutrition Program actually provides", [
                "<p>The Illinois Department on Aging funds local providers "
                "under what it calls the Senior Nutrition Program, with two "
                "main services. <strong>Home-delivered meals</strong> are "
                "brought to an older adult's home, largely by volunteers. "
                "<strong>Group, or congregate, dining</strong> happens at "
                "around 400 sites statewide &mdash; senior centres, churches, "
                "senior housing, community buildings, and in some areas "
                "restaurants and food trucks.</p>",
                "<p>The department states that every meal served under the "
                "programme must provide at least one-third of the daily "
                "recommended dietary allowances. The department also links a nutrition screening, available in Spanish too, and lists education, counselling, cooking classes and other nutrition-related activities.</p>",
                "<p>A related benefit on the same page is the "
                "<strong>Senior Farmers Market Nutrition Program</strong>: "
                "in 37 counties, eligible seniors receive checks, distributed "
                "at local senior facilities, that can be redeemed for fresh "
                "produce at participating farmers' markets during a season "
                "the department runs from 10 July to 31 October. Ask your "
                "local Area Agency on Aging whether your county is one of "
                "the 37 and whether your parent qualifies.</p>",
            ]),
            ("Who qualifies, and what this guide will not publish", [
                "<p>The department's nutrition page states home-delivered "
                "meals are for <strong>older adults age 60+</strong>. It does "
                "not state an income test for either home-delivered meals or "
                "group dining, and it does not state a fee or a suggested "
                "donation amount on that page. Rather than guess at a cost or "
                "an income cut-off the state's own page does not give, this "
                "guide leaves both out &mdash; ask the provider you are "
                "referred to what, if anything, is asked of your household "
                "when you sign up.</p>",
                "<p>The page also does not say whether a waiting list exists "
                "in any given area, or how long it typically takes to start "
                "receiving meals once contacted. This guide will not predict your parent's wait from a "
                "state webpage that does not address it. Ask the local agency "
                "directly when you call.</p>",
            ]),
            ("Finding the agency that covers Evanston", [
                "<p>Illinois delivers this programme through a network of "
                "<strong>Area Agencies on Aging</strong>, each covering a "
                "Planning and Service Area the department has drawn across "
                "the state. The department's own Area Agencies on Aging page "
                "lets you find yours by clicking a map, browsing a list, or opening a list of counties &mdash; and it lists "
                "Cook County twice, once for the City of Chicago and once "
                "for suburban Cook County, so Evanston families need to pick "
                "the entry that actually matches a north-suburban address, "
                "not the Chicago one.</p>",
                "<p>The department's map-based lookup tool is not something "
                "this guide can read and quote text from, so it will not "
                "name a specific agency, address or direct phone number here "
                "that it did not itself verify on the page. The department&rsquo;s nutrition page says to contact your Area Agency on Aging or a nutrition provider in your area, and it also lists the <strong>Senior HelpLine</strong> at <strong>1-800-252-8966 (711 TRS)</strong> if you would rather ask by phone.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>This is a different programme from the one most families "
                "find first. "
                '<a href="/guides/illinois-community-care-program/">Can my '
                "parent get paid help at home in Illinois?</a> covers "
                "homemaker help, adult day service and emergency response "
                "through the Community Care Program, which runs on its own "
                "asset and need test. The nutrition programme described here is a separate programme, and its page states no income test, unlike the Community Care Program.</p>",
                "<p>If the person who needs support is the one doing the "
                "caring rather than the one being cared for, see "
                '<a href="/guides/illinois-family-caregiver-support-program/">Is '
                "there help for the caregiver, not just the parent?</a></p>",
                "<p>If the open question in your family is whether home is "
                "still the right setting at all, rather than whether a meal "
                'can get delivered to it, the <a href="/">free six-question '
                "assessment</a> on this site walks through that separately. "
                "It asks for no name, no email and no phone number, and your "
                "answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-elder-abuse-reporting",
        "bridge": ("Reporting a suspected problem is a different question from "
               "deciding whether the living situation that let it happen can "
               "still be made safe."),
        "reviewed": "2026-11-17",
        "title": "What to Do About Suspected Elder Abuse or Neglect at Home in Illinois",
        "h1": "What to do about suspected elder abuse or neglect at home in Illinois",
        "desc": ("Illinois Adult Protective Services takes reports of abuse, "
                 "neglect, exploitation and self-neglect at home, 24 hours a day. "
                 "Who it covers and what happens next."),
        "intent": "how-to / safety",
        "answer": ("Call the Illinois <strong>Adult Protective Services (APS) "
                   "hotline at 1-866-800-1409</strong>, 24 hours a day (711 for "
                   "Illinois Relay). The Illinois Department on Aging says APS "
                   "&ldquo;investigates reports of abuse, neglect, exploitation, "
                   "and self-neglect of adults age 60 or older, and adults age "
                   "18-59 with disabilities living in the community.&rdquo; That "
                   "last phrase matters: a problem with the care inside a nursing home "
                   "or assisted living facility goes to the Long-Term Care "
                   "Ombudsman or the Illinois Department of Public Health "
                   "instead. The exception, in the Department on Aging&rsquo;s "
                   "words: if a facility resident is abused outside the "
                   "facility, or financially exploited, by a family member, "
                   "caregiver or another person with a relationship to them, "
                   "&ldquo;the APS Program may respond.&rdquo;"),
        "sources": srcs("idoa_aps_program", "idoa_aps_definitions", "idoa_engage",
                        "idoa_e2c_ombudsman", "idoa_abuse_reporting"),
        "body": [
            ("Two different hotlines, and this guide is about one of them", [
                "<p>Illinois splits elder-safety reporting the same way it "
                "splits facility complaints: by where the person lives. If "
                "your parent lives in their own home, an apartment, or with "
                "family &mdash; anywhere outside a licensed care facility "
                "&mdash; the Illinois Department on Aging's <strong>Adult "
                "Protective Services</strong> program is the state channel "
                "(and, as the answer above says, it may also respond when a "
                "facility resident is abused outside the facility, or "
                "financially exploited, by a family member, caregiver or "
                "another person with a relationship to them; the Department on "
                "Aging&rsquo;s brochure adds that &ldquo;The resident may choose "
                "to work with the APS Program and/or the Ombudsman Program in "
                "this situation.&rdquo;). "
                "Its own programme page states it &ldquo;investigates reports "
                "of abuse, neglect, exploitation, and self-neglect of adults "
                "age 60 or older, and adults age 18-59 with disabilities "
                "living in the community.&rdquo;</p>",
                "<p>A concern about the care a nursing home or assisted living "
                "community gives is a different problem with a different number "
                "&mdash; the Long-Term Care Ombudsman Program or the Illinois "
                "Department of Public Health's Central Complaint Registry, "
                "both covered in "
                '<a href="/guides/illinois-care-facility-complaint/">How to '
                "report a problem at an Illinois care facility</a>. That "
                "guide notes an unexplained number &mdash; "
                "<strong>1-866-800-1409</strong> &mdash; sitting on the "
                "Ombudsman Program's page without any description of what it "
                "reaches. Having now read the Department on Aging's own APS "
                "page, that number is the Adult Protective Services hotline "
                "described here, not a facility line.</p>",
            ]),
            ("What counts as abuse, neglect, exploitation and self-neglect", [
                "<p>The Department on Aging's APS Definitions page gives "
                "short, plain definitions for each term it investigates. "
                "<strong>Abuse</strong> &ldquo;means causing any physical, "
                "mental, or sexual injury to an eligible adult,&rdquo; and the "
                "department folds financial harm into the same word: abuse "
                "includes &ldquo;exploitation of such adult's financial "
                "resources.&rdquo; <strong>Neglect</strong> is defined as "
                "&ldquo;another individual's failure to provide an eligible "
                "adult with or willful withholding from an eligible adult&rdquo; "
                "the basic necessities of life, &ldquo;including, but not "
                "limited to, food, clothing, shelter, or health care.&rdquo; "
                "<strong>Financial exploitation</strong> is &ldquo;use of an "
                "eligible adult's resources by another to the disadvantage of "
                "that adult&rdquo; or for &ldquo;the profit or advantage of a "
                "person other than that adult.&rdquo;</p>",
                "<p>The same page lists <strong>self-neglect</strong> among the allegations it covers, but the page this guide read does not itself spell out a definition for that term. A "
                "family worried that a parent living alone is no longer "
                "managing &mdash; not eating, not taking medication, not "
                "keeping the home safe &mdash; does not need a suspect to "
                "call; self-neglect on its own is a reportable concern. The "
                "Engage page also lists the older adult&rsquo;s own rights, "
                "among them to &ldquo;Choose where and how they will live&rdquo; "
                "and to &ldquo;Choose whether to accept social services or other "
                "community assistance&rdquo;, and to make &ldquo;bad&rdquo; decisions "
                "&ldquo;as long as those decisions don&rsquo;t hurt themselves or "
                "others&rdquo;. The same list says that when an older adult "
                "&ldquo;is incapable of protecting himself or herself, under the "
                "law that person has the right to have protective measures taken "
                "on his or her behalf&rdquo;.</p>",
            ]),
            ("How to report, and what the state says happens next", [
                "<p>The hotline is <strong>1-866-800-1409</strong>, which the department&rsquo;s APS page calls &ldquo;the statewide, 24-hour Adult Protective Services Hotline&rdquo;; for deaf and speech-impaired callers, the same page says to dial Illinois Relay at <strong>711</strong>. The department's Engage page, aimed "
                "at explaining the process to someone thinking about calling, "
                "says &ldquo;Anonymous reports are accepted&rdquo; and &ldquo;Your name as the reporter is confidential&rdquo; &mdash; it adds "
                "that your identity is not disclosed without your written "
                "permission or a court order.</p>",
                "<p>That same page describes what happens after a report "
                "reaches a local agency: &ldquo;a trained caseworker responds "
                "within a specified time period depending on the severity of "
                "the case,&rdquo; then talks with the older adult about the "
                "risks and what services in the community could lower them "
                "&mdash; naming caregiver support, housing help and training "
                "as examples. The programme page adds that APS is &ldquo;"
                "locally coordinated through 36 provider agencies,&rdquo; with "
                "caseworkers &ldquo;trained and certified by the Illinois "
                "Department on Aging.&rdquo;</p>",
            ]),
            ("What this guide will not state as a fixed rule", [
                "<p>The department's own pages do not give a specific response "
                "time &mdash; only that it varies with how serious the "
                "caseworker judges the situation to be, so this guide will not "
                "invent a number of hours or days. On who must report, the Engage "
                "page says Illinois law requires certain professionals to report "
                "suspected abuse of adults age 60 or older or people with "
                "disabilities age 18-59 who are unable, due to dysfunction, to "
                "report for themselves: people delivering professional services "
                "to them in social services, adult care, law enforcement, "
                "education, medicine, state service to seniors and social work. "
                "The Department&rsquo;s Report Abuse page adds that these "
                "&ldquo;Mandatory reporting requirements only apply when the "
                "reporter believes that the adult is not capable of reporting the "
                "abuse, neglect, or financial exploitation themselves&rdquo;. "
                "A family member does not have to be sure: the Engage page says "
                "&ldquo;Report it, even if you are not sure.&rdquo; And while the Engage page mentions, "
                "in a single success story, that APS worked with a State&rsquo;s Attorney in one case, nothing on the pages read states a general "
                "rule for when or whether law enforcement gets involved "
                "&mdash; that single anecdote is not a stated procedure, and "
                "this guide will not present it as one.</p>",
                "<p>If a resident's life or safety is at risk right now, call "
                "911 first. Reporting to APS afterward is still worth doing, "
                "but it is not built to be an emergency response line.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>Suspecting abuse or neglect at home often surfaces a "
                "harder question underneath it: whether living alone, even "
                "with the concern addressed, is still realistic for your "
                "parent. If the real question is whether the current setting "
                "still fits, the "
                '<a href="/">free six-question assessment</a> on this site '
                "walks through that separately. It asks for no name, no "
                "email and no phone number, and your answers never leave your "
                "device.</p>",
                "<p>If the person who needs support is the one doing the "
                "caring, not the one being cared for, see "
                '<a href="/guides/illinois-family-caregiver-support-program/">Is '
                "there help for the caregiver, not just the parent, in "
                "Illinois?</a></p>",
            ]),
        ],
    },
    {
        "slug": "illinois-benefit-access-program",
        "bridge": ("A cheaper license plate and free transit rides are a "
               "different question from whether your parent can still get "
               "around safely enough to use either one."),
        "reviewed": "2026-11-25",
        # Joined the library on this date; re-read in full on the review date above
        # (accuracy audit, 25 Nov 2026). Keeps the library-level dates where they were.
        "listed": "2026-11-17",
        "title": "Illinois Benefit Access: Free Transit and a Cheaper License Plate",
        "h1": "Illinois Benefit Access Program: free transit and a cheaper license plate",
        "desc": ("Illinois seniors and people with disabilities under an income limit "
                 "can ride transit free and get a cheaper license plate. Who "
                 "qualifies and how to apply."),
        "intent": "benefits assistance",
        "answer": ("<strong>Yes &mdash; the Illinois Department on Aging runs "
                   "the Benefit Access Program</strong>, which gives "
                   "qualifying seniors and people with disabilities two "
                   "things: free rides on local public transit, and a "
                   "discounted license plate sticker through the Secretary "
                   "of State. To qualify, a person must be 65 or older "
                   "before January 1 of the current year (or turning 65 "
                   "this year) or be at least 16 and totally and "
                   "permanently disabled before January 1, live in "
                   "Illinois, and have had gross "
                   "household income below a published limit for the last "
                   "closed tax year &mdash; <strong>$33,562</strong> for one "
                   "person, <strong>$44,533</strong> for two, or "
                   "<strong>$55,500</strong> for three, as stated on the "
                   "Department&rsquo;s own page. Applications are online "
                   "only, from the <a href=\"https://ilaging.illinois.gov/benefitsaccess.html\">"
                   "Department&rsquo;s Benefit Access page</a>, and "
                   "eligibility can take up to eight weeks to determine."),
        "sources": srcs("idoa_benefit_access", "idoa_benefit_access_faq",
                        "idoa_benefit_access_ridefree"),
        "body": [
            ("What the programme actually gives you", [
                "<p>The Illinois Department on Aging describes Benefit "
                "Access as two separate benefits bundled under one "
                "application. The first is a <strong>Ride Free Transit "
                "benefit</strong>: approved seniors and people with "
                "disabilities ride free on local public transit, and the Department says to &ldquo;contact your local public transit system to find out what their requirements are.&rdquo; The second is a <strong>license plate "
                "discount</strong>, administered through the Secretary of "
                "State&rsquo;s Office once a certificate of eligibility is "
                "presented there.</p>",
                "<p>The Department&rsquo;s pages describe no separate cash payment or rebate &mdash; the benefit is the "
                "transit ride and the plate discount themselves, not a "
                "cheque.</p>",
            ]),
            ("Who qualifies", [
                "<p>Age or disability: the Department&rsquo;s main Benefit "
                "Access page says an applicant must be &ldquo;65 years of "
                "age or older before January 1 of the current year&rdquo; "
                "or must become 65 during the year, and the Department&rsquo;s FAQ page puts the same rule as 65 or older &ldquo;by December 31 of the current year.&rdquo; Both "
                "pages agree on the alternative path: at least 16 before "
                "January 1 of the current year and determined &ldquo;totally "
                "and permanently disabled&rdquo; before that date. In practice, a parent who turns 65 at any point this year meets the age rule.</p>",
                "<p>The FAQ page lists what counts as proof of disability: a "
                "determination from the Social Security Administration, the "
                "Veterans Administration, Civil Service or Railroad "
                "Retirement; or a Class 2 disability card from the Illinois "
                "Secretary of State&rsquo;s office; or a completed "
                "&ldquo;Attachment A Physician&rsquo;s Statement&rdquo; "
                "meeting the Social Security Administration&rsquo;s total "
                "disability criteria.</p>",
                "<p>Residency: the applicant must live in Illinois at the "
                "time of filing.</p>",
                "<p>Income: the Department&rsquo;s pages set <strong>total "
                "gross income for the last closed tax year</strong> below "
                "<strong>$33,562</strong> for a one-person household (the "
                "applicant only); <strong>$44,533</strong> for a two-person "
                "household (the applicant and a spouse, or the applicant "
                "and one &ldquo;Qualified Additional Resident&rdquo;); or "
                "<strong>$55,500</strong> for a three-person household "
                "(applicant, spouse and one Qualified Additional Resident, "
                "or the applicant and two Qualified Additional Residents). "
                "The FAQ page is explicit that this is not a fresh annual "
                "figure: it notes &ldquo;income limit increase effective "
                "1/1/2020,&rdquo; and gives no later change. A "
                "spouse&rsquo;s income counts if the couple was married and "
                "living together on December 31 of the prior year; a "
                "surviving spouse files as single using only their own "
                "income; and a Qualified Additional Resident&rsquo;s income "
                "is explicitly excluded.</p>",
                "<p>A Qualified Additional Resident, per the FAQ, is someone "
                "other than a spouse who lived with the applicant for the "
                "relevant period, received more than half their financial "
                "support from the applicant (or the applicant and spouse), "
                "and is not filing their own Benefit Access Application. "
                "Qualified Additional Residents do not themselves receive "
                "benefits &mdash; they only affect the household size used "
                "to set the applicant&rsquo;s income limit.</p>",
                "<p>Citizenship: the FAQ states a person does <strong>not</strong> "
                "need to be a U.S. citizen to qualify, but does need a Social Security number to complete the application.</p>",
            ]),
            ("How to apply, what happens after, and how long it lasts", [
                "<p>The Department is explicit that the <strong>Benefit "
                "Access Application must be filed online</strong>, from its "
                "<a href=\"https://ilaging.illinois.gov/benefitsaccess.html\">"
                "Benefit Access page</a> &mdash; "
                "&ldquo;Paper applications are not available.&rdquo; A "
                "married couple living together files one joint application "
                "reporting combined income, except where one or both live "
                "in a nursing home, or where the couple is legally separated "
                "and living at different addresses, in which case the FAQ "
                "describes filing separately (with proof of separation in "
                "the latter case). Once submitted, an applicant can check "
                "status on the Department&rsquo;s site 48 hours later. "
                "Processing to determine eligibility &ldquo;may take up to "
                "8 weeks, depending on documentation.&rdquo;</p>",
                "<p>After approval, the applicant prints a certificate of "
                "eligibility. For the license plate discount, the Department "
                "says it &ldquo;will be available 10 business days after "
                "approval,&rdquo; for presentation to the Secretary of "
                "State&rsquo;s Office. For the transit benefit, the separate "
                "Ride Free Transit Benefit page says that benefit instead "
                "&ldquo;will be available to the transit district the "
                "following day you are approved&rdquo; &mdash; a different, "
                "faster timeline than the plate discount, before the rider "
                "then contacts their local transit system about its own "
                "requirements.</p>",
                "<p>The FAQ states eligibility &ldquo;is good for <strong>two years</strong>,&rdquo; and that an applicant may "
                "reapply beginning 90 days before it expires &mdash; "
                "consistent with the Ride Free page&rsquo;s instruction to "
                "submit a new application &ldquo;every other year.&rdquo;</p>",
                "<p>For help with the application, the Department&rsquo;s pages list the Senior HelpLine at "
                "<strong>" + F["ccp_line"] + "</strong> (711 TRS for deaf and speech-impaired callers).</p>",
            ]),
            ("What this guide did not find", [
                "<p>None of the three Department pages this guide read "
                "states a specific dollar value for the license plate "
                "discount itself &mdash; that fee is set by the Secretary of "
                "State, not the Department on Aging, and this guide will "
                "not borrow a figure from a page it did not read. The pages "
                "also do not describe how the Ride Free transit benefit "
                "interacts with any separate paratransit programme a county "
                "or transit district might run; the only instruction given "
                "is to ask the local transit system directly.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>Benefit Access is about the cost of getting around and "
                "the cost of registering a car &mdash; it has nothing to do "
                "with paying for assisted living, home care or a nursing "
                "home. If the bigger question in your family is how "
                "Illinois helps pay for actual care, see "
                '<a href="/guides/illinois-medicaid-long-term-care/">How '
                "Illinois Medicaid pays for long-term care</a> or "
                '<a href="/guides/illinois-community-care-program/">Can my '
                "parent get paid help at home in Illinois?</a></p>",
                "<p>If the real question is whether your parent can still "
                "get around safely enough for a free bus or train ride to "
                'matter, the <a href="/">free six-question assessment</a> '
                "on this site walks through that separately. It asks for no "
                "name, no email and no phone number, and your answers never "
                "leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "medicare-durable-medical-equipment-coverage",
        "bridge": ("Knowing Medicare will pay most of the cost of a wheelchair or a "
               "hospital bed is a different question from knowing whether your "
               "parent's needs have already moved past what a piece of equipment "
               "at home can solve."),
        "reviewed": "2026-11-17",
        "title": "Does Medicare Pay for a Wheelchair, Walker or Hospital Bed?",
        "h1": "Does Medicare pay for a wheelchair, walker or hospital bed at home?",
        "desc": ("Medicare Part B covers a wheelchair, walker or hospital bed at home "
                 "with a doctor's order and an enrolled supplier. Power wheelchairs "
                 "need extra steps."),
        "intent": "coverage question",
        "answer": ("<strong>Yes, with conditions.</strong> Medicare Part B covers "
                   "durable medical equipment — including wheelchairs, scooters, "
                   "walkers, hospital beds, canes and commode chairs — when a "
                   "doctor or other health care provider orders it for use in your "
                   "parent's home. After the Part B deductible (" +
                   F["partB_deductible"] + " in 2026), you pay 20% of the "
                   "Medicare-approved amount, and only if the supplier is enrolled "
                   "in Medicare and accepts assignment. Power wheelchairs and "
                   "scooters need a face-to-face exam and a written prescription "
                   "first, and certain types of power wheelchairs need Medicare's "
                   "prior approval before Medicare will cover them."),
        "sources": srcs("mdme_wheelchairs", "mdme_hospitalbeds", "mdme_walkers",
                        "mdme_canes", "mdme_commodes", "mdme_pub11045"),
        "body": [
            ("The rule that applies to all of it", [
                "<p>Medicare.gov states the same condition on its walker, cane and commode-chair pages: &ldquo;Part B covers medically "
                "necessary DME if your doctor or other health care provider orders "
                "it for use in your home.&rdquo; The wheelchair page adds that Part B covers power wheelchairs and scooters &ldquo;only when they&rsquo;re medically necessary&rdquo; &mdash; no order, no coverage, regardless of how "
                "obviously your parent needs the item.</p>",
                "<p>Once that order exists, the cost-sharing is also the same "
                "across every item: &ldquo;After you meet the Part B deductible, "
                "you pay 20% of the Medicare-approved amount (if your supplier "
                "accepts assignment).&rdquo; The Part B deductible is " +
                F["partB_deductible"] + " for 2026. That last clause &mdash; "
                "&ldquo;if your supplier accepts assignment&rdquo; &mdash; is not "
                "a formality, which is why it gets its own section below.</p>",
                "<p>These are the terms of Original Medicare. If your parent gets "
                "Medicare through a Medicare Advantage plan, Medicare&rsquo;s "
                "booklet on equipment coverage says the plan must cover &ldquo;the "
                "same medically necessary categories of DME items as Original "
                "Medicare&rdquo;, but that &ldquo;the suppliers you get your DME "
                "from and your specific costs will depend on which Medicare "
                "Advantage Plan you belong to.&rdquo; It says to contact the plan "
                "to find out if it will cover the equipment, and that if the plan "
                "will not cover an item you believe your parent needs, you can "
                "appeal the plan&rsquo;s denial and get an independent "
                "review.</p>",
            ]),
            ("What is actually covered, item by item", [
                "<ul class=\"res__list\">"
                "<li><strong>Wheelchairs and scooters</strong> &mdash; Medicare.gov: "
                "&ldquo;Medicare Part B (Medical Insurance) covers wheelchairs and "
                "power-operated vehicles (scooters) if you're eligible,&rdquo; but "
                "only &ldquo;when they're medically necessary&rdquo;</li>"
                "<li><strong>Walkers, including rollators</strong> &mdash; "
                "&ldquo;Medicare Part B (Medical Insurance) covers walkers, "
                "including rollators if you're eligible&rdquo;</li>"
                "<li><strong>Hospital beds</strong> &mdash; &ldquo;Medicare Part B "
                "(Medical Insurance) may cover hospital beds, if you're "
                "eligible&rdquo;</li>"
                "<li><strong>Canes</strong> &mdash; covered, with one named "
                "exception: &ldquo;Medicare doesn't cover white canes for the "
                "blind&rdquo;</li>"
                "<li><strong>Commode chairs</strong> &mdash; &ldquo;Medicare Part B (Medical Insurance) covers commode chairs,&rdquo; on the same doctor&rsquo;s-order and home-use terms</li></ul>",
                "<p>That cane exclusion is worth sitting with for a moment. Two "
                "items that look alike to a family &mdash; a mobility cane and a "
                "cane for someone who is blind &mdash; are covered differently, "
                "and Medicare.gov&rsquo;s cane page states the exclusion without "
                "giving a reason for it. The lesson is not about canes "
                "specifically; it is that &ldquo;covered&rdquo; is decided item "
                "by item, on each item's own Medicare.gov page, not by a general "
                "sense that medical equipment is covered.</p>",
            ]),
            ("The supplier matters as much as the doctor's order", [
                "<p>Medicare.gov is direct about this, repeated near-verbatim "
                "across its equipment pages: &ldquo;Medicare will only pay for DME "
                "items if you get them from suppliers who are enrolled in "
                "Medicare.&rdquo; An order from your parent's own doctor does not "
                "help if the equipment comes from a supplier Medicare has not "
                "enrolled &mdash; the claim is not covered, full stop.</p>",
                "<p>Enrollment alone is not the end of it. The walkers page adds: "
                "&ldquo;If a supplier participates in Medicare, they must accept "
                "assignment,&rdquo; and for anything rented rather than bought, "
                "&ldquo;make sure the supplier is willing to accept assignment for "
                "all rental months, otherwise you&rsquo;ll have to pay the full cost of your DME upfront.&rdquo; In that case, the page says, &ldquo;Medicare will pay you later for the amount it covers after your claims have been submitted and processed by Medicare.&rdquo; The hospital-beds page spells out the risk: &ldquo;If a DME supplier doesn&rsquo;t participate in Medicare or won&rsquo;t accept assignment, you may be charged more.&rdquo; Ask "
                "the question before the equipment is ordered, not after the first "
                "bill arrives.</p>",
            ]),
            ("Wheelchairs and scooters have an extra step", [
                "<p>Power wheelchairs and scooters carry a requirement the other "
                "items on this page do not. Medicare.gov's wheelchairs and "
                "scooters page states you must have &ldquo;a face-to-face "
                "examination and a written prescription from a treating "
                "provider&rdquo; before Medicare will cover one.</p>",
                "<p>On top of that, the page states you &ldquo;may have to get "
                "prior approval&rdquo; for &ldquo;certain types of power "
                "wheelchairs,&rdquo; and says &ldquo;your DME supplier will usually submit a prior authorization request and all documentation to Medicare on your behalf.&rdquo; "
                "Medicare can still say no &mdash; the page describes a denial when &ldquo;Medicare finds you don&rsquo;t medically require a power wheelchair&rdquo; or &ldquo;Medicare doesn&rsquo;t get enough information to make a decision.&rdquo; A "
                "family that orders a power wheelchair expecting the same process "
                "as a cane or a walker can be caught out by this extra step; ask "
                "the supplier, before anything ships, whether prior authorization "
                "applies to the specific model being ordered.</p>",
            ]),
            ("Rent or buy is not always your choice", [
                "<p>Medicare.gov describes renting and buying as both normal, "
                "without settling in advance which applies to which item: "
                "&ldquo;You may need to rent the equipment&rdquo; and separately "
                "&ldquo;you may need to buy the equipment,&rdquo; and in some "
                "cases &ldquo;you may be able to choose whether to rent or buy the "
                "equipment.&rdquo; None of the equipment pages this guide read "
                "states which rule applies to a wheelchair versus a hospital bed "
                "specifically &mdash; that is a question for the supplier before "
                "you commit, not an assumption to make from this page.</p>",
                "<p>One detail softens a long rental: &ldquo;Some items become "
                "your property after you've made a certain number of rental "
                "payments.&rdquo; If your parent will need an item for years "
                "rather than months, ask the supplier directly how many rental "
                "payments that conversion takes for the specific equipment being "
                "ordered.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>A wheelchair, a hospital bed or a grab-bar-height commode "
                "chair is often how a family first notices that staying at home "
                "is getting harder, not easier &mdash; see "
                '<a href="/guides/levels-of-senior-care-explained/">Assisted '
                "living, memory care, skilled nursing and rehabilitation &mdash; "
                "what is the difference?</a> for how to tell whether equipment is "
                "still the right answer or whether the level of care itself has "
                "changed. Take the "
                '<a href="/">free six-question assessment</a> on this site for '
                "that question specifically &mdash; it asks for no name, no "
                "email and no phone number, and your answers never leave your "
                "device.</p>",
            ]),
        ],
    },
    {
        "slug": "va-nursing-home-and-respite-care",
        # Re-reviewed 30 Nov 2026 (ACQ-314, State Veterans Homes section);
        # "listed" keeps the library date (owner rule of 4 Nov 2026).
        "listed": "2026-11-17",
        "bridge": ("Knowing which settings VA can provide is a different question "
                   "from knowing which kind of care your veteran parent needs "
                   "now: help at home, a respite stay, assisted living or a "
                   "nursing home."),
        "reviewed": "2026-11-30",
        # Search title (ESCG worker ACQ-284, 29 Nov 2026): the Search Console read
        # of 25 Nov shows this page for "does va pay for nursing home" and "does
        # the va help with nursing home costs" (20 impressions, position 45, 0
        # clicks); the title named neither paying nor cost.
        "title": "Does the VA Pay for Nursing Home Care? VA Nursing Homes and Respite",
        "h1": "Can the VA provide nursing home care, or give a family caregiver a break?",
        "desc": ("When VA covers nursing home care: VA nursing homes, contracted "
                 "community homes, State Veterans Homes, Respite Care, and the "
                 "room and board VA does not pay."),
        "intent": "benefits question",
        "answer": ("<strong>Yes, for enrolled veterans who meet VA&rsquo;s "
                   "criteria &mdash; through VA health care, a different path "
                   "from the Veterans Pension.</strong> VA.gov describes three "
                   "nursing home settings: VA Community Living Centers, "
                   "community nursing homes that VA contracts with, and State "
                   "Veterans Homes. It also describes Respite Care, which pays "
                   "for short-term care so a family caregiver can take a break. "
                   "For a VA nursing home or a contracted community nursing "
                   "home, VA ties eligibility to enrollment in VA health care, "
                   "clinical need and criteria involving service-connected "
                   "status, level of disability and income. One limit many "
                   "families miss: VA says it does not pay room and board in "
                   "assisted living or adult family homes."),
        "sources": srcs("va_ltc_new", "va_clc", "va_respite", "va_ltc_overview",
                        "idva_homes", "idva_homes_faq", "idva_chicago_home",
                        "idph_vet_homes"),
        "body": [
            ("Three nursing home settings VA describes", [
                "<p>Many families assume VA help with long-term care means a "
                "pension cheque. VA.gov&rsquo;s long-term care page describes "
                "three nursing home settings a veteran may be able to use: a "
                "VA <strong>Community Living Center</strong>, one of the "
                "&ldquo;VA nursing centers that are designed to feel like "
                "home&rdquo;; a <strong>community nursing home</strong>, a "
                "non-VA nursing home that VA contracts with so a veteran can "
                "get care nearer home and family; and a <strong>State "
                "Veterans Home</strong>, which VA.gov describes as owned and "
                "managed by the state.</p>",
                "<p>VA&rsquo;s Community Living Center page is direct: "
                "&ldquo;A Community Living Center (CLC) is a VA Nursing "
                "Home.&rdquo; It offers nursing-home-level care, including "
                "help with activities of daily living and 24-hour skilled "
                "nursing care, and the page says a CLC &ldquo;resembles "
                "&lsquo;home&rsquo; as much as possible,&rdquo; with "
                "family-friendly places for visiting, rooms veterans are "
                "invited to decorate, and pets allowed to visit or live "
                "there.</p>",
                "<p>For a Community Living Center or a community nursing "
                "home, VA&rsquo;s long-term care overview says VA provides the "
                "care &ldquo;IF you meet certain eligibility criteria "
                "involving your service-connected status, level of "
                "disability, and income.&rdquo; The Community Living Center "
                "page adds: &ldquo;You must first be enrolled in the VA health "
                "system, and be medically and psychiatrically stable,&rdquo; "
                "and it says eligibility also depends on clinical need and "
                "whether a place is available. None of this guarantees a "
                "particular setting. State Veterans Homes are run by the "
                "states; Illinois&rsquo;s are covered below.</p>",
            ]),
            ("Respite care: a break for the family caregiver", [
                "<p>VA.gov&rsquo;s long-term care page says a veteran "
                "&ldquo;may be able to get a service called respite care as "
                "part of your VA healthcare benefits.&rdquo; It pays for a "
                "person to come into the home, or for the veteran to go to a "
                "programme outside the home, while the family caregiver takes "
                "a break. VA&rsquo;s Geriatrics and Extended Care page says "
                "the programme is for veterans who need help with activities "
                "of daily living, and also for veterans who are isolated or "
                "whose caregiver is experiencing burden.</p>",
                "<p>It comes in two forms. <strong>Home Respite "
                "Care</strong> &ldquo;pays for a person to come to a "
                "Veteran&rsquo;s home,&rdquo; or for the veteran to attend an "
                "adult day health care programme while the family caregiver "
                "takes a break or runs errands. <strong>Nursing Home Respite "
                "Care</strong> &ldquo;pays for a Veteran to go to a nursing "
                "home&rdquo; while the family is away for a few days, and "
                "VA.gov notes: &ldquo;This type of respite should be scheduled "
                "in advance.&rdquo;</p>",
                "<p>VA.gov&rsquo;s eligibility rule: &ldquo;All enrolled "
                "Veterans are eligible for Respite Care IF they meet the "
                "clinical criteria for the service and it is "
                "available.&rdquo; Services vary by location, and if the "
                "respite is provided by a community agency, an adult day "
                "health care centre or a nursing home rather than by VA "
                "itself, the veteran also needs to meet community care "
                "eligibility.</p>",
                "<p>A copay may apply: &ldquo;A copay for Respite Care may be "
                "charged based on your VA service-connected disability status "
                "and financial information.&rdquo; Neither VA.gov page this "
                "guide read states an annual day limit for Respite Care, so "
                "this guide does not publish one. Ask your VA social worker or "
                "case manager what is available near your parent.</p>",
            ]),
            ("What VA will not pay for: room and board in assisted living", [
                "<p>This is the limit that catches families off guard. "
                "VA&rsquo;s long-term care overview says: &ldquo;The VA does "
                "not pay for room and board in residential settings such as "
                "Assisted Living or Adult Family Homes.&rdquo; It adds that "
                "residential settings and nursing homes each have their own "
                "eligibility requirements, and that a veteran may still "
                "receive some of VA&rsquo;s home and community services while "
                "living in a residential setting.</p>",
                "<p>VA.gov&rsquo;s newer long-term care page says of these "
                "settings: &ldquo;These places are not run, staffed, or paid "
                "for by VA, but we do inspect and approve each one.&rdquo; VA "
                "benefits may still help pay for extra services there, such as "
                "visits from a VA health care provider.</p>",
                '<p>This is where the <a href="/guides/'
                'va-aid-and-attendance-benefit/">Aid and Attendance</a> rate '
                "of the VA pension comes in for veterans and surviving spouses "
                "who qualify: it is money a family can put toward care costs "
                'such as the <a href="/guides/assisted-living-cost-illinois/">'
                "cost of assisted living</a>. As that guide explains, it is a "
                "contribution toward care costs, not a programme that pays for "
                "assisted living.</p>",
            ]),
            ("Help at home that VA names", [
                "<p>VA&rsquo;s long-term care overview lists Geriatric "
                "Evaluation, Adult Day Health Care, Homemaker and Home Health "
                "Aide Care, Respite Care and Skilled Home Health Care, and "
                "says: &ldquo;All enrolled Veterans are eligible for these "
                "services.&rdquo; To get one, the veteran must have a clinical "
                "need for it and it must be available where they live.</p>",
                "<p>VA.gov&rsquo;s newer page describes several of them. "
                "<strong>Adult Day Health Care</strong> is a programme a "
                "veteran can go to during the day for &ldquo;social "
                "activities, companionship, and recreation&rdquo; as well as "
                "care and support. A <strong>homemaker or home health "
                "aide</strong> is &ldquo;A trained caregiver (supervised by a "
                "registered nurse) who comes into your home to help you care "
                "for yourself.&rdquo; <strong>Skilled home health "
                "care</strong> sends providers from a community-based home "
                "health agency to the house for care such as wound care, "
                "physical therapy, social work support and help with daily "
                "tasks. <strong>Home-Based Primary Care</strong> is &ldquo;A "
                "VA healthcare team, led by a VA doctor, who provides "
                "services&rdquo; such as nursing care and physical therapy in "
                "the home.</p>",
            ]),
            ("What it costs", [
                "<p>VA&rsquo;s long-term care overview states: &ldquo;Long "
                "term care copays are not charged until the 22nd day of "
                "care.&rdquo; After that, the Community Living Center page "
                "says &ldquo;A copay may be charged for CLC care based on your "
                "VA service-connected disability status and financial "
                "information,&rdquo; and the application described below is "
                "what sets the amount.</p>",
                "<p>Hospice care is treated differently: &ldquo;Copays are NOT "
                "charged for Hospice Care provided in any setting.&rdquo; For "
                "services VA health care does not cover, VA.gov&rsquo;s newer "
                "page says families may be able to pay through Medicaid, "
                "Medicare or private insurance.</p>",
                "<p>This guide has not verified how a VA pension interacts "
                "with a Community Living Center copay. That depends on income "
                "and disability rules only VA can apply to one person&rsquo;s "
                "file, so ask the VA social worker handling the "
                "application.</p>",
            ]),
            ("How to apply", [
                "<p>VA.gov gives the same instruction for Community Living "
                "Center care and for Respite Care: contact your VA social "
                "worker or case manager to complete <strong>VA Form 10-10EC, "
                "Application for Extended Care Benefits</strong>, which also "
                "tells you the amount of your copay. The veteran must already "
                "be enrolled in VA health care, and VA&rsquo;s overview warns: "
                "&ldquo;Receiving financial compensation for a VA disability "
                "does NOT automatically enroll you in VA health care.&rdquo;</p>",
            ]),
            ("Illinois runs five State Veterans Homes", [
                "<p>The Illinois Department of Veterans&rsquo; Affairs lists "
                "five Illinois Veterans&rsquo; Homes, in Anna, Chicago, "
                "LaSalle, Manteno and Quincy, serving &ldquo;Illinois veterans "
                "and eligible spouses seeking skilled and domiciliary "
                "care.&rdquo; It says the Anna and Quincy homes offer care to "
                "qualifying spouses. The Illinois Department of Public Health "
                "states: &ldquo;Each Home is licensed by IDPH and certified by "
                "the US Department of Veterans Affairs Medical Center of "
                "jurisdiction.&rdquo;</p>",
                "<p>IDPH also describes a protection under Public Act "
                "100-0632: if two or more residents of an Illinois Veterans "
                "Home are diagnosed with an infectious disease within one "
                "month or less, the home must, within 24 hours of being "
                "notified of the second diagnosis, notify each resident and "
                "their emergency contact or next of kin in writing, post a "
                "notice near its main entrance, and notify the Department of "
                "Veterans&rsquo; Affairs and the Department of Public "
                "Health.</p>",
                # Admission and cost (ESCG worker ACQ-314, 30 Nov 2026): replaces
                # "This guide has not verified the homes' costs or admission
                # rules"; IDVA's Veterans Home FAQs and its Chicago home page
                # now state both (read 30 Nov 2026).
                "<p>The nearest to Evanston is the Veterans&rsquo; Home at "
                "Chicago, on the city&rsquo;s northwest side. IDVA says it "
                "&ldquo;accommodates veterans seeking skilled nursing and "
                "memory care&rdquo;, and its Veterans Home FAQs list it with "
                "200 skilled nursing beds. The same FAQs say the homes "
                "&ldquo;are not equipped to care for veterans requiring "
                "psychiatric or substance abuse care, or ventilation.&rdquo; "
                "IDVA gives the Chicago home&rsquo;s Adjutant&rsquo;s office "
                "number as (773) 794-3763.</p>",
                "<p><strong>Who can be admitted.</strong> IDVA&rsquo;s two "
                "pages describe the rules differently, so ask the "
                "Adjutant&rsquo;s office which applies to your parent. The "
                "FAQs say eligibility is set by state law (20 ILCS 2805/2.01) "
                "and describe it as honorably discharged veterans "
                "&ldquo;requiring skilled nursing care&rdquo; who served at "
                "least one day of active duty (active duty for training does "
                "not count) and whose service is credited to Illinois or who "
                "lived in Illinois for at least a year before applying. The "
                "Chicago home&rsquo;s page lists narrower conditions: one day "
                "of service counts there only during a war period recognized "
                "by VA or in a hostile fire environment with a campaign or "
                "expeditionary medal, other routes include 24 months of "
                "continuous active duty for those who enlisted after 7 "
                "September 1980, the veteran must be disabled and "
                "&ldquo;because of disability is incapable of earning a "
                "living,&rdquo; and &ldquo;Peacetime veterans with one year "
                "of honorable military service may also be eligible for "
                "admission.&rdquo;</p>",
                "<p>The two pages also differ on the waiting list. The FAQs "
                "say &ldquo;Priority for admission is given to those Veterans "
                "who served during a time of conflict&rdquo; and &ldquo;In "
                "the case of a wait list, preference is offered to eligible "
                "veterans.&rdquo; The Chicago home&rsquo;s page says accepted "
                "veterans who cannot be admitted at once go on the "
                "facility&rsquo;s waiting list and &ldquo;are prioritized on "
                "a &quot;first come-first served&quot; basis.&rdquo;</p>",
                "<p>A spouse, widow or widower is different: the FAQs limit "
                "that admission to &ldquo;the Illinois Veterans&rsquo; Homes "
                "at Anna and Quincy, based on availability,&rdquo; for one "
                "who lived in Illinois for the year before applying and who "
                "&ldquo;has no adequate means of support and unable to earn a "
                "living.&rdquo; A Gold Star family member whom the U.S. "
                "Department of Veterans Affairs deems eligible and who lived "
                "in Illinois for the year before applying &ldquo;is entitled "
                "to admission to any of the Homes.&rdquo; "
                "For every applicant, the Chicago home&rsquo;s page adds that "
                "admission also depends on whether the home can provide the care the "
                "veteran&rsquo;s diagnoses and assessed needs require, and on "
                "&ldquo;An available bed in the category required by the "
                "veteran&rsquo;s medical conditions and assessed needs.&rdquo;"
                "</p>",
                "<p><strong>What it costs.</strong> IDVA&rsquo;s FAQs say "
                "&ldquo;admission to a veterans home is not based on ability "
                "to pay&rdquo; and that &ldquo;the maximum monthly "
                "contribution is $1,659,&rdquo; worked out from the "
                "veteran&rsquo;s and spouse&rsquo;s monthly income, not their "
                "other assets. &ldquo;Veterans who have received a 70%-100% "
                "service-connected disability rating from the U.S. Department "
                "of Veterans Affairs do not pay a monthly maintenance "
                "charge.&rdquo; A resident who qualifies for VA&rsquo;s "
                '<a href="/guides/va-aid-and-attendance-benefit/">Aid and '
                "Attendance</a> allowance pays a separate charge equal to that "
                "allowance on top of the maintenance charge. The Chicago "
                "home&rsquo;s page says the maximum &ldquo;is subject to "
                "change on an annual basis, depending on Social Security cost "
                "of living adjustments,&rdquo; so ask the Adjutant&rsquo;s "
                "office for the current figure.</p>",
                "<p><strong>What the fee covers.</strong> The FAQs say it "
                "includes a furnished private or semi-private room, nursing "
                "and doctor care, medical treatments and medications, "
                "transport to authorized medical appointments, on-site "
                "therapies, meals and laundry. It does not include clothing, "
                "toiletries, eyeglasses, hearing aids, dentures, wheelchairs "
                "and walkers, prostheses and braces, phone service or dental "
                "care. &ldquo;Residents are required to carry Medicare "
                "Insurance if they are eligible.&rdquo; On time away, the "
                "FAQs say &ldquo;Leaves are limited to 30 consecutive days and "
                "up to 60 days per year. Monthly fees will apply regardless of "
                "length of absence.&rdquo; To apply, IDVA "
                "publishes an admission application on its Veterans&rsquo; "
                "Homes page.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>This site covers three VA paths, and they are not "
                "interchangeable. "
                '<a href="/guides/va-aid-and-attendance-benefit/">Aid and '
                "Attendance</a> is an increased monthly rate of the VA pension "
                "for veterans and some surviving spouses who already qualify "
                'for a pension. <a href="/guides/va-veteran-directed-care-program/">'
                "Veteran Directed Care</a> gives a veteran who qualifies a "
                "budget to hire their own help at home. This guide is the "
                "third: care VA provides or pays for itself, under its own "
                "eligibility rules rather than a pension calculation.</p>",
                "<p>If the open question in your family is which level of "
                "care your parent needs, rather than which VA programme pays "
                'for it, the <a href="/">free six-question assessment</a> on '
                "this site walks through that separately. It asks for no name, "
                "no email and no phone number, and your answers never leave "
                "your device.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-home-caregiver-background-check",
        "bridge": ("Checking that a worker is eligible for this work is a "
                   "different question from knowing whether paid help at home "
                   "is the right level of care for your parent at all."),
        "reviewed": "2026-11-17",
        "title": "Is It Safe to Hire a Caregiver Directly for Your Parent in Illinois?",
        "h1": "Is it safe to hire a caregiver directly for your parent in Illinois?",
        "desc": ("An Illinois home care agency runs the background check for "
                 "you. Hire someone directly and the state tells you to check "
                 "its Health Care Worker Registry yourself."),
        "intent": "how-to / safety",
        "answer": ("<strong>It can be, but if you skip an agency, Illinois puts "
                   "the check on you.</strong> The Illinois Department on Aging "
                   "says that for an agency-employed caregiver, &ldquo;the "
                   "agency is responsible for background checks, training, and "
                   "supervision of the caregiver.&rdquo; For a caregiver you "
                   "hire directly, it says &ldquo;you should check the IDPH "
                   "Healthcare Worker Registry to ensure the caregiver is "
                   "eligible to work in-home care.&rdquo; That registry, kept "
                   "by the Illinois Department of Public Health, lists people "
                   "who have had a background check under the Health Care "
                   "Worker Background Check Act and displays administrative "
                   "findings of abuse, neglect or misappropriation of "
                   "property."),
        "sources": srcs("idoa_inhome", "dph_hcwr", "dph_home_services",
                        "dph_home_services_faq", "idph_ccr"),
        "body": [
            ("Two ways to bring a caregiver into the house", [
                "<p>The Illinois Department on Aging&rsquo;s page on in-home "
                "care says &ldquo;some caregivers are employed by an agency "
                "and assigned to you and others are hired directly by "
                "you,&rdquo; and the difference is who vets the person who "
                "will be alone with your parent. For an <strong>agency-employed "
                "caregiver</strong>: &ldquo;the agency is responsible for "
                "background checks, training, and supervision of the "
                "caregiver.&rdquo; For a caregiver a family <strong>hires "
                "directly</strong>, the page says &ldquo;you should check the "
                "IDPH Healthcare Worker Registry to ensure the caregiver is "
                "eligible to work in-home care.&rdquo;</p>",
                "<p>Neither arrangement is wrong. Only one of them comes with "
                "the check already done for you.</p>",
            ]),
            ("Three kinds of licensed home care agency", [
                "<p>The same page describes three kinds of agency licensed by "
                "the Illinois Department of Public Health (IDPH), and they are "
                "not interchangeable. A <strong>Home Services Agency</strong> "
                "employs home care aides for personal care and help with daily "
                "living, for clients of any age, and the page says "
                "&ldquo;Clients served by Home Services Agencies pay "
                "out-of-pocket for care.&rdquo; A <strong>Home Nursing "
                "Agency</strong> provides skilled nursing &ldquo;as prescribed "
                "by an individual&rsquo;s healthcare professional.&rdquo; A "
                "<strong>Home Health Agency</strong> provides &ldquo;skilled "
                "nursing, physical, occupational and speech therapy in the "
                "home,&rdquo; and depending on the circumstances, Medicare, "
                "Medicaid or private insurance may cover those services.</p>",
                "<p>IDPH&rsquo;s own Home Services Agencies page adds: "
                "&ldquo;Home services are not medical.&rdquo; Its licensing "
                "FAQ tells applicants to review the &ldquo;Home Health, Home "
                "Services, and Home Nursing Agency Code, 77 Ill. Adm. Code "
                "245.&rdquo;</p>",
                "<p>This is a separate question from the "
                '<a href="/guides/illinois-community-care-program/">Community '
                "Care Program</a>, through which Illinois pays for in-home "
                "services for some older adults who qualify. The Department "
                "on Aging&rsquo;s page says a family member or friend can work "
                "as a caregiver under that program only if they meet its "
                "qualifications, pass a background check, complete 24 hours "
                "of pre-service training, and are hired and supervised by an "
                "in-home services agency.</p>",
            ]),
            ("If you hire directly, the check is yours to make", [
                "<p>IDPH says the Health Care Worker Registry &ldquo;lists "
                "individuals with a background check conducted pursuant to the "
                "Health Care Worker Background Check Act.&rdquo; It also shows "
                "training information for certified nursing assistants and "
                "other health care workers, and IDPH says it &ldquo;displays "
                "administrative findings of abuse, neglect or "
                "misappropriations of property.&rdquo;</p>",
                "<p>The Act covers the roles a family is most likely to hire "
                "for. IDPH says it applies to unlicensed people employed or "
                "retained by a health care employer as &ldquo;home health care "
                "aides, nurse aides, personal care assistants, private duty "
                "nurse aides,&rdquo; among other direct-care roles. People "
                "with disqualifying convictions &ldquo;are prohibited from "
                "working in any of the above positions unless a waiver has "
                "been granted&rdquo; by IDPH, and &ldquo;A health care employer "
                "must verify registry status of an individual applying for the "
                "above positions prior to employment.&rdquo; The Department on "
                "Aging&rsquo;s page tells a family hiring directly to make the "
                "same registry check.</p>",
                "<p>IDPH says the check can be made by contacting the "
                "department or through its website, where the link reads "
                "&ldquo;Search the Health Care Worker Registry.&rdquo;</p>",
            ]),
            ("What this guide could not verify", [
                "<p>IDPH&rsquo;s registry page describes what the registry "
                "contains but does not explain how to read a search result, "
                "and this guide did not use the search tool itself, so it does "
                "not describe its screens. Read what the tool shows literally, "
                "and contact IDPH if a result is unclear.</p>",
                "<p>To check an agency rather than an individual worker, "
                "IDPH&rsquo;s Home Services Agencies page links to a "
                "&ldquo;Home Services Directory&rdquo; on the state&rsquo;s "
                "open data portal. This guide has not checked what that "
                "directory contains or how current it is, so also ask the "
                "agency for its licence details.</p>",
            ]),
            ("If something goes wrong after you hire someone", [
                "<p>IDPH&rsquo;s complaint page lists the Central Complaint "
                "Registry Hotline, 800-252-4343, Monday to Friday from 8:30 "
                "a.m. to 4:30 p.m., and names home health agencies among the "
                "providers it covers. IDPH&rsquo;s Home Services Agencies page "
                "also points to that complaint section.</p>",
                "<p>Suspected abuse, neglect or exploitation of a parent who "
                "lives at home is a different channel, covered in "
                '<a href="/guides/illinois-elder-abuse-reporting/">What to do '
                "about suspected elder abuse or neglect at home in "
                "Illinois</a>.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>Checking a caregiver is a narrower question than choosing "
                "how your parent gets help at home. For the state-funded route "
                "and who qualifies, see "
                '<a href="/guides/illinois-community-care-program/">Can my '
                "parent get paid help at home in Illinois?</a> If staying at "
                "home no longer covers what your parent needs, "
                '<a href="/guides/levels-of-senior-care-explained/">Assisted '
                "living, memory care, skilled nursing and rehabilitation "
                "&mdash; what is the difference?</a> sets out the "
                "alternatives.</p>",
                "<p>If you are not sure which of those describes your parent, "
                'the <a href="/">free six-question assessment</a> on this site '
                "walks through it. It asks for no name, no email and no phone "
                "number, and your answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "va-caregiver-support-program",
        "bridge": ("Whether VA will pay a family caregiver says nothing about "
                   "whether the care a parent needs has moved past what one "
                   "caregiver can safely provide at home."),
        "reviewed": "2026-12-02",
        "listed": "2026-11-17",
        # Search title (ESCG worker ACQ-235, 29 Nov 2026): the Search Console read
        # of 25 Nov shows this page for "va caregiver program", "va comprehensive
        # assistance for family caregivers" and "va family caregiver program"
        # (84 impressions, position 51, 0 clicks); the title named no program.
        "title": "VA Caregiver Programs: PCAFC Stipend and Caregiver Support",
        "h1": "Can a family caregiver get paid by the VA to care for a veteran at home?",
        "desc": ("Who qualifies for the stipend of VA's Program of Comprehensive "
                 "Assistance for Family Caregivers (PCAFC), and the VA caregiver "
                 "support open to everyone else."),
        "intent": "benefits question",
        "answer": ("<strong>Sometimes, through the Program of Comprehensive "
                   "Assistance for Family Caregivers (PCAFC).</strong> It pays "
                   "a monthly stipend to an approved primary family caregiver "
                   "of a veteran who, among other requirements, has a VA "
                   "disability rating of 70% or higher, needs at least six "
                   "months of continuous, in-person personal care, and is "
                   "enrolled in VA health care. A caregiver who does not "
                   "qualify can still get support, without a stipend, through "
                   "VA&rsquo;s Program of General Caregiver Support Services "
                   "(PGCSS)."),
        "sources": srcs("va_pcafc", "va_pcafc_stipend", "va_pgcss_res",
                        "va_csp_pgcss", "va_caregiver_teams",
                        "va_lovell_caregiver"),
        "body": [
            ("Two programmes, and only one of them pays the caregiver", [
                "<p>Families researching VA help often find "
                '<a href="/guides/va-aid-and-attendance-benefit/">Aid and '
                "Attendance</a> first, an increased rate of a VA pension. "
                "VA&rsquo;s caregiver programmes are different. The "
                "<strong>Program of Comprehensive Assistance for Family "
                "Caregivers (PCAFC)</strong> is the one with a monthly "
                "stipend, and it has requirements for both the veteran and "
                "the caregiver. The <strong>Program of General Caregiver "
                "Support Services (PGCSS)</strong> offers training and support "
                "instead. VA.gov says family caregivers of veterans who are "
                "not eligible for PCAFC &ldquo;may still be able to get "
                "support&rdquo; and resources through PGCSS.</p>",
            ]),
            ("What the veteran has to meet, for PCAFC", [
                "<p>VA.gov says: &ldquo;All of these must be true for the "
                "Veteran you&rsquo;re caring for.&rdquo;</p>",
                '<ul class="res__list"><li>&ldquo;The Veteran has a VA '
                "disability rating (individual or combined) of 70% or "
                "higher&rdquo;</li><li>&ldquo;The Veteran was discharged from "
                "the U.S. military or has a date of medical "
                "discharge&rdquo;</li><li>&ldquo;The Veteran needs at least 6 "
                "months of continuous, in-person personal care "
                "services&rdquo;</li><li>&ldquo;The Veteran needs to be "
                "enrolled in VA healthcare&rdquo;</li></ul>",
                "<p>VA.gov says &ldquo;Personal care services are services the "
                "Veteran needs from another person,&rdquo; and lists three "
                "kinds: health and well-being; everyday personal needs, like "
                "feeding, bathing and dressing; and safety, protection or "
                "instruction in their daily living environment.</p>",
                "<p>Active-duty service members undergoing a medical "
                "discharge &ldquo;will need to apply for VA healthcare,&rdquo; "
                "and VA.gov says they can do that before or after submitting "
                "their application for caregiver assistance.</p>",
            ]),
            ("Who can be the paid caregiver", [
                "<p>VA.gov&rsquo;s requirement for the caregiver: &ldquo;You "
                "must be at least 18 years old. And at least 1 of these must "
                "be true for you:&rdquo;</p>",
                '<ul class="res__list"><li>&ldquo;You&rsquo;re a spouse, son, '
                "daughter, parent, stepfamily member, or extended family "
                "member of the Veteran, or&rdquo;</li><li>&ldquo;You live full "
                "time with the Veteran, or you&rsquo;re willing to live full "
                "time with the Veteran&rdquo; if VA designates you as a family "
                "caregiver</li></ul>",
                "<p>Because only one of the two has to be true, someone "
                "outside the listed family relationships can qualify by living "
                "with the veteran full time, or being willing to. The stipend "
                "goes to the caregiver VA designates as the primary family "
                "caregiver; a secondary family caregiver gets a shorter list "
                "of benefits.</p>",
            ]),
            ("What a primary family caregiver can receive", [
                "<p>VA.gov lists these benefits for both primary and "
                "secondary family caregivers:</p>",
                '<ul class="res__list"><li>Caregiver education and '
                "training</li><li>Mental health counseling</li><li>&ldquo;Certain "
                "travel benefits when traveling with the Veteran to receive "
                "care&rdquo;</li></ul>",
                "<p>A <strong>primary</strong> family caregiver may also "
                "get:</p>",
                '<ul class="res__list"><li>A monthly stipend '
                "(payment)</li><li>Health care through CHAMPVA, the Civilian "
                "Health and Medical Program of the Department of Veterans "
                "Affairs, for a caregiver who does not already qualify for "
                "care or services under another health plan</li><li>&ldquo;Free "
                "legal and financial planning assistance related to the needs "
                "of the injured Veteran.&rdquo;</li><li>&ldquo;At least 30 days "
                "of respite care per year.&rdquo;</li><li>Telehealth therapy "
                "sessions through VA&rsquo;s virtual psychotherapy programme "
                "for caregivers</li><li>Access to military commissaries, "
                "exchanges and recreation retail facilities</li></ul>",
                "<p>VA.gov adds: &ldquo;You must be enrolled in direct deposit "
                "using the VA customer engagement portal to get your monthly "
                "stipend.&rdquo;</p>",
            ]),
            ("How the stipend is set", [
                "<p>VA&rsquo;s PCAFC page says the stipend exists but not how "
                "much it is. VA&rsquo;s Monthly Caregiver Stipend fact sheet, "
                "updated 5 November 2024, explains the formula. It starts from "
                "the Office of Personnel Management&rsquo;s General Schedule "
                "annual rate for grade 4, step 1, &ldquo;based on the locality "
                "pay area in which the eligible Veteran resides, divided by "
                "12.&rdquo; At Level One that monthly figure is multiplied by "
                "0.625. At Level Two, which applies if VA determines the "
                "veteran meets the definition of &ldquo;unable to self-sustain "
                "in the community,&rdquo; it is multiplied by 1.00.</p>",
                "<p>The fact sheet says OPM may, but will not necessarily, update "
                "the General Schedule pay tables each year, and that an update "
                "takes effect on the first of the month after the month OPM "
                "announces it. This guide does not calculate an amount for "
                "any family. Ask the caregiver support team at your VA facility "
                "what the current figure would be.</p>",
            ]),
            ("If PCAFC does not fit: general caregiver support", [
                "<p>VA.gov says PGCSS may be right for a caregiver if all of "
                "these are true: &ldquo;You care for a Veteran who is enrolled "
                "in VA health care,&rdquo; &ldquo;You provide personal care "
                "services to the Veteran,&rdquo; and &ldquo;You want to connect "
                "with other caregivers, get more support from a professional "
                "care team, or grow your skills as a caregiver.&rdquo; It adds: "
                "&ldquo;You don&rsquo;t need to be a relative or live with the "
                "Veteran to be considered a general caregiver.&rdquo; The page "
                "lists no disability-rating requirement and no stipend.</p>",
                "<p>What it offers: peer support mentoring, skills training, "
                "coaching, telephone support, online programmes, and referrals "
                "to available resources. To start, VA.gov says to contact the "
                "caregiver support team or caregiver support coordinator at "
                "your nearest VA facility, or to ask the veteran&rsquo;s VA "
                "health care team for a referral. &ldquo;The Veteran must agree "
                "to receive care from you and have you listed as their "
                "caregiver in their health care record.&rdquo;</p>",
                "<p>To find that team, VA.gov&rsquo;s "
                '<a href="https://www.va.gov/resources/caregiver-support-teams/">'
                "caregiver support teams</a> page says to &ldquo;Select your "
                "state to get the contact information for your local "
                "team.&rdquo; For Illinois it lists five VA health care "
                "systems: VA Chicago, VA Hines, VA Illiana, VA Lovell and VA "
                "Marion. "
                '<a href="https://www.va.gov/lovell-federal-health-care-va/health-services/caregiver-support/">'
                "VA Lovell&rsquo;s caregiver support page</a> gives "
                "224-610-2273 to &ldquo;Connect with a support "
                "coordinator&rdquo; and lists an &ldquo;Evanston CBOC "
                "Caregiver Support Group&rdquo; on the &ldquo;Last Monday of "
                "the month from 11 a.m. to noon.&rdquo; It says "
                "&ldquo;Caregivers must be enrolled in the Caregiver Support "
                "program to attend,&rdquo; and to call that number to register "
                "for the program or &ldquo;to verify the group times.&rdquo; "
                "The same page says the national Caregiver Support Line, "
                "1-855-260-3274, is also there &ldquo;for assistance "
                "connecting with the caregiver support team at your local VA "
                "Medical Center.&rdquo;</p>",
            ]),
            ("How to apply for PCAFC", [
                "<p>VA.gov says &ldquo;You and the Veteran will need to apply "
                "together,&rdquo; and both of you sign and date &ldquo;a joint "
                "Application for the Program of Comprehensive Assistance for "
                "Family Caregivers (VA Form 10-10CG).&rdquo; It can be submitted "
                "online, by mail to the 10-10CG Evidence Intake Center, PO Box "
                "5154, Janesville, WI 53547-5154, or in person: &ldquo;Bring "
                "your completed VA Form 10-10CG to the caregiver support team "
                "at your nearest VA medical center.&rdquo; VA.gov also says: "
                "&ldquo;Don&rsquo;t send medical records along with your "
                "application.&rdquo;</p>",
                "<p>VA.gov sets its own deadline: &ldquo;We&rsquo;ll assign "
                "you as a caregiver no later than 90 days after we get your "
                "application.&rdquo; For approved caregivers, VA.gov says "
                "wellness contacts happen &ldquo;at least once every 120 days, "
                "with 1 annual visit to the Veteran&rsquo;s home.&rdquo; If you "
                "disagree with a decision, &ldquo;you have options to appeal or "
                "request a review of the decision.&rdquo;</p>",
                "<p>For questions about either programme, VA&rsquo;s Caregiver "
                "Support Line is 1-855-260-3274 (TTY: 711), Monday to Friday, "
                "8:00 a.m. to 8:00 p.m. Eastern time.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>This site covers four VA paths, and they are not "
                "interchangeable. "
                '<a href="/guides/va-aid-and-attendance-benefit/">Aid and '
                "Attendance</a> is an increased monthly rate of the VA pension "
                "for veterans and some surviving spouses who already qualify "
                'for a pension. <a href="/guides/va-veteran-directed-care-program/">'
                "Veteran Directed Care</a> gives a veteran who qualifies a "
                "budget to hire their own help at home. "
                '<a href="/guides/va-nursing-home-and-respite-care/">VA nursing '
                "home and respite care</a> is care VA provides or pays for "
                "itself. This guide covers the programme that can pay a family "
                "caregiver directly. It has not verified whether a household "
                "can use more than one of these at once, so ask a VA social "
                "worker about your situation.</p>",
                "<p>Illinois also runs a caregiver support programme that is "
                "not limited to veterans&rsquo; families: see "
                '<a href="/guides/illinois-family-caregiver-support-program/">'
                "Is there help for the caregiver, not just the parent, in "
                "Illinois?</a></p>",
                "<p>If the open question in your family is whether a "
                "parent&rsquo;s care needs have moved past what one caregiver "
                'can provide at home, the <a href="/">free six-question '
                "assessment</a> on this site walks through that separately. It "
                "asks for no name, no email and no phone number, and your "
                "answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-fide-snp-explained",
        "bridge": ("Knowing which plan now handles your parent&rsquo;s Medicare "
                   "and Medicaid coverage is a different question from knowing "
                   "whether the care it arranges is still the right amount of "
                   "help."),
        "reviewed": "2026-11-27",
        "listed": "2026-11-17",
        "title": "Illinois FIDE SNP: What Replaced MMAI for Dual-Eligible Seniors",
        "h1": "What happened to my parent&rsquo;s MMAI plan, and what is a FIDE SNP?",
        "desc": ("Illinois ended MMAI on 31 December 2025. What a FIDE SNP is, "
                 "who can join one, what happened to MMAI members, and when a "
                 "parent can switch plans."),
        "intent": "benefits question / policy change",
        "answer": ("If your parent has both Medicare and full Illinois Medicaid "
                   "(&ldquo;dually eligible&rdquo;), the combined plan Illinois "
                   "called MMAI ended on <strong>31 December 2025</strong>. "
                   "Illinois now offers <strong>FIDE SNPs</strong> (fully "
                   "integrated dual eligible special needs plans), a type of "
                   "Medicare Advantage plan that provides Medicare and "
                   "Medicaid benefits through one managed care plan. MMAI "
                   "members of Aetna, Humana, Meridian and Molina were moved "
                   "automatically into those companies&rsquo; FIDE SNPs on 1 "
                   "January 2026; Blue Cross Blue Shield did not offer one. "
                   "Not every dually eligible person can join, and the annual "
                   "Medicare Open Enrollment Period runs from 15 October to 7 "
                   "December."),
        "sources": srcs("hfs_mmai_end", "hfs_fide_info", "hfs_fide_enroll",
                        "hfs_managedcare", "hfs_fed_changes_medicare"),
        "body": [
            ("MMAI ended on 31 December 2025", [
                "<p>Illinois HFS states: &ldquo;The Illinois Medicare-Medicaid "
                "Alignment Initiative (MMAI) program will end December 31, "
                "2025.&rdquo; HFS says the reason is that &ldquo;the Centers "
                "for Medicare &amp; Medicaid Services (CMS) is requiring states "
                "with a MMAI program to convert to the D-SNP model,&rdquo; and "
                "that &ldquo;FIDE SNPs will be the only type of D-SNP model "
                "available in Illinois&rdquo;.</p>",
                "<p>HFS describes a FIDE SNP as &ldquo;a type of Medicare "
                "Advantage plan&rdquo; that provides both Medicare and "
                "Medicaid benefits through one managed care plan, and says "
                "FIDE SNPs are the most like MMAI plans because &ldquo;they "
                "provide the same level of care coordination&rdquo;. It adds "
                "that &ldquo;Medicaid wraps around Medicare by helping with "
                "Medicare premiums and cost sharing, and by covering some "
                "services that Medicare does not cover, such as long-term "
                "services and supports (LTSS).&rdquo;</p>",
            ]),
            ("What happened to MMAI members", [
                "<p>HFS&rsquo;s enrolment page says that for &ldquo;Members of "
                "an MMAI plan offered by Aetna, Humana, Meridian, and "
                "Molina,&rdquo; &ldquo;CMS will automatically enroll these "
                "members in the Illinois FIDE SNP offered by these "
                "companies&rdquo; with a start date of 1 January 2026. Those "
                "members did not need to do anything, and could choose other "
                "coverage instead.</p>",
                "<p>Blue Cross Blue Shield was different: &ldquo;Blue Cross Blue "
                "Shield will not be offering a FIDE SNP for 2026.&rdquo; HFS "
                "says BCBS MMAI members who made no choice before 31 December "
                "2025 were automatically enrolled by CMS in Original Medicare "
                "with a Medicare drug plan from 1 January 2026. For their "
                "Medicaid benefits, members receiving long-term services and "
                "supports were automatically enrolled in the BCBS HealthChoice "
                "Illinois MLTSS plan, and other members receive services in "
                "the HFS fee-for-service program. HFS also says a BCBS letter "
                "dated 3 November 2025, which told members they could stay in "
                "BCBS MMAI, &ldquo;should not have been sent by BCBS.&rdquo;</p>",
            ]),
            ("Who can join a FIDE SNP, and who cannot", [
                "<p>HFS&rsquo;s eligibility list requires &ldquo;Receiving full "
                "Illinois Medicaid benefits&rdquo; in the Aid to the Aged, "
                "Blind, and Disabled (AABD) or FamilyCare category, being 21 or "
                "older at enrolment, having Medicare Part A and Part B, living "
                "in the plan&rsquo;s service area, and being a United States "
                "citizen or lawfully present in the United States.</p>",
                "<p>Medicare itself is one of those conditions, and the 2025 "
                "federal law narrowed it for noncitizens. HFS states: "
                "&ldquo;For new Medicare applicants on or after July 4, 2025, "
                "only these noncitizens can be eligible&rdquo;: lawful permanent "
                "residents (green card holders), Cubans or Haitians with a range "
                "of current or past statuses, and people from Micronesia, Palau "
                "or the Marshall Islands living in the U.S. It adds: &ldquo;If "
                "you were already enrolled in Medicare as of July 4, 2025, you "
                "can keep your coverage until January 4, 2027, when it "
                "ends.&rdquo; A parent who is lawfully present under another "
                "status may therefore lose Medicare on that date.</p>",
                "<p>Medicaid narrowed earlier. The same HFS page says that "
                "&ldquo;Beginning October 1, 2026, only the following noncitizens "
                "will keep Medicaid coverage&rdquo;: lawful permanent residents "
                "who have met, or are not subject to, the five-year waiting "
                "period, Cuban/Haitian entrants and people from Micronesia, Palau "
                "or the Marshall Islands, along with children, pregnant "
                "individuals and some state-funded programs. Because a FIDE SNP "
                "requires full Illinois Medicaid, a parent outside those groups "
                "no longer meets that condition from 1 October 2026. HFS says "
                "such a person receives a notice and, if their status cannot be "
                "verified right away, 90 days to send current immigration "
                "documents. If you are unsure of your parent&rsquo;s status, HFS "
                "lists its Health Benefits Hotline, 1-877-805-5312 (TTY "
                "1-877-204-1012), and the IDHS Customer Help Line, "
                "1-800-843-6154 (TTY 1-877-734-7429). It also says "
                "&ldquo;Emergency Medicaid will continue to be available for "
                "qualifying emergency medical needs regardless of noncitizen "
                "status.&rdquo;</p>",
                "<p>HFS says a person is not eligible if they are under 21, "
                "receive developmental disability institutional services or "
                "take part in the HCBS waiver for Adults with Developmental "
                "Disabilities, are &ldquo;In the Medicaid Spend-down "
                "population,&rdquo; are in the Illinois Medicaid Breast and "
                "Cervical Cancer program, are enrolled in partial-benefit "
                "Medicaid programs, or receive Comprehensive Third Party "
                "Insurance. If your parent qualifies for Medicaid through "
                "spend-down, explained in "
                '<a href="/guides/illinois-medicaid-long-term-care/">How '
                "Illinois Medicaid pays for long-term care, and what spend-down "
                "means</a>, a FIDE SNP is not open to them.</p>",
            ]),
            ("If your parent is in a nursing home or on a waiver", [
                "<p>Care in a nursing facility, or under one of Illinois&rsquo;s "
                "Home and Community Based Services waivers, falls under what "
                "HFS calls long-term services and supports (LTSS); its managed "
                "care page says dual-eligible adults receiving certain of these "
                "services are &ldquo;referred to as the MLTSS population&rdquo;. "
                "If your parent is in a FIDE SNP, those Medicaid services come "
                "through that one plan, which HFS says provides both Medicare "
                "and Medicaid benefits. For dually eligible members who do not "
                "choose a FIDE SNP, HFS&rsquo;s enrolment page says members "
                "receiving LTSS &ldquo;must be enrolled in a HealthChoice IL "
                "Managed Long-Term Services and Support (MLTSS) plan&rdquo; for "
                "those services, and adds: &ldquo;Currently, to switch plans, "
                "members must call the HFS Client Enrollment Broker at "
                "1-877-912-8880.&rdquo;</p>",
                "<p>This guide has not researched HealthChoice Illinois MLTSS "
                "plans themselves. Ask your parent&rsquo;s care coordinator, "
                "or the HFS Client Enrollment Broker, which plan your parent is "
                "in now and what changing it would mean.</p>",
            ]),
            ("How and when to enrol or switch", [
                "<p>HFS&rsquo;s enrolment page names three ways to enrol in a "
                "FIDE SNP: use the &ldquo;Find Plans Now&rdquo; tool on "
                "Medicare.gov and select &ldquo;Medicaid&rdquo; when asked if "
                "you get help with your Medicare health or drug costs; call "
                "the plan or visit its website; or call 1-800-MEDICARE "
                "(1-800-633-4227), TTY 1-877-486-2048.</p>",
                "<p>The Medicare <strong>Open Enrollment Period</strong> runs "
                "&ldquo;October 15 - December 7 of each year,&rdquo; and "
                "coverage chosen then starts on 1 January, as long as the plan "
                "gets the request by 7 December. Outside that window, HFS says "
                "&ldquo;members eligible for a FIDE SNP can enroll "
                "once-per-month in a FIDE SNP using the Integrated Care "
                "SEP,&rdquo; with coverage starting the first of the month "
                "after the plan gets the request. A separate Dual/LIS special "
                "enrolment period lets a dually eligible member go back to "
                "Original Medicare with a standalone prescription drug plan, or "
                "switch drug plans, once a month. HFS says these special "
                "enrolment periods &ldquo;won&rsquo;t allow enrollment into "
                "non-D-SNP Medicare Advantage Plans.&rdquo;</p>",
                "<p>For free help choosing a plan, see "
                '<a href="/guides/illinois-senior-health-insurance-program/">'
                "Who can help my parent choose a Medicare plan for free in "
                "Illinois?</a></p>",
            ]),
            ("What this guide could not verify", [
                "<p>HFS&rsquo;s pages give no premium, copay or other dollar "
                "figure for a FIDE SNP, so this guide does not publish one. "
                "Compare plans&rsquo; costs on Medicare.gov or with the plan "
                "itself. Several HFS pages still describe the change in the "
                "future tense, as written before it took effect; this guide "
                "reports what they say happened on 1 January 2026.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>A FIDE SNP is one way a dually eligible parent&rsquo;s "
                "Medicare and Medicaid are delivered. Whether Illinois helps "
                "pay a Medicare premium at all is a separate question, covered "
                'in <a href="/guides/illinois-medicare-savings-program/">Can '
                "Illinois help pay my parent&rsquo;s Medicare premium?</a> If "
                "your parent gets home care through a dual eligible special "
                "needs plan and something is going wrong, "
                '<a href="/guides/illinois-home-care-ombudsman-program/">What '
                "to do when your parent&rsquo;s in-home care isn&rsquo;t "
                "working in Illinois</a> covers the free advocate.</p>",
                "<p>None of this decides what level of care your parent "
                "needs; a plan arranges and pays for care, it does not decide "
                'how much is right. The <a href="/">free six-question '
                "assessment</a> on this site walks through that. It asks for "
                "no name, no email and no phone number, and your answers never "
                "leave your device.</p>",
            ]),
        ],
    },

    {
        "slug": "illinois-assisted-living-involuntary-move-out",
        "bridge": ("Knowing the notice and appeal process is a different question "
               "from knowing whether your parent actually needs a higher level of "
               "care than this community can give."),
        "reviewed": "2026-12-01",
        "listed": "2026-11-23",
        "title": "Can an Illinois Assisted Living Make Your Parent Move Out?",
        "h1": "Can an Illinois assisted living make your parent move out, and how much notice must it give?",
        "desc": ("IDPH's form requires 30 days' written notice and a right to "
                 "appeal before an Illinois assisted living can end a stay. The "
                 "process, from the state's paperwork."),
        "intent": "worry / resident rights",
        "answer": ("<strong>Only through a formal process &mdash; not simply by "
                   "being asked to leave.</strong> The Illinois Department of "
                   "Public Health's own Involuntary Termination of Residency form "
                   "states that a <strong>30-day prior written notice</strong> "
                   "must go to the resident, the resident&rsquo;s representative, "
                   "or both, and to the long-term care ombudsman, and that a "
                   "resident who appeals the termination &ldquo;has the right to "
                   "continue to reside in the "
                   "establishment until a decision is rendered.&rdquo; To contest "
                   "it, call IDPH&rsquo;s Division of Assisted Living at "
                   "<strong>217-782-2448</strong> or send IDPH a signed Appeal "
                   "Hearing Request form, which says: &ldquo;Please submit completed "
                   "forms within 10 DAYS after receiving the Involuntary "
                   "Termination of Residency form from the facility.&rdquo; The form "
                   "gives no separate deadline for an appeal by phone, so ask for "
                   "the hearing within those 10 days either way. The Illinois "
                   "Department on Aging&rsquo;s residents&rsquo; rights brochure, "
                   "which it says is &ldquo;appropriate for nursing homes and "
                   "assisted living&rdquo;, lists four reasons a facility can make "
                   "a resident leave &mdash; see below."),
        "sources": srcs("idph_al_itr_form", "idoa_ltc_rights_page", "idoa_resident_rights_brochure", "idph_al_div", "idoa_ombudsman", "idoa_ombudsman_contact",
                        "ilcs_al_75_cur", "ilcs_al_80_cur", "ilcs_al_95_cur", "pa_104_0191"),
        "body": [
            ("What IDPH's own form requires before a move-out", [
                "<p>When a family searches for whether an Illinois assisted "
                "living or shared housing establishment can make a resident "
                "leave, the most direct answer is the state's own paperwork for "
                "it. The Illinois Department of Public Health (IDPH) publishes "
                "an <em>Assisted Living and Shared Housing Involuntary "
                "Termination of Residency</em> form, and the form itself states "
                "the rule in one sentence: &ldquo;A 30-day prior written notice "
                "must be provided to the resident, resident&rsquo;s "
                "representative, or both, and to the long-term care "
                "ombudsman.&rdquo; The same form adds: &ldquo;The establishment "
                "must notify the Illinois Department of Public Health when it "
                "initiates the termination process.&rdquo; So a termination is "
                "not a private matter between the resident "
                "and the establishment; the state is notified too.</p>",
                "<p>The form itself has a line the establishment must fill in, "
                "labelled &ldquo;Reason for Residency Termination&rdquo;. "
                "The Department on Aging&rsquo;s residents&rsquo; rights brochure "
                "adds that the written notice must include why the resident is "
                "being asked to move.</p>",
            ]),
            ("The right to appeal, and what happens while you wait", [
                "<p>The same IDPH form sets out exactly how a resident "
                "contests a termination: by calling IDPH's Division of "
                "Assisted Living at <strong>217-782-2448</strong>, or by "
                "sending a signed Appeal Hearing Request form to IDPH. The "
                "accompanying "
                "Hearing Request form gives the deadline in capital letters: "
                "&ldquo;Please submit completed forms within 10 DAYS after "
                "receiving the Involuntary Termination of Residency form from "
                "the facility.&rdquo;</p>",
                "<p>Filing on time matters, because of what the form says "
                "happens next: &ldquo;The resident has the right to continue to "
                "reside in the establishment until a decision is rendered.&rdquo; "
                "The Hearing Request form can be mailed or faxed to "
                "217-557-2432, to the Illinois Department of Public Health, "
                "Division of Assisted Living, 525 West Jefferson Street, 5th "
                "Floor, Springfield, Illinois 62761. The termination form also "
                "has a line naming the person at the establishment who will "
                "assist with relocation.</p>",
            ]),
            ("What reasons can be given", [
                "<p>The question families actually ask is broader than notice "
                "periods: can an establishment end a stay because a parent's "
                "care needs have grown? The Illinois Department on Aging's "
                "brochure <em>Residents&rsquo; Rights for People in Long-Term "
                "Care Facilities</em>, which the Department's residents' rights "
                "page describes as &ldquo;appropriate for nursing homes and "
                "assisted living&rdquo;, says a facility can make a resident "
                "leave because the bill has not been paid, the resident is "
                "dangerous to themselves or others, their medical needs cannot "
                "be met, or the facility closes.</p>",
                "<p>The full assisted living rules are in Part 295 of the "
                "Illinois Administrative Code, which IDPH's Assisted Living "
                "page links to as &ldquo;Assisted Living and Shared Housing - "
                "295 Administrative Code&rdquo;.</p>",
                "<p>Practically, that means: ask the establishment to point to "
                "the specific reason it wrote on your parent's notice, and call "
                "IDPH's Division of Assisted Living (217-782-2448) or the "
                "Long-Term Care Ombudsman Program to ask whether that reason "
                "matches a recognised ground for termination before deciding "
                "whether to appeal.</p>",
            ]),
            ("What the Act itself says, as amended on 1 January 2026", [
                "<p>The Assisted Living and Shared Housing Act sets out the rules "
                "behind those forms. Its current text includes changes made by "
                "Public Act 104-0191, which took effect on 1 January 2026.</p>",
                "<p><strong>The reasons it allows.</strong> Under the Act, "
                "residency can be ended involuntarily only:</p>"
                '<ul class="res__list">'
                "<li>under Section 75 of the Act: when the establishment cannot "
                "provide or secure appropriate services, the resident needs a level "
                "or type of service it is not licensed for or does not provide, or "
                "it does not have staff in the numbers and with the skills those "
                "services need; when the services available are no longer adequate "
                "to meet the resident&rsquo;s needs; or when the resident has one of "
                "the conditions Section 75 lists, such as posing a serious threat to "
                "themselves or others or needing total assistance with two or more "
                "activities of daily living;</li>"
                "<li>for not paying contracted charges, after the resident and "
                "their representative have had at least 30 days&rsquo; written "
                "notice of the delinquency and at least 15 days to cure it;</li>"
                "<li>for not signing the service delivery contract or not "
                "substantially complying with its terms or with the lease, or for "
                "not complying with the assessment requirements in Section 15 of "
                "the Act.</li></ul>",
                "<p>In an emergency, the 30-day period of the written notice can be "
                "waived; the Act defines an emergency as imminent danger of death or "
                "serious physical harm to a resident.</p>",
                "<p><strong>Before the move.</strong> The establishment must try "
                "to resolve the problem with the resident or their representative "
                "and record that it tried, except in an emergency. It must also "
                "offer help with the move, including information on other places "
                "to live, and the resident chooses among the available places "
                "except when an emergency makes that impossible.</p>",
                "<p><strong>While an appeal is pending.</strong> A request for a "
                "hearing stops the termination until IDPH decides. During that "
                "time the establishment may not end or reduce a service, without "
                "the consent of the resident or their representative, to make it "
                "harder or impossible for the resident to stay.</p>",
                "<p><strong>Emergencies and hospital stays.</strong> Since 1 January 2026, an "
                "establishment that can safely care for the resident may not start "
                "an emergency termination when the resident has been in hospital "
                "and the resident&rsquo;s physician, the establishment&rsquo;s "
                "manager and its director of nursing state that coming back would "
                "not put the resident in imminent danger of death or serious "
                "physical harm, or when the emergency can be removed by changes in "
                "activities, health care, personal care or available rooms that fit "
                "the establishment&rsquo;s license and services. If the dispute is about an establishment not "
                "taking a resident back after a hospital stay or other absence, "
                "and IDPH finds the termination does not meet the Act, IDPH orders "
                "immediate readmission, unless a condition that would have allowed "
                "the move develops in that time. An establishment that does not "
                "readmit after such an order is fined.</p>",
                "<p><strong>Two rights added in 2026.</strong> If an establishment "
                "withdraws a notice of involuntary termination, the resident has "
                "the right to keep living there. And the Act&rsquo;s list of "
                "resident rights now includes the right not to be unlawfully "
                "transferred or discharged.</p>",
            ]),
            ("Your parent's broader rights as a resident", [
                "<p>The Illinois Department on Aging's page on residents' "
                "rights in long-term care facilities states that care facility "
                "residents keep certain rights, protections and privileges "
                "under both Illinois and federal law. The Long-Term Care "
                "Ombudsman Program &mdash; which "
                "the involuntary termination notice must also be sent to "
                "&mdash; is reached by calling the Department on Aging&rsquo;s "
                "<strong>Senior HelpLine at 1-800-252-8966 (711 TRS)</strong>, "
                "and the Department lists involuntary transfers or discharges "
                "among the reasons to contact an ombudsman.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>This page covers assisted living and shared housing "
                "establishments specifically, which IDPH&rsquo;s Division of "
                "Assisted Living licenses, and whose notice and appeal forms are "
                "the ones described above. For the wider set of residents&rsquo; "
                "rights Illinois publishes for nursing homes and other care "
                "facilities, see "
                '<a href="/guides/illinois-nursing-home-resident-rights/">What '
                "rights does your parent have in an Illinois nursing home or "
                "care facility?</a> To report a live concern rather than "
                "appeal a termination notice, see "
                '<a href="/guides/illinois-care-facility-complaint/">How to '
                "report a problem at an Illinois care facility</a>.</p>",
                "<p>If a termination notice cites care needs your parent's "
                "current setting cannot meet, the "
                '<a href="/">free six-question assessment</a> on this site can '
                "help you think through what level of care fits now. It asks "
                "for no name, no email and no phone number, and your answers "
                "never leave your device.</p>",
            ]),
        ],
    },

    {
        "slug": "illinois-nursing-home-responsible-party",
        "bridge": ("Signing paperwork at admission is a different moment from "
               "knowing whether a nursing home is even the right level of care "
               "for your parent in the first place."),
        "reviewed": "2026-11-23",
        "title": "Should You Sign a Nursing Home Contract as Responsible Party?",
        "h1": "Should I sign my parent's nursing home admission contract as the responsible party?",
        "desc": ("Federal law bars a certified nursing home from making you "
                 "personally pay your parent's bill. What responsible-party "
                 "language can and cannot ask of you."),
        "intent": "worry / legal",
        "answer": ("<strong>Not as a personal guarantee of payment &mdash; and "
                   "a Medicare- or Medicaid-certified nursing home is not "
                   "allowed to make you.</strong> Federal "
                   "regulation 42 CFR 483.15(a)(3), which binds every Medicare- "
                   "or Medicaid-certified nursing facility, states the facility "
                   '&ldquo;must not request or require a third party guarantee '
                   "of payment to the facility as a condition of admission or "
                   "expedited admission, or continued stay in the "
                   "facility.&rdquo; Medicare's own consumer guide lists, among "
                   "things a nursing home isn&rsquo;t allowed to do: "
                   "&ldquo;Make a third party (like your family) pay your "
                   "nursing home bill.&rdquo; It may only ask a representative "
                   "with legal access to your parent&rsquo;s own money to use "
                   "that money to pay, and the Illinois Department on Aging&rsquo;s "
                   "residents&rsquo; rights brochure states a similar limit in "
                   "its own words."),
        "sources": srcs("cms_qso2514_nh", "medicare_nh_guide", "idoa_resident_rights_brochure"),
        "body": [
            ("The federal rule, in the regulation's own words", [
                "<p>The requirement sits in the Medicare and Medicaid "
                "requirements for participation every certified nursing facility "
                "must meet. CMS's current surveyor guidance (QSO-25-14-NH) "
                "quotes the regulation directly: &ldquo;The facility must not "
                "request or require a third party guarantee of payment to the "
                "facility as a condition of admission or expedited admission, "
                "or continued stay in the facility.&rdquo; The same guidance "
                "states plainly who that protects: &ldquo;The prohibition "
                "against third-party guarantees applies to all residents and "
                "prospective residents in all certified long term care "
                "facilities, regardless of payment source.&rdquo; Your "
                "parent's ability to private-pay does not remove this "
                "protection.</p>",
                "<p>What is still allowed is narrow and specific. CMS's "
                "guidance continues: &ldquo;the facility may request and "
                "require a resident representative with legal access to the "
                "resident&rsquo;s funds available to pay for facility care to "
                "access and use the resident&rsquo;s money or other assets to "
                "pay for care, as authorized by law. The facility may request "
                "and require this representative to sign a contract, without "
                "incurring personal liability, to provide the facility with "
                "payment from the resident&rsquo;s income or assets.&rdquo; "
                "That is a promise to pay from <em>your parent's</em> money if "
                "you control it &mdash; not a promise to pay from "
                "<em>yours</em>.</p>",
            ]),
            ("Language that counts as noncompliant, even without the word &ldquo;guarantee&rdquo;", [
                "<p>CMS's guidance is explicit that a facility cannot get "
                "around the rule by avoiding the word &ldquo;guarantee.&rdquo; "
                "It states: &ldquo;language can be noncompliant even if it does "
                "not specifically reference a &lsquo;guarantee&rsquo; by a "
                "third party. Any language contained in an agreement that "
                "seeks to hold a third party personally responsible for paying "
                "the facility would violate this requirement.&rdquo; The "
                "guidance lists examples of what that covers, including:</p>",
                "<ul class=\"res__list\">"
                "<li>Language that holds both the resident and a "
                "representative or other individual jointly responsible for "
                "sums due to the facility (naming the resident alone is "
                "allowed).</li>"
                "<li>Language that holds a representative personally liable "
                "for &ldquo;breach of an obligation in the agreement,&rdquo; "
                "such as not applying for Medicaid in time.</li>"
                "<li>Language that does not mention a guarantee but "
                "&ldquo;implies the resident could be discharged if the "
                "representative does not voluntarily agree to personally pay "
                "to prevent the discharge.&rdquo;</li>"
                "<li>Language that holds a representative personally liable "
                "for unpaid amounts because they did not supply accurate "
                "financial information or report a change in the "
                "resident&rsquo;s finances.</li></ul>",
                "<p>CMS's guidance also states this is not limited to the "
                "main admission agreement: noncompliant language is a problem "
                "&ldquo;if it appears in the main document that a facility "
                "uses as its admission agreement or in other documents that "
                "are signed at admission,&rdquo; and a facility &ldquo;cannot "
                "use such language in agreements regarding a resident&rsquo;s "
                "continued stay&rdquo; after admission either.</p>",
            ]),
            ("What Medicare tells families directly", [
                "<p>Medicare's own consumer guide, <em>Your Guide to Living in "
                "a Nursing Home</em>, puts the same rule in plain language "
                "under the heading &ldquo;Read your admission agreement "
                "carefully&rdquo;: &ldquo;You aren&rsquo;t required to agree "
                "to everything. For example, a nursing home isn&rsquo;t "
                "allowed to: Make a third party (like your family) pay your "
                "nursing home bill. It may only ask your family to use your "
                "money to pay the bills (if your family has legal access to "
                "your funds).&rdquo; The same guide also flags a separate "
                "clause worth watching for: a nursing home &ldquo;isn&rsquo;t "
                "allowed to&rdquo; require you to sign a binding-arbitration "
                "agreement, resolving disputes outside court, as a condition "
                "of admission or care.</p>",
                "<p>Medicare's practical advice if something in the agreement "
                "concerns you: &ldquo;cross out the item with a pen or marker "
                "before signing to show you don&rsquo;t agree.&rdquo; It also "
                "suggests asking a lawyer to review the agreement first, if "
                "you have one.</p>",
            ]),
            ("How Illinois's residents' rights brochure puts it", [
                "<p>Illinois&rsquo;s Department on Aging publishes a residents&rsquo; "
                "rights brochure for long-term care facilities that states "
                "the same protection in its own words, with a differently "
                "worded exception from the federal rule: &ldquo;Your facility must "
                "not require anyone else to sign an agreement stating they "
                "will pay for your bill unless they are your court appointed "
                "guardian.&rdquo; Notice the difference from the federal "
                "exception above: Illinois&rsquo;s brochure names a <strong>court "
                "appointed guardian</strong>, while the federal rule speaks "
                "more broadly of a representative with &ldquo;legal access&rdquo; "
                "to a resident's funds. This guide read both documents as "
                "written and is reporting that difference rather than "
                "resolving it &mdash; which one applies to a specific "
                "representative (an agent under a power of attorney, for "
                "example, versus a court-appointed guardian) is a question for "
                "the facility, the Long-Term Care Ombudsman, or an elder law "
                "attorney, not something this guide will guess at.</p>",
            ]),
            ("A gap this guide could not close: assisted living", [
                "<p>CMS&rsquo;s guidance says the federal rule above, 42 CFR "
                "483.15(a)(3), applies to &ldquo;all certified long term care "
                "facilities&rdquo;; none of the three sources this guide read "
                "addresses assisted living or shared housing contracts. This guide "
                "searched for an equivalent Illinois government page "
                "addressing responsible-party or guarantor language "
                "specifically in assisted living contracts and did not find "
                "one on an allowed host. If your parent is moving into "
                "assisted living rather than a nursing home, do not assume "
                "the same federal protection applies &mdash; read carefully any "
                "signature line that would make you a responsible party or "
                "guarantor, and ask the establishment "
                "in writing what liability it creates before signing.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>This page is about one clause in an admission agreement, "
                "not the rest of a resident's rights once admitted. For the "
                "fuller list &mdash; money, privacy, discharge and grievances "
                "&mdash; see "
                '<a href="/guides/illinois-nursing-home-resident-rights/">What '
                "rights does your parent have in an Illinois nursing home or "
                "care facility?</a> For a decision about health care "
                "authority rather than payment, see "
                '<a href="/guides/illinois-advance-directive-power-of-attorney/">'
                "Does your parent need a power of attorney for health "
                "care?</a>, which covers a different kind of document "
                "entirely.</p>",
                "<p>If you are still weighing whether a nursing home is the "
                "right setting at all, the "
                '<a href="/">free six-question assessment</a> on this site '
                "walks through that separately. It asks for no name, no "
                "email and no phone number, and your answers never leave "
                "your device.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-medicaid-pending-nursing-home",
        "bridge": ("Getting the application decided is a different question from "
                   "knowing whether a nursing home is the right level of care for "
                   "your parent in the first place."),
        "reviewed": "2026-11-27",
        "title": "Medicaid Pending in an Illinois Nursing Home: Who Pays, How Long",
        "h1": "My parent is in an Illinois nursing home and Medicaid is still pending. What happens now?",
        "desc": ("How long Illinois has to decide a long-term care Medicaid "
                 "application, what Provisional Eligibility is, and what your "
                 "parent may owe while it is pending."),
        "intent": "admission / Medicaid",
        "answer": ("<strong>Illinois is meant to decide most long-term care "
                   "Medicaid applications within 45 days, and when the state "
                   "runs late, HFS can let the nursing home bill Medicaid before "
                   "the final decision.</strong> HFS calls this Provisional "
                   "Eligibility; its November 2023 notice states that "
                   "&ldquo;The Provisional Eligibility process will occur monthly "
                   "as long as eligibility determinations exceed the 45 day "
                   "threshold.&rdquo; Meanwhile, the HFS brochure for nursing "
                   "home applicants says eligibility &ldquo;usually begins with "
                   "the month you apply&rdquo; and can reach back up to three "
                   "months before it (HFS says that falls to two months from 1 "
                   "January 2027), and that your parent &ldquo;may also be "
                   "responsible to pay for some of your long term care "
                   "services.&rdquo;"),
        "sources": srcs("oag_ltc_2025", "hfs_pe_notice_2023", "hfs_pe_faq",
                        "hfs_3191", "hfs_fed_medicaid_faq", "hfs_abe_ltc_faq", "hfs_ltc_clients",
                        "idoa_resident_rights_brochure"),
        "body": [
            ("How long Illinois has to decide, and how long it really takes", [
                "<p>A parent who moves into a nursing home before Medicaid has "
                "approved them is often described as <em>Medicaid "
                "pending</em>. HFS&rsquo;s page for long-term care clients "
                "says that if you want the state to pay for nursing home care, "
                "you must apply for medical benefits through the Department of "
                "Human Services (DHS) and obtain a needs screening through the "
                "Department on Aging or DHS.</p>",
                "<p>The Illinois Auditor General&rsquo;s July 2025 audit of "
                "long-term care Medicaid decisions sets out the deadlines: "
                "under the federal rules and the Illinois Administrative Code, "
                "a decision is due within <strong>45 days</strong> for "
                "applicants who are not applying on the basis of a disability; "
                "for applicants who are, the federal limit is 90 days and "
                "Illinois sets 60. The audit also records that "
                "&ldquo;The applicant, his or her spouse, an approved "
                "representative, or the facility in which the applicant lives "
                "may request a 30-day extension to provide verification of "
                "current resources or resources transferred during the "
                "look-back period,&rdquo; and that a second 30-day extension "
                "may be allowed on request.</p>",
                "<p>In practice, the auditors tested a sample of 50 "
                "applications submitted in 2023 and found that 11 of them "
                "(22%) were pending past the required number of days. The "
                "report states: &ldquo;For the 50 applications "
                "sampled, it took on average 41 days from receipt of "
                "application to decision.&rdquo; Applications sent to the HFS "
                "Office of Inspector General for an asset investigation took "
                "longer: &ldquo;The applications that were referred to HFS OIG "
                "spent on average 58 days at the OIG.&rdquo;</p>",
            ]),
            ("Provisional Eligibility: what happens when the state is late", [
                "<p>HFS first set up Provisional Eligibility in 2018. Its "
                "provider notice of 27 November 2023 explains that delays grew "
                "again after the COVID-19 emergency ended, and that &ldquo;HFS "
                "has reimplemented the assignment of Provisional Eligibility "
                "for LTC applications which meet the criteria "
                "requirements.&rdquo; Citing the Public Aid Code, the notice "
                "states that &ldquo;individuals given Provisional Eligibility "
                "are entitled to receive the same services as individuals with "
                "regular Medicaid eligibility regardless of fee-for-service or "
                "Managed Care Organization (MCO) plan enrollment.&rdquo;</p>",
                "<p>HFS&rsquo;s questions-and-answers document on the process "
                "makes four points a family should know:</p>",
                "<ul class=\"res__list\">"
                "<li><strong>Nobody has to ask for it.</strong> &ldquo;Provisional "
                "Eligibility is not requested.&rdquo; HFS reviews applications "
                "and nursing home admissions pending more than 45 days each "
                "month.</li>"
                "<li><strong>Delays the family causes do not count.</strong> "
                "&ldquo;State delays in excess of 45 days in processing "
                "submission of a complete application do not include delays "
                "caused by incomplete applications or applicant requests for "
                "extensions in timeframes to submit required "
                "verifications.&rdquo;</li>"
                "<li><strong>A spend-down is not &lsquo;pending&rsquo;.</strong> "
                "&ldquo;Cases in resource spenddown status are not considered "
                "pending and will not be eligible for Provisional "
                "Eligibility.&rdquo;</li>"
                "<li><strong>It is not the final decision.</strong> DHS "
                "caseworkers continue to process the application, and the "
                "document states that &ldquo;Questions regarding the status of "
                "a pending Medicaid application should be sent to the "
                "appropriate DHS office.&rdquo;</li></ul>",
            ]),
            ("What your parent may owe while the application is pending", [
                "<p>The HFS brochure for people applying for nursing home "
                "coverage (HFS 3191, revised February 2015 and still linked "
                "from HFS&rsquo;s long-term care page) states that if the "
                "application is approved, &ldquo;your eligibility for medical "
                "benefits usually begins with the month you apply, as long as "
                "you meet all the eligibility requirements,&rdquo; and that "
                "&ldquo;you may be eligible for medical benefits for up to "
                "three months before the month you apply.&rdquo;</p>",
                "<p>That brochure predates a federal change. HFS&rsquo;s page on "
                "how federal changes affect Illinois Medicaid states: "
                "&ldquo;Effective January 1, 2027, retroactive coverage will be "
                "decreased from 3 months to 2 months for all Illinois Medicaid "
                "customers.&rdquo; For an application made in 2027 or later, "
                "count on at most two months of coverage before the month you "
                "apply, not three.</p>",
                "<p>The same brochure advises: &ldquo;If possible, do not pay "
                "your medical bills until you learn whether or not you are "
                "eligible for medical benefits from the state.&rdquo; It "
                "immediately adds that, depending on income and resources, it "
                "may be necessary to pay part of those bills, and that "
                "&ldquo;You may also be responsible to pay for some of your long "
                "term care services.&rdquo; Once a case is decided, "
                "&ldquo;Your local FCRC will tell you how much of your own money "
                "you will have to pay to the nursing home or SLF each "
                "month.&rdquo; (An FCRC is a DHS Family Community Resource "
                "Center.)</p>",
                "<p>None of the HFS pages read for this guide sets out what a "
                "nursing home may bill a resident while an application is "
                "pending. Ask the facility&rsquo;s business office to put in "
                "writing what it will charge each month until the decision, "
                "and what happens to any payment if Medicaid is later approved "
                "for those months. If the application is refused or a penalty "
                "period is imposed for gifts made in the five-year look-back, "
                "Medicaid will not pay for those months; "
                "<a href=\"/guides/illinois-medicaid-look-back-period/\">the "
                "look-back guide</a> explains how a penalty is worked out, and "
                "<a href=\"/guides/illinois-medicaid-long-term-care/\">the "
                "long-term care Medicaid guide</a> explains spend-down.</p>",
            ]),
            ("Contracts, guarantees and being asked to leave", [
                "<p>The Department on Aging&rsquo;s residents&rsquo; rights "
                "brochure states that a facility &ldquo;must not require anyone "
                "else to sign an agreement stating they will pay for your bill "
                "unless they are your court appointed guardian.&rdquo; Read any "
                "admission agreement before a family member signs it.</p>",
                "<p>The brochure lists an unpaid bill as one of four reasons a "
                "facility can make a resident leave, alongside danger to "
                "themselves or others, medical needs the facility cannot meet, "
                "and the facility closing. A written notice is required, and "
                "it must say why, explain how to appeal and include a "
                "self-addressed envelope to the Illinois Department of Public "
                "Health. A resident has the right to appeal within "
                "<strong>10 days</strong>, and the brochure says to call the "
                "Department on Aging at <strong>1-800-252-8966</strong> for help "
                "with an involuntary discharge notice. HFS&rsquo;s brochure adds "
                "that &ldquo;If you receive medical benefits, the nursing home "
                "cannot make you leave even if it decides to stop taking care of "
                "patients who receive medical benefits.&rdquo; "
                "<a href=\"/guides/illinois-nursing-home-resident-rights/\">The "
                "residents&rsquo; rights guide</a> covers the rest of the "
                "brochure.</p>",
            ]),
            ("Keeping the application moving", [
                "<p>Most of the delay a family can control is paperwork. HFS&rsquo;s "
                "long-term care application FAQ, written for facilities that file "
                "online, states: &ldquo;Yes, the application may be submitted "
                "without verifications. DHS caseworkers will attempt to verify "
                "income information electronically. If that is not possible, the "
                "caseworker will send a request for the information. An "
                "application cannot be processed without all necessary "
                "verifications.&rdquo;</p>",
                "<ul class=\"res__list\">"
                "<li>Find out who filed the application &mdash; the family or the "
                "nursing home &mdash; and the date it was entered, since HFS "
                "counts the 45 days for Provisional Eligibility from the date "
                "an application is entered online.</li>"
                "<li>Answer every caseworker request by its due date, and if "
                "bank or transfer records will take longer, ask for the 30-day "
                "extension in writing rather than letting the request lapse. "
                "Remember that an extension you ask for is not counted as a "
                "state delay.</li>"
                "<li>Make sure the needs screening has been done; "
                "<a href=\"/guides/illinois-nursing-home-preadmission-screening/\">the "
                "pre-admission screening guide</a> explains it.</li>"
                "<li>Ask the facility whether a pending application has passed "
                "45 days and been picked up for Provisional Eligibility.</li>"
                "</ul>",
            ]),
            ("Before your parent moves in", [
                "<p>If a move is still being planned, it is worth asking each "
                "nursing home how it handles a resident whose Medicaid "
                "application is pending, and asking for its answer in writing, "
                "before choosing. And if you are not yet sure a nursing home is "
                "the right level of care, the "
                "<a href=\"/\">free six-question assessment</a> on the home "
                "page can help you think it through before you apply.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-money-management-program",
        "bridge": ("Knowing a volunteer bookkeeper exists is a different question "
               "from knowing whether your parent can still manage living at home "
               "at all."),
        "reviewed": "2026-11-10",
        "title": "Who Can Help My Parent Pay Bills and Manage Money in Illinois?",
        "h1": "Who can help my parent pay bills and manage money in Illinois?",
        "desc": ("Volunteers trained by Illinois-contracted agencies help "
                 "older adults budget and pay bills, but only on two "
                 "eligibility paths and where a Program Site reaches."),
        "intent": "benefits question",
        "answer": ("<strong>Yes, through a specific state programme</strong> "
                   "&mdash; but only for two groups: a parent already approved "
                   "for the Community Care Program, or one with a "
                   "<strong>substantiated Adult Protective Services case</strong>, "
                   "and only in the parts of Illinois a local Program Site "
                   "actually covers. The Illinois Department on Aging's "
                   "Volunteer Money Management Program trains, matches and "
                   "monitors volunteers who budget, pay bills, and can be named "
                   "a parent's <strong>Social Security representative "
                   "payee</strong>. Its own current site list does not show a "
                   "Program Site reaching Evanston Township &mdash; call the "
                   "Senior HelpLine to check before assuming it is out of "
                   "reach."),
        "sources": srcs("idoa_money_mgmt", "idoa_money_mgmt_sites", "idoa_resident_rights_brochure"),
        "body": [
            ("What the Volunteer Money Management Program actually does", [
                "<p>The Illinois Department on Aging describes its Volunteer "
                "Money Management Program as &ldquo;a protective service that "
                "assists low-income older persons who have difficulty managing "
                "their personal household budgets, paying bills&rdquo;. Its own "
                "page lists what that covers in practice: &ldquo;keeping track "
                "of banking records, intervening with creditors, completing "
                "medical forms&rdquo;, &ldquo;setting up a budget, writing "
                "checks, balancing a checkbook&rdquo;, and &ldquo;assisting with "
                "large purchases&rdquo;.</p>",
                "<p>The department's page describes a service, not a legal "
                "arrangement, and says nothing about how it relates to "
                "<a href=\"/guides/illinois-advance-directive-power-of-attorney/\">"
                "a power of attorney</a> or a guardianship. Local Program Sites "
                "recruit, select, train, match and monitor the volunteers; the "
                "department administers the programme and monitors the Program "
                "Sites.</p>",
            ]),
            ("Who qualifies &mdash; and where", [
                "<p>The department's page gives exactly two eligibility paths. "
                "The programme is &ldquo;available to Community Care Program "
                "(CCP) participants&rdquo; &mdash; see "
                '<a href="/guides/illinois-community-care-program/">Can my '
                "parent get paid help at home in Illinois?</a> for what CCP "
                "itself requires &mdash; or to &ldquo;individuals who have a "
                "substantiated Adult Protective Services (APS) case in certain "
                "areas of the State&rdquo;. For what Adult Protective Services investigates and how to report, see "
                '<a href="/guides/illinois-elder-abuse-reporting/">What to do '
                "about suspected elder abuse or neglect at home in "
                "Illinois</a>.</p>",
                "<p>Both paths carry the same catch: &ldquo;in certain areas of "
                "the State&rdquo; is doing real work in that sentence. This is "
                "not a programme every Illinois county runs &mdash; it operates through contracted local Program Sites, and whether "
                "one serves your parent's township decides whether any of this "
                "is actually available to them.</p>",
            ]),
            ("Volunteers, training, and acting as a Social Security "
             "representative payee", [
                "<p>The department's page states that &ldquo;Local Program "
                "Sites, contracted by the Illinois Department on Aging, "
                "recruit, select, train, match and monitor the "
                "volunteers&rdquo;, and that the department itself "
                "&ldquo;administers the program and monitors the local Program "
                "Sites&rdquo;. Volunteers are matched to an older adult who "
                "needs help &ldquo;organizing, reviewing, and paying "
                "bills&rdquo;.</p>",
                "<p>One sentence on the page matters more than the rest for a "
                "family wondering how a parent's Social Security benefit gets managed: &ldquo;Volunteers also "
                "serve as Representative Payees, persons designated by the "
                "Social Security Administration to manage the monthly benefits "
                "of certain beneficiaries.&rdquo; That is the same role the "
                "Illinois Department on Aging's own resident-rights brochure "
                "warns a long-term care facility may not take on &ldquo;without your "
                "permission&rdquo; &mdash; this programme is one way to have that role filled by a trained volunteer from a Program Site the department monitors.</p>",
            ]),
            ("What this guide could not verify, and will not guess at", [
                "<p>The department's page does not state what the programme "
                "costs a family, does not describe how a volunteer is screened beyond saying Program Sites &ldquo;recruit, select, train, match and monitor the volunteers&rdquo;, and does not explain what "
                "happens if a volunteer mishandles money beyond saying the "
                "department &ldquo;monitors&rdquo; Program Sites. This guide "
                "will not guess at a fee, a background-check standard, or a "
                "complaint process the page itself does not spell out. Ask the "
                "Program Site named for your area, or the Senior HelpLine, "
                "directly.</p>",
            ]),
            ("Is a Program Site actually near Evanston?", [
                "<p>The department publishes the current roster as a PDF, "
                "&ldquo;Find Your Local Program Site/Agency&rdquo;, organised by numbered PSA. The copy this "
                "guide read, dated 22 October 2026, lists two Program Sites under PSA 13: Kenneth W. Young Centers "
                "for Elk Grove and Schaumburg Townships, and Oak Park Township "
                "Senior Services for Oak Park and River Forest Townships. "
                "Neither covers Evanston Township, and this guide found no "
                "separate listing for the City of Chicago or the rest of Cook "
                "County on that document.</p>",
                "<p>That is a fact about one dated PDF, not a permanent answer. "
                "Program Site lists change, and the department's page itself tells families to contact their local Care Coordination Unit, found with its map tool, to find out if they are eligible. Call the Senior HelpLine at <strong>1-800-252-8966 "
                "(711 TRS)</strong> and ask directly whether a Program Site "
                "currently serves Evanston Township, rather than relying on "
                "either this guide or an out-of-date list found elsewhere.</p>",
            ]),
            ("How to find out, for your specific parent", [
                "<p>Start with your parent's local Care Coordination Unit, "
                "found through the department's map tool: the department's page "
                "says to contact it to learn more about this programme and find "
                "out if you are eligible. Ask there whether your parent's "
                "situation &mdash; already on CCP, or with a substantiated APS "
                "case &mdash; qualifies, and whether a Program Site reaches "
                "where your parent lives. The department's Senior HelpLine is "
                "<strong>1-800-252-8966 (711 TRS)</strong>.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>This is a narrow tool for a narrow problem: bills going unpaid or a benefit cheque with nobody to manage it. If the honest picture "
                "is bigger than that &mdash; your parent can no longer manage "
                "daily life safely on their own &mdash; see "
                '<a href="/guides/levels-of-senior-care-explained/">Assisted '
                "living, memory care, skilled nursing and rehabilitation "
                "&mdash; what is the difference?</a> And if the real question "
                "is who should be allowed to make decisions at all, rather "
                "than who can help with this month's bills, see "
                '<a href="/guides/illinois-advance-directive-power-of-attorney/">'
                "Does my parent need a power of attorney for health care in "
                "Illinois?</a></p>",
                "<p>If you are not sure which of those describes your parent, "
                'the <a href="/">free six-question assessment</a> on this site '
                "walks through the specifics. It asks for no name, no email and "
                "no phone number to see your results, and your answers never "
                "leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-parent-refuses-to-move-guardianship",
        "bridge": ("Whether the law lets you decide for your parent is a separate "
                   "question from what level of care your parent actually needs."),
        "reviewed": "2026-11-24",
        "title": "Parent Refuses to Move? Illinois Options and Guardianship",
        "h1": "My parent isn't safe at home but refuses to move. What can we do in Illinois?",
        "desc": ("Illinois presumes an adult can make their own decisions. What "
                 "the state's Guardianship and Advocacy Commission says to try "
                 "first, and when guardianship applies."),
        "intent": "decision / legal",
        "answer": ("<strong>In Illinois, an adult parent decides where they live "
                   "unless a court appoints a guardian.</strong> The state&rsquo;s "
                   "Guardianship and Advocacy Commission states that &ldquo;The "
                   "law presumes that an adult eighteen years of age or older is "
                   "capable of handling his/her own affairs,&rdquo; and that "
                   "&ldquo;In Illinois, the only way someone can be a guardian for "
                   "a person who is eighteen years old or older is to be appointed "
                   "by the circuit court.&rdquo; A guardian of the person can make "
                   "decisions about residential placement, but the Commission "
                   "calls guardianship a last resort and says that where possible, "
                   "alternatives should be pursued first."),
        "sources": srcs("gac_fact_sheet", "gac_faq", "idoa_aps_program"),
        "body": [
            ("Where Illinois law starts", [
                "<p>The Commission&rsquo;s Office of State Guardian is plain that "
                "age or illness alone is not enough: &ldquo;Without more, a "
                "mental, physical or developmental disability is not sufficient "
                "for the appointment of a guardian.&rdquo; Guardianship, its fact "
                "sheet says, &ldquo;is needed when a person is unable to make and "
                "communicate responsible decisions regarding his personal care or "
                "finances due to a mental, physical or developmental "
                "disability.&rdquo;</p>",
                "<p>A parent who makes a choice the family thinks is unwise has not "
                "met that test. The Commission&rsquo;s questions-and-answers page "
                "states: &ldquo;Making incorrect or ill-advised decisions on a "
                "periodic basis is not the test. Rather, it is an inability to "
                "engage in the decision making in the first place which is "
                "important.&rdquo; It suggests four practical questions:</p>",
                "<ul class=\"res__list\">"
                "<li>&ldquo;Does the person understand that a particular decision "
                "needs to be made?&rdquo;</li>"
                "<li>&ldquo;Does the person understand the options available in "
                "any decision?&rdquo;</li>"
                "<li>&ldquo;Does the person understand the consequences of each "
                "option?&rdquo;</li>"
                "<li>&ldquo;Is the person able to properly inform appropriate "
                "parties once the decision has been made?&rdquo;</li></ul>",
                "<p>The same page says that an inability to make sound decisions "
                "about matters including where to live and when to seek medical "
                "care is an indication that a person may need some guardianship "
                "services.</p>",
            ]),
            ("What the state says to try first", [
                "<p>The Commission states: &ldquo;All possible alternatives "
                "should be explored before instituting guardianship "
                "proceedings.&rdquo; It names representative or protective payees, "
                "financial counselling and bill-paying assistance programmes, "
                "living trusts, and homemaker and other in-home support programmes "
                "as ways that may avoid the need for guardianship.</p>",
                "<p>It also points to arrangements a parent can make while they "
                "still can. Under the Illinois Power of Attorney Act, the page "
                "says, a person can appoint an agent to make property or personal "
                "and health care decisions, and &ldquo;The execution of the form "
                "requires no court involvement, and forms are readily "
                "available.&rdquo; Under the Health Care Surrogate Act, a relative "
                "or friend can make some medical decisions for a person who lacks "
                "capacity without a court appointment. "
                "<a href=\"/guides/illinois-advance-directive-power-of-attorney/\">The "
                "power of attorney guide</a> covers those documents.</p>",
            ]),
            ("If you are worried about self-neglect", [
                "<p>When a parent living at home is not managing food, medicine or "
                "safety, the Illinois Department on Aging&rsquo;s Adult Protective "
                "Services programme is another route. Its page states that it "
                "&ldquo;investigates reports of abuse, neglect, exploitation, and "
                "self-neglect of adults age 60 or older, and adults age 18-59 with "
                "disabilities living in the community,&rdquo; and gives a "
                "statewide, 24-hour hotline: <strong>1-866-800-1409</strong>. "
                "<a href=\"/guides/illinois-elder-abuse-reporting/\">The elder "
                "abuse and neglect guide</a> explains what happens after a "
                "report.</p>",
            ]),
            ("What guardianship involves", [
                "<p>The fact sheet describes two kinds. A &ldquo;guardian of the "
                "person&rdquo; is appointed when someone cannot make or "
                "communicate responsible decisions about personal care, and "
                "&ldquo;This guardian will make decisions about medical treatment, "
                "residential placement, social services and other needs.&rdquo; A "
                "&ldquo;guardian of the estate&rdquo; handles money and property. "
                "Either can be <strong>limited</strong>, covering only the "
                "decisions the court specifies, or <strong>plenary</strong>, "
                "covering all of them.</p>",
                "<ul class=\"res__list\">"
                "<li><strong>The report.</strong> Before going to court, the "
                "Commission says, one must obtain a report certifying that the "
                "person is disabled and needs a guardian, signed by a licensed "
                "physician, based on evaluations performed within 3 months of "
                "filing and including a recommendation on the most suitable "
                "living arrangement.</li>"
                "<li><strong>The petition and hearing.</strong> An "
                "&ldquo;interested person&rdquo; files a petition in the circuit "
                "court of the county where your parent lives, and the fact sheet "
                "states: &ldquo;Guardianship hearings are set within 30 days of a "
                "petition being filed with the court.&rdquo;</li>"
                "<li><strong>Your parent&rsquo;s rights.</strong> &ldquo;A person "
                "facing a guardianship adjudication has the right to a court "
                "appointed attorney and a trial by a jury of six persons.&rdquo; "
                "Most counties also appoint a guardian ad litem to advise the "
                "court independently.</li>"
                "<li><strong>Emergencies.</strong> A temporary guardian can be "
                "appointed while the case is pending, and the fact sheet says "
                "temporary guardianship &ldquo;lasts no longer than 60 "
                "days&rdquo; and is used &ldquo;only where a demonstrated harm or "
                "emergency exists.&rdquo;</li>"
                "<li><strong>Time and cost.</strong> &ldquo;Once the case is "
                "filed, it usually takes from 14 days to two months for a decision "
                "to be reached by the court.&rdquo; The petitioner usually pays "
                "filing fees, sheriff&rsquo;s fees for serving the summons, and "
                "attorney&rsquo;s fees; the fact sheet adds that "
                "&ldquo;Guardianship can be costly and complicated.&rdquo;</li>"
                "<li><strong>Who serves.</strong> &ldquo;Family members are not "
                "automatically named the legal guardian for their disabled "
                "relative.&rdquo; The judge decides. The Office of State Guardian "
                "serves only when no other suitable person is willing.</li></ul>",
                "<p>For Cook County, the Commission notes that the rules are in "
                "Part 12 of the general rules of practice for the Circuit Court of "
                "Cook County, and that the Probate Court Clerk can usually supply the "
                "physician&rsquo;s report form. The Office of State Guardian&rsquo;s "
                "toll-free intake number is <strong>1-866-274-8023</strong>.</p>",
            ]),
            ("Before you file", [
                "<p>The fact sheet ends with a warning worth reading twice: "
                "guardianship &ldquo;should never be used in a retaliatory manner "
                "or as a convenience for a health care provider or a family "
                "member.&rdquo; The Commission also says that once established, a "
                "guardianship can be extremely difficult to revoke. Talking to an "
                "attorney before filing is sensible; the Commission says an Office "
                "of State Guardian attorney or a legal assistance agency can be "
                "consulted by a family filing without one.</p>",
                "<p>Often the more useful first step is a calm conversation about "
                "what kind of help would actually make home safe, or which kind of "
                "setting would. If you are trying to work that out, the "
                "<a href=\"/\">free six-question assessment</a> on the home page "
                "is a private place to start.</p>",
            ]),
        ],
    },
    {
        "slug": "medicare-fast-appeal-hospital-rehab-discharge",
        "bridge": ("Winning a few more covered days is a different question from "
               "knowing what level of care your parent will need once those days "
               "run out."),
        "reviewed": "2026-11-29",
        "listed": "2026-11-23",
        "title": "Discharged Too Soon? How a Medicare Fast Appeal Works",
        "h1": "My parent is being discharged from the hospital or from rehab too soon. Can we appeal?",
        "desc": ("Medicare gives patients leaving a hospital or a skilled nursing "
                 "(rehab) stay the right to a fast appeal: the two notices, the "
                 "deadlines and who pays."),
        "intent": "deadline / Medicare",
        "answer": ("<strong>Yes, if Medicare is paying for the stay, you can ask "
                   "for a fast appeal &mdash; but the deadline is short.</strong> "
                   "Medicare.gov states you &ldquo;may have the right to ask for a "
                   "fast appeal if you think your services are ending too soon (or "
                   "that you&rsquo;re being discharged too soon)&rdquo; from a "
                   "hospital, a skilled nursing facility and three other kinds of "
                   "provider. An independent reviewer, the Beneficiary and Family "
                   "Centered Care-Quality Improvement Organization (BFCC-QIO), "
                   "decides. In a hospital the request is due &ldquo;no later than "
                   "the day you&rsquo;re scheduled to be discharged from the "
                   "hospital&rdquo;; in a skilled nursing facility, &ldquo;no later "
                   "than noon the day before the termination date listed on the "
                   "notice.&rdquo; The notice your parent is given tells you how to "
                   "ask."),
        "sources": srcs("medicare_fast_appeals", "medicare_discharge_checklist", "medicare_obs_status_appeal", "medicare_obs_retro_appeal"),
        "body": [
            ("Two settings, two notices", [
                "<p>Everything turns on a written notice, and which one your "
                "parent should receive depends on where they are.</p>",
                "<ul class=\"res__list\">"
                "<li><strong>In a hospital:</strong> Medicare.gov states that "
                "within 2 days of admission and before discharge, a patient "
                "should get a notice called &ldquo;An Important Message from "
                "Medicare about Your Rights,&rdquo; which it says &ldquo;is "
                "sometimes called the Important Message from Medicare or the "
                "IM.&rdquo; If the hospital gave it more than 2 days before the "
                "discharge day, the page states the hospital &ldquo;must give you "
                "a copy of your original, signed IM or give you a new one (that "
                "you must sign) before you&rsquo;re discharged.&rdquo;</li>"
                "<li><strong>In a skilled nursing facility (and with home health, "
                "hospice or a comprehensive outpatient rehabilitation "
                "facility):</strong> the notice is called the &ldquo;Notice of "
                "Medicare Non-Coverage,&rdquo; and Medicare.gov states you should "
                "get it &ldquo;at least 2 days before covered services "
                "end.&rdquo;</li></ul>",
                "<p>For both, Medicare.gov's instruction is the same: &ldquo;If "
                "you don&rsquo;t get this notice, ask for it.&rdquo; Medicare's "
                "discharge planning checklist adds: &ldquo;Read the notice "
                "carefully because it contains information about your fast appeal "
                "rights.&rdquo; Both notices include, where it applies, the date "
                "your parent's covered services will end; in a skilled nursing "
                "facility the deadline below is counted from that date, and in a "
                "hospital from the day your parent is scheduled to be "
                "discharged.</p>",
            ]),
            ("The deadlines, in Medicare's own words", [
                "<p><strong>Hospital.</strong> Follow the directions on the "
                "Important Message from Medicare &ldquo;no later than the day "
                "you&rsquo;re scheduled to be discharged from the hospital.&rdquo; "
                "Medicare.gov then states: &ldquo;If you ask for your appeal "
                "within this time frame, you can stay in the hospital while you "
                "wait to get the BFCC-QIO&rsquo;s decision. You won&rsquo;t have "
                "to pay for your stay (except for applicable coinsurance or "
                "deductibles).&rdquo; Miss it, and a late request is still "
                "possible: &ldquo;If you miss the deadline for a fast appeal, you "
                "can still ask the BFCC-QIO to review your case, but different "
                "rules and time frames apply, and you might be responsible for the "
                "cost of the hospital stay past the original day the hospital "
                "tries to discharge you.&rdquo; If the hospital deadline has "
                "passed, call the BFCC-QIO named on the notice straight away.</p>",
                "<p><strong>Skilled nursing facility (rehab).</strong> Follow the "
                "instructions on the Notice of Medicare Non-Coverage &ldquo;no "
                "later than noon the day before the termination date listed on "
                "the notice.&rdquo; If that deadline is missed and your parent "
                "is in a Medicare health plan, such as a Medicare Advantage Plan, "
                "Medicare.gov states &ldquo;you can request "
                "a fast reconsideration from your plan, but services will only be "
                "covered if there&rsquo;s a decision issued in your favor.&rdquo; "
                "The page does not say what applies after a missed deadline with "
                "Original Medicare: ask the BFCC-QIO named on the notice, or "
                "1-800-MEDICARE, straight away.</p>",
                "<p>Right after its warning about a missed hospital deadline, "
                "Medicare.gov adds, for a parent in a Medicare Advantage Plan: "
                "&ldquo;you can ask your plan for an "
                "appeal, but different rules apply.&rdquo; Read the notice your "
                "parent was given, and ask the plan which route applies before "
                "the deadline passes.</p>",
            ]),
            ("Who to call", [
                "<p>The appeal goes to the BFCC-QIO, which Medicare's checklist "
                "describes as &ldquo;an independent reviewer under contract with "
                "Medicare.&rdquo; The notice itself carries the contact details. "
                "Medicare.gov states the BFCC-QIO &ldquo;is administered for "
                "Medicare by Commence or Acentra, depending on what state you live "
                "in,&rdquo; and the checklist adds: &ldquo;You can also call "
                "1-800-MEDICARE to get the phone number for your BFCC-QIO.&rdquo; "
                "This guide does not print a number for Illinois: use the one on "
                "your parent's notice, or the one 1-800-MEDICARE gives you.</p>",
            ]),
            ("What happens after you call", [
                "<p>Medicare.gov describes the same sequence in both settings, "
                "with different timing:</p>",
                "<ul class=\"res__list\">"
                "<li>The BFCC-QIO notifies the hospital (and your parent's plan, if "
                "they have a Medicare health plan) or the facility.</li>"
                "<li>The provider gives your parent a detailed written "
                "explanation: in a hospital a &ldquo;Detailed Notice of "
                "Discharge,&rdquo; by noon the day after the hospital is "
                "notified; elsewhere a &ldquo;Detailed Explanation of "
                "Non-Coverage,&rdquo; by the end of the day the provider is "
                "notified. Both state why the services are no longer covered and "
                "the coverage rule being applied.</li>"
                "<li>The BFCC-QIO asks why you believe coverage should continue "
                "and looks at the medical records.</li>"
                "<li>It decides: in a hospital &ldquo;Within one day of getting "
                "the requested information&rdquo;; elsewhere &ldquo;By close of "
                "business the day after it gets the information it needs to make "
                "a decision.&rdquo;</li></ul>",
                "<p>Medicare.gov also states: &ldquo;You can also ask for copies of "
                "any of the materials that were sent to the BFCC-QIO.&rdquo;</p>",
            ]),
            ("What the decision means for the bill", [
                "<p><strong>If the reviewer agrees services are ending too "
                "soon:</strong> in a hospital, for a parent with Original "
                "Medicare, Medicare.gov states Medicare &ldquo;will continue to "
                "cover your hospital stay as long as medically necessary (except "
                "for applicable coinsurance or deductibles).&rdquo; For a parent "
                "in a Medicare health plan, such as a Medicare Advantage Plan, the "
                "page attaches a condition to the same hospital rule: Medicare "
                "will continue to cover the stay as long as medically necessary "
                "&ldquo;if your plan previously authorized coverage of the "
                "inpatient admission,&rdquo; or if the admission was for emergency "
                "care or the other kind of care the page names beside it. Where "
                "neither applies, it states that you &ldquo;may need to appeal the "
                "denial of coverage for your plan to pay&rdquo;. Ask the plan "
                "which applies to your parent&rsquo;s admission. In a skilled "
                "nursing facility, the page is more guarded: &ldquo;Depending on "
                "your care needs, Medicare may continue to cover&rdquo; the "
                "care.</p>",
                "<p><strong>If the reviewer agrees services should end:</strong> "
                "in a hospital, provided the deadline was met, Medicare.gov "
                "states &ldquo;you won&rsquo;t be responsible for paying the "
                "hospital charges (except for applicable coinsurance or "
                "deductibles) incurred through noon of the day after the BFCC-QIO "
                "gives you its decision.&rdquo; In a skilled nursing facility: "
                "&ldquo;You won&rsquo;t be responsible for paying for any SNF, "
                "HHA, CORF, or hospice services provided before the coverage end "
                "date on the &lsquo;Notice of Medicare Non-Coverage.&rsquo; If you "
                "continue to get services after the coverage end date, you may "
                "have to pay for those services.&rdquo;</p>",
                "<p>Read that before deciding whether your parent stays on while "
                "the appeal is decided: in a skilled nursing facility, a lost "
                "appeal leaves the days after the end date on the notice "
                "potentially your parent's to pay.</p>",
            ]),
            ("A different problem: inpatient changed to observation", [
                "<p>Medicare.gov describes a separate case: &ldquo;You can ask for "
                "a fast appeal while you&rsquo;re still in the hospital if you "
                "were admitted to the hospital as an inpatient and the hospital "
                "changed your status to &lsquo;outpatient getting observation "
                "services.&rsquo;&rdquo; It points to a separate appeal process "
                "for that, listed under appeals in Original Medicare. On that "
                "Original Medicare page, Medicare.gov says that if your parent was "
                "hospitalized on or after 14 February 2025, they have the right to "
                "this fast appeal. The page does not say whether the same appeal is "
                "open to someone in a Medicare Advantage or other Medicare health "
                "plan, so if your parent is in one, ask the plan how to appeal the "
                "change. Before leaving the "
                "hospital they should get a &ldquo;Medicare Change of Status Notice "
                "(CMS-10868)&rdquo;; if they don&rsquo;t, ask for it. Medicare.gov "
                "says it is best to file while still in the hospital, but appeal "
                "rights continue after leaving: follow the instructions on the "
                "notice or, if you can&rsquo;t find it, contact your state&rsquo;s "
                "Beneficiary and Family Centered Care Quality Improvement "
                "Organization (BFCC-QIO). It says the BFCC-QIO decides about 2 "
                "days after the appeal is filed. If it decides the status "
                "shouldn&rsquo;t have changed, your parent pays the Part A "
                "inpatient deductible and may qualify for a Medicare-covered skilled "
                "nursing facility stay within 30 days of discharge, if other "
                "coverage requirements are met. If it decides the change was right, "
                "your parent pays the Part B costs (or, without Part B, may owe the "
                "full cost of the outpatient stay) and won&rsquo;t qualify for a "
                "Medicare-covered skilled nursing facility stay after leaving.</p>",
                "<p>For some older stays, where your parent was admitted as an "
                "inpatient between 1 January 2009 and 13 February 2025 and meets "
                "the other conditions Medicare.gov lists (among them observation "
                "services after the change, and either no Part B or a stay of 3 or "
                "more days in a row with fewer than 3 as an inpatient followed by "
                "a skilled nursing facility within 30 days), Medicare.gov describes "
                "a different, retrospective appeal. Its filing period ended on 2 "
                "January 2026, and later requests are denied unless there is good "
                "cause for filing late; its page says any new request must be "
                "filed immediately and must explain the good cause. This too is "
                "on Medicare.gov&rsquo;s Original Medicare appeals pages, which do "
                "not say whether it is open to someone who was in a Medicare "
                "Advantage or other Medicare health plan; if your parent was, ask "
                "the plan.</p>",
                "<p>See "
                '<a href="/guides/does-medicare-pay-for-senior-care/">Does '
                "Medicare pay for assisted living or nursing home care?</a> for "
                "what Medicare covers after a hospital stay, and what it never "
                "covers.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>A fast appeal can buy time; it does not answer where your "
                "parent will live and get care afterwards. Medicare's discharge "
                "checklist suggests asking &ldquo;where you&rsquo;ll get care "
                "after you&rsquo;re discharged&rdquo; and whether you have options "
                "&ldquo;(like home health care)&rdquo; &mdash; see "
                '<a href="/guides/medicare-home-health-care/">Medicare home health '
                "care</a> for that route, and "
                '<a href="/guides/levels-of-senior-care-explained/">the levels of '
                "senior care</a> for the others. For free, unbiased help with "
                "Medicare questions, see "
                '<a href="/guides/illinois-senior-health-insurance-program/">'
                "Illinois&rsquo;s Senior Health Insurance Program</a>.</p>",
                "<p>If you are deciding what comes after the discharge, the "
                '<a href="/">free six-question assessment</a> on this site '
                "looks at that question directly. It asks for no name, no email "
                "and no phone number, and your answers never leave your "
                "device.</p>",
            ]),
        ],
    },
    {
        "slug": "va-home-based-primary-care-and-aide",
        "bridge": ("Knowing which VA programme sends help to the house is a "
               "different question from knowing whether a house, even with "
               "help, is still the safest place for your veteran parent."),
        "reviewed": "2026-12-01",
        "listed": "2026-11-23",
        "title": "VA Home-Based Primary Care and Home Health Aide Care, Explained",
        "h1": "Can the VA send a doctor or a home health aide to your veteran&rsquo;s house?",
        "desc": ("VA.gov names two separate home programmes for an eligible "
                 "veteran: a medical team that visits for ongoing care, and "
                 "a trained aide for daily activities."),
        "intent": "benefits question",
        "answer": ("<strong>Yes &mdash; VA runs two separate home programmes, "
                   "and they are not the same thing.</strong> <strong>Home "
                   "Based Primary Care</strong> sends a VA team of health care professionals to the veteran's own home, including primary care visits by a physician, nurse practitioner or physician assistant. "
                   "<strong>Homemaker and Home Health Aide Care</strong> "
                   "sends a trained aide, supervised by a registered nurse, "
                   "to help with daily activities such as bathing, dressing "
                   "and grocery shopping. For both, the veteran must be enrolled in VA health care, meet the clinical need or criteria for the service, and the service must be available. The aide programme adds one more condition: the veteran must also be eligible for community care."),
        "sources": srcs("va_hbpc", "va_hhha", "va_ltc_overview", "va_phcbs_notice", "va_vdc", "va_caregiver_compare"),
        "body": [
            ("Two different kinds of help, not one", [
                "<p>VA.gov's own overview of its long-term care services "
                "lists five things under &ldquo;Services at Home and in the "
                "Community&rdquo;, available to &ldquo;all enrolled "
                "Veterans&rdquo; who have a clinical need and local "
                "availability: Geriatric Evaluation, Adult Day Health Care, "
                "Homemaker and Home Health Aide Care, Respite Care, and "
                "Skilled Home Health Care. That overview page names Homemaker and Home Health Aide Care without describing it, and does not list Home Based Primary Care at all. This guide read VA's own dedicated pages for each "
                "one instead of guessing.</p>",
                "<p>The two are easy to confuse because both send someone to "
                "the house, but they are different services with different "
                "staff. One is <strong>medical care from a VA clinical "
                "team</strong>. The other is <strong>personal-care help from "
                "a trained aide</strong>. A veteran parent could plausibly "
                "need either, both, or neither &mdash; this guide covers "
                "each on its own terms below.</p>",
            ]),
            ("Home Based Primary Care, in VA.gov's own words", [
                "<p>VA.gov describes Home Based Primary Care (HBPC) as "
                "&ldquo;health care services provided to Veterans in their "
                "home&rdquo;, aimed at veterans who need team-based in-home support for &ldquo;ongoing diseases and illnesses that affect their health and daily activities&rdquo;. The "
                "page is explicit that a veteran does not have to be "
                "homebound to qualify &mdash; it also names veterans who are "
                "isolated, or whose caregiver is under strain, as people the "
                "programme is meant to serve.</p>",
                "<p>A team reviews the veteran's needs and provides care for "
                "the veteran and the caregiver together. The page lists "
                "in-home primary care visits from a physician, nurse "
                "practitioner or physician assistant, plus care management, "
                "social work, rehabilitation, psychology, nutrition and "
                "pharmacy support.</p>",
                "<p>On cost, the page says a basic copay may apply each time a VA staff team member comes to the home for a medical visit, &ldquo;the same as if you went to a VA clinic&rdquo;, "
                "based on the veteran's service-connected disability status "
                "and financial information &mdash; it gives no dollar "
                "figure. It points families toward a VA social worker or "
                "case manager and the Application for Extended Care "
                "Benefits, VA Form 10-10EC, to learn the amount of the copay, rather than describing a separate HBPC application of its own.</p>",
            ]),
            ("Homemaker and Home Health Aide Care, in VA.gov's own words", [
                "<p>VA.gov's page states the eligibility rule in one line: "
                "&ldquo;All enrolled Veterans are eligible for Homemaker "
                "Home Health Aide Care&rdquo; if they are also eligible for "
                "community care, meet the clinical criteria, and the "
                "service is available where they live. It serves veterans "
                "&ldquo;of any age&rdquo;, including those who are isolated "
                "or whose caregiver is under strain &mdash; the same framing "
                "HBPC uses.</p>",
                "<p>The aide is not a nurse. VA.gov is specific that a "
                "registered nurse supervises the aide, who comes to help the veteran &ldquo;take care of themselves and their daily activities&rdquo;: eating, "
                "dressing, grooming, bathing, toileting, moving between "
                "places, and grocery shopping. &ldquo;Services are based on "
                "your assessed needs&rdquo;, the page says, and a visit "
                "schedule can run from several times a week to "
                "occasionally, continuing &ldquo;for as long as you need extra help with your daily activities&rdquo;.</p>",
                "<p>A copay &ldquo;may be charged based on your VA "
                "service-connected disability status&rdquo;, again with no "
                "dollar figure published. The page does not compare this "
                "programme with hiring a caregiver privately; it only says "
                "the aide works for an organisation that holds a contract "
                "with VA, which is the one fact this guide found distinguishing "
                "it from a family hiring someone itself.</p>",
            ]),
            ("Similar gates, with one real difference", [
                "<p>Both pages require enrollment in VA health care, a clinical need for the specific service, and local availability; the aide page adds a fourth condition. Neither page "
                "promises the service exists at every VA medical centre "
                "&mdash; both say availability depends on where the veteran "
                "lives, and point to a VA social worker or physician to "
                "confirm it locally rather than assuming a name found on a "
                "website applies everywhere.</p>",
                "<p>One wording difference is worth noticing rather than "
                "flattening: the Homemaker and Home Health Aide page adds "
                "that the veteran must be &ldquo;eligible for community "
                "care&rdquo;, a phrase the Home Based Primary Care page does "
                "not use. VA&rsquo;s own policy notice on purchased home and community-based services (VHA Notice 2024-01), linked from the aide page, explains it: homemaker and home health aide care is one of the purchased home and community-based services (PHCBS) it covers, and &ldquo;To receive PHCBS care, Veterans must satisfy one of the eligibility criteria for the Veterans Community Care Program established by the VA MISSION Act of 2018&rdquo;. Home Based Primary Care visits are made by VA&rsquo;s own staff team. Ask the VA social worker handling the case whether the veteran meets the community care criteria.</p>",
            ]),
            ("Not Veteran Directed Care, and not the caregiver stipend", [
                "<p>Two other VA programmes, covered separately on this site, also involve help at home, and "
                "it is worth being precise about how all four differ. "
                '<a href="/guides/va-veteran-directed-care-program/">Veteran '
                "Directed Care</a> hands the veteran a budget and lets them "
                "hire their own worker, including a family member. Home "
                "Based Primary Care and Homemaker and Home Health Aide Care, "
                "by contrast, are both VA-arranged: a VA team or a "
                "VA-contracted aide comes to the veteran, rather than the "
                "veteran directing their own hire.</p>",
                "<p>Separately again, "
                '<a href="/guides/va-caregiver-support-program/">the VA '
                "caregiver programmes</a> support the family member doing the caring, and one of them, the Program of Comprehensive Assistance for Family Caregivers, pays an eligible primary family caregiver a monthly stipend. For an eligible primary family caregiver, VA.gov also lists &ldquo;At least 30 days of respite care per year&rdquo;, which it describes as &ldquo;a period of rest or a break from caregiving&rdquo;; ask the VA caregiver support team how that respite would be arranged. Both VA pages say their service &ldquo;can be used in combination with other Home and Community Based Services&rdquo;. Ask the VA social worker which combination fits the veteran's assessed needs.</p>",
            ]),
            ("What this guide could not verify", [
                "<p>Neither VA.gov page this guide read gives a dollar "
                "copay figure, a typical visit frequency, or a maximum "
                "number of aide hours. Both describe "
                "the amount and shape of help as set by an individual "
                "clinical assessment, not a published rate. This guide will "
                "not invent a number neither page states &mdash; ask the VA "
                "social worker handling the case what the assessed plan "
                "would actually look like.</p>",
            ]),
            ("How to start", [
                "<p>Both pages point to the same first step: talk to a VA "
                "social worker or case manager. For Home Based Primary Care, the page says to contact a VA social worker or case manager to complete the Application for Extended Care Benefits, VA Form 10-10EC, to learn the amount of the copay, and that a VA physician or social worker can say whether the programme is available locally. For Homemaker and "
                "Home Health Aide Care, VA.gov simply says: &ldquo;Talk "
                "with a VA social worker to find out what specific help you "
                "may be able to receive&rdquo;, and mentions a Veteran "
                "Decision Aid and a Caregiver Self-Assessment as tools that "
                "can help weigh the options first.</p>",
                "<p>A veteran who is not yet enrolled in VA health care has "
                "to clear that step before either programme applies. "
                '<a href="/guides/va-veteran-directed-care-program/">This '
                "site's guide to Veteran Directed Care</a> sets out the ways "
                "to apply for VA health care itself, since the enrollment "
                "step is identical across all of VA's home programmes.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>If the open question is money rather than who shows up "
                "at the house, see "
                '<a href="/guides/va-aid-and-attendance-benefit/">Does the '
                "VA pay for senior care? Aid and Attendance, explained</a>, "
                "a cash pension benefit that is separate from everything on "
                "this page. If a facility, rather than help at home, has "
                "become the real question, see "
                '<a href="/guides/va-nursing-home-and-respite-care/">Can the '
                "VA provide nursing home care, or give a family caregiver a "
                "break?</a></p>",
                "<p>If the real question is whether home, even with "
                "clinical or aide support, is still the right setting for "
                'your veteran parent, the <a href="/">free six-question '
                "assessment</a> on this site walks through that separately. "
                "It asks for no name, no email and no phone number, and "
                "your answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "long-term-care-insurance-assisted-living-illinois",
        "bridge": ("Whether a policy will pay is a separate question from which "
                   "level of care your parent actually needs now."),
        "reviewed": "2026-11-25",
        "title": "Long-Term Care Insurance and Assisted Living in Illinois",
        "h1": "My parent has long-term care insurance. Will it pay for assisted living?",
        "desc": ("Benefit triggers, the elimination period, facility rules and "
                 "what to do if a claim stalls, read off the Illinois Department "
                 "of Insurance."),
        "intent": "paying / insurance",
        "answer": ("<strong>It can, if the policy covers assisted living, your "
                   "parent meets its benefit triggers and the elimination period "
                   "has run.</strong> The Illinois Department of Insurance lists "
                   "&ldquo;care in an assisted living facility&rdquo; among "
                   "long-term care services, and states that &ldquo;Long-term care "
                   "insurance will pay for some or all of your long-term care.&rdquo; "
                   "Whether it pays for your parent depends on the words of "
                   "their own policy, so the first step is to find it and read "
                   "three parts: who qualifies, where care is covered and when "
                   "payments start."),
        "sources": srcs("idoi_ltc", "ship_ltc_shoppers_guide", "idoi_complaints", "ship_ltc", "hfs_slp"),
        "body": [
            ("Start with the policy, not the sales brochure", [
                "<p>The Department of Insurance tells policyholders to read the "
                "policy and make certain they understand it, and adds: &ldquo;If "
                "you have questions about your insurance policy, contact your "
                "insurance agent for clarification. If you still have questions, "
                "turn to your state insurance department or insurance counseling "
                "program.&rdquo; It also states that &ldquo;Medicare, Medicare "
                "supplement insurance and health insurance you may have at work "
                "usually will not pay for long-term care,&rdquo; so a long-term "
                "care policy is a separate document from your parent&rsquo;s "
                "Medicare card or supplement.</p>",
                "<p>The rest of this guide draws on the National Association of "
                "Insurance Commissioners&rsquo; <em>Shopper&rsquo;s Guide to "
                "Long-Term Care Insurance</em> (revised 2019), which the Illinois "
                "Department on Aging posts on its SHIP pages. It describes how "
                "policies are commonly written, not what your parent&rsquo;s "
                "policy says. Where the two differ, the policy decides.</p>",
            ]),
            ("Does the policy cover assisted living at all?", [
                "<p>Policies differ on where care is covered. The Shopper&rsquo;s "
                "Guide warns: &ldquo;If you&rsquo;re not in the right type of "
                "facility (described in your policy), the insurance company can "
                "refuse to pay for your care.&rdquo; Some policies pay in any "
                "state-licensed facility, some only in certain ones, and some list "
                "facilities they exclude. It adds that &ldquo;many states, "
                "companies and policies define assisted living facilities "
                "differently,&rdquo; and that if a policy lists kinds of facilities "
                "you should check whether it requires the facility to have a "
                "license or certification from a government agency.</p>",
                "<p>Before a move, ask the insurer in writing whether the "
                "community you are considering meets the policy&rsquo;s "
                "definition, and ask the community for its Illinois licence "
                "details to send with the question. The guide advises checking "
                "with the insurance company before making plans for care.</p>",
            ]),
            ("Does your parent meet the benefit triggers?", [
                "<p>&ldquo;Benefit triggers&rdquo; are how the insurer decides "
                "your parent is eligible. The guide says to look for the section "
                "the policy calls &ldquo;Eligibility for the Payment of "
                "Benefits&rdquo; or &ldquo;Eligibility for Benefits.&rdquo; It "
                "describes three kinds:</p>",
                "<ul class=\"res__list\">"
                "<li><strong>Help with daily activities.</strong> The most common "
                "test, the guide says, is that &ldquo;you are expected to be unable "
                "to do two ADLs without human assistance for 90 days. Most "
                "policies use six ADLs: bathing; continence; dressing; eating; "
                "toileting; and transferring.&rdquo; Some policies require "
                "hands-on help with the activity; others count stand-by help from "
                "someone nearby. Which one your parent&rsquo;s policy uses "
                "matters when you describe their needs.</li>"
                "<li><strong>Cognitive impairment.</strong> &ldquo;Coverage of "
                "cognitive impairment is especially important if you develop "
                "Alzheimer&rsquo;s disease or other dementia.&rdquo;</li>"
                "<li><strong>A doctor&rsquo;s certification.</strong> Some "
                "policies require a doctor to order or certify that care is "
                "medically necessary; the guide notes that tax-qualified policies "
                "cannot use this trigger.</li></ul>",
                "<p>Keep copies of the doctor&rsquo;s notes, any assessment a "
                "community has done and a plain record of the help your parent "
                "needs each day: they are the evidence you can offer against "
                "whichever test the policy uses.</p>",
            ]),
            ("When payments start: the elimination period", [
                "<p>Many policies do not pay from the first day. The Shopper&rsquo;s "
                "Guide states that the elimination period &ldquo;can be 20, 30, 60, "
                "90 or 100 days before benefits begin,&rdquo; and that &ldquo;you "
                "must pay for your own care during the elimination period before "
                "benefits can begin. Companies don&rsquo;t pay for care provided by "
                "family members during or after the elimination period.&rdquo;</p>",
                "<p>How the days are counted matters. Under a calendar-day method, "
                "every day your parent meets the triggers counts, though the guide "
                "notes that &ldquo;many coverages will not start counting those "
                "days until you incur costs.&rdquo; Under the other method, "
                "&ldquo;only the days that you pay for professional care services "
                "covered by the policy count toward the elimination period.&rdquo; "
                "Ask the insurer which method applies, whether days already spent "
                "with paid help at home count, and, in the guide&rsquo;s words, "
                "&ldquo;if the insurance company requires another elimination "
                "period for a second stay.&rdquo;</p>",
                "<p>Budget for the elimination period as a private-pay stretch. "
                "<a href=\"/guides/assisted-living-cost-illinois/\">The assisted "
                "living cost guide</a> gives the published monthly figures for "
                "Illinois.</p>",
            ]),
            ("Two policy features to check on day one", [
                "<ul class=\"res__list\">"
                "<li><strong>Waiver of premium.</strong> &ldquo;Premium waiver "
                "lets you stop paying the premium once you&rsquo;re eligible and "
                "the insurance company starts to pay benefits.&rdquo; The guide "
                "adds: &ldquo;Some companies waive the premium as soon as they make "
                "the first benefit payment. Others wait until you&rsquo;ve received "
                "benefits for 60 to 90 days.&rdquo; Keep paying until the insurer "
                "confirms in writing that the premium is waived.</li>"
                "<li><strong>Third-party notice.</strong> A policyholder can name "
                "someone the insurer must contact before coverage ends for unpaid "
                "premiums. The guide explains why: &ldquo;Without this notice, "
                "people with cognitive impairments who forget to pay the premium "
                "might lose their coverage when they need it the most.&rdquo; If "
                "your parent has not named you, ask the insurer how to add a "
                "contact.</li></ul>",
            ]),
            ("If the claim stalls or is refused", [
                "<p>The Department of Insurance&rsquo;s complaint page sets out "
                "the order. First: &ldquo;Contact the insurance company or agent "
                "and bring the problem to their attention. Document your phone "
                "calls by noting the name of the person you speak to, the date of "
                "the call and a brief summary of the conversation. Keep copies of "
                "all written communications.&rdquo;</p>",
                "<p>If that does not resolve it, the Department handles complaints "
                "that &ldquo;may include coverage issues, claim disputes, premiums, "
                "policy cancellations, refunds, and sales "
                "misrepresentations.&rdquo; Its Consumer Assistance line is "
                "<strong>(866) 445-5364</strong>, but complaints must be made in "
                "writing: online through the "
                "<a href=\"https://idoihelpcenter.illinois.gov/s/\">IDOI Help "
                "Center</a>, by email to DOI.complaints@illinois.gov, or by post. "
                "The page states that &ldquo;Illinois law allows 21 days for an "
                "insurer or agent to respond to a complaint.&rdquo;</p>",
                "<p>Know its limits before you write. Among the things the page "
                "says the Department cannot do are &ldquo;Make medical "
                "judgments&rdquo; and &ldquo;Act as your lawyer or give you legal "
                "advice.&rdquo; A dispute about whether the insurer followed the "
                "policy is its business; a dispute about how impaired your parent "
                "is may need the doctor&rsquo;s evidence, or a lawyer.</p>",
            ]),
            ("Where the policy fits in the bigger picture", [
                "<p>A policy pays only up to the limits written in it, so it may "
                "not settle the whole question of paying for care. If savings "
                "may run out later, Medicaid does not simply pick up an assisted "
                "living bill. One Illinois Medicaid route into this kind of "
                "residence is the Supportive Living Program, which HFS describes "
                "as &ldquo;an alternative to nursing home care for low-income older "
                "persons and persons with physical disabilities under "
                "Medicaid&rdquo;; there, HFS says, &ldquo;The resident is "
                "responsible for paying the cost of room and board at the "
                "facility.&rdquo; "
                "<a href=\"/guides/illinois-supportive-living-program/\">The "
                "Supportive Living Program guide</a> explains it, and "
                "<a href=\"/guides/illinois-medicaid-long-term-care/\">the Illinois "
                "Medicaid long-term care guide</a> covers nursing home care and "
                "care at home. The Illinois Department on Aging&rsquo;s SHIP page on "
                "long-term care insurance lists its Senior HelpLine, "
                "<strong>1-800-252-8966</strong>.</p>",
                "<p>If you are still working out whether assisted living is the "
                "right level of care, the <a href=\"/\">free six-question "
                "assessment</a> on the home page is a private place to start.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-memory-care-assisted-living",
        "bridge": ("Knowing what Illinois requires of a memory care setting is a "
                   "different question from knowing whether your parent needs one yet."),
        "reviewed": "2026-12-03",
        "listed": "2026-11-26",
        "title": "Memory Care in Illinois Assisted Living: What the State Requires",
        "h1": "What does Illinois require of memory care in an assisted living community?",
        "desc": ("Who licenses memory care in Illinois assisted living, the dementia "
                 "training staff must take, the program disclosure, and what to ask "
                 "on a tour."),
        "intent": "choosing a community",
        "answer": ("<strong>Memory care in an Illinois assisted living community is "
                   "licensed and surveyed by the state, not by Medicare.</strong> The "
                   "Illinois Department of Public Health (IDPH) calls assisted living "
                   "&ldquo;a state licensure program with no federal oversight&rdquo;. "
                   "Its 2026&ndash;2029 Alzheimer&rsquo;s plan says staff serving people "
                   "with dementia in an assisted living facility providing "
                   "Alzheimer&rsquo;s or dementia services must take "
                   "&ldquo;six hours of initial dementia training and three hours of "
                   "annual dementia training thereafter&rdquo;, and that settings "
                   "offering specialised dementia care must disclose information "
                   "about their program to the agency that licenses them. Those are "
                   "the facts you can check before a tour."),
        "sources": srcs("idph_alz_plan", "idph_al_div", "evanston_dementia"),
        "body": [
            ("Who licenses memory care in Illinois assisted living", [
                "<p>IDPH&rsquo;s Division of Assisted Living is "
                "&ldquo;responsible for all state licensure and survey processes for "
                "Assisted Living and Shared Housing establishments.&rdquo; Every "
                "establishment must send IDPH an annual renewal application with its "
                "licence fee.</p>",
                "<p>IDPH&rsquo;s Alzheimer&rsquo;s plan describes the same division as "
                "conducting annual and complaint surveys, incident report "
                "investigations and follow-up surveys, and adds why there is no "
                "federal oversight: &ldquo;This is a state licensure program with no federal "
                "oversight, as the residents in both assisted living and memory care "
                "areas are private pay through an establishment contract.&rdquo;</p>",
                "<p>The plan is also plain about the rules themselves: &ldquo;There are "
                "basic dementia provisions in the regulations for ALFs&rdquo;. The "
                "more detailed Special Care Unit regulations it names apply to "
                "skilled nursing and intermediate care facilities, not to assisted "
                "living. This guide does not summarise the assisted living dementia "
                "provisions themselves, because their text is published outside the "
                "state agency pages this library cites; IDPH&rsquo;s Assisted Living "
                "page links to it under Laws &amp; Rules.</p>",
            ]),
            ("The training staff must have", [
                "<p>According to IDPH&rsquo;s plan, staff serving people with "
                "Alzheimer&rsquo;s disease or a related dementia in a skilled nursing "
                "facility, assisted living facility, home health provider or hospice "
                "program that provides Alzheimer&rsquo;s or dementia services are required "
                "to take &ldquo;six hours of initial dementia training and three hours "
                "of annual dementia training thereafter.&rdquo;</p>",
                "<p>The person in charge of the dementia program has a higher bar: "
                "&ldquo;Alzheimer&rsquo;s services supervisors in skilled nursing "
                "facilities and assisted living facilities are required to take 12 "
                "hours of annual dementia training&rdquo;. The plan adds that the "
                "training topics are prescribed in statute and associated rules.</p>",
            ]),
            ("The program disclosure", [
                "<p>IDPH&rsquo;s plan states that Illinois has an Alzheimer&rsquo;s "
                "Disease and Related Dementias Special Care Disclosure Act that "
                "&ldquo;requires licensed residential care settings that provide "
                "specialized care to individuals with dementia to disclose information "
                "about their program to the state agency responsible for licensing of "
                "that setting&rdquo;. A licensed community that provides specialised "
                "dementia care is, in other words, required to have disclosed "
                "information about its program to the state.</p>",
            ]),
            ("Check the licence and the record before you visit", [
                "<p>IDPH&rsquo;s Assisted Living page links to its list of licensed "
                "Assisted Living and Shared Housing establishments "
                "(<a href=\"https://llcs.dph.illinois.gov/s/?language=en_US\">IDPH "
                "licensing search</a>). For how to read what the state has found at a "
                "community, see "
                '<a href="/guides/check-illinois-inspection-records/">How to check an '
                "Illinois care community&rsquo;s inspection record</a>, and if "
                "something goes wrong after a move, "
                '<a href="/guides/illinois-care-facility-complaint/">How to report a '
                "problem at an Illinois care facility</a>.</p>",
            ]),
            ("Questions to ask on a memory care tour", [
                "<p>Each of these follows from a rule above, so a community should be "
                "able to answer it plainly:</p>",
                "<ul class=\"res__list\">"
                "<li>Is this memory care area part of a licence from IDPH&rsquo;s "
                "Division of Assisted Living, and under what name is it listed?</li>"
                "<li>May we see the description of your dementia program that you "
                "disclosed to the state?</li>"
                "<li>How many hours of dementia training have the staff who would care "
                "for my parent completed, and when was their last annual "
                "training?</li>"
                "<li>Who is your Alzheimer&rsquo;s services supervisor, and how is "
                "their annual training kept up to date?</li>"
                "<li>What does the establishment contract say my parent will pay, and "
                "what changes the price?</li>"
                "</ul>",
            ]),
            ("If private pay is not possible, and when to plan", [
                "<p>Because assisted living memory care is private pay through an "
                "establishment contract, one option for a family that cannot pay "
                "privately is Illinois&rsquo; Supportive Living Program, which IDPH&rsquo;s "
                "plan describes as an alternative to nursing home care for low-income "
                "older people, paid through a Medicaid waiver obtained by the "
                "Department of Healthcare and Family Services, with the resident still "
                "paying room and board. IDPH&rsquo;s plan "
                "says &ldquo;There are currently 20 SLP dementia care settings with "
                "approximately 520 apartments.&rdquo; See "
                '<a href="/guides/illinois-supportive-living-program/">Illinois '
                "Supportive Living Program, explained</a> for how it works.</p>",
                "<p>The same plan is candid that supply is short: &ldquo;the "
                "availability of even costly assisted living facilities (ALFs) with "
                "dementia care does not meet the demand.&rdquo; If memory care is "
                "likely, it is worth visiting communities early.</p>",
            ]),
            ("Support for you while you decide, in Evanston", [
                "<p>Choosing memory care is easier with people who have been "
                "through it. The City of Evanston&rsquo;s Dementia Friendly Evanston "
                "Resources page lists a weekly virtual memory caf&eacute; on Thursday "
                "afternoons that needs no registration, a monthly in-person memory "
                "caf&eacute; on the third Saturday at the Robert Crown Community "
                "Center (register by calling 847-448-8630), adult day programmes, "
                "and caregiver and family "
                "support groups, which it says are held virtually for now. If you "
                "need a break while you look, "
                '<a href="/guides/evanston-respite-care/">respite care in Evanston</a> '
                "explains where to start, including adult day services.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>For how memory care differs from assisted living and skilled "
                "nursing, see "
                '<a href="/guides/levels-of-senior-care-explained/">Assisted living, '
                "memory care, skilled nursing and rehabilitation &mdash; what is the "
                "difference?</a>. If you are still working out which level of care "
                'your parent actually needs, the free <a href="/">six-question '
                "assessment</a> on this site walks through that question and shows "
                "its reasoning. It asks for no name, no email and no phone number, "
                "and your answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "hospital-discharge-not-safe-to-go-home",
        "bridge": ("Getting through the discharge itself is a different question "
                   "from knowing which level of care your parent needs once "
                   "they leave the hospital."),
        "reviewed": "2026-11-26",
        "title": "Hospital Discharge When Your Parent Can't Safely Go Home",
        "h1": "The hospital says my parent is ready to leave, but they can't safely go home. What now?",
        "desc": ("What Medicare's own discharge materials tell a family to do when "
                 "home is not safe: the planning team, rehab or a nursing home, "
                 "and a fast appeal."),
        "intent": "decision at hospital discharge",
        "answer": ("<strong>Say so to the hospital staff before the discharge "
                   "date, not on the day.</strong> Medicare&rsquo;s discharge "
                   "planning checklist says the doctor and staff &ldquo;will work "
                   "with you to plan for your discharge&rdquo; and that a family "
                   "caregiver is one of the &ldquo;important members of the "
                   "planning team.&rdquo; It tells a caregiver to make sure they can "
                   "give the help needed and to talk to the staff about getting "
                   "help before discharge. If the next step is a nursing home, "
                   "Medicare&rsquo;s nursing home guide says the hospital&rsquo;s "
                   "staff should be able to help find one and help with the "
                   "transfer. If your parent has Medicare and you think the "
                   "discharge is too soon, Medicare.gov describes a fast appeal "
                   "that must be requested no later than the scheduled discharge "
                   "day."),
        "sources": srcs("medicare_discharge_checklist", "medicare_nh_choosing",
                        "msnf", "medicare_fast_appeals"),
        "body": [
            ("You are part of the discharge planning team", [
                "<p>Medicare&rsquo;s publication <em>Your discharge planning "
                "checklist</em> is written for patients and their caregivers "
                "preparing to leave a hospital, nursing home or other care "
                "setting. It says: &ldquo;You and your caregiver (a family member "
                "or friend who may be helping you) are important members of the "
                "planning team.&rdquo; Its first instruction is to use the "
                "checklist &ldquo;throughout your stay&rdquo;, and it names the "
                "people to talk to: the doctor and staff &ldquo;like a discharge "
                "planner, social worker, ombudsman, or nurse&rdquo;.</p>",
                "<p>The checklist also says: &ldquo;Ask where you&rsquo;ll get "
                "care after you&rsquo;re discharged. Do you have options (like "
                "home health care)? Tell the staff what you prefer.&rdquo; If "
                "home is not a safe option, that is the moment to say so, while "
                "there is still time to arrange something else.</p>",
            ]),
            ("Tell the staff plainly what help is, and is not, there at home", [
                "<p>The checklist asks the patient to circle the activities they "
                "need help with and to &ldquo;discuss your concerns with the "
                "staff&rdquo;: bathing, dressing, using the bathroom and climbing "
                "stairs; cooking, food shopping, house cleaning and paying bills; "
                "driving to doctors&rsquo; appointments and picking up "
                "prescriptions.</p>",
                "<p>It has a separate section for the family caregiver. It says: "
                "&ldquo;Make sure you can give the person you&rsquo;re caring for "
                "the help they need.&rdquo; It asks what tasks the caregiver "
                "needs help with and whether they need education or training, "
                "and it says to &ldquo;Talk to the staff about getting the help "
                "you need before discharge.&rdquo; If you cannot provide the care "
                "your parent will need at home, this checklist is the "
                "hospital&rsquo;s own Medicare material telling you to raise it "
                "with the staff before the discharge happens.</p>",
                "<p>For questions about money, the checklist says to talk to a "
                "social worker or your health plan &ldquo;if you have questions "
                "about what your insurance will cover and how much you&rsquo;ll "
                "have to pay.&rdquo;</p>",
            ]),
            ("If the next step is a nursing home or rehab", [
                "<p>Medicare&rsquo;s <em>Your Guide to Choosing a Nursing Home or "
                "Other Long-Term Services &amp; Supports</em> (revised October "
                "2019) says: &ldquo;If you&rsquo;re in the hospital, ask your "
                "social worker about discharge planning as early in your hospital "
                "stay as possible. The hospital&rsquo;s staff should be able to "
                "help you find a nursing home that meets your needs and help with "
                "your transfer when you&rsquo;re ready to be discharged.&rdquo;</p>",
                "<p>The same guide covers the case where the only nursing home "
                "with a bed is one you do not want. The hospital discharge planner "
                "or doctor &ldquo;may be able to help you find a more suitable "
                "nursing home or arrange for other care, like short-term home "
                "health care, until a bed is available at another nursing home "
                "you choose.&rdquo; It adds a warning: &ldquo;But you may be "
                "responsible for paying the bill for any additional days you stay "
                "in the hospital.&rdquo;</p>",
                "<p>To compare the quality of nursing homes, home health agencies "
                "and inpatient rehabilitation facilities near you, the checklist "
                "points to Medicare&rsquo;s Care Compare tool at "
                "Medicare.gov/care-compare, or 1-800-MEDICARE "
                "(1-800-633-4227; TTY 1-877-486-2048).</p>",
            ]),
            ("Whether Original Medicare will pay for a rehab stay in a nursing home", [
                "<p>Medicare.gov&rsquo;s skilled nursing facility page says "
                "Medicare will only cover care in a skilled nursing facility "
                "(SNF) if your parent first has a qualifying inpatient hospital "
                "stay: a medically necessary &ldquo;inpatient hospital stay of at "
                "least 3 days in a row (starting the day you were admitted as an "
                "inpatient, but not including the day you leave the "
                "hospital).&rdquo; Time under observation or in the emergency "
                "room before admission does not count, &ldquo;even if "
                "you&rsquo;re there overnight.&rdquo; The page also requires that "
                "a doctor or other health care provider has decided your parent "
                "needs daily skilled care, given in a Medicare-certified SNF, "
                "entered within a short time (generally 30 days) of leaving the "
                "hospital. If the hospital has its own SNF, the page says: &ldquo;If "
                "the hospital you&rsquo;re in has its own SNF, and a bed is "
                "available, you may choose to stay there.&rdquo;</p>",
                "<p>What Original Medicare&rsquo;s Part A charges for SNF care in "
                "each benefit period in 2026, on the same page: days 1 to 20, &ldquo;You pay $0 each day "
                "after you pay the $1,736&rdquo; deductible (none if it was already "
                "paid for a hospital stay in the same benefit period); days 21 to "
                "100, &ldquo;You pay $217 each day ($222 in 2027).&rdquo; From day "
                "101, &ldquo;You pay all costs.&rdquo; The page adds: &ldquo;Part A "
                "limits SNF coverage to 100 days in each benefit period.&rdquo; "
                "So a parent who already used SNF days in the same benefit period "
                "does not start again at day 1. In a Medicare Advantage "
                "plan, the page says, &ldquo;you may be charged copayments during "
                "the first 20 days.&rdquo;</p>",
                "<p>The page names exceptions to the 3-day rule: a doctor in an "
                "Accountable Care Organization approved for a &ldquo;Skilled "
                "Nursing Facility 3-Day Rule Waiver&rdquo;, and Medicare Advantage "
                "plans, which &ldquo;may also waive the 3-day minimum inpatient "
                "hospital stay.&rdquo; Its advice is: &ldquo;Always ask your doctor "
                "or hospital staff if Medicare will cover your SNF stay.&rdquo; "
                "Without a qualifying stay, it says to ask about care in other "
                "settings, like home health care, or whether other programs, like "
                "Medicaid or Veterans&rsquo; benefits, can cover SNF care. For "
                "what Medicare pays and never pays in a nursing home or assisted "
                "living, see "
                '<a href="/guides/does-medicare-pay-for-senior-care/">Does '
                "Medicare pay for assisted living or nursing home care?</a>; for "
                "care at home, see "
                '<a href="/guides/medicare-home-health-care/">Medicare home health '
                "care</a>. Before a move into an Illinois nursing home, the state "
                "has its own screening step, explained in "
                '<a href="/guides/illinois-nursing-home-preadmission-screening/">'
                "Illinois nursing home pre-admission screening</a>.</p>",
            ]),
            ("If you think the discharge is too soon", [
                "<p>Medicare.gov&rsquo;s fast appeals page says that in a "
                "hospital, within 2 days of admission and before discharge, your "
                "parent should get a notice called the Important Message from "
                "Medicare, and &ldquo;If you don&rsquo;t get this notice, ask for "
                "it.&rdquo; To appeal, follow its directions &ldquo;no later than "
                "the day you&rsquo;re scheduled to be discharged from the "
                "hospital.&rdquo; The appeal goes to an independent reviewer, the "
                "Beneficiary and Family Centered Care Quality Improvement "
                "Organization (BFCC-QIO); the checklist says 1-800-MEDICARE can "
                "give you its phone number.</p>",
                "<p>In a hospital, the page says that if your parent asks in time "
                "&ldquo;you can stay in the hospital while you wait to get the "
                "BFCC-QIO&rsquo;s decision. You won&rsquo;t have to pay for your "
                "stay (except for applicable coinsurance or deductibles).&rdquo; "
                "The page does not limit this to Original Medicare: it says that "
                "in a hospital, &ldquo;If you have a Medicare health plan, the "
                "BFCC-QIO will notify your plan and the hospital.&rdquo; If the "
                "reviewer decides the stay should end and you met the deadline, "
                "your parent won&rsquo;t pay hospital charges, other than "
                "coinsurance or deductibles, &ldquo;incurred through noon of the "
                "day after the BFCC-QIO gives you its decision.&rdquo; Miss the "
                "deadline and &ldquo;you can still ask the BFCC-QIO to review your "
                "case, but different rules and time frames apply&rdquo;, and your "
                "parent &ldquo;might be responsible for the cost of the hospital "
                "stay past the original day the hospital tries to discharge "
                "you.&rdquo;</p>",
                "<p>For a parent in a Medicare Advantage plan, the page says that "
                "if the BFCC-QIO decides the stay should continue, Medicare keeps "
                "covering it if the plan had previously authorised the inpatient "
                "admission, or if the admission was for emergency care or for "
                "other care needed right away; "
                "otherwise, it says, you may need to appeal the plan&rsquo;s "
                "denial of coverage. Right after the rule "
                "for a missed deadline, it adds: &ldquo;If you&rsquo;re in a "
                "Medicare Advantage Plan, you can ask your plan for an appeal, but "
                "different rules apply.&rdquo; For free help with an appeal, Medicare&rsquo;s checklist lists "
                "the State Health Insurance Assistance Programs, which "
                "&ldquo;help with claims, billing, and appeals&rdquo;; "
                "1-800-MEDICARE can give you the local number.</p>",
                "<p>An appeal decides whether Medicare keeps covering "
                "the hospital stay; it does not by itself arrange the care your "
                "parent needs afterwards, so keep the planning conversation going "
                "with the staff at the same time.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>A discharge that home cannot absorb is often the point where "
                "a family has to decide on a different level of care for good, "
                "not just for a few weeks. For the differences between those "
                "levels, see "
                '<a href="/guides/levels-of-senior-care-explained/">Assisted '
                "living, memory care, skilled nursing and rehabilitation &mdash; "
                "what is the difference?</a>. If you are still working out which "
                'level your parent needs, the free <a href="/">six-question '
                "assessment</a> on this site walks through that question. It asks "
                "for no name, no email and no phone number, and your answers never "
                "leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "noticed-changes-in-parent-holiday-visit",
        "bridge": ("Seeing that something has changed is a different question from "
                   "knowing what kind of help your parent now needs."),
        "reviewed": "2026-11-27",
        "title": "Noticed Changes in a Parent Over the Holidays? Next Steps",
        "h1": "You noticed changes in your parent during a holiday visit. What should you do next?",
        "desc": ("A first-week plan for Illinois families: what to write down, the "
                 "Medicare Wellness visit and its memory check, and who to call "
                 "first."),
        "intent": "first steps after noticing a decline",
        "answer": ("<strong>Write down what you saw, book an appointment with your "
                   "parent&rsquo;s doctor about it, and, if your parent lives in "
                   "Illinois, make one call to the Illinois Department on "
                   "Aging&rsquo;s Senior HelpLine.</strong> "
                   "Medicare Part B covers a yearly &ldquo;Wellness&rdquo; visit in "
                   "which the provider will &ldquo;Perform a cognitive assessment to "
                   "look for signs of dementia, including Alzheimer&rsquo;s "
                   "disease.&rdquo; The Illinois Department on Aging&rsquo;s Senior "
                   "HelpLine, 1-800-252-8966, says its staff can &ldquo;evaluate your "
                   "needs and answer your questions&rdquo; and connect you with local "
                   "care coordination services. If you fear that your parent, aged 60 or "
                   "older and living in their own home in Illinois, is being abused, "
                   "neglected or exploited or is neglecting themselves, the statewide "
                   "24-hour Adult Protective Services Hotline is 1-866-800-1409; for a "
                   "parent in a nursing home, the guide to reporting elder abuse covers "
                   "the other hotline."),
        "sources": srcs("medicare_awv", "medicare_cog", "idoa_helpline",
                        "idoa_aaa", "idoa_aaa_list", "idoa_ccp", "idoa_inhome", "idoa_aps_program"),
        "body": [
            ("Start with what you saw, in writing", [
                "<p>If you do not see your parent every week, a holiday visit can "
                "show changes all at once. Before you call anyone, write down what you "
                "noticed and when: the things your parent found hard, what was "
                "different from your last visit, and anything that worried you about "
                "safety. Keep it factual and short. It gives the doctor and anyone "
                "else you speak to something concrete to work from, and it lets "
                "brothers and sisters who were not there see the same picture.</p>",
                "<p>Medicare.gov lists the kinds of change a provider looks for in a "
                "memory check: &ldquo;Signs of cognitive impairment include trouble "
                "remembering, learning new things, concentrating, managing finances, "
                "and making decisions about your everyday life.&rdquo; Those are "
                "useful headings for your notes. A list is not a diagnosis, and only "
                "a clinician can say what is behind a change.</p>",
            ]),
            ("Book the doctor: the yearly Wellness visit and its memory check", [
                "<p>Medicare Part B covers a yearly &ldquo;Wellness&rdquo; visit "
                "once every 12 months. Medicare.gov says of it: &ldquo;It isn&rsquo;t "
                "a routine physical exam.&rdquo; During the visit, the provider will "
                "&ldquo;Perform a cognitive assessment to look for signs of dementia, "
                "including Alzheimer&rsquo;s disease.&rdquo; The page adds that if "
                "the provider thinks there may be cognitive impairment, &ldquo;Medicare "
                "covers a separate visit to do a more thorough review of your "
                "cognitive function and check for conditions like dementia, "
                "depression, anxiety, or delirium.&rdquo;</p>",
                "<p>On cost, the Wellness visit page says: &ldquo;You pay nothing if "
                "your provider accepts assignment.&rdquo; It also says your parent "
                "may have to pay coinsurance, and the Part B deductible may apply, "
                "if the provider performs additional tests or services during the "
                "same visit that this preventive benefit does not cover. For the "
                "separate cognitive assessment visit, Medicare.gov says: &ldquo;After "
                "you meet the Part B deductible, you pay 20% of the Medicare-approved "
                "amount.&rdquo; Both pages describe Medicare Part B; they do not say "
                "what a Medicare Advantage plan charges, so a parent in one of those "
                "plans should ask the plan.</p>",
                "<p>Medicare.gov also says that a first Wellness visit cannot take "
                "place within 12 months of Part B enrollment or the &ldquo;Welcome to "
                "Medicare&rdquo; preventive visit, and that &ldquo;If you have "
                "specific concerns about your health, you should schedule a separate "
                "appointment to discuss those&rdquo;. What you noticed is a specific "
                "concern, so ask for a separate appointment to discuss it rather than "
                "relying on the Wellness visit alone. For a parent with Medicare Part "
                "B, the cognitive assessment page says Part B covers a separate visit "
                "with a health care provider to fully review cognitive function and "
                "develop a care plan; after the Part B deductible, your parent pays "
                "20% of the Medicare-approved amount.</p>",
                "<p>Medicare.gov also says that if the provider performs tests or "
                "services Medicare doesn&rsquo;t cover during the Wellness visit, "
                "&ldquo;like a routine physical exam&rdquo;, your parent may have to "
                "pay the full amount. Some people living with dementia and their "
                "unpaid caregivers may be able to get extra support through a "
                "Medicare pilot program called the Guiding an Improved Dementia "
                "Experience (GUIDE) Model; Medicare.gov says to ask the provider "
                "whether they take part.</p>",
                "<p>You can go too. The cognitive assessment page says: &ldquo;When "
                "you have an assessment, you can bring someone with you (like a "
                "spouse, friend, or caregiver) to help listen to information and "
                "answer questions.&rdquo; Your written notes are most useful "
                "there.</p>",
            ]),
            ("Make one call: the Senior HelpLine", [
                "<p>The HelpLine and the other programs below are Illinois programs for "
                "people who live in Illinois. For a parent in another state, the "
                "HelpLine page says: &ldquo;To get information about services in "
                "another state, please visit the Eldercare Locator for helpful "
                "resources and contacts.&rdquo;</p>",
                "<p>The Illinois Department on Aging runs a Senior HelpLine at "
                "1-800-252-8966, Monday through Friday, from 8:30 a.m. to 5:00 p.m.; "
                "people who are deaf or have speech impairments can dial 711 "
                "(Illinois Relay). The Department says: &ldquo;We can help you locate "
                "services in your community, evaluate your needs and answer your "
                "questions, connect you with local care coordination services, and "
                "provide helpful information, assistance, and literature.&rdquo; Its "
                "staff write referrals for care coordination services, the Long-Term "
                "Care Ombudsman program, legal services, transportation, employment "
                "and nutrition services, and they also handle abuse intake.</p>",
                "<p>The HelpLine page lists what it is helpful to have when you call: "
                "your parent&rsquo;s name, age and address, the services they already "
                "receive, and daytime telephone numbers.</p>",
                "<p>Illinois is divided into 13 areas, each served by an Area Agency "
                "on Aging. For suburban Cook County, the Department&rsquo;s list names "
                "AgeOptions, Inc., at 1-800-699-9043 (for the suburban Cook County "
                "area only) or 708-383-0258; for a parent in the City of Chicago, it names "
                "the Chicago Department of Family and Support Services, 312-746-5682. "
                "The Department notes that Area Agencies "
                "&ldquo;are not, as a rule, direct service providers&rdquo;: they "
                "contract with local agencies that serve older people in their own "
                "communities.</p>",
            ]),
            ("If your parent wants to stay at home", [
                "<p>The Department on Aging&rsquo;s Community Care Program "
                "&ldquo;helps older adults who might otherwise need nursing home care "
                "to remain in their homes by providing in-home and community-based "
                "services.&rdquo; Its services include in-home help with household "
                "and personal care tasks, adult day services, emergency home response "
                "and automated medication dispensers. To be eligible, the Department "
                "lists: age 60 or older; U.S. citizen or eligible non-citizen; an "
                "Illinois resident; non-exempt assets of $17,500 or less (the home, "
                "car and personal furnishings are exempt); an assessed need for "
                "long-term care, measured by the Determination of Need assessment; "
                "and applying for and, if eligible, enrolling in Medicaid. The "
                "Department&rsquo;s in-home care page says people who meet the "
                "criteria and enroll &ldquo;receive services at no out-of-pocket "
                "cost.&rdquo; The program is arranged through local Care Coordination "
                "Units. See "
                '<a href="/guides/illinois-community-care-program/">the guide to the '
                "Community Care Program</a> for more.</p>",
                "<p>Families can also pay for help privately. The same page says the "
                "Illinois Department of Public Health licenses Home Services Agencies "
                "to employ home care aides for help with daily activities and "
                "personal care, and that &ldquo;Clients served by Home Services "
                "Agencies pay out-of-pocket for care.&rdquo;</p>",
                "<p>If a relative would rather give the care, the same page says the "
                "Community Care Program allows a family member, including a spouse, "
                "to be paid, once they meet its qualifications, pass a background "
                "check, complete 24 hours of pre-service training and are hired and "
                "supervised by an In-Home Services agency.</p>",
            ]),
            ("If you are worried about safety right now", [
                "<p>The Department on Aging&rsquo;s Adult Protective Services program "
                "investigates reports of &ldquo;abuse, neglect, exploitation, and "
                "self-neglect of adults age 60 or older, and adults age 18-59 with "
                "disabilities living in the community.&rdquo; To report, the "
                "statewide, 24-hour Adult Protective Services Hotline is "
                "1-866-800-1409, and the Department lists Illinois Relay at 711 for "
                "deaf and speech-impaired callers. "
                '<a href="/guides/illinois-elder-abuse-reporting/">The guide to '
                "reporting elder abuse in Illinois</a> explains what happens after a "
                "report.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>Notes, a doctor&rsquo;s visit and one phone call are a first "
                "week, not a decision. If what you saw points towards more help than "
                "home can give, "
                '<a href="/guides/levels-of-senior-care-explained/">Assisted living, '
                "memory care, skilled nursing and rehabilitation &mdash; what is the "
                "difference?</a> sets out what each kind of care provides, and "
                '<a href="/guides/assisted-living-cost-illinois/">the Illinois '
                "assisted living cost guide</a> covers what it costs. The Wellness "
                "visit is also a moment to talk about advance directives, which "
                '<a href="/guides/illinois-advance-directive-power-of-attorney/">the '
                "guide to Illinois advance directives</a> explains. If you are still "
                'working out which level of care fits, the free <a href="/">six-question '
                "assessment</a> on this site walks through that question. It asks for "
                "no name, no email and no phone number, and your answers never leave "
                "your device.</p>",
                "<p class=\"narrow-p remind-line\">If a decision is not for now, come back to it after the holidays. Add one reminder for Monday, 11 January, to your own calendar: <a href=\"/downloads/remind-me-january.ics\" download=\"Senior-Care-Reminder-January.ics\">download the calendar file</a> or <a href=\"https://calendar.google.com/calendar/render?action=TEMPLATE&amp;text=Senior+care+to-do%3A+print+the+tour+checklist+and+choose+places+to+visit&amp;dates=20270111%2F20270112&amp;details=Your+reminder+from+Evanston+Senior+Care+Guide.+To+do%3A+1.+Print+the+free+tour+checklist.+2.+Choose+the+places+you+want+to+see.+3.+Book+the+visits.+Checklist+and+guides%3A+https%3A%2F%2Fevanstonseniorcareguide.com%2F%3Fref%3Dcal-jan%23tour\" rel=\"noopener\" target=\"_blank\">add it to Google Calendar</a>. It links back to the free tour checklist and asks for no name, email or phone number.</p>",
            ]),
        ],
    },
    {
        "slug": "home-care-or-assisted-living-illinois",
        "bridge": ("Comparing what each option costs is a different question from "
                   "knowing how much help your parent needs, and when."),
        "reviewed": "2026-11-27",
        "title": "Home Care or Assisted Living in Illinois? Costs and Who Pays",
        "h1": "Home care or assisted living for a parent in Illinois: what each costs and what pays for it",
        "desc": ("Illinois medians for in-home care, adult day and assisted living, "
                 "what Medicare and Illinois programs pay for, and the questions "
                 "that decide it."),
        "intent": "comparing more help at home with a move to assisted living",
        "answer": ("<strong>It depends mostly on how many hours of help your parent "
                   "needs, and whether that includes nights.</strong> CareScout&rsquo;s "
                   "2025 Cost of Care Survey puts the Illinois median for a non-medical "
                   "caregiver at home at $36 an hour; its monthly figure of $6,864 is "
                   "based on 44 hours of care a week. The same survey&rsquo;s Illinois "
                   "median for assisted living is $6,219 a month for a private, "
                   "one-bedroom unit. Original Medicare does not fill the gap at home: among "
                   "the things Medicare.gov says Medicare doesn&rsquo;t pay for are "
                   "&ldquo;24-hour-a-day care at your home&rdquo; and personal care when "
                   "that is the only care your parent needs, and its long-term care page "
                   "says Medicare doesn&rsquo;t pay for long-term care; a parent in a "
                   "Medicare Advantage Plan or another Medicare health plan should check "
                   "with the plan about its home health benefits. For a parent aged 60 or "
                   "older who lives in Illinois, is a U.S. citizen or an eligible "
                   "non-citizen, has non-exempt assets of $17,500 or less, is assessed as at risk of "
                   "nursing facility placement and applies for Medicaid, Illinois&rsquo;s "
                   "Community Care Program can pay for help at home; for a parent aged 65 "
                   "or older who qualifies for Medicaid and would otherwise need nursing "
                   "facility care, the Supportive Living Program is the state&rsquo;s "
                   "assisted-living-style alternative to a nursing home."),
        "sources": srcs("carescout", "mhha", "medicare_ltc_cov", "idoa_ccp",
                        "idoa_inhome", "dph_home_services_faq", "hfs_slp", "hfs_slf"),
        "body": [
            ("What the Illinois figures say", [
                "<p>CareScout&rsquo;s Cost of Care Survey 2025 collected prices from "
                "July through November 2025 and publishes a median for each state and "
                "type of care. These are the Illinois figures, as the survey&rsquo;s "
                "own tables state them:</p>",
                "<ul>"
                "<li><strong>A non-medical caregiver at home (in-home care):</strong> "
                "$36 an hour. The survey&rsquo;s monthly figure, $6,864, is not a "
                "price anyone quoted; it is based on 44 hours of care a week for 52 "
                "weeks, divided by 12.</li>"
                "<li><strong>Adult day health care:</strong> $91 a day. The monthly "
                "figure, $1,977, is based on 5 days a week for 52 weeks.</li>"
                "<li><strong>Assisted living:</strong> $6,219 a month, the monthly "
                "rate as reported for a private, one-bedroom unit.</li>"
                "</ul>",
                "<p>Read the two monthly figures with their bases. The in-home figure "
                "buys 44 hours of a caregiver&rsquo;s time a week; the assisted living "
                "figure is the community&rsquo;s monthly rate. Neither tells you what "
                "your parent would pay, and both are statewide medians, not Evanston "
                "prices. The <a href=\"/guides/assisted-living-cost-illinois/\">guide "
                "to what assisted living costs in Illinois</a> explains what the "
                "assisted living median measures and the charges that appear after a "
                "move.</p>",
                "<p>When you put the options side by side, list the costs of keeping "
                "your parent&rsquo;s home running (housing, utilities, food) next to "
                "the in-home figure, because the survey&rsquo;s in-home rate is a "
                "price for a caregiver&rsquo;s hours. Then ask each assisted living "
                "community for its written fee schedule, so you can see what its "
                "monthly rate covers.</p>",
            ]),
            ("What Medicare pays for at home, and what it does not", [
                "<p>Medicare.gov says Original Medicare (Part A and Part B) covers "
                "certain home health services for a person who needs part-time or "
                "intermittent skilled services and is &ldquo;homebound&rdquo;. Covered "
                "services include part-time or intermittent skilled nursing care; "
                "physical therapy, occupational therapy and speech-language pathology "
                "services if your parent meets certain conditions; and part-time or "
                "intermittent home health aide care only if your parent is also "
                "getting skilled nursing care or therapy at the same time. In most "
                "cases, the page says, part-time or intermittent means skilled nursing "
                "and home health aide services &ldquo;up to 8 hours a day (combined), "
                "for a maximum of 28 hours a week.&rdquo; It adds that your parent may be "
                "able to get more frequent care for a short time (less than 8 hours a "
                "day and up to 35 hours a week) if the provider decides it is "
                "necessary. For covered home health services under Original Medicare, "
                "Medicare.gov says: &ldquo;You pay nothing for covered home health "
                "services.&rdquo; For a parent in a Medicare Advantage Plan or another "
                "Medicare health plan, the page says to check with the plan about its "
                "home health benefits. The page also notes that a home health agency "
                "in Illinois may be part of a Medicare demonstration in which the "
                "agency may ask Medicare for a pre-claim review of coverage, which helps "
                "the family and the agency know earlier whether Medicare is likely to "
                "cover the services.</p>",
                "<p>The same page lists what Original Medicare doesn&rsquo;t pay for, "
                "including &ldquo;24-hour-a-day care at your home&rdquo;, homemaker "
                "services unrelated to your parent&rsquo;s care plan, and &ldquo;Custodial "
                "or personal care that helps you with daily living activities (like "
                "bathing, dressing, or using the bathroom), when this is the only care "
                "you need&rdquo;.</p>",
                "<p>Medicare.gov&rsquo;s long-term care page is headed &ldquo;Medicare "
                "doesn&rsquo;t pay for long-term care&rdquo;, and says non-medical "
                "long-term care services can be had &ldquo;at home, in the community, "
                "in an assisted living facility, or in a nursing home.&rdquo; So the "
                "everyday help that makes up most of either option, at home or in "
                "assisted living, is not something Medicare pays for. The long-term "
                "care page says this of Medicare and most health insurance, including "
                "Medicare Supplement Insurance (Medigap). It adds that a person may be "
                "eligible for long-term care through Medicaid, if they meet their "
                "state&rsquo;s eligibility requirements, or can choose to buy private "
                "long-term care insurance. The <a "
                "href=\"/guides/medicare-home-health-care/\">guide to Medicare home "
                "health care</a> covers who qualifies and how it starts.</p>",
                "<p>The home health page also says: &ldquo;You can still get home "
                "health care if you attend adult day care.&rdquo;</p>",
            ]),
            ("What Illinois pays for at home: the Community Care Program", [
                "<p>The Illinois Department on Aging&rsquo;s Community Care Program "
                "&ldquo;helps older adults who might otherwise need nursing home care "
                "to remain in their homes by providing in-home and community-based "
                "services.&rdquo; Its services include care coordination, adult day "
                "services, in-home services, emergency home response services and an "
                "automated medication dispenser service.</p>",
                "<p>The Department lists who is eligible: people 60 or older; U.S. "
                "citizens or eligible non-citizens within specific categories; "
                "residents of Illinois; with non-exempt assets of $17,500 or less (the "
                "home, car and personal furnishings are exempt); with an assessed need "
                "for long-term care, measured by the Determination of Need (DON) "
                "assessment; and who apply for and, if eligible, enroll in "
                "Medicaid.</p>",
                "<p>On cost, the Department&rsquo;s in-home care page says: "
                "&ldquo;Persons who meet CCP eligibility criteria and enroll in the "
                "program receive services at no out-of-pocket cost.&rdquo; It describes "
                "the program&rsquo;s In-Home Service as delivered by home care aides on "
                "a daily or weekly basis. Services are arranged through local Care "
                "Coordination Units, which the Department&rsquo;s <a "
                "href=\"https://ilaging.illinois.gov/programs/ccp/maps.html\">map "
                "tool</a> finds; the Department&rsquo;s Senior HelpLine is "
                "1-800-252-8966 (711 TRS). A family member (including a spouse) or a "
                "friend can be paid as the caregiver only after "
                "meeting the program&rsquo;s qualifications, passing a background "
                "check, completing 24 hours of pre-service training and being hired "
                "and supervised by an In-Home Services agency. The <a "
                "href=\"/guides/illinois-community-care-program/\">guide to the "
                "Community Care Program</a> covers the assessment and how to "
                "apply.</p>",
            ]),
            ("If your parent pays for help at home", [
                "<p>The Illinois Department of Public Health licenses Home Services "
                "Agencies to employ home care aides for help with daily living and "
                "personal care, and the Department on Aging says: &ldquo;Clients served "
                "by Home Services Agencies pay out-of-pocket for care.&rdquo; IDPH&rsquo;s "
                "licensing questions and answers list the payers a Home Services "
                "license can accept as private pay (out of pocket) or private "
                "insurance, with Medicaid clients served through the Community Care "
                "Program or the Department of Human Services&rsquo; Division of "
                "Rehabilitation Services.</p>",
                "<p>Skilled care at home is licensed separately: IDPH licenses Home "
                "Nursing Agencies and Home Health Agencies, and the Department on "
                "Aging says that, depending on the circumstance, Medicare, Medicaid "
                "and/or private insurance may cover those services. If you hire a "
                "caregiver directly instead of through an agency, the Department says "
                "to check the IDPH Health Care Worker Registry to ensure the caregiver "
                "is eligible to work in home care; the <a "
                "href=\"/guides/illinois-home-caregiver-background-check/\">guide to "
                "checking a home caregiver</a> explains how.</p>",
            ]),
            ("What Illinois pays for in an assisted living setting: Supportive Living", [
                "<p>Illinois runs the Supportive Living Program, which the Department "
                "of Healthcare and Family Services "
                "describes as an alternative to nursing home care for low-income older "
                "persons and persons with physical disabilities under Medicaid. Its "
                "resident fact sheet calls it an &ldquo;Affordable assisted living "
                "model&rdquo; for people 65 or older, or 22 to 64 with physical "
                "disabilities, who would otherwise need nursing facility care.</p>",
                "<p>Residents choose from a menu of services that includes personal "
                "care, medication oversight, meals and snacks, housekeeping, laundry, "
                "intermittent nursing services and 24-hour response and security. "
                "Medicaid pays for the services; HFS says: &ldquo;The resident is "
                "responsible for paying the cost of room and board at the "
                "facility.&rdquo; The fact sheet adds that most residents have both a "
                "room and board charge and a monthly share of the cost of care, worked "
                "out from their income. Certified Supportive Living providers are "
                "exempt from the Assisted Living and Shared Housing Act, the law under "
                "which IDPH licenses assisted living establishments. HFS also says each "
                "Medicaid-eligible resident must have income at least equal to the "
                "current SSI amount and must contribute all but $120 each month to the "
                "provider for lodging and meals, and that certified providers can "
                "charge a different rate to residents who pay privately. "
                "The <a href=\"/guides/illinois-supportive-living-program/\">guide to "
                "the Supportive Living Program</a> covers eligibility and the monthly "
                "charges.</p>",
            ]),
            ("The questions that decide it", [
                "<ul>"
                "<li><strong>How many hours of help a day, and on which days?</strong> "
                "The survey&rsquo;s in-home monthly figure assumes 44 hours a week. "
                "Count the hours your parent actually needs before comparing it with "
                "a monthly rate.</li>"
                "<li><strong>Does your parent need someone at night?</strong> "
                "Medicare.gov says Original Medicare doesn&rsquo;t pay for 24-hour-a-day "
                "care at home, so overnight help at home is paid for some other way; a "
                "parent in a Medicare Advantage Plan or another Medicare health plan "
                "should ask the plan what its home health benefits include.</li>"
                "<li><strong>Is the need mainly during the day?</strong> The Community "
                "Care Program describes adult day service as being for older adults "
                "who cannot be home alone during the day, and as respite for family "
                "caregivers, especially those who are employed outside the home.</li>"
                "<li><strong>Could your parent qualify for the Community Care Program "
                "or for Medicaid?</strong> The asset limit, the assessment and the "
                "Medicaid application above decide which public programs are open.</li>"
                "</ul>",
                "<p>If the real question is which level of care fits your parent, the "
                "free <a href=\"/\">six-question assessment</a> on this site walks "
                "through it. It asks for no name, no email and no phone number, and "
                "your answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "moving-parent-to-illinois-from-another-state",
        "bridge": ("Sorting out coverage for a move is a different question from "
                   "knowing what kind of care your parent will need once they "
                   "are here."),
        "reviewed": "2026-11-28",
        "title": "Moving a Parent to Illinois: Medicare and Medicaid First Steps",
        "h1": "Moving a parent to Illinois from another state: what happens to Medicare and Medicaid?",
        "desc": ("Medicare goes with your parent; Medicaid does not. The plan "
                 "deadline after a move, applying for Illinois Medicaid, and the "
                 "nursing home screening."),
        "intent": "moving a parent into Illinois from another state",
        "answer": ("<strong>Original Medicare moves with your parent; another "
                   "state&rsquo;s Medicaid does not, and Illinois Medicaid needs "
                   "its own application.</strong> Medicare.gov says that with "
                   "Original Medicare your parent can use &ldquo;any doctor or "
                   "hospital that takes Medicare, anywhere in the U.S.&rdquo; A "
                   "Medicare Advantage Plan or a Medicare drug plan is tied to a "
                   "service area: after a move out of it, Medicare.gov says "
                   "&ldquo;Your chance to switch begins when you move and continues "
                   "for 2 full months after you move.&rdquo; Illinois HFS says "
                   "&ldquo;Medicaid provides health coverage for Illinois residents "
                   "who meet certain eligibility criteria including income limits "
                   "and immigration status.&rdquo; If your parent will need the "
                   "state to pay for a nursing home, HFS says they must apply for "
                   "medical benefits through the Department of Human Services and "
                   "obtain a needs screening."),
        "sources": srcs("medicare_compare_om_ma", "medicare_sep", "medigap_switch",
                        "medigap_guide_02110", "medicare_address", "hfs_medicaid_intro", "hfs_abe_ltc_faq",
                        "hfs_ltc_clients", "msp_extra_help_link"),
        "body": [
            ("Medicare goes with your parent", [
                "<p>Medicare.gov&rsquo;s comparison of the two ways to get "
                "Medicare says that with Original Medicare &ldquo;You can use any "
                "doctor or hospital that takes Medicare, anywhere in the U.S.&rdquo; "
                "It adds: &ldquo;You may pay more if your doctor doesn&rsquo;t accept "
                "assignment.&rdquo; A Medicare Advantage Plan works differently: the "
                "same page says &ldquo;You may need to use doctors and other providers "
                "who are in the plan&rsquo;s network and service area&rdquo; for "
                "non-emergency care.</p>",
                "<p>Your parent&rsquo;s address with Medicare is kept by Social "
                "Security. Medicare.gov says: &ldquo;To change your official address "
                "with Medicare, you have to contact Social Security (SSA).&rdquo; It "
                "adds that this applies &ldquo;even if you don&rsquo;t get Social "
                "Security benefits&rdquo;.</p>",
            ]),
            ("A Medicare Advantage or drug plan: the two-month window", [
                "<p>If your parent has a Medicare Advantage Plan or a stand-alone "
                "Medicare drug plan, check whether the plan serves the place in "
                "Illinois they are moving to. Medicare.gov&rsquo;s page on Special "
                "Enrollment Periods covers two cases. If the new address is not in "
                "the plan&rsquo;s service area, your parent can switch to a new "
                "Medicare Advantage Plan or Medicare drug plan, and a parent in a "
                "Medicare Advantage Plan can also go back to Original Medicare. If "
                "the new address is still in the plan&rsquo;s service area but there "
                "are new plan options there, your parent can switch to a new plan "
                "too.</p>",
                "<p>The timing is the same in both cases: &ldquo;Your chance to switch "
                "begins when you move and continues for 2 full months after you "
                "move.&rdquo; Telling the plan early gives a little more room: "
                "&ldquo;If you tell your plan before you move, your chance to switch "
                "plans begins the month before the month you move and continues for "
                "2 full months after you move.&rdquo;</p>",
                "<p>Doing nothing has a consequence for a parent in a Medicare "
                "Advantage Plan who moves out of its area: &ldquo;If you move outside "
                "your old plan&rsquo;s service area and don&rsquo;t join a new "
                "Medicare Advantage Plan during this Special Enrollment Period, "
                "you&rsquo;ll be enrolled in Original Medicare when you&rsquo;re "
                "dropped from your old Medicare Advantage Plan.&rdquo;</p>",
                "<p>A move into a nursing home has its own window on the same page. "
                "For someone who lives in, or recently moved out of, an institution "
                "such as a nursing home or rehabilitation hospital, Medicare.gov "
                "says: &ldquo;Your chance to join, switch, or drop coverage lasts as "
                "long as you live in the institution and for 2 full months after the "
                "month you move out of the institution.&rdquo;</p>",
                "<p>Questions can go to 1-800-MEDICARE (1-800-633-4227; TTY "
                "1-877-486-2048), the number the Special Enrollment Periods page "
                "gives. Once your parent lives in Illinois, "
                '<a href="/guides/illinois-senior-health-insurance-program/">the '
                "guide to SHIP, Illinois&rsquo;s free Medicare counselling</a> "
                "explains where to get unbiased help comparing plans.</p>",
            ]),
            ("A Medigap policy", [
                "<p>For a parent with Original Medicare and a Medigap (Medicare "
                "Supplement) policy who is moving out of state, Medicare.gov&rsquo;s "
                "page on switching or dropping a Medigap policy says: &ldquo;You can "
                "keep your current Medigap policy no matter where you live, as long "
                "as you still have Original Medicare.&rdquo; Switching to another "
                "policy is a different matter: the same page warns that your parent "
                "&ldquo;may have to pay more for your new Medigap policy and answer "
                "some medical questions if you decide to switch your Medigap policy "
                "outside of your Medigap Open Enrollment Period.&rdquo; A Medicare "
                "SELECT policy has its own options on that page, and Medicare.gov "
                "says the answers cover federal rights only, so it points readers to "
                "their State Insurance Department about rights under state law.</p>",
                "<p>A parent who leaves a Medicare Advantage Plan for Original Medicare "
                "because of the move has a federal right to buy a Medigap policy. "
                "Medicare.gov&rsquo;s guide <em>Choosing a Medigap Policy</em> lists, "
                "among the cases in which someone may buy a policy outside the "
                "Medigap Open Enrollment Period, a parent with a "
                "Medicare Advantage Plan who moves out of the plan&rsquo;s service "
                "area, and says: &ldquo;You only have this right if you switch to "
                "Original Medicare (rather than join another Medicare Advantage "
                "Plan).&rdquo; The right covers certain Medigap plans sold by an "
                "insurance company in your parent&rsquo;s state. The guide gives the "
                "timing as 60 days before the date the Medicare Advantage Plan "
                "coverage ends, if your parent is choosing to leave the plan, and no "
                "more than 63 days after that coverage ends, and adds: &ldquo;Medigap "
                "policies can&rsquo;t start until your Medicare Advantage Plan "
                "coverage ends.&rdquo;</p>",
            ]),
            ("Medicaid does not move: Illinois needs its own application", [
                "<p>HFS describes Medicaid as the health coverage programmes managed "
                "by the State of Illinois, and says: &ldquo;Medicaid "
                "provides health coverage for Illinois residents who meet certain "
                "eligibility criteria including income limits and immigration "
                "status.&rdquo; For an older parent, the HFS coverage group is Aid to "
                "the Aged Blind or Disabled: &ldquo;Aid to the Aged Blind or Disabled "
                "(AABD) provides health coverage to people who are age 65 or older, "
                "or are blind, or have a disability.&rdquo; HFS suggests a quick "
                "screening first, which asks for basic information about your "
                "household and income, but adds: "
                "&ldquo;Even if the screening tool says you may qualify for Medicaid, "
                "you must still complete a full application to apply.&rdquo; The same "
                "page says: &ldquo;There is no penalty for applying, even if you are "
                "not found eligible.&rdquo;</p>",
                "<p>How long must your parent have lived in Illinois? HFS&rsquo;s "
                "question-and-answer sheet on Medicaid applications for long-term "
                "care, dated 6 November 2014, answers that question for a nursing "
                "home: &ldquo;An individual in a nursing home is considered a "
                "resident of Illinois unless they are placed in an Illinois facility "
                "and covered by another state&rsquo;s Medicaid program.&rdquo; The "
                "same sheet says the Department of Human Services can verify Illinois "
                "residence electronically for people who have Social Security "
                "numbers. This guide found no HFS page that sets a minimum length of "
                "residence for other settings, and none that explains how to end "
                "coverage in the state your parent is leaving: ask that state&rsquo;s "
                "Medicaid agency, and ask Illinois when you apply.</p>",
                "<p>Help with Medicare costs works the same way. Medicare.gov says of "
                "the Medicare Savings Programs: &ldquo;You&rsquo;ll apply for Medicare "
                "Savings Programs through your state.&rdquo; A parent who had one "
                "of these programs in another state applies in Illinois; "
                '<a href="/guides/illinois-medicare-savings-program/">the guide to '
                "Illinois&rsquo;s Medicare Savings Programs</a> sets out the Illinois "
                "limits and how to apply.</p>",
            ]),
            ("If your parent is moving into a nursing home", [
                "<p>HFS&rsquo;s long-term care page says: &ldquo;If you want the "
                "state to pay for your nursing home care, you must:&rdquo; apply for "
                "medical benefits through the Department of Human Services (DHS), "
                "and obtain a needs screening through the Department on Aging (DoA) "
                "or the Department of Human Services (DHS). "
                '<a href="/guides/illinois-nursing-home-preadmission-screening/">The '
                "guide to Illinois&rsquo;s nursing home pre-admission screening</a> "
                "explains the screening, and "
                '<a href="/guides/illinois-medicaid-long-term-care/">the guide to how '
                "Illinois Medicaid pays for long-term care</a> covers the income and "
                "asset rules, including what a spouse who stays at home may keep. "
                '<a href="/guides/illinois-medicaid-look-back-period/">The guide to '
                "the look-back period</a> explains how gifts and transfers made "
                "before an application are treated.</p>",
                "<p>Illinois also has a Medicaid-funded alternative to a nursing home "
                "for some people. HFS says its Supportive Living Program offers "
                "individuals age 65 and older, or individuals with physical "
                "disabilities ages 22 to 64, services to remain in a community "
                "setting; "
                '<a href="/guides/illinois-supportive-living-program/">the guide to '
                "the Supportive Living Program</a> explains how it works.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>Sorting out Medicare and Medicaid is one part of a move; choosing "
                "where your parent will live is the other. "
                '<a href="/guides/levels-of-senior-care-explained/">Assisted living, '
                "memory care, skilled nursing and rehabilitation &mdash; what is the "
                "difference?</a> sets out what each kind of care provides, and "
                '<a href="/guides/does-medicare-pay-for-senior-care/">the guide to '
                "what Medicare pays for</a> explains what Medicare does and does not "
                "pay for when a parent needs care. If you are still working out which "
                'level of care fits, the free <a href="/">six-question assessment</a> '
                "on this site walks through that question. It asks for no name, no "
                "email and no phone number, and your answers never leave your "
                "device.</p>",
            ]),
        ],
    },
    {
        "slug": "medicare-guide-model-dementia-care",
        "bridge": ("Knowing what a dementia care programme pays for is a different "
                   "question from knowing how much care your parent needs now."),
        "reviewed": "2026-11-28",
        "title": "Medicare's GUIDE Dementia Programme: Respite and Support",
        "h1": "Does Medicare help with dementia care and respite for a parent at home?",
        "desc": ("Medicare's GUIDE Model: care navigation, caregiver support and "
                 "respite for dementia, who qualifies, and what changes "
                 "in assisted living or memory care."),
        "intent": "Medicare help with dementia care and respite for a family caregiver",
        "answer": ("<strong>Sometimes, through a Medicare pilot called the GUIDE "
                   "Model, if your parent has Original Medicare and lives at "
                   "home.</strong> CMS says the model began on 1 July 2024 and offers "
                   "people with dementia and their caregivers care navigation, a "
                   "support line around the clock, caregiver training and "
                   "&ldquo;respite services up to $2,500 annually&rdquo;; that limit "
                   "rises with inflation, and CMS&rsquo;s payment paper puts it at "
                   "$2,625 for the year that began on 1 July 2026. Your parent "
                   "must have Medicare Parts A and B and not be in a Medicare "
                   "Advantage plan, PACE or hospice, and must get the services from a "
                   "participating programme. CMS&rsquo;s overview says outside the "
                   "hospice benefit respite &ldquo;is not currently a Medicare-covered "
                   "service&rdquo;. GUIDE respite is not available to a parent living in "
                   "an assisted living community, and since July 2026 a parent "
                   "living in a memory care unit is not eligible for GUIDE at all."),
        "sources": srcs("cms_guide", "cms_guide_faq", "cms_guide_patient_fs",
                        "cms_guide_overview_fs", "cms_guide_payment", "cms_guide_list",
                        "medicare_cog", "mhospice", "idoa_caregiver"),
        "body": [
            ("What the GUIDE Model is", [
                "<p>The Guiding an Improved Dementia Experience (GUIDE) Model is a "
                "programme run by the Centers for Medicare &amp; Medicaid Services "
                "(CMS). CMS describes it as &ldquo;a voluntary, nationwide model "
                "testing the impact of providing comprehensive services and supports "
                "for people with dementia and their caregivers.&rdquo; It adds: "
                "&ldquo;The model began on July 1, 2024, and will run for 8 "
                "years.&rdquo;</p>",
                "<p>The services come from a participating doctor&rsquo;s practice or "
                "care organisation, not from Medicare directly. CMS lists them as "
                "&ldquo;care navigation, 24/7 access to a support line, caregiver "
                "training and education, respite services up to $2,500 annually, and "
                "connections to community resources.&rdquo; Medicare.gov&rsquo;s page "
                "on cognitive assessment mentions the programme too, and says: "
                "&ldquo;Talk to your provider for more information about this program "
                "and to find out if they&rsquo;re participating.&rdquo;</p>",
                "<p>Families are not charged for it. CMS&rsquo;s questions and answers "
                "say: &ldquo;GUIDE Participants are not permitted to charge aligned "
                "patients any amount for GUIDE services including respite care.&rdquo; "
                "Joining does not tie your parent to one set of doctors: the same "
                "page says patients &ldquo;will maintain complete freedom of choice to "
                "seek care in any hospital or see any physician or health provider "
                "that participates in Medicare.&rdquo;</p>",
            ]),
            ("Who qualifies", [
                "<p>CMS&rsquo;s questions and answers set out who can receive GUIDE "
                "services. Your parent must have dementia, confirmed by a clinician "
                "of the participating programme, and must have Medicare Parts A and "
                "B: the page says the patient &ldquo;Is enrolled in Medicare Parts A "
                "and B (not enrolled in Medicare Advantage, including Special Needs "
                "Plans, or PACE programs) and has Medicare as their primary "
                "payer&rdquo;. So a parent in a Medicare Advantage plan, including a "
                "special needs plan, cannot use GUIDE while they stay in that "
                "plan.</p>",
                "<p>Where your parent lives matters. The page lists a private "
                "residence or an approved residential care community that has agreed "
                "to partner with a GUIDE programme, and adds in brackets: "
                "&ldquo;not a long-term nursing home resident and not residing in a "
                "Memory Care Unit&rdquo;. Your "
                "parent must also not have elected the Medicare hospice benefit, and "
                "must not already be with another GUIDE programme. The page adds: "
                "&ldquo;A patient will not be disqualified from the model based on "
                "other Alzheimer&rsquo;s treatment and/or medications.&rdquo;</p>",
            ]),
            ("Respite: what it pays for, and for whom", [
                "<p>CMS&rsquo;s overview fact sheet says GUIDE &ldquo;will also pay for "
                "respite services for a sub-set of model patients, which is not "
                "currently a Medicare-covered service outside of the hospice "
                "benefit.&rdquo; CMS&rsquo;s payment methodology paper says who that "
                "sub-set is: &ldquo;aligned patients in the moderate and high "
                "complexity dyad tiers are eligible for GUIDE Model Respite "
                "Services&rdquo;. The paper&rsquo;s table of tiers shows that both of "
                "those tiers are for patients with moderate or severe dementia who "
                "have a primary caregiver, which the paper defines as a relative, or "
                "an unpaid nonrelative, who helps the patient with daily activities "
                "and is named when the patient joins. A parent with mild dementia, or "
                "whose only regular help is a paid aide who is not a relative, is "
                "placed in a tier without GUIDE respite. Ask the programme which tier "
                "your parent is in.</p>",
                "<p>Respite can be given at home, at an adult day centre or in a "
                "24-hour facility; the model page describes it as covering services "
                "&ldquo;including in-home care, adult day center programs, and "
                "facility-based respite&rdquo;. The yearly limit moves with "
                "inflation. The model page gives $2,500 a year, and the questions "
                "and answers say the cap is $2,500 per patient &ldquo;(adjusted for "
                "inflation each year)&rdquo;; the payment methodology paper, in its "
                "update for the performance year that began on 1 July 2026, says: "
                "&ldquo;The annual respite cap is $2,625.&rdquo; The paper says the "
                "cap resets at the start of each performance year and that unused "
                "money does not carry over. It also says a participating programme is not "
                "required to keep providing GUIDE respite after a patient reaches "
                "the cap, and cannot make the patient pay for additional respite; a "
                "family may still choose to pay for more respite itself. "
                "Ask the programme how much of the year&rsquo;s respite your parent "
                "has left.</p>",
            ]),
            ("If your parent moves to assisted living or memory care", [
                "<p>This is where GUIDE changes most, and it matters if you are "
                "comparing staying at home with a move. CMS counts an assisted "
                "living community as a residential care community (RCC): &ldquo;Eligible "
                "RCC settings include but are not limited to an assisted living "
                "facility&rdquo;. The questions and answers then say: &ldquo;Beginning "
                "July 1, 2026, GUIDE participants must have an approved partnership "
                "arrangement with an RCC before providing GUIDE Model services to "
                "patients who reside there.&rdquo;</p>",
                "<p>Respite stops after such a move. The same answer says: &ldquo;While "
                "RCC residents may receive most GUIDE Model services, they are not "
                "eligible for GUIDE Respite Services, however, caregivers are still "
                "eligible for GUIDE Caregiver Education and Support.&rdquo; The "
                "payment methodology paper adds that a parent who moves from such "
                "a community back to a private residence may become eligible for "
                "GUIDE respite again, depending on their new tier.</p>",
                "<p>A memory care unit is treated differently again: &ldquo;As of July "
                "2026, patients living in a memory care unit are not eligible for "
                "GUIDE.&rdquo; CMS gives the reason that memory care units are "
                "considered duplicative of GUIDE Model services. If your parent is "
                "in GUIDE now and you are looking at communities, ask each one "
                "whether your parent would live in its assisted living or in a "
                "memory care unit, and ask your parent&rsquo;s GUIDE programme whether "
                "it has an approved partnership with that community.</p>",
            ]),
            ("How to find a GUIDE programme in Illinois", [
                "<p>CMS&rsquo;s questions and answers give three steps: check "
                "eligibility; &ldquo;Find a provider serving your area&rdquo;, using "
                "its participant list, and contact a GUIDE doctor or care team to "
                "schedule a comprehensive assessment, in person or virtually; then "
                "the programme submits your parent&rsquo;s information to CMS to "
                "confirm eligibility. Joining is voluntary: the same answer says "
                "&ldquo;you can stop at any time, and your regular Medicare benefits "
                "continue as usual.&rdquo; The questions and answers also say: &ldquo;You "
                "may also contact 1-800-MEDICARE for specific information on "
                "questions regarding Medicare benefits.&rdquo;</p>",
                "<p>The participant list is a spreadsheet, last updated October "
                "2026, with a column for the states in which each participant "
                "provides services. Filter that column for IL. It lists states, not "
                "neighbourhoods, and notes that participants may offer GUIDE "
                "services in multiple locations or virtually, so ask a programme "
                "whether it serves your parent&rsquo;s address. Your parent&rsquo;s "
                "own doctor is the other route: the patient fact sheet says "
                "&ldquo;Your doctor or care team may be participating in a new "
                "program called GUIDE.&rdquo; The list will not grow with new "
                "organisations: CMS says the model &ldquo;had only one application "
                "cycle for health care organizations to participate, which closed in "
                "early 2024.&rdquo;</p>",
            ]),
            ("Other routes to respite in Illinois", [
                "<p>If your parent cannot use GUIDE, two other routes are covered in "
                "this library. A parent in hospice can get short inpatient respite: "
                "Medicare.gov says &ldquo;You may pay 5% of the Medicare-approved "
                "amount for inpatient respite care (short-term care to help give "
                "caregivers a rest).&rdquo; "
                '<a href="/guides/medicare-hospice-benefit-explained/">The guide to '
                "Medicare&rsquo;s hospice benefit</a> explains the rest. The Illinois "
                "Department on Aging&rsquo;s Family Caregiver Support Program aims, in "
                "its words, &ldquo;To lead family caregivers to respite care to enable "
                "them to be temporarily relieved from their caregiving "
                "responsibilities&rdquo;; "
                '<a href="/guides/illinois-family-caregiver-support-program/">the '
                "guide to help for the caregiver in Illinois</a> explains how to "
                "reach it. A parent who is eligible for a nursing home level of care "
                "may also fit PACE; "
                '<a href="/guides/illinois-pace-program/">the guide to PACE</a> '
                "explains it, and GUIDE and PACE cannot be combined.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>GUIDE is built to help a parent with dementia stay at home longer. "
                "Whether home is still the right place is a separate question. "
                '<a href="/guides/levels-of-senior-care-explained/">Assisted living, '
                "memory care, skilled nursing and rehabilitation &mdash; what is the "
                "difference?</a> sets out what each kind of care provides, and "
                '<a href="/guides/does-medicare-pay-for-senior-care/">the guide to '
                "what Medicare pays for</a> explains what Medicare does not pay for "
                "once a parent moves. If you are still working out which level of "
                'care fits, the free <a href="/">six-question assessment</a> on this '
                "site walks through that question. It asks for no name, no email and "
                "no phone number, and your answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-power-of-attorney-for-property",
        "bridge": ("Arranging who can handle your parent&rsquo;s money is a different "
                   "question from working out how much care your parent needs now."),
        "reviewed": "2026-11-29",
        "title": "Power of Attorney for Property in Illinois, Explained",
        "h1": "Who can pay a parent's bills in Illinois? The power of attorney for property",
        "desc": ("Illinois&rsquo;s statutory form for money and property: what it lets "
                 "an agent do, when it starts, who may witness it, the agent&rsquo;s "
                 "duties and what happens without one."),
        "intent": "legal planning question: financial authority before a move",
        "answer": ("<strong>The usual tool is a Power of Attorney for Property, "
                   "which your parent must sign while able to.</strong> Illinois uses a separate document for money and property: the "
                   "Illinois Statutory Short Form Power of Attorney for Property. The "
                   "state&rsquo;s copy of the form says its purpose is to give an agent "
                   "&ldquo;broad powers to handle your financial affairs, which may "
                   "include the power to pledge, sell, or dispose of any of your real or "
                   "personal property, even without your consent or any advance notice "
                   "to you&rdquo;. Your parent must sign it, with one witness and a "
                   "notary. It is a separate document from the Power of Attorney for "
                   "Health Care. If your parent can no longer sign, the Guardianship and "
                   "Advocacy Commission describes guardianship, in which a court appoints "
                   "a guardian of the estate to manage property and finances."),
        "sources": srcs("idoa_poa_property", "gac_poa_property_law", "ilgov_poa_property",
                        "gac_poa_property_2011", "idoa_aps_poa", "gac_faq"),
        "body": [
            ("Two documents, two jobs", [
                "<p>Under Illinois law a parent can name an agent for health care and, "
                "separately, an agent for money and property. The Illinois Guardianship "
                "and Advocacy Commission puts it this way: &ldquo;Under the Illinois "
                "Power of Attorney Act, each person is given the right to appoint an "
                "agent to make property or personal and health care decisions.&rdquo; "
                "The Illinois Department on Aging&rsquo;s Adult Protective Services "
                "training on powers of attorney introduces two statutory short forms: "
                "the Power of Attorney for Health Care and the Power of Attorney for "
                "Property.</p>",
                "<p>The health care form names who speaks to doctors and makes medical "
                "decisions; "
                '<a href="/guides/illinois-advance-directive-power-of-attorney/">the '
                "guide to the Power of Attorney for Health Care</a> covers it. This "
                "guide is about the property form: the document that lets a named "
                "person handle your parent&rsquo;s bank accounts, benefits, taxes and "
                "home. A move to assisted living or memory care can bring bills, "
                "deposits and perhaps a house sale at the same time.</p>",
            ]),
            ("What the form lets an agent do", [
                "<p>The form lists fifteen categories of power, from &ldquo;Real estate "
                "transactions&rdquo; and &ldquo;Financial institution "
                "transactions&rdquo; to &ldquo;Social Security, employment and military "
                "service benefits&rdquo;, tax matters, insurance and retirement plans, "
                "and &ldquo;All other property transactions&rdquo;. Your parent keeps a "
                "category out by drawing a line through its title. The form is plain "
                "about the default: &ldquo;Failure to strike the title of any category "
                "will cause the powers described in that category to be granted to the "
                "agent.&rdquo; It also leaves space to write in specific limits, and to "
                "add further powers such as the power to make gifts.</p>",
                "<p>The form&rsquo;s notice to the person signing adds two points worth "
                "knowing before anyone signs. First, &ldquo;When using the Statutory "
                "Short Form, you may name successor agents, but you may not name "
                "co-agents.&rdquo; Two siblings cannot share the role on this form; one "
                "can be named as the back-up. Second, &ldquo;This form does not impose "
                "a duty upon your agent to handle your financial affairs&rdquo;, so the "
                "notice says it is important to pick someone who agrees to do it.</p>",
                "<p>Whenever the agent acts, the form&rsquo;s Notice to Agent tells them "
                "to sign in a set way, writing the principal&rsquo;s name and then "
                "their own: &ldquo;(Principal&rsquo;s Name) by (Your Name) as "
                "Agent&rdquo;.</p>",
            ]),
            ("When it starts and when it ends", [
                "<p>Unless your parent writes otherwise, the form says the authority "
                "&ldquo;will become effective at the time this power is signed and will "
                "continue until your death&rdquo;. Paragraph 6 lets your parent choose "
                "a later starting point instead, for example, in the form&rsquo;s "
                "words, &ldquo;a court determination of your disability or a written "
                "determination by your physician that you are incapacitated&rdquo;. "
                "Paragraph 7 lets your parent set an end date or event instead of "
                "letting the power run until death. Either way, the notice says: &ldquo;Unless you specifically limit the "
                "period of time that this Power of Attorney will be in effect, your "
                "agent may exercise the powers given to him or her throughout your "
                "lifetime, both before and after you become incapacitated.&rdquo;</p>",
                "<p>Your parent can change or cancel it. The form says it &ldquo;may be "
                "amended or revoked by you at any time and in any manner&rdquo;, and the "
                "notice adds: &ldquo;A court, however, can take away the powers of your "
                "agent if it finds that the agent is not acting properly.&rdquo; The "
                "Department on Aging&rsquo;s training says a power of attorney ends on "
                "the principal&rsquo;s death or when it is revoked. The form&rsquo;s "
                "Notice to Agent also tells the agent to stop acting on learning of "
                "&ldquo;your legal separation from the principal, or the dissolution "
                "of your marriage to the principal&rdquo;, which matters when your "
                "parent has named a spouse as agent.</p>",
                "<p>Signing a new form also replaces the old one. In paragraph 1 your "
                "parent states that they &ldquo;hereby revoke all prior powers of "
                "attorney for property executed by me&rdquo;, so keep track of which "
                "document is the current one.</p>",
            ]),
            ("Signing it: one witness, one notary, and who cannot witness", [
                "<p>The form states: &ldquo;This power of attorney will not be effective "
                "unless it is signed by at least one witness and your signature is "
                "notarized&rdquo;. &ldquo;The notary may not also sign as a "
                "witness.&rdquo; The form notes that Illinois requires only one witness "
                "but other jurisdictions may require more, and it has room for an "
                "optional second witness.</p>",
                "<p>The witness has to certify that they are not your parent&rsquo;s "
                "attending physician or mental health service provider or a relative of "
                "one; not &ldquo;an owner, operator, or relative of an owner or operator "
                "of a health care facility in which the principal is a patient or "
                "resident&rdquo;; not a parent, sibling, descendant or spouse of one of "
                "those, of either your parent or any agent or successor agent named in "
                "the form; and not an agent or successor agent. In practice that rules "
                "out your parent&rsquo;s children and grandchildren, and the agent, as "
                "witnesses. The witness also certifies that they believe your parent "
                "to be of sound mind and memory.</p>",
                "<p>The form&rsquo;s notice to the person signing ends: &ldquo;You "
                "should not sign this Power of Attorney if you do not understand "
                "everything in it, and what your agent will be able to do if you do "
                "sign it.&rdquo; It also tells the reader to ask a lawyer to explain anything "
                "in the form they do not understand. The State of Illinois services page links to an "
                "earlier version of the form, the Guardianship and Advocacy "
                "Commission&rsquo;s copy marked &ldquo;Form Valid July 1, 2011&rdquo;. "
                "The Department on Aging&rsquo;s copy, which this guide was read from, "
                "is marked as based on the law effective 27 July 2015, so use that copy "
                "and ask a lawyer whether any later change to the law affects your "
                "parent&rsquo;s document. The copy of the law that the "
                "Guardianship and Advocacy Commission publishes says nothing in that "
                "part of the law bars a different form of power of attorney for "
                "property, provided it is signed by the principal, names the agent and "
                "the agent&rsquo;s powers, is signed by at least one witness and is "
                "acknowledged before a notary.</p>",
            ]),
            ("What the agent must and must not do", [
                "<p>The form&rsquo;s Notice to Agent sets out the duties. The agent must "
                "act &ldquo;in good faith for the best interest of the principal, using "
                "due care, competence, and diligence&rdquo; and &ldquo;keep a complete "
                "and detailed record of all receipts, disbursements, and significant "
                "actions conducted for the principal&rdquo;. They must try to keep to "
                "your parent&rsquo;s estate plan where they know it and it is in your "
                "parent&rsquo;s best interest, and cooperate with whoever holds the "
                "health care power.</p>",
                "<p>The agent must not act outside the powers granted, must not "
                "&ldquo;commingle the principal&rsquo;s funds with your funds&rdquo;, and "
                "must not borrow from your parent unless the form allows it. The notice "
                "warns: &ldquo;If you violate your duties as agent or act outside the "
                "authority granted to you, you may be liable for any damages, including "
                "attorney&rsquo;s fees and costs, caused by your violation.&rdquo; The "
                "agent may be paid reasonable compensation unless your parent strikes "
                "out paragraph 5, and is entitled to reasonable expenses either "
                "way.</p>",
                "<p>The Department on Aging&rsquo;s "
                "Adult Protective Services training on powers of attorney says &ldquo;Oversight is limited "
                "because POAs are not filed with the courts in Illinois or monitored by "
                "any governmental body.&rdquo; It lists misuse such as stealing "
                "money, &ldquo;Pre-inheritance takings&rdquo; and &ldquo;Creating joint "
                "accounts&rdquo; as examples of what can be a crime. If you suspect an agent is misusing a "
                "power, "
                '<a href="/guides/illinois-elder-abuse-reporting/">the guide to '
                "reporting elder abuse in Illinois</a> explains where to report "
                "it.</p>",
            ]),
            ("If your parent can no longer sign", [
                "<p>A power of attorney has to be signed by your parent. If that is no "
                "longer possible, the Guardianship and Advocacy Commission describes "
                "guardianship. In its words, &ldquo;In Illinois, the only way someone "
                "can be a guardian for a person who is eighteen years old or older is "
                "to be appointed by the circuit court&rdquo;, and &ldquo;A guardian of the estate makes decisions about management of "
                "the ward&rsquo;s property and finances.&rdquo; "
                '<a href="/guides/illinois-parent-refuses-to-move-guardianship/">The '
                "guide to guardianship in Illinois</a> explains when a court will "
                "appoint one and why the Commission calls it a last resort.</p>",
                "<p>A parent who does sign the property form can plan for that day too. "
                "Paragraph 9 of the form reads: &ldquo;If a guardian of my estate (my "
                "property) is to be appointed, I nominate the agent acting under this "
                "power of attorney as such guardian, to serve without bond or "
                "security.&rdquo; The form says a court will appoint the agent if it "
                "finds that this serves your parent&rsquo;s best interests and "
                "welfare.</p>",
            ]),
            ("Where this fits before a move", [
                "<p>A move to assisted living or memory care usually means signing a "
                "residency agreement and paying from your parent&rsquo;s own money. Who "
                "signs, and in what capacity, matters: "
                '<a href="/guides/illinois-nursing-home-responsible-party/">the guide '
                "to signing as a nursing home&rsquo;s responsible party</a> explains "
                "what a certified nursing home may and may not ask of a family member. "
                "Those rules are for nursing homes and do not say what an assisted "
                "living or memory care residence may ask, so before signing that "
                "residency agreement, read whether it signs you as your parent&rsquo;s "
                "agent or makes you personally responsible for the bill. If Medicaid may one day help pay, "
                '<a href="/guides/illinois-medicaid-look-back-period/">the guide to '
                "Illinois&rsquo;s look-back period</a> explains why gifts and transfers "
                "of your parent&rsquo;s money can matter later.</p>",
                "<p>If you are still working out what kind of care your parent needs, "
                'the free <a href="/">six-question assessment</a> on this site walks '
                "through that question. It asks for no name, no email and no phone "
                "number, and your answers never leave your device.</p>",
            ]),
        ],
    },
    # ----------------------------------------------------------------------
    # Nursing homes and short-term rehab in Evanston, 2026-11-29 (project
    # PJ06, ESCG worker). Local-intent page for "nursing home evanston il"
    # and "skilled nursing facility evanston il" (Google autocomplete, 28 Nov
    # 2026). Every figure is read off Medicare.gov for 2026 and dated; the
    # Evanston ombudsman details are read off the City of Evanston's own
    # page and the Department on Aging's regional list. No facility is
    # named, counted or ranked.
    # ----------------------------------------------------------------------
    {
        "slug": "nursing-homes-evanston",
        "bridge": ("Knowing how rehab is paid for does not tell you whether your "
                   "parent needs a nursing home at all, or something lighter."),
        "reviewed": "2026-11-29",
        "title": "Nursing Homes and Short-Term Rehab in Evanston, IL",
        "h1": "Nursing homes and short-term rehab in Evanston: what to check and what Medicare pays",
        "desc": ("Choosing a nursing home or rehab in Evanston: what Medicare pays "
                 "after a hospital stay in 2026, how to check a facility, and "
                 "Evanston's own ombudsman."),
        "intent": "local / choosing a facility",
        "answer": ("<strong>Short-term rehab and a long-term nursing home stay are "
                   "paid for differently.</strong> After a qualifying hospital stay, "
                   "Medicare Part A can cover care in a Medicare-certified skilled "
                   "nursing facility for up to 100 days in each benefit period: in "
                   "2026, under Original Medicare, $0 a day for days 1 to 20 after "
                   "the Part A deductible, and $217 a day for days 21 to 100; a "
                   "Medicare Advantage Plan may charge copayments in the first 20 "
                   "days, so check with the plan. Medicare Part A "
                   "doesn&rsquo;t cover long-term or custodial care in a nursing "
                   "home. Before choosing a facility in Evanston, look it up on "
                   "Medicare&rsquo;s Care Compare and in the Illinois Department of "
                   "Public Health&rsquo;s records, and know that Evanston has its "
                   "own long-term care ombudsman, run by the City, who also helps "
                   "families who are only considering a nursing home."),
        "sources": srcs("msnf", "medicare_snf_hub", "medicare_ltc", "mcompare", "idph_nh",
                        "idph_nh_selection", "evanston_ombudsman",
                        "idoa_ombudsman_regions"),
        "body": [
            ("Rehab or a long-term stay: two different questions", [
                "<p>Medicare describes skilled nursing facilities as places for "
                "people to live temporarily while they&rsquo;re getting "
                "rehabilitation and medical treatments after hospitalization for "
                "an illness or injury. It also says skilled care is often given "
                "in a nursing home, but that Part A doesn&rsquo;t cover long-term "
                "or custodial care there.</p>",
                "<p>So the same building in Evanston may offer both, paid for in "
                "different ways. When a hospital discharge planner mentions "
                "&ldquo;rehab&rdquo;, the question is what Medicare covers and "
                "for how long. When a parent can no longer manage at home for "
                "good, the question is how a long stay is paid for, and Medicare "
                "is not the answer to that one: Medicare.gov says Medicare "
                "doesn&rsquo;t pay for long-term care. It says a person may be "
                "eligible for long-term care through Medicaid, if they meet the "
                "state&rsquo;s eligibility requirements, or can choose to buy "
                "private long-term care insurance.</p>"
            ]),
            ("What Medicare pays for rehab after a hospital stay", [
                "<p>Medicare Part A covers skilled nursing facility care only after "
                "a qualifying inpatient hospital stay: a medically necessary "
                "inpatient stay of at least 3 days in a row, counting the day of "
                "admission but not the day of discharge. Time spent under "
                "observation or in the emergency room before admission does not "
                "count, even overnight. Medicare.gov says some doctors in an "
                "Accountable Care Organization with an approved waiver, and some "
                "Medicare Advantage Plans, may not require the 3 days, so ask "
                "before discharge.</p>",
                "<p>Without a qualifying 3-day inpatient stay, Medicare.gov says to "
                "ask whether care can be given in another setting, such as home "
                "health care, or whether another programme, such as Medicaid or "
                "veterans&rsquo; benefits, can cover the skilled nursing facility "
                "stay. If the hospital changed your parent from inpatient to "
                "observation, "
                '<a href="/guides/medicare-fast-appeal-hospital-rehab-discharge/">the '
                "fast appeal guide</a> covers that separate problem.</p>",
                "<p>Medicare.gov lists these conditions, and all of them must be "
                "met:</p>"
                '<ul class="res__list">'
                "<li>Part A, with days left in the benefit period.</li>"
                "<li>A qualifying inpatient hospital stay.</li>"
                "<li>Entering the facility within a short time, generally 30 "
                "days, of leaving the hospital.</li>"
                "<li>A doctor or other health care provider has decided that daily "
                "skilled care is needed, given by or under the supervision of "
                "skilled nursing or therapy staff.</li>"
                "<li>The care is given in a Medicare-certified skilled nursing "
                "facility.</li>"
                "<li>The skilled care is for a condition treated during the "
                "hospital stay, or a new condition that started during skilled "
                "nursing care for it.</li>"
                "<li>Skilled nursing care or therapy is needed to improve or "
                "maintain the current condition, or to prevent or delay it from "
                "getting worse.</li></ul>",
                "<p><strong>What it costs in 2026</strong>, per benefit period, under "
                "Original Medicare:</p>"
                '<ul class="res__list">'
                "<li>Days 1 to 20: $0 a day after the Part A deductible of $1,736 "
                "($1,776 in 2027). The deductible is not charged again if it was "
                "already paid for a hospital stay in the same benefit "
                "period.</li>"
                "<li>Days 21 to 100: $217 a day ($222 in 2027).</li>"
                "<li>Day 101 onwards: you pay all costs.</li></ul>",
                "<p>Someone in a Medicare Advantage Plan may be charged copayments "
                "during the first 20 days; Medicare.gov says to check with the "
                "plan. If the hospital has its own skilled nursing facility and a "
                "bed is free, your parent may choose to stay there; otherwise you "
                "may need to find a bed at a separate Medicare-certified "
                "facility.</p>",
                "<p>If you are told rehab will end before your parent is ready, "
                '<a href="/guides/medicare-fast-appeal-hospital-rehab-discharge/">the '
                "fast appeal guide</a> explains the notices and deadlines.</p>"
            ]),
            ("If your parent needs a nursing home for good", [
                "<p>The Illinois Department of Public Health&rsquo;s booklet on "
                "selecting a nursing home explains the two labels you will hear. "
                "An intermediate care facility is for people who need health "
                "services and some nursing supervision as well as help with "
                "personal needs; Medicaid may pay for intermediate care, but "
                "Medicare never does. A skilled nursing facility makes "
                "round-the-clock nursing available, and in Illinois, for someone "
                "eligible for Medicaid, Medicaid pays for it if a physician says "
                "such care is needed and the programme approves. The booklet adds "
                "that Medicaid usually picks up the charges after 100 days for "
                "people eligible for both Medicare and Medicaid who continue to "
                "need the care.</p>",
                "<p>The same booklet advises that, if your parent may need Medicaid, "
                "you look for a home certified for Medicaid, and if Medicare may "
                "pay for the first days, one certified for Medicare. Many homes "
                "are certified for both, and not every home will have a vacancy, "
                "so a few phone calls first can shorten the list. "
                '<a href="/guides/illinois-medicaid-long-term-care/">How Illinois '
                "Medicaid pays for long-term care</a> covers eligibility and "
                "spend-down.</p>"
            ]),
            ("How to check an Evanston nursing home before you choose", [
                "<p>A facility&rsquo;s name tells you little about the care it "
                "gives, the state&rsquo;s booklet says, so visit and talk to the "
                "administrator. Before you go:</p>"
                '<ul class="res__list">'
                "<li><strong>Medicare Care Compare.</strong> Look up each Evanston "
                "facility you are considering on "
                '<a href="https://www.medicare.gov/care-compare/">Care Compare</a>, '
                "Medicare&rsquo;s tool for nursing homes and skilled nursing "
                "facilities.</li>"
                "<li><strong>The state&rsquo;s records.</strong> The Illinois "
                "Department of Public Health licenses and inspects nursing homes, "
                "publishes a listing of Illinois nursing homes by county with the "
                "type of payment accepted, the number of beds and the type of "
                "licence, and a quarterly report of nursing home violations. "
                '<a href="/guides/check-illinois-inspection-records/">How to check '
                "an Illinois care community&rsquo;s inspection record</a> walks "
                "through both.</li>"
                "<li><strong>The state hotline.</strong> The Department&rsquo;s "
                "Nursing Home Hotline, 800-252-4343, runs 24 hours a day.</li>"
                "</ul>",
                "<p>Ask every facility the same questions: whether it is certified "
                "for Medicare, Medicaid or both; whether it has a bed now; and, for "
                "rehab, what therapy your parent would get each day and who decides "
                "when it ends.</p>"
            ]),
            ("Evanston has its own long-term care ombudsman", [
                "<p>Illinois&rsquo; long-term care ombudsman programme is run "
                "through regional offices. The Department on Aging&rsquo;s list "
                "shows that, for the City of Evanston, the regional ombudsman is "
                "the City of Evanston&rsquo;s Health and Human Services department "
                "at 909 Davis Street; the rest of suburban Cook County has a "
                "different office.</p>",
                "<p>The City&rsquo;s page says the ombudsman serves residents of "
                "long-term care facilities (which the Illinois Department on Aging "
                "defines as people 60 or older who are current, prospective or "
                "former residents), their friends and relatives, and "
                "&ldquo;Individuals and families who are considering nursing home "
                "placement as a long-term care option&rdquo;. You can contact it to "
                "seek information about long-term care facilities, or with "
                "questions about facility services or standards, medical coverage, "
                "resident rights, or transfer or discharge. It says it keeps all "
                "information confidential.</p>",
                "<p>Contact: the Ombudsman Hotline, "
                '<a href="tel:+18474488696">847-448-8696</a>, or '
                "ombudsman@cityofevanston.org. The City&rsquo;s page also lists a "
                "monthly community meeting on long-term care at 10 a.m. on the "
                "first Thursday of each month at the Evanston Public Library. For "
                "a nursing home outside Evanston, the City says to call the same "
                "number and you will be referred to the right office.</p>",
                "<p>For what your parent is entitled to once they live there, see "
                '<a href="/guides/illinois-nursing-home-resident-rights/">resident '
                "rights in an Illinois nursing home</a>.</p>"
            ]),
            ("Where this fits with the rest of this site", [
                "<p>A nursing home is the most intensive level of care. If your "
                "parent might manage with help at home, in assisted living or in "
                "memory care, the free <a href=\"/\">six-question assessment</a> on "
                "this site walks through which level fits. It asks for no name, no "
                "email and no phone number, and your answers never leave your "
                "device.</p>",
                "<p>This page explains public rules and official tools from the "
                "sources listed below. It does not name, rate or recommend any "
                "facility.</p>"
            ]),
        ],
        "after_section": {"Where this fits with the rest of this site": TOUR_ASK},
    },
    # ----------------------------------------------------------------------
    # Who to call in Evanston, 2026-11-29 (ESCG worker, task ACQ-247). One
    # short section per situation, each naming the public office that
    # handles it for an Evanston address, its number and hours as printed
    # on that office's own page on 29 Nov 2026, and the guide on this site
    # for the next step. No private agency, facility or community named.
    # ----------------------------------------------------------------------
    {
        "slug": "evanston-who-to-call",
        "bridge": ("Knowing whom to call is not the same as knowing what kind "
                   "of help your parent needs."),
        "reviewed": "2026-11-29",
        "title": "Who to Call in Evanston When a Parent Needs Help",
        "h1": "Who to call in Evanston when an older parent needs help",
        "desc": ("The public offices that help Evanston families with an older "
                 "parent: City senior services, the state Senior HelpLine, abuse "
                 "reporting and the ombudsman."),
        "intent": "local / first call",
        "answer": ("<strong>For most first questions, start with one of two public "
                   "offices.</strong> The City of Evanston&rsquo;s Senior Services "
                   "division, 847-866-2919, knows the local options for older "
                   "adults, though it does not provide care itself. The Illinois "
                   "Department on Aging&rsquo;s Senior HelpLine, 1-800-252-8966, "
                   "Monday to Friday 8:30 a.m. to 5:00 p.m., can assess needs and "
                   "connect you with local care coordination services. For "
                   "suspected abuse, neglect or exploitation of a parent 60 or "
                   "older living in the community, the 24-hour Adult Protective "
                   "Services Hotline is 1-866-800-1409; for a parent living in a "
                   "nursing facility, the Illinois Department of Public "
                   "Health&rsquo;s Nursing Home Complaint Hotline is "
                   "1-800-252-4343, and the City&rsquo;s long-term care ombudsman "
                   "for an Evanston nursing home is 847-448-8696."),
        "sources": srcs("evanston_senior_services", "evanston_senior_resources",
                        "levy_center", "idoa_helpline", "idoa_ccp",
                        "idoa_aps_program", "idoa_abuse_reporting",
                        "evanston_ombudsman", "evanston_dementia"),
        "body": [
            ("Not sure where to start", [
                "<p><strong>City of Evanston Senior Services.</strong> The "
                "City&rsquo;s page says its Senior Services office "
                "doesn&rsquo;t provide direct-care services, but its staff know a "
                "wide range of options for older adults in and around Evanston. "
                "Its senior resources list gives "
                '<a href="tel:+18478662919">847-866-2919</a> and '
                "aging@cityofevanston.org. Many of its own programs, grouped "
                "under Access Evanston, have age and income requirements, "
                "typically 65 or older; the City says someone younger with a "
                "disability who meets other criteria may still qualify.</p>",
                "<p><strong>Levy Senior Center</strong>, 300 Dodge Avenue, "
                '<a href="tel:+18474488250">847-448-8250</a>, for its programs, '
                "events and resources. Its office hours are listed as 8:30 a.m. "
                "to 8 p.m. Monday to Friday.</p>",
                "<p><strong>Illinois Senior HelpLine</strong>, "
                '<a href="tel:+18002528966">1-800-252-8966</a> (711 for Illinois '
                "Relay), Monday to Friday, 8:30 a.m. to 5:00 p.m. The Department "
                "on Aging says its staff can help you locate services, evaluate "
                "needs, answer questions and connect you with local care "
                "coordination services, for people 60 and older and their "
                "caregivers.</p>"
            ]),
            ("Your parent may be unsafe, abused, neglected or exploited", [
                "<p>If someone is in danger right now, call 911 first.</p>",
                "<p>To report suspected abuse, neglect, financial exploitation or "
                "self-neglect of someone 60 or older living in the community, call "
                "the statewide, 24-hour Adult Protective Services Hotline, "
                '<a href="tel:+18668001409">1-866-800-1409</a>. The Department on '
                "Aging says anyone can report and anonymous reports are accepted. "
                "Be ready to describe the person&rsquo;s address and general "
                "condition, what makes you believe they are being harmed, and "
                "whether they are in immediate danger.</p>",
                "<p>For someone living in a nursing facility, the same page points "
                "to the Illinois Department of Public Health&rsquo;s Nursing Home "
                'Complaint Hotline, <a href="tel:+18002524343">1-800-252-4343</a>, '
                "and for someone in a Supportive Living Program setting to the "
                "Department of Healthcare and Family Services&rsquo; SLP Complaint "
                'Hotline, <a href="tel:+18445288444">1-844-528-8444</a>. '
                '<a href="/guides/illinois-elder-abuse-reporting/">Reporting '
                "elder abuse in Illinois</a> explains what happens after a "
                "report.</p>"
            ]),
            ("Your parent needs help to keep living at home", [
                "<p>The state&rsquo;s Community Care Program provides in-home and "
                "community-based services for older adults who might otherwise "
                "need nursing home care, such as in-home help, adult day services "
                "and emergency home response. It is coordinated locally by Care "
                "Coordination Units; the Senior HelpLine can connect you with "
                "yours, and the Department on Aging&rsquo;s map tool shows which "
                "one serves an area. To be eligible, a person must be 60 or older, "
                "live in Illinois, be a U.S. citizen or an eligible non-citizen, "
                "have non-exempt assets of $17,500 or less (the home, car and "
                "personal furnishings are exempt), have an assessed need for "
                "long-term care, and apply for Medicaid and enroll if eligible. "
                '<a href="/guides/illinois-community-care-program/">The Community '
                "Care Program guide</a> covers the rest.</p>"
            ]),
            ("A hospital or rehab says discharge is soon", [
                "<p>If you think a parent on Medicare is being discharged from the "
                "hospital or from skilled nursing care too soon, there is a fast "
                "appeal with short deadlines. "
                '<a href="/guides/medicare-fast-appeal-hospital-rehab-discharge/">The '
                "fast appeal guide</a> gives the notices, the deadlines and whom "
                "to call. If rehab in a skilled nursing facility is next, "
                '<a href="/guides/nursing-homes-evanston/">nursing homes and '
                "short-term rehab in Evanston</a> explains what Medicare pays and "
                "how to check a facility.</p>"
            ]),
            ("A care facility is not treating your parent right", [
                "<p>Evanston has its own long-term care ombudsman, run by the "
                "City&rsquo;s Health and Human Services department. The City says "
                "it helps with questions about long-term care options and "
                "concerns about current or former residents of an Evanston nursing "
                "home. Call the Ombudsman Hotline, "
                '<a href="tel:+18474488696">847-448-8696</a>, or email '
                "ombudsman@cityofevanston.org. For a nursing home outside "
                "Evanston, the City says to call the same number and you will be "
                "referred to the ombudsman office for that area. "
                '<a href="/guides/illinois-care-facility-complaint/">How to file a '
                "complaint about an Illinois care facility</a> covers the state "
                "route.</p>"
            ]),
            ("You suspect dementia", [
                "<p>The City&rsquo;s Dementia Friendly Evanston Resources page "
                "lists local memory caf&eacute;s, adult day services and "
                "caregiver support groups, and gives the Senior Services "
                "division&rsquo;s email, aging@cityofevanston.org, for "
                "questions. A diagnosis is a doctor&rsquo;s question; the page is "
                "for what comes alongside it.</p>",
                "<p>If memory care may be needed later, "
                '<a href="/guides/illinois-memory-care-assisted-living/">what '
                "Illinois requires of memory care in assisted living</a> explains "
                "the state rules.</p>"
            ]),
            ("Where this fits with the rest of this site", [
                "<p>These offices answer the first questions. The slower one, "
                "what level of care your parent needs now, is what the free "
                '<a href="/">six-question assessment</a> on this site walks '
                "through. It asks for no name, no email and no phone number, and "
                "your answers never leave your device.</p>",
                "<p>Numbers and hours are as printed on each office&rsquo;s own "
                "page on 29 November 2026; offices can change them, so the "
                "sources below link to each page.</p>"
            ]),
        ],
        "after_section": {"Where this fits with the rest of this site": WHO_TO_CALL_SHEET + TOUR_ASK},
    },
    # ----------------------------------------------------------------------
    # Respite care in Evanston, 2026-11-29 (ESCG worker, task ACQ-256).
    # Local-intent page for 'respite care evanston il' (Google autocomplete,
    # 29 Nov 2026). Each route is read off the programme's own page that day;
    # the Caregiver Resource Center for Evanston Township is from the
    # Department on Aging's regional list. No provider is ranked; no price.
    # ----------------------------------------------------------------------
    {
        "slug": "evanston-respite-care",
        "bridge": ("A break for the caregiver can help for a while, but it does "
                   "not answer whether your parent now needs more care than one "
                   "family can give."),
        "reviewed": "2026-11-29",
        "title": "Respite Care in Evanston: Short Breaks for a Family Caregiver",
        "h1": "Respite care in Evanston: where a family caregiver can get a break",
        "desc": ("Respite for Evanston family caregivers: the state's local "
                 "Caregiver Resource Center, adult day, hospice and VA respite, "
                 "and the City's dementia programmes."),
        "intent": "local / caregiver relief",
        "answer": ("<strong>For a family caregiver in Evanston, the first call is "
                   "the local Caregiver Resource Center.</strong> The Illinois "
                   "Department on Aging lists North Shore Senior Center in Niles, "
                   "847-864-3721, as the resource center for Evanston and Niles "
                   "Townships; the Department says each center can help locate "
                   "adult day service for the older person and respite services "
                   "for the caregiver. Other routes depend on your parent: the "
                   "state&rsquo;s Community Care Program includes adult day "
                   "service; Medicare&rsquo;s hospice benefit can cover inpatient "
                   "respite care for someone in hospice; and VA respite is open to "
                   "enrolled veterans who meet its clinical criteria, where the "
                   "service is available (for respite from a community agency, "
                   "adult day health care center or nursing home, the veteran must "
                   "also meet VA&rsquo;s community care eligibility)."),
        "sources": srcs("idoa_crc2", "idoa_crc", "idoa_caregiver", "idoa_ccp",
                        "mhospice", "va_respite", "evanston_dementia",
                        "idoa_helpline"),
        "body": [
            ("Start with the Caregiver Resource Center", [
                "<p>The Illinois Family Caregiver Support Program is run by the "
                "Department on Aging with Area Agencies on Aging and local "
                "partners. One of its stated aims is to lead family caregivers to "
                "respite care so they can be temporarily relieved of caregiving. "
                "It is for an adult family member or another person giving "
                "unpaid care at home to an older person.</p>",
                "<p>For an Evanston address, the Department&rsquo;s list of "
                "Family and Caregiver Resource Centers gives North Shore Senior "
                "Center &ndash; Niles, 7900 N. Milwaukee Avenue, Niles, "
                '<a href="tel:+18478643721">847-864-3721</a>, for Evanston and '
                "Niles Townships. The Department says each center can help you "
                "locate adult day service, respite services, counseling and "
                "support groups, caregiver training and services that help an "
                "older person stay at home. For care during evenings or weekends, "
                "its caregiver page says to ask your local resource center about "
                "respite care.</p>",
                "<p>More on the programme itself is in "
                '<a href="/guides/illinois-family-caregiver-support-program/">the '
                "Illinois family caregiver support guide</a>.</p>"
            ]),
            ("Adult day service through the Community Care Program", [
                "<p>The state&rsquo;s Community Care Program describes adult day "
                "service as designed for older adults who cannot be home alone "
                "during the day, and says it provides respite for family "
                "caregivers, especially those who work outside the home. The "
                "programme has eligibility rules: age 60 or older, Illinois "
                "residence, U.S. citizenship or eligible non-citizen status, "
                "non-exempt assets of $17,500 or less, an assessed need for "
                "long-term care, and applying for Medicaid and enrolling if "
                "eligible; "
                '<a href="/guides/illinois-community-care-program/">the Community '
                "Care Program guide</a> covers them. The Senior HelpLine, "
                '<a href="tel:+18002528966">1-800-252-8966</a>, can connect you '
                "with the local care coordination unit that arranges it.</p>"
            ]),
            ("If your parent is in hospice", [
                "<p>Medicare.gov says that if the hospice team determines a "
                "patient needs short-term inpatient or respite care services that "
                "the team arranges, Medicare covers the stay in the facility. It "
                "describes inpatient respite care as short-term care to help give "
                "caregivers a rest, and says the person in hospice (here, your "
                "parent) may pay 5% of the Medicare-approved amount for it, with "
                "the copayment capped at the inpatient deductible amount. Ask the "
                "hospice team; "
                '<a href="/guides/medicare-hospice-benefit-explained/">the '
                "Medicare hospice guide</a> explains the benefit.</p>"
            ]),
            ("If your parent is a veteran", [
                "<p>VA says its Respite Care pays for care for a short time when "
                "family caregivers need a break. Home respite pays for someone to "
                "come to the veteran&rsquo;s home or for the veteran to attend an "
                "adult day health care program; nursing home respite, in a VA "
                "Community Living Center or a community nursing home, should be "
                "scheduled in advance. All enrolled veterans are eligible if they "
                "meet the clinical criteria and the service is available; services "
                "vary by location. If the respite is provided by a community "
                "agency, adult day health care center or nursing home, the veteran "
                "also needs to meet community care eligibility. A copay may be "
                "charged depending on service-connected disability status and "
                "financial information; VA says to contact the veteran&rsquo;s VA "
                "social worker or case manager to complete the Application for "
                "Extended Care Benefits (VA Form 10-10EC) to learn the amount. "
                '<a href="/guides/va-nursing-home-and-respite-care/">VA nursing '
                "home and respite care</a> has more.</p>"
            ]),
            ("If your parent has dementia", [
                "<p>The City of Evanston&rsquo;s Dementia Friendly Evanston "
                "Resources page lists two adult day programmes, caregiver and family "
                "support groups, a weekly virtual memory caf&eacute; on Thursday "
                "afternoons and a monthly in-person memory caf&eacute; at the "
                "Robert Crown Community Center. For a parent with dementia on "
                "Original Medicare, "
                '<a href="/guides/medicare-guide-model-dementia-care/">Medicare&rsquo;s '
                "GUIDE dementia programme</a> can include some respite for "
                "eligible families.</p>"
            ]),
            ("Where this fits with the rest of this site", [
                "<p>Respite is for keeping care at home going. If it is becoming "
                "hard to keep going at all, the free "
                '<a href="/">six-question assessment</a> on this site walks '
                "through which level of care fits now. It asks for no name, no "
                "email and no phone number, and your answers never leave your "
                "device. For the other public offices in Evanston, see "
                '<a href="/guides/evanston-who-to-call/">who to call in Evanston '
                "when an older parent needs help</a>.</p>",
                "<p>Numbers and details are as printed on each programme&rsquo;s "
                "own page on 29 November 2026. This page does not rate or "
                "recommend any provider.</p>"
            ]),
        ],
        "after_section": {"Where this fits with the rest of this site": TOUR_ASK},
    },
    {
        "slug": "parent-keeps-falling-at-home-illinois",
        "bridge": ("Knowing what Medicare pays for after a fall is a different "
                   "question from knowing whether your parent can still live "
                   "safely with the help they have now."),
        "reviewed": "2026-11-29",
        "title": "My Parent Keeps Falling at Home: Next Steps in Illinois",
        "h1": "My parent keeps falling at home. What does Medicare pay for after a fall, and where do we get help in Illinois?",
        "desc": ("After a parent&rsquo;s fall: what Medicare covers (ambulance, rehab, "
                 "physical therapy, walkers), the 3-day hospital rule, and "
                 "Illinois help for falls at home."),
        "intent": "elderly parent falling at home — Medicare coverage after a fall and Illinois help",
        "answer": ("<strong>Medicare helps pay for the medical care that follows "
                   "a fall &mdash; the ambulance in an emergency, hospital and "
                   "rehabilitation care, physical therapy and equipment such as a "
                   "walker &mdash; but not for someone to be with your parent "
                   "around the clock.</strong> Medicare.gov lists "
                   "&ldquo;24-hour-a-day care at your home&rdquo; among the things "
                   "Medicare doesn&rsquo;t pay for under home health. One rule "
                   "catches many families after a fall: under Original Medicare, a "
                   "stay in a skilled nursing facility for rehab is covered only "
                   "after &ldquo;a prior medically necessary inpatient hospital stay "
                   "of at least 3 days in a row,&rdquo; and &ldquo;Time you spend "
                   "at the hospital under observation or in the emergency room "
                   "before you're admitted doesn't count toward the 3-day "
                   "qualifying inpatient hospital stay, even if you're there "
                   "overnight.&rdquo; For help preventing the next fall, the "
                   "Illinois Department on Aging says families can contact their "
                   "local Area Agency on Aging or the statewide Senior HelpLine at "
                   "1-800-252-8966."),
        "sources": srcs("mambulance", "msnf", "mappeal_status_change",
                        "mappeal_status_past", "mirf", "mpt", "mhha",
                        "mdme_walkers", "mdme_canes", "medicare_awv",
                        "cms_awv_hcp", "idoa_falls_2022", "idoa_ccp",
                        "idoa_ehrs_2023"),
        "body": [
            ("Right after a fall: the ambulance and the hospital", [
                "<p>Medicare.gov says &ldquo;Part B covers ground ambulance "
                "transportation when traveling in any other vehicle could "
                "endanger your health,&rdquo; to the nearest facility able to "
                "give the care needed. Under Original Medicare, when a "
                "non-emergency ambulance ride may not be covered, the ambulance "
                "company must give your parent a notice called an "
                "&ldquo;Advance Beneficiary Notice of Noncoverage (ABN)&rdquo; "
                "first; Medicare.gov&rsquo;s ambulance page does not cover "
                "Medicare Advantage Plans, so if your parent is in one, check "
                "with the plan.</p>",
                "<p>At the hospital, ask one question early and write the answer "
                "down: <em>is my parent an inpatient, or here under observation?</em> "
                "It decides what Medicare pays for next. Under Original Medicare, "
                "skilled nursing facility (SNF) care is covered only after a "
                "qualifying inpatient stay of at least three days in a row, "
                "counted from the day your parent was admitted as an inpatient "
                "and not counting the day they leave. For that Original Medicare "
                "rule, Medicare.gov is explicit that &ldquo;Time you spend at the hospital under observation or "
                "in the emergency room before you're admitted doesn't count "
                "toward the 3-day qualifying inpatient hospital stay, even if "
                "you're there overnight.&rdquo;</p>",
                "<p>The rule has exceptions that depend on how your parent gets "
                "Medicare. The same page says a 3-day stay may not be needed if "
                "your parent&rsquo;s doctor is in an Accountable Care "
                "Organization approved for a 3-day rule waiver, and that "
                "&ldquo;Medicare Advantage Plans may also waive the 3-day minimum "
                "inpatient hospital stay. Contact your plan for more "
                "information.&rdquo; If there was no qualifying stay, Medicare.gov "
                "suggests asking whether care can be given in another setting, "
                "such as home health care, or whether Medicaid or veterans&rsquo; "
                "benefits can cover SNF care. If your parent is in a Medicare "
                "Advantage Plan, the same page says the plan may charge "
                "copayments during the first 20 days of a SNF stay; check with "
                "the plan.</p>",
                "<p>Two more points matter when falls repeat. First, if your "
                "parent was admitted as an inpatient and the hospital then "
                "changed the status to &ldquo;outpatient getting observation "
                "services,&rdquo; Medicare.gov&rsquo;s Original Medicare appeal "
                "pages say that for a hospital stay on or after 14 February 2025 "
                "your parent has the right to ask for a fast appeal, and should "
                "get a Medicare Change of Status Notice (CMS-10868) before leaving "
                "the hospital (ask for it if it does not come). Medicare.gov adds: "
                "&ldquo;If possible, it’s best to file an appeal while "
                "you’re still in the hospital.&rdquo; The same page says your "
                "parent can still ask for an appeal after leaving the hospital by "
                "following the instructions on the notice, and if the notice "
                "cannot be found, by contacting the local Beneficiary and Family "
                "Centered Care Quality Improvement Organization (BFCC-QIO). For an "
                "earlier stay (an "
                "inpatient admission between 1 January 2009 and 13 February 2025), "
                "the period for filing these appeals ended on 2 January 2026, and "
                "a late request is denied unless good cause for filing late is "
                "shown; that Medicare.gov page explains what counts as good cause "
                "and how to file a late request. These pages are for Original Medicare; if your parent is "
                "in a Medicare Advantage Plan, check with the plan. Second, under "
                "Original Medicare, a parent who leaves a "
                "SNF and goes back into the same or another SNF within 30 days "
                "does not need another 3-day qualifying hospital stay; if the "
                "break in skilled care lasts more than 30 days, a new 3-day "
                "hospital stay is needed to qualify for more SNF care.</p>",
                "<p>If the hospital is pressing for a discharge you think is "
                "unsafe or too early, see "
                '<a href="/guides/medicare-fast-appeal-hospital-rehab-discharge/">'
                "how to ask Medicare for a fast appeal</a> and "
                '<a href="/guides/hospital-discharge-not-safe-to-go-home/">'
                "Hospital discharge when your parent can&rsquo;t safely go "
                "home</a>.</p>",
            ]),
            ("Rehab after a serious fall", [
                "<p>There are two kinds of inpatient rehab, with different "
                "rules. A skilled nursing facility stay (above) needs the "
                "qualifying hospital stay under Original Medicare, and your "
                "parent must enter the SNF &ldquo;within a short time (generally "
                "30 days) of leaving the hospital.&rdquo; An inpatient "
                "rehabilitation facility or unit is for more intensive therapy: "
                "Medicare.gov says &ldquo;Your health care provider must certify "
                "that you have a medical condition requiring intensive "
                "rehabilitation, continued medical supervision, and coordinated "
                "care from your providers.&rdquo; Part A covers that care; under "
                "Original Medicare what your parent pays depends on the number of "
                "days in the benefit period, and Medicare.gov publishes the 2026 "
                "amounts on that page. That page does not give a Medicare "
                "Advantage Plan&rsquo;s costs; if your parent is in one, check "
                "with the plan.</p>",
            ]),
            ("Back at home: therapy, home health and equipment", [
                "<p><strong>Outpatient physical therapy.</strong> Part B helps pay "
                "for medically necessary outpatient physical therapy when a doctor "
                "or other provider certifies your parent needs it; under Original "
                "Medicare, after the Part B deductible your parent pays 20% of the "
                "Medicare-approved amount; the page does not give a Medicare "
                "Advantage Plan&rsquo;s costs, so if your parent is in one, check "
                "with the plan. Medicare.gov says &ldquo;There's no limit on how much "
                "Medicare pays for your medically necessary outpatient therapy "
                "services in one calendar year.&rdquo;</p>",
                "<p><strong>Home health, if your parent is homebound.</strong> "
                "Medicare covers part-time or intermittent skilled care and "
                "therapy at home for someone who is &ldquo;homebound.&rdquo; One "
                "of the two conditions reads: &ldquo;Leaving your home isn't "
                "recommended because of your condition or you have trouble "
                "leaving your home without help (like using a cane, wheelchair, "
                "walker, or crutches; special transportation; or help from "
                "another person) because of an illness or injury.&rdquo; The "
                "other is that your parent is normally unable to leave home and "
                "leaving takes a lot of effort. A doctor or other provider must "
                "see your parent in person and order the care, and a "
                "Medicare-certified home health agency must provide it. Under "
                "Original Medicare, Medicare.gov says &ldquo;You pay nothing for "
                "covered home health services,&rdquo; apart from 20% of the "
                "Medicare-approved amount for covered medical equipment after the "
                "Part B deductible. Because your parent is in Illinois, note that "
                "Medicare.gov says people who get services from a home health "
                "agency in Illinois (and four other states) may be affected by a "
                "Medicare demonstration program; the page says the "
                "home health benefit itself has not changed. Our "
                '<a href="/guides/medicare-home-health-care/">Medicare home '
                "health guide</a> covers the details.</p>",
                "<p><strong>A walker or cane.</strong> Medicare.gov says &ldquo;Part "
                "B covers medically necessary DME if your doctor or other health "
                "care provider orders it for use in your home,&rdquo; and that "
                "&ldquo;Medicare will only pay for DME items if you get them from "
                "suppliers who are enrolled in Medicare.&rdquo; Under Original "
                "Medicare, after the Part B deductible your parent pays 20% of the "
                "Medicare-approved amount if the supplier accepts assignment; the "
                "walker and cane pages do not give a Medicare Advantage "
                "Plan&rsquo;s costs, so if your parent is in one, check with the "
                "plan. See "
                '<a href="/guides/medicare-durable-medical-equipment-coverage/">'
                "what Medicare pays for medical equipment at home</a>.</p>",
                "<p><strong>What Medicare home health does not pay for.</strong> "
                "Medicare.gov lists &ldquo;24-hour-a-day care at your home&rdquo; "
                "and &ldquo;Custodial or personal care that helps you with daily "
                "living activities (like bathing, dressing, or using the "
                "bathroom), when this is the only care you need.&rdquo; If your "
                "parent has a Medicare Advantage Plan or another Medicare health "
                "plan, the same page says to check with the plan for more "
                "information about its home health benefits.</p>",
            ]),
            ("Ask for a falls review at the yearly Wellness visit", [
                "<p>Medicare Part B covers a yearly &ldquo;Wellness&rdquo; visit "
                "once every 12 months; under Original Medicare your parent pays "
                "nothing for it if the provider accepts assignment, though "
                "coinsurance and the Part B deductible may apply to additional "
                "tests or services at the same visit. If your parent has a "
                "Medicare Advantage Plan, check the plan&rsquo;s costs. "
                "Medicare.gov describes it as "
                "&ldquo;a conversation-based visit with your doctor or other "
                "health care provider to create a prevention plan.&rdquo; "
                "CMS&rsquo;s guidance to doctors tells them, at a first annual "
                "wellness visit, to &ldquo;Review the patient&rsquo;s functional "
                "ability and level of safety,&rdquo; with fall risk and home and "
                "community safety among the things to review at a minimum; at "
                "later yearly visits, the health risk assessment still asks about "
                "&ldquo;physical ambulation (including balance or fall "
                "risks)&rdquo; and home safety, and &ldquo;Fall prevention&rdquo; "
                "is among the referrals the prevention plan can include. If your parent has "
                "fallen, say so when booking, and ask that the falls be part of "
                "the prevention plan. Medicare.gov also notes that if your parent "
                "has specific concerns, a separate appointment keeps the Wellness "
                "visit focused on prevention.</p>",
            ]),
            ("Help in Illinois when falls keep happening", [
                "<p>The Illinois Department on Aging (IDoA) is clear that repeated "
                "falls are not something to accept. In a 2022 release its then "
                "director said &ldquo;falling is not a normal part of aging,&rdquo; "
                "and the release says that &ldquo;For additional resources to "
                "prevent falls, individuals can contact their local Area Agency "
                "on Aging or Illinois' statewide Senior HelpLine at "
                "1-800-252-8966.&rdquo;</p>",
                "<p><strong>An emergency button through the Community Care "
                "Program.</strong> IDoA&rsquo;s Community Care Program includes "
                "an Emergency Home Response Service: &ldquo;Emergency Home "
                "Response Service (EHRS) is a 24-hour emergency communication "
                "link to assistance outside the home for older adults with "
                "documented health and safety needs and mobility "
                "limitations.&rdquo; In September 2023 IDoA announced that people "
                "enrolled in it would get the &ldquo;option to add fall detection "
                "technology, GPS monitoring, or both features to their medical "
                "alert device.&rdquo; The release says people seeking the service "
                "can call the Senior HelpLine at 1-800-252-8966 about enrolling, "
                "and that people already enrolled should contact their Care "
                "Coordinator with questions about the new fall-detection and GPS "
                "options. The program has eligibility rules, including "
                "non-exempt assets of $17,500 or less, an assessed need for "
                "long-term care, and applying for Medicaid; the same program also "
                "provides in-home help with household and personal care tasks. "
                "See our "
                '<a href="/guides/illinois-community-care-program/">guide to the '
                "Illinois Community Care Program</a> for how to apply.</p>",
            ]),
            ("When the falls mean it is time to compare more support", [
                "<p>The gap families meet after the second or third fall is "
                "usually not medical care but supervision and everyday help, "
                "which Medicare&rsquo;s home health benefit does not provide on "
                "its own. That leaves a real choice: more help at home (paid "
                "privately, through the Community Care Program if your parent "
                "qualifies, or from family), or a move to a setting where help "
                "is on hand. "
                '<a href="/guides/home-care-or-assisted-living-illinois/">Home '
                "care or assisted living?</a> lays out that comparison, and "
                '<a href="/guides/levels-of-senior-care-explained/">the levels of '
                "senior care</a> explains what each setting provides.</p>",
                "<p>If you are not sure which of those fits your parent, the free "
                '<a href="/">six-question assessment</a> on this site walks '
                "through that question. It asks for no name, no email and no "
                "phone number, and your answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-nursing-home-bed-hold-hospitalization",
        "bridge": ("Getting your parent&rsquo;s bed back after a hospital stay is a "
                   "different question from knowing whether this nursing home is "
                   "still the right level of care for them going forward."),
        "reviewed": "2026-11-29",
        "title": "If Your Parent in a Nursing Home Goes to the Hospital",
        "h1": "My parent is in a nursing home and went to the hospital. Will they hold the bed, who pays, and do they have to take my parent back?",
        "desc": ("What federal nursing home rules and Illinois Medicaid policy say "
                 "about holding a bed during a hospital stay, who pays, and your "
                 "parent&rsquo;s right to come back."),
        "intent": "nursing home resident hospitalized — bed-hold and readmission rights",
        "answer": ("<strong>Federal rules require every nursing home certified "
                   "for Medicare or Medicaid to give your parent (and you, if you "
                   "are their representative) written notice of its bed-hold "
                   "policy, both before and at the time of any hospital transfer. "
                   "Whether or not anyone pays to hold the bed, a resident who still "
                   "needs the facility&rsquo;s care and is eligible for Medicare "
                   "skilled nursing or Medicaid nursing facility services has a "
                   "right to come back.</strong> CMS&rsquo;s "
                   "guidance to nursing home surveyors says facilities &ldquo;must "
                   "provide written information about these policies to residents "
                   "prior to and upon transfer for such absences,&rdquo; and that "
                   "&ldquo;This information must be provided to all facility "
                   "residents, regardless of their payment source.&rdquo; For a "
                   "resident whose skilled nursing facility stay is covered by "
                   "Medicare, CMS says &ldquo;Medicare will not pay to hold the "
                   "bed&rdquo;; CMS&rsquo;s guidance does not address Medicare "
                   "Advantage plans, so a parent in one should ask the plan. A 2012 notice from the Illinois Department of "
                   "Healthcare and Family Services (HFS) says Illinois stopped "
                   "paying Medicaid bed-hold (bed reserve) payments for all nursing "
                   "facility residents, effective 1 July 2012 under the SMART Act, and "
                   "that the Nursing Home Care Act &ldquo;still requires a nursing "
                   "facility to hold a bed for a maximum of ten days when a "
                   "resident is hospitalized.&rdquo; Either way, federal rule says "
                   "a resident who still needs the facility&rsquo;s services and "
                   "is eligible for Medicare or Medicaid nursing facility care "
                   "must get the first available bed &mdash; for a Medicaid-eligible "
                   "resident, CMS&rsquo;s guidance says this applies &ldquo;even if the residents have "
                   "outstanding Medicaid balances.&rdquo;"),
        "sources": srcs("cms_appendix_pp_232", "hfs_bedreserve_2012", "idoa_ombudsman"),
        "body": [
            ("The facility must give you written notice of its bed-hold policy", [
                "<p>CMS&rsquo;s guidance to surveyors on 42 CFR 483.15(d) says "
                "that &ldquo;Before a nursing facility transfers a resident to a "
                "hospital or the resident goes on therapeutic leave, the nursing "
                "facility must provide written information to the resident or "
                "resident representative&rdquo; specifying the duration of the "
                "state&rsquo;s bed-hold policy, if any; the state&rsquo;s reserve "
                "bed payment policy, if any; and the facility&rsquo;s own "
                "bed-hold policies. &ldquo;At the time of transfer&rdquo; for a "
                "hospitalization or therapeutic leave, the facility must give a "
                "second written notice repeating the duration of that policy.</p>",
                "<p>CMS&rsquo;s guidance explains why there are two notices: "
                "&ldquo;The first notice could be given well in advance of any "
                "transfer, i.e., information provided in the admission "
                "packet,&rdquo; and it must be reissued if the state&rsquo;s or "
                "the facility&rsquo;s bed-hold policy changes. &ldquo;The second "
                "notice must be provided to the resident, and if applicable the "
                "resident&rsquo;s representative, at the time of transfer, or in "
                "cases of emergency transfer, within 24 hours.&rdquo;</p>",
                "<p>This duty does not depend on how your parent&rsquo;s stay is "
                "paid for. The guidance is explicit: &ldquo;This information must "
                "be provided to all facility residents, regardless of their "
                "payment source.&rdquo; If the facility never gave you either "
                "notice, that written notice &mdash; not this article &mdash; is "
                "where the exact number of days currently in force is supposed to "
                "come from; ask for a copy.</p>",
            ]),
            ("Who pays while the bed is held", [
                "<p>Start with Medicare: CMS&rsquo;s guidance states plainly, "
                "&ldquo;When a resident residing in a skilled nursing facility "
                "under Medicare is hospitalized or takes therapeutic leave, "
                "Medicare will not pay to hold the bed. Facility policies may "
                "allow the resident to pay privately to hold his or her "
                "bed.&rdquo; CMS&rsquo;s guidance does not address Medicare "
                "Advantage plans, so a parent in one should ask the plan.</p>",
                "<p>Medicaid is different state by state. Federal rule does not "
                "make a state pay for it: &ldquo;federal regulations do not "
                "require states to pay nursing facilities for holding beds while "
                "the resident is away from the facility. In general, the State "
                "plan sets the length of time, if any, that the state will pay "
                "the facility for holding a bed for a Medicaid-eligible "
                "resident.&rdquo;</p>",
                "<p>For Illinois, the HFS notice is specific: under the SMART Act "
                "(Public Act 97-0689), &ldquo;effective 7/1/2012 payment for bed "
                "reserve has been discontinued for all residents of nursing "
                "facilities (skilled nursing facilities and intermediate care "
                "facilities) and Institutions for Mental Diseases.&rdquo; That is "
                "the most recent HFS statement on this point found for this "
                "guide, and it is fourteen years old, so treat it as history "
                "rather than a guarantee that nothing since has changed; the "
                "facility&rsquo;s own written notice, which federal law requires "
                "it to give you, is the place to confirm today&rsquo;s policy.</p>",
                "<p>Whether you can pay to hold the bed longer depends on the "
                "facility: CMS&rsquo;s guidance says &ldquo;Facility policies may "
                "allow the resident to pay privately to hold his or her "
                "bed,&rdquo; and that &ldquo;Bed-hold for days of absence in excess of "
                "the State&rsquo;s bed-hold limit is considered a non-covered "
                "service which means that the resident could use his/her own "
                "income to pay for the bed-hold.&rdquo; For an Illinois Medicaid "
                "resident, though, HFS says that &ldquo;holding a bed in a facility "
                "while a resident is temporarily absent is not a medical "
                "service&rdquo; and that &ldquo;resident income cannot be used as "
                "an allowable medical expense,&rdquo; so ask the facility and the "
                "caseworker before agreeing to pay. If your parent does not pay to "
                "hold the bed, CMS&rsquo;s guidance says &ldquo;the resident will "
                "be permitted to return to the next available bed,&rdquo; which "
                "may not be the same bed, as long as your parent still needs the "
                "facility&rsquo;s care and is eligible for Medicare skilled "
                "nursing or Medicaid nursing facility services (see below).</p>",
            ]),
            ("Illinois&rsquo;s 2012 notice says the facility must still hold the bed for up to 10 days", [
                "<p>Apart from who gets reimbursed, the 2012 HFS notice says Illinois "
                "law requires the facility itself to keep a bed open: &ldquo;The "
                "Nursing Home Care Act still requires a nursing facility to hold "
                "a bed for a maximum of ten days when a resident is "
                "hospitalized. The facility must hold a bed (not necessarily "
                "that specific bed) for up to 10 days during a "
                "hospitalization.&rdquo;</p>",
                "<p>Past that point, the notice says the facility is off the "
                "hook for holding a specific bed, but your parent does not lose "
                "their place: &ldquo;On the 11th day there is no requirement to "
                "hold a bed but the resident is still a resident and should "
                "receive the next available bed when they are ready to return "
                "even if there is a waiting list.&rdquo; The notice draws the "
                "same line for a non-hospital absence: &ldquo;There is no "
                "requirement under the Nursing Home Care Act to hold a bed for "
                "ten days during a therapeutic home visit. However the client is "
                "still considered a resident and must be given the next "
                "available bed when they are ready to return even if there is a "
                "waiting list.&rdquo;</p>",
            ]),
            ("After the hold period ends, your parent still has the right to come back", [
                "<p>CMS&rsquo;s guidance on 42 CFR 483.15(e)(1) spells out "
                "the readmission right in plain terms: a resident &ldquo;whose "
                "hospitalization or therapeutic leave exceeds the bed-hold period "
                "under the State plan, returns to the facility to their previous "
                "room if available or immediately upon the first availability of "
                "a bed in a semi-private room if the resident&mdash; (A) Requires "
                "the services provided by the facility; and (B) Is eligible for "
                "Medicare skilled nursing facility services or Medicaid nursing "
                "facility services.&rdquo;</p>",
                "<p>For a Medicaid-eligible resident, an unpaid Medicaid balance "
                "does not change that. CMS&rsquo;s guidance says: "
                "&ldquo;Medicaid-eligible residents must be permitted to return "
                "to the first available bed even if the residents have "
                "outstanding Medicaid balances.&rdquo; Other unpaid bills can be a "
                "lawful ground for discharge (see below), but only with proper "
                "notice. CMS&rsquo;s guidance says the facility&rsquo;s bed-hold "
                "and return policies &ldquo;apply to all residents, regardless of "
                "their payment source,&rdquo; but the right to the first available "
                "bed after the hold period belongs to a resident who still needs "
                "the facility&rsquo;s services and is eligible for Medicare "
                "skilled nursing facility or Medicaid nursing facility "
                "services.</p>",
            ]),
            ("When a facility can lawfully say no — and what has to happen first", [
                "<p>Refusing to let your parent return is not a free choice for "
                "the facility. CMS&rsquo;s guidance is direct: &ldquo;Not "
                "permitting a resident to return following hospitalization or "
                "therapeutic leave constitutes a discharge and requires a facility "
                "to meet the requirements as outlined in "
                "§483.15(c)(1)(ii).&rdquo; The federal regulation, 42 CFR "
                "483.15(c)(1)(i), allows a discharge only when one of six things "
                "is true: the move is "
                "&ldquo;necessary for the resident&rsquo;s welfare and the "
                "resident&rsquo;s needs cannot be met in the facility&rdquo;; your "
                "parent&rsquo;s &ldquo;health has improved sufficiently so the "
                "resident no longer needs the services provided by the "
                "facility&rdquo;; your parent&rsquo;s &ldquo;clinical or "
                "behavioral status&rdquo; endangers &ldquo;the safety&rdquo; or "
                "&ldquo;the health of individuals in the facility&rdquo;; your "
                "parent &ldquo;has failed, after reasonable and appropriate "
                "notice, to pay&rdquo; for the stay; or &ldquo;the facility "
                "ceases to operate.&rdquo;</p>",
                "<p>A refusal to readmit has to follow the same notice rules as "
                "any other discharge. CMS&rsquo;s guidance on timing says the "
                "written notice &ldquo;must be made by the facility at least 30 "
                "days before the resident is transferred or discharged,&rdquo; "
                "except when safety or health is endangered, your parent&rsquo;s "
                "health has improved enough to allow a more immediate move, an "
                "immediate move is required by your parent&rsquo;s own medical "
                "needs, or &ldquo;a resident has not resided in the facility "
                "for 30 days&rdquo; &mdash; in those "
                "cases notice is due &ldquo;as soon as practicable.&rdquo; The "
                "notice must name the reason, the effective date, where your "
                "parent is being sent, your appeal rights, and &ldquo;the name, "
                "address&hellip; and telephone number of the Office of the State "
                "Long-Term Care Ombudsman,&rdquo; and the facility must send the "
                "Ombudsman&rsquo;s office a copy.</p>",
                "<p>If you appeal, the facility cannot act while the appeal is "
                "pending: &ldquo;The facility may not transfer or discharge the "
                "resident while the appeal is pending&hellip; unless the failure "
                "to discharge or transfer would endanger the health or safety of "
                "the resident or other individuals in the facility. The facility "
                "must document the danger that failure to transfer or discharge "
                "would pose.&rdquo; CMS&rsquo;s current guidance on the readmission "
                "right puts it this way: &ldquo;If the resident chooses to appeal "
                "the discharge, the facility must allow the resident to return to "
                "his or her room or an available bed in the nursing home during "
                "the appeal process, unless there is documented evidence that the "
                "resident’s return would endanger the health or safety of the "
                "resident or other individuals in the facility.&rdquo;</p>",
                "<p>A hospital trip in an emergency is not a discharge. CMS&rsquo;s "
                "current guidance says: &ldquo;When residents are sent emergently "
                "to an acute care setting, these scenarios are considered "
                "transfers, NOT discharges, because the resident’s return is "
                "generally expected.&rdquo; If the facility then wants to refuse "
                "your parent&rsquo;s return, it must have evidence that your "
                "parent&rsquo;s condition &ldquo;at the time the resident seeks to "
                "return to the facility (not at the time the resident was "
                "transferred for acute care)&rdquo; meets one of the first four "
                "grounds above (welfare, improved health, danger to safety, or "
                "danger to others&rsquo; health).</p>",
            ]),
            ("Who to call if the facility will not cooperate", [
                "<p>The Illinois Department on Aging describes its Long-Term "
                "Care Ombudsman Program as a &ldquo;resident-directed advocacy "
                "program that protects and improves the quality of life for "
                "residents&rdquo; in long-term care settings, mandated by federal "
                "and state law, and says ombudsmen &ldquo;work to resolve "
                "problems of individual residents.&rdquo; The service is free. "
                "Reach it through the Senior HelpLine at 1-800-252-8966 (711 "
                "TRS) or by email at Aging.SLTCOProgram@illinois.gov, or ask for "
                "the regional Long-Term Care Ombudsman Program in your area. Family "
                "members can call, but the program follows your parent&rsquo;s "
                "wishes: &ldquo;Ombudsman work is directed by the "
                "resident.&rdquo;</p>",
                "<p>Ask the facility itself for its written bed-hold notice to "
                "learn what it charges or requires; call the ombudsman for help "
                "with facility rules or if the facility will not readmit your "
                "parent after a hospital stay. For how your parent&rsquo;s rights work more "
                "broadly, see "
                '<a href="/guides/illinois-nursing-home-resident-rights/">What '
                "rights does your parent have in a care facility?</a>; for "
                "reporting a problem at the facility itself, see "
                '<a href="/guides/illinois-care-facility-complaint/">How to '
                "report a problem at an Illinois care facility</a>. For what "
                "happens on the hospital side of the same stay, see "
                '<a href="/guides/hospital-discharge-not-safe-to-go-home/">'
                "Hospital discharge when your parent can&rsquo;t safely go "
                "home</a>.</p>",
            ]),
            ("Where this fits with the rest of this site", [
                "<p>A bed-hold question is usually a short-term crisis inside a "
                "longer-running one: whether a nursing home is still the right "
                "setting for your parent at all. If you are still working out "
                "what level of care your parent needs, the free "
                '<a href="/">six-question assessment</a> on this site walks '
                "through that question. It asks for no name, no email and no "
                "phone number, and your answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "dementia-evaluation-parent-illinois",
        "bridge": ("Finding out what is behind the changes in your parent is a "
                   "different question from knowing what kind of help or setting "
                   "they need now."),
        "reviewed": "2026-12-01",
        "listed": "2026-11-29",
        "title": "Getting a Parent Evaluated for Dementia in Illinois",
        "h1": "How do we get our parent evaluated for dementia near Evanston?",
        "desc": ("The Medicare visits that check memory and their cost, why "
                 "Illinois says to see a provider first, and the regional "
                 "Alzheimer&rsquo;s centres serving Cook County."),
        "intent": "getting a dementia evaluation for a parent",
        "answer": ("<strong>Start with your parent&rsquo;s own doctor, and ask for "
                   "an appointment about the memory changes.</strong> For a parent "
                   "with Medicare Part B, Medicare.gov says &ldquo;Part B covers a "
                   "separate visit with a health care provider to fully review your "
                   "cognitive function, establish or confirm a diagnosis like "
                   "dementia or Alzheimer&rsquo;s disease, and develop a care "
                   "plan.&rdquo; The provider can refer your parent to a specialist. "
                   "Illinois also has a network of Regional Alzheimer&rsquo;s Disease "
                   "Assistance Centers, which the Illinois Department of Public Health "
                   "describes as &ldquo;the top tier of dementia care providing "
                   "diagnostic evaluation, treatment, referral and research.&rdquo; "
                   "The state&rsquo;s Alzheimer&rsquo;s Disease Plan says the "
                   "Northwestern and Rush centres, both in Chicago, serve the Chicago "
                   "metropolitan area, which includes Cook County."),
        "sources": srcs("medicare_cog", "medicare_awv", "idoa_alz_dementia",
                        "idph_alz_programs", "idph_alz_plan", "evanston_dementia"),
        "body": [
            ("Why a provider should look first, even if you feel sure", [
                "<p>The Illinois Department on Aging says: &ldquo;If you suspect a "
                "loved one is living with dementia, early diagnosis can provide an "
                "opportunity for early interventions and care and allow the "
                "individual to participate in the decision-making process.&rdquo; "
                "The same page explains why a family should not draw its own "
                "conclusion: &ldquo;Always seek the counsel of a healthcare provider, "
                "since some conditions presenting as dementia are reversible, such "
                "as: infections and immune disorders, diet, chemical imbalances, "
                "mismanagement of medicines and/or drug interactions, alcohol abuse, "
                "depression, toxins, carbon monoxide, isolation/sensory "
                "deprivation.&rdquo;</p>",
                "<p>It also says what a diagnosis rests on: &ldquo;A diagnosis of "
                "dementia requires impairment in two (2) or more core mental "
                "functions: memory, language skills, visual perception, ability to "
                "focus and pay attention, ability to reason and solve "
                "problems.&rdquo; Only a clinician can make that judgement. What a "
                "family can do is write down what it has seen and when, and bring "
                'that to the appointment; <a href="/guides/noticed-changes-in-parent-holiday-visit/">the '
                "guide to changes noticed during a visit</a> covers those first "
                "notes and the first call.</p>",
            ]),
            ("Step one: the Medicare visits that check memory", [
                "<p>The two Medicare.gov pages below describe Medicare Part B. They "
                "do not say what a Medicare Advantage plan charges or whether it "
                "needs a referral, so a parent in one of those plans should ask the "
                "plan before booking. In Illinois, the state&rsquo;s Alzheimer&rsquo;s "
                "Disease Plan describes the Senior Health Insurance Program as "
                "&ldquo;a free counseling service that answers questions regarding "
                "Medicare, Medicare supplemental insurance, Medicare advantage "
                "plans&rdquo; and other coverage questions.</p>",
                "<p><strong>The yearly &ldquo;Wellness&rdquo; visit.</strong> Part B "
                "covers it once every 12 months, but Medicare.gov says: &ldquo;Your "
                "first yearly &ldquo;Wellness&rdquo; visit can&rsquo;t take place within "
                "12 months of your Part B enrollment or your &ldquo;Welcome to "
                "Medicare&rdquo; preventive visit.&rdquo; During it the provider will "
                "&ldquo;Perform a cognitive assessment to look for signs of dementia, "
                "including Alzheimer&rsquo;s disease.&rdquo; On cost, Medicare.gov "
                "says: &ldquo;You pay nothing if your provider accepts "
                "assignment.&rdquo; Coinsurance and the Part B deductible may apply "
                "to additional tests or services in the same visit that the "
                "preventive benefit does not cover. The page also says: &ldquo;If "
                "you have specific concerns about your health, you should schedule a "
                "separate appointment to discuss those&rdquo;. Memory changes the "
                "family has noticed are a specific concern, so ask for that "
                "appointment rather than waiting for the yearly visit.</p>",
                "<p><strong>The separate cognitive assessment visit.</strong> The "
                "Wellness visit page says that if the provider thinks there may be "
                "cognitive impairment, &ldquo;Medicare covers a separate visit to do "
                "a more thorough review of your cognitive function and check for "
                "conditions like dementia, depression, anxiety, or delirium.&rdquo; "
                "Medicare.gov&rsquo;s page on that visit lists what the provider may "
                "do, including: &ldquo;Create a care plan to help address and manage "
                "your symptoms.&rdquo;, &ldquo;Help you develop or update your "
                "advance care plan.&rdquo; and &ldquo;Refer you to a specialist, if "
                "needed.&rdquo; On cost it says: &ldquo;After you meet the Part B "
                "deductible, you pay 20% of the Medicare-approved amount.&rdquo; That "
                "page sets out no waiting period after a parent joins Part B, and it "
                "adds: &ldquo;Your provider might also give you a cognitive "
                "assessment to look for signs of dementia when you go for other "
                "visits, including your yearly preventive &ldquo;Wellness&rdquo; "
                "visit.&rdquo;</p>",
                "<p>You can go with your parent. The same page says: &ldquo;When you "
                "have an assessment, you can bring someone with you (like a spouse, "
                "friend, or caregiver) to help listen to information and answer "
                "questions.&rdquo;</p>",
                "<p>For a parent on Illinois Medicaid, the state&rsquo;s "
                "Alzheimer&rsquo;s Disease Plan for 2026&ndash;2029 says: "
                "&ldquo;Medicaid coverage for the Alzheimer&rsquo;s diagnosis and "
                "care planning billing code CPT 99483 was also enacted legislatively "
                "in 2023 (P.A. 103-0102).&rdquo; Ask the provider whether that "
                "service is what they will bill.</p>",
            ]),
            ("Step two, if needed: a regional Alzheimer&rsquo;s centre", [
                "<p>The Illinois Department of Public Health oversees three Regional "
                "Alzheimer&rsquo;s Disease Assistance Centers, and says an ADA center "
                "&ldquo;is considered the top tier of dementia care providing "
                "diagnostic evaluation, treatment, referral and research.&rdquo; It "
                "adds: &ldquo;ADA centers are staffed by a network of physicians, "
                "medical specialists, social workers, educational specialists and "
                "research scientists with expertise in dementia care and "
                "research.&rdquo;</p>",
                "<p>Two of the three are in Chicago. The state&rsquo;s "
                "Alzheimer&rsquo;s Disease Plan for 2026&ndash;2029 lists the "
                "Northwestern Alzheimer&rsquo;s Disease Assistance Center for Northern "
                "Illinois at Northwestern University Feinberg School of Medicine, and "
                "the Rush Alzheimer&rsquo;s Disease Center for Northern Illinois at "
                "Rush University Medical Center, and says: &ldquo;Rush and "
                "Northwestern serve the Chicago metropolitan area, which includes "
                "Cook, DuPage, Grundy, Kane, Kankakee, Lake, McHenry, Kendall, and "
                "Will counties.&rdquo; Evanston and the North Shore towns of Cook "
                "County are in that area. The third centre, at the Southern Illinois "
                "University School of Medicine in Springfield, serves the remaining "
                "93 counties. The Department on Aging&rsquo;s page gives the two "
                "Chicago centres slightly different names: the Northwestern Mesulam "
                "Center for Cognitive Neurology and Alzheimer&rsquo;s Disease, and "
                "the Rush Alzheimer&rsquo;s Disease Assistance Center for Northern "
                "Illinois.</p>",
                "<p>The plan says the Northwestern centre&rsquo;s clinic, the "
                "Neurobehavior and Memory Clinic, was staffed in 2024 by "
                "&ldquo;a multidisciplinary team of 6 behavioral neurologists, 6 "
                "neuropsychologists, 2 neuropsychiatrists, 3 social workers, 1 social "
                "work fellow, and 1 nurse.&rdquo; It names the Rush Memory Clinic as "
                "the place where some patients in Rush&rsquo;s treatment trials "
                "sought care. The state network also includes community-based "
                "Primary Provider Sites that &ldquo;work directly with RADAC staff who "
                "have the expertise to diagnose, treat, and make referrals for "
                "patients with dementia symptoms, and to provide supportive services "
                "to their families.&rdquo;</p>",
                "<p>The state pages read for this guide do not give the "
                "centres&rsquo; telephone numbers, say whether a referral is needed, "
                "or say which insurance plans they accept. Ask your parent&rsquo;s "
                "doctor about a referral, and ask the clinic and your parent&rsquo;s "
                "plan about coverage before the visit. This guide does not compare "
                "or recommend clinics.</p>",
            ]),
            ("What a diagnosis changes for the family", [
                "<p><strong>Planning while your parent can take part.</strong> The "
                "Department on Aging&rsquo;s point about early diagnosis is that it "
                "can &ldquo;allow the individual to participate in the "
                "decision-making process.&rdquo; Two decisions are easier to make "
                "early: "
                '<a href="/guides/illinois-advance-directive-power-of-attorney/">the '
                "advance directive and power of attorney for health care</a>, and "
                '<a href="/guides/illinois-power-of-attorney-for-property/">power of '
                "attorney for property</a>.</p>",
                "<p><strong>Support for the person and the carer.</strong> "
                "Medicare.gov says the provider may &ldquo;Help you understand more "
                "about community resources, like rehabilitation services, adult day "
                "health programs, and support groups.&rdquo; It also says: "
                "&ldquo;Some people living with dementia (and their unpaid caregivers) "
                "may be able to get additional support through the Guiding an "
                "Improved Dementia Experience (GUIDE) Model pilot program.&rdquo; "
                '<a href="/guides/medicare-guide-model-dementia-care/">The guide to '
                "Medicare&rsquo;s GUIDE dementia programme</a> explains who "
                "qualifies.</p>",
                "<p><strong>Where your parent lives.</strong> A diagnosis does not "
                "by itself mean a move. If daily life at home is getting harder, "
                '<a href="/guides/levels-of-senior-care-explained/">the levels of '
                "senior care</a> explains what each setting provides, and "
                '<a href="/guides/illinois-memory-care-assisted-living/">memory care '
                "in Illinois assisted living</a> sets out what the state requires of "
                "a setting that cares for people with dementia. If you are not sure "
                'which fits, the free <a href="/">six-question assessment</a> on this '
                "site walks through that question. It asks for no name, no email and "
                "no phone number, and your answers never leave your device.</p>",
            ]),
            ("Whom to call in Illinois", [
                "<p>The Illinois Department on Aging&rsquo;s Senior HelpLine is "
                "1-800-252-8966 (711 TRS). For the family member doing the caring, "
                "the Department says: &ldquo;AAAs can refer caregivers to other "
                "programs after assessing the caregiver&rsquo;s needs using a tool "
                "called TCARE.&rdquo; AAAs are the local Area Agencies on Aging. The "
                "page says: &ldquo;These programs can include Savvy Caregiver&reg;, "
                "Stress-Busting Program for Family Caregivers&trade;, support groups, "
                "counseling services, and gap filling services.&rdquo; To learn more, "
                "it says to contact your local Area Agency on Aging, which it lets "
                "you find with a map tool.</p>",
                "<p>Close to home, the City of Evanston&rsquo;s Dementia Friendly "
                "Evanston Resources page lists two memory caf&eacute;s. The Evanston "
                "Virtual Memory Caf&eacute; meets on Zoom &ldquo;Weekly on Thursdays "
                "from 2-3pm&rdquo; and, the page says, &ldquo;No registration is "
                "required&rdquo;; the page links to the Zoom details. OAsis, an "
                "&ldquo;In-person Memory Caf&eacute; that also includes other Older "
                "Adults&rdquo;, at the Robert Crown Community Center, meets "
                "&ldquo;Monthly on 3rd Saturday "
                "from 1 pm &ndash; 2 pm&rdquo;; the page says to register by calling "
                "847-448-8630 or online. The same page lists adult day services and "
                "caregiver support groups, and gives the contact details of the "
                "City&rsquo;s Senior Services division: 847-866-2919 and "
                "aging@cityofevanston.org.</p>",
                "<p>For a break for the family carer, the Department says: "
                "&ldquo;Respite services are intended to provide caregivers with "
                "short-term relief; the length and locations may vary, but respite "
                "may be provided for an afternoon, several days, at home or in a "
                "facility-based setting.&rdquo; For respite in your area, it names "
                "your local Area Agency on Aging and the Illinois Respite "
                "Coalition.</p>",
                "<p>The same page says the Department&rsquo;s Community Care Program "
                "&ldquo;provides services to older adults who might otherwise need "
                "nursing home care to help them remain in their own homes.&rdquo; "
                "To learn more about it, the page says to find your local Care "
                "Coordination Unit with the Department&rsquo;s map tool. That page "
                "does not give the programme&rsquo;s eligibility rules; "
                '<a href="/guides/illinois-community-care-program/">the guide to the '
                "Community Care Program</a> sets them out.</p>",
            ]),
        ],
    },
    {
        "slug": "life-insurance-pay-for-assisted-living-illinois",
        "bridge": ("Knowing whether a policy can be turned into money for care is a "
                   "different question from knowing what kind of care your parent "
                   "needs now."),
        "reviewed": "2026-11-29",
        "title": "Can Life Insurance Pay for Assisted Living? Illinois Options",
        "h1": "Can we use our parent&rsquo;s life insurance to pay for assisted living in Illinois?",
        "desc": ("Accelerated death benefits, viatical settlements, cash value and "
                 "long-term care riders: what Illinois says about each, and what "
                 "they can do to Medicaid."),
        "intent": "using a parent's life insurance policy to pay for assisted living or other care",
        "answer": ("<strong>Sometimes, but rarely by simply claiming the death "
                   "benefit early.</strong> The Illinois Department of Insurance "
                   "describes three ways to draw on a policy while the insured person "
                   "is alive: an accelerated death benefit paid by the insurance "
                   "company, a viatical settlement in which the policy is sold, and "
                   "borrowing or cashing in a policy&rsquo;s cash value. Some people "
                   "also have long-term care benefits built into a life policy. Each "
                   "route has conditions, and the Department warns that taking an "
                   "accelerated death benefit can affect Medicaid: &ldquo;If you accept "
                   "an accelerated death benefit payment, you may become ineligible for "
                   "Medicaid or other governmental benefits and the benefits may be "
                   "taxable.&rdquo;"),
        "sources": srcs("idoi_viatical_adb", "idoi_ltc", "hfs_aabd_medical",
                        "abe_help_life_ins"),
        "body": [
            ("Start with the policy itself", [
                "<p>Before anything else, find the policy and read what kind it is "
                "and what riders (add-ons) it carries. The Department of Insurance "
                "says of an accelerated death benefit: &ldquo;You should check with "
                "your insurance agent or company to find out if this option is "
                "available.&rdquo; It adds that some older policies may not include "
                "one in their terms, while many insurance companies are making the "
                "option available to their policyholders.</p>",
                "<p>The Department&rsquo;s long-term care insurance page also says: "
                "&ldquo;You can also get long-term care benefits through a life "
                "insurance policy.&rdquo; If your parent&rsquo;s policy has a "
                "long-term care benefit, the insurance company decides what it pays "
                "for and when; ask it in writing whether assisted living is covered "
                "and what your parent has to show to start a claim. "
                '<a href="/guides/long-term-care-insurance-assisted-living-illinois/">The '
                "guide to long-term care insurance and assisted living</a> covers the "
                "questions to ask about benefit triggers and waiting periods.</p>",
            ]),
            ("Accelerated death benefits: usually for a terminal illness", [
                "<p>The Department of Insurance explains: &ldquo;Accelerated Death "
                "Benefits are paid by an insurance company on an existing policy as a "
                "percentage of the policy's face value, minus any outstanding policy "
                "loans.&rdquo; On who can get one, its comparison table says: "
                "&ldquo;You are usually eligible if you have 24 months or less to "
                "live and you added this option to your life insurance policy before "
                "you became terminally ill.&rdquo;</p>",
                "<p>That is why this route does not fit most parents who are "
                "simply moving to assisted living. The same table notes one "
                "exception families of a parent with dementia should know about: "
                "&ldquo;Illinois law also lets life insurance companies pay up to 75% "
                "of the policy's face value for some specific medical conditions, "
                "such as heart attack, Alzheimer's Disease, or major organ "
                "transplant.&rdquo; Whether your parent&rsquo;s policy includes such "
                "a benefit is a question for the insurance company; the table says: "
                "&ldquo;Contact the life insurance company that issued the ADB option. "
                "Find out what you must do to prove you are terminally ill or have a "
                "qualified covered condition.&rdquo; The table says "
                "accelerated death benefit options usually pay 50% to 80% of the face "
                "value, sometimes as a lump sum or monthly payments, and that the "
                "premiums must keep being paid if the beneficiary is to receive the "
                "remaining death benefit.</p>",
            ]),
            ("Viatical settlements: selling the policy", [
                "<p>The Department defines it: &ldquo;A viatical settlement is a "
                "contractual agreement to provide a life insurance policyholder "
                "immediate cash in exchange for the sale and transfer of life "
                "insurance policy ownership rights.&rdquo; The buyer, called a "
                "viatical settlement provider, pays less than the full death benefit, "
                "takes over the premiums, and collects the death benefit later; your "
                "parent&rsquo;s beneficiaries then receive nothing from that "
                "policy.</p>",
                "<p>The Department describes a viatical settlement as a way for a "
                "person who is terminally or chronically ill to sell a policy they "
                "already have, and says Illinois law places strict and specific "
                "guidelines on viatical settlements for people who are not. It "
                "defines a chronic "
                "illness, for this purpose, as certified within the preceding 12 "
                "months by a licensed health professional: being unable, for at "
                "least 90 days, to perform at least two activities of daily living "
                "(such as eating, toileting, transferring, bathing, dressing or "
                "continence) without substantial help; needing substantial "
                "supervision because of severe cognitive impairment; or a similar "
                "level of disability as determined by the federal Secretary of Health "
                "and Human Services. Its table adds: &ldquo;Generally, Viatical "
                "Settlement Providers (VSPs) only buy your policy if you have 24 "
                "months or less to live. But some may buy policies from people with "
                "longer life expectancies.&rdquo; It says providers pay a lump sum "
                "usually from 50% to 85% of the face value, depending on life "
                "expectancy.</p>",
                "<p>Before signing, the Department lists protections and warnings "
                "that must be disclosed to the seller. Among them: &ldquo;Receipt of "
                "the proceeds of a viatical settlement may adversely affect your "
                "eligibility for Medicaid or other government benefits or "
                "entitlement.&rdquo; Some or all of the proceeds may be taxable, they "
                "may be subject to creditors&rsquo; claims, and the seller can cancel "
                "the contract before the earlier of 30 calendar days after it is "
                "executed by all parties or 15 calendar days after the proceeds are "
                "paid. Since 1 July 2010, Illinois law bars entering into a viatical "
                "settlement within 2 years after the policy was issued unless one or "
                "more specific conditions are met, including the seller being "
                "diagnosed as terminally or chronically ill. The Department says: "
                "&ldquo;You should contact the Department before entering into a "
                "viatical settlement contract less than two years after your life "
                "insurance policy has been issued.&rdquo;</p>",
                "<p>Check who you are dealing with. The Department says: &ldquo;Call "
                "the Department to make sure both the provider and broker are "
                "licensed.&rdquo; Its toll-free number is (866) 445-5364. It also "
                "warns that an offer of &ldquo;free&rdquo; or &ldquo;no cost&rdquo; "
                "life insurance may be an illegal scam.</p>",
            ]),
            ("Borrowing or cashing in the cash value", [
                "<p>Among the options to weigh first, the Department suggests: "
                "&ldquo;You might borrow the cash value of your life insurance policy "
                "or cancel the policy and take out the cash value.&rdquo; Only "
                "policies with a cash value allow this; the state&rsquo;s benefits "
                "application explains that term insurance does not have a cash "
                "value and whole life insurance does. A loan is not free money for "
                "later: the Department&rsquo;s definition of an accelerated death "
                "benefit deducts any outstanding policy loans.</p>",
                "<p>Before your parent applies for a viatical settlement or an "
                "accelerated death benefit, the Department says: &ldquo;Realize that "
                "after your death the policy may not pay your beneficiaries any death "
                "benefit.&rdquo; For both, it also says to get tax advice before "
                "signing, and to &ldquo;Decide how payments from your life insurance "
                "will affect your eligibility for programs such as Medicaid and "
                "supplemental Social Security income.&rdquo; The Department&rsquo;s "
                "page does not say how a policy loan or cashing in the policy changes "
                "the death benefit, so ask the insurance company in writing before "
                "your parent borrows or surrenders.</p>",
            ]),
            ("What it can mean for Medicaid later", [
                "<p>Many families use a policy to pay privately for a few years and "
                "expect Medicaid to help after that, so look at both together. The "
                "state&rsquo;s benefits application (ABE) asks about life insurance "
                "and explains that term insurance &ldquo;will not affect whether you "
                "can get low- or no-cost health care&rdquo;, while whole life "
                "insurance has a cash value that may. It adds: &ldquo;Keep in mind "
                "that there are many special rules about life insurance with a cash "
                "value. Even if you do "
                "have life insurance with a cash value, you may still be able to get "
                "Medicaid.&rdquo;</p>",
                "<p>HFS&rsquo;s page on its medical benefits for people 65 and older "
                "(AABD medical) lists among the assets it does not count: &ldquo;Life "
                "insurance policies with a total face value of $1,500 or less and all "
                "term life insurance policies&rdquo;. That page does not say how a "
                "larger policy with a cash value is counted for long-term care, so "
                "ask the caseworker before cashing in, selling or borrowing against "
                "a policy. For Medicaid help in an assisted-living-style setting, see "
                '<a href="/guides/illinois-supportive-living-program/">the guide to the '
                "Supportive Living Program</a>; for nursing home care, "
                '<a href="/guides/illinois-medicaid-long-term-care/">the guide to '
                "Illinois Medicaid long-term care</a> explains the rules, and "
                '<a href="/guides/illinois-medicaid-estate-recovery/">the estate '
                "recovery guide</a> explains why a policy that names a beneficiary is "
                "treated differently after death.</p>",
            ]),
            ("Where this fits", [
                "<p>A policy is one way to pay; "
                '<a href="/guides/assisted-living-cost-illinois/">what assisted living '
                "costs in Illinois</a> tells you how far it may go. If you are not yet "
                "sure which level of care your parent needs, the free "
                '<a href="/">six-question assessment</a> on this site gives a starting '
                "point &mdash; it asks for no name, no email and no phone number, and "
                "your answers never leave your device.</p>",
            ]),
        ],
    },
    # Care cost calculator (ESCG worker, project PJ09, 2026-11-30). Every
    # figure is an Illinois median from the CareScout 2025 state tables, read
    # from F; calc.js does only the arithmetic, in the browser.
    {
        "slug": "senior-care-cost-calculator",
        "reviewed": "2026-11-30",
        "script": "calc.js",
        "after_section": {"Before you compare a quote with these figures": TOUR_CHECKLIST + TOUR_ASK},
        "bridge": ("An estimate is only as good as the kind of care it prices, and "
                   "working out which kind your parent needs is the one thing this "
                   "calculator cannot do."),
        "title": "Senior Care Cost Calculator for Illinois Families",
        "h1": "Senior care cost calculator: what care could cost your family in Illinois",
        "desc": ("Estimate what assisted living, a nursing home, home care or adult "
                 "day care could cost over 1 to 10 years, from Illinois 2025 "
                 "survey medians."),
        "intent": "estimating what care could cost over several years",
        "answer": ("At the Illinois medians in CareScout&rsquo;s 2025 Cost of Care "
                   "Survey, a year of assisted living costs <strong>" + F["al_annual"] +
                   "</strong>, a semi-private nursing home room <strong>" +
                   F["nh_semi_annual"] + "</strong>, a private room <strong>" +
                   F["nh_private_annual"] + "</strong>, a non-medical caregiver at "
                   "home for 44 hours a week <strong>" + F["inhome_annual"] +
                   "</strong> and adult day health care five days a week <strong>" +
                   F["adult_day_annual"] + "</strong>. The calculator below multiplies "
                   "the one you choose by the number of years and the yearly increase "
                   "you assume. These are statewide medians, not Evanston prices and not "
                   "any community&rsquo;s quote: for assisted living, of the private pay "
                   "rates the survey collected; for adult day care, of private pay or "
                   "community subsidy rates, not government-subsidized rates; for nursing "
                   "homes and care at home, the survey&rsquo;s methodology does not say "
                   "which payer&rsquo;s rates it collected."),
        "sources": srcs("carescout", "carescout_method"),
        "body": [
            ("Work out an estimate", [
                "<p>Choose the kind of care, the number of years and, if you want "
                "one, a yearly increase. For care at home you can change the hours "
                "a week, and for adult day care the days a week. Nothing you enter "
                "is stored, sent or counted: the arithmetic happens in your "
                "browser.</p>",
                CALC_WIDGET,
                "<p>The Illinois figures the calculator uses, from CareScout&rsquo;s "
                "2025 Cost of Care Survey:</p>",
                CALC_FIGURES,
            ]),
            ("What these figures are, and what they are not", [
                "<p>CareScout collected the prices from July through November 2025 "
                "and publishes a median for each state and kind of care. A median "
                "is the middle of the range: half the prices it collected in "
                "Illinois were higher and half lower. The figures above are the "
                "Illinois rows of its state tables, so they are statewide, not "
                "Evanston prices.</p>",
                "<p>Each yearly figure has its own basis, printed under the "
                "survey&rsquo;s tables and in its methodology. Assisted living is "
                "the monthly private pay rate as reported for a private, one-bedroom "
                "unit, times 12 months; where a community gave a range of rates, the "
                "survey used the average of its high and low. The nursing home "
                "figures are based on the daily rates for a semi-private and a "
                "private room, times 365. The home care figure is " +
                F["inhome_hourly"] + " an hour for a non-medical caregiver, based "
                "on 44 hours a week for 52 weeks; when you change the hours, the "
                "calculator scales it to your hours. The adult day figure is based "
                "on 5 days a week for 52 weeks, at " + F["adult_day_daily"] +
                " a day as reported; when you change the days, the calculator "
                "scales the yearly figure to your days. The adult day figure covers "
                "private pay rates or, where they apply, community subsidy rates; "
                "the survey does not capture government subsidy rates.</p>",
                "<p>The calculator adds no yearly increase of its own. If you enter "
                "one, it is your assumption, applied once a year from the second "
                "year on. The <a href=\"/guides/assisted-living-cost-illinois/\">"
                "guide to what assisted living costs in Illinois</a> explains what "
                "the assisted living median includes and the charges that appear "
                "after a move, and the <a href=\"/guides/home-care-or-assisted-living-illinois/\">"
                "guide to home care or assisted living</a> sets the in-home and "
                "assisted living figures side by side.</p>",
            ]),
            ("Before you compare a quote with these figures", [
                "<p>Ask each provider for its current rates in writing, and for what "
                "the monthly rate covers. A care level or an extra service billed on "
                "top of the base rate changes the comparison. Ask what the rate rose "
                "by in each of the last three years, and use that, not a guess, as "
                "the yearly increase above.</p>",
                "<p>For care at home, set the hours to the help your parent actually "
                "needs. The survey&rsquo;s figure prices a caregiver&rsquo;s hours; "
                "the costs of keeping a home running are not in it.</p>",
            ]),
            ("Who might pay part of it", [
                "<p>This page prices care; it does not say who pays. These guides "
                "do: <a href=\"/guides/does-medicare-pay-for-senior-care/\">does "
                "Medicare pay for assisted living or nursing home care?</a>, "
                "<a href=\"/guides/illinois-medicaid-long-term-care/\">how Illinois "
                "Medicaid pays for long-term care</a> and "
                "<a href=\"/guides/long-term-care-insurance-assisted-living-illinois/\">"
                "whether long-term care insurance will pay for assisted "
                "living</a>.</p>",
                "<p>If you are still working out what kind of care your parent "
                "needs, the free <a href=\"/\">six-question assessment</a> on this "
                "site walks through that question. It asks for no name, no email and "
                "no phone number, and your answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "rehab-hospital-or-nursing-home-rehab-medicare",
        "bridge": ("Which rehab setting fits after a hospital stay is a different "
                   "question from what kind of care your parent will need once "
                   "rehab ends."),
        "reviewed": "2026-11-30",
        "title": "Rehab Hospital or Nursing Home Rehab? What Medicare Pays",
        "h1": "After the hospital: a rehab hospital or rehab in a nursing home?",
        "desc": ("Inpatient rehabilitation facility or skilled nursing facility: "
                 "who qualifies for each, what Original Medicare pays in 2026, and "
                 "what to ask before discharge."),
        "intent": "choosing between an inpatient rehabilitation facility and skilled nursing facility rehab after a parent's hospital stay",
        "answer": ("<strong>They are two different Medicare benefits with different "
                   "rules.</strong> An inpatient rehabilitation facility (a "
                   "&ldquo;rehab&rdquo; hospital or unit) is for a patient who needs "
                   "intensive therapy and close medical supervision; Medicare.gov says "
                   "&ldquo;Your health care provider must certify that you have a "
                   "medical condition requiring intensive rehabilitation, continued "
                   "medical supervision, and coordinated care from your "
                   "providers.&rdquo; Rehab in a skilled nursing facility, which many "
                   "nursing homes also offer, is for daily skilled nursing or therapy, and under "
                   "Original Medicare it needs a qualifying inpatient hospital stay of "
                   "at least 3 days in a row. What your parent pays differs too: under "
                   "Original Medicare in 2026, after the $1,736 Part A deductible, a "
                   "rehab hospital stay costs $0 a day for days 1 to 60, while skilled "
                   "nursing facility care costs $0 a day for days 1 to 20 and $217 a day "
                   "for days 21 to 100; a Medicare Advantage Plan may charge different "
                   "amounts, so ask the plan."),
        "sources": srcs("mirf", "msnf", "cms_bp_irf", "medicare_discharge_checklist",
                        "mappeal_status_change"),
        "body": [
            ("Two kinds of inpatient rehab", [
                "<p>When a hospital discharge planner says a parent needs "
                "&ldquo;rehab&rdquo;, it can mean either of two places. Medicare.gov "
                "describes the first: Part A covers medically necessary care &ldquo;in "
                "an inpatient rehabilitation facility or unit (sometimes called an "
                "inpatient &ldquo;rehab&rdquo; facility, IRF, acute care rehabilitation "
                "center, or rehabilitation hospital).&rdquo; It says inpatient "
                "rehabilitation &ldquo;can help if you&rsquo;re recovering from a "
                "serious surgery, illness, or injury and need an intensive "
                "rehabilitation therapy program, physician supervision, and "
                "coordinated care from your doctors and other health care providers "
                "(including therapists).&rdquo;</p>",
                "<p>The second is a skilled nursing facility (SNF). Medicare.gov "
                "defines skilled care as &ldquo;nursing and therapy care that can only "
                "be safely and effectively performed by, or under the supervision of, "
                "professionals or technical personnel.&rdquo; On where it is given, "
                "the same page says: &ldquo;Many nursing homes also offer skilled "
                "nursing facility care.&rdquo; So the same building may offer "
                "short-term rehab and long-term living, paid for in different "
                "ways.</p>",
            ]),
            ("Who qualifies for a rehab hospital", [
                "<p>Medicare.gov&rsquo;s eligibility rule is the certification "
                "quoted above. The detailed criteria are in the Medicare Benefit "
                "Policy Manual, chapter 1, section 110.2, which CMS updated with "
                "effect from 1 October 2026. For an inpatient rehabilitation stay to "
                "be considered reasonable and necessary under Original Medicare (Part "
                "A), the records must show a "
                "reasonable expectation at admission that the patient:</p>",
                "<ul>"
                "<li>needs the active and ongoing help of more than one therapy "
                "discipline, one of which must be physical or occupational "
                "therapy;</li>"
                "<li>generally needs an intensive therapy programme; the manual says "
                "it &ldquo;generally consists of at least 3 hours of therapy per day "
                "at least 5 days per week&rdquo;, or in certain well-documented cases "
                "at least 15 hours within 7 consecutive days from admission;</li>"
                "<li>can actively take part in that programme and benefit "
                "significantly from it, which the manual ties to being expected to "
                "make measurable improvement of practical value within a set period "
                "(not necessarily full independence or a return to the earlier level "
                "of functioning);</li>"
                "<li>needs supervision by a rehabilitation physician, with "
                "face-to-face visits at least 3 days per week; and</li>"
                "<li>needs an intensive, coordinated team approach to "
                "rehabilitation.</li>"
                "</ul>",
                "<p>The manual also says the 3-hours-a-day measure is not the only "
                "way the intensity of therapy can be shown, and that CMS does not "
                "intend it as a rule of thumb for whether a stay is covered. Whether "
                "your parent meets these criteria is a judgement for the doctors; "
                "you can ask them how they made it. The manual is CMS&rsquo;s "
                "guidance for Original Medicare; it does not set out how a Medicare "
                "Advantage Plan decides, so if your parent is in one, ask the plan "
                "what it requires before the transfer.</p>",
            ]),
            ("Who qualifies for rehab in a skilled nursing facility", [
                "<p>Medicare.gov says Medicare will only cover care in a SNF if "
                "your parent first has a &ldquo;qualifying inpatient hospital "
                "stay&rdquo;. That means a medically necessary inpatient "
                "hospital stay of at least 3 days in a row, counting the day of "
                "admission as an inpatient but not the day of leaving. Time spent "
                "under observation or in the emergency room before admission does "
                "not count, even overnight. The page notes that the 3-day minimum may "
                "not be needed if your parent&rsquo;s doctor takes part in an "
                "Accountable Care Organization approved for a &ldquo;Skilled Nursing "
                "Facility 3-Day Rule Waiver&rdquo;, and that Medicare Advantage Plans "
                "may also waive it.</p>",
                "<p>Without a qualifying stay, Medicare.gov says: &ldquo;If you "
                "don&rsquo;t have a 3-day qualifying inpatient hospital stay and you "
                "need care after your discharge from a hospital, ask if you can get "
                "care in other settings (like home health care) or if any other "
                "programs (like Medicaid or Veterans&rsquo; benefits) can cover your "
                "SNF care.&rdquo; If the hospital admitted your parent as an "
                "inpatient and then changed the status to an outpatient getting "
                "observation services, Medicare.gov&rsquo;s page on appealing that "
                "change, in its Original Medicare appeals section, says: "
                "&ldquo;Medicare won&rsquo;t pay if you go to a skilled nursing "
                "facility after you leave the hospital.&rdquo; For a hospital stay on "
                "or after 14 February 2025, the patient has the right to ask for a "
                "fast appeal; the hospital should give a &ldquo;Medicare Change of "
                "Status Notice (CMS-10868)&rdquo; before your parent leaves, and the "
                "page says: &ldquo;If you don&rsquo;t get this notice, ask for "
                "it.&rdquo; It is best to appeal while your parent is still in the "
                "hospital, but the page adds: &ldquo;However, you still have appeal "
                "rights and can ask for an appeal after you leave the hospital.&rdquo; "
                "It says to follow the instructions on the notice, or, if you "
                "can&rsquo;t find it, to contact the local BFCC-QIO. If the appeal "
                "finds the status should not have changed, the page says your parent "
                "pays the Part A inpatient hospital deductible and &ldquo;may qualify "
                "for a Medicare-covered skilled nursing facility stay within 30 days "
                "of your discharge from this hospital stay (if other coverage "
                "requirements are also met).&rdquo; If your parent is in a Medicare Advantage Plan, ask the "
                "plan. "
                '<a href="/guides/medicare-fast-appeal-hospital-rehab-discharge/">The '
                "fast appeal guide</a> covers the other discharge notices.</p>",
                "<p>Medicare.gov lists the other conditions for SNF coverage too. "
                "Your parent must have Part A with days left in the benefit period, "
                "and must need skilled services for a condition that was also "
                "treated during the qualifying hospital stay (even if it was not the "
                "reason for admission), or for a new condition that started while "
                "getting SNF care for that one. "
                "Your parent must also enter the SNF &ldquo;within a short time "
                "(generally 30 days) of leaving the hospital&rdquo;, and a doctor or "
                "other health care provider must have decided that your parent needs "
                "daily skilled care, given in a Medicare-certified SNF. Medicare.gov "
                "lists skilled nursing care or therapy &ldquo;to improve or maintain "
                "your current condition, or to prevent or delay it from getting "
                "worse&rdquo;.</p>",
            ]),
            ("What Original Medicare pays in each, 2026", [
                "<p><strong>Inpatient rehabilitation facility.</strong> For each "
                "benefit period in 2026, Medicare.gov lists: days 1 to 60, $0 a day "
                "after the $1,736 deductible; days 61 to 90, $434 a day; days 91 to "
                "150, $868 a day while using lifetime reserve days (60 in a "
                "lifetime); after day 150, all costs. No deductible is owed for the "
                "rehab stay if one was already charged in the same benefit period, "
                "for example when &ldquo;You&rsquo;re transferred to an inpatient "
                "rehabilitation facility directly from an acute care hospital.&rdquo; "
                "The same applies when &ldquo;You&rsquo;re admitted to an inpatient "
                "rehabilitation facility within 60 days of being discharged from a "
                "hospital.&rdquo; "
                "Part B covers doctors&rsquo; services during the stay.</p>",
                "<p><strong>Skilled nursing facility.</strong> For each benefit "
                "period in 2026: days 1 to 20, $0 a day after the $1,736 deductible, "
                "which is not charged again if your parent already paid it for a "
                "hospital stay in the same benefit period; days 21 to 100, $217 a "
                "day; from day 101, all costs. Medicare.gov adds: &ldquo;Part A "
                "limits SNF coverage to 100 days in each benefit period.&rdquo;</p>",
                "<p>Medicare.gov already gives the 2027 amounts on both pages: a "
                "$1,776 deductible, $444 and $888 a day for the later rehab hospital "
                "bands, and $222 a day for skilled nursing facility days 21 to 100. "
                "These are Part A amounts. If your parent is in a Medicare Advantage "
                "Plan, the SNF page says the plan may charge copayments during the "
                "first 20 days, and the rehab hospital page gives no plan amounts, "
                "so ask the plan for both.</p>",
            ]),
            ("What to ask before discharge", [
                "<ul>"
                "<li>Does the team think your parent meets the criteria for an "
                "inpatient rehabilitation facility, and if not, which one is "
                "missing?</li>"
                "<li>For a skilled nursing facility: was the hospital stay an "
                "inpatient stay of at least 3 days in a row, or was part of it "
                "observation?</li>"
                "<li>Which facilities have a bed now, and are they "
                "Medicare-certified?</li>"
                "<li>How much therapy, and of which kinds, would your parent get each "
                "day in each place?</li>"
                "</ul>",
                "<p>To compare facilities, Medicare&rsquo;s discharge planning "
                "checklist points to Medicare.gov/care-compare &ldquo;to compare the "
                "quality of home health agencies, nursing homes, dialysis facilities, "
                "inpatient rehabilitation facilities, and hospitals&rdquo; in your "
                "area, or 1-800-MEDICARE (1-800-633-4227; TTY 1-877-486-2048). "
                "If you are told rehab is ending before your parent "
                "is ready, "
                '<a href="/guides/medicare-fast-appeal-hospital-rehab-discharge/">the '
                "fast appeal guide</a> explains the notices and deadlines; if home is "
                "not safe after the hospital, see "
                '<a href="/guides/hospital-discharge-not-safe-to-go-home/">hospital '
                "discharge when your parent can&rsquo;t safely go home</a>.</p>",
            ]),
            ("Where this fits", [
                "<p>Rehab is short-term. "
                '<a href="/guides/does-medicare-pay-for-senior-care/">What Medicare '
                "pays for, and what it never covers</a> explains why a long stay in a "
                "nursing home or assisted living is paid for differently, and "
                '<a href="/guides/levels-of-senior-care-explained/">the levels of '
                "care</a> sets the options side by side. If you are not yet sure which "
                "level of care your parent will need after rehab, the free "
                '<a href="/">six-question assessment</a> on this site gives a starting '
                "point &mdash; it asks for no name, no email and no phone number, and "
                "your answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "adult-day-care-medicare-illinois-va",
        "bridge": ("Whether a few hours of supervision a day is still enough for "
                   "your parent, or they now need more care than a day programme "
                   "gives, is a different question from who pays for it."),
        "reviewed": "2026-11-30",
        "title": "Adult Day Care: What Medicare, Illinois & the VA Pay",
        "h1": "Does Medicare pay for adult day care? What Illinois and the VA pay",
        # 2026-11-30 port: shortened to main's 160-character limit; wording
        # from the reviewed short answer ("Medicare generally does not pay").
        "desc": ("Medicare generally doesn&rsquo;t pay for adult day care. What "
                 "Illinois&rsquo; Community Care Program and the VA pay instead, "
                 "and an Evanston program to start with."),
        "intent": "finding out whether Medicare, Illinois Medicaid or VA benefits pay for adult day care, and finding a program near Evanston",
        "answer": ("<strong>Medicare generally does not pay for it. Illinois "
                   "Medicaid and the VA can, if your parent qualifies.</strong> "
                   "Medicare.gov lists &ldquo;Adult day health care&rdquo; as an "
                   "example of the long-term care Medicare doesn&rsquo;t cover, "
                   "because &ldquo;most long-term care is non-medical&rdquo;. In "
                   "Illinois, Adult Day Service is covered under the Department on "
                   "Aging&rsquo;s Community Care Program for Illinois residents 60 or "
                   "older who have non-exempt assets of $17,500 or less, are "
                   "assessed as at risk of nursing facility placement, and apply "
                   "for Medicaid (enrolling if they are eligible). The VA&rsquo;s Adult Day Health Care programme is "
                   "open to any enrolled veteran who is eligible for community care "
                   "and meets the clinical criteria, where a programme is available, "
                   "though a copay may apply."),
        "sources": srcs("medicare_ltc_cov", "cms_adultday_keymsg", "idoa_adult_day",
                        "idoa_ccp", "hfs_elderly", "idoa_cacfp_2526", "va_adhc",
                        "idoa_helpline"),
        "body": [
            ("Does Medicare pay for adult day care?", [
                "<p>Medicare.gov is direct about this. Its page on long-term care "
                "says: &ldquo;Medicare doesn&rsquo;t pay for long-term care&rdquo;, "
                "and explains why: &ldquo;Since most long-term care is non-medical, "
                "Medicare and most health insurance&hellip; don&rsquo;t pay for "
                "long-term care services, including care in a nursing home or in "
                "the community.&rdquo; The page&rsquo;s own list of examples of "
                "long-term care includes &ldquo;Adult day health care&rdquo;, "
                "alongside home-delivered meals, transportation and help with "
                "personal care.</p>",
                "<p>The same page adds: &ldquo;Although you&rsquo;re not eligible "
                "for long-term care under Medicare, you may be eligible for it "
                "through Medicaid&rdquo;, and warns: &ldquo;You pay all costs for "
                "non-covered services, including most long-term care.&rdquo; A "
                "2015 CMS beneficiary fact sheet on adult day care describes it "
                "the same way from the Medicaid side: it says adult day care "
                "&ldquo;services are usually paid through a Medicaid Waiver&rdquo;, "
                "and that to be paid for, &ldquo;adult day care must be written in "
                "the beneficiary&rsquo;s service plan.&rdquo;</p>",
            ]),
            ("What Illinois Medicaid pays through the Community Care Program", [
                "<p>Illinois pays for adult day care through the Department on "
                "Aging&rsquo;s Community Care Program (CCP). The Department&rsquo;s "
                "Adult Day Service page says the service is &ldquo;designed "
                "especially for older adults who want to remain in the "
                "community&rdquo; who &ldquo;cannot be home alone during the day "
                "due to a physical, social and/or mental impairment&rdquo;, and "
                "that it also gives respite to family caregivers and social "
                "contact to isolated older adults. It lists the services centres "
                "offer as health monitoring, medication supervision, personal "
                "care, recreational/therapeutic activities and community "
                "outings, and separately says: &ldquo;Nutritious lunches and "
                "snacks are served, and special diets are provided.&rdquo; The "
                "page states plainly: &ldquo;ADS is a service available under "
                "IDoA&rsquo;s Community Care Program (CCP).&rdquo;</p>",
                "<p>To use CCP, the Department&rsquo;s programme page lists: being "
                "60 years old or older; a U.S. citizen or an eligible non-citizen; "
                "an Illinois resident; having non-exempt assets of $17,500 or less "
                "(a home, car and personal furnishings do not count); an assessed "
                "need for long-term care, shown by a Determination of Need "
                "assessment, that puts your parent at risk of nursing facility "
                "placement; and applying for, and if eligible enrolling in, "
                "Medicaid. Separately, Illinois HFS &mdash; which the page names "
                "as the state Medicaid agency for the programme &mdash; lists "
                "Adult Day Service as one of four services under its waiver for "
                "&ldquo;Individuals 60 years of age or older who are at risk of "
                "nursing facility placement&rdquo;, whose target groups it gives "
                "as people aged 65 and older and people aged 60 through 64 who "
                "are physically disabled, with the Department on Aging as the "
                "operating agency. Services are coordinated locally "
                "through Care Coordination Units; the Senior HelpLine, "
                "1-800-252-8966, can connect your family to yours. If your parent "
                "already gets Medicaid through a managed care plan, HFS says "
                "customers who get their waiver services through an Illinois "
                "Medicaid Managed Care Organization &ldquo;should contact their "
                "care coordinator about the need for in home services and for "
                "assistance with a referral.&rdquo;</p>",
            ]),
            ("What the VA pays through Adult Day Health Care", [
                "<p>The VA&rsquo;s related benefit is Adult Day Health Care "
                "(ADHC). Its geriatrics page says: &ldquo;All enrolled Veterans "
                "are eligible for Adult Day Health Care IF they are eligible for "
                "community care&rdquo;, meet the clinical criteria for the "
                "service, and it is available where they live. Programmes run "
                "&ldquo;at VA medical centers, State Veterans Homes, or community "
                "organizations&rdquo;, offering &ldquo;social activities, peer "
                "support, companionship, and recreation&rdquo;, and the page adds "
                "that &ldquo;health services such as care from nurses, "
                "therapists, social workers, and others may also be "
                "available&rdquo;. A veteran can typically attend a half day or "
                "full day, several days a week, and some locations help with "
                "transport.</p>",
                "<p>ADHC is not necessarily free. The page says: &ldquo;A copay "
                "for Adult Day Health Care may be charged based on your VA "
                "service-connected disability status&rdquo; and financial "
                "information, with the exact amount worked out through the "
                "application for extended care benefits (VA Form 10-10EC). The "
                "way in, the page says, is to talk to a VA social worker or case "
                "manager, who can confirm whether a centre is available near your "
                "parent and help with the application.</p>",
            ]),
            ("Finding a program near Evanston", [
                "<p>Illinois publishes a list of the organizations approved to "
                "serve meals to Community Care Program adult day participants "
                "under the federal Child and Adult Care Food Program. The "
                "Department on Aging&rsquo;s 2025&ndash;2026 release of that "
                "list, covering the City of Chicago and Cook County, names:</p>",
                "<p><strong>CJE SeniorLife</strong><br>"
                "1015 West Howard Street, Evanston, IL 60202<br>"
                "(847) 492-1400</p>",
                "<p>That list names only the organizations in the meal programme, not "
                "every adult day provider. The Department on Aging&rsquo;s Adult "
                "Day Service page says: &ldquo;To find an ADS provider that "
                "participates in CCP in your area, use IDoA&rsquo;s map "
                "tool&rdquo;, its <a href=\"https://webapps.illinois.gov/AGE/ProviderProfileSearch\">"
                "Find a Provider</a> search.</p>",
                "<p>Call ahead to confirm current availability, cost and whether "
                "the programme fits your parent&rsquo;s needs &mdash; a published "
                "list can go out of date between one release and the next. If "
                "your parent is not yet enrolled in CCP, or you want other "
                "options nearby, the Senior HelpLine (1-800-252-8966) can connect "
                "you to your local Care Coordination Unit, which coordinates "
                "Community Care Program services, including adult day service, in "
                "your area.</p>",
            ]),
            ("Where this fits", [
                "<p>Adult day care is one of several ways Illinois pays for help "
                "so a parent can keep living at home; see "
                '<a href="/guides/illinois-community-care-program/">can my parent '
                "get paid help at home in Illinois?</a> for the other Community "
                "Care Program services, including in-home help and the emergency "
                "response system. If the real question is whether your parent "
                "needs more supervision than a day programme can give, the free "
                '<a href="/">six-question assessment</a> on this site is a place '
                "to start &mdash; it asks for no name, no email and no phone "
                "number, and your answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "assisted-living-tax-deduction-parent",
        "bridge": ("Working out what the IRS lets you deduct is a different question "
                   "from knowing what level of care your parent actually needs."),
        "reviewed": "2026-11-30",
        "title": "Is Assisted Living Tax Deductible? Who Claims a Parent's Costs",
        "h1": "Can we deduct our parent&rsquo;s assisted living or memory care costs, and who claims them?",
        "desc": ("The IRS medical expense rules for 2025 returns: the 7.5% floor, "
                 "chronically ill and nursing home rules, and when a child who pays "
                 "can claim the cost."),
        "intent": "deducting a parent's assisted living, memory care or nursing home costs as a medical expense on federal taxes",
        "answer": ("<strong>Part or all of the cost can count as a medical expense, "
                   "but only on an itemised return and only above a floor.</strong> "
                   "IRS Publication 502 (the edition for 2025 returns) says: "
                   "&ldquo;You can deduct on Schedule A (Form 1040) only the part of "
                   "your medical and dental expenses that is more than 7.5% of your "
                   "adjusted gross income (AGI).&rdquo; The cost of medical care "
                   "in a nursing home or home for the aged counts, and so do qualified long-term care "
                   "services for someone a licensed health care practitioner has "
                   "certified as chronically ill. Whether meals and lodging count "
                   "depends on why your parent is there. The person who claims it is "
                   "the one who paid: your parent on their own return, or you, if "
                   "your parent was your dependent (or would have been except for "
                   "their income). This page explains the published rules; it is not "
                   "tax advice."),
        "sources": srcs("irs_p502", "irs_tc502", "irs_p501"),
        "body": [
            ("The basic rule, for 2025 returns", [
                "<p>Everything on this page comes from the IRS publications for "
                "<strong>2025 returns</strong> (the returns filed in 2026). Figures "
                "such as the income limit below belong to that year; check the "
                "edition for the year you are filing.</p>",
                "<p>Medical expenses are an itemised deduction claimed on Schedule A "
                "of Form 1040. IRS Topic 502 puts it this way: you may be able to "
                "deduct the medical and dental expenses you paid for yourself, your "
                "spouse and your dependents during the year, to the extent they "
                "exceed 7.5% of your adjusted gross income. So a family that takes "
                "the standard deduction, or whose medical costs stay under 7.5% of "
                "income, gets no deduction from them.</p>",
                "<p>Three more rules from Publication 502 matter for a parent in "
                "care. You count only what was paid in the tax year. You cannot "
                "count what someone else covered: &ldquo;You can&rsquo;t include "
                "medical expenses that were paid by insurance companies or other "
                "sources.&rdquo; And if a deductible expense was missed in an "
                "earlier year, the publication says Form 1040-X can be filed for "
                "that year; a refund claim generally has to be filed within 3 years "
                "of the original return or within 2 years of paying the tax, "
                "whichever is later.</p>",
            ]),
            ("Assisted living and memory care", [
                "<p>Publication 502 has no section headed assisted living. Its index "
                "lists &ldquo;Assisted living homes&rdquo; under its Nursing Home "
                "section, which says: &ldquo;You can include in medical expenses the "
                "cost of medical care in a nursing home, home for the aged, or similar "
                "institution, for yourself, your spouse, or your dependents. This "
                "includes the cost of meals and lodging in the home if a principal "
                "reason for being there is to get medical care.&rdquo;</p>",
                "<p>When that is not the reason, the same section limits what "
                "counts: &ldquo;Don&rsquo;t include the cost of meals and lodging if "
                "the reason for being in the home is personal. You can, however, "
                "include in medical expenses the part of the cost that is for medical "
                "or nursing care.&rdquo; Topic 502 states the same limit for a "
                "nursing home: if medical care is not the principal reason for living "
                "there, the deduction is limited to the part of the cost that is for "
                "medical care.</p>",
                "<p>A second rule covers care itself. Publication 502 counts "
                "<strong>qualified long-term care services</strong> as medical "
                "expenses: diagnostic, therapeutic, rehabilitative and other "
                "services, including maintenance and personal care services, that "
                "are required by a chronically ill individual and provided under a "
                "plan of care prescribed by a licensed health care practitioner. "
                "A person is chronically ill if, within the previous 12 months, a "
                "licensed health care practitioner has certified either that the "
                "individual is &ldquo;unable to perform at least two activities of daily living "
                "without substantial assistance from another individual for at least "
                "90 days, due to a loss of functional capacity&rdquo;, or that the "
                "individual "
                "&ldquo;requires substantial supervision to be protected from threats "
                "to health and safety due to severe cognitive impairment.&rdquo; The "
                "publication lists the activities: &ldquo;Activities of daily living "
                "are eating, toileting, transferring, bathing, dressing, and "
                "continence.&rdquo;</p>",
                "<p>The publication does not say how much of a particular "
                "residence&rsquo;s monthly charge falls under these rules. Before "
                "filing, it helps to ask the residence for a yearly statement that "
                "shows what was paid and which part was for care, to ask your "
                "parent&rsquo;s doctor whether the certification and plan of care "
                "described above are in place, and to take both to whoever prepares "
                "the return.</p>",
            ]),
            ("If the care is at home instead", [
                "<p>For a parent still at home, Publication 502 counts amounts paid "
                "for nursing services, even when the person giving them is not a "
                "nurse, as long as the services are of a kind generally performed by "
                "a nurse; it names giving medication, changing dressings, and bathing "
                "and grooming the patient. Housework is different: &ldquo;You "
                "can&rsquo;t include in medical expenses the cost of household help, "
                "even if such help is recommended by a doctor.&rdquo; Where one "
                "aide does both, only the nursing share counts, except that "
                "maintenance or personal care services that are qualified long-term "
                "care, as described above, can be included. The same section says "
                "these services &ldquo;can be provided in your home or another care "
                "facility&rdquo;, so nursing-type care from an aide you pay "
                "privately is not limited to a parent living at home. Publication 502 "
                "also points out that some expenses for household services or for the "
                "care of a qualifying "
                "individual, paid so that you can work, may qualify for the child and "
                "dependent care credit instead; its conditions are in IRS Publication "
                "503.</p>",
            ]),
            ("Who claims it: your parent, or the child who pays", [
                "<p><strong>If your parent pays from their own money,</strong> the "
                "expense belongs on your parent&rsquo;s own return, and only helps if "
                "your parent itemises and the total is above 7.5% of their adjusted "
                "gross income. If your parent is married and files a joint return, "
                "the medical expenses both spouses paid during the year are used; if "
                "they file separate returns and live in a noncommunity property "
                "state, Publication 502 says each can include only the medical "
                "expenses each actually paid (payments from a joint checking account "
                "in which both have the same interest count as paid equally unless "
                "shown otherwise). If they live in a community property state and "
                "file separate returns, Publication 502 says &ldquo;any medical "
                "expenses paid out of community funds are divided equally. "
                "Generally, each of you should include half the expenses.&rdquo; "
                "Expenses paid from one spouse&rsquo;s separate funds can be "
                "included only by the spouse who paid them, and the publication "
                "points to IRS Publication 555 for couples in a community property "
                "state who do not file a joint return.</p>",
                "<p><strong>If you pay,</strong> Publication 502 lets you include "
                "medical expenses you paid for your dependent, as long as your parent "
                "was your dependent either when the care was given or when you paid. "
                "A parent can be a &ldquo;qualifying relative&rdquo;, and one of the "
                "tests is that you provided over half of their support in 2025. "
                "For this deduction only, you can still include what you paid if "
                "your parent would have been your dependent except that &ldquo;The "
                "person received gross income of $5,200 or more in 2025&rdquo;, or "
                "filed a joint return, or you (or your spouse, if you file jointly) "
                "could be claimed as someone else&rsquo;s dependent. Publication 502&rsquo;s "
                "list of qualifying relatives also includes a stepfather, stepmother, "
                "father-in-law and mother-in-law, and Publication 501 adds: &ldquo;Any of "
                "these relationships that were established by marriage aren&rsquo;t "
                "ended by death or divorce.&rdquo; Your parent must also have been a U.S. "
                "citizen or national, or a resident of the United States, Canada or "
                "Mexico.</p>",
                "<p>The support test counts your parent&rsquo;s own money too. IRS "
                "Publication 501 says: &ldquo;In figuring a person&rsquo;s total "
                "support, include tax-exempt income, savings, and borrowed amounts "
                "used to support that person.&rdquo; If your parent&rsquo;s Social "
                "Security, pension and savings pay for most of the residence, you "
                "may not have provided over half of their support, even though you "
                "paid a large bill.</p>",
            ]),
            ("When brothers and sisters share the cost", [
                "<p>When no one person provides over half of a parent&rsquo;s "
                "support, Publication 501 describes a multiple support agreement for "
                "&ldquo;two or more persons, each of whom would be able to claim the "
                "person as a dependent but for the support test,&rdquo; who together "
                "provide more than half of the support: they &ldquo;can agree "
                "that any one of you who individually provides more than 10% of the "
                "person&rsquo;s support, but only one, can claim that person as a "
                "dependent.&rdquo; Each of the others signs a statement agreeing not "
                "to claim your parent for that year, and the one who claims attaches "
                "a declaration to their return: &ldquo;Form 2120, Multiple Support "
                "Declaration, can be used for this purpose.&rdquo; Support given by "
                "someone who could not claim your parent, such as a friend, does not "
                "count toward that half.</p>",
                "<p>Publication 502 then sets out who may count the medical bills: "
                "&ldquo;Any medical expenses paid by others who joined you in the "
                "agreement can&rsquo;t be included as medical expenses by anyone. "
                "However, you can include the entire unreimbursed amount you paid for "
                "medical expenses.&rdquo; Its example: if you pay all of the medical "
                "bills and your siblings repay you three-quarters of them, you can "
                "include only one-quarter. If instead the siblings share the "
                "non-medical support and you alone pay the medical bills, you can "
                "include all of the unreimbursed amount you paid. How the bills are "
                "split between you therefore changes what can be deducted.</p>",
            ]),
            ("If your parent has died", [
                "<p>Publication 502 says medical expenses your parent paid before "
                "death go on their final return. The survivor or personal "
                "representative can choose to treat expenses for the "
                "parent&rsquo;s care that the estate pays within the 1-year period "
                "beginning the day after the date of death as paid by your parent "
                "when the care was given, with a statement attached to the return "
                "that they have not been and will not be claimed on the estate tax "
                "return. If your parent&rsquo;s return for the year the care was given "
                "was already filed without the expenses the estate paid, Publication "
                "502 says Form 1040-X can be filed for the year or years the expenses "
                "are treated as paid, unless the period for claiming a refund has "
                "passed; this can be an earlier year&rsquo;s return, not only the final "
                "one. If you paid the bills yourself and your parent was your "
                "dependent when the care was given or when you paid, you include "
                "them on your own Schedule A in the year you paid, before or after "
                "the death.</p>",
            ]),
            ("Where this fits", [
                "<p>A deduction lowers the tax on money already spent; it does not "
                "pay the monthly bill. "
                '<a href="/guides/assisted-living-cost-illinois/">What assisted '
                "living costs in Illinois</a> covers the bill itself, "
                '<a href="/guides/long-term-care-insurance-assisted-living-illinois/">the '
                "long-term care insurance guide</a> explains claims on a policy "
                "(what insurance pays cannot also be counted as a medical expense), and "
                '<a href="/guides/illinois-medicaid-long-term-care/">Illinois '
                "Medicaid for long-term care</a> explains when the state pays. Tax "
                "situations differ, so take these rules to a tax professional or "
                "the IRS before you file. If you are still deciding which kind of "
                "care your parent needs, the free "
                '<a href="/">six-question assessment</a> on this site gives a '
                "starting point &mdash; it asks for no name, no email and no phone "
                "number, and your answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "assisted-living-quote-checklist-illinois",
        "bridge": ("A complete quote tells you what a community will charge; it "
                   "cannot tell you which level of care your parent needs in the "
                   "first place."),
        "reviewed": "2026-12-01",
        "title": "Is This Assisted Living Quote Complete? A Checklist",
        "h1": "Is this assisted living quote complete? A checklist to take before you sign",
        # port: shortened to main's 160-character limit; the same words
        # minus "and contract" and "from state sources".
        "desc": ("Questions to ask about an Illinois assisted living quote before "
                 "a family signs: services, care levels, other charges, rate "
                 "changes and who signs."),
        "intent": "checking an assisted living price quote and contract before deciding",
        "answer": ("<strong>A quote is complete when it states, in writing, every "
                   "service your parent will get and what each costs.</strong> The "
                   "Illinois Department on Aging&rsquo;s residents&rsquo; rights "
                   "brochure, which the Department says is &ldquo;appropriate for "
                   "nursing homes and assisted living&rdquo;, says: &ldquo;You must be "
                   "given a contract that states what services are provided and how "
                   "much they cost.&rdquo; Medicare will not cover the bill. The "
                   "checklist below turns that into questions to ask before you "
                   "sign, and the state&rsquo;s free Long-Term Care Ombudsman Program "
                   "will talk to families who are still deciding."),
        "sources": srcs("idoa_resident_rights_brochure", "idoa_ltc_rights_page",
                        "idoa_state_federal_book", "idph_al_div", "idph_al_itr_form",
                        "idoa_ombudsman", "medicare_ltc_cov",
                        "ilcs_al_90_current", "iac_295_2030"),
        "body": [
            ("What the state says the contract must show", [
                "<p>Families usually get a price in pieces: a monthly figure on a "
                "brochure, a care level after an assessment, a move-in charge in an "
                "email. The Illinois Department on Aging publishes a brochure, "
                "<em>Residents&rsquo; Rights for People in Long-Term Care "
                "Facilities</em>, and its residents&rsquo; rights page says that "
                "brochure is &ldquo;appropriate for nursing homes and assisted "
                "living&rdquo;. Under the heading &ldquo;Contract information&rdquo; "
                "it says: &ldquo;You must be given a contract that states what "
                "services are provided and how much they cost.&rdquo;</p>",
                "<p>That one sentence is the test for every quote. If a service your "
                "parent will use is not written down with its price, the quote is "
                "not complete yet. The same brochure adds two lines worth knowing "
                "before you sign: &ldquo;Your facility must develop a written care "
                "plan that states all the services it provides&rdquo;, and "
                "&ldquo;The facility must give you an itemized statement at least "
                "once every 3 months.&rdquo;</p>",
                "<p>Assisted living in Illinois is licensed by the state. The "
                "Department on Aging&rsquo;s booklet <em>State &amp; Federal Programs "
                "for Older Adults</em> says &ldquo;The Illinois Department of Public "
                "Health licenses all ALFs&rdquo; and that residents are provided "
                "certain services, including &ldquo;meals, housekeeping, laundry, "
                "and assistance with activities of daily living.&rdquo; IDPH&rsquo;s "
                "Division of Assisted Living is responsible for licensing and "
                "surveying them, and its Assisted Living page links to the full "
                "Assisted Living and Shared Housing Act and to Part 295 of the "
                "Illinois Administrative Code.</p>",
                "<p>The Act lists what the contract itself must contain. Section 90 "
                "of the Assisted Living and Shared Housing Act, as it reads since 1 "
                "January 2026, requires &ldquo;the base rate to be paid by the "
                "resident and a description of the services to be provided as part "
                "of this rate&rdquo;, &ldquo;a description of any additional services "
                "to be provided for an additional fee&rdquo;, &ldquo;the fee schedules "
                "outlining the cost of any additional services&rdquo;, &ldquo;a "
                "description of the process through which the contract may be "
                "modified, amended, or terminated&rdquo;, and a statement on "
                "&ldquo;whether the establishment charges a community fee and, if so, "
                "the amount of the fee and whether it is refundable&rdquo;. The "
                "Department of Public Health&rsquo;s rule on these contracts, Section "
                "295.2030 of Part 295, adds &ldquo;The amount and purpose of any fee, "
                "charge, and deposit&rdquo; and &ldquo;The establishment&rsquo;s policy "
                "for refunding fees, charges, or deposits&rdquo;. These are the rules "
                "for assisted living and shared housing establishments licensed under "
                "that Act.</p>",
            ]),
            ("The checklist: is everything in writing?", [
                "<p>Print this page and take it to the last conversation before a "
                "decision. Each line is a question to ask; the answer belongs in the "
                "written quote or the contract, not only in a conversation.</p>"
                '<ul class="res__list">'
                "<li><strong>The base rate.</strong> What is the monthly figure, and "
                "which services does it include? Ask for the list in writing.</li>"
                "<li><strong>The care level.</strong> Which care level or tier has "
                "your parent been assessed at, what does it add each month, and which "
                "services does it pay for?</li>"
                "<li><strong>Services charged separately.</strong> Of the services "
                "the state booklet lists (meals, housekeeping, laundry and help with "
                "activities of daily living), which are in the base rate and which "
                "cost extra? Is anything else your parent will use charged on top? "
                "Each one should appear with its price.</li>"
                "<li><strong>One-time charges.</strong> Is there a move-in or "
                "community fee, and is any part of it refundable? If it is, Section "
                "90 says the contract must describe the conditions for a refund and how the "
                "refund is worked out.</li>"
                "<li><strong>Deposits and days away.</strong> What deposits are "
                "there and what are they for? Is there a charge for days your parent "
                "is away from the community? What is the refund policy?</li>"
                "<li><strong>A second person.</strong> If two people share the "
                "apartment, what does the second person pay?</li>"
                "<li><strong>The written care plan.</strong> When will it be written, "
                "and do the services in it match the services in the quote?</li>"
                "<li><strong>The bill.</strong> Will each statement be itemised, so "
                "you can match every charge to a line of the contract?</li>"
                "</ul>"
                "<p>If you are considering more than one community, ask each one the "
                "same questions and put the written answers side by side. A line "
                "missing from one quote is easier to see next to a quote that has "
                "it, and it gives you a specific question to ask before you sign.</p>",
                "<p>For what these charges typically look like, and why a statewide "
                "median cannot price any one community, see "
                '<a href="/guides/assisted-living-cost-illinois/">How much does '
                "assisted living cost in Illinois?</a></p>",
            ]),
            ("When the price changes", [
                "<p>The quote you are given is the price today. Ask the questions "
                "that decide what happens next, and ask for the answers in the "
                "contract:</p>"
                '<ul class="res__list">'
                "<li>How much written notice will you give before the base rate or a "
                "care-level charge goes up?</li>"
                "<li>Who decides that your parent has moved to a higher care level, "
                "how often are residents reassessed, and will you tell us the new "
                "charge before it starts?</li>"
                "<li>What did the monthly rate rise by in each of the last few "
                "years?</li>"
                "<li>What happens if your parent&rsquo;s needs grow beyond what this "
                "community can provide?</li>"
                "<li>Whom will you call, and when, if there is an emergency or a "
                "significant change in my parent&rsquo;s condition? Section 295.2030 "
                "says the contract must include &ldquo;The establishment&rsquo;s policy "
                "concerning notification of a relative or other individual in an "
                "emergency, significant change in the resident&rsquo;s condition, or "
                "termination of residency.&rdquo;</li>"
                "</ul>",
                "<p>Illinois sets a floor for the first question. Section 295.2030 says "
                "the contract must include &ldquo;The establishment&rsquo;s "
                "responsibility to provide at least 30 days written notice before "
                "the effective date of any change in a fee or charge.&rdquo; It makes "
                "one exception: &ldquo;A licensee is not required to provide 30 days "
                "written notice of increase to a resident whose service needs change, "
                "as documented in the resident&rsquo;s service plan&rdquo;. So the "
                "30-day written notice does not cover a higher charge that follows a "
                "documented change in your parent&rsquo;s needs; ask how and when the "
                "community tells families about that kind of increase, and ask for "
                "the answer in writing. The same section says: &ldquo;Any "
                "modifications to the contract shall be made in writing and signed "
                "by both parties.&rdquo; The Long-Term Care Ombudsman Program, below, "
                "can explain how these rules apply to the contract in front of "
                "you.</p>",
                "<p>On the last question, the state&rsquo;s own form is clear that a "
                "move-out is a formal process. IDPH&rsquo;s Assisted Living and "
                "Shared Housing Involuntary Termination of Residency form says: "
                "&ldquo;A 30-day prior written notice must be provided to the "
                "resident, resident&rsquo;s representative, or both, and to the "
                "long-term care ombudsman.&rdquo; The steps, the appeal and its "
                "deadline are in "
                '<a href="/guides/illinois-assisted-living-involuntary-move-out/">Can '
                "an Illinois assisted living make your parent move out?</a></p>",
            ]),
            ("Who signs, and who pays", [
                "<p>Look at every signature line before anyone signs. Under "
                "&ldquo;Contract information&rdquo; the Department on Aging&rsquo;s "
                "brochure says: &ldquo;Your facility must not require anyone else to "
                "sign an agreement stating they will pay for your bill unless they "
                "are your court appointed guardian.&rdquo; If a page asks an adult "
                "child to promise to pay, ask what that line means and whether it "
                "is required, and ask the ombudsman before signing it. For signing "
                "on a parent&rsquo;s behalf in a nursing home, see "
                '<a href="/guides/illinois-nursing-home-responsible-party/">Should '
                "you sign as the responsible party?</a> Once the contract is signed, "
                "make sure your parent, or you if you are their representative, has "
                "a copy: Section 295.2030 says &ldquo;A copy of the establishment "
                "contract shall be given to the resident or the resident&rsquo;s "
                "representative.&rdquo;</p>",
                "<p>Plan for who pays, too. Medicare.gov says Medicare does not pay "
                "for long-term care, and adds: &ldquo;You pay all costs for "
                "non-covered services, including most long-term care.&rdquo; It lists "
                "an assisted living facility among the places that care is "
                "given. If your parent&rsquo;s money may not last, the Department on "
                "Aging&rsquo;s booklet describes a different setting: "
                "&ldquo;The Department of Healthcare and Family Services developed "
                "the Supportive Living Program as an alternative to nursing home care "
                "for low-income older adults and persons with disabilities under "
                "Medicaid.&rdquo; It gives the HFS number as 1-800-226-0768. See "
                '<a href="/guides/illinois-supportive-living-program/">the Illinois '
                "Supportive Living Program, explained</a>.</p>",
            ]),
            ("Free help before you sign", [
                "<p>The Illinois Long-Term Care Ombudsman Program is free, and it is "
                "not only for people who already live in a facility. The Department "
                "on Aging&rsquo;s page lists, among the people it serves, "
                "&ldquo;Individuals and families who are considering long-term care "
                "facility placement as a long-term care option&rdquo;, and names "
                "&ldquo;facility regulations&rdquo; and &ldquo;residents&rsquo; "
                "rights&rdquo; among the reasons to contact an ombudsman. Call the "
                "Department on Aging&rsquo;s <strong>Senior HelpLine at "
                "1-800-252-8966 (711 TRS)</strong>. The brochure&rsquo;s back page "
                "lists, under Area 13, <strong>1-847-448-8696</strong> for the City "
                "of Evanston and <strong>1-888-401-8200</strong> for &ldquo;All "
                "except Evanston&rdquo;; other areas have their own numbers on that "
                "list, so for a community outside Evanston, check the brochure&rsquo;s "
                "list for its area or call the Senior HelpLine.</p>",
                "<p>If you are still unsure which level of care fits, the "
                '<a href="/">free six-question assessment</a> on this site can help '
                "you think it through. It asks for no name, no email and no phone "
                "number, and your answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "pay-for-memory-care-illinois",
        "bridge": ("Working out who pays for memory care is a separate question from "
                   "whether your parent needs memory care, assisted living or "
                   "something else right now."),
        "reviewed": "2026-12-01",
        "title": "How Do Families Pay for Memory Care in Illinois?",
        "h1": "How do families pay for memory care in Illinois?",
        "desc": ("What Medicare does not pay, where Illinois Medicaid can help "
                 "(Supportive Living dementia care settings and nursing homes), "
                 "VA Aid and Attendance, and insurance."),
        "intent": "how to pay for memory care or dementia care for a parent in Illinois",
        "answer": ("<strong>Mostly from the family&rsquo;s own money at first, with "
                   "public help in a few specific places.</strong> Medicare.gov says "
                   "plainly: &ldquo;Medicare doesn&rsquo;t pay for long-term "
                   "care&rdquo;. In a licensed Illinois assisted living community, the "
                   "Illinois Department of Public Health says the residents in both "
                   "assisted living and memory care areas &ldquo;are private pay "
                   "through an establishment contract&rdquo;. The places Illinois "
                   "Medicaid can help are Supportive Living settings, some of which "
                   "are certified as dementia care settings, and nursing homes. A "
                   "veteran or surviving spouse on a VA pension may qualify for Aid "
                   "and Attendance, and some parents have long-term care insurance or "
                   "a life insurance policy with long-term care or accelerated "
                   "benefits that can help."),
        "sources": srcs("medicare_ltc_cov", "idph_alz_plan", "hfs_slf",
                        "hfs_ltc_clients", "va_aa", "idoi_ltc", "mhospice"),
        "body": [
            ("What Medicare does and does not pay", [
                "<p>Medicare.gov describes long-term care, also called custodial "
                "care, as mostly help with basic personal tasks of everyday life, "
                "like dressing, bathing and using the bathroom, and says: &ldquo;Medicare "
                "doesn&rsquo;t pay for long-term care&rdquo;. It adds that "
                "&ldquo;Long-term care is different from skilled nursing facility "
                "care.&rdquo; and that, because most long-term care is non-medical, "
                "Medicare and most health insurance, including Medicare Supplement "
                "Insurance (Medigap), do not pay for long-term care services, "
                "including care in a nursing home or in the community. The same "
                "page says you can get non-medical long-term care services at home, "
                "in the community, in an assisted living facility, or in a nursing "
                "home, and that you pay all costs for non-covered services, including "
                "most long-term care.</p>",
                "<p>For dementia support while a parent still lives at home, "
                '<a href="/guides/medicare-guide-model-dementia-care/">the guide to '
                "Medicare help with dementia care and respite at home</a> covers "
                "what is available. If your parent has Medicare Part A, the hospice "
                "doctor and their regular doctor (if they have one) certify that "
                "they are terminally ill with a life expectancy of 6 months or "
                "less, and they accept comfort care instead of care to cure the "
                "illness and sign a statement choosing hospice, Medicare&rsquo;s "
                "hospice benefit is available, but Medicare.gov warns: &ldquo;You may have to pay for "
                "room and board if you live in a facility (like a nursing home) and "
                "choose to get hospice care.&rdquo; "
                '<a href="/guides/medicare-hospice-benefit-explained/">The hospice '
                "guide</a> explains the benefit.</p>",
            ]),
            ("Assisted living memory care: private pay", [
                "<p>The Illinois Department of Public Health&rsquo;s Alzheimer&rsquo;s "
                "Disease State Plan for 2026 to 2029, describing the assisted living "
                "establishments its Division of Assisted Living licenses, says the "
                "residents in both assisted living and memory care areas &ldquo;are "
                "private pay through an establishment contract.&rdquo; "
                '<a href="/guides/illinois-memory-care-assisted-living/">The guide to '
                "what Illinois requires of memory care</a> lists what to ask about "
                "the contract and the price, and "
                '<a href="/guides/assisted-living-cost-illinois/">the guide to '
                "assisted living costs in Illinois</a> covers typical charges.</p>",
            ]),
            ("Supportive Living dementia care settings: Medicaid for an assisted living model", [
                "<p>Illinois&rsquo; Supportive Living Program is run by the "
                "Department of Healthcare and Family Services (HFS) under a Medicaid "
                "waiver. IDPH&rsquo;s plan says the SLP dementia care setting program "
                "&ldquo;was developed in response to requests by providers and "
                "families for an affordable assisted living model for residents with "
                "dementia.&rdquo; IDPH&rsquo;s 2026&ndash;2029 plan also says: "
                "&ldquo;There are currently 20 SLP "
                "dementia care settings with approximately 520 apartments.&rdquo;</p>",
                "<p>HFS&rsquo;s resident fact sheet describes the program as serving "
                "older persons aged 65 and over, or persons aged 22 to 64 with "
                "physical disabilities, who would otherwise need nursing facility "
                "care. For a resident on Medicaid, the fact sheet "
                "says: &ldquo;Each Medicaid-eligible resident must have income equal "
                "to or greater than the current SSI and must contribute all but $120 "
                "(PNA) each month to the provider for lodging and meals.&rdquo; Most "
                "Medicaid residents also owe a monthly amount toward the cost of care "
                "worked out from their income, and Medicaid pays the remainder; the "
                "fact sheet shows the calculation. It also says certified providers "
                "&ldquo;can charge a different rate for private pay residents and "
                "must accept the Department's rate for services rendered on behalf "
                "of Medicaid-eligible persons.&rdquo;</p>",
                "<p>With about 20 such settings statewide when the plan was written, "
                "check before you count on one. "
                '<a href="/guides/illinois-supportive-living-program/">The guide to '
                "the Supportive Living Program</a> explains who qualifies and what "
                "HFS&rsquo;s Cook County list showed near Evanston. HFS&rsquo;s fact "
                "sheet gives its Bureau of Long-Term Care numbers: 217-782-0545, or "
                "844-528-8444 toll free.</p>",
            ]),
            ("Nursing home care: Illinois Medicaid long-term care", [
                "<p>When a parent with dementia needs nursing home care, Illinois "
                "Medicaid can pay. HFS says payment for long-term nursing home "
                "services may be available from the state, and: &ldquo;If you want "
                "the state to pay for your nursing home care, you must:&rdquo; apply "
                "for medical benefits through the Department of Human Services, and "
                "obtain a needs screening through the Department on Aging or the "
                "Department of Human Services.</p>",
                "<p>The rules on income, assets, the spouse at home and gifts made "
                "before applying matter a great deal here. "
                '<a href="/guides/illinois-medicaid-long-term-care/">The guide to '
                "Illinois Medicaid long-term care</a> explains spend-down, "
                '<a href="/guides/illinois-medicaid-look-back-period/">the look-back '
                "guide</a> covers gifts and transfers, and "
                '<a href="/guides/illinois-medicaid-estate-recovery/">the estate '
                "recovery guide</a> covers what the state may claim later.</p>",
            ]),
            ("Veterans and surviving spouses: Aid and Attendance", [
                "<p>VA.gov says: &ldquo;VA Aid and Attendance or Housebound benefits "
                "provide monthly payments added to the amount of a monthly VA pension "
                "for qualified Veterans and survivors.&rdquo; It applies only to "
                "someone who gets a VA pension and meets at least one of its "
                "requirements, one of which is: &ldquo;You need another person to "
                "help you perform daily activities, like bathing, feeding, and "
                "dressing&rdquo;. VA.gov adds: &ldquo;Note: You can&rsquo;t get Aid "
                "and Attendance benefits and Housebound benefits at the same "
                "time.&rdquo; "
                '<a href="/guides/va-aid-and-attendance-benefit/">The guide to Aid '
                "and Attendance</a> explains the pension rules and how to apply, and "
                '<a href="/guides/va-nursing-home-and-respite-care/">the guide to VA '
                "nursing home and respite care</a> covers care the VA provides "
                "itself.</p>",
            ]),
            ("Long-term care insurance and life insurance", [
                "<p>The Illinois Department of Insurance says: &ldquo;Someone with a "
                "prolonged physical illness, a disability or a cognitive impairment "
                "such as Alzheimer's disease often needs long-term care.&rdquo; It "
                "lists among long-term care services &ldquo;care in a nursing home or "
                "care in an assisted living facility&rdquo;. Under its heading on "
                "where to look for long-term care insurance, it says: &ldquo;You "
                "can also get long-term care benefits through a life insurance "
                "policy.&rdquo;, meaning a policy bought with long-term care "
                "benefits. An ordinary life policy your parent already owns pays "
                "them only if it includes such a benefit. What a particular policy pays for, and when, is set "
                "by the policy, so ask the insurance company in writing whether it "
                "covers memory care in assisted living and what your parent must "
                "show to start a claim.</p>",
                "<p>"
                '<a href="/guides/long-term-care-insurance-assisted-living-illinois/">The '
                "guide to long-term care insurance and assisted living</a> lists the "
                "questions to ask, and "
                '<a href="/guides/life-insurance-pay-for-assisted-living-illinois/">the '
                "guide to using life insurance for assisted living</a> covers "
                "accelerated death benefits, viatical settlements and cash value, "
                "and what each can do to Medicaid.</p>",
            ]),
            ("Putting it together", [
                "<p>If your parent will pay privately at first and may need Medicaid "
                "later, it helps to know early which settings near you take "
                "Medicaid. For help with Medicare questions, "
                '<a href="/guides/illinois-senior-health-insurance-program/">the guide '
                "to Illinois&rsquo; Senior Health Insurance Program</a> explains how "
                "to reach a counsellor.</p>",
                "<p>If you are not sure memory care is the right level of care, the "
                '<a href="/">free six-question assessment</a> on this site can help '
                "you think it through. It asks for no name, no email and no phone "
                "number, and your answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-life-plan-contracts",
        "bridge": ("A contract tells you what happens if care is needed later. It "
                   "cannot tell you which level of living fits your parent now."),
        "reviewed": "2026-12-01",
        "title": "Illinois Life Plan Contracts and Entrance Fees, Explained",
        "h1": "Life Plan contracts and entrance fees in Illinois, explained",
        "desc": ("Is an entrance fee refundable? What Illinois&rsquo; life care law "
                 "requires, the 14-day right to cancel, the refund notice, and what "
                 "to ask before you tour."),
        "intent": "Life Plan community entrance fee and contract question",
        "answer": ("<strong>What an entrance fee buys, and whether any of it comes "
                   "back, depends on the contract.</strong> In Illinois, a contract "
                   "that pairs an entrance fee with personal, nursing or medical care "
                   "for life, or for more than a year, is a &ldquo;life care "
                   "contract&rdquo;. The community needs a permit from the Illinois "
                   "Department of Public Health, must give you a statement of its "
                   "finances before you pay, and must let you cancel within 14 days "
                   "for a full refund. If the entrance fee is refundable, it must "
                   "also give you a signed paper notice showing how long its refunds "
                   "have taken. The law sets no deadline for paying a refund: the "
                   "amount and the date are whatever your contract says."),
        "sources": srcs("lcfa_2", "lcfa_5", "lcfa_5_1", "lcfa_5_2", "lcfa_6",
                        "lcfa_7", "lcfa_9", "lcfa_12", "iac_lc_396_50",
                        "idph_lifecare"),
        "body": [
            ("Is this community covered by Illinois&rsquo; life care law?", [
                "<p>Not every independent-living community is. Illinois&rsquo; Life "
                "Care Facilities Act covers a contract that does all three of these "
                "things:</p>"
                '<ul class="res__list">'
                "<li>is conditioned on an entrance fee, paid at the start or "
                "promised for later;</li>"
                "<li>provides food, shelter and laundry, plus nursing, medical or "
                "personal care services;</li>"
                "<li>runs for life, or for more than one year.</li></ul>",
                "<p>A community offering that kind of contract needs a life care "
                "permit from the Illinois Department of Public Health (IDPH). "
                "A community that enters into or extends one without a permit is "
                "guilty of a Class A misdemeanor.</p>",
                "<p>A rental community with no entrance fee falls outside this law. "
                "Names such as Life Plan community or continuing care retirement "
                "community are what communities call themselves; the law looks at "
                "the contract.</p>",
                "<p><strong>How to check.</strong> IDPH says about 90 facilities or "
                "campus communities in Illinois hold life care permits, with more "
                "than 23,000 living units, most of them in the greater Chicago area. "
                "To find out whether a community holds a permit today, IDPH asks you "
                "to contact its Life Care Program (DPH.Lifecare@Illinois.gov) with "
                "the community&rsquo;s name and address. A permit is not a rating: "
                "the law requires every permit to state that it "
                "&ldquo;neither constitutes approval, recommendation or "
                "endorsement&rdquo; by the Department.</p>"
            ]),
            ("What the two fees pay for", [
                "<p>Most of these contracts pair an entrance fee with a monthly fee. "
                "What each one covers, and how much future care the entrance fee "
                "secures, is written in the contract and its fee schedule, not in "
                "state law. Two communities can use the same words for very "
                "different promises, so read what the contract says happens to the "
                "monthly fee if your parent later needs assisted living, memory care "
                "or nursing care.</p>"
            ]),
            ("Will you get the entrance fee back, and when?", [
                "<p>That depends entirely on the contract. Find four answers in the "
                "refund clause:</p>"
                '<ol class="res__list">'
                "<li>How much comes back.</li>"
                "<li>Whether that amount shrinks the longer you live there.</li>"
                "<li>When it is paid, and whether payment waits for the apartment to "
                "be resold.</li>"
                "<li>Who receives it: your parent, a spouse, or the estate.</li></ol>",
                "<p><strong>The refund notice Illinois has required since 1 January "
                "2025.</strong> Before you sign a refundable life care contract or "
                "pay anything, the community must give you a notice printed on "
                "paper, titled &ldquo;ENTRY FEE REFUNDS: CONSUMER NOTICE&rdquo;, "
                "and you sign it before the contract. For the last full calendar "
                "year it shows:</p>"
                '<ul class="res__list">'
                "<li>the average and the median number of months its refunds "
                "took;</li>"
                "<li>of contracts still waiting for a refund at the end of that "
                "year, the share waiting more than 24, 36 and 60 months;</li>"
                "<li>how many contracts were waiting, and how many refunds were "
                "paid.</li></ul>",
                "<p>The notice must also say that past refund times may not predict "
                "yours, and that your ability to collect the full calculated refund "
                "&ldquo;may be modified or nullified pending market conditions, any "
                "future sale of this organization, or in the event of "
                "bankruptcy.&rdquo; Current residents with refundable contracts, "
                "former residents still waiting for a refund, and their estates can "
                "ask for the latest figures.</p>",
                "<p><strong>When the waiting time starts.</strong> In the section on "
                "this notice, the law says that, for determining when a refund is "
                "due, the clock starts once the apartment has been permanently "
                "vacated, returned to resalable condition and the resident owes "
                "nothing (balances that Medicare, Medicaid or Medicare managed care "
                "will pay do not count), or 30 days after it is permanently vacated "
                "with nothing owed, whichever is shorter. Delays caused by estate "
                "problems outside the community&rsquo;s control, such as probate "
                "challenges, are left out of the figures. Even so, the law sets no "
                "number of days or months within which a refund must be paid; only "
                "your contract can do that.</p>",
                "<p>A community that does not give this notice can be fined at least "
                "$500, at IDPH&rsquo;s discretion. If you were not given one before "
                "signing a refundable contract, tell IDPH&rsquo;s Life Care "
                "Program.</p>",
                "<p><strong>If the community wants to use an empty apartment for "
                "something else</strong>, such as storage or an exam room, while "
                "someone is still waiting for that apartment&rsquo;s refund, the "
                "people owed the refund must first sign an agreement titled "
                "&ldquo;ENTRY FEE REFUND DELAYS: CONSUMER NOTICE&rdquo;, which can "
                "run up to a set date and warns that it may delay the resale and the "
                "refund. The rights in that section cannot be waived.</p>"
            ]),
            ("What Illinois law protects, and what it leaves to you", [
                "<p><strong>The law and IDPH&rsquo;s rules require:</strong></p>"
                '<ul class="res__list">'
                "<li>A life care permit from IDPH.</li>"
                "<li>A financial disclosure statement showing the community&rsquo;s "
                "financial condition, including its short-term assets and "
                "liabilities, at or before signing and before you pay "
                "anything.</li>"
                "<li>A 14-day right to cancel without penalty, with everything you "
                "paid fully refunded. The 14 days begin on the first full calendar "
                "day after the last of three events: signing the contract, paying a "
                "first deposit or application fee, or receiving the financial "
                "disclosure statement. No one can be required to move in before the "
                "14 days end.</li>"
                "<li>For a refundable contract, the signed refund notice described "
                "above.</li>"
                "<li>For an apartment no one has lived in before, entrance fee "
                "payments go into escrow and are released to the community in "
                "stages as sales and construction milestones are met.</li>"
                "<li>An escrow account or letter of credit at an Illinois financial "
                "institution holding at least the next six months of principal and "
                "interest on the community&rsquo;s first mortgage or other long-term "
                "financing.</li>"
                "<li>An audited financial statement sent to IDPH every year, within "
                "120 days after the end of the community&rsquo;s fiscal year, and an "
                "immediate written report to IDPH of any change in its finances "
                "that could threaten its ability to keep operating or meet its "
                "obligations to residents.</li>"
                "<li>If IDPH&rsquo;s Director has reason to believe a community may "
                "be unable to keep its contracts, a court action filed through the "
                "Attorney General on behalf of the State and residents.</li></ul>",
                "<p><strong>The law leaves to your contract:</strong></p>"
                '<ul class="res__list">'
                "<li>How much of the entrance fee is refunded, and by when.</li>"
                "<li>What happens when care needs change.</li>"
                "<li>What happens if your parent can no longer pay.</li>"
                "<li>How much the monthly fee can rise.</li></ul>",
                "<p>A permit is not an endorsement, and the refund notice itself "
                "warns that a refund may be reduced or lost if the community is sold "
                "or goes bankrupt. Everything else you have to ask, and the "
                "questions below cover it.</p>"
            ]),
            ("When care needs change", [
                "<p>This is the promise you are paying for, so get it in writing. "
                "The contract, not the life care law, decides:</p>"
                '<ul class="res__list">'
                "<li>whether your parent has priority for a place in the "
                "campus&rsquo;s assisted living, memory care or nursing care, or "
                "joins a waitlist;</li>"
                "<li>what happens if no place is free: care elsewhere, and who pays "
                "for it;</li>"
                "<li>who decides that a move is needed, and what say your parent, "
                "the family and the doctor have;</li>"
                "<li>what the monthly fee becomes after a move;</li>"
                "<li>what happens to the apartment, and to a spouse who stays in "
                "it.</li></ul>",
                "<p>Where a campus includes a nursing home, IDPH&rsquo;s rule says "
                "that part must also meet the Nursing Home Care Act and its rules. "
                "Inspection records of licensed care settings are public: "
                '<a href="/guides/check-illinois-inspection-records/">how to check '
                "an Illinois care community&rsquo;s inspection record</a> shows "
                "where to look.</p>"
            ]),
            ("If the money runs out", [
                "<p>Illinois&rsquo; life care law does not answer this, so the "
                "contract has to. Ask before you sign:</p>"
                '<ul class="res__list">'
                "<li>Does the contract promise any help if your parent can no longer "
                "pay the monthly fee? Is it a written promise or a policy that can "
                "change?</li>"
                "<li>If Medicaid might pay for nursing care later, does the "
                "campus&rsquo;s nursing care accept Medicaid?</li></ul>",
                "<p>How a refundable entrance fee would count if your parent later "
                "applies for Medicaid is not answered here. Ask an attorney who "
                "practices elder law in Illinois before signing.</p>"
            ]),
            ("Ten questions to ask before you tour", [
                "<p><strong>Ask them to send these first:</strong></p>"
                '<ol class="res__list">'
                "<li>Do you hold a life care permit from IDPH? Then confirm it with "
                "IDPH&rsquo;s Life Care Program.</li>"
                "<li>Your financial disclosure statement and your latest audited "
                "financial statement.</li>"
                "<li>A sample contract and the residents&rsquo; handbook. If the two "
                "disagree, which one controls?</li>"
                "<li>If any contract is refundable, your &ldquo;ENTRY FEE REFUNDS: "
                "CONSUMER NOTICE&rdquo; with the latest figures.</li>"
                "<li>The fee schedule, and how the monthly fee changed in each of "
                "the last five years.</li></ol>",
                "<p><strong>Ask on the visit:</strong></p>"
                '<ol class="res__list" start="6">'
                "<li>Exactly how much of the entrance fee comes back, to whom, and "
                "by what date? If the contract sets no date, what does payment wait "
                "for?</li>"
                "<li>If care is needed, is a place promised or waitlisted, who "
                "decides, and what does the monthly fee become?</li>"
                "<li>What happens if we can no longer pay, and does your nursing "
                "care accept Medicaid?</li>"
                "<li>Can we talk with two residents about what surprised them after "
                "they moved in?</li></ol>",
                "<p><strong>Before signing:</strong></p>"
                '<ol class="res__list" start="10">'
                "<li>Have an attorney who practices elder law in Illinois read the "
                "contract, and keep a copy of everything you sign. The 14-day "
                "cancellation clock starts after the last of signing, paying, or "
                "receiving the financial disclosure statement.</li></ol>"
            ]),
            ("Where this fits", [
                "<p>Still deciding whether independent living suits at all? Start "
                'with <a href="/guides/independent-living-evanston/">Independent '
                "living in Evanston and the North Shore, explained</a>. If the "
                "question is care rather than housing, see "
                '<a href="/guides/levels-of-senior-care-explained/">the levels of '
                "senior care explained</a>.</p>",
                "<p>This page explains Illinois law in plain words, from the "
                "sources listed below. It is not legal advice, and it cannot tell "
                "you whether a particular contract is right for your family.</p>"
            ])
        ]
    },
    {
        "slug": "illinois-hire-family-member-caregiver",
        "bridge": ("Knowing a relative can be the paid aide is a different question "
                   "from knowing whether your parent will qualify for the programme "
                   "that pays for one."),
        "reviewed": "2026-12-01",
        "title": "Can a Family Member Get Paid to Care for My Parent in Illinois?",
        "h1": "Can a family member get paid to care for my parent in Illinois?",
        "desc": ("Illinois&rsquo;s Community Care Program lets some in-home service "
                 "providers hire a relative, including a spouse, as a paid Home "
                 "Care Aide. What the state requires."),
        "intent": "paid family caregiving at home in Illinois",
        "answer": ("<strong>Yes, if your parent is enrolled in the Illinois Department "
                   "on Aging&rsquo;s Community Care Program</strong> (for people 60 or "
                   "older who meet its eligibility rules) and their In-Home Service "
                   "provider is one that hires relatives: the Department says "
                   "providers taking part in the program &ldquo;may choose to hire any "
                   "family member (including a spouse), a Power of Attorney, "
                   "representative payee, legal guardian, friend or neighbor&rdquo; as "
                   "a Home Care Aide. That relative has to meet the conditions the "
                   "Department sets &mdash; qualifications, a background check, 24 "
                   "hours of pre-service training, and supervision by the provider "
                   "&mdash; and the Department adds: "
                   "&ldquo;Not all In-Home Service providers employ family members "
                   "as home care aides.&rdquo; Your local Care Coordination Unit "
                   "can tell you which ones near you do. The Department on Aging&rsquo;s two pages cover "
                   "only the Community Care Program; they do not say whether any "
                   "other route pays a relative."),
        "sources": srcs("idoa_homemaker", "idoa_ccp", "hfs_elderly"),
        "body": [
            ("What the state actually allows", [
                "<p>Families searching for this usually assume the answer is no "
                "&mdash; that paid help means a stranger. Illinois&rsquo; "
                "Community Care Program says otherwise. On its In-Home Service page, "
                "the Department on Aging states: &ldquo;In-Home Service providers "
                "participating in the Community Care Program may choose to hire any "
                "family member (including a spouse), a Power of Attorney, "
                "representative payee, legal guardian, friend or neighbor who meets "
                "qualifications, passes a background check, completes 24-hours of "
                "pre-service training, and agrees to be supervised by the "
                "provider.&rdquo;</p>",
                "<p>Read that sentence closely, because the employer in it is the "
                "<strong>provider</strong>, not your parent. A relative who takes "
                "this on becomes an employee of the In-Home Service provider agency, "
                "paid and supervised by that agency, rather than someone your parent "
                "pays directly out of pocket. That matters for how the arrangement "
                "is set up and who is responsible for the training and the "
                "background check below.</p>",
                "<p>It also is not automatic everywhere. The same page says: "
                "&ldquo;Not all In-Home Service providers employ family members as "
                "home care aides.&rdquo; and that &ldquo;Your Care Coordination Unit "
                "(CCU) will discuss options with you and you are free to change "
                "your mind at any time.&rdquo; Find the CCU that covers your area "
                "with the Department on Aging&rsquo;s map tool, or ask the Senior "
                "HelpLine, and ask which of its providers hire relatives before you "
                "assume any one of them will.</p>",
            ]),
            ("The background check and training a relative must complete", [
                "<p>A family member hired this way goes through the criminal "
                "background check the Department requires for every applicant. "
                "The Department on Aging says In-Home Service providers "
                "&ldquo;are mandated to follow the requirements of Public Act "
                "91-0598&rdquo;, and that &ldquo;No In-Home Service provider shall "
                "knowingly hire any individual or retain an employee in a Home Care "
                "Aide position who has been convicted of committing or attempting "
                "to commit any of the crimes under the Criminal Code of "
                "1961.&rdquo; It adds: &ldquo;The provider must initiate, on each "
                "applicant's behalf, a Non-Fingerprint Criminal History Check upon a "
                "conditional offer of employment.&rdquo;</p>",
                "<p>On top of the background check, the Department says a relative "
                "hired this way must meet qualifications, complete 24 hours of "
                "pre-service training and agree to be supervised by the provider. "
                "Build the time for the background check and training into "
                "your plan &mdash; a relative cannot start providing paid hours on "
                "day one.</p>",
            ]),
            ("Your parent still has to qualify for the programme itself", [
                "<p>Hiring a relative is a feature of the Community Care Program; "
                "it is not a separate benefit your parent can get on its own. Your "
                "parent still has to meet the programme&rsquo;s own eligibility "
                "rules: 60 or older, a U.S. citizen or eligible non-citizen, an "
                "Illinois resident, non-exempt assets of $17,500 or less, an "
                "assessed need for long-term care measured by the state&rsquo;s "
                "Determination of Need assessment, and applying for Medicaid and "
                "enrolling if eligible. "
                '<a href="/guides/illinois-community-care-program/">The guide to '
                "the Community Care Program</a> covers that eligibility test and how "
                "the assessment works in full; this guide only covers the question "
                "of who can be paid once your parent is in it.</p>",
                "<p>To find out whether your parent qualifies, or to ask a Care "
                "Coordination Unit whether it hires family members, call the "
                "<strong>Senior HelpLine at " + F["ccp_line"] + "</strong> (711 TRS "
                "for deaf and speech-impaired callers).</p>",
                "<p>If your parent already gets Medicaid home and community-based "
                "services through a managed care plan, the state&rsquo;s Medicaid "
                "agency says: &ldquo;Customers who get their HCBS waiver services "
                "through an Illinois Medicaid Managed Care Organization (MCO) should "
                "contact their care coordinator about the need for in home services "
                "and for assistance with a referral.&rdquo; Start with the plan&rsquo;s "
                "care coordinator in that case.</p>",
            ]),
            ("What this guide could not verify", [
                "<p>Neither the Department on Aging&rsquo;s In-Home Service page "
                "nor its Community Care Program page states an hourly wage or pay "
                "rate for a Home Care Aide, related or not. This guide will not "
                "publish a number it could not read off a state page. Ask the "
                "specific In-Home Service provider what it pays before your "
                "relative agrees to take the job; neither state page says what the "
                "aide is paid.</p>",
            ]),
            ("If this isn't the right fit", [
                "<p>A paid relative works for help with household tasks and "
                "personal care while your parent is safe to stay home. If the "
                "concern has moved from <em>help</em> to <em>safety</em> &mdash; "
                "wandering, falls, a home that can no longer be adapted &mdash; "
                "an in-home aide, related or not, is not the tool for that. "
                '<a href="/guides/levels-of-senior-care-explained/">Assisted '
                "living, memory care, skilled nursing and rehabilitation &mdash; "
                "what is the difference?</a> sets out what each setting actually "
                "provides.</p>",
                "<p>Within the same Community Care Program, the Department on "
                "Aging lists two services aimed at those worries for participants: "
                "&ldquo;Emergency Home Response Service (EHRS) is a 24-hour emergency "
                "communication link to assistance outside the home for older adults "
                "with documented health and safety needs and mobility "
                "limitations.&rdquo; and &ldquo;Adult Day Service is designed "
                "especially for older adults who want to remain in the community but "
                "who cannot be home alone during the day due to a physical, social, "
                "and/or mental impairment.&rdquo; Ask the CCU whether either fits.</p>",
                "<p>If you are not sure which of those describes your parent, the "
                '<a href="/">free six-question assessment</a> on this site can help '
                "you think it through. It asks for no name, no email and no phone "
                "number, and your answers never leave your device.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-assisted-living-rate-increase",
        "bridge": ("Knowing the notice rules tells you whether a new charge was "
                   "handled properly. It does not tell you whether the new care "
                   "level matches what your parent needs now."),
        "reviewed": "2026-12-01",
        "title": "Assisted Living Raised the Rate After a Reassessment? Illinois Rules",
        "h1": "Your parent&rsquo;s assisted living raised the rate after a reassessment: what Illinois requires",
        "desc": ("How Illinois assisted living sets care levels, the 30 days&rsquo; "
                 "written notice before a fee changes, its one exception, and what "
                 "to ask."),
        "intent": "assisted living raised monthly charge after level of care reassessment Illinois notice",
        "answer": ("<strong>Illinois requires the contract to promise at least 30 "
                   "days&rsquo; written notice before any fee or charge changes, with "
                   "one exception: the community does not have to give that notice of "
                   "an increase to a resident whose service needs change, as "
                   "documented in the resident&rsquo;s service plan.</strong> Care "
                   "needs are set by a comprehensive assessment by a physician, "
                   "physician assistant or advanced practice registered nurse, done "
                   "before admission, at least once a year, and again when a "
                   "significant change in your parent&rsquo;s condition is identified. "
                   "The service plan built from it is agreed between the community, "
                   "your parent and their representative, and you can ask for a copy "
                   "of the latest assessment and service plan."),
        "sources": srcs("ilcs_al_10_cur", "ilcs_al_15_cur", "ilcs_al_90_cur", "iac_al_2030", "iac_al_4000",
                        "idph_al_div"),
        "body": [
            ("Who these rules cover", [
                "<p>This page is about assisted living and shared housing "
                "establishments licensed by the Illinois Department of Public Health "
                "under the Assisted Living and Shared Housing Act, and about the "
                "contract each resident signs with one. The Act&rsquo;s definition "
                "leaves out nursing homes licensed under the Nursing Home Care Act and "
                "Supportive Living facilities, which work under other rules. In a "
                "Life Plan or continuing care community, the Act covers only the part "
                "licensed as assisted living under it.</p>"
            ]),
            ("How the care level is set", [
                "<p>Under the Act, a comprehensive assessment of your parent&rsquo;s "
                "physical, cognitive and psychosocial condition is completed by a "
                "physician, a physician assistant or an advanced practice registered "
                "nurse:</p>"
                '<ul class="res__list">'
                "<li>before admission;</li>"
                "<li>at least once a year;</li>"
                "<li>and again when a significant change in your parent&rsquo;s "
                "condition is identified, including a diagnosis of Alzheimer&rsquo;s "
                "disease or a related dementia.</li></ul>",
                "<p>From the assessment, a written service plan is developed and "
                "agreed by the community, your parent and their representative, if "
                "they have one. It is reviewed at least once a year, or more often "
                "when your parent&rsquo;s condition, preferences or service needs "
                "change, and it is the basis for the contract. Your parent and their "
                "representative can ask for a copy of the most recent assessment, "
                "any supplemental assessment the community made, and the service "
                "plan.</p>",
                "<p>IDPH&rsquo;s rule adds two points. A community may use its own "
                "tools to evaluate residents, but its own evaluation does not replace "
                "the required assessment. And it is the responsibility of the "
                "resident or their representative to have the assessments and "
                "reassessments completed.</p>",
                "<p>The law does not set the price of a care level. What each level "
                "or added service costs is in the contract&rsquo;s fee schedules, "
                "below.</p>"
            ]),
            ("What notice the community must give", [
                "<p>IDPH&rsquo;s rule for these contracts says the contract must "
                "include the community&rsquo;s responsibility to give at least 30 "
                "days&rsquo; written notice before the effective date of any change "
                "in a fee or charge.</p>",
                "<p>The same rule adds one exception: the community does not have to "
                "give 30 days&rsquo; written notice of an increase to a resident "
                "whose service needs change, as documented in the resident&rsquo;s "
                "service plan. So a higher charge that follows a reassessment can "
                "start sooner, but only where the change in needs is written into "
                "the service plan.</p>",
                "<p>If your parent&rsquo;s service needs have not changed, as "
                "documented in the service plan, every increase, including a general "
                "rise in the base rate, needs 30 days&rsquo; written notice. The rule "
                "does not say whether a general rise or an unrelated new fee that "
                "arrives at the same time as a documented change in needs is also "
                "exempt. Ask the community in writing which part of the new charge "
                "comes from the change in the service plan, and when it gave written "
                "notice of the rest.</p>"
            ]),
            ("What the contract has to show", [
                "<p>Illinois law lists what every assisted living contract must "
                "contain. The items that matter for a rate question are:</p>"
                '<ul class="res__list">'
                "<li>the base rate and the services it covers;</li>"
                "<li>any additional services provided for an additional fee, and the "
                "fee schedules for them;</li>"
                "<li>how the contract can be modified, amended or ended;</li>"
                "<li>the community&rsquo;s complaint resolution process, and notice "
                "that the Illinois Department on Aging&rsquo;s Senior Helpline takes "
                "complaints;</li>"
                "<li>the amount and purpose of every fee, charge and deposit, and the "
                "refund policy for them.</li></ul>",
                "<p>Your parent or their representative must be given a copy of the "
                "contract. IDPH&rsquo;s rule also says that any modifications to the "
                "contract are made in writing and signed by both parties.</p>"
            ]),
            ("What to do when a new charge arrives", [
                '<ol class="res__list">'
                "<li><strong>Ask for the papers.</strong> Request a copy of the most "
                "recent assessment and the updated service plan, and the fee schedule "
                "in your parent&rsquo;s contract.</li>"
                "<li><strong>Check the reason.</strong> Does the updated service plan "
                "record a change in your parent&rsquo;s service needs? Ask in writing "
                "which part of the new charge comes from that change, and when you "
                "were given 30 days&rsquo; written notice of the rest.</li>"
                "<li><strong>Check the price.</strong> Is the new charge the amount "
                "the fee schedule gives for the new level or service?</li>"
                "<li><strong>Ask about the plan.</strong> The service plan is meant "
                "to be agreed with your parent and their representative. If you "
                "disagree with what it says your parent needs, say so in writing and "
                "ask for it to be reviewed.</li>"
                "<li><strong>Use the complaint route.</strong> Start with the "
                "community&rsquo;s own complaint process named in the contract. IDPH&rsquo;s "
                "rule says the contract must also give notice of the Department on "
                "Aging&rsquo;s Senior Helpline and the Long-Term Care Ombudsman Program "
                "for help with complaints. "
                '<a href="/guides/illinois-care-facility-complaint/">How to file a '
                "complaint about an Illinois care facility</a> explains the state "
                "routes if that does not settle it.</li></ol>"
            ]),
            ("Before your parent moves in", [
                "<p>Ask for the fee schedule for every care level, how often "
                "residents are reassessed, and how much the base rate rose in each of "
                "the last few years. "
                '<a href="/guides/assisted-living-quote-checklist-illinois/">Is this '
                "assisted living quote complete?</a> is a printable list of what to "
                "ask before signing.</p>",
                "<p>This page explains Illinois rules in plain words, from the "
                "sources listed below. It is not legal advice.</p>"
            ])
        ]
    },
    {
        "slug": "assisted-living-money-runs-out-illinois",
        "bridge": ("Knowing what happens when the money runs out is a different "
                   "question from knowing which level of care your parent needs "
                   "now."),
        "reviewed": "2026-12-02",
        "title": "When a Parent's Money Runs Out in Illinois Assisted Living",
        "h1": "What happens when your parent&rsquo;s money runs out in an Illinois assisted living?",
        "desc": ("Medicare does not pay for assisted living. What Illinois offers "
                 "instead: the Supportive Living Program, nursing home Medicaid, "
                 "notice rules and what to ask."),
        "intent": "running out of money to pay for assisted living in Illinois",
        "answer": ("<strong>Medicare will not take over the bill.</strong> Medicare.gov "
                   "says: &ldquo;You pay all costs for non-covered services, including "
                   "most long-term care&rdquo;, and lists an assisted living facility "
                   "among the places that care is given. In Illinois, the Medicaid route "
                   "that looks most like assisted living is the "
                   "<strong>Supportive Living Program</strong>, which the state&rsquo;s "
                   "Medicaid agency describes as &ldquo;an alternative to nursing home "
                   "care for low-income older persons and persons with physical "
                   "disabilities under Medicaid&rdquo;. It is provided by Supportive "
                   "Living settings that HFS certifies, so the question to ask before your "
                   "parent moves anywhere is whether that building is one. Where care "
                   "needs are higher, Illinois Medicaid can pay for a nursing home. An "
                   "assisted living or shared housing establishment that wants a resident "
                   "to leave has to follow a written-notice and appeal process overseen by "
                   "the Illinois Department of Public Health; certified Supportive Living "
                   "settings are exempt from the law behind that process."),
        "sources": srcs("medicare_ltc_cov", "hfs_slp", "hfs_slf", "hfs_ltc_clients",
                        "idoa_state_federal_book", "idph_al_itr_form", "hfs_slp_complaint",
                        "idoa_ombudsman"),
        "body": [
            ("Medicare and most health insurance will not step in", [
                "<p>Families often hope that when savings run low, Medicare will "
                "start to pay. It will not. Medicare.gov&rsquo;s long-term care page "
                "says: &ldquo;Medicare doesn&rsquo;t pay for long-term care&rdquo;. "
                "It explains that most long-term care helps with everyday personal "
                "tasks such as dressing and bathing, and that &ldquo;Medicare and "
                "most health insurance, including Medicare Supplement Insurance "
                "(Medigap), don&rsquo;t pay for long-term care services, including "
                "care in a nursing home or in the community.&rdquo; The same page "
                "says: &ldquo;You can get non-medical long-term care services at "
                "home, in the community, in an assisted living facility, or in a "
                "nursing home.&rdquo;</p>",
                "<p>Medicare.gov points to the other route: although people are not "
                "eligible for long-term care under Medicare, they may be eligible "
                "for it through Medicaid if they meet their state&rsquo;s "
                "eligibility requirements, or they can buy private long-term care "
                "insurance. In Illinois, Medicaid reaches assisted-living-style care "
                "through one programme in particular.</p>",
                "<p>Short stays are a different matter. The same page says: "
                "&ldquo;Long-term care is different from skilled nursing facility "
                "care.&rdquo; What Medicare can pay for a skilled nursing stay, for "
                "example after a hospital stay, is in "
                '<a href="/guides/does-medicare-pay-for-senior-care/">Does Medicare '
                "pay for assisted living or nursing home care?</a></p>",
            ]),
            ("Illinois&rsquo; Supportive Living Program", [
                "<p>The Illinois Department of Healthcare and Family Services (HFS) "
                "runs the Supportive Living Program. Its page says: &ldquo;Illinois "
                "developed the Supportive Living Program (SLP) as an alternative to "
                "nursing home care for low-income older persons and persons with "
                "physical disabilities under Medicaid.&rdquo; HFS has a waiver to pay "
                "for services Medicaid does not routinely cover, which it lists as "
                "&ldquo;personal care, homemaking, laundry, medication assistance, "
                "social and health activities, recreation, and 24-hour staff to meet "
                "residents' scheduled and unscheduled needs.&rdquo; It adds: "
                "&ldquo;The resident is responsible for paying the cost of room and "
                "board at the facility.&rdquo;</p>",
                "<p>It is not open to everyone who runs short of money. HFS&rsquo;s "
                "resident fact sheet describes it as serving &ldquo;older persons (65 +) "
                "or persons with physical disabilities (ages 22-64)&rdquo;, and says "
                "the aim is to serve &ldquo;persons who would otherwise need nursing "
                "facility care.&rdquo;</p>",
                "<p>Supportive Living is provided by settings that HFS certifies, and "
                "HFS lists the Assisted Living and Shared Housing Act among the laws "
                "certified providers are exempt from. HFS&rsquo;s fact sheet says "
                "&ldquo;Certified providers can charge a different rate for private "
                "pay residents and must accept the Department's rate for "
                "services rendered on behalf of Medicaid-eligible persons.&rdquo; So "
                "a certified Supportive Living setting can have residents who pay "
                "privately and residents covered by Medicaid.</p>",
                "<p>Supportive Living is not free. The fact sheet says &ldquo;All SLP "
                "residents will have a monthly room and board charge&rdquo; and that "
                "&ldquo;Each Medicaid-eligible resident must have income equal to or "
                "greater than the current SSI and must contribute all but $120 (PNA) "
                "each month to the provider for lodging and meals.&rdquo; Savings count "
                "too: &ldquo;Additionally, all excess resources will be counted "
                "towards the cost of care.&rdquo; How the "
                "rest of a resident&rsquo;s share is worked out, with HFS&rsquo;s "
                "own example, is in "
                '<a href="/guides/illinois-supportive-living-program/">the '
                "Supportive Living Program, explained</a>. For more information, the "
                "Department on Aging&rsquo;s booklet gives the HFS number as "
                "<strong>1-800-226-0768</strong> (TTY 1-866-214-8325), and the fact "
                "sheet gives HFS&rsquo;s Bureau of Long-Term Care as "
                "<strong>217-782-0545 or 844-528-8444</strong> (toll free).</p>",
            ]),
            ("When care needs are higher: a nursing home under Medicaid", [
                "<p>For a parent who needs more care than a Supportive Living "
                "setting provides, HFS&rsquo;s long-term care page says: "
                "&ldquo;Payment for long-term nursing home services may be "
                "available from the state of Illinois.&rdquo; To have the state pay, "
                "it says you must apply for medical benefits through the Department "
                "of Human Services and obtain a needs screening through the "
                "Department on Aging or the Department of Human Services. How "
                "eligibility, income and spend-down work is in "
                '<a href="/guides/illinois-medicaid-long-term-care/">how Illinois '
                "Medicaid pays for long-term care</a>, and the rules on gifts and "
                "transfers in "
                '<a href="/guides/illinois-medicaid-look-back-period/">the Illinois '
                "Medicaid look-back period</a>.</p>",
            ]),
            ("If the community asks your parent to leave", [
                "<p>Ending a resident&rsquo;s stay in an Illinois assisted living or "
                "shared housing establishment is a formal process. "
                "The Illinois Department of Public Health&rsquo;s Assisted Living and "
                "Shared Housing Involuntary Termination of Residency form says: "
                "&ldquo;A 30-day prior written notice must be provided to the "
                "resident, resident&rsquo;s representative, or both, and to the "
                "long-term care ombudsman.&rdquo; The form gives the resident two "
                "ways to appeal, one of them by calling IDPH&rsquo;s Division of "
                "Assisted Living at <strong>217-782-2448</strong>, and its Hearing "
                "Request form says: &ldquo;Please submit completed forms within 10 "
                "DAYS after receiving the Involuntary Termination of Residency form "
                "from the facility.&rdquo; For a resident who appeals, the form says: "
                "&ldquo;The resident has the right to continue to reside in the "
                "establishment until a decision is rendered.&rdquo;</p>",
                "<p>This IDPH process does not cover a certified Supportive Living "
                "setting, which HFS says is exempt from the Assisted Living and Shared "
                "Housing Act. The HFS pages read for this guide do not say what notice "
                "a Supportive Living setting must give before a resident leaves. "
                "HFS&rsquo;s Supportive Living complaint page says a complaint is about "
                "any service matter &ldquo;other than a denied, reduced, or terminated "
                "service (these actions should be reported as an appeal through our "
                "existing appeal process).&rdquo; Its Supportive Living complaint "
                "hotline is <strong>1-844-528-8444</strong>.</p>",
                "<p>The reasons a move-out is allowed, unpaid charges included, the "
                "appeal and its deadline are set out in "
                '<a href="/guides/illinois-assisted-living-involuntary-move-out/">Can '
                "an Illinois assisted living make your parent move out?</a></p>",
            ]),
            ("Questions to ask before your parent moves in", [
                "<p>The time to plan for this is before the contract is signed, "
                "while there is still a choice. Ask each community, and ask for the "
                "answers in writing:</p>"
                '<ul class="res__list">'
                "<li>Is this building certified for the Supportive Living Program? "
                "If not, what happens to a resident whose savings run out?</li>"
                "<li>If it is certified, does a resident who starts out paying "
                "privately and later qualifies for Medicaid stay in the same "
                "apartment?</li>"
                "<li>How much notice do you give before a rate or care-level charge "
                "goes up?</li>"
                "</ul>",
                "<p>For the full list of what a quote and contract should state, see "
                '<a href="/guides/assisted-living-quote-checklist-illinois/">Is this '
                "assisted living quote complete?</a></p>",
                "<p>Free, independent help is available before a decision as well as "
                "after one. The Department on Aging&rsquo;s Long-Term Care Ombudsman "
                "Program lists among the people it serves &ldquo;Individuals and "
                "families who are considering long-term care facility placement as a "
                "long-term care option&rdquo;. Reach it through the "
                "<strong>Senior HelpLine at 1-800-252-8966</strong> (711 TRS).</p>",
            ]),
            ("What this guide could not verify", [
                "<p>The HFS pages read for this guide do not say how long a parent "
                "might wait for a place in a Supportive Living setting, or whether "
                "a given setting has a Medicaid place free; ask the setting and "
                "HFS. The Illinois Assisted Living and Shared Housing Act and its "
                "rules (Part 295 of the Illinois Administrative Code) could not be "
                "read for this guide, so it does not restate them; the guide linked "
                "above on move-outs does.</p>",
            ]),
        ],
    },
    {
        "slug": "couple-different-care-needs-assisted-living-illinois",
        "bridge": ("Knowing whether your parents can stay together is a different "
                   "question from knowing what level of care each of them needs "
                   "now."),
        "reviewed": "2026-12-02",
        "title": "Can a Couple Share Illinois Assisted Living if Only One Needs Care?",
        "h1": "Can your parents live together in an Illinois assisted living when only one of them needs the care?",
        "desc": ("What Illinois law says about two residents sharing a unit, why each "
                 "parent has their own service plan and contract, and what happens "
                 "when one needs more care."),
        "intent": "couple moving into assisted living or memory care together in Illinois when only one needs care",
        "answer": ("<strong>Yes, Illinois law allows two residents to share.</strong> "
                   "The Assisted Living and Shared Housing Act says: &ldquo;Units shall "
                   "be maintained for single occupancy except in cases in which 2 "
                   "residents choose to share a unit.&rdquo; Each parent who lives there "
                   "is a resident in their own right. The state&rsquo;s rules require a "
                   "written service plan for each resident and a contract that states "
                   "the base rate and the fee schedules for additional services, so ask "
                   "each building for both parents&rsquo; charges in writing; no Illinois "
                   "law or rule read for this guide sets a price for a second person. The Act&rsquo;s limits on "
                   "who may be accepted or stay are written about each resident: when "
                   "the services available to one parent are no longer adequate to meet "
                   "that parent&rsquo;s needs, the Act says that parent&rsquo;s residency "
                   "shall be terminated. Ask before you sign what would then happen for "
                   "the other parent."),
        "sources": srcs("ilcs_al_10_repo", "iac_295_200", "iac_295_4010", "iac_295_2030",
                        "ilcs_al_75", "ilcs_al_150", "idoa_ombudsman",
                        "ilcs_aoa_404"),
        "body": [
            ("Sharing one apartment is allowed", [
                "<p>Illinois licenses assisted living and shared housing "
                "establishments under the Assisted Living and Shared Housing Act. Its "
                "definition of an assisted living establishment describes "
                "&ldquo;individual living units&rdquo; and then says: &ldquo;Units "
                "shall be maintained for single occupancy except in cases in which 2 "
                "residents choose to share a unit.&rdquo; The Illinois Department of "
                "Public Health&rsquo;s rules for these establishments (Part 295 of the "
                "Illinois Administrative Code) repeat the same sentence. The "
                "choice is the residents&rsquo; to make; a given building may still "
                "have no shared apartment free, so ask.</p>",
                "<p>The Act also describes the model it expects: &ldquo;services "
                "consistent with a social model that is based on the premise that the "
                "resident's unit in assisted living and shared housing is his or her "
                "own home&rdquo;.</p>",
                "<p>The Act&rsquo;s definition of an assisted living establishment "
                "excludes twelve kinds of building; two matter most here. A nursing "
                "home is one, though the Act adds: &ldquo;However, a facility licensed "
                "under any of those Acts may convert distinct parts of the facility to "
                "assisted living.&rdquo; So one campus can hold both a nursing home "
                "licence and an assisted living licence; ask whether a campus you are "
                "considering does, because that can keep a couple on one site when "
                "their needs differ. The same list says that &ldquo;a life care facility "
                "may apply under this Act to convert sections of the community to "
                "assisted living&rdquo;; life care communities are explained in "
                '<a href="/guides/illinois-life-plan-contracts/">the life plan contracts '
                "guide</a>. The other building that matters here is &ldquo;A supportive living facility as described "
                "in Section 5-5.01a of the Illinois Public Aid Code.&rdquo; Settings in "
                "Illinois&rsquo; Supportive Living Program follow that programme&rsquo;s "
                "own rules, explained in "
                '<a href="/guides/illinois-supportive-living-program/">the Supportive '
                "Living Program guide</a>; ask the setting directly how it handles a "
                "couple.</p>",
            ]),
            ("Each parent has their own service plan and contract", [
                "<p>Moving in together does not make a couple one resident. The IDPH "
                "rules say that, based on the physician&rsquo;s assessment and the "
                "establishment&rsquo;s evaluation, &ldquo;a written service plan shall "
                "be developed and mutually agreed upon by the establishment and the "
                "resident.&rdquo; The plan is reviewed at least once a year and "
                "&ldquo;shall serve as a basis for the service delivery contract "
                "between the provider and the resident&rdquo;. A parent who needs help "
                "with bathing, dressing or medication and a parent who needs none will "
                "therefore have different plans, and the care side of their bills can "
                "differ.</p>",
                "<p>The plans do not stay fixed. The rules say: &ldquo;The service plan "
                "shall be reviewed and revised if necessary immediately after a "
                "significant change in the resident's physical, cognitive, or "
                "functional condition&rdquo;. A significant change in one parent&rsquo;s "
                "health means that parent&rsquo;s plan is reviewed, and revised if "
                "necessary; the other parent&rsquo;s plan is not part of that review.</p>",
            ]),
            ("How a second person is priced", [
                "<p>No Illinois law or rule read for this guide sets what a second "
                "person in a shared apartment pays; each establishment sets its own "
                "prices. What the rules do require is that the contract says what the "
                "price is. Under Section 295.2030 a contract must include &ldquo;The "
                "base rate to be paid by the resident and a description of the "
                "services to be provided as part of this rate&rdquo;, &ldquo;The fee "
                "schedules outlining the cost of any additional services&rdquo;, and "
                "&ldquo;A description of the process through which the contract may be "
                "modified, amended, or terminated&rdquo;. The same section requires &ldquo;A "
                "statement that medical assistance under Article V or Article VI of the "
                "Illinois Public Aid Code is not available for payment for services "
                "provided in an establishment&rdquo;: in a licensed assisted living or "
                "shared housing establishment, Illinois Medicaid will not pay either "
                "parent&rsquo;s bill.</p>",
                "<p>Ask each building, and ask for the answers in writing:</p>"
                '<ul class="res__list">'
                "<li>What is the base rate for each of them, and is there a separate "
                "charge for a second person in the same apartment?</li>"
                "<li>Which care charges apply to each parent, based on each "
                "one&rsquo;s own assessment?</li>"
                "<li>If one parent moves out or dies, what happens to the other "
                "parent&rsquo;s rent, and can they stay in the same apartment?</li>"
                "<li>If one parent later needs memory care or a nursing home, does the "
                "campus offer it, and can the other parent stay on site?</li>"
                "</ul>",
                "<p>For the full list of what a quote and contract should state, see "
                '<a href="/guides/assisted-living-quote-checklist-illinois/">Is this '
                "assisted living quote complete?</a></p>",
            ]),
            ("When one of them needs more care than the building provides", [
                "<p>The Act&rsquo;s residency rules start: &ldquo;No individual shall "
                "be accepted for residency or remain in residence if the establishment "
                "cannot provide or secure appropriate services&rdquo;, and they go on "
                "to list conditions that rule a person out. They are written about "
                "each individual. The Act then says: &ldquo;Residency shall be "
                "terminated when services available to the resident in the "
                "establishment are no longer adequate to meet the needs of the "
                "resident.&rdquo; It also says: &ldquo;The establishment shall notify "
                "the resident and the resident's representative, if any, when there is "
                "a significant change in the resident's condition that affects the "
                "establishment's ability to meet the resident's needs.&rdquo;</p>",
                "<p>There is one narrow exception. The ending of residency for the "
                "listed conditions does not apply to terminally ill residents who "
                "receive or would qualify for hospice care coordinated by a licensed "
                "hospice programme or by a licensed health care professional employed "
                "by a licensed home health agency, where the establishment and all "
                "parties agree to the continued residency. The Act states that "
                "exception for the listed conditions only.</p>",
                "<p>Every contract must also include &ldquo;A statement detailing the "
                "admission and residency termination criteria and procedures as set "
                "forth in the Act and this Part&rdquo;. Read that part of both "
                "parents&rsquo; contracts before signing, and ask what it means for the "
                "parent who can stay.</p>",
                "<p>When a building does want one parent to leave, it has to follow "
                "the written-notice and appeal process explained in "
                '<a href="/guides/illinois-assisted-living-involuntary-move-out/">'
                "Assisted living says your parent has to move out</a>.</p>",
            ]),
            ("If one parent has dementia", [
                "<p>An assisted living or shared housing establishment that runs an "
                "Alzheimer and dementia programme follows an extra section of the "
                "Act. It says: &ldquo;No person shall be accepted for residency or "
                "remain in residence if the person's mental or physical condition has "
                "so deteriorated to render residency in such a program to be "
                "detrimental to the health, welfare or safety of the person or of "
                "other residents of the establishment.&rdquo; Each resident in such a "
                "programme is assessed with a dementia-specific tool, and the "
                "assessment &ldquo;shall occur prior to acceptance for residency, "
                "annually, and at such time that a change in the resident's condition "
                "is identified by a family member&rdquo;, staff or the resident&rsquo;s "
                "clinician.</p>",
                "<p>That section is about the parent with dementia. Before a move, "
                "ask the building whether a spouse without dementia may live in the "
                "memory care unit with them, and if not, whether the other parent "
                "can live in the same building&rsquo;s assisted living and visit "
                "freely. What a memory care unit has to disclose to you is set out in "
                '<a href="/guides/illinois-memory-care-assisted-living/">What must '
                "an Illinois memory care unit tell you?</a></p>",
            ]),
            ("If one parent needs a nursing home", [
                "<p>When one parent moves to a nursing home and the other stays at "
                "home, the Medicaid rules for a spouse who stays behind are explained, "
                "with the state&rsquo;s current figures, in "
                '<a href="/guides/illinois-medicaid-long-term-care/">Illinois Medicaid '
                "for nursing home care</a>. That guide does not say how those rules "
                "apply when the other parent lives in assisted living; ask the DHS "
                "caseworker before relying on them.</p>",
            ]),
            ("Free help before you decide", [
                "<p>The Department on Aging&rsquo;s Long-Term Care Ombudsman Program "
                "lists among the people it serves &ldquo;Individuals and families who "
                "are considering long-term care facility placement as a long-term care "
                "option&rdquo;. Reach it through the "
                "<strong>Senior HelpLine at 1-800-252-8966</strong> (711 TRS).</p>",
                "<p>That page speaks of long-term care facilities and does not mention "
                "assisted living. Illinois law gives the Program the job to "
                "&ldquo;investigate and resolve complaints made by or on behalf of "
                "residents of long term care facilities, supportive living facilities, "
                "and assisted living and shared housing establishments&rdquo;, and every "
                "Illinois assisted living contract must tell residents about the "
                "Senior HelpLine and the Ombudsman Program. Ask the HelpLine whether an "
                "ombudsman can help you compare assisted living buildings before a "
                "move.</p>",
                "<p>If you are still working out what each parent needs, the "
                '<a href="/">six-question assessment</a> on this site is a place to '
                "start.</p>",
            ]),
            ("What this guide could not verify", [
                "<p>No Illinois law or rule read for this guide sets a price for a "
                "second person, so this guide gives none; prices are each building&rsquo;s own. The pages read for this "
                "guide do not say how Supportive Living settings handle couples, or "
                "whether a spouse without dementia may live in a memory care unit; "
                "ask the setting.</p>",
            ]),
        ],
    },
    {
        "slug": "illinois-parent-unsafe-driving-family-report",
        "bridge": ("Knowing what the state can do about your parent&rsquo;s driving "
                   "is a different question from knowing how much help your parent "
                   "needs day to day."),
        "reviewed": "2026-12-03",
        "title": "Worried About a Parent's Driving? Illinois Rules Since July 2026",
        "h1": "We&rsquo;re worried about our parent&rsquo;s driving. What can a family do in Illinois?",
        "desc": ("Since 1 July 2026 an Illinois family member can ask the Secretary of "
                 "State to review a parent&rsquo;s driving: who may ask, what follows, "
                 "renewal at 79, 81 and 87."),
        "intent": "family worried about an older parent's unsafe driving in Illinois",
        "answer": ("<strong>Since 1 July 2026, Illinois law lets close family ask the "
                   "Secretary of State to look at a driver&rsquo;s fitness.</strong> "
                   "Public Act 104-0169 added immediate family members to the people "
                   "who may tell the Secretary about a driver&rsquo;s medical condition "
                   "&ldquo;if the condition interferes with the person&rsquo;s ability "
                   "to operate a motor vehicle safely.&rdquo; The law defines immediate "
                   "family as &ldquo;spouse, parent, grandparent, sibling, or "
                   "child&rdquo;, so an adult son or daughter may report. The report "
                   "must be in writing, on the Secretary&rsquo;s form, and must carry "
                   "your name: &ldquo;The Secretary may not accept or act on anonymous "
                   "reports.&rdquo; A report can lead to a driving test or a request "
                   "for a medical report; it does not end your parent&rsquo;s driving "
                   "by itself."),
        "sources": srcs("ilcs_ivc_6_911", "pa_104_0169", "iac_sos_1030_15",
                        "iac_sos_1030_16", "ilcs_ivc_6_109", "ilcs_ivc_6_115",
                        "ilcs_ivc_6_116_5"),
        "body": [
            ("Who may report, and how", [
                "<p>Section 6-911 of the Illinois Vehicle Code lists who may submit "
                "information to the Secretary of State about a person&rsquo;s "
                "medical condition: a qualified medical practitioner, a police "
                "officer, a State&rsquo;s attorney, a judge acting in that capacity, "
                "or an immediate family member. Public Act 104-0169, which took "
                "effect on 1 July 2026, added the family members. The law means "
                "&ldquo;spouse, parent, grandparent, sibling, or child&rdquo;. A "
                "son- or daughter-in-law, a niece or a friend is not on that list.</p>",
                "<p>The same section says: &ldquo;Information must be submitted in "
                "writing in a manner and form approved by the Secretary and shall "
                "include the name of the person submitting the information.&rdquo; "
                "The Secretary of State&rsquo;s rules name the form: &ldquo;An "
                "immediate family member reporting information to the Department "
                "must do so by submitting a Request for Driver Review form.&rdquo; "
                "The law calls what you send confidential, and the rules say the "
                "Secretary of State &ldquo;shall not release the information without "
                "a court order.&rdquo; Your name is on the form, though, so the "
                "state knows who sent it.</p>",
                "<p>Write down what you have seen, with dates: the rules ask for "
                "&ldquo;sufficient information&rdquo; that points to a condition "
                "that may impair safe driving, and the driving test the state gives "
                "after a family report is chosen from what the family describes "
                "(both below).</p>",
            ]),
            ("What can happen after a family report", [
                "<p>The Secretary of State&rsquo;s rules describe two routes. The "
                "pages read for this guide do not say which one the state takes for "
                "a given report.</p>",
                "<p><strong>A driving test.</strong> Under section 1030.15 of the "
                "rules, &ldquo;Upon receipt of a written request citing good cause, "
                "the Department shall require a driver to submit to driver&rsquo;s "
                "license re-testing.&rdquo; For a driver cited after a family "
                "report, the state decides which parts of the test to give, "
                "&ldquo;which shall be based on the driving behavior specified by "
                "the immediate family member.&rdquo; Your parent is sent three dates "
                "to choose from at a Driver Services facility near the address on "
                "their licence, with a 10-day grace period after the last one. If your "
                "parent tells the state before the last day of that grace period that they "
                "cannot attend for a medical reason, and sends a statement on "
                "official letterhead signed by a medical specialist, the state gives "
                "three more dates; this can happen twice, and after the final set "
                "no more dates are given. A parent who does not appear loses the "
                "licence. &ldquo;Drivers cited "
                "for any portion of the test shall receive only one opportunity to "
                "pass the test.&rdquo; Failing a required part cancels the licence; "
                "passing every part keeps it. &ldquo;A driver involved in an "
                "at-fault motor vehicle crash during the road exam is deemed to have "
                "failed the road test.&rdquo; That driver must also send a medical "
                "report, and the licence stays cancelled until the chair of the "
                "state&rsquo;s Driver&rsquo;s License Medical Advisory Board advises "
                "that the driver is medically fit. The rules add: &ldquo;Driver&rsquo;s "
                "license tests shall be administered to the cited driver at no "
                "fee.&rdquo;</p>",
                "<p><strong>A medical report.</strong> Under section 1030.16, the "
                "state must ask the driver for a report from a medical specialist "
                "when a family member&rsquo;s Request for Driver Review contains "
                "&ldquo;sufficient information&rdquo; that indicates the driver has "
                "&ldquo;a physical, mental, vision, "
                "or behavioral condition that is likely to cause a loss of "
                "consciousness or may impair the driver&rsquo;s ability to safely "
                "operate a motor vehicle.&rdquo; The state sends the form for the "
                "doctor to complete. &ldquo;The driver must resubmit the completed "
                "medical report or requested information to the Department within "
                "20 days.&rdquo; If no report arrives in that time, the licence is "
                "cancelled or driving privileges are medically denied; if a favourable "
                "medical report arrives later, the cancellation is rescinded, "
                "provided no unfavourable report has been received. A favourable "
                "report means the state allows the licence, unless your parent is "
                "ineligible for another reason; an unfavourable one means it is "
                "cancelled or denied. A questionable report can go to the "
                "state&rsquo;s Driver&rsquo;s License Medical Advisory Board, whose "
                "members may ask for further examinations or a driving assessment "
                "by a driver rehabilitation specialist, at the driver&rsquo;s own "
                "expense.</p>",
                "<p>A driver who disagrees with a restriction, cancellation or "
                "denial made on medical grounds under section 1030.16 can ask for a "
                "review of the medical case by a panel of three Board members; the "
                "state must receive the written request within 30 days of its "
                "action. The same section says a driver who wants to contest a "
                "cancellation or medical denial for medical reasons is entitled to "
                "a hearing. The pages read for this guide do not say how to contest "
                "a cancellation for failing the driving test.</p>",
            ]),
            ("Renewing a licence at 79, 81 and 87", [
                "<p>Public Act 104-0169 also changed the renewal rules. For a driver "
                "who renews with a record free of traffic convictions, section "
                "6-109(c) now says that &ldquo;every applicant for the renewal of a "
                "driver&rsquo;s license who is 79 years of age or older must renew "
                "in person&rdquo;, and that a driving test (in the law&rsquo;s words, "
                "proof &ldquo;by an actual demonstration&rdquo;) is required at "
                "renewal from age 87, or from 75 for a driver who holds a commercial "
                "licence. For other applicants, section 6-109(b) still says the "
                "examination of an applicant aged 75 or older, or of an older age "
                "the Secretary sets by rule, includes a driving test. The same "
                "section lets the Secretary of State examine or re-examine any "
                "licensed driver, so a younger parent can be tested too.</p>",
                "<p>Under section 6-115, a licence issued to someone aged 81 to 86 "
                "expires two years after it is issued, and one issued to someone "
                "aged 87 or older expires after 12 months, in each case unless the "
                "Secretary sets a later date by rule, of no more than 12 further "
                "months. The renewal date is therefore a natural time for a family "
                "conversation about driving.</p>",
            ]),
            ("Your parent&rsquo;s own duty to report", [
                "<p>The law also puts a duty on the driver. Section 6-116.5 says "
                "every driver must report to the Secretary of State a medical "
                "condition that is likely to cause loss of consciousness or any loss "
                "of ability to drive safely, &ldquo;within 10 days of the driver "
                "becoming aware of the condition.&rdquo; The rules allow the state "
                "to cancel a licence when a driver did not report such a condition, "
                "and say the cancellation is rescinded if a favourable medical "
                "report is later received. If a doctor has just given your parent a "
                "diagnosis, ask the doctor whether it is a condition the driver must "
                "report.</p>",
            ]),
            ("If a court has appointed a guardian", [
                "<p>Section 1030.16 says the state shall cancel or medically deny "
                "driving privileges when it receives a court order that appoints a "
                "plenary guardian for the person, or a limited guardian with a "
                "finding that the person could not keep a driver&rsquo;s licence. "
                "The cancellation lasts until a court ends the guardianship; the "
                "state then asks for a favourable medical report before your parent "
                "may apply again. A court order that appoints a guardian only for "
                "a person&rsquo;s money or estate does not cancel the licence by "
                "itself; under the same section it leads the state to ask for a "
                "medical report. Guardianship is a court "
                "process with its own rules, and it is not a way to deal with "
                "driving alone; "
                '<a href="/guides/illinois-parent-refuses-to-move-guardianship/">the '
                "guide to a parent who refuses to move</a> explains what it "
                "involves.</p>",
            ]),
            ("When the car keys go", [
                "<p>Giving up driving changes how a parent shops, gets to the doctor "
                "and sees friends, and for some families it is the point at which "
                "they start asking whether home is still the right place. "
                '<a href="/guides/evanston-who-to-call/">The Evanston who-to-call '
                "guide</a> lists the local and state offices that help older "
                "residents stay at home. If you are not sure how much help your "
                'parent needs, the <a href="/">six-question assessment</a> on this '
                "site is a place to start.</p>",
            ]),
            ("What this guide could not verify", [
                "<p>The Request for Driver Review form itself, where to send it and "
                "how long a review takes are published by the Illinois Secretary of "
                "State, whose pages this guide does not cite; ask a Secretary of "
                "State Driver Services facility for the current form. The law and "
                "rules read for this guide do not say whether the state tells the "
                "driver that a family member made the report, beyond keeping the "
                "information confidential. The immunity the law gives people who "
                "report is defined in another section that was not read for this "
                "guide, so this guide does not describe it.</p>",
            ]),
        ],
    },
]


# --------------------------------------------------------------------------
# TEMPLATE
# --------------------------------------------------------------------------
HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{title} | Evanston Senior Care Guide</title>
<meta name="description" content="{desc}" />
<meta name="theme-color" content="#001e44" />
<link rel="canonical" href="{canon}" />
<meta property="og:title" content="{title}" />
<meta property="og:description" content="{desc}" />
<meta property="og:type" content="article" />
<meta property="og:url" content="{canon}" />
<meta property="og:site_name" content="Evanston Senior Care Guide" />
<meta property="og:image" content="{site}/og-card.png" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="Evanston Senior Care Guide: what level of care does your parent need? Free, no signup, six questions." />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:image" content="{site}/og-card.png" />
<link rel="icon" href="/favicon.ico" sizes="any" />
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png" />
<link rel="apple-touch-icon" sizes="180x180" href="/favicon-180.png" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,400;0,9..144,600;1,9..144,300&family=Inter:wght@400;500;600&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="/styles.css" />
{jsonld}
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>

<nav class="nav" aria-label="Primary">
  <div class="wrap nav__inner">
    <a class="brand" href="/" aria-label="Evanston Senior Care Guide, home">
      <span class="brand__mark" aria-hidden="true">
        <img class="brand__logo" src="/favicon-180.png" width="34" height="34"
             alt="" decoding="async" />
      </span>
      <span class="brand__text">
        <span class="brand__name">Evanston Senior Care</span>
        <span class="brand__sub">Evanston, Illinois</span>
      </span>
    </a>
    <div class="nav__links">
      <a href="/guides/">Care Guides</a>
      <a href="/#paying-nav">Paying for care</a>
      <button class="nav__toggle" id="navToggle" type="button"
              aria-expanded="false" aria-controls="navMenu">
        <span class="nav__toggle-bars" aria-hidden="true"><span></span><span></span><span></span></span>
        Menu
      </button>
      <a class="nav__cta" href="/#assessment"><span class="nav__cta-long">Which care fits?</span><span class="nav__cta-short">6 questions</span></a>
    </div>
  </div>
  <div class="nav__menu" id="navMenu" hidden>
    <div class="wrap">
      <a href="/">Home</a>
      <a href="/guides/">Care Guides</a>
      <a href="/#paying-nav">Paying for care</a>
      <a href="/#assessment">Start assessment</a>
    </div>
  </div>
</nav>

<main class="band" id="main">
  <div class="wrap {wrapcls}">
"""

FOOT = """  </div>
</main>

<footer class="foot">
  <div class="wrap">
    <p class="foot__name">Evanston Senior Care Guide</p>
    <p>Independently developed by an employee of Westminster Place. This is not
      an official Westminster Place website. I receive no referral fees from
      Westminster Place. Nothing is passed to them unless you tick the
      permission box on the tour form.</p>
    <p class="foot__fine">These guides are educational and are not medical,
      legal or financial advice. Confirm anything that matters with the agency,
      plan or provider directly. <a class="foot__link" href="/privacy.html">Privacy
      notice</a></p>
  </div>
</footer>

<script src="/nav.js"></script>
</body>
</html>
"""


def article_jsonld(g, canon):
    return ('<script type="application/ld+json">\n{\n'
            '  "@context": "https://schema.org",\n'
            '  "@type": "Article",\n'
            '  "headline": %s,\n'
            '  "description": %s,\n'
            '  "url": %s,\n'
            '  "inLanguage": "en-US",\n'
            '  "isAccessibleForFree": true,\n'
            '  "dateModified": "%s",\n'
            '  "author": {\n'
            '    "@type": "Person",\n'
            '    "name": "Joseph Gonzales",\n'
            '    "description": "Independent developer of the Evanston Senior Care '
            'Guide. Employed at Westminster Place; the guide is not an official '
            'Westminster Place website and receives no referral fees."\n'
            '  },\n'
            '  "publisher": { "@type": "Person", "name": "Joseph Gonzales" },\n'
            '  "about": { "@type": "Thing", "name": "Senior care in Evanston, Illinois" },\n'
            '  "publishingPrinciples": %s\n'
            '}\n</script>') % (
        js(unescape(g["title"])), js(unescape(strip_tags(g["desc"]))), js(canon), reviewed_iso(g),
        js(SOURCING_URL))


def js(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'


def unescape(s):
    """JSON-LD is JSON, not HTML: an entity such as &mdash; inside it is six
    literal characters to a structured-data parser. Decode before quoting."""
    import html
    return html.unescape(s)


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)


# --------------------------------------------------------------------------
# PAYMENT NAVIGATOR LINE (Workflow #5) — which guides carry it.
#
# One quiet sentence under "Related guides", only on guides whose subject is
# paying for care. It is a link, never a second button: the assessment keeps
# the page's only button, its bridge after section one, and its block at the
# end. Guides about choosing or checking a community, about independent
# living (which has its own two-way fork), and about caregiver support say
# nothing about it; a reader there did not ask how to pay.
#
# The query string carries one fixed token so the index page can count the
# pathway (/t/guide-choice-pay.txt) apart from the two existing ones. It is
# not personal and nothing is rendered differently because of it.
# --------------------------------------------------------------------------
PAY_NAV_GUIDES = [
    "assisted-living-cost-illinois",
    "does-medicare-pay-for-senior-care",
    "illinois-senior-health-insurance-program",
    "illinois-supportive-living-program",
    "illinois-medicaid-long-term-care",
    "illinois-medicaid-estate-recovery",
    "va-aid-and-attendance-benefit",
    "va-veteran-directed-care-program",
]
PAY_NAV_HREF = "/?pay=guide#paying-nav"


def pay_nav_line(g):
    if g["slug"] not in PAY_NAV_GUIDES:
        return ""
    return ('<p class="related__pay">Comparing ways to pay? '
            '<a href="%s">The payment navigator</a> puts Medicare, Illinois '
            'Medicaid, VA benefits, long-term-care insurance and private payment '
            'in order for a given type of care &mdash; three questions, nothing '
            'decided, nothing collected.</p>\n' % PAY_NAV_HREF)


# --------------------------------------------------------------------------
# LOCAL ASSISTED LIVING LINE — 22 Nov 2026.
#
# /assisted-living-evanston/ (PR #83, live 22 Nov) is the site's page for the
# highest-intent local search, but only the homepage linked to it: no guide
# did, so search engines and readers reached it from one internal link. One
# quiet sentence under "Related guides", only on the guides a family reads
# while choosing a community. It repeats the landing page's own title and
# description, so it adds no new factual claim, and it is a link, never a
# button.
# --------------------------------------------------------------------------
LOCAL_AL_GUIDES = [
    "assisted-living-cost-illinois",
    "levels-of-senior-care-explained",
    "check-illinois-inspection-records",
    "independent-living-evanston",
]
LOCAL_AL_HREF = "/assisted-living-evanston/"


def local_al_line(g):
    if g["slug"] not in LOCAL_AL_GUIDES:
        return ""
    return ('<p class="related__local">Looking in Evanston itself? '
            '<a href="%s">Assisted living in Evanston, Illinois</a> shows how '
            'to compare local care, costs and licenses and what to bring to '
            'a tour.</p>\n' % LOCAL_AL_HREF)


# --------------------------------------------------------------------------
# RELATED GUIDES — chosen by topic, not by position.
#
# Until 2026-10-31 related() took the first three guides in file order, so
# every page pointed at the same three (costs, Medicare, Supportive Living)
# and eleven guides were never named by any other. The map below is the
# reader's next question, in order: three guides, each an answer to what a
# person who has just read THIS page is likely to ask next.
#
# Rules, enforced by check_related() at build time and by check-guides.js on
# the output:
#   - exactly three per guide, no guide names itself, every slug exists;
#   - every guide is named by at least two others, so no page depends on the
#     library index alone to be found;
#   - the independent-living guide is named from the costs guide and the
#     levels guide, the two pages a planning-stage family reads first.
# The link text and the one-line reason are the library card's own title and
# blurb (CARDS below), so no new factual claim is introduced here.
# --------------------------------------------------------------------------
RELATED = {
    "evanston-respite-care": [
        "illinois-family-caregiver-support-program",
        "evanston-who-to-call",
        "medicare-guide-model-dementia-care"],
    "evanston-who-to-call": [
        "illinois-parent-unsafe-driving-family-report",
        "illinois-elder-abuse-reporting",
        "nursing-homes-evanston"],
    "nursing-homes-evanston": [
        "medicare-fast-appeal-hospital-rehab-discharge",
        "check-illinois-inspection-records",
        "illinois-nursing-home-resident-rights"],
    "illinois-power-of-attorney-for-property": [
        "illinois-advance-directive-power-of-attorney",
        "illinois-parent-refuses-to-move-guardianship",
        "illinois-nursing-home-responsible-party"],
    # 2026-11-30: the care cost calculator replaces the Medicare guide here
    # (the Medicare guide is still named from other guides).
    "assisted-living-cost-illinois": [
        "senior-care-cost-calculator",
        "independent-living-evanston",
        "assisted-living-quote-checklist-illinois"],
    "does-medicare-pay-for-senior-care": [
        "medicare-guide-model-dementia-care",
        "medicare-durable-medical-equipment-coverage",
        "medicare-fast-appeal-hospital-rehab-discharge"],
    "illinois-supportive-living-program": [
        "illinois-pace-program",
        "pay-for-memory-care-illinois",
        "assisted-living-money-runs-out-illinois"],
    "check-illinois-inspection-records": [
        "illinois-care-facility-complaint",
        "illinois-assisted-living-involuntary-move-out",
        "illinois-memory-care-assisted-living"],
    "levels-of-senior-care-explained": [
        "independent-living-evanston",
        "illinois-memory-care-assisted-living",
        "illinois-life-plan-contracts"],
    "illinois-community-care-program": [
        "illinois-money-management-program",
        "illinois-hire-family-member-caregiver",
        "adult-day-care-medicare-illinois-va"],
    "illinois-medicaid-long-term-care": [
        "illinois-medicaid-estate-recovery",
        "life-insurance-pay-for-assisted-living-illinois",
        "illinois-medicaid-pending-nursing-home"],
    "illinois-care-facility-complaint": [
        "check-illinois-inspection-records",
        "illinois-elder-abuse-reporting",
        "illinois-nursing-home-resident-rights"],
    "illinois-medicaid-estate-recovery": [
        "illinois-medicaid-long-term-care",
        "illinois-medicaid-look-back-period",
        "illinois-supportive-living-program"],
    "medicare-hospice-benefit-explained": [
        "illinois-advance-directive-power-of-attorney",
        "illinois-family-caregiver-support-program",
        "illinois-senior-health-insurance-program"],
    "independent-living-evanston": [
        "levels-of-senior-care-explained",
        "assisted-living-cost-illinois",
        "illinois-life-plan-contracts"],
    "va-aid-and-attendance-benefit": [
        "va-veteran-directed-care-program",
        "assisted-living-cost-illinois",
        "va-nursing-home-and-respite-care"],
    "va-veteran-directed-care-program": [
        "va-home-based-primary-care-and-aide",
        "va-nursing-home-and-respite-care",
        "va-caregiver-support-program"],
    "illinois-family-caregiver-support-program": [
        "evanston-respite-care",
        "medicare-guide-model-dementia-care",
        "illinois-hire-family-member-caregiver"],
    "illinois-senior-health-insurance-program": [
        "illinois-fide-snp-explained",
        "medicare-hospice-benefit-explained",
        "illinois-medicare-savings-program"],
    "illinois-nursing-home-resident-rights": [
        # 2026-11-30 (ESCG worker, ACQ-322): keep the bed-hold guide (#110) and
        # add nursing-homes-evanston (#105). Exactly three are required, so the
        # complaint guide leaves this list: the page's own text already links
        # to it, and the involuntary move-out guide would drop to one inbound
        # link (RELATED_MIN_INBOUND is 2).
        "nursing-homes-evanston",
        "illinois-assisted-living-involuntary-move-out",
        "illinois-nursing-home-bed-hold-hospitalization"],
    "illinois-nursing-home-preadmission-screening": [
        "hospital-discharge-not-safe-to-go-home",
        "illinois-pace-program",
        "nursing-homes-evanston"],
    "illinois-medicaid-look-back-period": [
        "illinois-medicaid-long-term-care",
        "illinois-medicaid-estate-recovery",
        "illinois-supportive-living-program"],
    "illinois-home-care-ombudsman-program": [
        "illinois-elder-abuse-reporting",
        "evanston-who-to-call",
        "medicare-home-health-care"],
    "illinois-advance-directive-power-of-attorney": [
        "illinois-money-management-program",
        "illinois-power-of-attorney-for-property",
        "illinois-nursing-home-responsible-party"],
    "illinois-medicare-savings-program": [
        "illinois-senior-health-insurance-program",
        "illinois-fide-snp-explained",
        "medicare-extra-help-prescription-drug-costs"],
    "illinois-pace-program": [
        "illinois-community-care-program",
        "illinois-supportive-living-program",
        "illinois-home-delivered-meals"],
    "medicare-home-health-care": [
        "medicare-fast-appeal-hospital-rehab-discharge",
        "medicare-durable-medical-equipment-coverage",
        "illinois-home-caregiver-background-check"],
    "medicare-extra-help-prescription-drug-costs": [
        "illinois-medicare-savings-program",
        "illinois-senior-health-insurance-program",
        "illinois-benefit-access-program"],
    "illinois-home-delivered-meals": [
        "illinois-benefit-access-program",
        "illinois-family-caregiver-support-program",
        "illinois-home-care-ombudsman-program"],
    "illinois-elder-abuse-reporting": [
        "illinois-parent-refuses-to-move-guardianship",
        "illinois-home-care-ombudsman-program",
        "evanston-who-to-call"],
    "illinois-benefit-access-program": [
        "illinois-medicare-savings-program",
        "medicare-extra-help-prescription-drug-costs",
        "illinois-home-delivered-meals"],
    "medicare-durable-medical-equipment-coverage": [
        "does-medicare-pay-for-senior-care",
        "medicare-home-health-care",
        "levels-of-senior-care-explained"],
    "va-nursing-home-and-respite-care": [
        "va-aid-and-attendance-benefit",
        "va-caregiver-support-program",
        "evanston-respite-care"],
    "illinois-home-caregiver-background-check": [
        "illinois-community-care-program",
        "illinois-home-care-ombudsman-program",
        "illinois-elder-abuse-reporting"],
    "va-caregiver-support-program": [
        "va-aid-and-attendance-benefit",
        "va-nursing-home-and-respite-care",
        "va-home-based-primary-care-and-aide"],
    "illinois-fide-snp-explained": [
        "illinois-medicare-savings-program",
        "illinois-senior-health-insurance-program",
        "illinois-medicaid-long-term-care"],
    "illinois-assisted-living-involuntary-move-out": [
        "assisted-living-quote-checklist-illinois",
        "illinois-care-facility-complaint",
        "illinois-assisted-living-rate-increase"],
    "illinois-nursing-home-responsible-party": [
        "illinois-nursing-home-resident-rights",
        "illinois-nursing-home-bed-hold-hospitalization",
        "illinois-medicaid-pending-nursing-home"],
    "illinois-medicaid-pending-nursing-home": [
        "illinois-medicaid-long-term-care",
        "moving-parent-to-illinois-from-another-state",
        "illinois-nursing-home-preadmission-screening"],
    "illinois-money-management-program": [
        "illinois-advance-directive-power-of-attorney",
        "illinois-community-care-program",
        "illinois-elder-abuse-reporting"],
    "illinois-parent-refuses-to-move-guardianship": [
        "illinois-parent-unsafe-driving-family-report",
        "noticed-changes-in-parent-holiday-visit",
        "illinois-power-of-attorney-for-property"],
    "medicare-fast-appeal-hospital-rehab-discharge": [
        "does-medicare-pay-for-senior-care",
        "medicare-home-health-care",
        "hospital-discharge-not-safe-to-go-home"],
    "va-home-based-primary-care-and-aide": [
        "va-aid-and-attendance-benefit",
        "va-caregiver-support-program",
        "va-veteran-directed-care-program"],
    "long-term-care-insurance-assisted-living-illinois": [
        "assisted-living-tax-deduction-parent",
        "illinois-supportive-living-program",
        "life-insurance-pay-for-assisted-living-illinois"],
    "illinois-memory-care-assisted-living": [
        "pay-for-memory-care-illinois",
        "dementia-evaluation-parent-illinois",
        "couple-different-care-needs-assisted-living-illinois"],
    "hospital-discharge-not-safe-to-go-home": [
        "parent-keeps-falling-at-home-illinois",
        "rehab-hospital-or-nursing-home-rehab-medicare",
        "home-care-or-assisted-living-illinois"],
    "noticed-changes-in-parent-holiday-visit": [
        "parent-keeps-falling-at-home-illinois",
        "moving-parent-to-illinois-from-another-state",
        "dementia-evaluation-parent-illinois"],
    # 2026-11-30: the care cost calculator replaces the Supportive Living
    # guide here (still named from other guides).
    "home-care-or-assisted-living-illinois": [
        "adult-day-care-medicare-illinois-va",
        "illinois-community-care-program",
        "senior-care-cost-calculator"],
    "moving-parent-to-illinois-from-another-state": [
        "illinois-medicaid-long-term-care",
        "illinois-nursing-home-preadmission-screening",
        "illinois-senior-health-insurance-program"],
    "medicare-guide-model-dementia-care": [
        "illinois-family-caregiver-support-program",
        "illinois-memory-care-assisted-living",
        "medicare-hospice-benefit-explained"],
    "parent-keeps-falling-at-home-illinois": [
        "medicare-home-health-care",
        "home-care-or-assisted-living-illinois",
        "rehab-hospital-or-nursing-home-rehab-medicare"],
    "illinois-nursing-home-bed-hold-hospitalization": [
        "illinois-nursing-home-resident-rights",
        "hospital-discharge-not-safe-to-go-home",
        "illinois-care-facility-complaint"],
    "dementia-evaluation-parent-illinois": [
        "illinois-memory-care-assisted-living",
        "medicare-guide-model-dementia-care",
        "noticed-changes-in-parent-holiday-visit"],
    "life-insurance-pay-for-assisted-living-illinois": [
        "long-term-care-insurance-assisted-living-illinois",
        "assisted-living-cost-illinois",
        "illinois-medicaid-long-term-care"],
    "senior-care-cost-calculator": [
        "assisted-living-cost-illinois",
        "home-care-or-assisted-living-illinois",
        "assisted-living-tax-deduction-parent"],
    "rehab-hospital-or-nursing-home-rehab-medicare": [
        "does-medicare-pay-for-senior-care",
        "medicare-fast-appeal-hospital-rehab-discharge",
        "hospital-discharge-not-safe-to-go-home"],
    # 2026-11-30: adult day care guide (publish batch 20261130-1); named from
    # the Community Care Program and home-care-or-assisted-living guides.
    "adult-day-care-medicare-illinois-va": [
        "illinois-community-care-program",
        "va-veteran-directed-care-program",
        "home-care-or-assisted-living-illinois"],
    "assisted-living-tax-deduction-parent": [
        "assisted-living-cost-illinois",
        "long-term-care-insurance-assisted-living-illinois",
        "senior-care-cost-calculator"],
    "assisted-living-quote-checklist-illinois": [
        "assisted-living-money-runs-out-illinois",
        "couple-different-care-needs-assisted-living-illinois",
        "illinois-assisted-living-rate-increase"],
    "pay-for-memory-care-illinois": [
        "illinois-memory-care-assisted-living",
        "illinois-supportive-living-program",
        "illinois-medicaid-long-term-care"],
    "illinois-life-plan-contracts": [
        "independent-living-evanston",
        "levels-of-senior-care-explained",
        "check-illinois-inspection-records"],
    "illinois-hire-family-member-caregiver": [
        "illinois-community-care-program",
        "illinois-home-caregiver-background-check",
        "home-care-or-assisted-living-illinois"],
    "illinois-assisted-living-rate-increase": [
        "assisted-living-quote-checklist-illinois",
        "assisted-living-cost-illinois",
        "illinois-care-facility-complaint"],
    "assisted-living-money-runs-out-illinois": [
        "illinois-supportive-living-program",
        "illinois-assisted-living-involuntary-move-out",
        "illinois-medicaid-look-back-period"],
    "couple-different-care-needs-assisted-living-illinois": [
        "illinois-memory-care-assisted-living",
        "illinois-assisted-living-involuntary-move-out",
        "assisted-living-quote-checklist-illinois"],
    # 2026-12-03 (ESCG worker, ACQ-469): parent's driving guide; named from
    # the guardianship guide (replacing the advance directive guide, which
    # keeps 3 inbound) and the who-to-call guide (replacing the Community Care
    # Program guide, which keeps 6).
    "illinois-parent-unsafe-driving-family-report": [
        "illinois-parent-refuses-to-move-guardianship",
        "dementia-evaluation-parent-illinois",
        "home-care-or-assisted-living-illinois"],
}

RELATED_MIN_INBOUND = 2
IL_SLUG = "independent-living-evanston"
IL_NAMED_FROM = ["assisted-living-cost-illinois", "levels-of-senior-care-explained"]


def check_related():
    """Stop the build on a map that would leave a guide unreachable."""
    slugs = [g["slug"] for g in GUIDES]
    problems = []
    for s in slugs:
        picks = RELATED.get(s)
        if picks is None:
            problems.append("%s: no RELATED entry" % s)
            continue
        if len(picks) != 3 or len(set(picks)) != 3:
            problems.append("%s: needs exactly three distinct related guides" % s)
        if s in picks:
            problems.append("%s: names itself" % s)
        for p in picks:
            if p not in slugs:
                problems.append("%s: unknown related slug %s" % (s, p))
    for extra in set(RELATED) - set(slugs):
        problems.append("RELATED names a guide that is not built: %s" % extra)
    inbound = {s: 0 for s in slugs}
    for s in slugs:
        for p in RELATED.get(s, []):
            if p in inbound:
                inbound[p] += 1
    for s, n in inbound.items():
        if n < RELATED_MIN_INBOUND:
            problems.append("%s is named by only %d other guide(s)" % (s, n))
    for s in IL_NAMED_FROM:
        if IL_SLUG not in RELATED.get(s, []):
            problems.append("%s does not name the independent-living guide" % s)
    if problems:
        raise SystemExit("build-guides.py: RELATED map rejected:\n  " + "\n  ".join(problems))


def related(g):
    items = "".join(
        '<li><a href="/guides/%s/">%s</a>'
        '<span class="related__why">%s</span></li>' % (s, CARDS[s][1], CARDS[s][2])
        for s in RELATED[g["slug"]])
    return ('<section class="res__block related">\n'
            '<h2 class="res__h">Related guides</h2>\n'
            '<ul class="res__list related__list">%s</ul>\n%s%s</section>' % (items, local_al_line(g), pay_nav_line(g)))


def sources_block(g):
    items = "".join(
        '<li><a href="%s" rel="noopener" target="_blank">%s</a></li>' % (url, name)
        for name, url in g["sources"])
    return ('<section class="res__block">\n'
            '<h2 class="res__h">Sources</h2>\n'
            '<ul class="res__list">%s</ul>\n'
            '<p class="visit__fine">Every figure on this page was read from the '
            'source listed above on %s%s. Figures change; the review date tells you '
            'how fresh this page is.</p>\n'
            '<p class="visit__fine"><a href="/sourcing/">How these guides are '
            'sourced and checked</a></p>\n</section>'
            % (items, reviewed_human(g),
               # Optional (independent living, 2026-11-06): names any figures
               # that did NOT come from the listed sources. Without the key the
               # sentence renders exactly as before.
               (", except " + g["figures_except"]) if g.get("figures_except") else ""))


BRIDGE_MISSING = """
build-guides.py: the guide "%s" has no "bridge".

Every guide needs ONE short, topic-specific invitation to the assessment,
placed after the first section - the moment the reader has their answer and
is most likely to leave. It is not a sales pitch and not a second button: it
is one sentence naming the question THIS article cannot answer, then a link.

Add a "bridge" key to the guide dict, for example:

    "bridge": ("Knowing what Medicare covers is a different question from "
               "knowing what kind of care your parent actually needs."),

Write it fresh for the topic. Never reuse another guide's wording. No
urgency, no scarcity, no "act now", no promise about what the result will
say. Name the gap the article leaves, then step back.
"""


def bridge_block(g):
    """The mid-article invitation.

    Required on every guide. A missing one stops the build rather than
    silently shipping a page whose only route to the assessment is a CTA at
    the bottom that most readers never scroll to - measured 2026-10-24: the
    first assessment mention sat in section 6 of 7, 7 of 8 and 8 of 9 across
    the library, so a reader whose question was answered in section 2 left
    without ever seeing it.

    The invitation is a link, not a button. The page already ends with one
    button; a second would read as a sales page rather than a guide."""
    text = g.get("bridge")
    if not text or len(strip_tags(text).strip()) < 40:
        raise SystemExit(BRIDGE_MISSING % g["slug"])
    return ('<aside class="bridge">\n'
            '<p class="bridge__p">%s</p>\n'
            '<p class="bridge__go"><a href="/#assessment">Which care fits? '
            '6 questions</a> &mdash; about two minutes, no name, '
            'no email and no phone number, and your answers never leave your '
            'device. It is educational guidance, not a diagnosis.</p>\n'
            '</aside>' % text)


# Guides that get a named next step under the short answer, with the ref
# tag the assessment's start beacon then carries (ACQ-333; note S16).
ANSWER_NEXT = {
    "does-medicare-pay-for-senior-care": "g-medicare",
    "noticed-changes-in-parent-holiday-visit": "g-holiday",
}
# The five guides with the most arrivals (Search Console pages of the
# 25 Nov 2026 read; the holiday guide is where two Facebook posts land).
SHARE_GUIDES = (
    "does-medicare-pay-for-senior-care",
    "noticed-changes-in-parent-holiday-visit",
    "va-caregiver-support-program",
    "illinois-medicaid-estate-recovery",
    "medicare-home-health-care",
)

def share_card(g, head):
    """SHARE CARDS (ACQ-392, 1 Dec 2026): a pasted guide link showed the
    home page's card, which asks "What level of care does your parent
    need?", whatever the guide was about. When share-cards/<slug>.jpg exists
    (drawn by tools/make_share_cards.mjs, never by this build), the guide's
    og:image and twitter:image point to it and its alt text names the guide.
    Without a card the head is returned unchanged."""
    if not os.path.isfile(os.path.join("share-cards", g["slug"] + ".jpg")):
        return head
    card = "%s/share-cards/%s.jpg" % (SITE, g["slug"])
    head = head.replace('content="%s/og-card.png"' % SITE, 'content="%s"' % card)
    alt = "Evanston Senior Care Guide: %s" % strip_tags(g["h1"])
    return re.sub(r'(<meta property="og:image:alt" content=")[^"]*(")',
                  lambda m: m.group(1) + alt.replace('"', "&quot;") + m.group(2),
                  head)


def build_guide(g):
    canon = "%s/guides/%s/" % (SITE, g["slug"])
    parts = [share_card(g, HEAD.format(title=g["title"], desc=strip_tags(g["desc"]),
                         canon=canon, site=SITE, jsonld=article_jsonld(g, canon),
                         wrapcls="narrow"))]
    # SITE NAME ON THE FIRST SCREEN (ESCG worker, 1 Dec 2026, strategy note
    # L13): under 480px the nav hides the wordmark (styles.css), so a phone
    # reader arriving on a guide from a post or a search saw no name for the
    # site at all. Steve Krug's test asks first "whose site is this". The
    # eyebrow now names the site and keeps the Care Guides link.
    parts.append('<p class="eyebrow"><a href="/">Evanston Senior Care Guide</a>'
                 ' &middot; <a href="/guides/">Care Guides</a></p>\n')
    parts.append('<h1 class="h2">%s</h1>\n' % g["h1"])
    # BYLINE (added 2026-12-01 on Joseph's yes of 30 Nov 2026 to the line
    # proposed on 27 Nov): who writes the guide and how it is made, visible
    # under the title as on the results that rank above ours. It names the
    # same person as the Article structured data and links to the sourcing
    # page that structured data names as publishingPrinciples. Nothing about
    # Westminster Place is said here; the footer disclosure covers that.
    parts.append(BYLINE + "\n")
    parts.append('<div class="res__why">\n<p class="res__why-label">Short answer</p>\n'
                 '<p>%s</p>\n</div>\n' % g["answer"])
    # Optional, one guide only so far (independent living, 2026-11-06): a
    # plain line straight under the short answer. A guide without the key
    # renders exactly as before.
    if g.get("after_answer"):
        parts.append(g["after_answer"] + "\n")
    # 1 Dec 2026 (ESCG worker ACQ-333, strategy notes S07, S13, S16, S20):
    # a named next step straight under the short answer on the two guides
    # most Facebook posts land on, and a way to pass the page to a brother
    # or sister on the five guides with the most arrivals. Plain links: the
    # site collects, stores and sends nothing. The ref tag only names where
    # the click came from, as every other ref tag on the site does.
    tag = ANSWER_NEXT.get(g["slug"])
    extra = []
    if tag:
        extra.append('<p class="bridge__go">Not sure which kind of care fits? '
                     '<a href="/?ref=%s#assessment">Which care fits? 6 '
                     'questions</a> &mdash; about two minutes, no email.</p>'
                     % tag)
    if g["slug"] in SHARE_GUIDES:
        url = "%s/guides/%s/?ref=sib" % (SITE, g["slug"])
        msg = ("I found this and thought it would help us talk it over: "
               "%s %s" % (strip_tags(g["h1"]), url))
        subj = quote("For us to read: " + strip_tags(g["h1"]), safe="")
        body = quote(msg, safe="")
        extra.append('<p class="bridge__go">Deciding with a brother or sister? '
                     'Send them this page by <a href="mailto:?subject=%s&amp;'
                     'body=%s">email</a> or <a href="sms:?&amp;body=%s">text '
                     'message</a>. It opens your own app; this site sees '
                     'nothing.</p>' % (subj, body, body))
    if extra:
        parts.append('<aside class="bridge bridge--answer">\n%s\n</aside>\n' % "\n".join(extra))
    lead = DIAGRAMS.get((g["slug"], None))
    if lead:
        parts.append(lead + "\n")
    for i, (heading, paras) in enumerate(g["body"]):
        dia = DIAGRAMS.get((g["slug"], strip_tags(heading)))
        body = "\n".join(paras) + (("\n" + dia) if dia else "")
        # Optional (tour checklist, 2026-11-11): a block appended to the end
        # of one named section. A guide without "after_section" renders
        # exactly as before.
        extra = g.get("after_section", {}).get(strip_tags(heading))
        if extra:
            body += "\n" + extra
        # Optional (independent living, 2026-11-06): an id on one section so
        # an in-page link lands on its heading; .res__block[id] already has a
        # scroll margin for the sticky nav. A guide without "section_ids"
        # renders exactly as before.
        sid = g.get("section_ids", {}).get(strip_tags(heading))
        parts.append('<section class="res__block"%s>\n<h2 class="res__h">%s</h2>\n%s\n</section>\n'
                     % ((' id="%s"' % sid) if sid else "", heading, body))
        # The bridge sits after the FIRST section — the moment the reader
        # has their answer and is most likely to leave. One quiet link,
        # never a second button.
        if i == 0:
            parts.append(bridge_block(g) + "\n")
    parts.append(sources_block(g) + "\n")
    parts.append(related(g) + "\n")
    parts.append('<section class="res__block plan plan--primary">\n'
                 '<h2 class="res__h plan__h">Not sure which level of care applies?</h2>\n'
                 '<p class="plan__lead">Six questions, about two minutes. It asks for no '
                 'name, no email and no phone number, and your answers never leave your '
                 'device.</p>\n'
                 '<p><a class="btn btn--primary" href="/#assessment">Take the free '
                 'assessment</a></p>\n</section>\n')
    parts.append('<p class="visit__fine">Last reviewed %s.</p>\n' % reviewed_human(g))
    # Optional (care cost calculator, 2026-11-30): one script of the page's
    # own, loaded after nav.js. A guide without "script" renders exactly as
    # before, and the page must work without it (the figures are in the HTML).
    if g.get("script"):
        parts.append(FOOT.replace("</body>", '<script src="/%s"></script>\n</body>' % g["script"]))
    else:
        parts.append(FOOT)
    return "".join(parts)


from diagrams import DIAGRAMS


# --------------------------------------------------------------------------
# CATEGORIES — the filter chips on /guides/ are built from this list, in this
# order, showing only the ones that actually have guides.
#
# It is a CLOSED list on purpose. Chips derived from whatever strings happen
# to be in CARDS would sprawl into twenty near-duplicates ("Costs", "Cost",
# "Paying") the moment a routine invents one, and a filter bar nobody can
# scan is worse than no filter bar. A closed list keeps the bar short at 100
# guides; the build refuses an unknown category and prints the valid ones, so
# the routine cannot silently invent a twentieth.
#
# Adding a genuinely new category is a deliberate edit here, not an accident
# in a guide dict.
# --------------------------------------------------------------------------
CATEGORIES = [
    "Getting oriented",
    "Costs",
    "Medicare",
    "Paying with Medicaid",
    "Staying at home",
    "Checking a community",
    "Veterans' benefits",
    "Legal and planning",
]

CATEGORY_UNKNOWN = """
build-guides.py: guide "%s" uses the category "%s", which is not in CATEGORIES.

The /guides/ filter bar is built from a closed list so it stays scannable at
100 guides. Pick the closest existing category:

%s

If the guide genuinely belongs to none of them, add ONE new category to
CATEGORIES in build-guides.py and say so in the commit message. Do not invent
a near-duplicate of a category that already exists.
"""


def check_categories():
    for g in GUIDES:
        cat = CARDS[g["slug"]][0]
        if cat not in CATEGORIES:
            listing = "\n".join("  - " + c for c in CATEGORIES)
            raise SystemExit(CATEGORY_UNKNOWN % (g["slug"], cat, listing))


def used_categories():
    """Categories that actually have guides, in CATEGORIES order. An empty
    chip is a dead end, so a category with nothing in it never renders."""
    present = {CARDS[g["slug"]][0] for g in GUIDES}
    return [c for c in CATEGORIES if c in present]


def category_count(cat):
    return sum(1 for g in GUIDES if CARDS[g["slug"]][0] == cat)


CARDS = {
    "evanston-respite-care": (
        "Staying at home",
        "Respite care in Evanston",
        "Where an Evanston family caregiver can get a break: the local "
        "Caregiver Resource Center, adult day, hospice and VA respite."),
    "evanston-who-to-call": (
        "Getting oriented",
        "Who to call in Evanston when a parent needs help",
        "City senior services, the state Senior HelpLine, abuse reporting, "
        "in-home help, discharge appeals and the ombudsman, with numbers."),
    "nursing-homes-evanston": (
        "Checking a community",
        "Nursing homes and short-term rehab in Evanston",
        "What Medicare pays for rehab after a hospital stay in 2026, how to "
        "check an Evanston facility, and the City's own ombudsman."),
    "assisted-living-cost-illinois": (
        "Costs",
        "What assisted living actually costs in Illinois",
        "The statewide median, what it does and does not include, and the "
        "four charges that appear after you move in."),
    "does-medicare-pay-for-senior-care": (
        "Medicare",
        "Does Medicare pay for assisted living or nursing home care?",
        "What Medicare covers, what it never covers, and why “no longer "
        "improving” is not by itself a reason for coverage to end."),
    "illinois-supportive-living-program": (
        "Paying with Medicaid",
        "Illinois Supportive Living Program, explained",
        "How Illinois Medicaid pays for assisted-living-style care, and the "
        "two separate charges a resident should expect."),
    "check-illinois-inspection-records": (
        "Checking a community",
        "How to check a community\u2019s inspection record",
        "Two free public tools, where to find them, and how to read what you "
        "find without panicking."),
    "levels-of-senior-care-explained": (
        "Getting oriented",
        "What is the difference between each level of care?",
        "Assisted living, memory care, skilled nursing and rehabilitation in "
        "plain English, so you know what you are comparing."),
    "illinois-community-care-program": (
        "Staying at home",
        "Can my parent get paid help at home in Illinois?",
        "Illinois pays for homemaker help, adult day service and emergency "
        "response for some older adults. Who qualifies, and how to start."),
    "illinois-medicaid-long-term-care": (
        "Paying with Medicaid",
        "How Illinois Medicaid pays for long-term care",
        "What Medicaid actually covers, how to apply, and what "
        "“spend-down” means if income or assets are too high to "
        "qualify outright."),
    "illinois-care-facility-complaint": (
        "Checking a community",
        "How to report a problem at an Illinois care facility",
        "The resident advocate who works the problem with you, and the "
        "state regulator who investigates it — and which to call first."),
    "illinois-medicaid-estate-recovery": (
        "Paying with Medicaid",
        "Will Illinois take my parent’s house after Medicaid pays?",
        "What the state can and cannot reach after a Medicaid recipient "
        "dies, the automatic protections, and the $25,000 every estate "
        "keeps."),
    "independent-living-evanston": (
        "Getting oriented",
        "Independent living in Evanston and the North Shore",
        "Housing with services, not care \u2014 what sits in the monthly fee, "
        "how it differs from licensed assisted living, and why no Illinois "
        "median appears here."),
    "medicare-hospice-benefit-explained": (
        "Medicare",
        "Does Medicare pay for hospice care at home?",
        "What the hospice benefit actually covers, the four conditions "
        "that must all be met, and the one figure this guide would not "
        "guess at."),
    "va-aid-and-attendance-benefit": (
        "Veterans' benefits",
        "Does the VA pay for senior care? Aid and Attendance, explained",
        "Who actually qualifies for a VA pension and its Aid and "
        "Attendance or Housebound add-on, and why the published rate is "
        "a ceiling, not a cheque."),
    "va-veteran-directed-care-program": (
        "Veterans' benefits",
        "Can a veteran get paid in-home care through the VA?",
        "A consumer-directed VA budget that can hire a family member or "
        "neighbour, not a pension cheque — who qualifies and how to "
        "start."),
    "illinois-family-caregiver-support-program": (
        "Staying at home",
        "Is there help for the caregiver, not just the parent?",
        "Illinois funds respite, counselling and training for the person "
        "doing the caring, delivered through a local Caregiver Resource "
        "Center — what it covers, and what it does not say."),
    "illinois-senior-health-insurance-program": (
        "Medicare",
        "Free help choosing a Medicare plan in Illinois",
        "SHIP is a free, unbiased state counselling service for Medicare "
        "beneficiaries — what counsellors actually do, and how to reach "
        "one."),
    "illinois-nursing-home-resident-rights": (
        "Checking a community",
        "What rights does your parent have in a care facility?",
        "The Illinois Department on Aging's own brochure, read in full: "
        "money, privacy, discharge and grievance rights a facility "
        "cannot override."),
    "illinois-nursing-home-preadmission-screening": (
        "Paying with Medicaid",
        "Does my parent need to be screened before a nursing home?",
        "Illinois law requires a screening before any adult is admitted to "
        "a nursing facility, however they pay — what it checks, who "
        "performs it, and what happens if it is skipped."),
    "illinois-medicaid-look-back-period": (
        "Paying with Medicaid",
        "Will giving money away affect Medicaid eligibility?",
        "Illinois reviews the five years before a long-term-care application "
        "for gifts and underpriced transfers — what triggers a penalty, what "
        "does not, and when it actually starts, read off HFS's own brochure."),
    "illinois-home-care-ombudsman-program": (
        "Staying at home",
        "What to do when in-home care isn't working in Illinois",
        "The state's advocate for a denial letter, an unresponsive care "
        "coordinator or a grievance, for home care arranged through a "
        "Medicaid managed care plan or waiver."),
    "illinois-advance-directive-power-of-attorney": (
        "Legal and planning",
        "Does my parent need a power of attorney for health care?",
        "Illinois does not require one, but without it the state still "
        "names a decision-maker in a fixed order you do not get to "
        "choose — what each of Illinois's four advance directives does."),
    "illinois-medicare-savings-program": (
        "Paying with Medicaid",
        "Can Illinois help pay my parent's Medicare premium?",
        "QMB, SLMB and QI are three Medicaid-run tiers that pay part or "
        "all of a Medicare premium — what each covers, the state's dated "
        "2026 limits, and the older figures this guide would not use."),
    "illinois-pace-program": (
        "Staying at home",
        "Is PACE available for a parent in Evanston?",
        "A joint Medicare and Medicaid programme pays for full medical and "
        "personal care so an older adult can avoid a nursing home — but "
        "Illinois runs it in only five regions, and this guide checked "
        "whether Evanston is one of them."),
    "medicare-home-health-care": (
        "Medicare",
        "Does Medicare pay for a home health aide or nurse at home?",
        "With Original Medicare, your parent pays $0 for a covered home "
        "health visit (in a Medicare Advantage or other Medicare health plan, "
        "check with the plan) — but only while a skilled need ordered by a "
        "doctor or other provider (like a nurse practitioner) and homebound "
        "status both hold, and a home health aide alone is never covered."),
    "medicare-extra-help-prescription-drug-costs": (
        "Medicare",
        "Does your parent qualify for Extra Help with drug costs?",
        "A Medicare program that can bring a Part D premium and "
        "deductible to $0 and cap the copay for each drug — who "
        "qualifies automatically, the 2026 limits, and how to apply."),
    "illinois-home-delivered-meals": (
        "Staying at home",
        "Can my parent get home-delivered meals in Illinois?",
        "A state-funded nutrition programme delivers meals to adults "
        "60 and over at home — what it covers, and who to call."),
    "illinois-elder-abuse-reporting": (
        "Staying at home",
        "What to do about suspected elder abuse at home",
        "A statewide Adult Protective Services hotline covers abuse, "
        "neglect, exploitation and self-neglect of an older adult living "
        "at home — a different line from the one for a care facility."),
    "illinois-benefit-access-program": (
        "Costs",
        "Free transit and a cheaper license plate for seniors",
        "A state programme gives income-eligible seniors free public "
        "transit rides and a discounted vehicle registration — the "
        "income limits and how to apply, read off the Department on "
        "Aging's own page."),
    "medicare-durable-medical-equipment-coverage": (
        "Medicare",
        "Does Medicare pay for a wheelchair or hospital bed?",
        "Part B covers home medical equipment with a doctor's order and "
        "an enrolled supplier, and a power wheelchair needs a face-to-face "
        "exam and a written prescription first."),
    "va-nursing-home-and-respite-care": (
        "Veterans' benefits",
        'Can the VA provide nursing home care, or give a caregiver a break?',
        'VA nursing homes, respite stays and help at home that VA provides or pays for directly, not a pension cheque, and the room and board VA.gov says it does not pay.'),
    "illinois-home-caregiver-background-check": (
        'Staying at home',
        'Is it safe to hire a caregiver directly in Illinois?',
        'What a licensed agency checks for you, the state registry Illinois tells families to check themselves, and where to raise a problem.'),
    "va-caregiver-support-program": (
        "Veterans' benefits",
        'Can a family caregiver be paid by the VA?',
        "Who qualifies for VA's monthly caregiver stipend, how the stipend is set, and the VA caregiver support open to everyone else."),
    "illinois-fide-snp-explained": (
        'Medicare',
        'What replaced MMAI for parents with Medicare and Medicaid?',
        'Illinois ended MMAI on 31 December 2025. What a FIDE SNP is, who can join one, and when a dually eligible parent can switch plans.'),
    "illinois-assisted-living-involuntary-move-out": (
        "Checking a community",
        "Can an assisted living make your parent move out?",
        "IDPH's own form requires 30 days' written notice and a right to "
        "appeal before a stay can be ended — the process, read off the "
        "state's own paperwork."),
    "illinois-nursing-home-responsible-party": (
        "Legal and planning",
        "Should you sign as a nursing home's “responsible party”?",
        "Federal law bars a certified nursing home from making you "
        "personally pay your parent's bill — what “responsible "
        "party” language can and cannot legally ask of you."),
    "illinois-medicaid-pending-nursing-home": (
        "Paying with Medicaid",
        "Medicaid pending in an Illinois nursing home?",
        "How long the state has to decide, what Provisional Eligibility is, "
        "and what your parent may owe while you wait, read off HFS and the "
        "Auditor General."),
    "illinois-money-management-program": (
        "Legal and planning",
        "Who can help my parent pay bills in Illinois?",
        "A state-run volunteer can budget, pay bills and even act as "
        "Social Security representative payee — but only through two "
        "eligibility paths, and only where a Program Site actually "
        "reaches."),
    "illinois-parent-refuses-to-move-guardianship": (
        "Legal and planning",
        "Parent refuses to move? Illinois options and guardianship",
        "Illinois presumes an adult decides where they live. What the state "
        "says to try first, when guardianship applies and how the court "
        "process works, read off the Guardianship and Advocacy Commission."),
    "medicare-fast-appeal-hospital-rehab-discharge": (
        "Medicare",
        "Discharged too soon? How a Medicare fast appeal works",
        "The two notices, the deadlines and who pays while you wait when a "
        "hospital or rehab stay is ending, read off Medicare.gov."),
    "va-home-based-primary-care-and-aide": (
        "Veterans' benefits",
        "Can the VA send a doctor or an aide to your veteran's house?",
        "Two separate VA home programmes, in VA.gov's own words — a "
        "medical team, and a trained aide — and how each differs from "
        "Veteran Directed Care and the caregiver stipend."),
    "long-term-care-insurance-assisted-living-illinois": (
        "Costs",
        "Long-term care insurance and assisted living",
        "Benefit triggers, the elimination period, which facilities a policy "
        "covers and what to do if a claim stalls, read off the Illinois "
        "Department of Insurance."),
    "illinois-memory-care-assisted-living": (
        "Checking a community",
        "Memory care in Illinois assisted living",
        "Who licenses it, the dementia training staff must take, the program "
        "disclosure and what to ask on a tour, read off IDPH."),
    "hospital-discharge-not-safe-to-go-home": (
        "Medicare",
        "When your parent can't safely go home from hospital",
        "The discharge planning team, a nursing home or rehab bed, the 3-day "
        "rule and the fast appeal, read off Medicare's own materials."),
    "noticed-changes-in-parent-holiday-visit": (
        "Getting oriented",
        "Noticed changes in a parent over the holidays",
        "What to write down, the Medicare Wellness visit and its memory check, "
        "and who to call first in Illinois, read off Medicare.gov and IDoA."),
    "home-care-or-assisted-living-illinois": (
        "Costs",
        "Home care or assisted living in Illinois?",
        "Illinois medians for in-home care, adult day and assisted living, and "
        "what Medicare, the Community Care Program and Supportive Living pay for."),
    "moving-parent-to-illinois-from-another-state": (
        "Getting oriented",
        "Moving a parent to Illinois from another state",
        "What happens to Medicare, a Medicare plan, Medigap and Medicaid when a "
        "parent moves to Illinois, read off Medicare.gov and HFS."),
    "medicare-guide-model-dementia-care": (
        "Medicare",
        "Medicare's GUIDE programme for dementia care",
        "Care navigation, caregiver support and up to a yearly cap of respite, "
        "who qualifies, and what changes in assisted living or memory care, "
        "read off CMS."),
    "illinois-power-of-attorney-for-property": (
        "Legal and planning",
        "Power of attorney for property in Illinois",
        "Who can pay a parent's bills and sign for money matters, when the "
        "form takes effect, who may witness it, and the agent's duties, read "
        "off the state's own form."),
    "parent-keeps-falling-at-home-illinois": (
        "Staying at home",
        "My parent keeps falling at home: what now?",
        "What Medicare pays for after a fall, the 3-day hospital rule for "
        "rehab, a falls review at the Wellness visit, and Illinois help."),
    "illinois-nursing-home-bed-hold-hospitalization": (
        "Checking a community",
        "Will a nursing home hold my parent's bed during a hospital stay?",
        "The federal written-notice rule, who pays, and the readmission "
        "right, read off CMS's surveyor guidance and an Illinois HFS "
        "notice."),
    "dementia-evaluation-parent-illinois": (
        "Getting oriented",
        "How do we get our parent evaluated for dementia?",
        "The Medicare memory visits and their cost, why Illinois says to see "
        "a provider first, and the regional Alzheimer's centres serving Cook "
        "County."),
    "life-insurance-pay-for-assisted-living-illinois": (
        "Costs",
        "Can life insurance pay for assisted living?",
        "Accelerated death benefits, viatical settlements, cash value and "
        "long-term care riders, and what each can do to Medicaid."),
    "senior-care-cost-calculator": (
        "Costs",
        "Senior care cost calculator for Illinois",
        "What assisted living, a nursing home, care at home or adult day care "
        "could cost over one to ten years, from Illinois medians."),
    "rehab-hospital-or-nursing-home-rehab-medicare": (
        "Medicare",
        "Rehab hospital or rehab in a nursing home?",
        "Who qualifies for each after a hospital stay, what Original Medicare "
        "pays in 2026, and what to ask before discharge."),
    "adult-day-care-medicare-illinois-va": (
        "Staying at home",
        "Does Medicare pay for adult day care?",
        "What Illinois Medicaid pays through the Community Care Program, what "
        "the VA pays through Adult Day Health Care, and a program in "
        "Evanston."),
    "assisted-living-tax-deduction-parent": (
        "Costs",
        "Can we deduct our parent's assisted living costs?",
        "The IRS medical expense rules for 2025 returns, the chronically ill "
        "and nursing home rules, and when a child who pays can claim."),
    "assisted-living-quote-checklist-illinois": (
        "Costs",
        "Is this assisted living quote complete?",
        "A printable checklist of what to ask about the services, care levels, "
        "other charges, rate changes and signatures before signing."),
    "pay-for-memory-care-illinois": (
        "Costs",
        "How do families pay for memory care in Illinois?",
        "What Medicare does not pay, Supportive Living dementia care settings, "
        "nursing home Medicaid, VA Aid and Attendance and insurance."),
    "illinois-life-plan-contracts": (
        "Costs",
        "Life Plan contracts and entrance fees in Illinois",
        "Whether an entrance fee comes back, the 14-day right to cancel, the "
        "refund notice Illinois has required since 2025, and what to ask "
        "before you pay."),
    "illinois-hire-family-member-caregiver": (
        "Staying at home",
        "Can a family member get paid to give care in Illinois?",
        "How the Community Care Program lets an in-home service provider hire "
        "a relative, including a spouse, as a paid Home Care Aide."),
    "illinois-assisted-living-rate-increase": (
        "Costs",
        "Assisted living raised the rate after a reassessment?",
        "How Illinois care levels are set, the 30 days&rsquo; written notice "
        "before a fee changes, the exception for changed care needs, and what "
        "to ask."),
    "assisted-living-money-runs-out-illinois": (
        "Costs",
        "What happens when the money for assisted living runs out?",
        "Medicare will not pay; Illinois' Supportive Living Program, nursing "
        "home Medicaid, the 30-day notice rule and what to ask before signing."),
    "couple-different-care-needs-assisted-living-illinois": (
        "Checking a community",
        "Can a couple share assisted living when only one needs care?",
        "Illinois law lets 2 residents share a unit; each parent's own service "
        "plan and contract, pricing a second person, and when one needs more care."),
    "illinois-parent-unsafe-driving-family-report": (
        "Staying at home",
        "Worried about a parent's driving in Illinois?",
        "Since July 2026 close family can ask the Secretary of State to review a "
        "driver; what follows, and the renewal rules at 79, 81 and 87."),
}


def esc_attr(s):
    return (s.replace("&", "&amp;").replace('"', "&quot;")
             .replace("<", "&lt;").replace(">", "&gt;"))


def library_toolbar():
    """Search box and category chips for /guides/.

    PROGRESSIVE ENHANCEMENT, deliberately. The toolbar ships with `hidden`
    on it and guides.js removes that attribute on load. Without JavaScript a
    visitor — or a crawler — gets the complete, unfiltered list of every
    guide in plain HTML, with no controls that would do nothing if clicked.
    With JavaScript they get search, filters and Show more.

    That ordering is the whole SEO argument: the cards are server-rendered
    and always in the document. Nothing here hides an article from Google,
    and no guide URL changes."""
    chips = "".join(
        '<button type="button" class="chip" data-cat="%s">%s '
        '<span class="chip__n">%d</span></button>\n'
        % (esc_attr(c), c, category_count(c)) for c in used_categories())
    return (
        '<div class="lib" id="libTools" hidden>\n'
        '  <div class="lib__search">\n'
        '    <label class="lib__label" for="libQ">Search the guides</label>\n'
        '    <input type="search" id="libQ" class="lib__input" autocomplete="off"\n'
        '           placeholder="hospice, Medicaid, costs…"\n'
        '           aria-describedby="libCount">\n'
        '  </div>\n'
        '  <div class="lib__chips" role="group" aria-label="Filter by topic">\n'
        '    <button type="button" class="chip chip--on" data-cat="">'
        'All <span class="chip__n">%d</span></button>\n'
        '%s'
        '  </div>\n'
        '  <p class="lib__count" id="libCount" role="status" aria-live="polite"></p>\n'
        '</div>\n' % (len(GUIDES), chips))


def library_assessment():
    """The assessment panel on the library page.

    Placed AFTER the guides, not above them. Someone who lands on a library
    page is looking for a specific answer; putting the call to action first
    makes a reference page read as a landing page. It uses the same block as
    every guide, so it reads as part of the site rather than an insert."""
    return ('<section class="res__block plan plan--primary">\n'
            '<h2 class="res__h plan__h">Not sure which guide applies?</h2>\n'
            '<p class="plan__lead">Six questions, about two minutes, and the '
            'result points you at the level of care your answers describe — '
            'along with the reasoning. It asks for no name, no email and no '
            'phone number, and your answers never leave your device.</p>\n'
            '<p><a class="btn btn--primary" href="/#assessment">Take the free '
            'assessment</a></p>\n</section>\n')


def topic_card(g):
    """One card. The anchor sits on the title and its ::after is stretched
    over the whole surface, so the card is clickable with ONE tab stop and
    one accessible name - no duplicate links for a crawler or a screen
    reader to wade through, and the crawlable href never moves."""
    cat, title, blurb = CARDS[g["slug"]]
    # data-terms is what the search box matches against: the card title, the
    # category, the blurb, the article's own h1, its search intent and the
    # words in its slug. Built here from fields that already exist, so a new
    # guide becomes findable the moment the routine writes it — nobody ever
    # maintains a keyword list.
    raw = " ".join(strip_tags(x) for x in
                   (title, cat, blurb, g["h1"], g.get("intent", ""),
                    g["slug"].replace("-", " ")))
    terms = re.sub(r"[^a-z0-9 ]+", " ", raw.lower())
    terms = " ".join(sorted(set(w for w in terms.split() if len(w) > 2)))
    return ('<li class="topic" data-cat="%s" data-terms="%s">\n'
            '  <p class="topic__cat">%s</p>\n'
            '  <h2 class="topic__h"><a href="/guides/%s/">%s</a></h2>\n'
            '  <p class="topic__p">%s</p>\n'
            '  <p class="topic__go">Read article '
            '<span class="topic__arrow" aria-hidden="true">&rarr;</span></p>\n'
            '</li>\n' % (esc_attr(cat), esc_attr(terms), cat, g["slug"],
                         title, blurb))


def build_index():
    canon = SITE + "/guides/"
    cards = ('<ul class="topics">\n'
             + "".join(topic_card(g) for g in GUIDES)
             + '</ul>\n')
    jsonld = ('<script type="application/ld+json">\n{\n'
              '  "@context": "https://schema.org",\n'
              '  "@type": "CollectionPage",\n'
              '  "name": "Senior care guides for Evanston families",\n'
              '  "url": %s,\n'
              '  "inLanguage": "en-US",\n'
              '  "isAccessibleForFree": true\n}\n</script>') % js(canon)
    head = HEAD.format(
        title="Senior care guides for Evanston families",
        desc=("Plain-English guides to the cost of assisted living in Illinois, what "
              "Medicare covers, the Supportive Living Program, and how to check a "
              "community's inspection record."),
        canon=canon, site=SITE, jsonld=jsonld, wrapcls="")
    return (head
            + '<p class="eyebrow">Care Guides</p>\n'
            + '<h1 class="h2">Find answers about senior care</h1>\n'
            + '<p class="topics__lead">Pick the question that is on your mind. Each '
              'one is a short, plain-English answer to something families ask when a '
              'parent needs more help \u2014 and every figure in them is read from a '
              'government or survey source and dated, so you can see how current it '
              'is.</p>\n'
            + library_toolbar()
            + cards
            + '<p class="lib__more-wrap"><button type="button" '
              'class="btn btn--quiet" id="libMore" hidden></button></p>\n'
            + library_assessment()
            + '<p class="visit__fine">Last reviewed %s.</p>\n' % reviewed_human({"reviewed": newest_listed()})
            + FOOT.replace("</body>", '<script src="/guides.js"></script>\n</body>'))


# --------------------------------------------------------------------------
# SOURCING PAGE (added 2026-11-27). /sourcing/ states the rules every guide
# is held to, so a family can see how a figure got onto the page. It says
# only what ROUTINE.md and the gates in check-guides.js and
# check-citations.sh already enforce. Every guide's Sources block links to
# it and its Article structured data names it as publishingPrinciples. It
# is not a guide: no GUIDES entry, no card, and the sitemap is unchanged.
# --------------------------------------------------------------------------
SOURCING_URL = SITE + "/sourcing/"

BYLINE = ('<p class="visit__fine guide__byline">Written by Joseph Gonzales. '
          'Researched and drafted with AI tools; every quotation and figure is '
          'checked against its official source before publication. '
          '<a href="/sourcing/">How these guides are sourced and checked</a></p>')

SOURCING_BODY = [
    ("Where the facts come from", [
        "<p>Every figure, deadline and eligibility rule in a guide comes from a "
        "page that was opened and read, never from a search result or from "
        "memory. The sources are the bodies that run the programme or set the "
        "rule: Medicare.gov and the Centers for Medicare &amp; Medicaid "
        "Services, Illinois state agencies, the U.S. Department of Veterans "
        "Affairs, the Illinois statutes, the City of Evanston and the Housing "
        "Authority of Cook County, plus the CareScout Cost of Care Survey for "
        "typical prices. A check in the site&rsquo;s build refuses any other "
        "website in a guide&rsquo;s list of sources.</p>",
        "<p>One exception, and only in the cost guide: a community&rsquo;s own "
        "website is used for that community&rsquo;s own advertised prices, "
        "and the guide says so where the figures appear.</p>",
    ]),
    ("When a figure cannot be confirmed", [
        "<p>If a figure cannot be read on one of those pages, it is left out. "
        "The guide says who sets it and whom to ask instead. A published "
        "maximum or standard is not presented as the amount a family will "
        "receive.</p>",
    ]),
    ("Quotations and the people a rule applies to", [
        "<p>Words inside quotation marks are copied exactly from the source "
        "page. Before a new guide or a correction is published, every "
        "quotation is matched word for word against the source page, and "
        "every quotation, figure, deadline and eligibility rule is checked "
        "again for whom it applies to: Original Medicare or a Medicare "
        "Advantage plan, Medicaid, private pay or the VA; a hospital, a "
        "nursing home, assisted living or home; Illinois or another state; and "
        "the year. A sentence that is accurate for one of those cases is not "
        "presented as the rule for all of them.</p>",
        "<p>Every link in a guide&rsquo;s list of sources is checked to open "
        "before the guide is published.</p>",
    ]),
    ("Dates and corrections", [
        "<p>Each guide shows the date its figures were read from their sources "
        "and the date it was last reviewed. Programmes change their figures, "
        "so the date tells you how current the page is.</p>",
        "<p>Guides already on the site are re-checked against their sources "
        "one at a time. When a check finds a sentence that no longer matches "
        "its source, the sentence is corrected and the guide&rsquo;s review "
        "date changes.</p>",
    ]),
    ("Who writes the guides", [
        "<p>The guides are written by Joseph Gonzales. They are researched and "
        "drafted with AI tools, and every quotation and figure is checked "
        "against its official source, as described on this page, before "
        "publication.</p>",
    ]),
    ("What the guides do not do", [
        "<p>The guides do not rank or recommend senior living communities. "
        "They are educational and are "
        "not medical, legal or financial advice: confirm anything that matters "
        "with the agency, plan or provider directly.</p>",
    ]),
]


def build_sourcing():
    canon = SOURCING_URL
    jsonld = ('<script type="application/ld+json">\n{\n'
              '  "@context": "https://schema.org",\n'
              '  "@type": "WebPage",\n'
              '  "name": "How these guides are sourced and checked",\n'
              '  "url": %s,\n'
              '  "inLanguage": "en-US",\n'
              '  "isAccessibleForFree": true\n}\n</script>') % js(canon)
    parts = [HEAD.format(
        title="How these guides are sourced and checked",
        desc=("Where the figures in the Evanston Senior Care Guide come from, how "
              "quotations and eligibility rules are checked, and what the dates "
              "on each guide mean."),
        canon=canon, site=SITE, jsonld=jsonld, wrapcls="narrow")]
    parts.append('<p class="eyebrow"><a href="/guides/">Care Guides</a></p>\n')
    parts.append('<h1 class="h2">How these guides are sourced and checked</h1>\n')
    for heading, paras in SOURCING_BODY:
        parts.append('<section class="res__block">\n<h2 class="res__h">%s</h2>\n%s\n</section>\n'
                     % (heading, "\n".join(paras)))
    parts.append('<p><a href="/guides/">Back to the care guides</a></p>\n')
    parts.append(FOOT)
    return "".join(parts)


def build_sitemap():
    """Generated from the GUIDES list — adding a guide updates the sitemap."""
    # lastmod is PER URL. Stamping every page with today's date because one
    # guide changed tells a crawler that six unchanged pages were rewritten -
    # untrue, and the fastest way to teach it to ignore the field entirely.
    # A guide's lastmod is its own review date.
    newest = newest_listed()
    urls = [(SITE + "/", "1.0", "monthly", newest),
            (SITE + "/guides/", "0.8", "monthly", newest)]
    urls += [(SITE + "/guides/%s/" % g["slug"], "0.7", "yearly", reviewed_iso(g))
             for g in GUIDES]
    urls.append((SITE + "/assisted-living-evanston/", "0.8", "monthly", "2026-11-21"))
    urls.append((SITE + "/privacy.html", "0.3", "yearly", newest))
    body = "".join(
        "  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n"
        "    <changefreq>%s</changefreq>\n    <priority>%s</priority>\n  </url>\n"
        % (loc, mod, freq, pri) for loc, pri, freq, mod in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<!-- Generated by build-guides.py. Do not hand-edit: adding a guide to\n'
            '     the GUIDES list regenerates this file. -->\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + body + '</urlset>\n')


# --------------------------------------------------------------------------
# INDEXNOW
# --------------------------------------------------------------------------
# The key file is PUBLIC BY DESIGN. IndexNow verifies ownership by fetching
# https://<host>/<key>.txt and checking it contains the key, so the value
# below is meant to be world-readable and belongs in the repository.
#
# It is NOT the Bing Webmaster Tools API key. Those are different
# credentials with different rules: the Bing API key authenticates an
# account and must stay secret, this one identifies a site and must be
# served openly. Never store the Bing key here.
#
# Generated by the build so a rebuild can never drop it. check-guides.js
# fails if the file is missing or its contents drift from the constant.
INDEXNOW_KEY = "f7fdf3f8b3d44e90910b129126f4ac3d"
INDEXNOW_KEY_FILE = INDEXNOW_KEY + ".txt"


def write_indexnow_key():
    """Write the key file into the publish directory.

    `_dist` is what Netlify serves, so the file has to be here rather than
    at the repo root - a key file that only exists in the working tree
    verifies nothing."""
    p = os.path.join("_dist", INDEXNOW_KEY_FILE)
    before = io.open(p, encoding="utf-8").read() if os.path.isfile(p) else None
    if before != INDEXNOW_KEY:
        io.open(p, "w", encoding="utf-8", newline="").write(INDEXNOW_KEY)
        return True
    return False


# index.html added 2026-10-26. The homepage existed as TWO hand-maintained
# copies, root and _dist, with nothing keeping them in step: editing the
# root one and rebuilding left the published homepage untouched, silently.
# Exactly the drift that already bit styles.css. The generator syncs it now
# and check-guides fails the build if the two ever disagree.
SHARED_ASSETS = ["styles.css", "app.js", "assessment.js", "nav.js",
                 "guides.js", "index.html", "paying-nav.js", "calc.js",
                 "assisted-living-evanston/index.html"]


BEACON_LEVELS = ["independent", "assisted", "memory", "skilled", "rehab",
                 "no_need"]


def write_beacons():
    """Every /t/*.txt the page can request, emitted from app.js itself.

    These were hand-made files, and three were simply never created:
    audience-self, audience-parent and result-independent-by-choice shipped
    firing at nothing. A beacon that 404s is not a quiet failure -- Netlify
    counts it in the not-found bucket rather than the path report, so that
    funnel step reads as zero forever.

    Parsed from the literals in app.js plus the two prefixes it builds at
    runtime, so adding a beacon in code creates its file on the next build
    and nobody has to remember."""
    src = (io.open("app.js", encoding="utf-8").read() + "\n" +
           io.open("paying-nav.js", encoding="utf-8").read())
    names = set(re.findall(r'"/t/([a-z0-9-]+)\.txt"', src))
    for lvl in BEACON_LEVELS:
        names.add("result-" + lvl)
    names.add("result-independent-by-choice")
    names.add("audience-self")
    names.add("audience-parent")
    # OUT is "_dist/guides", NOT the publish root -- using it here put the
    # beacons in _dist/guides/t/ where nothing ever requests them. They live
    # at the site root, and BOTH copies are hand-maintained: t/ in the
    # working tree and _dist/t/ in the publish directory. Write both, or the
    # next build drifts them apart the way index.html already did once.
    made = []
    for root in ("t", os.path.join("_dist", "t")):
        if not os.path.isdir(root):
            os.makedirs(root)
        for n in sorted(names):
            f = os.path.join(root, n + ".txt")
            if not os.path.isfile(f):
                io.open(f, "w", encoding="utf-8", newline="").write(n + "\n")
                made.append(os.path.join(root, n + ".txt"))
    return made


def sync_assets():
    """Copy the hand-edited root assets into _dist.

    Why this exists: styles.css, app.js, assessment.js and nav.js each
    existed TWICE - once at the repo root and once in _dist - with nothing
    keeping them in step. Netlify publishes _dist, so a change to the root
    copy reached nobody. Found 2026-10-24 when styles.css drifted 43 lines
    out of sync the moment a stylesheet rule was added.

    A daily routine cannot be expected to remember to copy a file. The
    build does it, and check-guides.js fails if the two ever differ."""
    import shutil
    copied = []
    for name in SHARED_ASSETS:
        if not os.path.isfile(name):
            continue
        dest = os.path.join("_dist", name)
        a = io.open(name, encoding="utf-8").read()
        b = io.open(dest, encoding="utf-8").read() if os.path.isfile(dest) else None
        if a != b:
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.copyfile(name, dest)
            copied.append(name)
    return copied


def sync_share_cards():
    """Copy share-cards/*.jpg to _dist/share-cards/ byte for byte (see
    share_card). Cards whose guide no longer exists are not copied."""
    import shutil
    copied = []
    if not os.path.isdir("share-cards"):
        return copied
    slugs = set(g["slug"] for g in GUIDES)
    for name in sorted(os.listdir("share-cards")):
        if not name.endswith(".jpg") or name[:-4] not in slugs:
            continue
        src = os.path.join("share-cards", name)
        dest = os.path.join("_dist", "share-cards", name)
        if not os.path.isfile(dest) or io.open(src, "rb").read() != io.open(dest, "rb").read():
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.copyfile(src, dest)
            copied.append(name)
    return copied


def main():
    check_categories()
    check_related()
    os.makedirs(OUT, exist_ok=True)
    for name in sync_assets():
        print("  synced to _dist: %s" % name)
    for name in sync_share_cards():
        print("  share card synced to _dist: %s" % name)
    for b in write_beacons():
        print("  beacon file created: %s" % b)
    if write_indexnow_key():
        print("  wrote IndexNow key file: %s" % INDEXNOW_KEY_FILE)
    for g in GUIDES:
        d = os.path.join(OUT, g["slug"])
        os.makedirs(d, exist_ok=True)
        p = os.path.join(d, "index.html")
        io.open(p, "w", encoding="utf-8", newline="").write(build_guide(g))
        print("  %-42s %6d bytes" % ("/guides/%s/" % g["slug"],
                                     os.path.getsize(p)))
    d = os.path.join("_dist", "sourcing")
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, "index.html")
    io.open(p, "w", encoding="utf-8", newline="").write(build_sourcing())
    print("  %-42s %6d bytes" % ("/sourcing/", os.path.getsize(p)))
    p = os.path.join(OUT, "index.html")
    io.open(p, "w", encoding="utf-8", newline="").write(build_index())
    print("  %-42s %6d bytes" % ("/guides/", os.path.getsize(p)))
    io.open("_dist/sitemap.xml", "w", encoding="utf-8", newline="").write(build_sitemap())
    io.open("sitemap.xml", "w", encoding="utf-8", newline="").write(build_sitemap())
    print("  sitemap.xml regenerated with %d URLs" % (len(GUIDES) + 4))


if __name__ == "__main__":
    main()
